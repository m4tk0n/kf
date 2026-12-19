"""Latest-number pass and latest-comment refresh logic."""

try:
    from .scraper_core import *
    from .scraper_http import *
except ImportError:
    from scraper_core import *
    from scraper_http import *
try:
    from .scraper_discovery import *
except ImportError:
    from scraper_discovery import *

def latest_pass(db, name, fetcher, parser, limit=80, unknown_streak=0, selected_categories=None):
    """Znovu zkontroluje čísla s nejnovějším příspěvkem/komentářem a opraví kategorii."""
    latest_pages = LATEST.get(name, [])
    if not latest_pages:
        print(f"[{name}] NEJNOVĚJŠÍ: přeskočeno (zdroj nemá nakonfigurovanou stránku nejnovějších čísel)",
              flush=True)
        return {"checked": 0, "new": 0, "same": 0, "changed": 0, "failed": 0, "seen": 0,
                "unknown_streak": unknown_streak}
    cfg = SITES[name]
    base = cfg["base"].rstrip("/")
    stats = {"checked": 0, "new": 0, "same": 0, "changed": 0, "failed": 0, "seen": 0,
             "unknown_streak": unknown_streak}
    urls = {}
    homepage_reports = {}
    for path in latest_pages:
        page = base + path
        html, status, retry, error = fetcher.get(page)
        if status in (429, 503):
            wait = retry_delay(retry, 1)
            pause_source(db, name, timestamp() + wait, status,
                         f"nejnovější stránka HTTP {status}")
            print(f"[{name}] NEJNOVĚJŠÍ: {page} HTTP {status}, cooldown {wait} s",
                  flush=True)
            wait_for_source_resume(db, name, fetcher)
            continue
        if not html:
            print(f"[{name}] NEJNOVĚJŠÍ: {page} nedostupné ({error or status})", flush=True)
            continue
        found = latest_urls(name, html, page)
        if name == "tellows" and hasattr(parser, "extract_latest_reports"):
            for national, reports in parser.extract_latest_reports(html, page).items():
                bucket = homepage_reports.setdefault(national, [])
                for report in reports:
                    if not any(
                        old.get("date") == report.get("date")
                        and old.get("text") == report.get("text")
                        for old in bucket
                    ):
                        bucket.append(report)
        print(f"[{name}] NEJNOVĚJŠÍ: {page} -> {len(found)} čísel", flush=True)
        for u in found:
            urls.setdefault(u, None)
    lookup_hints = {}
    if cfg.get("lookup_only"):
        # The Tellows homepage lists both Czech and foreign numbers. This
        # Czech source imports only Czech numbers; retain a canonical +420 hint
        # so the regular lookup queue can validate and refresh these URLs.
        for url in list(urls):
            number, country = extract_number(url, cfg["num_re"])
            if number and country == cfg.get("lookup_country"):
                lookup_hints[url] = number
            else:
                urls.pop(url, None)
    urls = list(urls)[:limit]
    stats["seen"] = len(urls)
    if not urls:
        print(f"[{name}] NEJNOVĚJŠÍ: na stránkách nebyla žádná čísla "
              f"(změnil se web nebo regex num_re?)", flush=True)
        return stats
    retry_locked(add_urls, db, name, [
        (u, lookup_hints.get(u)) for u in urls
    ])
    for index, url in enumerate(urls, 1):
        # latest_pass() performs detail requests before the regular queue starts.
        # Show a heartbeat here too, otherwise a slow request looks like a hang.
        print(
            f"[{name}] NEJNOVĚJŠÍ DETAIL {index}/{len(urls)}: {url}",
            flush=True,
        )
        html, status, retry, error = fetcher.get(url)
        if status in (429, 503):
            print(f"[{name}] NEJNOVĚJŠÍ: HTTP {status}, zbytek průchodu odložen", flush=True)
            break
        if not html:
            stats["failed"] += 1
            print(
                f"[{name}] NEJNOVĚJŠÍ DETAIL {index}/{len(urls)}: "
                f"bez obsahu (HTTP {status or '-'}; {error or 'bez odpovědi'})",
                flush=True,
            )
            continue
        try:
            record = build_record(name, cfg, parser, url, html)
            if not record:
                continue
            if name == "tellows":
                national = record["number"].lstrip("+")
                if national.startswith("420"):
                    national = national[3:]
                reports = homepage_reports.get(national, [])
                source_data = record.setdefault("source_data", {})
                profile_comments = source_data.get("tellows_comments") or []
                if hasattr(parser, "merge_comments"):
                    merged_comments = parser.merge_comments(profile_comments, reports)
                else:
                    merged_comments = profile_comments or reports
                source_data["tellows_comments"] = merged_comments
                if profile_comments and reports:
                    source_data["tellows_comments_status"] = "extracted_profile_and_homepage"
                elif profile_comments:
                    source_data["tellows_comments_status"] = "extracted_profile_history"
                elif reports:
                    source_data["tellows_comments_status"] = "extracted_homepage_latest"
                else:
                    source_data["tellows_comments_status"] = (
                        source_data.get("tellows_comments_status") or "no_comments_found"
                    )
                counts = [item.get("review_count") for item in reports
                          if item.get("review_count") is not None]
                if counts:
                    source_data["tellows_review_count"] = max(
                        [source_data.get("tellows_review_count") or 0] + counts
                    )
            is_new = retry_locked(save_record, db, record, selected_categories)
            if is_new is None:
                stats.setdefault("filtered", 0)
                stats["filtered"] += 1
        except sqlite3.Error:
            raise
        except Exception as exc:
            stats["failed"] += 1
            print(f"[{name}] NEJNOVĚJŠÍ: parser {type(exc).__name__}: {exc} ({url})", flush=True)
            continue
        stats["checked"] += 1
        old_cat, new_cat, number = record.pop("_old_category", None), record["category"], record["number"]
        if is_new:
            stats["new"] += 1
            shown = (record.get("presentation") or {}).get("label") if new_cat == "unknown" else new_cat
            print(f"[{name}]   + nové {number} {shown or new_cat}", flush=True)
        elif old_cat and new_cat != "unknown" and old_cat != new_cat:
            stats["changed"] += 1
            print(f"[{name}]   ~ ZMĚNA {number}: {old_cat} -> {new_cat}", flush=True)
        else:
            stats["same"] += 1
        retry_locked(db.execute,
                     "UPDATE scrape_queue SET status='done',finished_at=?,last_error='' "
                     "WHERE source=? AND url=?", (now(), name, url))
        if is_new is not None:
            retry_locked(bump_state, db, name)
        unknown_streak = update_unknown_streak(unknown_streak, record.get("presentation"))
        stats["unknown_streak"] = unknown_streak
        try:
            more = parser.extract_links(html, url, cfg["num_re"])
            retry_locked(add_urls, db, name, [(l, (d[1] if d else None)) for l, d in more.items()])
        except sqlite3.Error:
            raise
        except Exception:
            pass
    print(f"[{name}] NEJNOVĚJŠÍ HOTOVO: zkontrolováno {stats['checked']} z {stats['seen']} "
          f"(nových {stats['new']}, beze změny {stats['same']}, změněná kategorie "
          f"{stats['changed']}, chyb {stats['failed']})", flush=True)
    return stats


# ---------------------------------------------------------------- hlavní smyčka

