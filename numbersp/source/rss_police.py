"""Úřední výstrahy Policie ČR z RSS/Atom."""
import calendar
import re
import xml.etree.ElementTree as ET
from datetime import datetime
from email.utils import parsedate_to_datetime

from base import Rec, Source, strip_html
from normalize import find_numbers

ATOM = "{http://www.w3.org/2005/Atom}"
ATTACKER_CONTEXT = re.compile(
    r"(?:podvodník|pachatel|útočník|volající|falešný bankéř).{0,100}"
    r"(?:volal|volá|kontaktoval|telefonoval|z čísla|telefonního čísla)|"
    r"(?:volal|volali|kontaktoval|telefonoval).{0,80}"
    r"(?:z čísla|z telefonního čísla)|"
    r"(?:telefonní )?číslo.{0,70}(?:podvodníka|pachatele|útočníka|volajícího)",
    re.I,
)
OFFICIAL_CONTEXT = re.compile(
    r"kontaktujte|zavolejte|volejte|tísňová linka|linka 158|ústředna|"
    r"telefon:\\s|tel\\.\\s|tiskový mluvčí|policie čr",
    re.I,
)
ITEM_KEYWORDS = re.compile(
    r"podvod|vishing|smishing|falešn|výstrah|spoof|phishing|"
    r"falešný bankéř|podvodné volání",
    re.I,
)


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
    root = ET.fromstring(xml_text.lstrip("\\ufeff").encode("utf-8"))
    items = []
    for it in root.iter("item"):
        items.append((
            _text(it, "title"),
            strip_html(_text(it, "description", "{http://purl.org/rss/1.0/modules/content/}encoded")),
            _ts(_text(it, "pubDate", "{http://purl.org/dc/elements/1.1/}date")),
        ))
    for it in root.iter(ATOM + "entry"):
        items.append((
            _text(it, ATOM + "title"),
            strip_html(_text(it, ATOM + "content", ATOM + "summary")),
            _ts(_text(it, ATOM + "updated", ATOM + "published")),
        ))
    return items


def _attacker_numbers(text):
    found = []
    for number, start, end in find_numbers(text):
        context = text[max(0, start - 130):min(len(text), end + 80)]
        if ATTACKER_CONTEXT.search(context) and not OFFICIAL_CONTEXT.search(context):
            found.append(number)
    return found


class Source(Source):
    name = "rss_police"

    def run(self, max_items=None):
        keywords = re.compile(
            self.cfg.get(
                "item_keywords",
                "podvod|vishing|smishing|falešn|výstrah|spoof|phishing",
            ),
            re.I,
        )
        verdict = self.cfg.get("verdict", "scam")
        limit = int(self.cfg.get("max_items", 100))
        count = 0
        seen = set()
        for url in self.cfg.get("urls", []):
            if not url or "DOPLN" in url:
                continue
            for title, body, ts in parse_feed(self.http.get(url))[:limit]:
                text = title + " . " + body
                if not keywords.search(text):
                    continue
                for number in _attacker_numbers(text):
                    key = (number, ts)
                    if key in seen:
                        continue
                    seen.add(key)
                    yield Rec(number, verdict, category=title[:60], reported_at=ts)
                    count += 1
                    if max_items and count >= max_items:
                        return
