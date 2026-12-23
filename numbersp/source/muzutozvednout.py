"""Parser muzutozvednout.cz – pouze souhrnné počty a datum, bez textů recenzí."""
import random
import re
import time
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from base import Rec, ProfileSource, strip_html
from normalize import normalize
from vocabulary import classify_source_counts

_LINK = re.compile(
    r"""(?:href|data-href|data-url)\s*=\s*["']?"""
    r"""(?:(?:https?:)?//(?:www\.)?muzutozvednout\.cz)?(?:\./|/)?"""
    r"""telefonni-cislo/(?:\+|%2B)?(\d{9,14})/?(?=["'?#\s>])""",
    re.I,
)
# Výchozí profil pro sběr, když titulní stránka žádné číslo nenabídne.
_START_NUMBERS = ("774902464",)
_RATINGS = re.compile(r'(?is)<div class="ratings">(.*?)</div>')
_CATEGORIES = re.compile(r'(?is)<div class="categories">(.*?)</div>')
_ITEM = re.compile(r"(?is)<li>\s*<b>\s*(\d+)\s*[x×]\s*(.*?)</b>")
_DATE = re.compile(r'datetime="(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})"')


def _counts(pattern, html_text):
    block = pattern.search(html_text or "")
    if not block:
        return {}
    return {strip_html(name).casefold(): int(n) for n, name in _ITEM.findall(block.group(1))}


def _epoch(value):
    parsed = datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
    try:
        zone = ZoneInfo("Europe/Prague")
    except ZoneInfoNotFoundError:
        zone = timezone(timedelta(hours=1))
    return int(parsed.replace(tzinfo=zone).timestamp())


def parse_detail(html_text, number):
    """Vrátí Rec, nebo None, pokud hodnocení není jednoznačné."""
    ratings = _counts(_RATINGS, html_text)
    negative = ratings.get("negativní", 0)
    positive = ratings.get("pozitivní", 0)
    neutral = ratings.get("neutrální", 0)
    categories = _counts(_CATEGORIES, html_text)

    if positive > negative and positive > neutral:
        verdict = "safe"
    elif negative > positive and negative > neutral:
        verdict = classify_source_counts("muzutozvednout", categories)
        if verdict in ("unknown", "safe"):
            verdict = "spam"
    else:
        return None

    dates = _DATE.findall(html_text)
    return Rec(
        number, verdict,
        category=", ".join("%s:%d" % item for item in categories.items()),
        reported_at=_epoch(max(dates)) if dates else None,
    )


class Source(ProfileSource):
    name = "muzutozvednout"

    def _listing_numbers(self, page):
        found = (normalize(raw) for raw in _LINK.findall(page or ""))
        return list(dict.fromkeys(n for n in found if n))

    def seed_numbers(self):
        cached = self.__dict__.get("_seeds")
        if cached is None:
            page = self.http.get(self.cfg["page_url"])
            cached = self._seeds = self._listing_numbers(page)
        return list(cached)

    db_start = ()  # čísla z DB s nejnovějšími komentáři, doplní runner

    def collect(self, max_items=None):
        """Bez čísel z titulní stránky začne náhodnými čísly z DB."""
        if not self.seed_numbers():
            pool = list(self.db_start)
            start = random.sample(pool, min(5, len(pool))) or self.cfg.get("start_numbers", _START_NUMBERS)
            start = list(dict.fromkeys(n for n in map(normalize, start) if n))
            # Výchozí profily se otevřou znovu a jako první, i když už byly navštíveny.
            visited = self._state_value("visited", {})
            visited = visited if isinstance(visited, dict) else dict.fromkeys(visited, int(time.time()))
            for number in start:
                visited.pop(number, None)
            queue = [n for n in self._state_value("queue", []) if n not in start]
            self._save_state(start + queue, visited)
            self._seeds = start
            print("-muzutozvednout: sběr začíná od " + ", ".join(start), flush=True)
        yield from super().collect(max_items)

    def detail_url(self, number):
        digits = normalize(number).lstrip("+")
        digits = digits[3:] if digits.startswith("420") else "00" + digits
        return self.cfg["page_url"].rstrip("/") + "/telefonni-cislo/" + digits

    def parse_detail(self, html_text, number):
        return parse_detail(html_text, number)

    def related_numbers(self, html_text):
        return self._listing_numbers(html_text)
