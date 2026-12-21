"""Parser vyhledatcislo.cz – pouze agregované štítky a statistiky, bez komentářů."""
import re
from datetime import datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from urllib.parse import urljoin

from base import Rec, ProfileSource, strip_html
from net import Blocked
from normalize import normalize
from vocabulary import extract_source_label_counts, classify_source_counts

_NUMBER_LINK = re.compile(
    r"""href\s*=\s*["'](?:https?://(?:www\.)?vyhledatcislo\.cz)?/cislo/(?:%2B|\+)?(\d{9,15})/?(?:[?#][^"']*)?["']""",
    re.I,
)
_RATING_COUNT = re.compile(r"Počet hodnocení\s*:\s*(\d+)\s*[×x]", re.I)
_RISK = re.compile(r"Míra nebezpečnosti\s*:\s*(\d{1,3})\s*%", re.I)
_LAST_RATING = re.compile(
    r"Poslední hodnocení\s*:\s*(\d{1,2}\.\s*\d{1,2}\.\s*\d{4})",
    re.I,
)


def _reported_at(plain):
    match = _LAST_RATING.search(plain or "")
    if not match:
        return None
    value = re.sub(r"\s+", "", match.group(1))
    try:
        date = datetime.strptime(value, "%d.%m.%Y")
    except ValueError:
        return None
    try:
        return int(date.replace(tzinfo=ZoneInfo("Europe/Prague")).timestamp())
    except ZoneInfoNotFoundError:
        return int(date.replace(tzinfo=timezone.utc).timestamp())


def parse_detail(html_text, number):
    """Vrátí pouze agregované počty kategorií a datum posledního hodnocení."""
    plain = strip_html(html_text or "")
    rating_match = _RATING_COUNT.search(plain)
    if not rating_match or int(rating_match.group(1)) <= 0:
        return None

    counts = extract_source_label_counts("vyhledatcislo", plain)
    if not counts:
        return None
    verdict = classify_source_counts("vyhledatcislo", counts)
    if verdict == "unknown":
        return None

    risk_match = _RISK.search(plain)
    risk = float(risk_match.group(1)) if risk_match else None
    category = ", ".join("%s:%d" % item for item in counts.items())
    return Rec(
        number,
        verdict,
        category=category,
        score=risk,
        reported_at=_reported_at(plain),
    )


class Source(ProfileSource):
    name = "vyhledatcislo"

    def _listing_numbers(self, page):
        found, seen = [], set()
        for raw in _NUMBER_LINK.findall(page or ""):
            number = normalize(raw)
            if number and number not in seen:
                seen.add(number)
                found.append(number)
        return found

    def seed_numbers(self):
        if self.cfg.get("consent_required") and not self.cfg.get("api_authorized", False):
            raise Blocked("vyhledatcislo.cz vyžaduje předchozí písemný souhlas provozovatele")
        return self._listing_numbers(self.http.get(self.cfg["page_url"]))

    def detail_url(self, number):
        base = self.cfg["page_url"].rstrip("/") + "/"
        return urljoin(base, "cislo/" + normalize(number).lstrip("+"))

    def parse_detail(self, html_text, number):
        return parse_detail(html_text, number)

    def related_numbers(self, html_text):
        return self._listing_numbers(html_text)
