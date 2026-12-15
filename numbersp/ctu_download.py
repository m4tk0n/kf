#!/usr/bin/env python3
"""
Stáhne otevřená data ČTÚ "Přidělená čísla a kódy" (jeden CSV soubor, denně aktualizovaný)
a vyrobí z nich kompaktní tabulku rozsahů numbersp/ctu_ranges.csv.

Přeskakuje řádky, které se nehodí pro hledání volajících:
  - signalizační a servisní kódy (písmena, pomlčky: "5-45 MSSBRN2", "906 AB0 005")
  - krátké kódy a předvolby (méně než 9 číslic: "246", "93 731")
  - přidělení, kterým už skončila platnost (--keep-expired je ponechá)

Použití:
  python ctu_download.py                 # stáhne a vytvoří numbersp/ctu_ranges.csv
  python ctu_download.py --file ctu.csv  # použije už stažený CSV/XLSX soubor
  python ctu_download.py --lookup 800123456
"""
import argparse
import bisect
import csv
import datetime as dt
import io
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import urljoin

import requests

PAGE = "https://data.ctu.gov.cz/dataset/pridelena-cisla-kody"
XLSX = "https://data.ctu.gov.cz/sites/default/files/pridelena_cisla_a_kody1.xlsx"
UA = "Mozilla/5.0 (compatible; number-test-scraper/1.0)"


def plain(s):
    s = unicodedata.normalize("NFKD", s or "")
    return "".join(c for c in s if not unicodedata.combining(c)).lower().strip()


# ---------- stažení ----------

def find_csv_url(sess):
    response = sess.get(PAGE, timeout=30)
    response.raise_for_status()
    html = response.text
    resources = re.findall(
        r'href="((?:https://data\.ctu\.gov\.cz)?/dataset/pridelena-cisla-kody/resource/[0-9a-f-]+)"', html)
    for r in dict.fromkeys(resources):
        r = urljoin(PAGE, r)
        response = sess.get(r, timeout=30)
        response.raise_for_status()
        h = response.text
        m = re.search(r'href="([^"]+\.csv[^"]*)"', h)
        if m:
            return urljoin(r, m.group(1))
    return None


def validate_headers(headers, source):
    normalized = [plain(h) for h in (headers or [])]
    if not any("cislo" in h for h in normalized) or not any("podnikatel" in h for h in normalized):
        raise ValueError(f"{source}: neplatná hlavička dat ČTÚ: {headers!r}")


def read_rows_csv(raw):
    for enc in ("utf-8-sig", "cp1250"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise ValueError("ČTÚ CSV nemá podporované kódování")
    if text.lstrip().lower().startswith(("<!doctype html", "<html")):
        raise ValueError("ČTÚ místo CSV vrátilo HTML stránku")
    delim = ";" if text.count(";") > text.count(",") else ","
    reader = csv.DictReader(io.StringIO(text), delimiter=delim)
    validate_headers(reader.fieldnames, "CSV")
    rows = list(reader)
    if not rows:
        raise ValueError("ČTÚ CSV neobsahuje žádné datové řádky")
    return rows


def read_rows_xlsx(raw):
    import openpyxl  # pip install openpyxl
    if not raw.startswith(b"PK"):
        raise ValueError("ČTÚ místo XLSX vrátilo neplatný obsah")
    wb = openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=True)
    ws = wb.active
    it = ws.iter_rows(values_only=True)
    try:
        headers = [str(h or "") for h in next(it)]
    except StopIteration:
        raise ValueError("ČTÚ XLSX je prázdný")
    validate_headers(headers, "XLSX")
    rows = [dict(zip(headers, ["" if v is None else str(v) for v in row])) for row in it]
    if not rows:
        raise ValueError("ČTÚ XLSX neobsahuje žádné datové řádky")
    return rows


def save_source(raw, extension):
    path = Path("numbersp/source") / f"ctu_original.{extension}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    print(f"Originální data ČTÚ uložena do {path} ({len(raw)} bajtů)")

def get_rows(file=None):
    if file:
        raw = Path(file).read_bytes()
        return read_rows_xlsx(raw) if str(file).lower().endswith("xlsx") else read_rows_csv(raw)
    sess = requests.Session()
    sess.headers["User-Agent"] = UA
    url = find_csv_url(sess)
    if url:
        print("Stahuji CSV:", url)
        response = sess.get(url, timeout=120)
        response.raise_for_status()
        try:
            rows = read_rows_csv(response.content)
            save_source(response.content, "csv")
            return rows
        except (ValueError, UnicodeDecodeError) as exc:
            print(f"CSV ČTÚ není použitelné ({exc}); zkouším XLSX.")
    print("Stahuji XLSX:", XLSX)
    response = sess.get(XLSX, timeout=120)
    response.raise_for_status()
    rows = read_rows_xlsx(response.content)
    save_source(response.content, "xlsx")
    return rows


# ---------- zpracování ----------

def pick(headers, *keys, exclude=()):
    for h in headers:
        p = plain(h)
        if all(k in p for k in keys) and not any(e in p for e in exclude):
            return h
    return None


def parse_range(s):
    parts = re.split(r"\s+a[zž]\s+", (s or "").strip(), flags=re.I)
    nums = []
    for p in parts:
        if re.search(r"[A-Za-z]|-", p):
            return None
        d = re.sub(r"\D", "", p)
        if len(d) != 9:
            return None
        nums.append(d)
    return nums[0], nums[-1]


def parse_date(s):
    s = (s or "").strip()
    for fmt in ("%d.%m.%Y", "%Y-%m-%d", "%d. %m. %Y"):
        try:
            return dt.datetime.strptime(s[:10] if "-" in s else s, fmt).date()
        except ValueError:
            continue
    return None


def build(rows, keep_expired=False):
    headers = list(rows[0].keys())
    print("Sloupce v souboru:", headers)
    c_num = pick(headers, "cislo", exclude=("jednaci", "reference", "pocet"))
    c_op = pick(headers, "podnikatel")
    c_from = pick(headers, "prideleno", "od")
    c_to = pick(headers, "prideleno", "do")
    if not (c_num and c_op):
        sys.exit("Nepoznal jsem sloupce, uprav pick() podle výpisu výše.")
    today = dt.date.today()
    out, stats = [], {"celkem": 0, "kody": 0, "propadle": 0, "ok": 0}
    for r in rows:
        stats["celkem"] += 1
        rng = parse_range(r.get(c_num, ""))
        if not rng:
            stats["kody"] += 1
            continue
        valid_to = parse_date(r.get(c_to, "")) if c_to else None
        if valid_to and valid_to < today and not keep_expired:
            stats["propadle"] += 1
            continue
        out.append((rng[0], rng[1], r.get(c_op, "").strip(),
                    (r.get(c_from) or "") if c_from else "", (r.get(c_to) or "") if c_to else ""))
        stats["ok"] += 1
    out.sort()
    print("Statistika:", stats)
    return out


class CtuLookup:
    """Hledání držitele rozsahu pro 9místné české číslo."""

    def __init__(self, path):
        self.rows = []
        with open(path, encoding="utf-8", newline="") as fh:
            for s, e, op, *_ in csv.reader(fh):
                if s == "start":
                    continue
                self.rows.append((s, e, op))
        self.rows.sort()
        self.starts = [r[0] for r in self.rows]

    def find(self, number):
        d = re.sub(r"\D", "", number)
        if d.startswith("00420"):
            d = d[5:]
        elif d.startswith("420") and len(d) == 12:
            d = d[3:]
        if len(d) != 9:
            return None
        i = bisect.bisect_right(self.starts, d)
        for s, e, op in reversed(self.rows[max(0, i - 5):i]):
            if s <= d <= e:
                return op
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", help="už stažený CSV/XLSX soubor")
    ap.add_argument("--out", default="numbersp/ctu_ranges.csv")
    ap.add_argument("--keep-expired", action="store_true")
    ap.add_argument("--lookup", help="otestuje hledání jednoho čísla v hotové tabulce")
    a = ap.parse_args()

    if a.lookup:
        print(CtuLookup(a.out).find(a.lookup))
        return
    rows = get_rows(a.file)
    data = build(rows, a.keep_expired)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["start", "end", "operator", "valid_from", "valid_to"])
        w.writerows(data)
    print(f"Uloženo {len(data)} rozsahů do {a.out}")


if __name__ == "__main__":
    main()
  
