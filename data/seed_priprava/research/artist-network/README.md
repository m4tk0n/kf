# Koncertní síť – výchozí kapely

Tato pracovní větev rozšiřuje seed K&F přes koncertní archivy výchozích kapel a dále přes line-upy jejich akcí. Všechny nové návrhy zůstávají `pending`; produkční katalog ani databáze nebyly měněny.

## Výchozí kapely
- Stopif
- Davová Psychóza
- Slobodná Európa
- Inseminační stanice
- Zuby nehty

## Zapsané koncertní archivy
- `bands/stopif/events-2021-2026.json` – 7 akcí z let 2021–2026 včetně festivalů, klubových koncertů a společných line-upů.
- `bands/davova-psychoza/events-2022.json` – 20 záznamů 35 rokov tour 2022, včetně doložených supportů a festivalových sestav.
- `bands/davova-psychoza/events-2025.json` – 24 záznamů: 23 zastávek 2025 tour a společná akce Marcel & Davová Psychóza na Subzero.
- `bands/slobodna-europa/events-2020.json` – koncertní záznam 2020.
- `bands/slobodna-europa/events-2022.json` – 10 koncertních uzlů z jarního a prosincového Kristove roky Tour 2022; neúplně ověřené venue zůstávají bez katalogové vazby.
- `bands/slobodna-europa/events-2023.json` – Grape, Topfest a Majestic Music Club 2023.
- `bands/slobodna-europa/events-2024.json` – 10 koncertních a festivalových záznamů.
- `bands/slobodna-europa/events-2025.json` – 5 koncertních a festivalových záznamů.
- `bands/slobodna-europa/events-2026.json` – 9 záznamů včetně společných koncertů s Chiki Liki Tu-a.
- `bands/inseminacnistanice/events-2022-2026.json` – 10 dostupných festivalových záznamů; ročníky Brněnecfestu 2025 a 2026 mají kompletní oznámené line-upy.
- `bands/zuby-nehty/events-2025.json` – společná akce na Subzero s Chorobopop, Lidské zdroje a Marcel & Davová Psychóza.
- `bands/zuby-nehty/events-2026.json` – koncert KC Kaštan Praha.
- `bands/fajront/events-2025-2026.json` – 13 koncertů Fajrontu a 50 vazeb na účinkující.
- `bands/fajront/events-2023-2024.json` – 17 koncertů a 64 vazeb na účinkující.
- `bands/fajront/events-2020-2022.json` – 17 koncertů a 70 vazeb na účinkující.
- `bands/dasa-fon-flasa/events-2020.json` – 14 vybraných akcí z archivu 2020 (celkem 42 evidovaných akcí v tomto roce; další záznamy se doplní).
- `bands/pivnica/events-2026.json` – společný koncert Pivnica, Fajront a Sicherhatesystem.

## Vazby
- Každá akce obsahuje `performers_announced`, `band_ids` a `venue_id`.
- Všechny dosud zapsané akce mají vazbu na katalogové ID místa.
- Nově objevené kapely jsou doplněny do `bands.json`; jejich koncertní vazby jsou v poli `band_ids`.
- Nově objevená místa jsou doplněna do `venues.json`; přesné adresy se nevyplňují bez samostatného ověření.
- U neúplných sestav se používá `named_co_performers_only`; kompletní sestava se označuje pouze tam, kde ji zdroj skutečně uvádí.
- Jedna kapela může být nalezena přes více kořenů; entity se deduplikují podle stabilního ID.
- Hloubka průzkumu je až 10 hran od výchozích kapel; počet záznamů v jedné vrstvě není omezen.

## Průběžný stav k 30. 11. 2026
- 154 záznamů akcí napříč kapelními archivy, 153 unikátních ID akcí (Subzero je záměrně sdílená akce v archivech Davové Psychózy a Zuby nehty).
- 91 nově doplněných profilů kapel v centrálním katalogu.
- 70 nových míst doplněných do centrálního katalogu.
- 22 nových zdrojů doplněných do `sources.json`.
- Centrální katalog po této vlně: 662 kapel, 667 míst a 695 zdrojů.
- Další archivní ročníky a další úrovně kapelních vazeb zůstávají k průzkumu.

## Pravidla dalšího průzkumu
1. Projít celý dostupný koncertní archiv každé výchozí kapely.
2. Z každé akce převzít všechny doložené účinkující a místo.
3. Přes každou nově nalezenou CZ/SK kapelu pokračovat do jejího koncertního archivu.
4. Evidovat společné koncerty, festivalové line-upy, split nahrávky a personální vazby jako odlišné typy vztahů.
5. Nepovažovat podobný žánr ani pouhou zmínku za doloženou vazbu.


## Pokračování výzkumu – Dáša Fon Fľaša 2020 (30. 11. 2026)
- Navázáno na nedokončený archivní rok 2020, ve kterém Bandzone uvádí 42 koncertních záznamů; původní výběr obsahoval 14 akcí.
- Jednotlivě otevřeno a zkontrolováno prvních 10 položek archivu (2.–23. 1. 2020). Výsledek je uložen v `bands/dasa-fon-flasa/audit-2020-first10.json`.
- Zkontrolované kandidáty zatím nepřičítat k počtu seed akcí: nejprve je nutné porovnat jejich identitu s existujícími 14 záznamy. Stav auditu je `dedup_required`.
- V line-upech se nově objevují kandidáti Zatmenie Mysle, Punkreas, Ctib a Johnny Násilník. U Johnny Násilník je nutné samostatně ověřit identitu; Bandzone uvádí, že kapela nemá profil.
- Záznamy z Koperu, Postojny, Rijeky, Puly a Novi Marofu jsou zahraniční koncerty slovenské prioritní kapely, proto zůstávají v rozsahu. U TBA v Koperu se nesmí vytvářet konkrétní venue.
- Další pokračování: otevřít položky archivu od 24. 1. 2020, ověřit jejich detaily, deduplikovat proti stávajícím akcím a následně rozšířit koncertní historii nových prioritních CZ/SK kapel. Hloubka celé sítě zůstává maximálně 10 hran od výchozích kapel.


## Pokračování výzkumu – Slobodná Európa 2022 (30. 11. 2026)
- Doplněna samostatná větev `bands/slobodna-europa/events-2022.json` s 10 koncertními uzly z jarního a prosincového Kristove roky Tour 2022.
- Jarní část: Zvolen 1. 4., Košice 2. 4., Vrútky 22. 4., Nitra 23. 4., Brno 28. 4., Praha 29. 4., Trenčín 7. 5. a Bratislava 13. 5. 2022.
- Prosincová část: Piešťany 2. 12. a Trnava 3. 12. 2022. U trnavského koncertu oficiální detail místa potvrzuje také čas 20:00 a sál Malý Berlín – Hlavná sála.
- Zaznamenáni výslovně uvedení hosté: Catastrofy (Brno, Praha) a Bez ladu a skladu (Bratislava). Neúplné sestavy nebyly domýšleny.
- Bratislavský koncert byl přesunut z původně avizovaného 6. 5. na 13. 5.; do sítě je vložen pouze platný aktualizovaný termín.
- Doplněny 3 zdroje do `sources.json` a 10 event vazeb do profilu `slobodna-europa` v `bands.json`.
- Některá místa (Dom kultúry ŽSR, Frankie Rock Club, Piano Club a Žiwell) zatím nemají bezpečně potvrzené katalogové ID; vazby zůstávají prázdné a čekají na ověření. Nejsou vytvářeny odhadem.
- Stav nových záznamů zůstává `pending`; část termínů je doložena oznámením turné, nikoli samostatným potvrzením skutečného odehrání.
- Další úloha: dohledat detailní potvrzení zbývajících zastávek, ověřit čtyři nepropojená místa a rozšířit line-upy tam, kde existují další doložené účinkující.
