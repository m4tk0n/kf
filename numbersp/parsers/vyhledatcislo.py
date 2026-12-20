"""Parser for vyhledatcislo.cz: derive verdict only from explicit comment labels."""
import re
from collections import Counter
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

    # A page explicitly reporting zero ratings / "Nehodnoceno" must stay
    # unknown even if generic comment/navigation text contains verdict words.
    no_ratings = (
        re.search(r"Počet\s+hodnocení\s*:\s*0\b", text, re.I)
        or re.search(r"Poslední\s+hodnocení\s*:\s*Nehodnoceno\b", text, re.I)
        or re.search(r"\b(?:zatím\s+)?bez\s+hodnocení\b", text, re.I)
    )
    if no_ratings:
        result["category"] = "unknown"
        result["category_source"] = "no_ratings"
        return result

    match = re.search(r"Komentáře k číslu.*?(?=Tipy na články|Další čísla|Menu|$)", text, re.I | re.S)
    if match:
        votes = Counter()
        raw_votes = Counter()
        for line in match.group(0).splitlines():
            label = " ".join(line.strip().lower().split())
            if label in LABELS:
                votes[LABELS[label]] += 1
                raw_votes[label] += 1
        if raw_votes:
            result["source_data"]["comment_verdict_counts"] = dict(raw_votes)
            result["source_label"] = "; ".join(
                f"{label}: {count}" for label, count in raw_votes.items()
            )
        if votes:
            top = votes.most_common()
            if len(top) == 1 or top[0][1] > top[1][1]:
                result["category"] = top[0][0]
                result["category_source"] = "comment_verdict_majority"
            else:
                result["category"] = "unknown"
                result["category_source"] = "comment_verdict_tie"
    return result


def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
