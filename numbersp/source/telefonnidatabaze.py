"""Parser telefonnidatabaze.cz – strukturovaná hodnocení a návazné profily."""
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from base import Rec, ProfileSource, strip_html
from normalize import normalize
from vocabulary import classify_source_counts


_LINK_NUMBER = re.compile(r"/cislo/(?:%2B|\+)?(\d{9,15})/?", re.I)
_COMMENT_HEAD = re.compile(r"Komentáře k číslu", re.I)
_COMMENT_END = re.compile(r"Další komentáře k číslu|Přidání komentáře|Často kladené otázky", re.I)
_COMMENT_ITEM = re.compile(
    r"(?<![\w])(?P<label>Nebezpečné|Obtěžující|Neutrální|Bezpečné)"
    r"\s+(?P<day>\d{1,2})\.\s*(?P<month>\d{1,2})\.\s*(?P<year>\d{4})",
    re.I,
)


def _epoch_prague(day, month, year):
    try:
        value = datetime(year, month, day, tzinfo=ZoneInfo("Europe/Prague"))
    except ZoneInfoNotFoundError:
        value = datetime(year, month, day, tzinfo=timezone.utc)
    return int(value.timestamp())


class _ProfileLinks(HTMLParser):
    def __init__(self, heading_pattern=None):
        super().__init__(convert_charrefs=True)
        self.heading_pattern = heading_pattern
        self.heading_tag = None
        self.heading_text = []
        self.active = heading_pattern is None
        self.numbers = []

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in {"h1", "h2", "h3", "h4"}:
            if self.heading_tag is None:
                if self.heading_pattern is not None and self.active:
                    self.active = False
                self.heading_tag = tag
                self.heading_text = []
            return
        if tag == "a" and self.active:
            href = dict(attrs).get("href")
            if not href:
                return
            parsed = urlsplit(href)
            if parsed.netloc and parsed.netloc.casefold() not in {
                "telefonnidatabaze.cz", "www.telefonnidatabaze.cz",
            }:
                return
            path = unquote(parsed.path)
            match = _LINK_NUMBER.search(path)
            if match:
                self.numbers.append(match.group(1))

    def handle_data(self, data):
        if self.heading_tag is not None:
            self.heading_text.append(data)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if self.heading_tag == tag:
            heading = " ".join(self.heading_text)
            if self.heading_pattern and self.heading_pattern.search(heading):
                self.active = True
            self.heading_tag = None
            self.heading_text = []


def _profile_numbers(html_text, heading_pattern=None):
    parser = _ProfileLinks(heading_pattern)
    parser.feed(html_text or "")
    found, seen = [], set()
    for raw in parser.numbers:
        number = normalize(raw)
        if number and number not in seen:
            seen.add(number)
            found.append(number)
    return found


def parse_latest(html_text):
    """Vrátí čísla z veřejných seznamů na titulní stránce."""
    sections = re.compile(
        r"Nejnovější hodnocení telefonních čísel|Naposledy přidaná|"
        r"Naposledy vyhledaná|Nejhledanější a nejdiskutovanější",
        re.I,
    )
    return _profile_numbers(html_text, sections)


def parse_related(html_text):
    """Vrátí odkazy ze sekce Naposledy hodnocená čísla na detailu."""
    return _profile_numbers(
        html_text, re.compile(
            r"Další čísla v naší databázi|Naposledy hodnocená čísla", re.I
        )
    )


def parse_detail(html_text, number):
    """Čte štítky a data příspěvků; samotné texty komentářů se neukládají."""
    plain = strip_html(html_text or "")
    head = _COMMENT_HEAD.search(plain)
    if not head:
        return None
    tail = plain[head.end():]
    end = _COMMENT_END.search(tail)
    if end:
        tail = tail[:end.start()]

    counts = {}
    dates = []
    for match in _COMMENT_ITEM.finditer(tail):
        label = match.group("label")
        counts[label] = counts.get(label, 0) + 1
        try:
            dates.append(_epoch_prague(
                int(match.group("day")), int(match.group("month")),
                int(match.group("year")),
            ))
        except (ValueError, OverflowError):
            continue

    verdict = classify_source_counts("telefonnidatabaze", counts)
    if verdict == "unknown":
        return None

    first_comment_at = min(dates) if dates else None
    last_comment_at = max(dates) if dates else None
    return Rec(
        number=number,
        verdict=verdict,
        category=", ".join("%s:%d" % item for item in counts.items()) or None,
        reported_at=last_comment_at,
        first_comment_at=first_comment_at,
        last_comment_at=last_comment_at,
    )


class Source(ProfileSource):
    name = "telefonnidatabaze"

    def seed_numbers(self):
        cached = self.__dict__.get("_seeds")
        if cached is not None:
            return list(cached)
        page = self.http.get(self.cfg["page_url"])
        numbers = parse_latest(page)
        self._seeds = list(numbers)
        self.last_seed_count = len(numbers)
        return numbers

    def detail_url(self, number):
        digits = normalize(number).lstrip("+")
        if digits.startswith("420") and len(digits) == 12:
            digits = digits[3:]
        return self.cfg["page_url"].rstrip("/") + "/cislo/" + digits

    def parse_detail(self, html_text, number):
        return parse_detail(html_text, number)

    def related_numbers(self, html_text):
        return parse_related(html_text)
