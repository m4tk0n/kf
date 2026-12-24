"""Parser callinsider.cz – profily čísel a data uživatelských hodnocení."""
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from base import Rec, ProfileSource, strip_html
from normalize import normalize
from vocabulary import CZECH_MONTHS, aggregate_verdicts, classify_text


_NUMBER_LINK = re.compile(r"/cz/(?:%2B|\\+)?(\\d{9,15})/?", re.I)
_COMMENT_HEAD = re.compile(r"\\bKomentáře(?:\\s*\\(\\s*\\d+\\s*\\))?\\b", re.I)
_COMMENT_END = re.compile(
    r"Tipy na články|Mohlo by vás zajímat|Naposledy hodnocená čísla|"
    r"Často kladené otázky|Podmínky pro přidávání komentářů",
    re.I,
)
_DATE = re.compile(
    r"(?<!\\d)(?P<day>\\d{1,2})\\.\\s*"
    r"(?P<month>ledna|února|března|dubna|května|června|července|"
    r"srpna|září|října|listopadu|prosince|\\d{1,2})\\.?\\s*"
    r"(?P<year>\\d{4})(?!\\d)",
    re.I,
)
_ALLOWED_VERDICTS = {"scam", "spam", "safe", "telemarketing",
                     "debt_collection", "survey", "robocall"}


def _epoch_prague(day, month, year):
    month_number = CZECH_MONTHS.get(month.casefold()) if not month.isdigit() else int(month)
    if not month_number:
        return None
    try:
        value = datetime(year, month_number, day, tzinfo=ZoneInfo("Europe/Prague"))
    except ZoneInfoNotFoundError:
        value = datetime(year, month_number, day, tzinfo=timezone.utc)
    except ValueError:
        return None
    return int(value.timestamp())


class _NumberLinks(HTMLParser):
    """Sbírá pouze interní profily v právě vybrané sekci stránky."""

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
            self.heading_tag = tag
            self.heading_text = []
            if self.heading_pattern is not None:
                self.active = False
            return
        if tag == "a" and self.active:
            href = dict(attrs).get("href")
            if not href:
                return
            parsed = urlsplit(href)
            if parsed.netloc and parsed.netloc.casefold() not in {
                "callinsider.cz", "www.callinsider.cz",
            }:
                return
            match = _NUMBER_LINK.search(unquote(parsed.path))
            if match:
                self.numbers.append(match.group(1))

    def handle_data(self, data):
        if self.heading_tag is not None:
            self.heading_text.append(data)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if self.heading_tag == tag:
            heading = " ".join(self.heading_text)
            if self.heading_pattern is not None:
                self.active = bool(self.heading_pattern.search(heading))
            self.heading_tag = None
            self.heading_text = []


def _profile_numbers(html_text, heading_pattern=None):
    parser = _NumberLinks(heading_pattern)
    parser.feed(html_text or "")
    found, seen = [], set()
    for raw in parser.numbers:
        number = normalize(raw)
        if number and number not in seen:
            seen.add(number)
            found.append(number)
    return found


def parse_latest(html_text):
    """Čísla z veřejné sekce Nejnovější hodnocení telefonních čísel."""
    return _profile_numbers(
        html_text, re.compile(r"Nejnovější hodnocení telefonních čísel", re.I)
    )


def parse_related(html_text):
    """Interní profily z bloku Naposledy hodnocená čísla."""
    return _profile_numbers(
        html_text, re.compile(r"Naposledy hodnocená čísla", re.I)
    )


def parse_detail(html_text, number, cfg=None):
    """Klasifikuje text komentářů v paměti; ukládá jen štítky a skutečná data."""
    plain = strip_html(html_text or "")
    head = _COMMENT_HEAD.search(plain)
    if not head:
        return None
    tail = plain[head.end():]
    end = _COMMENT_END.search(tail)
    if end:
        tail = tail[:end.start()]

    date_matches = list(_DATE.finditer(tail))
    if not date_matches:
        return None

    comment_verdicts = []
    comment_dates = []
    for index, match in enumerate(date_matches):
        stamp = _epoch_prague(
            int(match.group("day")), match.group("month"),
            int(match.group("year")),
        )
        if stamp is not None:
            comment_dates.append(stamp)
        stop = date_matches[index + 1].start() if index + 1 < len(date_matches) else len(tail)
        comment_text = tail[match.end():stop]
        verdict = classify_text(comment_text, cfg=cfg or {})
        if verdict in _ALLOWED_VERDICTS:
            comment_verdicts.append((verdict, stamp))

    counts = {}
    for verdict, _stamp in comment_verdicts:
        counts[verdict] = counts.get(verdict, 0) + 1

    verdict = aggregate_verdicts(
        [item[0] for item in comment_verdicts]
    ) if comment_verdicts else "unknown"
    supporting_dates = [stamp for _kind, stamp in comment_verdicts if stamp is not None]
    category = ", ".join("%s:%d" % item for item in sorted(counts.items())) or None

    return Rec(
        number=number,
        verdict=verdict,
        category=category,
        reported_at=max(supporting_dates) if supporting_dates else None,
        first_comment_at=min(comment_dates) if comment_dates else None,
        last_comment_at=max(comment_dates) if comment_dates else None,
    )


class Source(ProfileSource):
    name = "callinsider"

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
        return self.cfg["page_url"].rstrip("/") + "/cz/" + digits

    def parse_detail(self, html_text, number):
        return parse_detail(html_text, number, self.cfg)

    def related_numbers(self, html_text):
        return parse_related(html_text)
