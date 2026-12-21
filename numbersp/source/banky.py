"""Sběr bezpečnostních upozornění českých bank.

Ukládají se pouze telefonní čísla výslovně spojena s pachatelem/podvodným
voláním. Text článků ani komentáře se do databáze nekopírují.
"""
import re

from base import Rec, Source, strip_html
from source.rss_police import _attacker_numbers, parse_feed

KEYWORDS = re.compile(
    r"podvod|phishing|smishing|vishing|falešn|spoof|bezpečnost|"
    r"kyber|útok|varov|upozorn",
    re.I,
)


class Source(Source):
    name = "banky"

    def run(self, max_items=None):
        seen = set()
        count = 0
        self.pages_scanned = 0

        for url in self.cfg.get("urls", []):
            if not url:
                continue
            body = self.http.get(url)
            self.pages_scanned += 1
            text = strip_html(body)
            if not KEYWORDS.search(text):
                continue
            for number in _attacker_numbers(text):
                key = (number, url)
                if key in seen:
                    continue
                seen.add(key)
                yield Rec(
                    number,
                    "scam",
                    category=(self.cfg.get("name", "Banka") + " – bezpečnostní upozornění")[:60],
                )
                count += 1
                if max_items and count >= max_items:
                    return

        for url in self.cfg.get("rss_urls", []):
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
