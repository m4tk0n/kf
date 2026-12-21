"""Sběr bezpečnostních upozornění a oficiálních kontaktů bank."""
from html.parser import HTMLParser
import re
from urllib.parse import urljoin, urlparse

from base import Rec, Source, strip_html, classify_text
from normalize import find_numbers, normalize
from source.rss_police import _attacker_numbers, parse_feed

KEYWORDS = re.compile(
    r"podvod|phishing|smishing|vishing|falešn|spoof|bezpečnost|"
    r"kyber|útok|varov|upozorn",
    re.I,
)
CONTACT_LINK = re.compile(
    r"kontakt|contact|telefon|phone|infolink|call.?cent|pobo[cč]|"
    r"podpor|support|klient|customer|help",
    re.I,
)
CONTACT_CONTEXT = re.compile(
    r"telefon|tel\.?|infolink|klientsk|zákaznick|zakaznick|"
    r"call.?cent|ústředn|ústredn|kontaktujte|zavolejte|"
    r"jsme vám k dispozici|jsme vam k dispozici",
    re.I,
)
ATTACK_CONTEXT = re.compile(
    r"podvodn[ií]k|volal.{0,35}z čísla|volání.{0,35}z čísla|"
    r"telefonní číslo.{0,35}podvod|číslo.{0,35}podvod|"
    r"falešn[ýí].{0,35}(?:bankéř|banker|pracovník)|"
    r"nevolejte.{0,35}(?:zpět|na toto číslo)",
    re.I,
)


class _PageLinks(HTMLParser):
    """Sbírá odkazy ze stejného oficiálního webu."""
    def __init__(self):
        super().__init__()
        self.links = []
        self._href = None
        self._label = []

    def handle_starttag(self, tag, attrs):
        attrs = {key.lower(): value or "" for key, value in attrs}
        if tag.lower() == "a":
            self._href = attrs.get("href", "").strip()
            self._label = []

    def handle_data(self, data):
        if self._href is not None:
            self._label.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._href is not None:
            self.links.append((self._href, " ".join(self._label).strip()))
            self._href = None
            self._label = []


class _FeedLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "link":
            return
        attrs = {key.lower(): value or "" for key, value in attrs}
        rel = attrs.get("rel", "").lower().split()
        kind = attrs.get("type", "").lower()
        href = attrs.get("href", "").strip()
        if href and "alternate" in rel and (
            "rss" in kind or "atom" in kind or "xml" in kind
        ):
            self.links.append(href)


def _same_host(url, base_url):
    return urlparse(url).hostname == urlparse(base_url).hostname


def _root_url(url):
    parsed = urlparse(url)
    return "%s://%s/" % (parsed.scheme, parsed.netloc)


def _contact_type(context):
    if re.search(r"partner|extern[ií]|smluvn|call.?cent", context, re.I):
        return "official_partner"
    if re.search(r"blok|ztrát|odcizen|bezpečnostn[ií].{0,30}link|security", context, re.I):
        return "official_security"
    if re.search(r"odchoz[ií]|voláme|zavoláme|budeme.{0,20}volat|kontaktovat vás", context, re.I):
        return "official_outbound"
    if re.search(r"klientsk|zákaznick|zakaznick|infolink|kontaktujte|zavolejte|ústředn|ústredn", context, re.I):
        return "official_inbound"
    return "unverified"


def _contact_evidence(html, page_url):
    """Vrátí číslo, URL, okolní text a účel; nález nikdy neznamená verdict safe."""
    text = strip_html(html)
    contact_page = bool(CONTACT_LINK.search(urlparse(page_url).path))
    found = []
    seen = set()
    for number, start, end in find_numbers(text):
        if number in seen or not normalize(number):
            continue
        context = text[max(0, start - 180):min(len(text), end + 180)].strip()
        if ATTACK_CONTEXT.search(context):
            continue
        if not contact_page and not CONTACT_CONTEXT.search(context):
            continue
        seen.add(number)
        found.append((number, page_url, context, _contact_type(context)))
    return found


def _contact_numbers(html, page_url):
    """Zpětně kompatibilní seznam čísel; ukládání používá úplnou evidenci."""
    return [item[0] for item in _contact_evidence(html, page_url)]

class Source(Source):
    name = "banky"

    def run(self, max_items=None):
        seen = set()
        feed_urls = list(self.cfg.get("rss_urls", []))
        count = 0
        self.pages_scanned = 0
        self.errors = []
        self.official_contacts = []

        configured_urls = [u for u in self.cfg.get("urls", []) if u]
        seed_urls = []
        for url in configured_urls:
            root = _root_url(url)
            if root not in seed_urls:
                seed_urls.append(root)
            if url not in seed_urls:
                seed_urls.append(url)

        contact_pages = []
        visited = set()
        for url in seed_urls:
            if url in visited:
                continue
            visited.add(url)
            try:
                body = self.http.get(url)
            except Exception as exc:
                self.errors.append((url, "%s: %s" % (type(exc).__name__, exc)))
                print("      Zdroj nedostupný, pokračuji další stránkou: %s" % url, flush=True)
                continue
            self.pages_scanned += 1

            parser = _FeedLinks()
            parser.feed(body)
            for href in parser.links:
                feed_url = urljoin(url, href)
                if _same_host(feed_url, url) and feed_url not in feed_urls:
                    feed_urls.append(feed_url)

            links = _PageLinks()
            links.feed(body)
            for href, label in links.links:
                target = urljoin(url, href)
                if (
                    target.startswith(("http://", "https://"))
                    and _same_host(target, url)
                    and CONTACT_LINK.search(target + " " + label)
                    and target not in contact_pages
                ):
                    contact_pages.append(target)

            text = strip_html(body)
            if KEYWORDS.search(text):
                for number in _attacker_numbers(text):
                    key = normalize(number)
                    if not key or key in seen:
                        continue
                    seen.add(key)
                    verdict = classify_text(text, None, self.cfg)
                    if verdict == "unknown":
                        continue
                    yield Rec(
                        key,
                        verdict,
                        category=(self.cfg.get("name", "Banka") + " – bezpečnostní upozornění")[:60],
                    )
                    count += 1
                    if max_items and count >= max_items:
                        return

        # Kontakty se hledají automaticky přes interní odkazy oficiálního webu.
        for url in contact_pages:
            if url in visited:
                continue
            visited.add(url)
            try:
                body = self.http.get(url)
            except Exception as exc:
                self.errors.append((url, "%s: %s" % (type(exc).__name__, exc)))
                print("      Kontaktní stránka nedostupná, pokračuji dál: %s" % url, flush=True)
                continue
            self.pages_scanned += 1
            for item in _contact_evidence(body, url):
                self.official_contacts.append(item)

        for url in feed_urls:
            if not url:
                continue
            try:
                feed = self.http.get(url)
            except Exception as exc:
                self.errors.append((url, "%s: %s" % (type(exc).__name__, exc)))
                print("      RSS nedostupné, pokračuji dalším kanálem: %s" % url, flush=True)
                continue
            self.pages_scanned += 1
            try:
                items = parse_feed(feed)
            except Exception as exc:
                self.errors.append((url, "RSS parse %s: %s" % (type(exc).__name__, exc)))
                continue
            for title, body, published in items:
                text = title + " . " + body
                if not KEYWORDS.search(text):
                    continue
                for number in _attacker_numbers(text):
                    key = normalize(number)
                    item_key = (key, published)
                    if not key or item_key in seen:
                        continue
                    seen.add(item_key)
                    verdict = classify_text(text, None, self.cfg)
                    if verdict == "unknown":
                        continue
                    yield Rec(
                        key,
                        verdict,
                        category=(self.cfg.get("name", "Banka") + " – " + title)[:60],
                        reported_at=published,
                    )
                    count += 1
                    if max_items and count >= max_items:
                        return
