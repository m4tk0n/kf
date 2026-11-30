# Propojený seed K&F

Všechny katalogové návrhy akcí, kapel, míst a turné jsou ve stavu `pending`; nejsou publikované. U zdrojů pole `status` vyjadřuje ověření zdroje.

## Soubory

- `events.json` – akce, jejich vystoupení, vazby na místa, kapely a turné
- `bands.json` – kapely včetně zpětných vazeb na akce a turné
- `venues.json` – místa včetně zpětných vazeb na akce
- `tours.json` – turné a vazby na zastávky a kapely
- `sources.json` – zdroje, na které odkazují ostatní záznamy
- `status.json` – rozsah sběru, počty a výsledek kontroly integrity

## SQL seed do databázové fronty

Při čisté instalaci se připravené záznamy vloží do tabulky `pending` soubory v `install/sql/seed/`. Plný původní záznam je uložen v `pending.payload`; návrhy se nevkládají do katalogových tabulek. SQL soubory se spouštějí pouze při instalaci / opětovném spuštění instalátoru, nikoli běžným FTP deployem.

## Propojení

Vazby používají stabilní textová ID: akce → místa, vystoupení → kapely, akce → turné, turné → zastávky a kapely. Neznámé vazby zůstávají prázdné nebo `null`; nevytvářejí se odhadem.

## Stav kontroly k 30. 11. 2026

- 1,331 akcí, 135 kapel, 71 míst, 18 turné a 309 zdrojů.
- 69 z 71 míst má ověřenou adresu; bez adresy zůstávají: kolaj-22-poprad, underground-club-eggenthal.
- Smer Klub a Smer Klub 77 v Žilině byly sjednoceny na jeden fyzický záznam; starší a novější akce tak odkazují na stejné místo.
- Další ověřovací vlna doplnila adresy pro 2Koła, KAPU, L'86, Raiffeisenhof/HIP Stage, Monte Paradiso Club a AG Club.
- Koľaj 22 Poprad a Underground Club Eggenthal zůstávají bez adresy, protože přesnou lokaci nelze spolehlivě doložit.
- Všechny existující vazby na akce, kapely, místa, zdroje a turné procházejí kontrolou integrity.

## Cena, plakát a logo

- **Akce:** volitelné pole `price` obsahuje ověřené cenové hladiny s měnou; pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.
