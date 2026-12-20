# Databáze telefonních čísel

## Struktura databáze

- Zdrojová pozorování: `source-data/<zdroj>/<ISO2>/<první>/<druhá>/observations-*.jsonl`; jeden řádek = jedno pozorování ze zdroje.
- Výsledná databáze je rozdělena podle `ISO2 / první národní číslice / druhá národní číslice`.
- Každé telefonní číslo je v hlavní databázi právě jednou, bez ohledu na počet zdrojů.
- Každý zdroj má pro číslo vlastní aktuální klasifikaci. Novější pozorování stejného zdroje aktualizuje pouze jeho klasifikaci; hodnocení ostatních zdrojů zůstávají zachována.
- Limit jednoho databázového souboru je 1 000 000 bajtů (1 MB). Manifest uvádí počet záznamů, cesty a velikosti shardů.

## Pole záznamu

| Pole | Význam |
|---|---|
| `number` | Telefon v normalizovaném formátu E.164; jedinečný klíč |
| `type` | Souhrnný typ vypočtený z aktuálních hodnocení zdrojů |
| `sources` | Objekt `{zdroj: typ}`, samostatné aktuální hodnocení každého webu |
| `source_details` | Poslední zdrojové podklady: původní štítek, způsob klasifikace, firma, URL a zdrojová metadata |
| `country` | ISO 3166-1 alpha-2 |
| `company` | Doložená firma, pokud je dostupná |
| `updated_at` | Čas poslední aktualizace záznamu |

Příklad: jedno číslo může mít `sources` s hodnotou `{"kdomivolal":"spam","vyhledatcislo":"safe"}`. Telefon se přesto v databázi vyskytuje pouze jednou. Souhrnný `type` je odvozený údaj; jednotlivé zdrojové klasifikace se nepřepisují navzájem.

## Pořadí běhu

Workflow spustí parsery postupně v pořadí uvedeném v `--sites`. Každý parser:
1. načte a obnoví záznamy svého zdroje;
2. při objevování přeskočí pouze čísla, která už má zaznamenaná sám tento zdroj — nikoli čísla známá z jiných webů;
3. zapíše nové zdrojové pozorování, včetně vlastního typu;
4. po dokončení se znovu sestaví celá deduplikovaná databáze ze všech zdrojů, které už v běhu proběhly.

Takže pozdější parser může přidat další hodnocení ke známému číslu, ale nikdy nevytvoří druhý hlavní záznam. Pokud parser nic nového nenajde, databáze zůstane beze změny. Lookup (je-li zapnutý) proběhne v rámci příslušného parseru před sestavením databáze.

## Bezpečný zápis a čtení

Zdrojová pozorování se appendují do shardů do 1 MB. Builder používá dočasnou SQLite databázi a zapisuje výsledné JSONL postupně po řádcích; manifest se publikuje atomickým přejmenováním. Při čtení používej streamování po řádcích, nikoli načtení celého souboru do paměti.

## Parsování jednotlivých zdrojů

Každý web má vlastní modul v `numbersp/parsers/`: `kdomivolal.py`, `vyhledatcislo.py`, `kdovolal.py`, `cisloinfo.py`, `kdovolal_hledam.py`, `muzutozvednout.py` a `najdicislo.py`. `najdicislo` je zatím dostupný pro ruční test a není ve výchozím automatickém seznamu, dokud se neověří `robots.txt` a živý test. Bez explicitního hodnocení zdroje je výsledek `unknown`; při nerozhodném hlasování zůstává `unknown`. `vyhledatcislo` navíc respektuje stav `Počet hodnocení: 0` / `Nehodnoceno` a v takovém případě nepřebírá verdikt z obecných textů stránky. Firma se ukládá jen z jednoznačného samostatného řádku s explicitním štítkem (např. `Firma:`); volné komentáře se za firmu nepovažují. Offline regresní testy jsou v `numbersp/test_parsers.py`.

Fetcher vypisuje důvod nedostupnosti: `robots_disallowed`, `robots.txt` HTTP/request chybu, HTTP status, `timeout` nebo jinou `request_error`. Chyba načtení `robots.txt` se nezaměňuje za zákaz přístupu; pokud se pravidla nepodaří načíst, scraper pokračuje bez jejich lokálního vyhodnocení a zaznamená důvod.

## Modulární SQLite scraper

Spouštěcí příkaz zůstává beze změny:

```bash
python3 scrape_sqlite.py --sites kdovolal --delay 1.5 --spam --scam --safe --unknown
```

Implementace je rozdělena do samostatných modulů:

- `source_config.py` – jediný registr zdrojů, společná normalizace telefonů, výchozí prodleva, timeouty a seznam opakovatelných HTTP stavů.
- `http_client.py` – společná HTTP session pro oba vstupní postupy, stejné hlavičky, pacing, timeout a jednorázová obnova po HTTP 431 vymazáním cookies.
- `scrape_sqlite.py` – zpětně kompatibilní vstupní bod pro Termux a starší importy.
- `scraper_core.py` – SQLite schéma, migrace, transakce, ukládání záznamů, aktivní fronta, trvalá odložená fronta odkazů a stav zdrojů.
- `scraper_http.py` – robots.txt, dekódování odpovědí, seznamové odkazy a jednotné cooldown/retry pro dočasné HTTP chyby.
- `scraper_discovery.py` – doplňování fronty, stránkování, WordPress API a sestavení zdrojového záznamu.
- `scraper_latest.py` – samostatný průchod nejnovějšími čísly a komentáři.
- `scraper_runner.py` – orchestraci jednoho zdroje, zpracování fronty a souhrn běhu.
- `scraper_cli.py` – argumenty příkazové řádky, výběr zdrojů, signály a životní cyklus procesu.
- `parsers/` – samostatný parser každého webu; parsery zůstávají nezávislé na SQLite.

Starší `scrape_numbers.py` ukládá průběžná zdrojová pozorování do JSONL; `scrape_sqlite.py` používá obnovitelnou SQLite frontu a databázi. Zatím zůstávají dva rozdílné způsoby ukládání, aby se neporušila existující data a workflow. Oba ale používají stejný registr zdrojů, normalizaci, HTTP klient a parsery. Konkrétní rozdíly mezi weby jsou soustředěny v jednom záznamu `SITES`: URL, seed stránky, regex detailu, stránkování, nejnovější stránky a případný lookup/API adaptér. Samostatný parser řeší už jen extrakci obsahu a odkazů z HTML/JSON.

Dočasné HTTP stavy (včetně 408, 425, 429, 431 a vybraných 5xx) se ve SQLite běhu řeší společným cooldownem a opakováním stejné URL; nemají se po třech pokusech trvale odložit jako neúspěšné. JSONL běh používá stejnou HTTP vrstvu a sdílený backoff, s omezeným počtem opakování na jeden požadavek. HTTP 431 navíc vyvolá vymazání cookies a jeden okamžitý opakovaný požadavek. Každý parser musí implementovat `parse_detail` a `extract_links`; kontrakt je ověřen testem všech zaregistrovaných zdrojů. Aktivní fronta má limit 500 čekajících URL na zdroj, ale další objevené odkazy se ukládají do `scrape_discovery_overflow` a postupně se přesouvají do aktivní fronty. Limit tedy omezuje počet právě zpracovávaných URL, nikoli počet objevených odkazů; odkazy se kvůli plné frontě nezahazují.

## Spuštění lokálně

```bash
pip install requests beautifulsoup4 phonenumbers openpyxl
python numbersp/ctu_download.py
python numbersp/scrape_numbers.py --max 500 --delay 2 --lookup
```

GitHub Actions workflow `.github/workflows/scrape.yml` provádí stejný postup. GitHub repozitář není dlouhodobé úložiště pro desítky GB; pro velmi rozsáhlou databázi bude potřeba externí trvalé úložiště.
