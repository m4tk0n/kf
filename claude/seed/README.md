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

## Webová instalace

Instalační stránka je v `install/index.php` a na webu je dostupná na adrese:

`/claude/seed/install/`

- Přístup je povolen pouze skutečně přihlášenému, aktivnímu uživateli s ID `2`. Kontroluje se reálná session, nikoli případná efektivní/testovací identita.
- Každý požadavek POST vyžaduje platný CSRF token a kontrolu původu požadavku.
- Stránka zobrazí stav základních seed tabulek a počet jejich řádků.
- Instalátor lze spouštět opakovaně: vytvoří chybějící základní tabulky a aplikuje dosud neprovedené migrace.
- Existující tabulky ani data nemaže. Změny struktury existujících tabulek se provádějí výhradně verzovanými SQL migracemi.
- Provedené migrace eviduje v tabulce `seed_schema_migrations` včetně SHA-256 kontrolního součtu. Již provedené migrace přeskočí; změněný historický soubor odmítne.
- Při chybě se zastaví. Po opravě lze instalátor znovu spustit. Migrační SQL musí být navrženo tak, aby šlo bezpečně opakovat, pokud selže před zapsáním do evidence.
- SQL soubory nejsou přímo dostupné přes HTTP; jejich čtení z PHP instalátoru zůstává povoleno.
- Instalace se nespouští automaticky při deploymentu. Samotné nasazení souborů tabulky nevytvoří.

Instalátor používá databázový prefix, charset a collation z hlavní konfigurace K&F. Nevytváří žádné produkční tabulky ani JSON soubory.


## Aktualizace struktury databáze

Nikdy neupravuj již nasazené soubory v `sql/001_seed_*.sql` až `sql/009_seed_*.sql` s očekáváním, že se změna projeví v existující databázi. Tyto soubory slouží pouze k vytvoření chybějících základních tabulek.

Každou pozdější změnu struktury přidej jako nový soubor do `migrations/`, například:

- `001_add_band_country.sql`
- `002_add_event_external_id.sql`

Pravidla migrací:

1. Číselný prefix určuje pořadí. Již nasazené migrace nikdy nepřejmenovávej ani neupravuj.
2. Každý nový soubor se aplikuje pouze jednou; instalátor jeho název a SHA-256 uloží do `seed_schema_migrations`.
3. Používej bezpečné a podle možností idempotentní příkazy. MySQL DDL může provést implicitní commit, proto případné selhání nemusí vrátit předchozí příkazy zpět.
4. Pokud migrace selže, oprav ji tak, aby zvládla již provedenou část, nebo připrav opravnou migraci. Neměň soubor migrace, která už byla úspěšně zaznamenána.
5. Po nasazení nové migrace se přihlas jako uživatel ID 2 a spusť instalátor. Samotný deployment databázi nemění.

Evidence migrací je samostatná seed tabulka a nijak nezasahuje do produkčního schématu.


## Soukromé nástroje uživatele ID 2

Stránka Seed history obsahuje vlastní navigaci: historii úloh, log AI workeru, přehled čekajících seed záznamů, validator, DB a odkaz na instalátor. Všechny stránky ověřují skutečnou aktivní session uživatele ID 2. Rozhraní používá kompaktní písmo 8 px.

- Logy AI workeru se ukládají do seed_logs; nejsou to aplikační bezpečnostní logy. Worker posílá řádky stdout/stderr přes chráněné API.
- Tabulka seed_logs se vytvoří migrací migrations/001_seed_logs.sql. Po nasazení je nutné spustit instalátor seed databáze.
- Schvalování zatím zobrazuje souhrn a frontu pending seed entit; stránka nic automaticky nepřenáší do produkce.
- Validator provádí pouze kontroly konzistence a data nemění.
- DB přehled uvádí počet řádků, velikost dat a indexů v KB a poslední dostupný čas zápisu.


### Ruční spuštění procházení

V soukromé navigaci je stránka `seed/run` (Spustit procházení). Aktuálně podporuje ruční zadání procházení jedné kapely:
- Našeptávač hledá názvy v produkční tabulce kapel, v pending návrzích kapel a v `seed_bands`.
- Stejné názvy slučuje do jednoho výsledku a u výsledku uvádí dostupné zdroje.
- Uživatel vybere konkrétní záznam a rozsah let.
- Vytvoří se řádek v `seed_jobs` a položka ve frontě workeru `data/ai_queue.json`.
- Worker převezme rozsah let z konkrétní položky fronty a aktualizuje stav i průběh příslušného řádku `seed_jobs`.
- Procházení začne při nejbližším spuštění workeru (plánovaně každou hodinu); formulář sám nespouští GitHub Actions okamžitě.
- Procházení akcí, klubů/míst a turné zatím není implementováno; položky jsou v rozhraní označeny jako připravované.
