"""Parser tellows.cz – pouze strukturovaná data, bez textů komentářů."""
import html
import json
import re
import urllib.error
from collections import Counter, deque
from datetime import datetime, timedelta
from urllib.parse import urljoin
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from base import Rec, ListingSource, strip_html
from normalize import normalize
from vocabulary import classify_source_counts, extract_source_label_counts


_NUMBER_LINK = re.compile(
    r"""href\s*=\s*["'](?:https?://(?:www\.)?tellows\.cz)?/num/(?:%2B|\+)?(\d{9,15})/?(?:[?#][^"']*)?["']""",
    re.I,
)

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
        return int((parsed - timedelta(hours=offset)).replace(
            tzinfo=ZoneInfo("UTC")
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


class Source(ListingSource):
    name = "tellows"

    def _listing_numbers(self, page):
        found, seen = [], set()
        for raw in _NUMBER_LINK.findall(page or ""):
            number = normalize(raw)
            if number and number not in seen:
                seen.add(number)
                found.append(number)
        return found

    def _detail_url(self, number):
        base = self.cfg["page_url"].rstrip("/") + "/"
        digits = normalize(number).lstrip("+")
        if digits.startswith("420") and len(digits) == 12:
            digits = digits[3:]
        return urljoin(base, "num/" + digits)

    def _seed_numbers(self):
        """Čísla z posledních příspěvků i žebříčku nejhledanějších čísel."""
        found, seen = [], set()
        urls = [self.cfg["page_url"]]
        stats_url = self.cfg.get("stats_url")
        if stats_url and stats_url not in urls:
            urls.append(stats_url)
        for url in urls:
            page = self.http.get(url)
            for number in self._listing_numbers(page):
                if number not in seen:
                    seen.add(number)
                    found.append(number)
        self.last_seed_count = len(found)
        return found

    def _get_detail(self, number):
        try:
            return self.http.get(self._detail_url(number))
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            raise

    def parse_page(self, html_text):
        return []

    def run(self, max_items=None):
        numbers = self._seed_numbers()
        checked = classified = 0
        for number in numbers:
            if max_items is not None and checked >= max_items:
                break
            detail_html = self._get_detail(number)
            checked += 1
            record = parse_detail(detail_html, number) if detail_html else None
            if record is not None:
                classified += 1
                yield record
            else:
                print("-Tellows URL bez použitelného hodnocení: %s" % number, flush=True)
        self.last_run_stats = {"checked": checked, "classified": classified}

    def collect(self, max_items=None):
        fresh = self._seed_numbers()
        try:
            queue_data = json.loads(self.state.get("tellows_queue", "[]"))
            visited_data = json.loads(self.state.get("tellows_visited", "[]"))
        except (TypeError, ValueError, AttributeError):
            queue_data, visited_data = [], []

        queue, queued = deque(), set()
        visited = set(visited_data if isinstance(visited_data, list) else [])
        for number in queue_data if isinstance(queue_data, list) else []:
            if number not in visited and number not in queued:
                queue.append(number)
                queued.add(number)
        for number in fresh:
            if number not in visited and number not in queued:
                queue.append(number)
                queued.add(number)

        checked = classified = 0
        while queue and (max_items is None or checked < max_items):
            number = queue.popleft()
            queued.discard(number)
            if number in visited:
                continue
            detail_html = self._get_detail(number)
            checked += 1
            visited.add(number)
            if detail_html:
                record = parse_detail(detail_html, number)
                if record is not None:
                    classified += 1
                    yield record
                else:
                    print("-Tellows bez použitelného hodnocení: %s" % number, flush=True)
                for related in self._listing_numbers(detail_html):
                    if related not in visited and related not in queued:
                        queue.append(related)
                        queued.add(related)
            else:
                print("-Tellows profil nedostupný: %s" % number, flush=True)
            if self.state is not None:
                self.state.set("tellows_queue", json.dumps(list(queue), ensure_ascii=False))
                self.state.set("tellows_visited", json.dumps(sorted(visited), ensure_ascii=False))

        if self.state is not None:
            self.state.set("tellows_queue", json.dumps(list(queue), ensure_ascii=False))
            self.state.set("tellows_visited", json.dumps(sorted(visited), ensure_ascii=False))
        self.last_run_stats = {"checked": checked, "classified": classified, "queued": len(queue)}
        print("-Tellows: otevřeno nových detailů %d, jednoznačně klasifikováno %d, bez použitelného hodnocení %d; ve frontě čeká %d dalších profilů" %
              (checked, classified, checked - classified, len(queue)), flush=True)

    def recheck_stale(self, numbers, max_items=None):
        checked = 0
        for number in numbers:
            if max_items is not None and checked >= max_items:
                break
            e164 = normalize(number)
            if not e164:
                continue
            detail_html = self._get_detail(e164)
            checked += 1
            if detail_html:
                record = parse_detail(detail_html, e164)
                if record is not None:
                    yield record
