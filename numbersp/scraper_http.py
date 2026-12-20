"""HTTP transport, robots policy and HTML/listing parsing for NUMBERSP."""

try:
    from .scraper_core import *
except ImportError:
    from scraper_core import *

def decode_body(response):
    """Dekóduje text přednostně jako UTF-8, potom CP1250."""
    content_type = response.headers.get("content-type", "").lower()
    if "charset" in content_type and response.encoding:
        return response.text
    raw = response.content
    for enc in ("utf-8", "cp1250"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


class SiteFetcher:
    def __init__(self, base, delay, db, name):
        self.base = base.rstrip("/")
        self.delay = delay
        self.db = db
        self.name = name
        self.show_latency = getattr(type(self), "show_latency", False)
        if cffi_requests:
            self.session = cffi_requests.Session(impersonate="chrome131")
            self.session.headers.update(HEADERS)
            self.engine = "curl_cffi (Chrome)"
        else:
            self.session = requests.Session()
            self.session.headers.update({"User-Agent": UA, **HEADERS})
            self.engine = "requests (bez curl_cffi: pip install curl_cffi)"
        print(f"Engine: {self.engine}", flush=True)

        self.robots = None
        self.robots_status = "?"
        url = self.base + "/robots.txt"

        # 429/503 při načítání robots.txt se nesmí změnit na obyčejné
        # "robots nedostupné"; zdroj se pozastaví a po Retry-After se zkusí znovu.
        failures = 0
        transient_failures = 0
        while True:
            try:
                if self.delay > 0:
                    time.sleep(self.delay)
                response = self.session.get(url, timeout=ROBOTS_TIMEOUT)
                self.robots_status = f"HTTP {response.status_code}"
                if response.status_code in (408, 425, 500, 502, 504, 522, 524):
                    transient_failures += 1
                    if transient_failures <= 3:
                        wait = min(2 ** transient_failures, 8)
                        print(
                            f"{self.name}: robots.txt HTTP {response.status_code}; "
                            f"opakování {transient_failures}/3 za {wait} s.",
                            flush=True,
                        )
                        time.sleep(wait)
                        continue
                    self.robots = False
                    break
                if response.status_code == 431:
                    failures += 1
                    try:
                        self.session.cookies.clear()
                    except Exception:
                        pass
                    if failures <= 1:
                        print(f"{self.name}: robots.txt HTTP 431; mažu cookies a opakuji.",
                              flush=True)
                        continue
                    self.robots = False
                    break
                if response.status_code in (429, 503):
                    failures += 1
                    retry = response.headers.get("Retry-After")
                    wait = retry_delay(retry, failures)
                    pause_source(self.db, self.name, timestamp() + wait,
                                 response.status_code, f"robots.txt HTTP {response.status_code}")
                    print(f"{self.name}: robots.txt omezen serverem; pokračování po {wait} s.",
                          flush=True)
                    wait_for_source_resume(self.db, self.name, self)
                    continue
                if response.status_code == 200:
                    rp = RobotFileParser()
                    rp.set_url(url)
                    rp.parse(decode_body(response).splitlines())
                    self.robots = rp
                elif response.status_code == 404:
                    self.robots = None
                else:
                    self.robots = False
                break
            except Exception as exc:
                transient_failures += 1
                self.robots_status = type(exc).__name__
                if transient_failures <= 3:
                    wait = min(2 ** transient_failures, 8)
                    print(
                        f"{self.name}: robots.txt dočasná síťová chyba "
                        f"({self.robots_status}); opakování "
                        f"{transient_failures}/3 za {wait} s.",
                        flush=True,
                    )
                    time.sleep(wait)
                    continue
                self.robots = False
                break

        state = "načteno" if self.robots else (
            "bez omezení" if self.robots is None else "nedostupné / zakázáno")
        print(f"Robots: {self.base}: {state} ({self.robots_status})", flush=True)

    def get(self, url):
        """Vrací (html, status, retry_after, error)."""
        if self.robots is False:
            return None, 0, None, "robots_unavailable"
        if self.robots is not None and not self.robots.can_fetch(UA, url):
            print("Robots zakazuje přístup:", url, flush=True)
            return None, 0, None, "robots_disallowed"

        if self.delay > 0:
            time.sleep(self.delay)
        started = time.monotonic()
        try:
            response = self.session.get(url, timeout=HTTP_TIMEOUT)
            # HTTP 431 commonly means the accumulated Cookie header is too large.
            # Clear cookies and retry the same URL once before queue-level backoff.
            if response.status_code == 431:
                try:
                    self.session.cookies.clear()
                except Exception:
                    pass
                response = self.session.get(url, timeout=HTTP_TIMEOUT)
        except Exception as exc:
            elapsed = time.monotonic() - started
            if self.show_latency:
                print(
                    f"[{self.name} HTTP] chyba {type(exc).__name__} "
                    f"(odezva {elapsed:.2f} s)",
                    flush=True,
                )
            return None, 0, None, f"net:{type(exc).__name__}"

        elapsed = time.monotonic() - started
        status = response.status_code
        match = re.match(SITES[self.name]["num_re"], unquote(urlparse(url).path))
        number = normalize(match.group(1))[0] if match else "seznam"
        if self.show_latency:
            print(
                f"[{self.name} HTTP] {number or 'neznámé číslo'} "
                f"HTTP {status} – odezva {elapsed:.2f} s",
                flush=True,
            )
        if status == 200:
            return decode_body(response), status, None, ""
        if status in RETRYABLE_HTTP_STATUSES:
            return None, status, response.headers.get("Retry-After"), f"HTTP {status}"
        if status in (401, 403):
            return None, status, None, f"HTTP {status} přístup zakázán"
        return None, status, None, f"HTTP {status}"



def fetch_with_recovery(fetcher, url, context=""):
    """Fetch one URL and apply the same persistent cooldown policy everywhere.

    Retryable HTTP statuses never become permanently failed queue rows. A 431
    gets one cookie-jar reset in SiteFetcher.get(), then follows this policy.
    """
    failures = 0
    while True:
        result = fetcher.get(url)
        _html, status, retry_after, error = result
        if status not in RETRYABLE_HTTP_STATUSES:
            return result
        failures += 1
        wait = retry_delay(retry_after, failures)
        reason = f"{context + ': ' if context else ''}HTTP {status}"
        pause_source(fetcher.db, fetcher.name, timestamp() + wait, status,
                     error or reason)
        print(f"[{fetcher.name}] {reason}; opakuji stejnou URL po cooldownu {wait} s.",
              flush=True)
        wait_for_source_resume(fetcher.db, fetcher.name, fetcher, probe_url=url)



# Stránkování a seznamy
LIST_PATH_RE = re.compile(r"/(?:page|strana|stranka)/\d+/?$", re.I)
LIST_QUERY_RE = re.compile(r"(?:^|&)(?:page|paged|strana|stranka|pg)=\d+(?:&|$)", re.I)
EXTRA = {
    "kdovolal_hledam": {"list_re": r"^/(?:category|kategorie)/[^/]+(?:/page/\d+)?/?$"},
}


def parse_document(html):
    """Použije XML parser pro RSS/feed/sitemap, HTML parser pro běžné stránky."""
    source = html or ""
    if re.search(r"<\?xml|<(?:rss|feed|rdf:RDF|urlset|sitemapindex)\b",
                 source[:2000], re.I):
        try:
            return BeautifulSoup(source, "xml")
        except Exception:
            # Záložní režim pro instalace bez lxml.
            return BeautifulSoup(source, "html.parser")
    return BeautifulSoup(source, "html.parser")


def listing_links(html, page_url, name, limit=60):
    host = urlparse(SITES[name]["base"]).netloc
    extra = EXTRA.get(name, {}).get("list_re")
    num_re = SITES[name]["num_re"]
    found = []
    soup = parse_document(html)
    for tag in soup.find_all(["a", "link"], href=True):
        url = urljoin(page_url, tag["href"]).split("#")[0]
        parsed = urlparse(url)
        if parsed.netloc != host or parsed.scheme not in ("http", "https"):
            continue
        path = unquote(parsed.path)
        if re.match(num_re, path):
            continue
        rel = tag.get("rel") or []
        if ("next" in rel or LIST_PATH_RE.search(path) or LIST_QUERY_RE.search(parsed.query)
                or (extra and re.match(extra, path))):
            if url not in found:
                found.append(url)
        if len(found) >= limit:
            break
    return found


def extract_number(url, pattern):
    match = re.match(pattern, unquote(urlparse(url).path))
    if not match:
        return None, None
    number, country = normalize(match.group(1))
    return number, country


# ---------------------------------------------------------------- fronta

LOOKUP_BATCH = 2000


def enqueue_lookup(db, name):
    """U zdrojů bez seznamu čísel postaví detailní URL z čísel již v DB."""
    template = SITES[name].get("lookup")
    if not template or "{national}" not in template:
        return 0
    before, after = template.split("{national}", 1)
    czech = SITES[name].get("lookup_country") == "CZ"
    prefix, cut = ("+420", 5) if czech else ("+", 2)
    # Tellows lookup_country=CZ must receive only canonical Czech numbers:
    # +420 followed by exactly nine national digits. Keep the original number
    # as the queue hint because the URL contains only the national part.
    number_glob = "+420" + "[0-9]" * 9 if czech else prefix + "*"
    rows = db.execute("""
        SELECT p.number FROM phones p
        WHERE p.number GLOB ?
          AND NOT EXISTS (SELECT 1 FROM source_records r
                          WHERE r.source=? AND r.number=p.number)
          AND NOT EXISTS (SELECT 1 FROM scrape_queue q
                          WHERE q.source=? AND q.url=?||substr(p.number,?)||?)
        ORDER BY p.number LIMIT ?
    """, (number_glob, name, name, before, cut, after, LOOKUP_BATCH)).fetchall()
    items = [(before + r[0][cut - 1:] + after, r[0]) for r in rows]
    return add_urls(db, name, items)


