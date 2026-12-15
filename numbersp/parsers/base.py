"""Shared, deliberately conservative HTML parsing primitives."""
import re
from urllib.parse import urljoin, urlparse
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
COMPANY_RE = re.compile(
    r"(?:firma|společnost|spol\.|operátor|banka)\s*[:\-–]\s*([A-ZÁ-Ž0-9][^\n.,;|]{2,60})",
    re.I,
)

def clean_soup(html):
    soup = BeautifulSoup(html or "", "html.parser")
    for node in soup(["script", "style", "nav", "footer", "header", "noscript"]):
        node.decompose()
    return soup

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
    text = soup.get_text(" ", strip=True)
    match = COMPANY_RE.search(text)
    category = EXPLICIT_LABELS.get(label, "unknown")
    return {"title": title, "text": text, "company": match.group(1).strip() if match else None,
            "category": category, "category_source": "explicit_label" if label else "none"}

def links(html, page_url, num_re, hint_selectors=()):
    soup = BeautifulSoup(html or "", "html.parser")
    out = {}
    for anchor in soup.find_all("a", href=True):
        full = urljoin(page_url, anchor["href"]).split("#")[0]
        match = re.match(num_re, urlparse(full).path)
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
