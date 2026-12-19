"""Tellows.cz parser.

The source is lookup-only: it enriches numbers already present in NUMBERSP.
Only fields tied to the current number are extracted. In particular, counts
from neighbouring-number cards and the new-rating form are never treated as
existing reviews.
"""
import re
from urllib.parse import urlparse

from bs4 import BeautifulSoup


SCORE_RE = re.compile(r"\bscore\s*[:=]?\s*([1-9])\b", re.I)
SCORE_IMAGE_RE = re.compile(r"(?:^|[/_-])s([1-9])(?:\.[a-z0-9]+)?$", re.I)
SEARCHES_RE = re.compile(r"\b(?:vyhledávání|vyhledavani|suchen|searches)\s*:\s*([\d\s.,]+)", re.I)
REVIEW_COUNT_RE = re.compile(r"^\s*(\d[\d\s.]*)\s+(?:hodnocení|hodnoceni|bewertungen|ratings?)\s*$", re.I)
LABEL_RE = re.compile(
    r"^\s*(posouzení|posouzeni|aktivita|vyhledávání|vyhledavani|město|mesto|"
    r"firma|společnost|název)\s*:\s*(.*?)\s*$",
    re.I,
)


def _clean(value):
    return " ".join((value or "").replace("\xa0", " ").split())


def _number_from_url(url):
    match = re.search(r"/num/(\+?\d{6,16})(?:/|$)", urlparse(url or "").path)
    return re.sub(r"\D", "", match.group(1)) if match else ""


def _integer(value):
    digits = re.sub(r"\D", "", value or "")
    return int(digits) if digits else None


def _label_values(node):
    """Read only explicitly labelled values inside Tellows' own details card."""
    values = {}
    if not node:
        return values
    text = node.get_text("\n", strip=True)
    lines = [_clean(line) for line in text.splitlines() if _clean(line)]
    for index, line in enumerate(lines):
        match = LABEL_RE.match(line)
        if not match:
            continue
        label, value = match.groups()
        key = {
            "posouzení": "assessment", "posouzeni": "assessment",
            "aktivita": "activity",
            "vyhledávání": "searches", "vyhledavani": "searches",
            "město": "location", "mesto": "location",
            "firma": "company", "společnost": "company", "název": "company",
        }[label.lower()]
        if not value and index + 1 < len(lines):
            value = lines[index + 1]
        if value:
            values[key] = _clean(value)
    return values


def _extract_score(soup):
    node = soup.select_one("#tellowsscore")
    if not node:
        return None
    for image in node.select("img[alt]"):
        match = SCORE_RE.search(image.get("alt", ""))
        if match:
            return int(match.group(1))
    for image in node.select("img[src]"):
        match = SCORE_IMAGE_RE.search(image.get("src", "").rsplit("/", 1)[-1])
        if match:
            return int(match.group(1))
    return None


def _number_from_title(title):
    match = re.search(r"\b(\d{6,16})\s*(?:\||-|$)", title or "")
    return match.group(1) if match else ""


def _extract_company(title, number, labelled_company=None):
    if labelled_company:
        value = _clean(labelled_company)
        if value:
            return value
    if not title or not number:
        return None
    # Example: "Company z region s 312606111 | Skóre telefonního čísla: 2"
    escaped = re.escape(number)
    match = re.match(
        rf"^\s*(.+?)\s+(?:z|ze|from)\s+.+?\s+(?:s|with)\s+{escaped}\s*(?:\||$)",
        title,
        re.I,
    )
    if match:
        candidate = _clean(match.group(1))
        if candidate and len(candidate) <= 160:
            return candidate
    return None


def _extract_reviews_for_current_number(soup, number):
    """Accept a count only when its containing number card links to this number.

    Tellows pages also show related-number cards. A bare '1 Hodnocení' anywhere
    on the page is therefore deliberately insufficient.
    """
    if not number:
        return None
    for node in soup.find_all(string=REVIEW_COUNT_RE):
        # Only trust the nearest explicit number-card container. Never inspect
        # broad parents such as #details/body that may contain neighbouring cards.
        card = node.find_parent(class_="numberlink")
        if not card:
            continue
        linked_numbers = {
            re.sub(r"\D", "", urlparse(a["href"]).path.rsplit("/", 1)[-1])
            for a in card.find_all("a", href=True)
            if "/num/" in urlparse(a["href"]).path
        }
        if number in linked_numbers:
            match = REVIEW_COUNT_RE.match(_clean(str(node)))
            if match:
                return _integer(match.group(1))
    return None


def parse_detail(html, hint=None):
    soup = BeautifulSoup(html or "", "html.parser")
    title = _clean(soup.title.get_text(" ", strip=True) if soup.title else "")
    number = _number_from_url(hint if isinstance(hint, str) and hint.startswith("http") else "")
    if not number:
        number = _number_from_title(title)
    # Prefer the page's canonical URL when it is available.
    if not number:
        canonical = soup.select_one('link[rel="canonical"][href], meta[property="og:url"][content]')
        if canonical:
            number = _number_from_url(canonical.get("href") or canonical.get("content") or "")

    details = soup.select_one("#details")
    labelled = _label_values(details)
    score = _extract_score(soup)
    searches = _integer(labelled.get("searches"))
    if searches is None:
        text = details.get_text(" ", strip=True) if details else ""
        match = SEARCHES_RE.search(text)
        if match:
            searches = _integer(match.group(1))

    company = _extract_company(title, number, labelled.get("company"))
    location = labelled.get("location")
    if location:
        location = re.sub(r"\s*-\s*Česká Republika\s*$", "", location, flags=re.I)
    region = None
    if number:
        region_match = re.search(
            rf"\bz\s+(.+?)\s+s\s+{re.escape(number)}(?:\s*\||$)",
            title,
            re.I,
        )
        if region_match:
            region = _clean(region_match.group(1))


    # Do not infer the NUMBERSP risk category from Tellows' separate 1-9 score.
    # The source's score and narrative assessment are retained as source evidence.
    page_text = soup.get_text("\n", strip=True)
    # Tellows explicitly states when the current number has no user reviews.
    # In that case score 5 / "neutrální" is only a default, not useful evidence.
    no_reviews = bool(re.search(
        r"dosud nebyly přidány žádné hodnocení",
        page_text,
        re.I,
    ))
    source_data = {
        "tellows_no_reviews": no_reviews,
        "tellows_score": score,
        "tellows_searches": searches,
        "tellows_assessment": labelled.get("assessment"),
        "tellows_activity": labelled.get("activity"),
        "tellows_location": location,
        "tellows_region": region,
        "tellows_review_count": _extract_reviews_for_current_number(soup, number),
        "tellows_comments": [],
        "tellows_comments_status": "not_extracted_unverified_markup",
    }
    return {
        "title": title,
        "text": page_text,
        "company": company,
        "category": "unknown",
        "source_label": labelled.get("assessment") or "",
        "category_source": "none",
        "source_data": source_data,
    }


def extract_links(html, page_url, num_re):
    # Tellows is a lookup source; it does not expose a crawlable phone directory.
    return {}
