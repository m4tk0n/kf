"""Sběr bezpečnostních upozornění českých bank."""
from html.parser import HTMLParser
import re
from urllib.parse import urljoin, urlparse

from base import Rec, Source, strip_html
from source.rss_police import _attacker_numbers, parse_feed

KEYWORDS = re.compile(
    r"podvod|phishing|smishing|vishing|falešn|spoof|bezpečnost|"
    r"kyber|útok|varov|upozorn",
    re.I,
)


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


class Source(Source):
    name = "banky"

    def run(self, max_items=None):
        seen = set()
        feed_urls = list(self.cfg.get("rss_urls", []))
        official = {
            re.sub(r"\D", "", str(number))
            for number in self.cfg.get("official_numbers", [])
        }
        count = 0
        self.pages_scanned = 0
        self.errors = []

        for url in self.cfg.get("urls", []):
            if not url:
                continue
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

            text = strip_html(body)
            if not KEYWORDS.search(text):
                continue
            for number in _attacker_numbers(text):
                digits = re.sub(r"\D", "", number)
                if digits in official or number in seen:
                    continue
                seen.add(number)
                yield Rec(
                    number,
                    "scam",
                    category=(self.cfg.get("name", "Banka") + " – bezpečnostní upozornění")[:60],
                )
                count += 1
                if max_items and count >= max_items:
                    return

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
                    digits = re.sub(r"\D", "", number)
                    key = (number, published)
                    if digits in official or key in seen:
                        continue
                    seen.add(key)
                    yield Rec(
                        number,
                        "scam",
                        category=(self.cfg.get("name", "Banka") + " – " + title)[:60],
                        reported_at=published,
                    )
                    count += 1
                    if max_items and count >= max_items:
                        return
