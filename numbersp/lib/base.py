"""Společné základy pro zdroje: Rec, Source, ListingSource a jednotná klasifikace."""
import html as htmlmod
import json
import re
import time
import urllib.error
from collections import deque
from dataclasses import dataclass
from typing import Optional

from normalize import find_numbers, normalize
from vocabulary import classify_text


@dataclass
class Rec:
    number: str
    verdict: str
    category: Optional[str] = None
    score: Optional[float] = None
    reported_at: Optional[int] = None
    first_comment_at: Optional[int] = None
    last_comment_at: Optional[int] = None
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


class ProfileSource(Source):
    """Společné procházení profilů: fronta, detaily, návazné odkazy a pokračování."""

    def seed_numbers(self):
        """Vrátí čísla nalezená ve zdrojových výpisech; implementuje pouze parser."""
        raise NotImplementedError("%s: chybí seed_numbers()" % self.name)

    def detail_url(self, number):
        """Převede normalizované číslo na URL jeho profilu."""
        raise NotImplementedError("%s: chybí detail_url()" % self.name)

    def parse_detail(self, html, number):
        """Převede strukturu detailu na společný Rec."""
        raise NotImplementedError("%s: chybí parse_detail()" % self.name)

    def related_numbers(self, html):
        """Vrátí další čísla odkazovaná z detailu; bez vlastního crawleru."""
        return []

    _PAGE_CACHE_MAX = 200

    def _get_detail(self, number):
        """Detail profilu; stránka otevřená v jedné fázi se v dalších fázích nestahuje znovu."""
        cache = self.__dict__.setdefault("_page_cache", {})
        if number in cache:
            return cache[number]
        try:
            page = self.http.get(self.detail_url(number))
        except urllib.error.HTTPError as exc:
            if exc.code != 404:
                raise
            page = None
        if len(cache) < self._PAGE_CACHE_MAX:
            cache[number] = page
        return page

    def _state_value(self, suffix, default):
        if self.state is None:
            return default
        try:
            value = json.loads(self.state.get("%s_%s" % (self.name, suffix), json.dumps(default)))
        except (TypeError, ValueError, AttributeError):
            return default
        return value

    def _save_state(self, queue, visited):
        if self.state is None:
            return
        self.state.set("%s_queue" % self.name, json.dumps(list(queue), ensure_ascii=False))
        visited_data = visited if isinstance(visited, dict) else {number: int(time.time()) for number in visited}
        self.state.set("%s_visited" % self.name, json.dumps(visited_data, ensure_ascii=False))

    def run(self, max_items=None):
        """Kontrola profilů z nejnovějších výpisů; bez implicitního limitu."""
        numbers = self.seed_numbers()
        seen = set()
        checked = classified = 0
        for raw_number in numbers:
            number = normalize(raw_number)
            if not number or number in seen:
                continue
            seen.add(number)
            if max_items is not None and checked >= max_items:
                break
            detail_html = self._get_detail(number)
            checked += 1
            record = self.parse_detail(detail_html, number) if detail_html else None
            if record is not None:
                classified += 1
                yield record
            else:
                # I profil bez použitelného hodnocení je kontrolovaný výsledek.
                # Neutrální záznam slouží pouze společnému runneru pro počítání;
                # runner jej nesmí uložit jako nové číslo do databáze.
                yield Rec(number, "unknown")
        self.last_run_stats = {"checked": checked, "classified": classified}

    def collect(self, max_items=None):
        """Společná neomezená fronta profilů; parser dodává pouze odkazy a extrakci."""
        fresh = self.seed_numbers()
        queue_data = self._state_value("queue", [])
        visited_data = self._state_value("visited", [])
        queue, queued = deque(), set()
        now = int(__import__("time").time())
        if isinstance(visited_data, dict):
            visited_at = {
                normalize(number): int(stamp)
                for number, stamp in visited_data.items()
                if normalize(number) and str(stamp).isdigit() and now - int(stamp) <= 7 * 86400
            }
        elif isinstance(visited_data, list):
            # Starší JSON obsahoval pouze seznam; při migraci mu přidělíme
            # aktuální čas, aby se existující fronta neprocházela znovu hned.
            visited_at = {normalize(number): now for number in visited_data if normalize(number)}
        else:
            visited_at = {}
        visited = set(visited_at)

        for raw_number in queue_data if isinstance(queue_data, list) else []:
            number = normalize(raw_number)
            if number and number not in visited and number not in queued:
                queue.append(number)
                queued.add(number)
        for raw_number in fresh:
            number = normalize(raw_number)
            if number and number not in visited and number not in queued:
                queue.append(number)
                queued.add(number)

        checked = classified = 0
        while queue and (max_items is None or checked < max_items):
            number = queue.popleft()
            queued.discard(number)
            if number in visited:
                continue
            try:
                detail_html = self._get_detail(number)
            except Exception:
                queue.appendleft(number)
                self._save_state(queue, visited_at)
                raise

            checked += 1
            visited.add(number)
            visited_at[number] = int(__import__("time").time())
            if detail_html:
                record = self.parse_detail(detail_html, number)
                if record is not None:
                    classified += 1
                    yield record
                for raw_related in self.related_numbers(detail_html):
                    related = normalize(raw_related)
                    if related and related not in visited and related not in queued:
                        queue.append(related)
                        queued.add(related)
            else:
                print("-%s profil nedostupný: %s" % (self.name, number), flush=True)
            self._save_state(queue, visited_at)

        self._save_state(queue, visited_at)
        self.last_run_stats = {"checked": checked, "classified": classified, "queued": len(queue)}
        print("-%s: otevřeno nových detailů %d, klasifikováno %d, bez použitelného hodnocení %d; ve frontě čeká %d dalších profilů" %
              (self.name, checked, classified, checked - classified, len(queue)), flush=True)

    def recheck_stale(self, numbers, max_items=None):
        """Společná opětovná kontrola starých profilů; každý pokus předá runneru."""
        checked = 0
        for raw_number in numbers:
            number = normalize(raw_number)
            if not number:
                continue
            if max_items is not None and checked >= max_items:
                break
            detail_html = self._get_detail(number)
            checked += 1
            record = self.parse_detail(detail_html, number) if detail_html else None
            # I nedostupný profil nebo profil bez použitelného hodnocení musí být
            # vidět ve společném výpisu; unknown se nesmí použít jako nový záznam.
            yield record if record is not None else Rec(number, "unknown")


def strip_html(s):
    s = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", s or "")
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", htmlmod.unescape(s)).strip()


SCORE_RE = re.compile(r"(\d{1,2}(?:[.,]\d)?)\s*/\s*10")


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
        if "{n}" not in template:
            yield template
            return
        max_pages = self.cfg.get("max_pages")
        number = 1
        while max_pages is None or number <= int(max_pages):
            yield template.replace("{n}", str(number))
            number += 1

    def parse_page(self, html):
        raise NotImplementedError(
            "%s: chybí vlastní parse_page(); obecný heuristický parser je zakázán" %
            (self.name or self.__class__.__name__)
        )

    def collection_pages(self):
        template = self.cfg.get("collect_url")
        if not template:
            return
        if "{n}" not in template:
            yield template
            return
        max_pages = self.cfg.get("collect_max_pages")
        number = 1
        while max_pages is None or number <= int(max_pages):
            yield template.replace("{n}", str(number))
            number += 1

    def parse_collection_page(self, html):
        raise NotImplementedError(
            "%s: chybí vlastní parse_collection_page()" %
            (self.name or self.__class__.__name__)
        )

    def _walk(self, urls, parser, max_items=None):
        count = 0
        for url in urls:
            try:
                html = self.http.get(url)
            except urllib.error.HTTPError as exc:
                if exc.code == 404:
                    break
                raise
            records = parser(html)
            if not records:
                break
            for record in records:
                yield record
                count += 1
                if max_items is not None and count >= max_items:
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
