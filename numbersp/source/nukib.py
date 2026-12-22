"""NÚKIB – RSS kanál; číslo se uloží jen z věty, která ho spojuje s podvodem."""
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
import re

from base import Rec, Source as BaseSource, strip_html
from normalize import find_numbers
from vocabulary import classify_official_sentence


def parse_feed(xml_text):
    for item in ET.fromstring(xml_text.strip()).iter("item"):
        text = strip_html((item.findtext("title") or "") + ". " + (item.findtext("description") or ""))
        try:
            reported = int(parsedate_to_datetime(item.findtext("pubDate")).timestamp())
        except (TypeError, ValueError):
            reported = None
        for sentence in re.split(r"(?<=[.!?])\s+", text):
            if classify_official_sentence(sentence) == "scam":
                for number, _, _ in find_numbers(sentence):
                    yield Rec(number, "scam", reported_at=reported)


class Source(BaseSource):
    name = "nukib"

    def run(self, max_items=None):
        count = 0
        for url in self.cfg.get("urls", []):
            for record in parse_feed(self.http.get(url)):
                if max_items is not None and count >= max_items:
                    return
                count += 1
                yield record

    def collect(self, max_items=None):
        return iter(())  # RSS se zpracuje celé už v run()

    def recheck_stale(self, numbers, max_items=None):
        return iter(())
