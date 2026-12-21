"""Společné základy pro zdroje: Rec, Source, ListingSource, klasifikace."""
import html as htmlmod
import re
from dataclasses import dataclass
from typing import Optional

from normalize import find_numbers


@dataclass
class Rec:
    number: str
    verdict: str                      # spam / scam / ano / ok / unclear
    category: Optional[str] = None
    score: Optional[float] = None
    reported_at: Optional[int] = None  # epoch UTC; None = zdroj datum nedává
    review: bool = False              # čeká na potvrzení druhým zdrojem
    spoofing_status: Optional[str] = None  # suspected / confirmed
    spoofing_details: Optional[str] = None


class Source:
    """Jeden zdroj = jeden soubor v source/ s třídou Source."""
    name = ""

    def __init__(self, cfg, http, state):
        self.cfg, self.http, self.state = cfg, http, state

    def run(self, max_items=None):
        """Kontrola nejnovějších záznamů; každý zdroj implementuje vlastní parser."""
        raise NotImplementedError

    def collect(self, max_items=None):
        """Samostatný průchod archivem/listingy pro vyhledávání dalších záznamů."""
        raise NotImplementedError(
            "%s: vlastní parser sběru dat (collect) není implementován" %
            (self.name or self.__class__.__name__)
        )

    def recheck_stale(self, numbers, max_items=None):
        """Opětovná kontrola starých čísel; implementuje ji konkrétní zdroj."""
        raise NotImplementedError(
            "%s: vlastní parser kontroly starých čísel není implementován" %
            (self.name or self.__class__.__name__)
        )


SCAM_RE = re.compile(r"podvod|scam|phishing|vishing|smishing|vylák|spoof|falešn", re.I)
SPAM_RE = re.compile(r"telemarket|spam|reklam|nevyžád|obchodn|nabídk|prodej|energi|pojišť|vyrušov", re.I)
OK_RE = re.compile(r"v pořádku|neškodn|legit|důvěryhodn|kamarád|rodina|bezpečn", re.I)


def classify_text(text, score, cfg):
    """spam/scam/ok/unclear z textu a skóre. Hranice jdou ladit v sources.toml."""
    bad_min = float(cfg.get("score_bad_min", 8))
    worse_high = bool(cfg.get("score_higher_is_worse", True))
    if score is None:
        bad = low = None
    elif worse_high:
        bad, low = score >= bad_min, score <= 3
    else:
        bad, low = score <= 11 - bad_min, score >= 8
    t = text or ""
    if SCAM_RE.search(t) and bad is not False:
        return "scam"
    if SPAM_RE.search(t) and bad is not False:
        return "spam"
    if bad:
        return "spam"
    if low and OK_RE.search(t):
        return "ok"
    return "unclear"


def strip_html(s):
    s = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", s or "")
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", htmlmod.unescape(s)).strip()


SCORE_RE = re.compile(r"(\d{1,2}(?:[.,]\d)?)\s*/\s*10")


def heuristic_parse(html, cfg):
    """Obecný parser komunitních webů: u každého čísla se podívá na okolní text.
    Ověř přes `python run.py ZDROJ --dump` a v případě potřeby nahraď vlastním."""
    text = strip_html(html)
    hits = find_numbers(text)
    window = int(cfg.get("window_chars", 300))
    out, seen = [], set()
    for i, (e164, s, e) in enumerate(hits):
        end = hits[i + 1][1] if i + 1 < len(hits) else len(text)
        ctx = text[e:min(end, e + window)]
        if e164 in seen:
            continue
        seen.add(e164)
        m = SCORE_RE.search(ctx)
        score = float(m.group(1).replace(",", ".")) if m else None
        out.append(Rec(e164, classify_text(ctx, score, cfg), category=ctx[:60].strip() or None, score=score))
    return out


class ListingSource(Source):
    """Zdroj se seznamem nejnovějších hlášení (volitelně stránkovaný přes {n})."""

    def pages(self):
        tpl = self.cfg["page_url"]
        maxp = int(self.cfg.get("max_pages", 1)) if "{n}" in tpl else 1
        for n in range(1, maxp + 1):
            yield tpl.replace("{n}", str(n))

    def parse_page(self, html):
        raise NotImplementedError(
            "%s: chybí vlastní parse_page(); obecný heuristický parser je zakázán" %
            (self.name or self.__class__.__name__)
        )

    def collection_pages(self):
        """Archivní URL; konkrétní zdroj je definuje ve své konfiguraci."""
        tpl = self.cfg.get("collect_url")
        if not tpl:
            return
        maxp = int(self.cfg.get("collect_max_pages", 1)) if "{n}" in tpl else 1
        for n in range(1, maxp + 1):
            yield tpl.replace("{n}", str(n))

    def parse_collection_page(self, html):
        raise NotImplementedError(
            "%s: chybí vlastní parse_collection_page()" %
            (self.name or self.__class__.__name__)
        )

    def _walk(self, urls, parser, max_items=None):
        count = 0
        for url in urls:
            recs = parser(self.http.get(url))
            if not recs:
                break
            for rec in recs:
                yield rec
                count += 1
                if max_items and count >= max_items:
                    return

    def run(self, max_items=None):
        """Projde pouze nejnovější stránky; vlastní parse_page je povinný."""
        yield from self._walk(self.pages(), self.parse_page, max_items)

    def collect(self, max_items=None):
        """Projde samostatný archiv; nepoužívá parser nejnovějších URL."""
        urls = self.collection_pages()
        if urls is None:
            raise NotImplementedError(
                "%s: v konfiguraci chybí collect_url pro samostatný sběr" %
                (self.name or self.__class__.__name__)
            )
        yield from self._walk(urls, self.parse_collection_page, max_items)
