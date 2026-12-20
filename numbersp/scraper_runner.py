"""Per-source scrape orchestration and persistent queue processing."""

try:
    from .scraper_core import *
    from .scraper_http import *
except ImportError:
    from scraper_core import *
    from scraper_http import *
try:
    from .scraper_discovery import *
    from .scraper_latest import *
except ImportError:
    from scraper_discovery import *
    from scraper_latest import *

def scrape_site(name, db, delay, target, max_age_days=7, auto_recheck=True,
                latest_every=60, watch=False, latest_limit=80, selected_categories=None):
    cfg = SITES[name]
    parser = get_parser(name)

    # Při obnovení běhu respektujeme uložený cooldown ještě před novým
    # načtením robots.txt; čekání přesto každých 120 s aktivně testuje web.
    state = db.execute("SELECT * FROM scrape_state WHERE source=?", (name,)).fetchone()
    if state and state["paused_until"] > timestamp():
        wait_for_source_resume(db, name)

    fetcher = SiteFetcher(cfg["base"], delay, db, name)
    if fetcher.robots is False:
        msg = f"Robots.txt nelze bezpečně ověřit ({fetcher.robots_status})"
        retry_locked(set_state, db, name, last_error=msg)
        print(f"{name}: {msg} - zdroj přeskočen", flush=True)
        return -1

    # Nejdřív se musí zkontrolovat nejnovější čísla. Starší frontu/sitemap
    # připravíme až po prvním průchodu nejnovějších.
    queue_prepared = False

    unknown_streak = 0
    new_here = 0
    updated_here = 0
    pages = 0
    forbidden = 0
    net_errors = 0
    rate_limit_hits = 0
    page_errors = 0
    parser_errors = 0
    reason = "dosažen limit detailů (--max)"
    list_pages = 0          # staženo seznamových stránek (bez čísla v URL)
    details = 0             # staženo detailů čísel = SKUTEČNĚ zkontrolováno
    changed = []            # (číslo, stará, nová kategorie)
    seen_urls = {}          # detailní URL viděné v odkazech během tohoto běhu (v pořadí)
    fetched_urls = set()
    rechecked = False
    next_latest = 0.0           # první průchod nejnovějších hned na začátku
    next_discovery = 0.0        # v nonstop režimu pravidelně znovu objevit nové URL
    latest_total = {"checked": 0, "new": 0, "changed": 0, "runs": 0}

    # --max je bezpečnostní limit stažených detailů pro všechny zdroje,
    # včetně lookup-only zdrojů. Známé záznamy se do limitu počítají také.
    # Díky tomu je i testovací běh předvídatelně krátký, když zdroj vrací známá čísla.
    while details < target:
        if latest_every and time.time() >= next_latest:
            latest_cap = latest_limit
            if target != float("inf"):
                latest_cap = min(latest_cap, max(0, int(target - details)))
            if latest_total["runs"] == 0:
                print(f"[{name}] KONTROLA NEJNOVEJSI", flush=True)
            res = latest_pass(db, name, fetcher, parser, latest_cap, unknown_streak,
                              selected_categories, new_here)
            unknown_streak = res.get("unknown_streak", unknown_streak)
            new_here += res["new"]
            updated_here += res["same"] + res["changed"]
            details += res["checked"]
            # Nejnovější průchod stahuje přímo detailní stránky mimo frontu.
            pages += res["checked"]
            latest_total["runs"] += 1
            for k in ("checked", "new", "changed"):
                latest_total[k] += res[k]
            next_latest = time.time() + latest_every * 60
        if not queue_prepared:
            # Příprava fronty může zahrnovat pomalé načítání sitemap.
            # I v nonstop režimu proto necháváme průběžný stav viditelný;
            # jinak terminál po přeskočení latest kontroly vypadá zamrzle.
            prepare_queue(db, name, fetcher, max_age_days)
            queue_prepared = True
            if watch and latest_every:
                next_discovery = time.time() + latest_every * 60
        # Po průchodu nejnovějších znovu ověř limit, než stáhneme další detail.
        if details >= target:
            reason = "dosažen limit zkontrolovaných detailů (--max)"
            break

        # Same order as before (never-fetched first, then oldest finished_at,
        # attempts, id), but the common case uses idx_queue_pick instead of
        # sorting every pending row of a multi-million-row queue per item.
        item = db.execute("""
            SELECT id,url,hint,attempts FROM scrape_queue
            WHERE source=? AND status='pending' AND finished_at=''
            ORDER BY attempts,id LIMIT 1
        """, (name,)).fetchone()
        if item is None:
            item = db.execute("""
                SELECT id,url,hint,attempts FROM scrape_queue
                WHERE source=? AND status='pending'
                ORDER BY finished_at,attempts,id LIMIT 1
            """, (name,)).fetchone()

        if item is None:
            promoted = retry_locked(promote_discovery_overflow, db, name)
            if promoted:
                print(f"[{name}] Z odložených odkazů zařazeno do aktivní fronty: {promoted}.",
                      flush=True)
                continue
            if cfg.get("wp_api") and wp_api_enqueue(db, name, fetcher, cfg):
                continue
            if retry_locked(enqueue_lookup, db, name):
                continue
            if auto_recheck and not rechecked and details == 0 and seen_urls:
                # Nic nebylo třeba stahovat (vše "čerstvé") -> projdi znovu čísla
                # z odkazů, které web ukázal, od první stránky seznamu.
                rechecked = True
                urls = list(seen_urls)
                n = 0
                for i in range(0, len(urls), 500):
                    chunk = urls[i:i + 500]
                    with write_tx(db):
                        cur = db.execute(
                            "UPDATE scrape_queue SET status='pending',attempts=0,"
                            "last_error='',finished_at='' WHERE source=? AND status='done' "
                            f"AND url IN ({','.join('?' * len(chunk))})", [name] + chunk)
                        n += cur.rowcount
                if not watch:
                    print(f"[{name}] Nic nového ke stažení - kontroluji znovu {n} čísel "
                          f"z odkazů na webu (od začátku).", flush=True)
                if n:
                    continue
            if watch and latest_every:
                # Kontrola nejnovějších čísel sama o sobě nestačí: některé
                # zdroje (např. cisloinfo) nemají samostatnou stránku novinek.
                # Po vyčerpání fronty proto pravidelně znovu načteme seed/listing
                # stránky a objevíme nová URL. Historie i uložená čísla zůstávají.
                now_ts = time.time()
                if now_ts >= next_discovery:
                    print(f"[{name}] Fronta je prázdná; znovu vyhledávám nové odkazy.", flush=True)
                    prepare_queue(db, name, fetcher, max_age_days)
                    next_discovery = time.time() + latest_every * 60
                    pending_after_discovery = db.execute(
                        "SELECT COUNT(*) FROM scrape_queue WHERE source=? AND status='pending'",
                        (name,),
                    ).fetchone()[0]
                    if pending_after_discovery:
                        print(f"[{name}] Objeveno / obnoveno čekajících URL: "
                              f"{pending_after_discovery}.", flush=True)
                        continue

                wake_at = min(next_latest, next_discovery)
                remaining = max(0, int(wake_at - time.time()))
                if remaining:
                    print(f"[{name}] Fronta prázdná; další hledání / kontrola za "
                          f"{remaining // 60} min {remaining % 60} s (Ctrl+C ukončí).",
                          flush=True)
                    time.sleep(min(30, remaining))
                continue
            reason = "fronta je prázdná (web už neodkazuje na další stránky)"
            break

        url, hint = item["url"], item["hint"]
        # Visible heartbeat before every network operation: a quiet terminal
        # must never look like a dead process while a request is in flight.
        number_hint, _country_hint = extract_number(url, cfg["num_re"])
        if watch:
            print(f"[{name} kontrola fronty] {number_hint or 'seznamová stránka'}",
                  flush=True)
        html, status, retry, error = fetch_with_recovery(fetcher, url, 'fronta')

        if status in RETRYABLE_HTTP_STATUSES:
            rate_limit_hits += 1
            wait = retry_delay(retry, rate_limit_hits)
            pause_source(db, name, timestamp() + wait, status, error)
            print(f"{name}: HTTP {status}, automatické pokračování po cooldownu.",
                  flush=True)
            wait_for_source_resume(db, name, fetcher)
            # Položka zůstala pending; po cooldownu se zkusí znovu tatáž URL.
            continue

        if html:
            rate_limit_hits = 0

        if error == "robots_disallowed":
            retry_locked(db.execute, """
                UPDATE scrape_queue SET status='skipped',last_error=?,finished_at=?
                WHERE id=?""", (error, now(), item["id"]))
            continue

        if error.startswith("net:"):
            net_errors += 1
            retry_locked(set_state, db, name, last_error=error)
            print(f"{name}: síť nedostupná ({error}); čekám 120 s a ověřuji "
                  "dostupnost. Položka zůstává ve frontě.", flush=True)
            pause_source(db, name, timestamp() + 120, 0, error)
            wait_for_source_resume(db, name, fetcher)
            # Žádný počet síťových chyb běh neukončí; zkusí se stejná URL znovu.
            continue
        net_errors = 0

        if status in (404, 410):
            retry_locked(db.execute, """
                UPDATE scrape_queue SET status='notfound',last_error=?,finished_at=?
                WHERE id=?""", (error, now(), item["id"]))
            forbidden = 0
            continue

        if error:
            if status in (401, 403):
                # 401/403 se nesmí po třech pokusech definitivně přesunout do
                # failed: po hodinové pauze musí být možné zkusit tutéž URL znovu.
                retry_locked(db.execute, """
                    UPDATE scrape_queue SET status='pending',last_error=?
                    WHERE id=?""", (error[:300], item["id"]))
                forbidden += 1
                retry_locked(set_state, db, name, last_status=status, last_error=error)
                if forbidden >= 3:
                    pause_source(db, name, timestamp() + 3600, status,
                                 "opakované 401/403; automatický nový pokus za 1 hodinu")
                    print(f"{name}: opakované {status}; čekám 1 hodinu a potom pokračuji.",
                          flush=True)
                    wait_for_source_resume(db, name, fetcher)
                    forbidden = 0
                continue

            page_errors += 1
            retry_locked(fail_item, db, item, error)
            retry_locked(set_state, db, name, last_status=status, last_error=error)
            continue

        forbidden = 0
        pages += 1
        fetched_urls.add(url)

        try:
            number, country = extract_number(url, cfg["num_re"])
            if cfg.get("lookup_only"):
                hinted_number = item["hint"] or ""
                national = hinted_number[4:] if hinted_number.startswith("+420") else ""
                url_number = re.match(cfg["num_re"], unquote(urlparse(url).path))
                if (len(national) != 9 or not national.isdigit()
                        or not url_number or url_number.group(1).lstrip("+") != national):
                    retry_locked(db.execute, """
                        UPDATE scrape_queue SET status='skipped',
                            last_error='invalid_lookup_number',finished_at=?
                        WHERE id=?""", (now(), item["id"]))
                    continue
                number, country = hinted_number, "CZ"
            if not number:
                list_pages += 1
                if list_pages % 25 == 0 and not watch:
                    print(f"[{name}] seznamů {list_pages}, zkontrolováno čísel {details}, "
                          f"nových {new_here}, změn kategorie {len(changed)}, "
                          f"unikátních čísel v odkazech {len(seen_urls)}", flush=True)
            if number:
                details += 1
                # Tellows profiles must receive their URL: their title format
                # varies and the URL is the authoritative number identity.
                parse_hint = url if name == "tellows" else hint
                parsed = parser.parse_detail(html, parse_hint)
                # Even pages without reviews contain useful source metadata
                # (score defaults, searches, company/location and explicit no-review state).
                # Persist them as a current source snapshot with category=unknown.
                record = {
                    "number": number,
                    "country": country or "",
                    "company": parsed.get("company") or "",
                    "category": parsed.get("category") or "unknown",
                    "source_label": parsed.get("source_label") or "",
                    "category_source": parsed.get("category_source") or "",
                    "source": name,
                    "url": url,
                    "title": parsed.get("title") or "",
                    "sample": (parsed.get("text") or "")[:400],
                    "source_data": parsed.get("source_data") or {},
                    "fetched_at": now(),
                }
                if name == "tellows":
                    preserve_tellows_history(db, record, parser)
                record["presentation"] = build_presentation(
                    record.get("category"), record.get("company"),
                    record.get("source_label"), record.get("category_source"),
                    record.get("source_data"),
                )
                is_new = retry_locked(save_record, db, record, selected_categories)
                should_save = is_new is not None
                unknown_streak = update_unknown_streak(unknown_streak, record.get("presentation"))
                old_cat, new_cat = record.pop("_old_category", None), record["category"]
                if not should_save and not watch:
                    print(f"[{name}] přeskočeno ukládání {number} ({new_cat}) podle filtru kategorií",
                          flush=True)
                if old_cat and new_cat != "unknown" and old_cat != new_cat:
                    changed.append((number, old_cat, new_cat))
                    if not watch:
                        print(f"[{name}] ZMĚNA KATEGORIE {number}: {old_cat} -> {new_cat}", flush=True)
                if is_new:
                    new_here += 1
                    shown = ((record.get("presentation") or {}).get("label")
                             if record["category"] == "unknown" else record["category"])
                    print(f"[{name} nové {new_here}" + (f"/{target}" if target != float("inf") else "")
                          + f"] {number} {shown or record['category']}",
                          flush=True)
                    if new_here % 200 == 0 and not watch:
                        print(f"Celkem v DB: {count_numbers(db)}", flush=True)
                elif should_save:
                    updated_here += 1
                if details % 100 == 0 and not watch:
                    print(f"[{name}] zkontrolováno detailů {details} (nových {new_here}, "
                          f"známých {updated_here}, změn kategorie {len(changed)})", flush=True)

                if should_save:
                    retry_locked(bump_state, db, name)
        except sqlite3.Error:
            raise
        except Exception as exc:
            parser_errors += 1
            msg = f"parser: {type(exc).__name__}: {exc}"
            print(f"{name}: {msg} ({url})", flush=True)
            retry_locked(fail_item, db, item, msg)
            continue

        try:
            links = parser.extract_links(html, url, cfg["num_re"])
            items = [(link, (data[1] if data else None)) for link, data in links.items()]
            for link in links:
                seen_urls.setdefault(link, None)
            items += [(lurl, None) for lurl in listing_links(html, url, name)]
            retry_locked(add_urls, db, name, items)
        except sqlite3.Error:
            raise
        except Exception as exc:
            print("Chyba extrakce odkazů:", exc, flush=True)

        retry_locked(db.execute, """
            UPDATE scrape_queue SET status='done',finished_at=?,last_error=''
            WHERE id=?""", (now(), item["id"]))

    retry_locked(update_source, db, name)
    pending = db.execute(
        "SELECT COUNT(*) FROM scrape_queue WHERE source=? AND status='pending'", (name,)
    ).fetchone()[0]
    fresh = 0
    skipped = [u for u in seen_urls if u not in fetched_urls]
    for i in range(0, len(skipped), 500):
        chunk = skipped[i:i + 500]
        fresh += db.execute(
            "SELECT COUNT(*) FROM scrape_queue WHERE source=? AND status='done' "
            f"AND url IN ({','.join('?' * len(chunk))})", [name] + chunk).fetchone()[0]
    print(f"[{name}] KONEC: {reason}.", flush=True)
    print(f"[{name}] SOUHRN: stažených stránek {pages} = seznamů {list_pages} + detailů čísel {details}.\n"
          f"    Skutečně zkontrolováno čísel: {details} "
          f"(nových {new_here}, už známých {updated_here}, změněná kategorie {len(changed)}).\n"
          f"    Čísel viděných v odkazech na webu: {len(seen_urls)}, z toho nestaženo "
          f"(zkontrolováno před méně než {max_age_days} dny): {fresh}.\n"
          f"    Ve frontě zbývá {pending}.", flush=True)
    if latest_every:
        print(f"    Kontroly nejnovějších (každých {latest_every:g} min): průchodů "
              f"{latest_total['runs']}, čísel {latest_total['checked']}, "
              f"nových {latest_total['new']}, změněná kategorie {latest_total['changed']}.",
              flush=True)
    for number, old, new in changed[:50]:
        print(f"    {number}: {old} -> {new}", flush=True)
    if page_errors or parser_errors:
        print(f"    CHYBY: HTTP/stránky {page_errors}, parser {parser_errors}.", flush=True)
        return -1
    return new_here


