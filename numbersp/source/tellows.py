"""Veřejný parser tellows.cz – pouze strukturovaná data, bez textů komentářů."""
import html
import json
import re
import urllib.error
from collections import Counter, deque
from urllib.parse import urljoin

from base import Rec, ListingSource, strip_html
from normalize import normalize


_NUMBER_LINK = re.compile(
    r"""href\s*=\s*["'](?:https?://(?:www\.)?tellows\.cz)?/num/(?:%2B|\+)?(\d{9,15})/?(?:[?#][^"']*)?["']""",
    re.I,
)

# Tellows uvádí typy jako souhrnné počty "Zpráv". Text jednotlivých komentářů
# se z detailu nikdy neparsuje ani neukládá.
_TYPE_LABELS = {
    "Finanční past": "scam",
    "Soutěž": "scam",
    "Nákladová past": "scam",
    "Podvod": "scam",
    "SMS spam": "spam",
    "Agresivní reklama": "spam",
    "Telefonní teror": "spam",
    "Ping call": "spam",
    "Firma vymáhající dluhy": "spam",
    "Výzkum veřejného mínění": "spam",
    "Horká linka prodejce": "spam",
    "Bezpečné číslo": "safe",
    "Legitimní číslo": "safe",
}
_LABEL_PATTERN = re.compile(
    r"(?<![\w])(" + "|".join(
        re.escape(label) for label in sorted(_TYPE_LABELS, key=len, reverse=True)
    ) + r")\s*(\d+)\s*(?:Zpráv|Hodnocení|Bewertungen|ratings?)",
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


def parse_detail(html_text, number):
    """Vrátí pouze souhrnný verdikt a počty typů; komentáře se ignorují."""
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

    label_counts = Counter()
    verdict_counts = Counter()
    for label, amount in _LABEL_PATTERN.findall(section):
        key = next(
            verdict for known, verdict in _TYPE_LABELS.items()
            if known.lower() == label.lower()
        )
        label_counts[label] += int(amount)
        verdict_counts[key] += int(amount)

    # Některé profily uvádějí kategorii také v krátkém souhrnu nad statistikou.
    if not verdict_counts:
        for label, verdict in _TYPE_LABELS.items():
            match = re.search(
                r"(\d+)\s*krát\s+hodnoceno\s+jako\s+" + re.escape(label),
                plain, re.I,
            )
            if match:
                amount = int(match.group(1))
                label_counts[label] += amount
                verdict_counts[verdict] += amount

    if not verdict_counts:
        return None

    priority = {"scam": 3, "spam": 2, "safe": 1}
    verdict = max(verdict_counts, key=lambda key: (verdict_counts[key], priority[key]))
    category = ", ".join("%s:%d" % item for item in label_counts.most_common(3))
    return Rec(number, verdict, category=category, score=score)


class Source(ListingSource):
    name = "tellows"

    def _listing_numbers(self, page):
        """Vrátí pouze telefonní profily z odkazů /num/; nečte text komentářů."""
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

    def _get_detail(self, number):
        try:
            return self.http.get(self._detail_url(number))
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            raise

    def parse_page(self, html_text):
        """Nejnovější profily z titulní stránky; detail se kontroluje samostatně."""
        return []

    def run(self, max_items=None):
        """Kontrola profilů odkazovaných z aktuální titulní stránky."""
        listing = self.http.get(self.cfg["page_url"])
        numbers = self._listing_numbers(listing)
        limit = int(max_items) if max_items else int(self.cfg.get("latest_limit", 25))
        checked = 0
        for number in numbers:
            if checked >= limit:
                break
            detail_html = self._get_detail(number)
            checked += 1
            if not detail_html:
                continue
            rec = parse_detail(detail_html, number)
            if rec is not None:
                yield rec

    def collect(self, max_items=None):
        """Pokračuje v průchodu profily tam, kde skončilo minulé spuštění.

        Fronta dosud neprobraných čísel a historie navštívených profilů se
        ukládají do SQLite přes stav zdroje. Opakované spuštění tak nezačíná
        znovu prvními profily z titulní stránky.
        """
        listing = self.http.get(self.cfg["page_url"])
        fresh = self._listing_numbers(listing)

        try:
            queue_data = json.loads(self.state.get("tellows_queue", "[]"))
            visited_data = json.loads(self.state.get("tellows_visited", "[]"))
        except (TypeError, ValueError, AttributeError):
            queue_data, visited_data = [], []

        queue = deque()
        queued = set()
        visited = set(visited_data if isinstance(visited_data, list) else [])

        # Neprobrané profily z předchozího běhu mají přednost.
        for number in queue_data if isinstance(queue_data, list) else []:
            if number not in visited and number not in queued:
                queue.append(number)
                queued.add(number)

        # Nové profily z titulní stránky doplníme až za rozpracovanou frontu.
        for number in fresh:
            if number not in visited and number not in queued:
                queue.append(number)
                queued.add(number)

        limit = int(max_items) if max_items else int(self.cfg.get("crawl_limit", 100))
        checked = 0
        classified = 0

        while queue and checked < limit:
            number = queue.popleft()
            queued.discard(number)
            if number in visited:
                continue

            detail_html = self._get_detail(number)
            checked += 1
            visited.add(number)

            if detail_html:
                rec = parse_detail(detail_html, number)
                if rec is not None:
                    classified += 1
                    yield rec

                # Z detailu se přidávají jen odkazy na další telefonní profily.
                for related in self._listing_numbers(detail_html):
                    if related not in visited and related not in queued:
                        queue.append(related)
                        queued.add(related)

            # Uložit postup po každém detailu: přerušení běhu nezpůsobí
            # opakování již otevřených profilů při dalším spuštění.
            if self.state is not None:
                self.state.set("tellows_queue", json.dumps(list(queue), ensure_ascii=False))
                self.state.set("tellows_visited", json.dumps(list(visited)[-10000:], ensure_ascii=False))

        if self.state is not None:
            self.state.set("tellows_queue", json.dumps(list(queue), ensure_ascii=False))
            self.state.set("tellows_visited", json.dumps(list(visited)[-10000:], ensure_ascii=False))

        print("-Tellows: otevřeno nových detailů %d, jednoznačně klasifikováno %d, bez použitelného hodnocení %d; ve frontě čeká %d dalších profilů" %
              (checked, classified, checked - classified, len(queue)), flush=True)

    def recheck_stale(self, numbers, max_items=None):
        """Znovu načte detail konkrétních starších čísel."""
        limit = int(max_items) if max_items else len(numbers)
        checked = 0
        for number in numbers:
            if checked >= limit:
                break
            e164 = normalize(number)
            if not e164:
                continue
            detail_html = self._get_detail(e164)
            checked += 1
            if not detail_html:
                continue
            rec = parse_detail(detail_html, e164)
            if rec is not None:
                yield rec
