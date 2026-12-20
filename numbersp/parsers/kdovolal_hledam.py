"""Parser for kdovolal.hledam.info: use the explicit category attached to a post."""
import re
from bs4 import BeautifulSoup
from .base import detail, links

# Odkazy na kategorie (menu i příspěvek)
LABELS = {
    "nebezpečná čísla": "scam", "nebezpečná": "scam", "nebezpečné": "scam",
    "obtěžující čísla": "spam", "obtěžující": "spam",
    "pozitivní čísla": "safe", "pozitivní": "safe",
    "neutrální čísla": "neutral", "neutrální": "neutral",
}
# Štítek v příspěvku (v textu stránky např. "OBTĚŽUJÍCÍ", "NEBEZPEČNÉ"); bez slova "čísla"
BADGES = {
    "nebezpečné": "scam", "nebezpečná": "scam", "obtěžující": "spam",
    "pozitivní": "safe", "neutrální": "neutral",
}
NOISE_RE = re.compile(r"widget|sidebar|related|recent|popular|menu|navig|comment", re.I)


def _norm(value):
    return " ".join((value or "").lower().split())


def _in_noise(tag, content):
    for node in [tag, *tag.parents]:
        if node is content:
            break
        ident = " ".join(node.get("class") or []) + " " + (node.get("id") or "")
        if NOISE_RE.search(ident):
            return True
    return False


def parse_detail(html, hint=None):
    result = detail(html, (), hint)
    # Pozor: ne clean_soup - maže <header>/<footer>, kde WordPress drží štítek kategorie.
    soup = BeautifulSoup(html or "", "html.parser")
    for node in soup(["script", "style", "noscript", "aside"]):
        node.decompose()

    # Známá šablona webu: <p class="entry-tagline"><span class="... category"><a>OBTĚŽUJÍCÍ</a>
    tag = soup.select_one(".entry-tagline .category")
    if tag:
        label = _norm(tag.get_text(" ", strip=True))
        if label in BADGES:
            result["category"] = BADGES[label]
            result["source_label"] = label
            result["source_data"]["post_category"] = label
            result["category_source"] = "post_category"
            return result

    # Preferuj tělo příspěvku; boční panely s jinými čísly nesmí ovlivnit verdikt.
    content = soup.find("article") or soup.find("main")
    scoped = content is not None
    if not scoped:
        content = soup.body or soup

    found = []
    for tag in content.find_all(True):
        label = _norm(tag.get_text(" ", strip=True))
        if label not in BADGES and not (scoped and label in LABELS):
            continue
        if _in_noise(tag, content):
            continue
        category = BADGES.get(label) or LABELS[label]
        found.append(category)
        break

    if scoped and found:
        result["category"] = found[0]
        result["source_label"] = label
        result["source_data"]["post_category"] = label
        result["category_source"] = "post_category"
    elif not scoped and found:
        # bez <article>/<main>: první štítek v dokumentu mimo menu/boční panely
        result["category"] = found[0]
        result["source_label"] = label
        result["source_data"]["post_category"] = label
        result["category_source"] = "post_category_unscoped"
    return result


def extract_links(html, page_url, num_re):
    return links(html, page_url, num_re)
