"""Parser telefonnidatabaze.cz / Call Insider.

Původní telefonnidatabaze.cz vrací chybovou stránku 403. Veřejný český
web služby je nyní Call Insider. Parser čte pouze strukturovaná počítadla
hodnocení a data komentářů; text komentářů ani jména autorů neukládá.
"""
import re
from datetime import date, datetime, time, timezone
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from base import Rec, ProfileSource, strip_html
from normalize import normalize


_MONTHS = {
    "ledna": 1, "února": 2, "brezna": 3, "března": 3,
    "dubna": 4, "května": 5, "cervna": 6, "června": 6,
    "července": 7, "srpna": 8, "září": 9, "rijna": 10,
    "října": 10, "listopadu": 11, "prosince": 12,
}
_DATE_PATTERNS = (
    re.compile(r"(?<!\d)(\d{1,2})\.\s*([a-zá-ž]+)\s+(\d{4})(?:\s+(\d{1,2}):(\d{2}))?", re.I),
    re.compile(r"(?<!\d)(\d{1,2})\.(\d{1,2})\.(\d{2,4})(?:\s+(\d{1,2}):(\d{2}))?"),
    re.compile(r"(?<!\d)(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}):(\d{2}))?"),
)
_POSITIVE = re.compile(r"Pozitivní\s*\(\s*(\d+)\s*[×x]", re.I)
_NEGATIVE = re.compile(r"Negativní\s*\(\s*(\d+)\s*[×x]", re.I)
_RATING_TOTAL = re.compile(r"Hodnocení\s*\(\s*(\d+)\s*[×x]", re.I)
_COMMENT_HEAD = re.compile(r"\bKomentáře\b", re.I)
_ARTICLE_HEAD = re.compile(r"\bTipy na články\b", re.I)


def _epoch_prague(year, month, day, hour=0, minute=0):
    try:
        value = datetime(year, month, day, hour, minute,
                         tzinfo=ZoneInfo("Europe/Prague"))
    except ZoneInfoNotFoundError:
        # Záložní režim pro instalace Pythonu bez databáze časových pásem.
        value = datetime(year, month, day, hour, minute,
                         tzinfo=timezone.utc)
    return int(value.timestamp())


def _comment_dates(plain):
    """Vrátí pouze data z bloku komentářů, nikoli data článků v patičce."""
    head = _COMMENT_HEAD.search(plain or "")
    if not head:
        return []
    tail = plain[head.end():]
    end = _ARTICLE_HEAD.search(tail)
    if end:
        tail = tail[:end.start()]

    found = []
    for pattern_index, pattern in enumerate(_DATE_PATTERNS):
        for match in pattern.finditer(tail):
            groups = match.groups()
            try:
                if pattern_index == 0:
                    day, month_name, year, hour, minute = groups
                    month = _MONTHS.get(month_name.lower())
                    if month is None:
                        continue
                    year, day = int(year), int(day)
                elif pattern_index == 1:
                    day, month, year, hour, minute = groups
                    day, month, year = int(day), int(month), int(year)
                    if year < 100:
                        year += 2000
                else:
                    year, month, day, hour, minute = groups
                    year, month, day = int(year), int(month), int(day)
                found.append(_epoch_prague(
                    year, month, day, int(hour or 0), int(minute or 0)
                ))
            except (TypeError, ValueError, OverflowError):
                continue
    return sorted(set(found))


class _SectionLinks(HTMLParser):
    """Extrahuje odkazy pouze z bloku začínajícího zadaným nadpisem."""

    def __init__(self, heading_pattern):
        super().__init__(convert_charrefs=True)
        self.heading_pattern = heading_pattern
        self.heading_tag = None
        self.heading_text = []
        self.active = False
        self.numbers = []

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in {"h1", "h2", "h3", "h4"}:
            if self.heading_tag is not None:
                return
            if self.active:
                self.active = False
            self.heading_tag = tag
            self.heading_text = []
            return
        if tag == "a" and self.active:
            href = dict(attrs).get("href")
            if not href:
                return
            path = unquote(urlsplit(href).path)
            match = re.fullmatch(r"/[a-z]{2}/(?:\\+)?(\\d{9,15})/?", path, re.I)
            if match:
                self.numbers.append(match.group(1))

    def handle_data(self, data):
        if self.heading_tag is not None:
            self.heading_text.append(data)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if self.heading_tag == tag:
            text = " ".join(self.heading_text)
            if self.heading_pattern.search(text):
                self.active = True
            self.heading_tag = None
            self.heading_text = []


def _numbers_in_section(html_text, heading_pattern):
    parser = _SectionLinks(heading_pattern)
    parser.feed(html_text or "")
    found, seen = [], set()
    for raw_number in parser.numbers:
        number = normalize(raw_number)
        if number and number not in seen:
            seen.add(number)
            found.append(number)
    return found


def parse_latest(html_text):
    """Čísla z bloku „Nejnovější hodnocení telefonních čísel“."""
    return _numbers_in_section(
        html_text, re.compile(r"Nejnovější hodnocení telefonních čísel", re.I)
    )


def parse_related(html_text):
    """Čísla z bloku „Naposledy hodnocená čísla“ na detailu profilu."""
    return _numbers_in_section(
        html_text, re.compile(r"Naposledy hodnocená čísla", re.I)
    )

def parse_detail(html_text, number):
    """Převede souhrn profilu na verdikt a skutečná data komentářů."""
    plain = strip_html(html_text or "")
    positive_match = _POSITIVE.search(plain)
    negative_match = _NEGATIVE.search(plain)
    positive = int(positive_match.group(1)) if positive_match else 0
    negative = int(negative_match.group(1)) if negative_match else 0

    total_match = _RATING_TOTAL.search(plain)
    total = int(total_match.group(1)) if total_match else positive + negative
    if total <= 0 or positive + negative <= 0 or positive == negative:
        return None

    verdict = "safe" if positive > negative else "spam"
    labels = []
    if positive:
        labels.append("positive:%d" % positive)
    if negative:
        labels.append("negative:%d" % negative)

    dates = _comment_dates(plain)
    first_comment_at = dates[0] if dates else None
    last_comment_at = dates[-1] if dates else None
    return Rec(
        number=number,
        verdict=verdict,
        category=", ".join(labels) or None,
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
        base = self.cfg["page_url"].rstrip("/") + "/"
        digits = normalize(number).lstrip("+")
        if digits.startswith("420") and len(digits) == 12:
            digits = digits[3:]
        return urljoin(base, "cz/" + digits)

    def parse_detail(self, html_text, number):
        return parse_detail(html_text, number)

    def related_numbers(self, html_text):
        return parse_related(html_text)
