#!/usr/bin/env python3
"""HTML adapters for concert-history sources used by the K&F collector."""
from __future__ import annotations

import json
import re
import time
from datetime import date, datetime
from urllib.parse import parse_qs, unquote, urljoin, urlsplit

import requests
from bs4 import BeautifulSoup

USER_AGENT = "KF-Historical-Collector/2.0 (+https://7x.wz.cz/_kf/)"
TIMEOUT = 22
MAX_PAGE_BYTES = 3_000_000
TODAY = date.today()
ALLOW_FUTURE_EVENTS = False


def country_code(value: str, fallback: str = "") -> str:
    raw = re.sub(r"\s+", " ", (value or "").strip()).casefold()
    mapping = {
        "čr": "CZ", "česko": "CZ", "česká republika": "CZ", "czechia": "CZ",
        "czech republic": "CZ", "slovensko": "SK", "slovenská republika": "SK",
        "slovakia": "SK", "germany": "DE", "německo": "DE", "poland": "PL",
        "polsko": "PL", "austria": "AT", "rakousko": "AT", "hungary": "HU",
        "maďarsko": "HU",
    }
    if re.fullmatch(r"[a-z]{2}", raw):
        return raw.upper()
    return mapping.get(raw, fallback.upper())


def parse_date(value: str) -> tuple[str, str]:
    text = (value or "").strip()
    iso = re.search(r"(?<!\d)(20\d{2})-(\d{1,2})-(\d{1,2})(?!\d)", text)
    if iso:
        try:
            d = date(int(iso.group(1)), int(iso.group(2)), int(iso.group(3)))
            return d.isoformat(), ""
        except ValueError:
            return "", ""
    match = re.search(r"(?<!\d)(\d{1,2})\.\s*(\d{1,2})\.\s*(20\d{2})(?!\d)", text)
    if not match:
        return "", ""
    try:
        d = date(int(match.group(3)), int(match.group(2)), int(match.group(1)))
        return d.isoformat(), ""
    except ValueError:
        return "", ""


def clean_url(url: str, base: str = "") -> str:
    absolute = urljoin(base, (url or "").strip())
    p = urlsplit(absolute)
    if p.scheme not in ("http", "https") or not p.hostname:
        return ""
    return p._replace(fragment="").geturl()[:500]


def fetch_html(session: requests.Session, url: str) -> tuple[str, str]:
    try:
        response = session.get(url, timeout=TIMEOUT, allow_redirects=True, stream=True)
        if response.status_code != 200:
            status = str(response.status_code)
            response.close()
            return "", status
        content_type = response.headers.get("Content-Type", "").lower()
        if "html" not in content_type and "xhtml" not in content_type:
            response.close()
            return "", "not_html"
        chunks, size = [], 0
        for chunk in response.iter_content(65536):
            size += len(chunk)
            if size > MAX_PAGE_BYTES:
                break
            chunks.append(chunk)
        response.close()
        encoding = response.encoding or "utf-8"
        return b"".join(chunks).decode(encoding, errors="replace"), "ok"
    except requests.RequestException as exc:
        return "", "network:" + str(exc)[:160]


def _text(node) -> str:
    return re.sub(r"\s+", " ", node.get_text(" ", strip=True)) if node else ""


def _walk_json(value):
    if isinstance(value, list):
        for item in value:
            yield from _walk_json(item)
    elif isinstance(value, dict):
        yield value
        for key in ("@graph", "mainEntity", "itemListElement", "events", "event"):
            if key in value:
                yield from _walk_json(value[key])


def _first(value) -> str:
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, dict):
        return str(value.get("name") or value.get("text") or "").strip()
    if isinstance(value, list):
        for item in value:
            result = _first(item)
            if result:
                return result
    return ""

def _performer_bands(value, fallback: dict) -> list[dict]:
    """Return all named performers; only assign a country when the source supports it."""
    values = value if isinstance(value, list) else [value]
    result, seen = [], set()
    fallback_name = str(fallback.get("name") or "").strip()
    for item in values:
        name = _first(item)
        key = name.casefold()
        if not name or key in seen:
            continue
        seen.add(key)
        country = ""
        if key == fallback_name.casefold():
            country = fallback.get("country", "")
        elif isinstance(item, dict):
            address = item.get("address") or {}
            if isinstance(address, dict):
                country = country_code(_first(address.get("addressCountry")))
            country = country or country_code(str(item.get("country_iso2") or item.get("country") or ""))
        result.append({"name": name[:255], "country_iso2": country})
    if fallback_name and fallback_name.casefold() not in seen:
        result.append({"name": fallback_name[:255], "country_iso2": fallback.get("country", "")})
    return result


def extract_jsonld(html: str, page_url: str, band: dict) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    result = []
    for script in soup.select('script[type="application/ld+json"]'):
        try:
            data = json.loads(script.string or script.get_text())
        except (ValueError, TypeError):
            continue
        for obj in _walk_json(data):
            types = obj.get("@type", [])
            if isinstance(types, str):
                types = [types]
            types = {str(t).rsplit("/", 1)[-1].casefold() for t in types}
            if not types.intersection({"event", "musicevent", "festival"}):
                continue
            start = str(obj.get("startDate") or "")
            event_date, _ = parse_date(start)
            if not event_date or (not ALLOW_FUTURE_EVENTS and event_date > TODAY.isoformat()):
                continue
            loc = obj.get("location") or {}
            if isinstance(loc, list):
                loc = loc[0] if loc else {}
            address = loc.get("address") or {} if isinstance(loc, dict) else {}
            if isinstance(address, str):
                address_text, city, country = address, "", ""
            elif isinstance(address, dict):
                address_text = str(address.get("streetAddress") or "")
                city = str(address.get("addressLocality") or address.get("addressRegion") or "")
                country = country_code(_first(address.get("addressCountry")), band.get("country", ""))
            else:
                address_text, city, country = "", "", ""
            geo = loc.get("geo") or {} if isinstance(loc, dict) else {}
            venue_name = _first(loc.get("name")) if isinstance(loc, dict) else ""
            venue = None
            if venue_name and city and country:
                venue = {"name": venue_name[:120], "city": city[:120], "country_iso2": country,
                         "address": address_text[:255]}
                if isinstance(geo, dict):
                    try:
                        venue["lat"], venue["lng"] = float(geo["latitude"]), float(geo["longitude"])
                    except (KeyError, TypeError, ValueError):
                        pass
            if not city or not country:
                continue
            event_url = clean_url(str(obj.get("url") or page_url), page_url)
            result.append({
                "event": {
                    "name": _first(obj.get("name"))[:160],
                    "type": "festival" if "festival" in types else "concert",
                    "date_from": event_date,
                    "date_to": parse_date(str(obj.get("endDate") or ""))[0] or event_date,
                    "time_start": re.search(r"T(\d{2}:\d{2})", start).group(1) if re.search(r"T(\d{2}:\d{2})", start) else "",
                    "city": city[:120], "country_iso2": country,
                    "description": BeautifulSoup(str(obj.get("description") or ""), "html.parser").get_text(" ", strip=True)[:5000],
                    "www": event_url[:300], "price": "",
                },
                "venue": venue, "source_url": event_url[:255], "source_domain": urlsplit(event_url).hostname or "",
                "bands": _performer_bands(obj.get("performer"), band),
            })
    return result


def _bandzone_profile(url: str) -> str:
    p = urlsplit(url)
    match = re.match(r"^/(?:[a-z0-9_-]+)", p.path, re.I)
    if not match:
        return ""
    slug = match.group(0)
    if slug in ("/koncerty", "/kapely", "/kluby", "/hledani"):
        return ""
    return "https://bandzone.cz" + slug


def discover_bandzone_archives(session: requests.Session, profile_url: str, year_from: int, year_to: int) -> list[tuple[str, str]]:
    profile = _bandzone_profile(profile_url)
    if not profile:
        return []
    pages = []
    for year in range(year_from, year_to + 1):
        pages.append(("bandzone", f"{profile}?at=gig&gy={year}"))
    return pages


def extract_bandzone(html: str, page_url: str, band: dict) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    result = []
    seen = set()
    for time_node in soup.select("time[datetime], time[data-date], [data-start-date]"):
        raw_date = time_node.get("datetime") or time_node.get("data-date") or time_node.get("data-start-date") or ""
        event_date, _ = parse_date(raw_date)
        if not event_date or (not ALLOW_FUTURE_EVENTS and event_date > TODAY.isoformat()):
            continue
        container = time_node
        for _ in range(5):
            if container.parent:
                container = container.parent
            anchors = [a for a in container.select("a[href]") if _text(a)]
            if anchors:
                break
        if not anchors:
            continue
        anchor = max(anchors, key=lambda a: len(_text(a)))
        event_url = clean_url(anchor.get("href", ""), page_url) or page_url
        context = _text(container)
        anchor_text = _text(anchor)
        combined = " ".join(x for x in (anchor.get("title", ""), anchor.get("data-title", ""), anchor_text, context) if x)
        if band["name"].casefold() not in combined.casefold():
            continue
        marker = re.search(r",\s*([^,]{2,70}),\s*(ČR|Česko|Slovensko|Slovakia|Czechia)(?:\s|$)", combined, re.I)
        city = marker.group(1).strip() if marker else ""
        country = country_code(marker.group(2), band.get("country", "")) if marker else band.get("country", "")
        if not city:
            # Fallback to the last location-like segment before the country marker.
            marker = re.search(r"\b([^,]{2,70}),\s*(ČR|Česko|Slovensko)\b", combined, re.I)
            if marker:
                city = marker.group(1).strip()
                country = country_code(marker.group(2), band.get("country", ""))
        if not city or not country:
            continue
        title = anchor.get("title") or anchor.get("data-title") or ""
        if not title:
            title = re.sub(r"^.{0,30}?\b\d{1,2}\b\s+", "", anchor_text).strip()
            title = re.sub(r"\s+", " ", title)[:160]
        key = (event_date, city.casefold(), event_url)
        if key in seen:
            continue
        seen.add(key)
        result.append({
            "event": {"name": title[:160] or band["name"], "type": "concert",
                      "date_from": event_date, "date_to": event_date, "time_start": "",
                      "city": city[:120], "country_iso2": country, "description": "",
                      "www": event_url[:300], "price": ""},
            "venue": None, "source_url": event_url[:255],
            "source_domain": "bandzone.cz",
            "bands": [{"name": band["name"], "country_iso2": band.get("country", "")}],
        })
    return result


def extract_darkzin(html: str, page_url: str, band: dict) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    result = []
    heading = None
    for node in soup.find_all(["h1", "h2", "h3", "h4"]):
        if "archiv událostí" in _text(node).casefold() or "archiv udalosti" in _text(node).casefold():
            heading = node
            break
    tables = []
    if heading:
        for node in heading.find_all_next(["table", "h2", "h3", "h4"]):
            if node.name in ("h2", "h3", "h4"):
                break
            if node.name == "table":
                tables.append(node)
    if ALLOW_FUTURE_EVENTS or not tables:
        tables = soup.find_all("table")
    for table in tables:
        for row in table.select("tr"):
            cells = row.find_all(["td", "th"], recursive=False)
            if len(cells) < 4:
                continue
            date_from, _ = parse_date(_text(cells[0]))
            if not date_from or (not ALLOW_FUTURE_EVENTS and date_from > TODAY.isoformat()):
                continue
            title = _text(cells[1])
            venue_name = _text(cells[2])
            city = _text(cells[3])
            country_text = _text(cells[4]) if len(cells) > 4 else band.get("country", "")
            country = country_code(country_text, band.get("country", ""))
            if not title or not city or not country:
                continue
            anchor = cells[1].find("a", href=True) or cells[0].find("a", href=True)
            event_url = clean_url(anchor.get("href", ""), page_url) if anchor else page_url
            venue_anchor = cells[2].find("a", href=True)
            venue = None
            if venue_name:
                venue = {"name": venue_name[:120], "city": city[:120], "country_iso2": country}
                # Darkzin often gives only a venue name; API will keep it as a candidate, not force-create.
            result.append({
                "event": {"name": title[:160], "type": "festival" if "fest" in title.casefold() else "concert",
                          "date_from": date_from, "date_to": date_from, "time_start": "",
                          "city": city[:120], "country_iso2": country, "description": "",
                          "www": event_url[:300], "price": ""},
                "venue": venue, "source_url": event_url[:255],
                "source_domain": "darkzin.cz",
                "bands": [{"name": band["name"], "country_iso2": band.get("country", "")}],
            })
    return result


def extract_festivaly(html: str, page_url: str, band: dict) -> list[dict]:
    """Best-effort parser for Festivaly.eu performer archives and event cards."""
    soup = BeautifulSoup(html, "html.parser")
    result = []
    for node in soup.select("article, tr, li, .event, .event-item, .event-card, .list-item"):
        text = _text(node)
        if not text or band["name"].casefold() not in text.casefold():
            continue
        event_date, _ = parse_date(text)
        if not event_date or (not ALLOW_FUTURE_EVENTS and event_date > TODAY.isoformat()):
            continue
        anchors = [a for a in node.select("a[href]") if _text(a)]
        if not anchors:
            continue
        anchor = max(anchors, key=lambda a: len(_text(a)))
        title = _text(anchor)
        if len(title) < 3 or title.casefold() == band["name"].casefold():
            continue
        # The archive card commonly exposes venue, city and country in adjacent text.
        parts = [_text(x) for x in node.find_all(["span", "div", "td", "p"]) if _text(x)]
        city, country = "", band.get("country", "")
        for part in parts:
            if part.casefold() in ("česko", "česká republika", "slovensko", "slovakia"):
                country = country_code(part, country)
                break
        if not city:
            for part in reversed(parts):
                if part != title and len(part) <= 100 and not re.search(r"\d{1,2}\.\s*\d{1,2}\.\s*20\d{2}", part):
                    city = part
                    break
        if not city:
            continue
        event_url = clean_url(anchor.get("href", ""), page_url) or page_url
        result.append({
            "event": {"name": title[:160], "type": "festival" if "fest" in title.casefold() else "concert",
                      "date_from": event_date, "date_to": event_date, "time_start": "",
                      "city": city[:120], "country_iso2": country, "description": "",
                      "www": event_url[:300], "price": ""},
            "venue": None, "source_url": event_url[:255], "source_domain": "festivaly.eu",
            "bands": [{"name": band["name"], "country_iso2": band.get("country", "")}],
        })
    return result


def discover_profile_urls(session: requests.Session, band_name: str, engines=("google", "bing", "duckduckgo")) -> tuple[list[str], dict]:
    """Search fallback chain. A blocked engine is skipped for the rest of this run."""
    queries = [
        f'"{band_name}" site:bandzone.cz',
        f'"{band_name}" site:darkzin.cz/shlednute-kapely',
        f'"{band_name}" site:festivaly.eu/interpreti',
        f'"{band_name}" koncerty festivaly koncert archive',
    ]
    found, seen = [], set()
    stats = {"queries": 0, "engine_blocked": [], "results": 0}
    blocked = set()
    headers = {"User-Agent": USER_AGENT, "Accept-Language": "cs-CZ,cs;q=0.9,en;q=0.7"}
    for query in queries:
        got = []
        for engine in engines:
            if engine in blocked:
                continue
            try:
                if engine == "google":
                    response = session.get("https://www.google.com/search", params={"q": query, "num": 10, "hl": "cs", "filter": "0"}, headers=headers, timeout=TIMEOUT)
                    if response.status_code in (403, 429):
                        blocked.add(engine); stats["engine_blocked"].append(engine); continue
                    if response.status_code != 200:
                        continue
                    page = BeautifulSoup(response.text, "html.parser")
                    links = [a.get("href", "") for a in page.select("div.MjjYud a[href], div.g a[href]")]
                elif engine == "bing":
                    response = session.get("https://www.bing.com/search", params={"q": query, "count": 10}, headers=headers, timeout=TIMEOUT)
                    if response.status_code in (403, 429):
                        blocked.add(engine); stats["engine_blocked"].append(engine); continue
                    if response.status_code != 200:
                        continue
                    page = BeautifulSoup(response.text, "html.parser")
                    links = [a.get("href", "") for a in page.select("li.b_algo h2 a[href], #b_results a[href]")]
                else:
                    response = session.get("https://html.duckduckgo.com/html/", params={"q": query}, headers=headers, timeout=TIMEOUT)
                    if response.status_code in (403, 429):
                        blocked.add(engine); stats["engine_blocked"].append(engine); continue
                    if response.status_code != 200:
                        continue
                    page = BeautifulSoup(response.text, "html.parser")
                    links = [a.get("href", "") for a in page.select("a.result__a[href], a[data-testid='result-title-a'][href]")]
                for href in links:
                    href = unquote(href)
                    if "duckduckgo.com/l/?" in href:
                        href = parse_qs(urlsplit(href).query).get("uddg", [""])[0]
                    if href.startswith("/url?"):
                        href = parse_qs(urlsplit(href).query).get("q", [""])[0]
                    url = clean_url(href)
                    host = urlsplit(url).hostname or ""
                    if not url or host.endswith(("google.com", "bing.com", "duckduckgo.com")):
                        continue
                    if url not in seen:
                        seen.add(url); found.append(url); got.append(url)
                stats["queries"] += 1
                if got:
                    break
            except requests.RequestException:
                continue
            time.sleep(0.9)
        stats["results"] += len(got)
    return found, stats


def source_kind(url: str) -> str:
    host = (urlsplit(url).hostname or "").lower().removeprefix("www.")
    if host == "bandzone.cz":
        return "bandzone"
    if host == "darkzin.cz" or host.endswith(".darkzin.cz"):
        return "darkzin"
    if host == "festivaly.eu":
        return "festivaly"
    return "generic"


def source_pages(profile_urls: list[str], year_from: int, year_to: int) -> list[tuple[str, str]]:
    pages = []
    seen = set()
    for url in profile_urls:
        kind = source_kind(url)
        candidates = []
        if kind == "bandzone":
            candidates = discover_bandzone_archives(None, url, year_from, year_to)
        elif kind == "darkzin":
            candidates = [(kind, url)]
        elif kind == "festivaly":
            candidates = [(kind, url)]
        else:
            candidates = [(kind, url)]
        for source, page in candidates:
            if page not in seen:
                seen.add(page); pages.append((source, page))
    return pages


def extract_page(kind: str, html: str, url: str, band: dict) -> list[dict]:
    result = extract_jsonld(html, url, band)
    if kind == "bandzone":
        result.extend(extract_bandzone(html, url, band))
    elif kind == "darkzin":
        result.extend(extract_darkzin(html, url, band))
    elif kind == "festivaly":
        result.extend(extract_festivaly(html, url, band))
    return result


def make_session() -> requests.Session:
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml"})
    return session
