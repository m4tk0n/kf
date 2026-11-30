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

Při čisté instalaci se připravené záznamy vloží do tabulky `pending` těmito soubory v `install/sql/seed/`:

- `70_seed_pending_events.sql` – 1,325 akcí (typ pending 1)
- `71_seed_pending_bands.sql` – 130 kapel (typ pending 2)
- `72_seed_pending_venues.sql` – 67 míst (typ pending 3)
- `73_seed_pending_sources.sql` – 286 zdrojů (typ pending 6)
- `74_seed_pending_tours.sql` – 18 turné (typ pending 7)

Plný původní záznam je uložen v `pending.payload`; při prvním otevření návrhu se z něj vytvoří pracovní JSON v `data/pending/`. SQL soubory vkládají návrhy jako pending pod systémovým účtem AI. Nepublikují je do katalogových tabulek. SQL soubory se spouštějí pouze při instalaci / opětovném spuštění instalátoru, nikoli běžným FTP nahráním.

## Propojení

Vazby používají stabilní textová ID, nikoli pořadí záznamů:

- akce: `venue_id`, `performances[].band_id`, `tour_ids`, `source_ids`
- kapely: `event_ids`, `tour_ids`, `sources`
- místa: `event_ids`, `source_ids`
- turné: `event_ids`, `band_ids`, `source_ids`

Neznámé vazby zůstávají prázdné nebo `null`; nevytvářejí se odhadem.

## Stav kontroly k 30. 11. 2026

- 1,325 akcí, 130 kapel, 67 míst, 18 turné a 286 zdrojů.
- Všechna ID akcí, kapel, míst, zdrojů a zastávek turné jsou jedinečná; všechny existující vazby procházejí kontrolou integrity.
- 1,165 akcí je bez přiřazeného místa.
- U 49 vystoupení chybí vazba na profil kapely a u 45 chybí datum vystoupení; údaje zůstávají k ruční kontrole.
- Doplněno šest koncertů VISION DAYS v prosinci 2026 včetně doložených cen, začátků, účinkujících a míst. Pět zastávek je propojeno do doloženého turné `Ať je na co vzpomínat tour 2026`; Košice 5. 12. je samostatná akce.
- Instalační SQL soubory 70–74 byly znovu vygenerovány přímo z aktuálních JSON souborů a mají shodné počty.

## Důležité

`status: "pending"` označuje stav katalogového návrhu v přípravném balíčku. SQL seed vytváří skutečné řádky v databázové frontě a ukládá celý původní JSON záznam do `pending.payload`. SQL soubory se vykonávají při instalaci, nikoli při běžném FTP deployi.

## Cena, plakát a logo

- **Akce:** volitelné pole `price` má tvar `{"currency":"CZK","tiers":[{"amount":300,"note":"předprodej"},{"amount":350,"note":"na místě"}]}`. Každá doložená cenová hladina je samostatná položka; `note` může být `null`. U zdarma lze použít částku 0 s poznámkou `zdarma`. Pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce; neukládat běžnou fotografii nebo výchozí obrázek stránky.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.
