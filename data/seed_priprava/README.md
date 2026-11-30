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

- 1 345 akcí, 137 kapel, 130 míst, 20 turné a 386 zdrojů.
- 126 ze 130 míst má ověřenou adresu.
- V této fázi bylo propojeno 72 akcí SPS z let 2024–2025 s konkrétními místy podle koncertního archivu Darkzin; dalších 130 míst bylo doplněno do katalogu. U nových míst bez ověřené adresy zůstává adresa prázdná.
- 1 063 akcí zůstává bez přiřazeného místa; neznámé lokace se neodhadují.
- Všechny existující vazby procházejí kontrolou integrity (0 neplatných vazeb na místa a zdroje).
- Instalační SQL seed 70–74 je nutné po změnách znovu vygenerovat z JSON; do té doby neodpovídá aktuálním podkladům.

## Turné

- PUNKROCK ON THE ROAD – TOUR 2026: 12 zastávek, 14. 2.–17. 4., čtyři kapely.
- Ať je na co vzpomínat tour 2026: sedm zastávek VISION DAYS, 27. 11.–19. 12.
- Punkrock X-MAS 2026: dvě zastávky, 11.–12. 12.
- Ostatní turné zůstávají samostatnými nadřazenými záznamy.

## Cena, plakát a logo

- **Akce:** volitelné pole `price` obsahuje ověřené cenové hladiny s měnou; pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.
