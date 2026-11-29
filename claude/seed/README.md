# Seed databáze – K&F

Tato složka obsahuje SQL pro samostatnou pracovní databázi automatického dohledávání koncertů. Tabulky slouží k ukládání nalezených akcí, kapel, míst, turné a důkazů ze zdrojů před jejich ručním schválením.

## Oddělení od produkce

- Seed tabulky jsou oddělené od produkčních tabulek.
- Seed SQL není součástí produkčního instalátoru v `install/`.
- Soubory se nespouštějí při běžném deploymentu.
- Spuštění SQL musí být samostatný, vědomý krok.
- Skripty používají stejné zástupné znaky jako produkční SQL: `{prefix}`, `{charset}`, `{collation}`.
- Před instalací je nutné tyto zástupné znaky nahradit hodnotami z konfigurace K&F. Prefix musí být stejný jako v produkci, aby seed tabulky mohly být ve stejné databázi, ale zůstaly oddělené názvem.

## Pořadí instalace

Spouštěj SQL soubory v číselném pořadí:

1. `sql/001_seed_jobs.sql` – zadání a průběh hledání
2. `sql/002_seed_bands.sql` – nalezené kapely včetně textového žánru
3. `sql/003_seed_venues.sql` – nalezené kluby a místa
4. `sql/004_seed_tours.sql` – nadřazené záznamy turné
5. `sql/005_seed_events.sql` – nalezené akce
6. `sql/006_seed_event_bands.sql` – účinkující na akcích
7. `sql/007_seed_tour_events.sql` – zastávky turné
8. `sql/008_seed_sources.sql` – navštívené internetové zdroje
9. `sql/009_seed_source_links.sql` – důkazy propojené s konkrétními záznamy

Všechny tabulky používají prefix `seed_` za aplikačním prefixem, například `kf_seed_events`.

## Stavy záznamů

Entity v seed tabulkách používají textový stav:

- `pending` – čeká na schválení (výchozí stav)
- `approved` – schváleno
- `rejected` – zamítnuto
- `imported` – přeneseno do produkčních tabulek a vytvořen/aktualizován příslušný JSON

Stavy úlohy v `seed_jobs` jsou řízené workerem, typicky `queued`, `running`, `completed` a `error`.

## Vazby a zdroje

- Akce odkazuje na seed místo přes `seed_events.venue_id`.
- Účinkující jsou v `seed_event_bands`; jedna akce může mít více kapel.
- Turné je nadřazený záznam v `seed_tours`; jeho zastávky jsou samostatné akce propojené přes `seed_tour_events`.
- Zdroj může dokládat více záznamů přes `seed_source_links`.
- Každý řádek `seed_source_links` má odkazovat právě na jednu entitu (akci, kapelu, místo nebo turné).
- `confidence` a `reliability` jsou hodnoty v rozsahu 0 až 1; nejsou náhradou za doložené zdroje.

## Schvalování a přenos

Při schválení se záznamy nejprve porovnají s produkcí. Pokud už odpovídající produkční záznam existuje, použije se jeho ID v poli `matched_*_id`; jinak se vytvoří nový produkční záznam. Teprve schválené záznamy se zapisují do produkčních tabulek a následně se vytvoří nebo aktualizují produkční JSON.

SQL soubory v této složce pouze vytvářejí strukturu seed databáze. Neprovádějí import, nespouštějí agenta a nemění žádná produkční data.
