"""Parser tellows.cz – pouze strukturovaná data, bez textů komentářů."""
import html
import re
from collections import Counter
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from base import Rec, ProfileSource, strip_html
from normalize import normalize
from vocabulary import classify_source_counts, extract_source_label_counts


class _NumberLinks(HTMLParser):
    """Extrahuje pouze úplné telefonní profily z href /num/<číslo>."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.numbers = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "a":
            return
        href = dict(attrs).get("href")
        if not href:
            return
        path = unquote(urlsplit(href).path)
        match = re.fullmatch(r"/num/(?:\+)?(\d{9,15})/?", path, re.I)
        if match:
            self.numbers.append(match.group(1))


_SCORE = re.compile(
    r"(?:Skóre telefonního čísla|tellows\s+score)\s*[:=]\s*([1-9])",
    re.I,
)
_REVIEW_PATTERNS = (
    re.compile(r"Hodnocení\s*:?\s*(\d+)", re.I),
    re.compile(r"(\d+)\s+Hodnocení", re.I),
    re.compile(r"(\d+)\s+(?:reviews?|Bewertungen)", re.I),
)
_LATEST_DATE = re.compile(
    r"Nejnovější komentář\s*\((\d{1,2}\.\d{1,2}\.\d{2,4}\s+\d{1,2}:\d{2})\)",
    re.I,
)


def _last_sunday(year, month):
    day = datetime(year, month, 31)
    return day - timedelta(days=(day.weekday() + 1) % 7)


def _reported_at(plain):
    """Datum nejnovějšího příspěvku; text příspěvku ani autor se nezpracovává."""
    match = _LATEST_DATE.search(plain or "")
    if not match:
        return None
    value = match.group(1)
    parsed = None
    for fmt in ("%d.%m.%Y %H:%M", "%d.%m.%y %H:%M"):
        try:
            parsed = datetime.strptime(value, fmt)
            break
        except ValueError:
            continue
    if parsed is None:
        return None
    try:
        return int(parsed.replace(tzinfo=ZoneInfo("Europe/Prague")).timestamp())
    except ZoneInfoNotFoundError:
        # Záložní výpočet CET/CEST pro Termux bez nainstalovaných tzdata.
        start = _last_sunday(parsed.year, 3).replace(hour=2)
        end = _last_sunday(parsed.year, 10).replace(hour=3)
        offset = 2 if start <= parsed < end else 1
        # UTC je pevné časové pásmo; nepotřebuje databázi IANA tzdata.
        return int((parsed - timedelta(hours=offset)).replace(
            tzinfo=timezone.utc
        ).timestamp())


def parse_detail(html_text, number):
    """Vrátí pouze souhrnný verdikt, počty typů a datum nejnovějšího příspěvku."""
    plain = strip_html(html.unescape(html_text or ""))
    score_match = _SCORE.search(plain)
    score = float(score_match.group(1)) if score_match else None

    reviews = 0
    for pattern in _REVIEW_PATTERNS:
        match = pattern.search(plain)
        if match:
            reviews = int(match.group(1))
            break
    if reviews <= 0:
        return None

    start = re.search(r"Typy hovorů\s*:?", plain, re.I)
    end = re.search(r"Jméno volajícího\s*:?", plain, re.I)
    if not start or not end or end.start() <= start.end():
        return None
    section = plain[start.end():end.start()]

    label_counts = Counter(
        extract_source_label_counts("tellows", section, full_text=plain)
    )
    if not label_counts:
        return None

    verdict = classify_source_counts("tellows", label_counts, score=score)
    if verdict == "unknown":
        return None

    category = ", ".join("%s:%d" % item for item in label_counts.most_common(3))
    return Rec(
        number, verdict, category=category, score=score,
        reported_at=_reported_at(plain),
    )


class Source(ProfileSource):
    name = "tellows"

    def _listing_numbers(self, page):
        """Načte telefonní čísla z reálných odkazů na profily, ne z textu stránky."""
        parser = _NumberLinks()
        parser.feed(page or "")
        found, seen = [], set()
        for raw in parser.numbers:
            number = normalize(raw)
            if number and number not in seen:
                seen.add(number)
                found.append(number)
        return found

    def seed_numbers(self):
        """Čísla z posledních příspěvků i žebříčku nejhledanějších čísel."""
        found, seen = [], set()
        urls = [self.cfg["page_url"]]
        stats_url = self.cfg.get("stats_url")
        if stats_url and stats_url not in urls:
            urls.append(stats_url)
        page_counts = []
        for index, url in enumerate(urls):
            try:
                page = self.http.get(url)
            except Exception as exc:
                # Hlavní stránka s nejnovějšími komentáři je povinná.
                # Statistiky jsou pouze doplňkový zdroj; jejich výpadek
                # nesmí zastavit kontrolu aktuálních příspěvků.
                if index == 0:
                    raise
                print("-tellows doplňková statistika nedostupná: %s: %s" %
                      (type(exc).__name__, exc), flush=True)
                page_counts.append(None)
                continue
            page_numbers = self._listing_numbers(page)
            page_counts.append(len(page_numbers))
            for number in page_numbers:
                if number not in seen:
                    seen.add(number)
                    found.append(number)

        # Až po načtení všech výpisů vypíšeme skutečný součet.
        # Počty jednotlivých stránek zahrnují i profily, které se mezi
        # stránkami opakují; celkový počet je deduplikovaný.
        self.last_homepage_count = page_counts[0] if page_counts else 0
        self.last_stats_count = page_counts[1] if len(page_counts) > 1 else 0
        self.last_seed_count = len(found)
        stats_label = ("nenastaveno" if len(urls) < 2 else
                       "nedostupná" if self.last_stats_count is None else
                       str(self.last_stats_count))
        print("-tellows profily: hlavní stránka %s, statistiky %s, celkem %d jedinečných" %
              ("nedostupná" if self.last_homepage_count is None else self.last_homepage_count,
               stats_label, self.last_seed_count), flush=True)
        return found

    def detail_url(self, number):
        base = self.cfg["page_url"].rstrip("/") + "/"
        digits = normalize(number).lstrip("+")
        if digits.startswith("420") and len(digits) == 12:
            digits = digits[3:]
        return urljoin(base, "num/" + digits)

    def parse_detail(self, html_text, number):
        return parse_detail(html_text, number)

    def related_numbers(self, html_text):
        return self._listing_numbers(html_text)
