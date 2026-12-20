"""Parser for muzutozvednout.cz number detail pages."""
import re
from collections import Counter
from .base import detail, links

def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html or "", "html.parser")
    text = soup.get_text("\n", strip=True)
    # This source publishes explicit positive/neutral/negative vote totals.
    match = re.search(r"Hodnocení(?:\s+\d+)?(.*?)(?=Kategorie|Recenze|O čísle|Jak vzniká verdikt|$)", text, re.I | re.S)
    if match:
        votes = Counter()
        raw_votes = Counter()
        for line in match.group(1).splitlines():
            found = re.search(r"(\d+)\s*x\s*(pozitivní|neutrální|negativní)", line, re.I)
            if found:
                label = found.group(2).lower()
                votes[{"pozitivní":"safe","neutrální":"neutral","negativní":"spam"}[label]] += int(found.group(1))
                raw_votes[label] += int(found.group(1))
        if raw_votes:
            result["source_data"]["rating_votes"] = dict(raw_votes)
            result["source_label"] = "; ".join(
                f"{label}: {count}" for label, count in raw_votes.items()
            )
        if sum(votes.values()):
            ordered = votes.most_common()
            if len(ordered) == 1 or ordered[0][1] > ordered[1][1]:
                result["category"] = ordered[0][0]
                result["category_source"] = "site_rating_vote_totals"
            else:
                result["category"] = "unknown"
                result["category_source"] = "site_rating_vote_tie"
    # The source may publish an explicit high-level verdict as well.
    if result["category"] == "unknown":
        verdict = re.search(r"Můžu to zvednout\?\s*([^\n]+)", text, re.I)
        if verdict:
            label = verdict.group(1).strip().lower()
            if label == "můžete to zvednout":
                result["category"], result["category_source"] = "safe", "site_verdict"
                result["source_label"] = verdict.group(1).strip()
                result["source_data"]["site_verdict"] = verdict.group(1).strip()
            elif label in ("raději nezvedat", "buďte opatrní"):
                result["category"], result["category_source"] = "spam", "site_verdict"
                result["source_label"] = verdict.group(1).strip()
                result["source_data"]["site_verdict"] = verdict.group(1).strip()
            elif label == "smíšené zkušenosti":
                result["category"], result["category_source"] = "neutral", "site_verdict"
                result["source_label"] = verdict.group(1).strip()
                result["source_data"]["site_verdict"] = verdict.group(1).strip()
    return result

def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
