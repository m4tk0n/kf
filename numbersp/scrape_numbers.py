#!/usr/bin/env python3
"""
Sběr telefonních čísel z testovacích zdrojů do adresáře numbersp/.

Výstup:
  numbersp/<web>.jsonl   jeden řádek = jedno číslo (průběžně se dopisuje, skript umí navázat)
  numbersp/all.csv       sloučený unikátní seznam: number,country,category,company,operator,sources

Použití:
  pip install requests beautifulsoup4 phonenumbers
  python scrape_numbers.py                       # všechny weby, max 200 čísel na web
  python scrape_numbers.py --sites kdomivolal vyhledatcislo --max 2000 --delay 2
  python scrape_numbers.py --merge-only          # jen znovu sloučí all.csv
  python scrape_numbers.py --lookup              # dohledá čísla z ostatních webů i na muzutozvednout
"""
import argparse
import csv
import json
import os
import random
import re
import time
from collections import deque
from pathlib import Path
from urllib import robotparser
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

try:
    import phonenumbers
except ImportError:  # volitelné, jinak se použije jednoduchá tabulka předvoleb
    phonenumbers = None

UA = "Mozilla/5.0 (compatible; number-test-scraper/1.0)"

SITES = {
    "kdomivolal": {
        "base": "https://www.kdomivolal.eu",
        "seeds": ["/", "/home/lastsearched", "/home/mostcommented", "/home/mostsearched"],
        # /704744200, /00421904110564, /+421...
        "num_re": r"^/(\+?\d{6,}|00\d{6,})$",
    },
    "vyhledatcislo": {
        "base": "https://www.vyhledatcislo.cz",
        "seeds": ["/"],
        # /cislo/608223690, /cislo/420603271463
        "num_re": r"^/cislo/(\+?\d{6,})$",
    },
    "kdovolal": {
        "base": "https://kdo-volal.eu",
        "seeds": ["/", "/numbers/last", "/numbers/", "/numbers/comments"],
        # /numbers/detail/+420738034458
        "num_re": r"^/numbers/detail/(\+?\d{6,})$",
    },
    "cisloinfo": {
        "base": "https://cislo.info",
        "seeds": ["/"],
        # Detail pages use the number as the root-level path: /352629697
        "num_re": r"^/(\d{9})/?$",
    },
    "kdovolal_hledam": {
        "base": "https://kdovolal.hledam.info",
        "seeds": ["/"],
        # Detail pages use /277207321-2/ (suffix is a page identifier).
        "num_re": r"^/(\d{9})(?:-\d+)?/?$",
    },
    "muzutozvednout": {
        "base": "https://www.muzutozvednout.cz",
        "seeds": ["/"],
        # Úvodní strana žádné odkazy na čísla nemá. Tvar URL je NEOVĚŘENÝ,
        # ověř ho v prohlížeči (vyhledej číslo a podívej se do adresního řádku).
        "num_re": r"^/(?:number|cislo)/(\+?\d{6,})$",
        "lookup": "https://www.muzutozvednout.cz/number/{national}",
    },
}

LABELS = {
    "obtěžující": "spam",
    "nebezpečné": "scam",
    "bezpečné": "safe",
    "užitečné": "safe",
    "neutrální": "neutral",
}
KW_SCAM = ("podvod", "podvodn", "phishing", "šmejd", "vylákat", "falešn", "okrást", "investic")
KW_SPAM = ("nabídk", "telemarket", "obtěž", "reklam", "prozván", "robot", "automat",
           "nebrat", "nezved", "blokov", "spam", "nevyžád")
KW_SAFE = ("kamarád", "rodina", "doručov", "kurýr", "zásilk", "ordinace", "škola")

PREFIX_COUNTRY = {
    "420": "CZ", "421": "SK", "48": "PL", "49": "DE", "43": "AT", "44": "GB", "39": "IT",
    "33": "FR", "34": "ES", "36": "HU", "380": "UA", "389": "MK", "30": "GR", "1": "US",
    "7": "RU", "31": "NL", "32": "BE", "41": "CH", "40": "RO", "359": "BG",
}

COMPANY_RE = re.compile(
    r"(?:firma|společnost|spol\.|operátor|banka)\s*[:\-–]\s*([A-ZÁ-Ž0-9][^\n.,;|]{2,60})",
    re.I,
)


# ---------- normalizace a klasifikace ----------

def normalize(raw):
    """Vrátí (E.164 číslo, země) nebo (None, None)."""
    raw = raw.strip()
    plus = raw.startswith("+")
    d = re.sub(r"\D", "", raw)
    if len(d) < 6:
        return None, None
    if d.startswith("00"):
        d = d[2:]
    elif not plus:
        if len(d) == 9:                       # české národní číslo
            d = "420" + d
        elif len(d) == 12 and d[:3] in ("420", "421"):
            pass
    e164 = "+" + d
    country = None
    if phonenumbers:
        try:
            country = phonenumbers.region_code_for_number(phonenumbers.parse(e164, None))
        except Exception:
            pass
    if not country:
        for ln in (3, 2, 1):
            if d[:ln] in PREFIX_COUNTRY:
                country = PREFIX_COUNTRY[d[:ln]]
                break
    return e164, country


def classify(label, text):
    """Vrátí (kategorie, odkud). Kategorie: spam / scam / safe / neutral / unknown."""
    if label:
        key = label.strip().lower()
        for k, v in LABELS.items():
            if k in key:
                return v, "label"
    t = (text or "").lower()
    if any(k in t for k in KW_SCAM):
        return "scam", "keywords"
    if any(k in t for k in KW_SPAM):
        return "spam", "keywords"
    if any(k in t for k in KW_SAFE):
        return "safe", "keywords"
    return "unknown", "none"


# ---------- HTTP ----------

class Fetcher:
    def __init__(self, base, delay):
        self.base = base
        self.delay = delay
        self.s = requests.Session()
        self.s.headers.update({"User-Agent": UA, "Accept-Language": "cs,en;q=0.8"})
        self.rp = robotparser.RobotFileParser()
        try:
            self.rp.set_url(base + "/robots.txt")
            self.rp.read()
        except Exception:
            self.rp = None
        self.blocked = 0

    def allowed(self, url):
        return True if self.rp is None else self.rp.can_fetch(UA, url)

    def get(self, url):
        if not self.allowed(url):
            return None
        for attempt in range(3):
            time.sleep(self.delay + random.random())
            try:
                r = self.s.get(url, timeout=20)
            except requests.RequestException:
                time.sleep(3 * (attempt + 1))
                continue
            if r.status_code == 200:
                self.blocked = 0
                return r.text
            if r.status_code in (403, 429, 503):
                self.blocked += 1
                time.sleep(15 * (attempt + 1))
                continue
            return None
        return None


# ---------- parsování ----------

def extract_links(html, page_url, num_re):
    """Vrátí {url: (číslo, hint_kategorie)} pro odkazy na stránky čísel."""
    soup = BeautifulSoup(html, "html.parser")
    out = {}
    for a in soup.find_all("a", href=True):
        full = urljoin(page_url, a["href"])
        m = re.match(num_re, urlparse(full).path)
        if not m:
            continue
        hint = None
        txt = a.get_text("", strip=True)
        letters = re.sub(r"[\d+\s]", "", txt)
        for source in (letters, a.get("title", "")):
            if any(k in source.lower() for k in LABELS):
                hint = source
                break
        out[full.split("#")[0]] = (m.group(1), hint)
    return out


def parse_detail(html):
    soup = BeautifulSoup(html, "html.parser")
    for t in soup(["script", "style", "nav", "footer", "header"]):
        t.decompose()
    title = soup.title.get_text(strip=True) if soup.title else ""
    text = soup.get_text(" ", strip=True)
    m = COMPANY_RE.search(text)
    company = m.group(1).strip() if m else None
    return title, text, company


# ---------- zápis ----------

def repair_jsonl_tail(path):
    """Odstraní neúplný poslední řádek po přerušeném zápisu."""
    if not path.exists() or path.stat().st_size == 0:
        return
    with path.open("r+b") as fh:
        fh.seek(-1, os.SEEK_END)
        if fh.read(1) == b"\n":
            return
        pos = path.stat().st_size
        while pos > 0:
            step = min(65536, pos)
            pos -= step
            fh.seek(pos)
            idx = fh.read(step).rfind(b"\n")
            if idx >= 0:
                fh.truncate(pos + idx + 1)
                return
        fh.truncate(0)


def iter_jsonl(path):
    """Čte JSONL po řádcích; poškozený záznam přeskočí."""
    if not path.exists():
        return
    with path.open("r", encoding="utf-8", errors="replace") as fh:
        for lineno, line in enumerate(fh, 1):
            if not line.strip():
                continue
            try:
                yield json.loads(line)
            except (json.JSONDecodeError, TypeError):
                print(f"[WARN] {path}:{lineno}: neplatný JSONL řádek, přeskočeno")


def load_done(path):
    repair_jsonl_tail(path)
    return {r["number"] for r in iter_jsonl(path)
            if isinstance(r, dict) and r.get("number")}


def scrape_site(name, cfg, out_dir, max_n, delay):
    f = Fetcher(cfg["base"], delay)
    path = out_dir / f"{name}.jsonl"
    done = load_done(path)
    queue, seen, hints = deque(), set(), {}

    for s in cfg["seeds"]:
        url = cfg["base"] + s
        html = f.get(url)
        if not html:
            print(f"[{name}] seed nedostupný: {url}")
            continue
        for u, (num, hint) in extract_links(html, url, cfg["num_re"]).items():
            if u not in seen:
                seen.add(u)
                queue.append(u)
                hints[u] = hint
    print(f"[{name}] nalezeno {len(queue)} odkazů na čísla, hotovo již {len(done)}")

    saved = 0
    with path.open("a", encoding="utf-8") as fh:
        while queue and saved < max_n and f.blocked < 3:
            url = queue.popleft()
            e164, country = normalize(re.match(cfg["num_re"], urlparse(url).path).group(1))
            if not e164 or e164 in done:
                continue
            html = f.get(url)
            if not html:
                continue
            title, text, company = parse_detail(html)
            category, cat_src = classify(hints.get(url), text)
            rec = {
                "number": e164, "country": country, "category": category,
                "category_source": cat_src, "company": company,
                "source": name, "url": url, "title": title, "sample": text[:400],
            }
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
            fh.flush()
            done.add(e164)
            saved += 1
            # snowball: další čísla odkazovaná ze stránky
            for u, (num, hint) in extract_links(html, url, cfg["num_re"]).items():
                if u not in seen:
                    seen.add(u)
                    queue.append(u)
                    hints[u] = hint
            if saved % 25 == 0:
                print(f"[{name}] uloženo {saved}, fronta {len(queue)}")
    if f.blocked >= 3:
        print(f"[{name}] web nás blokuje (403/429), končím. Zkus větší --delay nebo spustit lokálně.")
    print(f"[{name}] hotovo, nově uloženo {saved}")


def lookup_site(name, cfg, out_dir, max_n, delay):
    """Dohledá čísla nasbíraná z jiných webů na webu s URL šablonou 'lookup'."""
    f = Fetcher(cfg["base"], delay)
    path = out_dir / f"{name}.jsonl"
    done = load_done(path)
    known = set()
    for p in out_dir.glob("*.jsonl"):
        if p.stem != name:
            known |= load_done(p)
    saved = 0
    with path.open("a", encoding="utf-8") as fh:
        for e164 in sorted(known - done):
            if saved >= max_n or f.blocked >= 3:
                break
            national = e164[4:] if e164.startswith("+420") else e164[1:]
            url = cfg["lookup"].format(national=national)
            html = f.get(url)
            if not html:
                continue
            title, text, company = parse_detail(html)
            category, cat_src = classify(None, text)
            _, country = normalize(e164)
            fh.write(json.dumps({
                "number": e164, "country": country, "category": category,
                "category_source": cat_src, "company": company, "source": name,
                "url": url, "title": title, "sample": text[:400],
            }, ensure_ascii=False) + "\n")
            fh.flush()
            saved += 1
    print(f"[{name}] lookup hotovo, uloženo {saved}")


def merge(out_dir, ctu_path=None):
    ctu = None
    if ctu_path and Path(ctu_path).exists():
        try:
            from ctu_download import CtuLookup
            ctu = CtuLookup(ctu_path)
        except Exception as e:
            print("ČTÚ tabulku se nepodařilo načíst:", e)
    rows = {}
    for p in sorted(out_dir.glob("*.jsonl")):
        for r in iter_jsonl(p):
            if not isinstance(r, dict) or not r.get("number") or not r.get("source"):
                continue
            cur = rows.setdefault(r["number"], {
                "number": r["number"], "country": r.get("country"), "company": None,
                "sources": set(), "observations": 0, "spam_reports": 0,
                "scam_reports": 0, "safe_reports": 0, "neutral_reports": 0,
                "unknown_reports": 0})
            cur["sources"].add(r["source"])
            cur["observations"] += 1
            category = r.get("category", "unknown")
            if category in ("spam", "scam", "safe", "neutral"):
                cur[category + "_reports"] += 1
            else:
                cur["unknown_reports"] += 1
            cur["company"] = cur["company"] or r.get("company")
            cur["country"] = cur["country"] or r.get("country")
    # Výstupy zapisujeme do .tmp a po dokončení atomicky přejmenujeme.
    # Čtenář tak nikdy neuvidí napůl zapsaný all.csv nebo all.txt.
    csv_path = out_dir / "all.csv"
    csv_tmp = out_dir / "all.csv.tmp"
    with csv_tmp.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["number", "country", "rating", "spam_score", "confidence",
                    "observations", "spam_reports", "scam_reports", "safe_reports",
                    "neutral_reports", "company", "operator", "sources"])
        for number in sorted(rows):
            r = rows[number]
            risk = r["spam_reports"] + r["scam_reports"]
            safe = r["safe_reports"]
            classified = risk + safe
            spam_score = round(100 * risk / classified) if classified else ""
            if not classified:
                rating, confidence = "unknown", "none"
            elif risk > safe:
                rating = "scam" if r["scam_reports"] > r["spam_reports"] else "spam"
                confidence = "high" if classified >= 5 and len(r["sources"]) >= 2 else ("medium" if classified >= 2 else "low")
            elif safe > risk:
                rating = "safe"
                confidence = "high" if classified >= 5 and len(r["sources"]) >= 2 else ("medium" if classified >= 2 else "low")
            else:
                rating, confidence = "mixed", "low"
            op = ctu.find(number) if ctu else ""
            w.writerow([number, r["country"] or "", rating, spam_score, confidence,
                        r["observations"], r["spam_reports"], r["scam_reports"],
                        r["safe_reports"], r["neutral_reports"], r["company"] or "",
                        op or "", ",".join(sorted(r["sources"]))])
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(csv_tmp, csv_path)

    # TXT: UTF-8, LF, jedno unikátní E.164 číslo na řádek; zápis po řádcích.
    txt_path = out_dir / "all.txt"
    txt_tmp = out_dir / "all.txt.tmp"
    with txt_tmp.open("w", encoding="utf-8", newline="\n") as fh:
        for number in sorted(rows):
            fh.write(number + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(txt_tmp, txt_path)

    # Kontrola po zápisu probíhá streamově, bez načítání celého TXT do paměti.
    count = 0
    previous = None
    with txt_path.open("r", encoding="utf-8", newline="") as fh:
        for line in fh:
            number = line.rstrip("\r\n")
            if not number or not number.startswith("+") or number <= (previous or ""):
                raise RuntimeError(f"Kontrola {txt_path} selhala na řádku {count + 1}")
            previous = number
            count += 1
    if count != len(rows):
        raise RuntimeError(f"Kontrola počtu selhala: očekáváno {len(rows)}, zapsáno {count}")
    print(f"Sloučeno a ověřeno {count} unikátních čísel; all.txt má {txt_path.stat().st_size} B")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sites", nargs="*", default=list(SITES))
    ap.add_argument("--max", type=int, default=200, help="max nových čísel na web")
    ap.add_argument("--delay", type=float, default=2.0, help="prodleva mezi požadavky (s)")
    ap.add_argument("--out", default="numbersp")
    ap.add_argument("--lookup", action="store_true")
    ap.add_argument("--ctu", default="numbersp/ctu_ranges.csv",
                    help="tabulka z ctu_download.py (doplní sloupec operator)")
    ap.add_argument("--merge-only", action="store_true")
    a = ap.parse_args()

    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    if not a.merge_only:
        for name in a.sites:
            scrape_site(name, SITES[name], out_dir, a.max, a.delay)
        if a.lookup:
            for name, cfg in SITES.items():
                if "lookup" in cfg and name in a.sites:
                    lookup_site(name, cfg, out_dir, a.max, a.delay)
    merge(out_dir, a.ctu)


if __name__ == "__main__":
    main()
