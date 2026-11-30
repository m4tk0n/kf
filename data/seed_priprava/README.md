# Propojený seed K&F

Katalogové návrhy akcí, kapel, míst a turné jsou ve stavu `pending`; nejsou publikované. U zdrojů pole `status` vyjadřuje ověření zdroje.

## Soubory

- `events.json` – akce, jejich vystoupení, vazby na místa, kapely a turné
- `bands.json` – kapely včetně zpětných vazeb na akce a turné
- `venues.json` – místa včetně zpětných vazeb na akce
- `tours.json` – turné a vazby na zastávky a kapely
- `sources.json` – zdroje, na které odkazují ostatní záznamy
- `status.json` – rozsah sběru, počty a výsledek kontroly integrity

## SQL seed do databázové fronty

Při čisté instalaci se připravené záznamy vloží do tabulky `pending` soubory v `install/sql/seed/`:

- `70_seed_pending_events.sql` – 1,327 akcí (typ pending 1)
- `71_seed_pending_bands.sql` – 131 kapel (typ pending 2)
- `72_seed_pending_venues.sql` – 69 míst (typ pending 3)
- `73_seed_pending_sources.sql` – 291 zdrojů (typ pending 6)
- `74_seed_pending_tours.sql` – 18 turné (typ pending 7)

Plný původní záznam je uložen v `pending.payload`; návrhy se nevkládají do katalogových tabulek. SQL soubory se spouštějí pouze při instalaci / opětovném spuštění instalátoru, nikoli běžným FTP deployem.

## Propojení

Vazby používají stabilní textová ID, nikoli pořadí záznamů: akce → místa, vystoupení → kapely, akce → turné, turné → zastávky a kapely. Neznámé vazby zůstávají prázdné nebo `null`; nevytvářejí se odhadem.

## Stav kontroly k 30. 11. 2026

- 1,327 akcí, 131 kapel, 69 míst, 18 turné a 291 zdrojů.
- Všechna ID i existující vazby procházejí kontrolou integrity.
- 1,165 akcí je bez přiřazeného místa.
- U 49 vystoupení chybí vazba na profil kapely a u 45 chybí datum vystoupení; údaje zůstávají k ruční kontrole.
- Doplněny další dvě zastávky Ať je na co vzpomínat tour 2026: 27. 11. Rakovník a 28. 11. Karlovy Vary. Turné nyní obsahuje sedm doložených zastávek. Košice 5. 12. s Volantem je samostatná akce.
- Doplněn profil ADHD Helmut a místa Dům osvěty Rakovník a Klub Máčko Karlovy Vary.
- Všechny záznamy v JSON a instalačních SQL jsou pending.

## Cena, plakát a logo

- **Akce:** volitelné pole `price` má tvar `{"currency":"CZK","tiers":[{"amount":300,"note":"předprodej"},{"amount":350,"note":"na místě"}]}`. Pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.
