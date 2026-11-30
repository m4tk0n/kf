# Koncertní síť – výchozí kapely

Tato pracovní větev rozšiřuje seed K&F přes celé koncertní archivy výchozích kapel a dále přes line-upy jejich akcí.

## Výchozí kapely
- Stopif
- Davová Psychóza
- Slobodná Európa
- Inseminační stanice
- Zuby nehty

## Zapsané archivy
- `bands/davova-psychoza/events-2022.json` – 35 rokov tour 2022, včetně doložených supportů a festivalových sestav.
- `bands/davova-psychoza/events-2025.json` – vybrané doložené zastávky 2025 tour.
- `bands/slobodna-europa/events-2024.json`, `events-2025.json`, `events-2026.json` – koncertní archiv a společné koncerty s Chiki Liki Tu-a.
- `bands/inseminacnistanice/events-2022-2026.json` – dostupné festivalové záznamy; ročníky Brněnecfestu 2025 a 2026 mají kompletní oznámené line-upy.
- `bands/zuby-nehty/events-2026.json` – koncert doložený oficiálním webem.
- Stopif zůstává navázán na existující profily a zdroje v hlavním katalogu; jeho koncertní archiv je další větev k doplnění.

## Pravidla vazeb
- Každá akce obsahuje `performers_announced` a `band_ids` pro již založené profily kapel.
- Nově objevené kapely se zakládají pouze při doložené CZ/SK příslušnosti nebo při jasné vazbě na CZ/SK akci.
- Neúplný line-up se neoznačuje jako kompletní.
- Neznámá adresa místa zůstává `null`; název a město se nepovažují za potvrzenou poštovní adresu.
- Jedna kapela může být nalezena přes více kořenů; entity se deduplikují podle stabilního ID.
- Hloubka průzkumu je až 10 hran od výchozích kapel; počet záznamů v jedné vrstvě není omezen.

Všechny záznamy jsou pracovní a zůstávají ve stavu `pending`; produkční katalog ani databáze nebyly měněny.
