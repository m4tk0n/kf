# NUMBERSP – sběr a vyhodnocení telefonních čísel

Kód je ve složce `numbersp`. Databáze se vytváří podle `schema.sql` v `~/numbersp/data/numbers.db`.

## Databáze

Obsahuje pouze pět tabulek:

- `numbers` – telefonní čísla a jejich aktuální výsledný verdikt.
- `sources` – číselník zdrojů a jejich důvěryhodnost.
- `verdicts` – číselník `scam`, `spam`, `safe`.
- `observations` – samostatné hlášení každého zdroje pro dané číslo.
- `whitelist` – ověřená telefonní čísla institucí.

Žádné tabulky `runs` ani `source_state`. Stav parseru je pouze v paměti.
Verdikt čísla se přepočítává ze všech jeho hlášení. Čerstvé oficiální hlášení
má po nastavenou dobu přednost před komunitními zdroji.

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
