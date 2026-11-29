# Seed databáze – K&F

Seed databáze je samostatná pracovní část aplikace. Procházení zapisuje pouze do tabulek `seed_*`; nespouští AI worker, nepoužívá `data/ai_queue.json`function raw() { [native code] } ani cron a nemění produkční záznamy.

## Spuštění a průběh

1. Přihlas se jako skutečný aktivní uživatel ID 2.
2. Na `/seed/run`function raw() { [native code] } vyber kapelu a rozsah let.
3. Po stisknutí Spustit se založí záznam `seed_jobs`function raw() { [native code] } a prohlížeč se ihned přesměruje na `/seed/log?id=...`function raw() { [native code] }.
4. Stránka logu volá samostatný PHP runner v krátkých požadavcích. Jeden požadavek provede jedno vyhledání nebo zpracuje jednu nalezenou stránku. Obnovení stránky nezaloží novou úlohu.
5. `/seed/log`function raw() { [native code] } ukazuje živý postup a skutečné DB zápisy. `/seed/db`function raw() { [native code] } zobrazuje počty tabulek a poslední uložené záznamy.

## Postup hledání

Pro každý rok zadaného období se provádí obecné hledání názvu kapely a cílené dotazy na Bandzone, Darkzin a Festivaly.eu přes Bing. Nalezené odkazy se ukládají do `seed_sources`function raw() { [native code] }. Stránky se načítají jednotlivě. Runner zpracovává strukturovaná data Schema.org Event/MusicEvent/Festival ve formátu JSON-LD a navíc zdrojové HTML archivy Bandzone (časové značky koncertů) a tabulky koncertů Darkzin. Akce mimo zadané roky, neplatná data a záznamy bez názvu se ignorují.

Z nalezených dat se ukládají:
- kapely do `seed_bands`function raw() { [native code] } a vazby účinkujících do `seed_event_bands`function raw() { [native code] };
- kluby a místa do `seed_venues`function raw() { [native code] };
- akce do `seed_events`function raw() { [native code] };
- navštívené zdroje a důkazy do `seed_sources`function raw() { [native code] } a `seed_source_links`function raw() { [native code] };
- průběh do `seed_logs`function raw() { [native code] }, přiřazený přes `job_id`function raw() { [native code] }.

Duplicitní akce se párují podle názvu, data a města; k existujícímu seed záznamu se připojí další důkazní zdroj. Nalezené entity mají stav `pending`function raw() { [native code] }. Import do produkce je samostatný schvalovací krok a runner jej nikdy neprovádí.

**Omezení extrakce:** mimo podporované HTML archivy Bandzone a Darkzin se akce automaticky ukládají pouze tehdy, když stránka poskytuje platná strukturovaná data JSON-LD Event. Ostatní stránky se evidují jako zdroje; z běžného textu se nevymýšlí neověřená data.

## Instalace

Migrace `migrations/002_seed_live_runner.sql`function raw() { [native code] } přidává stavový JSON do `seed_jobs`function raw() { [native code] } a vazbu logů na úlohu. Po nasazení ji spusť přes `/claude/seed/install/`function raw() { [native code] }. Vyžaduje se HTTP přístup serveru k Bing vyhledávání a k cílovým stránkám. Běh používá MySQL advisory lock, aby souběžné požadavky nespustily stejný krok dvakrát.
