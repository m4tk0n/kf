"""Queue discovery, source-specific pagination and record assembly."""

try:
    from .scraper_core import *
    from .scraper_http import *
except ImportError:
    from scraper_core import *
    from scraper_http import *

def wp_api_enqueue(db, name, fetcher, cfg, max_pages=WP_API_PAGES_PER_CALL):
    """Postupně doplňuje frontu z WordPress REST API (řazeno podle ID vzestupně,
    takže čísla stránek zůstávají stabilní i když web přidává nové příspěvky).
    Kurzor (příští stránka) je uložen v tabulce source_cursor. Vrací True, pokud
    do fronty přibyly URL nebo ještě nejsou projité všechny stránky."""
    api = cfg.get("wp_api")
    if not api:
        return False
    base = cfg["base"].rstrip("/")
    pattern = cfg["num_re"]
    row = retry_locked(lambda: db.execute(
        "SELECT value FROM source_cursor WHERE source=?", (name,)).fetchone())
    page = int(row[0]) if row and str(row[0]).isdigit() and int(row[0]) > 0 else 1

    def save_cursor(value):
        with write_tx(db):
            db.execute("INSERT INTO source_cursor(source,value) VALUES(?,?) "
                       "ON CONFLICT(source) DO UPDATE SET value=excluded.value",
                       (name, str(value)))

    start_page = page
    added_total, scanned, at_end = 0, 0, False
    while scanned < max_pages:
        url = (f"{base}{api}?per_page=100&orderby=id&order=asc&_fields=link&page={page}")
        text, status, retry, error = fetch_with_recovery(fetcher, url, 'WordPress API')
        if status in RETRYABLE_HTTP_STATUSES:
            # fetch_with_recovery normally consumes these statuses; retain the
            # cursor unchanged if a custom/test fetcher returns one directly.
            print(f"[{name}] API seznam: HTTP {status}; kurzor zůstává na stránce {page}.",
                  flush=True)
            break
        if not text:
            # 400 = stránka za posledním výsledkem (rest_post_invalid_page_number)
            at_end = status == 400
            if not at_end:
                print(f"[{name}] API seznam: stránka {page} nedostupná ({error or status}); "
                      "průchod API ukončen, kurzor zůstává na této stránce.",
                      flush=True)
            break
        try:
            items = json.loads(text)
        except ValueError:
            print(f"[{name}] API seznam: stránka {page} není JSON.", flush=True)
            break
        if not isinstance(items, list) or not items:
            at_end = True
            break
        found = []
        for item in items:
            link = item.get("link") if isinstance(item, dict) else None
            if link and link.startswith(base + "/") and re.match(
                    pattern, unquote(urlparse(link).path)):
                found.append((link, None))
        added_total += retry_locked(add_urls, db, name, found)
        scanned += 1
        if len(items) < 100:
            # Poslední (neúplná) strana: příště ji načti znovu, přibudou na ni nové.
            retry_locked(save_cursor, page)
            at_end = True
            break
        page += 1
        retry_locked(save_cursor, page)
    print(f"[{name}] API seznam: projito stran {scanned}, nově do fronty {added_total}, "
          f"další strana {page}{' (konec seznamu)' if at_end else ''}.", flush=True)
    # Runner musí pokračovat i tehdy, když stránka obsahovala pouze URL,
    # které už v databázi jsou. Rozhodující je posun kurzoru, ne jen počet
    # nově vložených řádků. Při chybě (např. HTTP 431) bez posunu se naopak
    # musí vrátit False, aby se stejná stránka netočila v nekonečné smyčce.
    return added_total > 0 or page > start_page



def prepare_queue(db, name, fetcher, max_age_days=7):
    """Připraví seed a obnoví staré URL; historické sitemap záměrně neprochází."""
    cfg = SITES[name]
    base = cfg["base"].rstrip("/")
    pattern = cfg["num_re"]

    if cfg.get("lookup_only"):
        # Preserve lookup queue history. In particular, a Tellows number with
        # no reviews remains marked skipped and is not re-enqueued on every run.
        # Old no-review entries are selectively requeued by refresh_known_urls().
        template = cfg.get("lookup")
        if template and "{national}" in template:
            before, after = template.split("{national}", 1)
            stale = []
            for row in db.execute(
                "SELECT id,url FROM scrape_queue WHERE source=?", (name,)
            ):
                url = row["url"]
                middle = url[len(before):-len(after) if after else None] if url.startswith(before) and (not after or url.endswith(after)) else ""
                if not re.fullmatch(r"\d{9}" if cfg.get("lookup_country") == "CZ" else r"\d+", middle):
                    stale.append(row["id"])
            if stale:
                with write_tx(db):
                    db.executemany("DELETE FROM scrape_queue WHERE id=?",
                                   [(item_id,) for item_id in stale])
        with write_tx(db):
            db.execute("DELETE FROM votes WHERE source=? AND number NOT GLOB ?",
                       (name, "+420" + "[0-9]" * 9))
            db.execute("DELETE FROM source_records WHERE source=? AND number NOT GLOB ?",
                       (name, "+420" + "[0-9]" * 9))
            # Keep phone master rows intact; other imports may legitimately own them.

    print(f"[{name}] PŘÍPRAVA FRONTY: kontroluji uložené URL.", flush=True)
    quarantined = skip_invalid_detail_queue(db, name)
    if quarantined:
        print(f"[{name}] Vyřazeno neplatných URL detailů z fronty: {quarantined}",
              flush=True)

    seeds = [base + (p if p.startswith("/") else "/" + p) for p in cfg.get("seeds", ["/"])]
    print(f"[{name}] PŘÍPRAVA FRONTY: ukládám {len(seeds)} výchozích stránek.", flush=True)
    retry_locked(add_urls, db, name, [(u, None) for u in seeds])
    with write_tx(db):
        db.executemany(
            "UPDATE scrape_queue SET status='pending',attempts=0,last_error='' "
            "WHERE source=? AND url=?",
            [(name, u) for u in seeds],
        )

    # During an explicit full Tellows refresh, rebuild missing queue entries
    # from the source URLs already stored in source_records. This guarantees
    # that every known Tellows profile is refreshed even if an older run left
    # its queue row missing.
    if name == "tellows" and max_age_days <= 0:
        known_urls = []
        for row in db.execute(
            "SELECT number,source_url FROM source_records "
            "WHERE source='tellows' AND source_url<>''"
        ):
            number, country = extract_number(row["source_url"], pattern)
            if number and country == cfg.get("lookup_country"):
                known_urls.append((row["source_url"], row["number"]))
        if known_urls:
            retry_locked(add_urls, db, name, known_urls)
            print(f"[{name}] ÚPLNÁ OBNOVA: do fronty doplněno "
                  f"{len(known_urls)} uložených profilů.", flush=True)

    print(f"[{name}] PŘÍPRAVA FRONTY: kontroluji stáří uložených záznamů.", flush=True)
    refreshed = retry_locked(refresh_known_urls, db, name, pattern, max_age_days)
    print(f"[{name}] PŘÍPRAVA FRONTY: znovu zařazeno {refreshed} URL.", flush=True)
    # Historické sitemap se záměrně neprocházejí: některé obsahují miliony
    # starých detailů. Nové URL získáváme ze seed/listing a latest stránek.
    if cfg.get("wp_api"):
        wp_api_enqueue(db, name, fetcher, cfg)
    looked = retry_locked(enqueue_lookup, db, name)
    print(f"[{name}] Fronta připravena: seed {len(seeds)}, znovu zařazeno URL {refreshed} "
          f"(seznamy + detaily starší než {max_age_days} dní), "
          f"z čísel v DB nově {looked}. Historické sitemap se neprocházejí.", flush=True)
    return True



# ---------------------------------------------------------------- nejnovější čísla

URL_RE = re.compile(r"https?://[^\s<>\"'\)\]]+")


def latest_urls(name, html, page_url):
    """Detailní URL čísel ze stránky/feedu v pořadí, v jakém je web uvádí."""
    cfg = SITES[name]
    host = urlparse(cfg["base"]).netloc
    cands = []
    soup = parse_document(html)
    for a in soup.find_all("a", href=True):
        cands.append(urljoin(page_url, a["href"]))
    # JSON (WordPress REST API) escapuje lomítka jako \/ .
    flat = (html or "").replace("\\/", "/")
    cands += [html_lib.unescape(u).rstrip(".,;") for u in URL_RE.findall(flat)]
    out = {}
    for url in cands:
        url = url.split("#")[0]
        parsed = urlparse(url)
        match = re.match(cfg["num_re"], unquote(parsed.path))
        # Do not request malformed detail URLs (for example a Czech number
        # with the country prefix duplicated as +420420...). The queue insert
        # already rejects these; filter them here too so latest-pass counts
        # represent only valid phone numbers.
        if parsed.netloc == host and match and normalize(match.group(1))[0]:
            out.setdefault(url, None)
    return list(out)


def preserve_tellows_history(db, record, parser):
    """Keep Tellows comments already captured from the homepage when a profile refresh has none."""
    if record.get("source") != "tellows":
        return
    row = db.execute(
        "SELECT source_data_json FROM source_records WHERE source=? AND number=?",
        ("tellows", record["number"]),
    ).fetchone()
    if not row:
        return
    try:
        previous = json.loads(row["source_data_json"] or "{}")
    except (TypeError, ValueError):
        previous = {}
    previous_comments = previous.get("tellows_comments") or []
    if not previous_comments:
        return

    source_data = record.setdefault("source_data", {})
    current_comments = source_data.get("tellows_comments") or []
    if hasattr(parser, "merge_comments"):
        source_data["tellows_comments"] = parser.merge_comments(
            current_comments, previous_comments
        )
    else:
        source_data["tellows_comments"] = current_comments or previous_comments

    # A profile refresh must not erase the review count or extraction status
    # already obtained from a verified homepage review card.
    previous_count = previous.get("tellows_review_count")
    current_count = source_data.get("tellows_review_count")
    counts = [value for value in (previous_count, current_count)
              if isinstance(value, int) and value >= 0]
    if counts:
        source_data["tellows_review_count"] = max(counts)

    if not current_comments:
        previous_status = previous.get("tellows_comments_status")
        if previous_status and str(previous_status).startswith("extracted"):
            source_data["tellows_comments_status"] = previous_status
        else:
            source_data["tellows_comments_status"] = "extracted_previous_snapshot"


def build_record(name, cfg, parser, url, html, hint=None):
    number, country = extract_number(url, cfg["num_re"])
    if not number:
        return None
    # Tellows parser needs the exact profile URL to identify the current number
    # even when the page title/canonical metadata is absent or changed.
    parse_hint = url if name == "tellows" else hint
    parsed = parser.parse_detail(html, parse_hint)
    source_data = parsed.get("source_data") or {}
    presentation = build_presentation(
        parsed.get("category"), parsed.get("company"), parsed.get("source_label"),
        parsed.get("category_source"), source_data,
    )
    return {
        "number": number, "country": country or "",
        "company": parsed.get("company") or "",
        "category": normalize_category(parsed.get("category")),
        "source_category": parsed.get("category") or "unknown",
        "source_label": parsed.get("source_label") or "",
        "category_source": parsed.get("category_source") or "",
        "source": name, "url": url, "title": parsed.get("title") or "",
        "sample": (parsed.get("text") or "")[:400],
        "source_data": source_data,
        "presentation": presentation,
        "fetched_at": now(),
    }


