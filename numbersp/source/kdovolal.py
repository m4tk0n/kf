"""kdovolal.cz – nejnovější komentáře, nejhledanější čísla a detail čísla.

Titulní stránka dává seznam čísel (komentáře za 30 dní + nejhledanější za 14 dní),
ale bez typu. Typ hovoru, hodnocení a datum jsou až na detailu
https://www.kdovolal.cz/<číslo>, proto se detail stahuje pro každé číslo zvlášť.

Volitelné klíče v [kdovolal] (výchozí hodnoty fungují bez úpravy TOML):
  fetch_detail = true   # stáhnout detail každého čísla (typ, hodnocení, datum)
  fetch_top    = true   # zahrnout i nejhledanější čísla za 14 dní
  top_limit    = 50     # kolik nejhledanějších čísel zpracovat
  fetch_blog   = true   # sbírat čísla i z článků na blogu (jen zdroj čísel; verdikt dává detail)
  detail_budget = 60    # max. nových detailů za jeden průchod (zbytek se doběhne příště)
  blog_budget  = 15     # max. nových článků blogu za jeden průchod
  recheck_hours = 12    # jak dlouho se číslo znovu nestahuje (během běhu procesu)
"""
import html as htmlmod
import re
import time
import urllib.error
from collections import Counter
from datetime import datetime, timedelta, timezone

from base import Rec, Source, SCAM_RE, classify_text, strip_html
from normalize import find_numbers, normalize

# ---------------------------------------------------------------- pomocné

_NUM_LINK = re.compile(
    r"""(?is)<a\b[^>]*?href\s*=\s*["'](?:https?://(?:www\.)?kdovolal\.cz)?/(\+?\d{9,15})/?["'][^>]*>.*?</a>"""
)
_TOP_MARK = re.compile(r"Nejhledan\S+\s+čísla\s+za\s+posledn")
_RECENT_MARK = re.compile(r"Vaše\s+zkušenosti")

_RATING = r"nebezpečné|obtěžující|neutrální|bezpečné|užitečné"
_COMMENT = re.compile(
    r"(?<!\w)(?P<rating>%s)(?!\w)[\s|]+(?P<type>[^|\d]{3,45}?)[\s|]+"
    r"(?P<dt>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})" % _RATING,
    re.I,
)
_SEARCHES = re.compile(r"Počet hledání[\s|]*(\d[\d\s]*?)\s*x")
_RISK = re.compile(r"Rizikovost[\s|]*(%s)" % _RATING, re.I)

PRIORITY = {"scam": 8, "spam": 7, "robocall": 6, "telemarketing": 5,
            "debt_collection": 4, "survey": 3, "safe": 2}


def _clean_script(html):
    return re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", html or "")


def _plain(fragment, sep=" "):
    text = re.sub(r"(?s)<[^>]+>", sep, fragment)
    return re.sub(r"\s+", " ", htmlmod.unescape(text)).strip()


def _last_sunday(year, month):
    d = datetime(year, month, 31)
    return d - timedelta(days=(d.weekday() + 1) % 7)


def _prague_epoch(text):
    """'2026-03-21 23:41:23' (čas v Praze) -> epoch UTC."""
    naive = datetime.strptime(text, "%Y-%m-%d %H:%M:%S")
    try:
        from zoneinfo import ZoneInfo
        return int(naive.replace(tzinfo=ZoneInfo("Europe/Prague")).timestamp())
    except Exception:
        start = _last_sunday(naive.year, 3).replace(hour=2)
        end = _last_sunday(naive.year, 10).replace(hour=3)
        offset = 2 if start <= naive < end else 1
        return int((naive - timedelta(hours=offset)).replace(tzinfo=timezone.utc).timestamp())


# ---------------------------------------------------------------- titulka

def parse_listing(html):
    """-> (recent, top)
    recent: [(číslo_z_URL, text_komentáře)] od nejnovějšího, bez duplicit
    top:    [(číslo_z_URL, počet_hledání)] za posledních 14 dní
    """
    s = _NUM_LINK.sub(lambda m: " \x00%s\x01 " % m.group(1), _clean_script(html))
    text = re.sub(r"\s+", " ", htmlmod.unescape(re.sub(r"(?s)<[^>]+>", " ", s)))

    top_m = _TOP_MARK.search(text)
    head, tail = (text[:top_m.start()], text[top_m.start():]) if top_m else (text, "")
    rec_m = _RECENT_MARK.search(head)
    if rec_m:
        head = head[rec_m.end():]

    recent, seen = [], set()
    for num, comment in re.findall(r"\x00(\+?\d+)\x01([^\x00]*)", head):
        if num in seen:
            continue
        seen.add(num)
        recent.append((num, comment.strip()))

    top = [(num, int(cnt)) for num, cnt in
           re.findall(r"\x00(\+?\d+)\x01\s*(\d+)\s*x", tail)]
    return recent, top


# ---------------------------------------------------------------- detail

def _type_verdict(ctype):
    """Převod kategorií kdovolal na společný číselník NUMBERSP."""
    t = (ctype or "").lower()
    if "hlásí se jako" in t or "podvod" in t or "phishing" in t:
        return "scam"
    if "vymáhání dluh" in t or "inkas" in t:
        return "debt_collection"
    if "průzkum" in t or "výzkum" in t or "anket" in t:
        return "survey"
    if "automatiz" in t or "robocall" in t:
        return "robocall"
    if "marketing" in t or "reklam" in t or "prodejní" in t:
        return "telemarketing"
    if "bezpečné číslo" in t:
        return "safe"
    if "urážliv" in t or "spam" in t:
        return "spam"
    return None        # neurčený typ rozhodne pouze strukturované hodnocení


def _comment_verdict(rating, ctype, text, cfg):
    v = _type_verdict(ctype)
    if v:
        return v
    r = rating.lower()
    if r == "nebezpečné":
        return "scam"
    if r == "obtěžující":
        return "spam"
    if r in ("bezpečné", "užitečné"):
        return "safe"
    c = classify_text(text, None, cfg)          # neutrální: poslední šance z textu
    return {"ok": "safe", "unclear": None}.get(c, c)


def parse_detail(html, cfg=None):
    """Detail čísla -> dict(searches, risk, comments=[{rating,type,ts,text,verdict}])."""
    cfg = cfg or {}
    text = _plain(_clean_script(html), sep=" | ")
    m = _SEARCHES.search(text)
    searches = int(re.sub(r"\s", "", m.group(1))) if m else None
    m = _RISK.search(text)
    risk = m.group(1).lower() if m else None

    start = text.find("Názory ostatních")
    region = text[start:] if start >= 0 else text
    end = region.find("Přidat zkušenost")
    if end >= 0:
        region = region[:end]

    hits = list(_COMMENT.finditer(region))
    comments = []
    for i, h in enumerate(hits):
        last = i + 1 == len(hits)
        seg = region[h.end(): len(region) if last else hits[i + 1].start()]
        seg = seg.strip(" |")
        if not last and "|" in seg:                 # za textem následuje přezdívka dalšího komentáře
            seg = seg.rsplit("|", 1)[0]
        body = seg.strip(" |")
        ctype = h.group("type").strip(" |")
        comments.append({
            "rating": h.group("rating").lower(),
            "type": ctype,
            "ts": _prague_epoch(h.group("dt")),
            "text": body,
            "verdict": _comment_verdict(h.group("rating"), ctype, body, cfg),
        })
    return {"searches": searches, "risk": risk, "comments": comments}


def aggregate(detail):
    """Jeden verdikt za číslo: většina hlasů, při shodě platí přísnější."""
    votes = Counter(c["verdict"] for c in detail["comments"] if c["verdict"])
    if not votes:
        return "unclear", None
    best = max(votes, key=lambda v: (votes[v], PRIORITY.get(v, 0)))
    ts = max(c["ts"] for c in detail["comments"] if c["verdict"] == best)
    return best, ts


# ---------------------------------------------------------------- blog

_BLOG_LINK = re.compile(
    r"""href\s*=\s*["'](?:https?://(?:www\.)?kdovolal\.cz)?/blog/([\w\-]+)\.html["']""", re.I)
_BLOG_SKIP = {"blog", "kontakt", "vseobecne-podminky-kdovolal"}
_NUM_HREF = re.compile(r"""href\s*=\s*["'](?:https?://(?:www\.)?kdovolal\.cz)?/(\+?\d{9,15})/?["']""", re.I)

# Stav v rámci běžícího procesu: průchody se opakují, tak ať se nestahuje pořád totéž.
_blog_done = set()      # slugy už zpracovaných článků
_checked = {}           # e164 -> čas poslední kontroly detailu


def blog_slugs(listing_html):
    out, seen = [], set()
    for slug in _BLOG_LINK.findall(listing_html or ""):
        if slug not in seen and slug not in _BLOG_SKIP:
            seen.add(slug)
            out.append(slug)
    return out


def blog_numbers(article_html, slug=""):
    """Čísla zmíněná v článku (jen nápověda, co zkontrolovat; verdikt dává detail)."""
    found = []
    if re.fullmatch(r"\+?\d{9,15}", slug or ""):
        found.append(slug)
    found += _NUM_HREF.findall(article_html or "")
    found += [e for e, _, _ in find_numbers(strip_html(article_html))]
    out, seen = [], set()
    for n in found:
        e164 = normalize(n)
        if e164 and e164 not in seen:
            seen.add(e164)
            out.append(e164.lstrip("+"))
    return out


# ---------------------------------------------------------------- zdroj

class Source(Source):
    name = "kdovolal"

    def _detail_url(self, num):
        return self.cfg["page_url"].rstrip("/") + "/" + num.lstrip("+")

    def _queue(self, listing_html):
        """Číslo + text komentáře z titulky; potom nejhledanější; nakonec čísla z blogu (líně)."""
        cfg = self.cfg
        recent, top = parse_listing(listing_html)
        yield from recent
        if cfg.get("fetch_top", True):
            for n, _ in top[: int(cfg.get("top_limit", 50))]:
                yield n, ""
        if not cfg.get("fetch_blog", True):
            return
        fetched = 0
        for slug in blog_slugs(listing_html):
            if slug in _blog_done:
                continue
            if fetched >= int(cfg.get("blog_budget", 15)):
                break
            fetched += 1
            try:
                art = self.http.get(self.cfg["page_url"].rstrip("/") + "/blog/%s.html" % slug)
            except urllib.error.HTTPError:
                art = ""
            _blog_done.add(slug)
            for n in blog_numbers(art, slug):
                yield n, ""

    def run(self, max_items=None):
        cfg = self.cfg
        fetch_detail = bool(cfg.get("fetch_detail", True))
        recheck = float(cfg.get("recheck_hours", 12)) * 3600
        budget = int(cfg.get("detail_budget", 60))

        listing_html = self.http.get(cfg["page_url"])
        seen, count, fetched = set(), 0, 0
        for num, listing_text in self._queue(listing_html):
            e164 = normalize(num)                      # 11místná a cizí čísla web neplatí
            if not e164 or e164 in seen:
                continue
            seen.add(e164)

            if fetch_detail:
                if time.time() - _checked.get(e164, 0) < recheck:
                    continue
                if fetched >= budget:
                    break
                fetched += 1
                try:
                    det = parse_detail(self.http.get(self._detail_url(e164)), cfg)
                except urllib.error.HTTPError as exc:
                    _checked[e164] = time.time()
                    if exc.code == 404:
                        continue
                    raise
                _checked[e164] = time.time()
                verdict, ts = aggregate(det)
                kinds = Counter(c["type"] for c in det["comments"])
                cat = ", ".join("%s×%d" % kv for kv in kinds.most_common(2)) or det["risk"]
                if verdict == "unclear" and listing_text:
                    verdict = {"ok": "safe"}.get(classify_text(listing_text, None, cfg),
                                                 classify_text(listing_text, None, cfg))
                yield Rec(e164, verdict, category=cat,
                          score=float(det["searches"]) if det["searches"] else None,
                          reported_at=ts)
            else:
                if not listing_text:
                    continue
                verdict = classify_text(listing_text, None, cfg)
                yield Rec(e164, "safe" if verdict == "ok" else verdict,
                          category=listing_text[:60] or None)

            count += 1
            if max_items and count >= max_items:
                return
