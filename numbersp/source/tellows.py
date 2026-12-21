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
from vocabulary import classify_source_label, extract_source_label_counts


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
    re.compile(r"Hodnocení\s*:\s*(\d+)", re.I),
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


_SCORE_IMG = re.compile(r"""alt\s*=\s*["'][^"']*\bScore\s*([1-9])\b""", re.I)
_SCORE_SRC = re.compile(r"/images/score/s([1-9])\.(?:jpg|png|gif|webp)", re.I)
_TYPES_HEAD = re.compile(r"Typy hovorů\s*:?", re.I)
_CALLER_HEAD = re.compile(r"Jméno volajícího\s*:?", re.I)


def _score(raw_html, plain):
    """tellows skóre 1–9: na stránce je jen v obrázku (alt/src), ne v textu."""
    for pattern, text in ((_SCORE_IMG, raw_html), (_SCORE_SRC, raw_html), (_SCORE, plain)):
        match = pattern.search(text or "")
        if match:
            return float(match.group(1))
    return None


def _type_counts(plain):
    """Rozdělení typů hovorů. Stránka má „Typy hovorů:“ dvakrát: nahoře jen souhrn
    bez počtů, níže (Distribuce typů volání) s počty. Bere se blok s nejvíce hlasy;
    jako záloha slouží věta „Nkrát hodnoceno jako …“."""
    best = Counter()
    for head in _TYPES_HEAD.finditer(plain):
        end = _CALLER_HEAD.search(plain, head.end())
        if not end:
            continue
        counts = Counter(extract_source_label_counts("tellows", plain[head.end():end.start()]))
        if sum(counts.values()) > sum(best.values()):
            best = counts
    if best:
        return best
    return Counter(extract_source_label_counts("tellows", "", full_text=plain))


def parse_detail(html_text, number):
    """Vrátí pouze souhrnný verdikt, počty typů a datum nejnovějšího příspěvku.

    Neukládá se nic nejednoznačného: bez počtu hodnocení, bez známého typu nebo
    při shodě dvou verdiktů vrací None."""
    plain = strip_html(html.unescape(html_text or ""))
    score = _score(html_text, plain)

    reviews = 0
    for pattern in _REVIEW_PATTERNS:
        match = pattern.search(plain)
        if match:
            reviews = int(match.group(1))
            break
    if reviews <= 0:
        return Rec(number, "unknown", score=score,
                   reported_at=_reported_at(plain))

    label_counts = _type_counts(plain)
    if not label_counts:
        return Rec(number, "unknown", score=score,
                   reported_at=_reported_at(plain))

    totals = Counter()
    for label, amount in label_counts.items():
        verdict = classify_source_label("tellows", label, score)
        if verdict != "unknown":
            totals[verdict] += amount
    if not totals:
        return Rec(number, "unknown", category=", ".join(
            "%s:%d" % item for item in label_counts.most_common(3)
        ), score=score, reported_at=_reported_at(plain))
    ranked = totals.most_common()
    if len(ranked) > 1 and ranked[0][1] == ranked[1][1]:
        return Rec(number, "unknown", category=", ".join(
            "%s:%d" % item for item in label_counts.most_common(3)
        ), score=score, reported_at=_reported_at(plain))
    verdict = ranked[0][0]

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
        cached = self.__dict__.get("_seeds")
        if cached is not None:              # další fáze stejného průchodu: bez nového stahování
            return list(cached)
        found, seen = [], set()
        urls = [self.cfg["page_url"]]
        stats_url = self.cfg.get("stats_url")
        if stats_url and stats_url not in urls:
            urls.append(stats_url)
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
                continue
            for number in self._listing_numbers(page):
                if number not in seen:
                    seen.add(number)
                    found.append(number)
        self.last_seed_count = len(found)
        self._seeds = list(found)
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
