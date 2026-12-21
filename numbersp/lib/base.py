"""Společné základy pro zdroje: Rec, Source, ListingSource a jednotná klasifikace."""
import html as htmlmod
import re
from dataclasses import dataclass
from typing import Optional

from normalize import find_numbers


@dataclass
class Rec:
    number: str
    verdict: str
    category: Optional[str] = None
    score: Optional[float] = None
    reported_at: Optional[int] = None
    review: bool = False
    spoofing_status: Optional[str] = None
    spoofing_details: Optional[str] = None


class Source:
    """Zdrojový modul smí řešit pouze načtení a strukturu konkrétního webu."""
    name = ""

    def __init__(self, cfg, http, state):
        self.cfg, self.http, self.state = cfg, http, state

    def run(self, max_items=None):
        raise NotImplementedError

    def collect(self, max_items=None):
        raise NotImplementedError(
            "%s: vlastní parser sběru dat (collect) není implementován" %
            (self.name or self.__class__.__name__)
        )

    def recheck_stale(self, numbers, max_items=None):
        raise NotImplementedError(
            "%s: vlastní parser kontroly starých čísel není implementován" %
            (self.name or self.__class__.__name__)
        )


# Jediná společná klasifikace textových signálů pro všechny komunitní zdroje.
# Specifický parser smí převést pouze slovník/označení daného webu na tyto kódy.
SCAM_RE = re.compile(r"podvod|scam|phishing|vishing|smishing|vylák|spoof|falešn|finanční past|nákladová past", re.I)
DEBT_RE = re.compile(r"vymáhání dluh|inkasní agent|dluhov", re.I)
SURVEY_RE = re.compile(r"průzkum|výzkum veřejného mínění|anket", re.I)
ROBOCALL_RE = re.compile(r"automatizovan|robocall|hlasový automat|automatický hovor", re.I)
TELEMARKETING_RE = re.compile(r"telemarket|agresivní reklama|reklam|nevyžádan|obchodn|nabídk|prodej|energi|pojišť|prodejní link", re.I)
SPAM_RE = re.compile(r"spam|telefonní teror|obtěžuj|vyrušov|ping call", re.I)
OK_RE = re.compile(r"v pořádku|neškodn|legit|důvěryhodn|kamarád|rodina|bezpečn", re.I)


def classify_text(text, score, cfg):
    """Vrací jednotný verdikt; skórovací hranice zůstávají konfigurovatelné."""
    bad_min = float(cfg.get("score_bad_min", 8))
    worse_high = bool(cfg.get("score_higher_is_worse", True))
    if score is None:
        bad = low = None
    elif worse_high:
        bad, low = score >= bad_min, score <= 3
    else:
        bad, low = score <= 11 - bad_min, score >= 8

    value = text or ""
    if SCAM_RE.search(value) and bad is not False:
        return "scam"
    if DEBT_RE.search(value):
        return "debt_collection"
    if SURVEY_RE.search(value):
        return "survey"
    if ROBOCALL_RE.search(value):
        return "robocall"
    if TELEMARKETING_RE.search(value):
        return "telemarketing"
    if SPAM_RE.search(value) and bad is not False:
        return "spam"
    if bad:
        return "spam"
    if low and OK_RE.search(value):
        return "safe"
    return "unknown"


def strip_html(s):
    s = re.sub(r"(?is)<(script|style)\\b.*?</\\1>", " ", s or "")
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    return re.sub(r"\\s+", " ", htmlmod.unescape(s)).strip()


SCORE_RE = re.compile(r"(\\d{1,2}(?:[.,]\\d)?)\\s*/\\s*10")


def heuristic_parse(html, cfg):
    """Pomocný parser; produkční zdroje mají vlastní parser struktury stránky."""
    text = strip_html(html)
    hits = find_numbers(text)
    window = int(cfg.get("window_chars", 300))
    out, seen = [], set()
    for i, (e164, start, end) in enumerate(hits):
        next_start = hits[i + 1][1] if i + 1 < len(hits) else len(text)
        context = text[end:min(next_start, end + window)]
        if e164 in seen:
            continue
        seen.add(e164)
        match = SCORE_RE.search(context)
        score = float(match.group(1).replace(",", ".")) if match else None
        out.append(Rec(e164, classify_text(context, score, cfg),
                       category=context[:60].strip() or None, score=score))
    return out


class ListingSource(Source):
    """Zdroj se seznamem nejnovějších hlášení (volitelně stránkovaný přes {n})."""

    def pages(self):
        template = self.cfg["page_url"]
        max_pages = int(self.cfg.get("max_pages", 1)) if "{n}" in template else 1
        for number in range(1, max_pages + 1):
            yield template.replace("{n}", str(number))

    def parse_page(self, html):
        raise NotImplementedError(
            "%s: chybí vlastní parse_page(); obecný heuristický parser je zakázán" %
            (self.name or self.__class__.__name__)
        )

    def collection_pages(self):
        template = self.cfg.get("collect_url")
        if not template:
            return
        max_pages = int(self.cfg.get("collect_max_pages", 1)) if "{n}" in template else 1
        for number in range(1, max_pages + 1):
            yield template.replace("{n}", str(number))

    def parse_collection_page(self, html):
        raise NotImplementedError(
            "%s: chybí vlastní parse_collection_page()" %
            (self.name or self.__class__.__name__)
        )

    def _walk(self, urls, parser, max_items=None):
        count = 0
        for url in urls:
            records = parser(self.http.get(url))
            if not records:
                break
            for record in records:
                yield record
                count += 1
                if max_items and count >= max_items:
                    return

    def run(self, max_items=None):
        yield from self._walk(self.pages(), self.parse_page, max_items)

    def collect(self, max_items=None):
        urls = self.collection_pages()
        if urls is None:
            raise NotImplementedError(
                "%s: v konfiguraci chybí collect_url pro samostatný sběr" %
                (self.name or self.__class__.__name__)
            )
        yield from self._walk(urls, self.parse_collection_page, max_items)
