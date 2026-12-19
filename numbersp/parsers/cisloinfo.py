"""Parser for cislo.info: read explicit community vote totals."""
import re
from bs4 import BeautifulSoup
from .base import detail, links

LABELS = {
    "nebezpečné": "scam", "obtěžující": "spam",
    "bezpečné": "safe", "užitečné": "safe", "neutrální": "neutral",
}
# Nadpis bloku: dřív "Jak hodnotí komunitu", dnes "Jak hodnotí komunita".
ANCHOR_RE = re.compile(r"^jak hodnotí komunit\w*", re.I)
END_RE = re.compile(r"^hodnocení\s*\(", re.I)
SAME_LINE_RE = re.compile(r"^([^\d:()]+?)\s*[:(]?\s*(\d+)\s*\)?$")
COUNT_RE = re.compile(r"^\(?\s*(\d+)\s*[x×]?\s*\)?$", re.I)


def _norm(value):
    return " ".join((value or "").lower().split())


def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    soup = BeautifulSoup(html or "", "html.parser")
    for node in soup(["script", "style", "noscript"]):
        node.decompose()
    lines = [l.strip() for l in soup.get_text("\n", strip=True).splitlines() if l.strip()]

    start = next((i for i, l in enumerate(lines) if ANCHOR_RE.match(l)), None)
    if start is None:
        return result

    votes, raw_votes, seen = {}, {}, set()
    block = []
    for line in lines[start + 1:start + 31]:
        if END_RE.match(line):
            break
        block.append(line)

    i = 0
    while i < len(block):
        line = _norm(block[i])
        label, count = None, None
        same = SAME_LINE_RE.match(line)          # "Nebezpečné 3"
        if same and same.group(1).strip() in LABELS:
            label, count = same.group(1).strip(), int(same.group(2))
        elif line in LABELS:                      # "Nebezpečné" + řádek "3"
            label = line
            if i + 1 < len(block):
                nxt = COUNT_RE.match(block[i + 1].strip())
                if nxt:
                    count = int(nxt.group(1))
                    i += 1
        if label and count is not None and label not in seen:
            seen.add(label)
            category = LABELS[label]
            votes[category] = votes.get(category, 0) + count
            raw_votes[label] = count
        i += 1

    if raw_votes:
        result["source_data"]["community_vote_totals"] = raw_votes
        result["source_label"] = "; ".join(
            f"{label}: {count}" for label, count in raw_votes.items()
        )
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
