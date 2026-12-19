"""Parser for kdomivolal.eu detail pages."""
import re
from collections import Counter
from .base import detail, links

RATING = {
    "užitečné": "safe", "neutrální": "neutral",
    "obtěžující": "spam", "nebezpečné": "scam",
}
def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html or "", "html.parser")
    text = soup.get_text("\n", strip=True)
    # Detail page has a dedicated "Hodnocení:" block with rows like "1 - Užitečné".
    match = re.search(r"Hodnocení\s*:(.*?)(?=Počet komentářů|Všechny komentáře|Další podobná|$)", text, re.I | re.S)
    if match:
        votes = Counter()
        raw_votes = Counter()
        for line in match.group(1).splitlines():
            found = re.search(r"\b(\d+)\s*[-:]\s*(Užitečné|Neutrální|Obtěžující|Nebezpečné)\b", line, re.I)
            if found:
                label = found.group(2).lower()
                votes[RATING[label]] += int(found.group(1))
                raw_votes[label] += int(found.group(1))
        if raw_votes:
            result["source_data"]["rating_votes"] = dict(raw_votes)
            result["source_label"] = "; ".join(
                f"{label}: {count}" for label, count in raw_votes.items()
            )
        if votes:
            top = votes.most_common()
            if len(top) == 1 or top[0][1] > top[1][1]:
                result["category"] = top[0][0]
                result["category_source"] = "site_rating_votes"
            else:
                result["category"] = "unknown"
                result["category_source"] = "site_rating_tie"
    return result

def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
