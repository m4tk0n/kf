# Databáze telefonních čísel

## Struktura databáze

- Zdrojová pozorování: `source-data/<zdroj>/<ISO2>/<první>/<druhá>/observations-*.jsonl`; jeden řádek = jedno pozorování ze zdroje. Starší soubory `<zdroj>.jsonl` zůstávají kvůli zpětné kompatibilitě čitelné.
- Výsledná deduplikovaná databáze je rozdělena podle `ISO2 / první národní číslice / druhá národní číslice`, například `numbersp/db/CZ/2/3/`. Mezinárodní předvolba se při určení národních číslic odečte. Neznámá země patří do `UNKNOWN/0/0/` nebo do odpovídající číslicové větve, pokud jsou číslice dostupné.
- Každý záznam je přesně jeden JSON objekt na jednom řádku.
- Každý telefon se v hlavní databázi vyskytuje pouze jednou.
- Výchozí limit jednoho datového souboru je 1 000 000 bajtů (1 MB). Soubor se uzavře před překročením limitu.
- `numbersp/db/manifest.json` obsahuje počet záznamů, relativní cesty k souborům, jejich velikosti a pravidlo rozdělení. Každá větev může obsahovat více souborů `phones-00001.jsonl`, každý nejvýše 1 MB.

## Pole záznamu

| Pole | Význam |
|---|---|
| `number` | Telefonní číslo v normalizovaném formátu E.164 |
| `type` | `scam`, `spam`, `safe`, `neutral` nebo `unknown` |
| `country` | ISO 3166-1 alpha-2, např. `CZ`, `SK` |
| `company` | Název veřejně identifikované firmy, pokud je doložen |


Neznámé údaje se nevyplňují odhadem. Chybějící pole se v JSONL vynechá. Ve výsledné databázi jsou pouze čtyři jednoduchá pole: number, type, country a company. Zdrojové URL a důkazy zůstávají v oddělených zdrojových souborech.

## Automatický sběr a bezpečný zápis

Workflow `.github/workflows/scrape.yml` lze spustit ručně přes GitHub Actions; navíc je nastavený denní plán. Skript respektuje robots.txt a při blokaci 403/429/503 sběr ukončuje. Zdrojová pozorování se zachovávají odděleně; databázový builder je slučuje přes dočasnou SQLite databázi, takže nemusí držet všechny záznamy v paměti.

Datové soubory se vytvářejí po řádcích. Manifest se zapisuje do dočasného souboru a atomicky přejmenuje. Při čtení používej streamování po řádcích, nikoli načtení celého souboru do paměti.

## Čtení

```python
import json
from pathlib import Path

for path in sorted(Path("numbersp/db").glob("[A-Z]*/*/*/phones-*.jsonl")):
    with path.open("r", encoding="utf-8") as fh:
        for line in fh:
            record = json.loads(line)
            # zpracuj jeden telefon
```

## Spuštění lokálně

```bash
pip install requests beautifulsoup4 phonenumbers openpyxl
python numbersp/ctu_download.py
python numbersp/scrape_numbers.py --max 500 --delay 2
```

Velikost shardů lze změnit parametrem `--max-bytes` u `build_database.py`. Výchozí limit je 1 MB.

## Škálování na 100 milionů+

Pro cílovou architekturu a důležité omezení GitHub úložiště viz [SCALE_ARCHITECTURE.md](SCALE_ARCHITECTURE.md). GitHub slouží pro kód a schéma, nikoli jako databázové úložiště desítek GB. Současný JSONL builder je pouze počáteční prototyp; není zatím 100M-ready produkční databáze. Pro ostrý provoz je nutné připojit trvalé objektové úložiště, canonical databázi a vyhledávací index. Do té doby se nesmí považovat 30denní Actions artifact za trvalé uložení.

## Parsování jednotlivých zdrojů

Každý web má vlastní modul v `numbersp/parsers/`:
`kdomivolal.py`, `vyhledatcislo.py`, `kdovolal.py`, `cisloinfo.py`,
`kdovolal_hledam.py` a `muzutozvednout.py`. Společné bezpečné HTML
pomocné funkce jsou v `base.py`; scraper vybírá parser podle názvu zdroje.

Ověřené zdrojové formáty:
- `kdomivolal.eu`: explicitní blok „Hodnocení“ a hlasovací řádky.
- `kdo-volal.eu`: explicitní „Celkové hodnocení“.
- `muzutozvednout.cz`: součty pozitivních, neutrálních a negativních hlasů;
  lookup používá `/telefonni-cislo/<národní číslo>` a omezuje se na CZ čísla.
- `vyhledatcislo.cz`: samostatné verdikty v sekci komentářů.
- `cislo.info`: explicitní součty hlasů komunity.
- `kdovolal.hledam.info`: explicitní kategorie příspěvku.

Kategorie se nesmí odvozovat z volných slov v textu stránky. Bez explicitního
hodnocení zdroje je výsledek `unknown`; při nerozhodném hlasování zůstává
`unknown`. Offline regresní testy jsou v `numbersp/test_parsers.py` a
samostatný workflow `.github/workflows/numbersp-parser-tests.yml` je spouští
při změně `numbersp/**`.
