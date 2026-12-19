"""Tellows.cz parser.

The source is lookup-only: it enriches numbers already present in NUMBERSP.
Only fields tied to the current number are extracted. In particular, counts
from neighbouring-number cards and the new-rating form are never treated as
existing reviews.
"""
import re
from urllib.parse import urlparse, urljoin, unquote

from bs4 import BeautifulSoup


SCORE_RE = re.compile(r"\bscore\s*[:=]?\s*([1-9])\b", re.I)
SCORE_IMAGE_RE = re.compile(r"(?:^|[/_-])s([1-9])(?:\.[a-z0-9]+)?$", re.I)
SEARCHES_RE = re.compile(r"\b(?:vyhledávání|vyhledavani|suchen|searches)\s*:\s*([\d\s.,]+)", re.I)
REVIEW_COUNT_RE = re.compile(r"^\s*(\d[\d\s.]*)\s+(?:hodnocení|hodnoceni|bewertungen|ratings?)\s*$", re.I)
REVIEW_FOR_NUMBER_RE = re.compile(r"^\s*(\d[\d\s.]*)\s+(?:hodnocení|hodnoceni)\s+pro\s+(\+?\d{6,16})\b", re.I)
REPORT_DATE_RE = re.compile(r"^\d{1,2}\.\d{1,2}\.\d{2,4}(?:\s+\d{1,2}:\d{2})?(?:\s+.*)?$")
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
    for node in soup.find_all(string=REVIEW_FOR_NUMBER_RE):
        match = REVIEW_FOR_NUMBER_RE.match(_clean(str(node)))
        if match and re.sub(r"\D", "", match.group(2)) == number:
            return _integer(match.group(1))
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



def _report_from_anchor(anchor, number):
    """Extract one homepage report only from the smallest DOM block tied to its number."""
    node = anchor
    candidates = []
    for _ in range(20):
        if node is None:
            break
        text = node.get_text("\n", strip=True)
        lines = [_clean(line) for line in text.splitlines() if _clean(line)]
        has_report = any(re.search(r"\bhlásil[ao]?\b|\bbylo přiděleno\b", line, re.I) for line in lines)
        has_count = any(
            (m := REVIEW_FOR_NUMBER_RE.match(line))
            and re.sub(r"\D", "", m.group(2)) == number
            for line in lines
        )
        has_date = any(REPORT_DATE_RE.match(line) for line in lines)
        if has_report and has_date and has_count:
            candidates.append(lines)
            break
        node = node.parent
    if not candidates:
        return None

    lines = candidates[0]
    report_line = next((line for line in lines if re.search(
        r"\bhlásil[ao]?\b|\bbylo přiděleno\b", line, re.I)), "")
    date_index = next((i for i, line in enumerate(lines) if REPORT_DATE_RE.match(line)), None)
    if not report_line or date_index is None:
        return None

    author = company = call_type = ""
    match = re.search(
        r"^(.+?)\s+hlásil[ao]?\s+(.+?)\s+s číslem\s+.*?\s+jako\s+(.+?)\s*$",
        report_line, re.I,
    )
    if match:
        author, company, call_type = (_clean(value) for value in match.groups())
    else:
        match = re.search(r"^Číslo\s+.*?\s+bylo přiděleno\s+(.+?)\s*$", report_line, re.I)
        if match:
            company = _clean(match.group(1))

    count = None
    for line in lines:
        match = REVIEW_FOR_NUMBER_RE.match(line)
        if match and re.sub(r"\D", "", match.group(2)) == number:
            count = _integer(match.group(1))
            break

    comment_lines = []
    for line in lines[date_index + 1:]:
        if REVIEW_FOR_NUMBER_RE.match(line) or REVIEW_COUNT_RE.match(line):
            break
        if not re.search(r"^(?:Tvé číslo|Majitel a adresa|Hodnocení|Input|Select)\b", line, re.I):
            comment_lines.append(line)

    comment = _clean(" ".join(comment_lines))
    return {
        "author": author or None,
        "company": company or None,
        "call_type": call_type or None,
        "date": lines[date_index],
        "text": comment or None,
        "review_count": count,
    }


def extract_latest_reports(html, page_url=None):
    """Read Tellows' homepage report cards; map comments to their exact phone number."""
    soup = BeautifulSoup(html or "", "html.parser")
    reports = {}
    for anchor in soup.find_all("a", href=True):
        url = urlparse(urljoin(page_url or "https://www.tellows.cz/", anchor["href"]))
        match = re.match(r"^/num/(\+?\d{6,16})/?$", unquote(url.path))
        if not match:
            continue
        number = re.sub(r"\D", "", match.group(1))
        report = _report_from_anchor(anchor, number)
        if not report:
            continue
        bucket = reports.setdefault(number, [])
        # The homepage may repeat the same report in multiple sections.
        if not any(
            old.get("date") == report.get("date") and old.get("text") == report.get("text")
            for old in bucket
        ):
            bucket.append(report)
    return reports


def _extract_profile_comments(soup, number):
    """Extract the review history rendered on a Tellows number profile."""
    if not number:
        return []

    lines = [_clean(line) for line in soup.get_text("\n", strip=True).splitlines()]
    lines = [line for line in lines if line]
    comments = []
    report_re = re.compile(r"\bhlásil[ao]?\b|\bnapsal[ao]?\b", re.I)
    number_re = re.compile(r"(?<!\d)(?:\+?420)?" + re.escape(number) + r"(?!\d)")
    date_re = re.compile(r"^\d{1,2}\.\d{1,2}\.\d{2,4}(?:\s+\d{1,2}:\d{2})?(?:\s+.*)?$")

    for index, line in enumerate(lines):
        if not report_re.search(line) or not number_re.search(line):
            continue

        date_index = next(
            (j for j in range(index + 1, min(index + 6, len(lines)))
             if date_re.match(lines[j])),
            None,
        )
        if date_index is None:
            continue

        author = company = call_type = ""
        match = re.search(
            r"^(.+?)\s+hlásil[ao]?\s+(.+?)\s+s číslem\s+.*?\s+jako\s+(.+?)\s*$",
            line, re.I,
        )
        if match:
            author, company, call_type = (_clean(value) for value in match.groups())
        else:
            match = re.search(
                r"^(.+?)\s+hlásil[ao]?\s+číslo\s+.*?\s+jako\s+(.+?)\s*$",
                line, re.I,
            )
            if match:
                author, call_type = (_clean(value) for value in match.groups())
            else:
                match = re.search(r"^(.+?)\s+napsal[ao]?\s*:", line, re.I)
                if match:
                    author = _clean(match.group(1))

        text_lines = []
        for candidate in lines[date_index + 1:]:
            if report_re.search(candidate) and number_re.search(candidate):
                break
            if re.match(r"^\d+\.\s*$", candidate):
                break
            if re.match(r"^(?:Odpovědět|Nové hodnocení|Tvé ohodnocení|Jméno volajícího|"
                        r"Druh hovoru|Vaše jméno|Komentář|E-mail|Please solve Captcha)\b",
                        candidate, re.I):
                break
            text_lines.append(candidate)

        review = {
            "author": author or None,
            "company": company or None,
            "call_type": call_type or None,
            "date": lines[date_index],
            "text": _clean(" ".join(text_lines)) or None,
        }
        if not any(
            old["date"] == review["date"] and old["text"] == review["text"]
            and old["author"] == review["author"]
            for old in comments
        ):
            comments.append(review)

    return comments


def merge_comments(profile_comments, homepage_reports):
    """Merge full profile history with recent homepage cards without data loss."""
    merged = []
    for item in (profile_comments or []) + (homepage_reports or []):
        if not isinstance(item, dict):
            continue
        key = (item.get("date"), item.get("text"), item.get("author"))
        if not any((old.get("date"), old.get("text"), old.get("author")) == key
                   for old in merged):
            merged.append(item)
    return merged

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
    profile_comments = _extract_profile_comments(soup, number)
    review_count = _extract_reviews_for_current_number(soup, number)
    if review_count is None:
        count_match = re.search(r"^\s*Hodnocení\s*:\s*(\d[\d\s.]*)\s*$",
                                page_text, re.I | re.M)
        if count_match:
            review_count = _integer(count_match.group(1))

    source_data = {
        "tellows_no_reviews": no_reviews,
        "tellows_score": score,
        "tellows_searches": searches,
        "tellows_assessment": labelled.get("assessment"),
        "tellows_activity": labelled.get("activity"),
        "tellows_location": location,
        "tellows_region": region,
        "tellows_review_count": review_count,
        "tellows_comments": profile_comments,
        "tellows_comments_status": (
            "extracted" if profile_comments else
            "no_reviews" if no_reviews else
            "not_extracted_unverified_markup"
        ),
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
