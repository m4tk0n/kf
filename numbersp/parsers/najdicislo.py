"""Parser for Najdicislo.cz: trust only its explicit community summary."""
import re
from bs4 import BeautifulSoup
from .base import detail, links

# The site publishes a sentence summarizing the most common user rating.
# Do not infer a verdict from free-form comments or "reported as" reason tags.
SUMMARY_RE = re.compile(
    r"(?:uživatelé|návštěvníci)\s+.*?nejčastěji\s+označují\s+jako\s+"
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


def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    soup = BeautifulSoup(html or "", "html.parser")
    for node in soup(["script", "style", "noscript"]):
        node.decompose()
    text = soup.get_text("\n", strip=True)
    match = SUMMARY_RE.search(text)
    if match:
        label = " ".join(match.group(1).lower().split())
        result["category"] = RATINGS[label]
        result["source_label"] = match.group(1).strip()
        result["source_data"]["community_summary"] = match.group(1).strip()
        result["category_source"] = "community_summary"
    return result


def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
