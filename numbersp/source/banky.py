"""Sběr bezpečnostních upozornění českých bank.

Ukládají se pouze telefonní čísla výslovně spojena s pachatelem/podvodným
voláním. Text článků ani komentáře se do databáze nekopírují.
"""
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
        count = 0
        self.pages_scanned = 0

        for url in self.cfg.get("urls", []):
            if not url:
                continue
            body = self.http.get(url)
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
                if number in seen:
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
            feed = self.http.get(url)
            self.pages_scanned += 1
            for title, body, published in parse_feed(feed):
                text = title + " . " + body
                if not KEYWORDS.search(text):
                    continue
                for number in _attacker_numbers(text):
                    key = (number, published)
                    if key in seen:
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
