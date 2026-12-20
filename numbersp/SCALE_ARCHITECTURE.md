# Numbersp – architektura pro 100 milionů+ čísel

## Cíl a důležitá hranice

Cílová kapacita je nejméně 100 000 000 unikátních telefonních čísel. GitHub repository je určeno pro zdrojový kód, konfiguraci, schémata, testy a dokumentaci. Nesmí být primárním úložištěm celé databáze: velké datové commity zvětšují historii Git, zpomalují checkout/clone a zhoršují obnovu. GitHub Actions artifacts mají omezenou retenci a nejsou trvalou databází.

Datové úložiště proto musí být oddělené od repozitáře. Konkrétní cloudový provider zatím není nakonfigurován; do jeho připojení se nesmí tvrdit, že je 100M storage hotové.

## Logický záznam

Jeden telefon = jeden aktuální záznam, jeden řádek při exportu JSONL:

`{"number":"+420123456789","type":"scam","country":"CZ","company":"Firma s.r.o."}`

- `number`: normalizovaný E.164, text (nikdy integer).
- `type`: řízená hodnota `scam|spam|safe|neutral|mixed|unknown`.
- `country`: ISO 3166-1 alpha-2; null/vynecháno, pokud není spolehlivě určeno.
- `company`: název doložené firmy; vynecháno, pokud není znám.
- Interní importní vrstva navíc uchovává zdroj, čas zjištění, důvěryhodnost a původ hodnot. Tyto údaje se agregují při výpočtu aktuálního záznamu, ne jako desítky polí pro každý řádek veřejného exportu.

Názory zdrojů se nesmějí slepě sčítat jako nezávislé hlasy: deduplikovat pozorování podle čísla + zdroje + typu a zachovat provenienci. Konflikty označit jako mixed / vyžadující kontrolu; nevyvozovat scam pouze z počtu duplicitních stránek.

## Datová architektura

1. **Ingest** – stahovače získávají veřejně dostupná data, respektují robots.txt, podmínky webu, limity a retry/backoff.
2. **Raw observations** – neměnná dávková vrstva, partition podle data a zdroje; opakovaný import stejné dávky je idempotentní.
3. **Normalize & validate** – E.164, country, typy, firemní názvy, validace a deduplikace.
4. **Canonical store** – databáze s unikátním klíčem `number`, aktualizace pouze změněných záznamů.
5. **Bulk export** – komprimované JSONL soubory v objektovém úložišti, každý záznam na řádku.
6. **Lookup index** – index pro přesné vyhledání čísla; neprohledávat všechny exportní soubory při každém dotazu.

## Doporučené fyzické rozdělení

- Stabilní partition key: první 2 hex znaky SHA-256 normalizovaného čísla (256 logických bucketů); hash se počítá až po E.164 normalizaci.
- V každém bucketu data dále dělit na neměnné dávkové segmenty a časové/verzovací manifesty.
- JSONL exporty komprimovat gzip/zstd. Cílová velikost jednoho komprimovaného objektu přibližně 64–256 MB pro dávkové zpracování; pro menší částečné soubory se limit může snížit. Požadavek na snadné čtení řešit streamováním, nikoliv vytvářením milionů 1MB souborů.
- Manifest obsahuje schema_version, generaci, bucket, počet řádků, velikost, checksum, min/max key a objektovou cestu.
- Zápis: vytvořit dočasný objekt → ověřit počet/JSON/checksum → publikovat nový manifest atomicky. Starou generaci ponechat do potvrzení nové.
- Vyhledávací index musí být samostatný (např. PostgreSQL s hash/range partitioning a unique indexem, případně specializovaný key-value index). Volba technologie závisí na požadované latenci, zápisové frekvenci, ceně a provozním rozpočtu.

## Kapacitní odhad

Při průměru 100–200 bajtů na záznam je 100M řádků zhruba 10–20 GB nekomprimovaného JSONL, bez indexů, raw historie a replik. Skutečná velikost se musí změřit na reprezentativním vzorku. Git historie není pro takový objem vhodná.

## Provozní pravidla

- Žádné načtení celého datasetu do RAM; streamy, kurzory a dávky.
- Dávkový upsert, checkpoint po každé úspěšné dávce.
- Idempotence a retry bez duplikátů.
- Validace schématu a checksum před publikací.
- Neúspěšný import nesmí přepsat poslední validní generaci.
- Logovat počet stažených, nových, změněných, duplicitních, odmítnutých a konfliktních záznamů.
- Pravidelné zálohy, test obnovy, monitoring růstu a nákladů.
- Nikdy nevymýšlet country/company ani bezpečnostní klasifikaci.

## Co chybí před ostrým 100M provozem

1. Vybrat a nakonfigurovat trvalé objektové úložiště a tajné klíče mimo Git.
2. Vybrat canonical DB a index podle očekávaného provozu.
3. Implementovat a otestovat importní pipeline a inkrementální export.
4. Otestovat výkon a cenu na postupně rostoucích datech (1M, 10M, 100M).
5. Teprve poté vypnout dočasné artifact-based předávání dat.
