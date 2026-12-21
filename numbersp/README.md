# NUMBERSP – sběr a vyhodnocení telefonních čísel

Kód je ve složce `numbersp`. Databáze se vytváří podle `db/schema.sql` v
`~/numbersp/data/numbers.db`.

## Zdroje dat

Konfigurace zdrojů je v `config/sources.toml`; konkrétní parsery jsou v `source/`.
Každý zdroj se spouští samostatně příkazem `python run.py NAZEV --loop`.
Nespouštíme jeden dlouhý sekvenční proces pro všechny weby.

Připravené samostatné zdroje a skupiny:

1. komunitní web kdovolal.cz,
2. komunitní web kdomivolal.cz,
3. telefonnidatabaze.cz,
4. muzutozvednout.cz,
5. vyhledatcislo.cz nebo tellows.cz (záložně zmeskane.cz / neznamicislo.cz),
6. oficiální varování Policie ČR, NÚKIB a ČOI,
7. bezpečnostní upozornění bank a operátorů,
8. veřejné open-source seznamy z GitHubu.

Každý zdroj má vlastní modul v `source/` a vlastní sekci v `config/sources.toml`.
`kdovolal.cz` a `kdomivolal.cz` jsou zapnuté pouze pro omezený testovací běh
jedné stránky. Ostatní zdroje jsou připravené, ale vypnuté do ověření dostupnosti,
formátu dat, podmínek použití a `robots.txt`. Referenční číslovací plán ČTÚ zůstává mimo
běžnou sběrnou smyčku; slouží k ověření rozsahů, operátorů a typu linky.

### Právní a technické kontroly

- Podmínky kdovolal.cz výslovně zakazují automatické roboty, dávkové načítání,
  crawlování, sběr, ukládání a další poskytování dat. V NUMBERSP je zapnutý
  pouze uživatelem určený omezený testovací běh jedné stránky; nejde o povolení
  k hromadnému sběru ani o potvrzení souladu s podmínkami.
- Podmínky kdomivolal.cz zakazují automatizované roboty, vyhledávání,
  shromažďování a ukládání dat třetí osobou. V NUMBERSP je zapnutý pouze
  omezený testovací běh jedné stránky; nejde o povolení k hromadnému sběru.
- U ostatních komunitních webů je nutné před zapnutím samostatně ověřit aktuální
  podmínky a pravidla `robots.txt`; samotná veřejná dostupnost stránky není
  povolením k automatickému sběru.
- U GitHub datasetů se kontroluje licence konkrétního repozitáře, původ dat,
  země a formát čísel. Neznámý seznam se nesmí automaticky vydávat za ověřený
  český seznam podvodných čísel.
- U RSS/API se používají oficiálně zveřejněné kanály. Číslo v článku není samo
  o sobě důkazem podvodu ani spoofingu; musí být jasně uvedeno, jakou roli
  číslo v upozornění má.
- Komentáře uživatelů se do NUMBERSP nekopírují celé. Ukládají se normalizované
  číslo, klasifikace, skóre (pokud existuje), čas, zdroj a stručný technický
  kontext nutný k vysvětlení výsledku. Osobní údaje autorů komentářů se
  nezískávají.

## Jednotná pravidla všech zdrojů

Všechny zdroje NUMBERSP podléhají stejným pravidlům. Samostatné soubory v
`source/` existují výhradně kvůli rozdílné technické struktuře webů, jejich
HTML/API, stránkování a způsobu vyhledání záznamů. Parser nesmí zavádět vlastní
pravidla ukládání, normalizace, aktualizací ani vyhodnocení.

Společná pravidla a jejich jediné umístění:

- `lib/vocabulary.py` je jediný zdroj pravdy pro verdikty, aliasy, priority,
  slovníky názvosloví jednotlivých webů, textovou klasifikaci a další společné
  štítky. Slovníky se nesmějí kopírovat do parserů, konfigurace ani databázového
  schématu.
- `lib/normalize.py` zajišťuje jedinou normalizaci a validaci telefonních čísel.
- `lib/base.py` definuje společný datový formát `Rec` a rozhraní parserů.
- `lib/runner.py` a `db/database.py` zajišťují společné zpracování, pravidla
  nových a existujících čísel, ukládání, aktualizace a výsledné vyhodnocení.
- každý parser vrací strukturované záznamy ve formátu `Rec`; může obsahovat
  pouze načítání konkrétního webu, jeho HTML/API strukturu, stránkování a
  extrakci zdrojových polí. Původní štítek předává centrálnímu slovníku.
- parser nesmí definovat vlastní převodní tabulku, verdikt, prioritu,
  normalizaci, validaci ani ukládání do databáze. Parsery do databáze přímo
  nezapisují.
- všechny zdroje používají jediný číselník:
  `scam`, `spam`, `safe`, `telemarketing`, `debt_collection`,
  `survey`, `robocall`, `unknown`.
- `unknown` nesmí založit nové číslo; může doplnit evidenci již známého čísla.
- komentáře uživatelů se nestahují ani neukládají; telefonní operátoři se
  nesbírají. Ukládají se pouze povolené strukturované údaje potřebné pro evidenci.

Změna společného pravidla se provádí pouze v centrální vrstvě a automaticky
platí pro všechny zdroje. Úprava parseru smí řešit výhradně technickou odlišnost
konkrétního webu. Testy kontrolují, že parsery znovu nezavádějí vlastní slovníky.

## Struktura projektu

V kořeni zůstávají pouze vstupní a provozní soubory:

- `run.py` – jediné vstupní místo pro spuštění parserů,
- `service.py` – správa SQLite databáze,
- `start_all.sh`, `stop_all.sh` – správa samostatných běhů v tmux,
- `README.md` – dokumentace.

Pomocné části jsou oddělené:

- `db/` – databázová vrstva a `schema.sql`,
- `lib/` – společné síťové a normalizační funkce,
- `config/` – konfigurace zdrojů a whitelist,
- `source/` – samostatné moduly jednotlivých zdrojů,
- `tests/` – regresní testy,
- `data/` – databáze a výstupy diagnostického dumpu.

## Spouštění v Termuxu

Doporučené balíčky:

    pkg install python tmux

Pro delší běh:

    termux-wake-lock
    bash start_all.sh

`start_all.sh` spustí každý zapnutý zdroj v samostatné tmux session
`np_<zdroj>`. Připojení k oknu:

    tmux attach -t np_kdovolal

Odpojení bez ukončení procesu: `Ctrl-b`, potom `d`.

Přehled běžících oken:

    tmux list-sessions

Zastavení všech NUMBERSP oken:

    bash stop_all.sh
    termux-wake-unlock

### Autostart po restartu telefonu

1. Nainstaluj aplikaci Termux:Boot ze stejného distribučního zdroje jako Termux.
2. Jednou spusť Termux:Boot, aby se zaregistroval.
3. V Termuxu vytvoř spouštěcí adresář a skript:

       mkdir -p ~/.termux/boot
       cat > ~/.termux/boot/start-numbersp <<'EOF'
       #!/data/data/com.termux/files/usr/bin/bash
       termux-wake-lock
       cd "$HOME/storage/shared/numbersp" || exit 1
       bash start_all.sh
       EOF
       chmod +x ~/.termux/boot/start-numbersp

4. V nastavení Androidu vypni optimalizaci baterie pro Termux i Termux:Boot.
   Povol běh na pozadí a automatické spouštění, pokud to výrobce telefonu nabízí.

Autostart je závislý na Androidu a výrobci zařízení; po aktualizaci systému
ověř, že tmux sessions skutečně běží.

## Databáze

Obsahuje šest tabulek:

- `numbers` – telefonní čísla a jejich aktuální výsledný verdikt.
- `sources` – pouze číselník `id` a `name`; důvěryhodnost a časové parametry jsou v `config/sources.toml`.
- `verdicts` – společný číselník osmi verdiktů: `scam`, `spam`, `safe`, `telemarketing`, `debt_collection`, `survey`, `robocall`, `unknown`.
- `observations` – samostatné hlášení každého zdroje pro dané číslo.
- `whitelist` – ověřená telefonní čísla institucí.
- `spoofing_reports` – nejvýše jeden aktuální souhrnný záznam spoofingu na číslo.

## Spoofing

Spoofing je oddělený od verdiktů `scam`, `spam` a `safe`. Tabulka uchovává
jeden souhrnný záznam pro každé číslo. Uchovává `first_seen` (první nález) a
`last_seen` (poslední nález). Novější hlášení obnoví platnost a aktualizuje
poslední zdroj. Důvěryhodnost a stav `confirmed` se při slabším novém hlášení
nesnižují.

Výchozí platnost komunitního hlášení je 7 dní. Jednotlivý zdroj může dobu změnit
nastavením `spoofing_days` v `config/sources.toml`. Po expiraci se záznam pouze
přestane vracet jako aktivní; v databázi zůstává.

Zápis se provádí přes
`db.report_spoofing(con, cfg, source, number, status="suspected", details=None)`.
Samotná zmínka telefonního čísla v článku není důkaz spoofingu.

## Whitelist

Soubor `config/whitelist.txt` používá formát:

    +420 800 123 456 | Název instituce | Poznámka

Do whitelistu se zapisují jen čísla ověřená na oficiálním webu instituce.
Whitelist chrání před chybným označením běžných oficiálních linek, ale neřeší
spoofing – podvodník může podvrhnout i číslo uvedené na whitelistu.

## Příkazy

Každý zdroj se spouští samostatně. Fázové přepínače platí stejně pro všechny zdroje:

    python3 run.py --tellows --delay 2          # všechny fáze
    python3 run.py --tellows --delay 2 --url     # pouze kontrola URL
    python3 run.py --tellows --delay 2 --stare   # pouze kontrola záznamů starších 7 dnů
    python3 run.py --tellows --delay 2 --sber    # pouze sběr nových dat

Bez `--url`, `--stare` nebo `--sber` proběhnou všechny fáze v pořadí URL, staré záznamy, sběr dat. Fázové přepínače jsou vzájemně výlučné.

    python run.py --init
    python run.py --list
    python run.py muzutozvednout
    python run.py muzutozvednout --loop
    python run.py --stats
    python run.py --recompute

Správa databáze:

    python service.py --createdb
    python service.py --infodb
    python service.py --infodb --tab sources


## Oficiální instituce

Oficiální varování se ukládají do `institution_updates` i tehdy, když neobsahují
telefonní číslo. `institution_state` uchovává čas poslední úspěšné kontroly a
úplného průchodu. Číslo zmíněné v článku se bez ověření jeho role automaticky
nepřidává jako podvodné.

První důkladné naplnění policejního archivu:

    python run.py --institutions policie --full

Následné aktualizační kontroly:

    python run.py --institutions policie

### Banky

Samostatný sběr bezpečnostních upozornění českých bank:

    python run.py --banky

První kontrola všech nastavených bank bez čekání na interval:

    python run.py --banky --full

Připravené zdroje: Česká spořitelna, ČSOB, Komerční banka, Air Bank,
MONETA Money Bank, Fio banka, Raiffeisenbank, mBank a UniCredit Bank.
Každá banka má vlastní interval (výchozí 24 hodin) a vlastní stav poslední
úspěšné kontroly v `institution_state`.

Parser kontroluje oficiální bezpečnostní stránky a případné RSS/Atom kanály.
RSS odkazy zveřejněné přímo na stránce banky vyhledává automaticky; další
ověřené kanály lze přidat do `rss_urls` u konkrétní banky v
`config/sources.toml`. Číslo se uloží pouze tehdy, když text výslovně
spojuje telefonní číslo s podvodným voláním nebo pachatelem. Běžné kontaktní
linky bank se neukládají jako podvodná čísla. Celé články ani komentáře se
do databáze nekopírují.
