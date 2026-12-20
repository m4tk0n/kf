# NUMBERSP – sběr a vyhodnocení telefonních čísel

Kód je ve složce `numbersp`. Databáze se vytváří podle `schema.sql` v `~/numbersp/data/numbers.db`.

## Databáze

Obsahuje šest tabulek:

- `numbers` – telefonní čísla a jejich aktuální výsledný verdikt.
- `sources` – číselník zdrojů a jejich důvěryhodnost.
- `verdicts` – číselník `scam`, `spam`, `safe`.
- `observations` – samostatné hlášení každého zdroje pro dané číslo.
- `whitelist` – ověřená telefonní čísla institucí.
- `spoofing_reports` – nejvýše jeden aktuální záznam spoofingu na číslo.

## Spoofing

Spoofing je oddělený od verdiktů `scam`, `spam` a `safe`. Tabulka uchovává pouze
jeden souhrnný záznam pro každé číslo. Uchovává `first_seen` (první nález) a
`last_seen` (poslední nález), takže lze zjistit dobu, po kterou bylo zneužití
opakovaně zaznamenáváno. Novější hlášení obnoví platnost a aktualizuje poslední
zdroj. Důvěryhodnost a stav `confirmed` se při slabším novém hlášení nesnižují.

Výchozí platnost komunitního hlášení je 7 dní. Jednotlivý zdroj může dobu změnit
nastavením `spoofing_days` v `sources.toml` (například instituce 30 dní).
Po expiraci se záznam pouze přestane vracet jako aktivní; v databázi zůstává.
Automatické mazání zatím není zapnuté. Funkce `cleanup_expired_spoofing` je
ponechána pro pozdější ruční nebo plánované čištění.

Zápis z parseru nebo jiného zdroje se provádí přes
`db.report_spoofing(con, cfg, source, number, status="suspected", details=None)`.
Stav je `suspected` nebo `confirmed`. Samotná zmínka telefonního čísla v článku
není důkaz spoofingu; parser musí předat číslo jen při výslovném kontextu zneužití.

## Whitelist

Soubor `whitelist.txt` používá formát:

    +420 800 123 456 | Název instituce | Poznámka

Do whitelistu se zapisují jen čísla ověřená na oficiálním webu instituce.
Whitelist chrání před chybným označením běžných oficiálních linek, ale neřeší
spoofing – podvodník může podvrhnout i číslo uvedené na whitelistu.

## Instituce

Registr institucí je v `source/institutions.py`. Zatím obsahuje pouze Policii ČR.
Její informační stránky vysvětlují podvodné telefonáty, ale samy o sobě nejsou
databází útočných čísel. Číslo zmíněné v článku se nesmí automaticky označit
jako podvodné.

## Příkazy

    python run.py --init
    python run.py --list
    python run.py kdovolal
    python run.py kdovolal --loop
    python run.py --stats
    python run.py --recompute
