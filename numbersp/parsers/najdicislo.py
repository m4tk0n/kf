"""Parser for Najdicislo.cz detail pages.

Only the site's explicit community verdict is mapped to a risk category.
Editorial text, report reasons and individual comments are retained as evidence,
but are never treated as an independent verdict.
"""
import re
from bs4 import BeautifulSoup
from .base import detail, links


VERDICT_RE = re.compile(
    r"Uživatelé\\b.*?nejčastěji\\s+označují\\s+jako\\s+"
    r"(bezpečné|užitečné|důvěryhodné|neutrální|obtěžující|otravné|nebezpečné)",
    re.I | re.S,
)
RATINGS = {
    "nebezpečné": "scam",
    "obtěžující": "spam",
    "otravné": "spam",
    "neutrální": "neutral",
    "bezpečné": "safe",
    "užitečné": "safe",
    "důvěryhodné": "safe",
}
VERDICT_LABELS = {
    "užitečné": "safe",
    "důvěryhodné": "safe",
    "neutrální": "neutral",
    "otravné": "spam",
    "nebezpečné": "scam",
}
COMMENT_HEADER_RE = re.compile(
    r"^(Užitečné|Důvěryhodné|Neutrální|Otravné|Nebezpečné)\\s*·\\s*"
    r"(.*?)\\s*·\\s*(\\d{1,2}\\.\\s*\\d{1,2}\\.\\s*\\d{4}"
    r"(?:\\s+\\d{1,2}:\\d{2})?)$",
    re.I,
)
DATE_RE = re.compile(r"^\\d{1,2}\\.\\s*\\d{1,2}\\.\\s*\\d{4}$")
STOP_COMMENT_RE = re.compile(
    r"^(?:Vaše zkušenosti|Právě přidaná čísla|Nejrizikovější čísla|"
    r"Přidejte|Přidat telefonní číslo|Copyright)",
    re.I,
)


def _first_match(pattern, text, cast=None):
    match = pattern.search(text)
    if not match:
        return None
    value = match.group(1).strip()
    if cast:
        try:
            return cast(value)
        except (TypeError, ValueError):
            return None
    return value


def _extract_comments(lines):
    comments = []
    current = None
    body = []

    def finish():
        nonlocal current, body
        if current:
            current["text"] = " ".join(part for part in body if part).strip()
            if current["text"]:
                comments.append(current)
        current, body = None, []

    for line in lines:
        line = " ".join(line.split())
        header = COMMENT_HEADER_RE.match(line)
        if header:
            finish()
            label = header.group(1).lower()
            reason = header.group(2).strip()
            current = {
                "label": label,
                "category": VERDICT_LABELS[label],
                "reported_reason": reason or None,
                "date": header.group(3).strip(),
            }
            continue
        if current is None:
            continue
        if re.match(r"^(?:Souhlasím|Nesouhlasím)\\s*\\(", line, re.I):
            counts = re.findall(r"(?:Souhlasím|Nesouhlasím)\\s*\\((\\d+)\\)", line, re.I)
            if counts:
                current["agree"] = int(counts[0])
            if len(counts) > 1:
                current["disagree"] = int(counts[1])
            finish()
            continue
        if STOP_COMMENT_RE.match(line) or COMMENT_HEADER_RE.match(line):
            finish()
            continue
        if line and not DATE_RE.match(line):
            body.append(line)
    finish()
    return comments


def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    soup = BeautifulSoup(html or "", "html.parser")
    for node in soup(["script", "style", "noscript"]):
        node.decompose()
    text = soup.get_text("\\n", strip=True)
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    source_data = result.setdefault("source_data", {})

    risk = _first_match(
        re.compile(r"Úroveň\\s+rizika\\s*:\\s*(\\d{1,3})\\s*%", re.I),
        text, int,
    )
    rating_count = _first_match(
        re.compile(r"Počet\\s+hodnocení\\s*:\\s*(\\d+)\\s*(?:×|x)?", re.I),
        text, int,
    )
    views = _first_match(
        re.compile(r"Počet\\s+zobrazení\\s*:\\s*(\\d+)\\s*(?:×|x)?", re.I),
        text, int,
    )
    last_added = _first_match(
        re.compile(r"Naposledy\\s+přidáno\\s*:\\s*(\\d{1,2}\\.\\s*\\d{1,2}\\.\\s*\\d{4})", re.I),
        text,
    )
    reported = _first_match(
        re.compile(r"Hlášeno\\s+jako\\s*:\\s*(.+)", re.I),
        text,
    )
    if risk is not None:
        source_data["risk_percent"] = risk
    if rating_count is not None:
        source_data["rating_count"] = rating_count
    if views is not None:
        source_data["view_count"] = views
    if last_added:
        source_data["last_added"] = last_added
    if reported:
        source_data["reported_as"] = reported
        reason_counts = re.findall(r"([^,;()]+?)\\s*\\((\\d+)\\s*(?:×|x)\\)", reported, re.I)
        if reason_counts:
            source_data["reported_reason_counts"] = {
                label.strip(" ⚠️"): int(count) for label, count in reason_counts
            }

    editorial = re.search(
        r"Zkušenost\\s+redakce\\s*:\\s*(.*?)(?=Shrnutí\\s+uživatelských\\s+zkušeností|"
        r"Přidejte\\s+vaši\\s+zkušenost|$)",
        text, re.I | re.S,
    )
    if editorial:
        value = " ".join(editorial.group(1).split())
        if value:
            source_data["editorial_experience"] = value

    summary = re.search(
        r"Shrnutí\\s+uživatelských\\s+zkušeností\\s*(.*?)(?=Přidejte\\s+vaši\\s+zkušenost|"
        r"Vaše\\s+zkušenosti\\s+s\\s+číslem|$)",
        text, re.I | re.S,
    )
    if summary:
        value = " ".join(summary.group(1).split())
        if value:
            source_data["community_summary"] = value

    verdict = VERDICT_RE.search(text)
    if verdict:
        label = " ".join(verdict.group(1).lower().split())
        result["category"] = RATINGS[label]
        result["source_label"] = label
        result["category_source"] = "community_summary_verdict"
        source_data["community_verdict"] = label
    elif rating_count == 0:
        result["category"] = "unknown"
        result["source_label"] = ""
        result["category_source"] = "no_ratings"

    comments = _extract_comments(lines)
    if comments:
        source_data["comments"] = comments
        counts = {}
        for comment in comments:
            counts[comment["label"]] = counts.get(comment["label"], 0) + 1
        source_data["comment_verdict_counts"] = counts

    return result


def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
