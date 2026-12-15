"""Parser for cislo.info: read explicit community vote totals."""
import re
from .base import detail, links

LABELS = {
    "nebezpečné": "scam", "obtěžující": "spam",
    "bezpečné": "safe", "užitečné": "safe", "neutrální": "neutral",
}
def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html or "", "html.parser")
    text = soup.get_text("\n", strip=True)
    match = re.search(r"Jak hodnotí komunitu(.*?)(?=Hodnocení\s*\(|$)", text, re.I | re.S)
    if match:
        votes = {}
        lines = match.group(1).splitlines()
        for i, line in enumerate(lines[:-1]):
            label = " ".join(line.strip().lower().split())
            count = re.fullmatch(r"\s*(\d+)\s*", lines[i + 1])
            if label in LABELS and count:
                category = LABELS[label]
                votes[category] = votes.get(category, 0) + int(count.group(1))
        if sum(votes.values()):
            ordered = sorted(votes.items(), key=lambda item: item[1], reverse=True)
            if len(ordered) == 1 or ordered[0][1] > ordered[1][1]:
                result["category"] = ordered[0][0]
                result["category_source"] = "community_vote_totals"
            else:
                result["category"] = "unknown"
                result["category_source"] = "community_vote_tie"
    return result
def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
