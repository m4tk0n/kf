"""Veřejný parser tellows.cz – pouze strukturovaná data, bez textů komentářů."""
import html
import re
from collections import Counter
from urllib.parse import urljoin

from base import Rec, ListingSource, strip_html
from normalize import normalize


_NUMBER_LINK = re.compile(
    r"""<a\\b[^>]*href\\s*=\\s*["'](?:https?://(?:www\\.)?tellows\\.cz)?/num/(\\+?\\d{9,15})/?["'][^>]*>""",
    re.I,
)
_SCORE = re.compile(r"(?:tellows\\s+)?(?:skóre|score)\\s*(?:pro[^\\d]{0,40})?(?:[:=]?\\s*)([1-9])", re.I)
_REVIEWS = re.compile(r"(?:Hodnocení|Bewertungen|ratings?)\\s*:?\\s*(\\d+)", re.I)
_TYPE_LABELS = {
    "sms spam": "spam",
    "agresivní reklama": "spam",
    "telefonní teror": "spam",
    "ping call": "spam",
    "firma vymáhající dluhy": "spam",
    "výzkum veřejného mínění": "spam",
    "horká linka prodejce": "spam",
    "finanční past": "scam",
    "soutěž": "scam",
    "bezpečné číslo": "safe",
    "legitimní číslo": "safe",
}
_LABEL_RE = re.compile(
    r"(SMS spam|Agresivní reklama|Telefonní teror|Ping call|"
    r"Firma vymáhající dluhy|Výzkum veřejného mínění|Horká linka prodejce|"
    r"Finanční past|Soutěž|Bezpečné číslo|Legitimní číslo)\\s*(\\d+)\\s*(?:Zpráv|Hodnocení)",
    re.I,
)


def parse_detail(html_text, number):
    """Vrátí jen souhrnné počty hodnocení a typů; nikdy neukládá komentáře."""
    plain = strip_html(html.unescape(html_text or ""))
    score_match = _SCORE.search(plain)
    review_match = _REVIEWS.search(plain)
    score = float(score_match.group(1)) if score_match else None
    reviews = int(review_match.group(1)) if review_match else 0

    # Typy hovorů jsou v samostatné souhrnné sekci stránky.
    start = re.search(r"Typy hovorů", plain, re.I)
    end = re.search(r"Jméno volajícího", plain, re.I)
    section = plain[start.end():end.start()] if start and end and end.start() > start.end() else plain
    counts = Counter()
    for label, amount in _LABEL_RE.findall(section):
        key = _TYPE_LABELS[label.lower()]
        counts[key] += int(amount)

    if reviews <= 0:
        return None
    if not counts:
        # Bez jasného strukturovaného typu se záznam nezakládá jako nejasný.
        return None
    verdict = max(counts, key=lambda key: (counts[key], {"scam": 3, "spam": 2, "safe": 1}[key]))
    category = ", ".join("%s:%d" % item for item in counts.most_common(3))
    return Rec(number, verdict, category=category, score=score)


class Source(ListingSource):
    name = "tellows"

    def _listing_numbers(self, page):
        """Čísla pouze z odkazů na profily /num/; bez heuristického hledání v textech."""
        found, seen = [], set()
        for raw in _NUMBER_LINK.findall(page or ""):
            number = normalize(raw)
            if number and number not in seen:
                seen.add(number)
                found.append(number)
        return found

    def parse_page(self, html_text):
        # ListingSource.run se nepoužívá; detailní data se čtou níže.
        return []

    def run(self, max_items=None):
        base = self.cfg["page_url"].rstrip("/") + "/"
        listing = self.http.get(base)
        numbers = self._listing_numbers(listing)
        limit = int(max_items) if max_items else int(self.cfg.get("crawl_limit", 25))
        done = 0
        for number in numbers:
            if done >= limit:
                break
            url = urljoin(base, "num/" + number.lstrip("+"))
            detail_html = self.http.get(url)
            rec = parse_detail(detail_html, number)
            if rec is None:
                continue
            yield rec
            done += 1
