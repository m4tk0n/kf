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

Při čisté instalaci se připravené záznamy vloží do tabulky `pending` soubory v `install/sql/seed/`:

- `70_seed_pending_events.sql` – 1,331 akcí
- `71_seed_pending_bands.sql` – 135 kapel
- `72_seed_pending_venues.sql` – 72 míst
- `73_seed_pending_sources.sql` – 302 zdrojů
- `74_seed_pending_tours.sql` – 18 turné

Plný původní záznam je uložen v `pending.payload`; návrhy se nevkládají do katalogových tabulek. SQL soubory se spouštějí pouze při instalaci / opětovném spuštění instalátoru, nikoli běžným FTP deployem.

## Propojení

Vazby používají stabilní textová ID: akce → místa, vystoupení → kapely, akce → turné, turné → zastávky a kapely. Neznámé vazby zůstávají prázdné nebo `null`; nevytvářejí se odhadem.

## Stav kontroly k 30. 11. 2026

- 1,331 akcí, 135 kapel, 72 míst, 18 turné a 302 zdrojů.
- Všechna ID i existující vazby procházejí kontrolou integrity.
- 1,166 akcí je bez přiřazeného místa.
- U 49 vystoupení chybí vazba na profil kapely a u 45 chybí datum vystoupení; údaje zůstávají k ruční kontrole.
- Doplněny čtyři chybějící akce z archivu NEŽFALEŠ: Brno 28. 11., Bezno 16. 10., Trutnov 19. 9. a Bučovice 31. 7. Opravena i vazba na existující akci v Praze 22. 5.
- Doplněny profily SUPERTESLA, DERATIZÉŘI, TŘI SESTRY a G.O.C.
- U nové Melodky na Střeláku je vedena samostatná fyzická lokace Pisárecká 525/7a; starší adresy se neslučují do jednoho místa.

## Cena, plakát a logo

- **Akce:** volitelné pole `price` obsahuje ověřené cenové hladiny s měnou; pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.
