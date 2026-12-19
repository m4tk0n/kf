"""Parser for kdo-volal.eu detail pages."""
import re
from .base import detail, links

VERDICTS = {
    "pozitivní": "safe", "negativní": "spam", "neutrální": "neutral",
    "smíšené": "neutral",
}
def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html or "", "html.parser")
    text = soup.get_text("\n", strip=True)
    match = re.search(r"Celkové hodnocení\s*([\wá-žÁ-Ž ]+)", text, re.I)
    if match:
        label = " ".join(match.group(1).strip().lower().split())
        for key, category in VERDICTS.items():
            if label.startswith(key):
                result["category"] = category
                result["source_label"] = label
                result["source_data"]["overall_community_verdict"] = label
                result["category_source"] = "overall_community_verdict"
                break
    return result

def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
