"""Parser for Najdicislo.cz detail pages (WordPress theme with ``kmv-*`` classes).

Only the site's explicit community verdict ("Uživatelé ... nejčastěji označují
jako X") is mapped to a risk category. Editorial text, report reasons and
individual comments are retained as evidence, but never as an independent
verdict.
"""
import re
from bs4 import BeautifulSoup
from .base import detail, links


VERDICT_RE = re.compile(
    r"(?:Uživatelé|Návštěvníci)\b.*?nejčastěji\s+označují\s+jako\s+"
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
    "obtěžující": "spam",
    "nebezpečné": "scam",
}
# CSS class suffix of <article class="kmv-review kmv-review-XXX">
CLASS_LABELS = {
    "uzitecne": "užitečné",
    "bezpecne": "důvěryhodné",
    "neutralni": "neutrální",
    "obtezujici": "otravné",
    "otravne": "otravné",
    "nebezpecne": "nebezpečné",
}
REASON_COUNT_RE = re.compile(r"([^,;()]+?)\s*\((\d+)\s*(?:×|x)\)", re.I)
PLACEHOLDER_RE = re.compile(r"viz\s+komentáře", re.I)
BOX_HEADING_RE = re.compile(
    r"^\W*(?:Nejrizikovější\s+čísla|Právě\s+přidaná\s+čísla|Z\s+blogu)", re.I
)


def _norm(value):
    return " ".join((value or "").split())


def _strip_leading_symbols(value):
    """Drop leading emoji/punctuation such as '⚠️ ' or '💬 '."""
    return re.sub(r"^[^\w]+", "", _norm(value), flags=re.UNICODE).strip()


def _int(value):
    match = re.search(r"\d+", value or "")
    return int(match.group(0)) if match else None


def _clean_soup(html):
    soup = BeautifulSoup(html or "", "html.parser")
    for node in soup(["script", "style", "noscript", "svg", "nav", "header", "footer", "aside"]):
        node.decompose()
    # "Nejrizikovější čísla", blog teasers... belong to other numbers/pages.
    for section in soup.find_all("section"):
        if BOX_HEADING_RE.match(_norm(section.get_text(" ", strip=True))):
            section.decompose()
    return soup


def _rows(root):
    """{'úroveň rizika': '100 %', ...} from <div class="kmv-row"><strong>k:</strong><span>v</span>."""
    out = {}
    for row in root.select(".kmv-row"):
        key = row.find("strong")
        if not key:
            continue
        name = _norm(key.get_text(" ", strip=True)).rstrip(":").strip().lower()
        key.extract()
        out[name] = _norm(row.get_text(" ", strip=True))
    return out


def _extract_comments(root):
    comments = []
    seen = set()
    for article in root.select("article.kmv-review"):
        title = article.select_one(".kmv-review-title")
        label = _norm(title.get_text(" ", strip=True)).lower() if title else ""
        if label not in VERDICT_LABELS:
            for cls in article.get("class", []):
                suffix = cls.replace("kmv-review-", "", 1)
                if cls.startswith("kmv-review-") and suffix in CLASS_LABELS:
                    label = CLASS_LABELS[suffix]
                    break
        if label not in VERDICT_LABELS:
            continue
        body = article.select_one(".kmv-review-text")
        text = _norm(body.get_text(" ", strip=True)) if body else ""
        if not text:
            continue
        review_id = None
        id_input = article.find("input", attrs={"name": "review_id"})
        if id_input and id_input.get("value"):
            review_id = id_input["value"]
        key = review_id or (label, text)
        if key in seen:
            continue
        seen.add(key)
        item = {"label": label, "category": VERDICT_LABELS[label], "text": text}
        if review_id:
            item["review_id"] = review_id
        when = article.find("time")
        if when:
            item["date"] = _norm(when.get_text(" ", strip=True))
            if when.get("datetime"):
                item["date_iso"] = when["datetime"]
        for button in article.select("button[name=vote_type]"):
            count = _int(button.get_text(" ", strip=True))
            if count is None:
                continue
            if button.get("value") == "helpful":
                item["agree"] = count
            elif button.get("value") == "not_helpful":
                item["disagree"] = count
        comments.append(item)
    return comments


def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    soup = _clean_soup(html)
    root = soup.find("main") or soup
    text = root.get_text("\n", strip=True)
    source_data = result.setdefault("source_data", {})

    rows = _rows(BeautifulSoup(str(root), "html.parser"))

    risk = _int(rows.get("úroveň rizika"))
    rating_count = _int(rows.get("počet hodnocení"))
    views = _int(rows.get("počet zobrazení"))
    last_added = rows.get("naposledy přidáno")
    reported = rows.get("hlášeno jako")

    # Fallbacks for pages whose rows are not in kmv-row markup.
    if risk is None:
        m = re.search(r"Úroveň\s+rizika\s*:\s*(\d{1,3})\s*%", text, re.I)
        risk = int(m.group(1)) if m else None
    if rating_count is None:
        m = re.search(r"Počet\s+hodnocení\s*:\s*(\d+)", text, re.I)
        rating_count = int(m.group(1)) if m else None
    if rating_count is None:
        m = re.search(r"(\d+)\s+hodnocení", text, re.I)
        rating_count = int(m.group(1)) if m else None

    if risk is not None:
        source_data["risk_percent"] = risk
    if rating_count is not None:
        source_data["rating_count"] = rating_count
    if views is not None:
        source_data["view_count"] = views
    if last_added:
        source_data["last_added"] = last_added
    # "💬 viz komentáře níže" is a placeholder, not a report reason.
    if reported and not PLACEHOLDER_RE.search(reported) and REASON_COUNT_RE.search(reported):
        source_data["reported_as"] = reported
        source_data["reported_reason_counts"] = {
            _strip_leading_symbols(label): int(count)
            for label, count in REASON_COUNT_RE.findall(reported)
        }

    # Page header / intro: number as printed, carrier, country, search count.
    number_node = root.select_one(".kmv-hero-number")
    if number_node:
        source_data["page_number"] = re.sub(r"\D", "", number_node.get_text())
    chips = [_norm(c.get_text(" ", strip=True)) for c in root.select(".kmv-hero-chip")]
    for chip in chips:
        cleaned = _strip_leading_symbols(chip)
        if chip.startswith("📶") and cleaned:
            source_data["carrier"] = cleaned
        elif cleaned and "country" not in source_data:
            source_data["country_label"] = cleaned
    intro = root.select_one(".kmv-phone-intro")
    if intro:
        intro_text = _norm(intro.get_text(" ", strip=True))
        m = re.search(r"vyhledalo\s+(\d+)\s+uživatel", intro_text, re.I)
        if m:
            source_data["search_count"] = int(m.group(1))
        m = re.search(r"je\s+(.+?)\s+telefonní\s+číslo\s+operátora\s+(.+?)\s*\.", intro_text, re.I)
        if m:
            source_data["number_type"] = m.group(1)
            source_data.setdefault("carrier", m.group(2))

    # Editorial block.
    editorial = root.select_one(".kmv-editorial-text")
    if editorial:
        value = _norm(editorial.get_text(" ", strip=True))
        if value:
            source_data["editorial_experience"] = value
    tip = root.select_one(".kmv-editorial-tip-text")
    if tip:
        value = _norm(tip.get_text(" ", strip=True))
        if value:
            source_data["editorial_tip"] = value
    checked = root.select_one(".kmv-editorial-footer strong")
    if checked:
        source_data["editorial_checked"] = _norm(checked.get_text(" ", strip=True))

    # Community verdict sentence (the only source of the category).
    verdict = VERDICT_RE.search(text)
    if verdict:
        label = _norm(verdict.group(1).lower())
        result["category"] = RATINGS[label]
        result["source_label"] = label
        result["category_source"] = "community_summary_verdict"
        source_data["community_verdict"] = label
        flat = _norm(text)
        sentence = re.search(
            r"(?:Uživatelé|Návštěvníci)\b[^.]*?nejčastěji\s+označují\s+jako\s+\S+?\s*\.",
            flat, re.I,
        )
        summary = sentence.group(0) if sentence else verdict.group(0)
        source_data["community_summary"] = re.sub(r"\s+([.,])", r"\1", _norm(summary))
    elif rating_count == 0:
        result["category"] = "unknown"
        result["source_label"] = ""
        result["category_source"] = "no_ratings"

    comments = _extract_comments(root)
    if comments:
        source_data["comments"] = comments
        counts = {}
        for comment in comments:
            counts[comment["label"]] = counts.get(comment["label"], 0) + 1
        source_data["comment_verdict_counts"] = counts

    return result


def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
