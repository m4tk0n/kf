"""Úřední výstrahy (RSS/Atom): Policie ČR, NÚKIB ... Vysoká váha, čeká na potvrzení (review)."""
import calendar
import re
import xml.etree.ElementTree as ET
from datetime import datetime
from email.utils import parsedate_to_datetime

from base import Rec, Source, strip_html
from normalize import find_numbers

ATOM = "{http://www.w3.org/2005/Atom}"
CONTEXT_RE = re.compile(r"z\s+čísl|čísla|číslo|čísle|volaj|volá|volal|odesílatel|sms|zpráv|tel\.|telefon", re.I)


def _ts(s):
    s = (s or "").strip()
    if not s:
        return None
    try:
        return int(parsedate_to_datetime(s).timestamp())
    except (TypeError, ValueError):
        pass
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        return int(d.timestamp()) if d.tzinfo else calendar.timegm(d.timetuple())
    except ValueError:
        return None


def _text(el, *names):
    for n in names:
        x = el.find(n)
        if x is not None and (x.text or "").strip():
            return x.text
    return ""


def parse_feed(xml_text):
    """Vrací [(title, body_text, epoch|None)] z RSS 2.0 nebo Atom."""
    root = ET.fromstring(xml_text.lstrip("\ufeff").encode("utf-8"))
    items = []
    for it in root.iter("item"):
        items.append((_text(it, "title"),
                      strip_html(_text(it, "description", "{http://purl.org/rss/1.0/modules/content/}encoded")),
                      _ts(_text(it, "pubDate", "{http://purl.org/dc/elements/1.1/}date"))))
    for it in root.iter(ATOM + "entry"):
        items.append((_text(it, ATOM + "title"),
                      strip_html(_text(it, ATOM + "content", ATOM + "summary")),
                      _ts(_text(it, ATOM + "updated", ATOM + "published"))))
    return items


class Source(Source):
    name = "rss_police"

    def run(self, max_items=None):
        keywords = re.compile(self.cfg.get("item_keywords",
                              "podvod|vishing|smishing|falešn|výstrah|spoof|phishing"), re.I)
        verdict = self.cfg.get("verdict", "scam")
        limit = int(self.cfg.get("max_items", 100))
        count = 0
        for url in self.cfg.get("urls", []):
            if "DOPLN" in url:
                continue
            for title, body, ts in parse_feed(self.http.get(url))[:limit]:
                text = title + " . " + body
                if not keywords.search(text):
                    continue
                prev_end = 0
                for e164, s, e in find_numbers(text):
                    before = text[max(prev_end, s - 40):s]   # jen text mezi předchozím číslem a tímto
                    prev_end = e
                    if not CONTEXT_RE.search(before):
                        continue
                    yield Rec(e164, verdict, category=title[:60], reported_at=ts, review=True)
                    count += 1
                    if max_items and count >= max_items:
                        return
