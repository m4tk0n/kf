# Seed databáze – K&F

Seed databáze je samostatná pracovní část aplikace. Procházení zapisuje pouze do tabulek `seed_*`; nespouští AI worker, nepoužívá `data/ai_queue.json`function raw() { [native code] } ani cron a nemění produkční záznamy.

## Spuštění a průběh

1. Přihlas se jako skutečný aktivní uživatel ID 2.
2. Na `/seed/run`function raw() { [native code] } vyber kapelu a rozsah let.
3. Po stisknutí Spustit se založí záznam `seed_jobs`function raw() { [native code] } a prohlížeč se ihned přesměruje na `/seed/log?id=...`function raw() { [native code] }.
4. Stránka logu volá samostatný PHP runner v krátkých požadavcích. Jeden požadavek provede jedno vyhledání nebo zpracuje jednu nalezenou stránku. Obnovení stránky nezaloží novou úlohu.
5. `/seed/log`function raw() { [native code] } ukazuje živý postup a skutečné DB zápisy. `/seed/db`function raw() { [native code] } zobrazuje počty tabulek a poslední uložené záznamy.

## Postup hledání

Pro každý rok a kombinaci hledaného výrazu se provádí obecné vyhledávání napříč více vyhledávači: Google, Bing a DuckDuckGo. Dotazy obsahují různé výrazy (koncerty, koncert, festival, turné, tour, gigs, live, vystoupení), ale nepoužívají omezení `site:` ani pevný seznam domén. Výsledky se slučují a deduplikují; procházet se mohou stránky z libovolné domény. Konkrétní weby jako Bandzone, Darkzin nebo Festivaly.eu nejsou podmínkou ani prioritním seznamem.

Nalezené odkazy se ukládají do `seed_sources` a stránky se načítají jednotlivě. Každý zdroj se zaznamená i v případě, že se z něj nepodaří vytěžit akci. Extrakce aktuálně podporuje strukturovaná data Schema.org Event/MusicEvent/Festival ve formátu JSON-LD a navíc známé HTML archivy Bandzone a tabulky Darkzin. U ostatních webů se automatické uložení akce zatím opírá o JSON-LD; samotné obecné HTML texty se zatím univerzálně neparsují.

Z nalezených dat se ukládají:
- kapely do `seed_bands` a vazby účinkujících do `seed_event_bands`;
- kluby a místa do `seed_venues`;
- akce do `seed_events`;
- navštívené zdroje a důkazy do `seed_sources` a `seed_source_links`;
- průběh do `seed_logs`, přiřazený přes `job_id`.

Duplicitní akce se párují podle názvu, data a města; k existujícímu seed záznamu se připojí další důkazní zdroj. Nalezené entity mají stav `pending`. Import do produkce je samostatný schvalovací krok a runner jej nikdy neprovádí.

**Omezení vyhledávání:** veřejné HTML výsledky Google, Bing a DuckDuckGo se mohou lišit podle dostupnosti, regionu, blokování automatizovaných požadavků a změn HTML. Selhání jednoho vyhledávače neblokuje pokus o ostatní.
## Instalace

Migrace `migrations/002_seed_live_runner.sql`function raw() { [native code] } přidává stavový JSON do `seed_jobs`function raw() { [native code] } a vazbu logů na úlohu. Po nasazení ji spusť přes `/claude/seed/install/`function raw() { [native code] }. Vyžaduje se HTTP přístup serveru k Bing vyhledávání a k cílovým stránkám. Běh používá MySQL advisory lock, aby souběžné požadavky nespustily stejný krok dvakrát.
