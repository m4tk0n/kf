"""Shared, deliberately conservative HTML parsing primitives."""
import re
from urllib.parse import urljoin, urlparse, unquote
from bs4 import BeautifulSoup

# Only explicit, complete source labels are trusted. Free-form keywords in page
# text are NOT enough to classify a phone number.
EXPLICIT_LABELS = {
    "obtěžující": "spam", "obtěžující číslo": "spam",
    "nebezpečné": "scam", "nebezpečné číslo": "scam",
    "bezpečné": "safe", "bezpečné číslo": "safe",
    "užitečné": "safe", "neutrální": "neutral",
    "neznámé": "unknown", "nehodnoceno": "unknown",
    "zatím bez hodnocení": "unknown",
}

# Company extraction is intentionally limited to a standalone, explicitly
# labelled line. A sentence or comment mentioning a company is not evidence.
COMPANY_LINE_RE = re.compile(
    r"^\s*(?i:firma|společnost|operátor|banka)\s*[:\-–]\s*"
    r"([A-ZÁ-Ž0-9][^\r\n]{1,59})\s*$",
)
COMPANY_BAD_WORDS = {
    "máte", "máš", "založen", "založený", "účet", "finanční",
    "nabídka", "volání", "s tím", "ověření", "údajně",
}


def clean_soup(html):
    soup = BeautifulSoup(html or "", "html.parser")
    for node in soup(["script", "style", "nav", "footer", "header", "noscript"]):
        node.decompose()
    return soup


def extract_company(text):
    for line in (text or "").splitlines():
        match = COMPANY_LINE_RE.fullmatch(line.strip())
        if not match:
            continue
        value = " ".join(match.group(1).strip().split())
        words = re.findall(r"[A-Za-zÁ-ž]+", value.lower())
        if not value or len(value) > 60 or len(words) > 6:
            continue
        if any(word in COMPANY_BAD_WORDS for word in words):
            continue
        # Reject sentence-like values; retain common legal suffix punctuation.
        if any(mark in value for mark in (";", "!", "?", ",")):
            continue
        return value
    return None


def detail(html, label_selectors=(), hint=None):
    soup = clean_soup(html)
    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    label = " ".join((hint or "").lower().split()) or None
    if label not in EXPLICIT_LABELS:
        label = None
    # Site adapter supplies only selectors verified for that site's markup.
    for selector in label_selectors:
        node = soup.select_one(selector)
        if node:
            candidate = " ".join(node.get_text(" ", strip=True).lower().split())
            if candidate in EXPLICIT_LABELS:
                label = candidate
                break
    text = soup.get_text("\n", strip=True)
    category = EXPLICIT_LABELS.get(label, "unknown")
    return {"title": title, "text": text, "company": extract_company(text),
            "category": category, "source_label": label or "",
            "category_source": "explicit_label" if label else "none",
            "source_data": {}}


def links(html, page_url, num_re, hint_selectors=()):
    soup = BeautifulSoup(html or "", "html.parser")
    out = {}
    for anchor in soup.find_all("a", href=True):
        full = urljoin(page_url, anchor["href"]).split("#")[0]
        match = re.match(num_re, unquote(urlparse(full).path))
        if not match:
            continue
        hint = None
        # A link hint is accepted only when its complete text equals a known label.
        for value in (anchor.get_text(" ", strip=True), anchor.get("title", "")):
            normalized = " ".join(value.lower().split())
            if normalized in EXPLICIT_LABELS:
                hint = normalized
                break
        out[full] = (match.group(1), hint)
    return out
