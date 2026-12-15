"""Parser for kdovolal.hledam.info: use the explicit category attached to a post."""
from .base import detail, links

LABELS = {
    "nebezpečná čísla": "scam", "nebezpečná": "scam",
    "obtěžující čísla": "spam", "obtěžující": "spam",
    "pozitivní čísla": "safe", "pozitivní": "safe",
    "neutrální čísla": "neutral", "neutrální": "neutral",
}
def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html or "", "html.parser")
    # Prefer the post body; site-wide navigation also lists all categories.
    content = soup.find("article") or soup.find("main")
    if content:
        for anchor in content.find_all("a"):
            label = " ".join(anchor.get_text(" ", strip=True).lower().split())
            if label in LABELS:
                result["category"] = LABELS[label]
                result["category_source"] = "post_category"
                break
    return result
def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
