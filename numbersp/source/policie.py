"""Sběr telefonních čísel z oficiálních upozornění institucí."""
from __future__ import annotations

import re
import time
from datetime import datetime
from html.parser import HTMLParser
from urllib.parse import parse_qs, urlencode, urljoin, urlparse, urlunparse

import db
from base import Rec, classify_text
from normalize import find_numbers

POLICE_NAME = "Policie ČR"
POLICE_ROOTS = (
    "https://policie.gov.cz/kyberkriminalita/",
    "https://policie.gov.cz/kyberkriminalita/clanky",
    "https://policie.gov.cz/kyberkriminalita/bezpecne-v-online-2",
    "https://policie.gov.cz/kyberkriminalita/podvodne-telefonaty",
    "https://policie.gov.cz/kyberkriminalita/vishing",
    "https://policie.gov.cz/kyberkriminalita/falesny-banker-a-policista",
    "https://policie.gov.cz/kyberkriminalita/podvody-v-digitalnim-svete",
    "https://policie.gov.cz/kyberkriminalita/seniori---online-podvody-a-kyberkriminalita",
)
RELEVANT = re.compile(
    r"podvod|podvodn|vishing|smishing|phishing|spoof|falešn|kyberkriminal|"
    r"telefon|telefonát|sms|bank|investič|plateb|pachatel|volal|volaj",
    re.I,
)
SKIP_PATH = re.compile(
    r"/(kontakty|kontakt|socialni-site|ochrana-osobnich-udaju|"
    r"mapa-stranek|vyhledavani|sluzebni-pomery)(/|$)", re.I
)
DATE_RE = re.compile(r"(?:Publikováno|Zveřejněno|Aktualizace)\s*:?\s*(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})", re.I)
CZECH_DATE_RE = re.compile(r"(?:Publikováno|Zveřejněno|Aktualizace)\s*:?\s*(\d{1,2})\.\s*(ledna|února|března|dubna|května|června|července|srpna|září|října|listopadu|prosince)\s+(\d{4})", re.I)
CZECH_MONTHS = {name: index for index, name in enumerate(("", "ledna", "února", "března", "dubna", "května", "června", "července", "srpna", "září", "října", "listopadu", "prosince")) if name}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text = []
        self.links = []
        self._link = None
        self._skip = 0
        self.meta = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("script", "style", "noscript", "svg"):
            self._skip += 1
        if tag == "meta":
            key = (attrs.get("property") or attrs.get("name") or "").lower()
            value = attrs.get("content", "").strip()
            if key and value:
                self.meta[key] = value
        if tag == "a" and attrs.get("href"):
            self._link = [attrs["href"], []]

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self._skip:
            self._skip -= 1
        if tag == "a" and self._link:
            self.links.append((self._link[0], " ".join(self._link[1]).strip()))
            self._link = None

    def handle_data(self, data):
        if self._skip:
            return
        value = re.sub(r"\s+", " ", data).strip()
        if not value:
            return
        self.text.append(value)
        if self._link is not None:
            self._link[1].append(value)


def parse_date(value):
    if not value:
        return None
    value = value.strip()
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return int(dt.timestamp())
    except ValueError:
        pass
    match = DATE_RE.search(value)
    if match:
        day, month, year = map(int, match.groups())
    else:
        czech = CZECH_DATE_RE.search(value)
        if czech:
            day = int(czech.group(1))
            month = CZECH_MONTHS[czech.group(2).lower()]
            year = int(czech.group(3))
        else:
            numeric = re.search(r"(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})", value)
            if not numeric:
                return None
            day, month, year = map(int, numeric.groups())
    try:
        return int(datetime(year, month, day).timestamp())
    except ValueError:
        return None


def parse_page(html, url):
    parser = PageParser()
    parser.feed(html)
    text = re.sub(r"\s+", " ", " ".join(parser.text)).strip()
    title = parser.meta.get("og:title") or parser.meta.get("twitter:title")
    if not title:
        match = re.search(r"<h1\b[^>]*>(.*?)</h1>", html, re.I | re.S)
        if match:
            title = re.sub(r"<[^>]+>", " ", match.group(1))
            title = re.sub(r"\s+", " ", title).strip()
    if not title:
        title = parser.meta.get("title") or urlparse(url).path.rsplit("/", 1)[-1]
    published = (
        parser.meta.get("article:published_time")
        or parser.meta.get("datepublished")
        or parser.meta.get("dc.date")
        or ""
    )
    if not published:
        published = text[:500]
    links = []
    for href, label in parser.links:
        absolute = urljoin(url, href)
        parsed = urlparse(absolute)
        if parsed.scheme not in ("http", "https") or parsed.netloc.lower() != "policie.gov.cz":
            continue
        if SKIP_PATH.search(parsed.path) or parsed.path.lower().endswith(
            (".jpg", ".jpeg", ".png", ".gif", ".pdf", ".doc", ".docx", ".zip")
        ):
            continue
        if parsed.path.rstrip("/") == urlparse(url).path.rstrip("/"):
            continue
        if len(parsed.path.strip("/").split("/")) < 2:
            continue
        links.append((urlunparse(parsed._replace(query="", fragment="")), label))
    return title, text, parse_date(published), links


ATTACK_NUMBER_CONTEXT = re.compile(
    r"(?:podvodník|pachatel|útočník).{0,100}(?:volal|volá|kontaktoval|telefonoval)|"
    r"(?:volal|volali|kontaktoval|telefonoval|ozval se).{0,80}z (?:telefonního )?čísla|"
    r"(?:telefonní )?číslo.{0,60}(?:podvodníka|pachatele|útočníka)",
    re.I,
)
OFFICIAL_NUMBER_CONTEXT = re.compile(
    r"kontaktujte|zavolejte|volejte|tísňová linka|linka 158|ústředna|"
    r"telefon:\s|tel\.\s",
    re.I,
)


def extract_attacker_numbers(text):
    """Vrátí pouze čísla výslovně spojená s voláním pachatele/útočníka."""
    found = []
    for number, start, end in find_numbers(text):
        context = text[max(0, start - 110):min(len(text), end + 90)]
        if ATTACK_NUMBER_CONTEXT.search(context) and not OFFICIAL_NUMBER_CONTEXT.search(context):
            found.append((number, context[:220]))
    return found


def _page_url(root, page):
    parsed = urlparse(root)
    query = parse_qs(parsed.query)
    query["page"] = [str(page)]
    query["pageSize"] = ["24"]
    return urlunparse(parsed._replace(query=urlencode(query, doseq=True)))


def _article_candidate(url, label):
    path = urlparse(url).path.lower()
    if not path.startswith("/"):
        return False
    if path.rstrip("/") in {urlparse(x).path.rstrip("/") for x in POLICE_ROOTS}:
        return False
    if path.startswith("/kyberkriminalita/"):
        return len(path.strip("/").split("/")) >= 2
    # Články z krajských ředitelství mohou být vypsané v archivu kyberkriminality.
    return len(path.strip("/").split("/")) >= 2 and len(label) >= 8


def _crawl_police(http, full, max_items=None, first_page_html=None):
    seen_pages, candidates = set(), {}
    roots = POLICE_ROOTS if full else POLICE_ROOTS[:3]
    total_roots = len(roots)
    for root_index, root in enumerate(roots, 1):
        page_count = 1 if not full else 200
        empty_pages = 0
        for page in range(1, page_count + 1):
            listing_url = root if page == 1 else _page_url(root, page - 1)
            if listing_url in seen_pages:
                continue
            seen_pages.add(listing_url)
            if root_index == 1 and page == 1 and first_page_html is not None:
                html = first_page_html
            else:
                html = http.get(listing_url)
            _, _, _, links = parse_page(html, listing_url)
            before = len(candidates)
            for url, label in links:
                if _article_candidate(url, label):
                    candidates.setdefault(url, label)
            added = len(candidates) - before
            print(
                "[2/5] Archiv %d/%d, stránka %d | nalezeno odkazů: %d | celkem: %d"
                % (root_index, total_roots, page, added, len(candidates)),
                flush=True,
            )
            if len(candidates) == before:
                empty_pages += 1
            else:
                empty_pages = 0
            if not full or empty_pages >= 2:
                break
    ordered = list(candidates.items())
    if max_items:
        ordered = ordered[:max_items]
    return ordered, len(seen_pages)

def run_police(con, cfg, full=False, max_items=None):
    source_cfg = cfg.get("policie", {})
    http = _http(cfg, source_cfg)
    counts = {"numbers_added": 0, "numbers_updated": 0, "numbers_known": 0,
              "irrelevant": 0, "failed": 0}
    print("[1/5] Připojení k webu policie.gov.cz ...", flush=True)
    try:
        first_url = POLICE_ROOTS[0]
        first_html = http.get(first_url)
        print("[1/5] Připojení k webu policie.gov.cz ... OK", flush=True)
    except Exception as exc:
        counts["failed"] += 1
        print("[1/5] Připojení k webu policie.gov.cz ... CHYBA: %s: %s"
              % (type(exc).__name__, exc), flush=True)
        return counts

    print("[2/5] Načítání archivních stránek ...", flush=True)
    try:
        candidates, listing_pages = _crawl_police(
            http, full, max_items=max_items, first_page_html=first_html
        )
    except Exception as exc:
        counts["failed"] += 1
        print("Archiv Policie ČR nelze načíst; stav kontroly nebyl aktualizován: %s: %s"
              % (type(exc).__name__, exc), flush=True)
        return counts

    print("[2/5] Načítání archivních stránek ... OK", flush=True)
    print("      Stránek načteno: %d" % listing_pages, flush=True)
    print("      Nalezených oznámení: %d" % len(candidates), flush=True)
    print("[3/5] Kontrola jednotlivých oznámení ...", flush=True)
    print("[4/5] Kontrola detailních stránek ...", flush=True)
    latest = None
    for index, (url, label) in enumerate(candidates, 1):
        try:
            html = http.get(url)
            title, content, published_at, _ = parse_page(html, url)
            if not RELEVANT.search(title + " " + content):
                counts["irrelevant"] += 1
            else:
                for number, evidence in extract_attacker_numbers(content):
                    verdict = classify_text(title + " " + evidence, None, source_cfg)
                    if verdict == "unknown":
                        continue
                    result = db.add_logged(
                        con, cfg, "policie",
                        Rec(number, verdict, category=(title or label)[:60],
                            reported_at=published_at),
                    )
                    if result == "added":
                        counts["numbers_added"] += 1
                    elif result == "updated":
                        counts["numbers_updated"] += 1
                    elif result == "known":
                        counts["numbers_known"] += 1
            if published_at is not None:
                latest = published_at if latest is None else max(latest, published_at)
            if index % 10 == 0 or index == len(candidates):
                con.commit()
                print(
                    "      Zpracováno: %d / %d | nových: %d | aktualizováno: %d | známých: %d"
                    % (index, len(candidates), counts["numbers_added"],
                       counts["numbers_updated"], counts["numbers_known"]),
                    flush=True,
                )
        except Exception as exc:
            counts["failed"] += 1
            print("      CHYBA stránky: %s: %s" % (url, exc), flush=True)

    print("[5/5] Ukládání výsledků ...", flush=True)
    con.commit()
    checked_at = int(time.time())
    # Neúspěšné načtení některé stránky nesmí posunout úspěšný stav kontroly.
    if not counts["failed"]:
        db.set_institution_state(
            con, POLICE_NAME, checked_at=checked_at, success_at=checked_at,
            full_scan_at=checked_at if full else None,
            last_item_date=latest, pages_scanned=listing_pages,
        )
        print("[5/5] Ukládání výsledků ... OK", flush=True)
    else:
        print("[5/5] Výsledky uloženy, ale kontrola zůstává neúspěšná (%d chyb)"
              % counts["failed"], flush=True)
    print(
        "Policie ČR: dokončeno | stránky výpisů %d | oznámení %d | nová čísla %d | "
        "aktualizovaná %d | známá %d | nerelevantní %d | chyby %d"
        % (listing_pages, len(candidates), counts["numbers_added"],
           counts["numbers_updated"], counts["numbers_known"],
           counts["irrelevant"], counts["failed"]),
        flush=True,
    )
    return counts

def _http(cfg, source_cfg):
    from net import Http
    global_cfg = cfg.get("global", {})
    return Http(
        global_cfg.get("user_agent", "NUMBERSP/1.0 (+local research)"),
        delay=source_cfg.get("delay", 3.0),
        jitter=source_cfg.get("jitter", 2.0),
    )

# Zachování běžného rozhraní Source pro kompatibilitu s run.py.
from source.rss_police import Source
