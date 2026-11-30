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

- 1 345 akcí, 137 kapel, 85 míst, 20 turné a 340 zdrojů.
- PUNKROCK ON THE ROAD – TOUR 2026 je samostatný nadřazený záznam s 12 zastávkami od 14. 2. do 17. 4. 2026 a čtyřmi propojenými kapelami.
- Punkrock X-MAS 2026 je nadřazený záznam se dvěma zastávkami: Jablonec nad Nisou a Praha.
- Ať je na co vzpomínat tour 2026 propojuje sedm doložených zastávek VISION DAYS od 27. 11. do 19. 12.
- Festivalové dny s vystoupením v jiném dni používají datum setu v `performances[].date`.
- Všechny záznamy zůstávají ve schvalovací frontě.

## Cena, plakát a logo

- **Akce:** volitelné pole `price` obsahuje ověřené cenové hladiny s měnou; pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.


## Poslední doplnění míst – 30. 11. 2026

- KC Falcon, Klatovy: doplněno k SPS 14. 11. 2025; oficiální adresa a telefon.
- Cart & Horses, London: doplněno ke dvěma koncertům SPS 31. 10. a 1. 11. 2025; oficiální adresa a telefon.
- Po těchto změnách je nutné znovu vygenerovat instalační SQL seed soubory 70–74 z JSON.
