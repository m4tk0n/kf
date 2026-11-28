#!/usr/bin/env python3
"""K&F historical event collector. No LLM/API key beyond the protected K&F endpoint."""
from __future__ import annotations
import argparse, json, os, re, sys, time, unicodedata
from collections import defaultdict
from datetime import datetime
from urllib.parse import parse_qs, urlparse, urlsplit, urlunsplit
import requests
from bs4 import BeautifulSoup

USER_AGENT = "KF-Historical-Collector/1.0 (+https://7x.wz.cz/_kf/)"
SESSION = requests.Session()
SESSION.headers.update({"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml"})
TIMEOUT = 18
MAX_PAGE_BYTES = 2_500_000
YEAR_FROM, YEAR_TO = 2020, 2026

def api_url(path):
    return os.environ["KF_BASE_URL"].rstrip("/") + "/api/ai/" + path.lstrip("/")

def api(method, path, payload=None):
    headers = {"X-AI-Key": os.environ["AI_WRITE_KEY"], "Accept": "application/json"}
    if payload is not None: headers["Content-Type"] = "application/json"
    response = SESSION.request(method, api_url(path), headers=headers, json=payload, timeout=TIMEOUT)
    if response.status_code >= 400: raise RuntimeError(f"API {path}: HTTP {response.status_code}: {response.text[:400]}")
    return response.json()

def norm(value):
    value = unicodedata.normalize("NFKD", value or "")
    value = "".join(c for c in value if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", value).strip().casefold()

def country_code(value):
    if isinstance(value, dict): value = value.get("identifier") or value.get("name") or ""
    raw = str(value or "").strip().upper()
    if re.fullmatch(r"[A-Z]{2}", raw): return raw
    return {"CZECHIA":"CZ","CZECH REPUBLIC":"CZ","ČESKÁ REPUBLIKA":"CZ","CESKA REPUBLIKA":"CZ","ČESKO":"CZ","CESKO":"CZ",
            "SLOVAKIA":"SK","SLOVAK REPUBLIC":"SK","SLOVENSKÁ REPUBLIKA":"SK","SLOVENSKA REPUBLIKA":"SK","SLOVENSKO":"SK",
            "GERMANY":"DE","POLAND":"PL","AUSTRIA":"AT","HUNGARY":"HU"}.get(raw, "")

def fetch_html(url):
    try:
        r = SESSION.get(url, timeout=TIMEOUT, allow_redirects=True, stream=True)
        if r.status_code != 200 or "text/html" not in r.headers.get("Content-Type", "").lower():
            r.close(); return ""
        chunks, size = [], 0
        for chunk in r.iter_content(65536):
            size += len(chunk)
            if size > MAX_PAGE_BYTES: break
            chunks.append(chunk)
        r.close()
        return b"".join(chunks).decode(r.encoding or "utf-8", errors="replace")
    except requests.RequestException as exc:
        print(f"WARN fetch {url}: {exc}", file=sys.stderr); return ""

def search_pages(query, domains, limit=10):
    """Search the open web through Google; configured domains are extra hints, not a whitelist."""
    name = query.split('"')[1] if '"' in query else query
    queries = [
        f'"{name}" koncert',
        f'"{name}" koncerty',
        f'"{name}" festival',
        f'"{name}" live OR gig',
        f'"{name}" akce OR vystoupení',
        f'"{name}" 2020 OR 2021 OR 2022 OR 2023 OR 2024 OR 2025 OR 2026',
    ]
    # Known sources add extra targeted searches, but never restrict general Google results.
    queries.extend(f'"{name}" site:{domain}' for domain in domains)
    found, seen = [], set()
    blocked_hosts = {
        "google.com", "www.google.com", "accounts.google.com", "support.google.com",
        "policies.google.com", "webcache.googleusercontent.com",
    }
    for search_query in queries:
        try:
            response = SESSION.get(
                "https://www.google.com/search",
                params={"q": search_query, "num": limit, "hl": "cs", "filter": "0"},
                headers={"Accept-Language": "cs-CZ,cs;q=0.9,en;q=0.7"},
                timeout=TIMEOUT,
            )
            print(f"GOOGLE HTTP: {response.status_code}; bytes={len(response.content)}; query={search_query}")
            if response.status_code != 200:
                continue
            soup = BeautifulSoup(response.text, "html.parser")
            query_found = 0
            result_links = soup.select("div.MjjYud a[href], div.g a[href], #search a[href]")
            for anchor in result_links:
                href = anchor.get("href", "").strip()
                if href.startswith("/url?"):
                    target = parse_qs(urlsplit(href).query).get("q", [""])[0]
                    href = target
                elif href.startswith("https://www.google.com/url?") or href.startswith("http://www.google.com/url?"):
                    href = parse_qs(urlsplit(href).query).get("q", [""])[0]
                if not href.startswith(("http://", "https://")):
                    continue
                parsed = urlsplit(href)
                host = (parsed.hostname or "").lower()
                if not host or host in blocked_hosts or host.endswith(".google.com"):
                    continue
                if host.startswith("webcache.") or host.endswith(".gstatic.com"):
                    continue
                normalized = urlunsplit((parsed.scheme, parsed.netloc, parsed.path, parsed.query, ""))
                key = normalized.casefold()
                if key in seen:
                    continue
                seen.add(key)
                found.append(normalized)
                query_found += 1
                if query_found >= limit:
                    break
            print(f"GOOGLE RESULTS: {query_found}")
        except requests.RequestException as exc:
            print(f"WARN Google search: {exc}", file=sys.stderr)
        time.sleep(0.7)
    print(f"GOOGLE TOTAL: {len(found)} unique page(s) from {len(queries)} searches")
    return found

def walk_json(value):
    if isinstance(value, list):
        for item in value: yield from walk_json(item)
    elif isinstance(value, dict):
        yield value
        if "@graph" in value: yield from walk_json(value["@graph"])
        for key in ("mainEntity", "itemListElement"):
            if key in value: yield from walk_json(value[key])

def types_of(obj):
    raw = obj.get("@type", [])
    if isinstance(raw, str): raw = [raw]
    return {str(x).rsplit("/", 1)[-1].lower() for x in raw}

def first_text(value):
    if isinstance(value, str): return value.strip()
    if isinstance(value, dict): return str(value.get("name") or value.get("text") or "").strip()
    if isinstance(value, list):
        for item in value:
            text = first_text(item)
            if text: return text
    return ""

def date_parts(value):
    if not value: return "", ""
    value = value.strip()
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return dt.date().isoformat(), dt.strftime("%H:%M") if "T" in value else ""
    except ValueError:
        match = re.match(r"^(\d{4}-\d{2}-\d{2})", value)
        return (match.group(1), "") if match else ("", "")

def performers(value):
    if not isinstance(value, list): value = [value] if value else []
    result, seen = [], set()
    for item in value:
        name = first_text(item); key = norm(name)
        if name and key not in seen:
            seen.add(key); result.append({"name": name[:120]})
    return result

def event_objects(html):
    soup = BeautifulSoup(html, "html.parser")
    for script in soup.select('script[type="application/ld+json"]'):
        try: data = json.loads(script.string or script.get_text())
        except (ValueError, TypeError): continue
        for obj in walk_json(data):
            if types_of(obj) & {"event", "musicevent", "festival"}: yield obj

def normalize_event(obj, page_url, seed):
    parts = urlsplit(page_url)
    page_url = urlunsplit((parts.scheme, parts.netloc, parts.path, "", ""))
    if len(page_url) > 255: return None
    name = first_text(obj.get("name"))
    date_from, time_start = date_parts(str(obj.get("startDate") or ""))
    if not name or not date_from: return None
    if not (YEAR_FROM <= int(date_from[:4]) <= YEAR_TO): return None
    location = obj.get("location") or {}
    if isinstance(location, list): location = location[0] if location else {}
    address = location.get("address") or {} if isinstance(location, dict) else {}
    if isinstance(address, str): address_text, city, country = address, "", ""
    elif isinstance(address, dict):
        address_text = str(address.get("streetAddress") or "")
        city = str(address.get("addressLocality") or address.get("addressRegion") or "")
        country = country_code(address.get("addressCountry"))
    else: address_text, city, country = "", "", ""
    geo = location.get("geo") or {} if isinstance(location, dict) else {}
    lat = geo.get("latitude") if isinstance(geo, dict) else None
    lng = geo.get("longitude") if isinstance(geo, dict) else None
    venue_name = first_text(location.get("name")) if isinstance(location, dict) else ""
    country = country or seed.get("country", "")
    city = city.strip()
    # Země kapel nelze bezpečně odvodit ze země konání koncertu.
    # Proto zakládáme pouze právě zpracovávanou kapelu; ostatní účinkující
    # zůstávají v datech zdrojové stránky, dokud jejich původ neověří další běh.
    band_list = [{"name": seed["name"], "country_iso2": seed.get("country", "")}]
    offers = obj.get("offers") or {}
    if isinstance(offers, list): offers = offers[0] if offers else {}
    price = str(offers.get("price")) if isinstance(offers, dict) and offers.get("price") is not None else ""
    if isinstance(offers, dict) and offers.get("priceCurrency"): price += " " + str(offers["priceCurrency"])
    end_date, _ = date_parts(str(obj.get("endDate") or ""))
    event = {"name":name[:160],"type":"festival" if "festival" in types_of(obj) else "concert",
             "date_from":date_from,"date_to":end_date or date_from,"time_start":time_start,
             "city":city,"country_iso2":country,
             "description":BeautifulSoup(str(obj.get("description") or ""),"html.parser").get_text(" ",strip=True)[:5000],
             "www":str(obj.get("url") or page_url)[:300],"price":price[:100]}
    venue = None
    if venue_name and city and country:
        venue = {"name":venue_name[:120],"city":city[:120],"country_iso2":country,
                 "address":address_text[:255],"www":str(location.get("url") or "")[:300]}
        try:
            if lat is not None and lng is not None: venue["lat"],venue["lng"] = float(lat),float(lng)
        except (TypeError,ValueError): pass
    if not city or not country: return None
    return {"event":event,"venue":venue,"bands":band_list,"source_url":page_url,"sources":[page_url]}

def add_seeds(raw):
    for entry in re.split(r"[;\n]+", raw or ""):
        entry = entry.strip()
        if not entry: continue
        name, country = entry.rsplit("|",1) if "|" in entry else (entry,"CZ")
        result = api("POST","queue/add",{"name":name.strip(),"country":country.strip().upper()})
        print(f"SEED {name.strip()}: {result}")

def process_band(band, domains, max_pages):
    name,country = band["name"],band.get("country","")
    pages = search_pages(f'"{name}" (koncert OR festival OR gig)',domains,limit=2)
    events = defaultdict(list); fetched = 0
    for url in pages[:max_pages*2]:
        host = (urlparse(url).hostname or "").lower()
        if not any(host == d or host.endswith("."+d) for d in domains): continue
        html = fetch_html(url)
        if not html: continue
        fetched += 1
        for obj in event_objects(html):
            item = normalize_event(obj,url,band)
            if item:
                key = (norm(item["event"]["name"]),item["event"]["date_from"],norm(item["event"]["city"]))
                events[key].append(item)
        time.sleep(0.4)
    imported,candidates = 0,[]
    for matches in events.values():
        first = matches[0]
        all_sources = list(dict.fromkeys(x["source_url"] for x in matches))
        domains_seen = {(urlparse(x).hostname or "").lower().removeprefix("www.") for x in all_sources}
        first["sources"] = all_sources[:10]
        first["verified"] = len(domains_seen) >= 2
        first["bands"] = first.get("bands",[])[:8]
        if first.get("venue") and not first["venue"].get("address") and not (
            first["venue"].get("lat") is not None and first["venue"].get("lng") is not None):
            first["venue"] = None
        try:
            result = api("POST","import",first)
            print(f"IMPORT {first['event']['date_from']} {first['event']['name']}: {result}")
            imported += 1
        except Exception as exc:
            candidates.append({"event":first["event"],"sources":all_sources,"error":str(exc)})
            print(f"WARN import {first['event']['name']}: {exc}",file=sys.stderr)
    progress = {"searched_pages":len(pages),"fetched_pages":fetched,"events_found":len(events),"events_sent":imported}
    api("POST","queue/done",{"name":name,"country":country,"status":"done","progress":progress})
    print(f"DONE {name}: {progress}")
    return candidates

def main():
    global YEAR_FROM, YEAR_TO
    parser=argparse.ArgumentParser()
    parser.add_argument("--seed-bands",default=os.environ.get("SEED_BANDS",""))
    parser.add_argument("--max-minutes",type=int,default=30)
    parser.add_argument("--max-bands",type=int,default=100)
    parser.add_argument("--max-pages",type=int,default=5)
    args=parser.parse_args()
    if not os.environ.get("KF_BASE_URL") or not os.environ.get("AI_WRITE_KEY"):
        raise SystemExit("Missing KF_BASE_URL or AI_WRITE_KEY")
    add_seeds(args.seed_bands)
    config=api("GET","sources")
    try:
        with open("claude/worker/sources.json",encoding="utf-8") as f:
            source_config=json.load(f)
            domains=source_config.get("site_domains",[])
            YEAR_FROM=int(source_config.get("years_from",2020))
            YEAR_TO=int(source_config.get("years_to",2026))
    except (OSError,ValueError,TypeError):
        domains=[]
    for url in config.get("sources",[]):
        host=(urlparse(url).hostname or "").lower()
        if host and host not in domains: domains.insert(0,host)
    domains=list(dict.fromkeys(domains))
    if not domains: raise SystemExit("No crawl domains configured")
    deadline=time.monotonic()+max(1,args.max_minutes)*60
    processed,all_candidates=0,[]
    while processed<args.max_bands and time.monotonic()<deadline:
        item=api("GET","queue/next").get("band")
        if not item: break
        try: all_candidates.extend(process_band(item,domains,args.max_pages))
        except Exception as exc:
            print(f"ERROR {item.get('name')}: {exc}",file=sys.stderr)
            try: api("POST","queue/done",{"name":item["name"],"country":item.get("country",""),"status":"todo","progress":{"last_error":str(exc)[:300]}})
            except Exception as update_exc: print(f"ERROR queue reset: {update_exc}",file=sys.stderr)
        processed+=1
    with open("candidates.jsonl","w",encoding="utf-8") as f:
        for item in all_candidates: f.write(json.dumps(item,ensure_ascii=False)+"\n")
    print(f"Worker finished. Bands processed: {processed}; candidates: {len(all_candidates)}")

if __name__=="__main__": main()
