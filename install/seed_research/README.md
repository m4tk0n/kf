# Výzkumný seed 2026 – pravidla a rozsah

## Priorita

Primárně se vyhledávají české a slovenské kapely žánrů punk, punk rock, ska punk, hardcore punk, melodic hardcore punk a blízkých odnoží. V ČR a SR se rozsah rozšiřuje také o rock, metal a příbuzné podžánry. V zahraničí se nová místa a koncertní historie vyhledávají pouze u českých a slovenských punkových kapel a příbuzných žánrů; již dříve nalezená zahraniční místa z metalové větve zůstávají zachována. Zdrojem jsou především oficiální koncertní kalendáře kapel, pořadatelé, kluby, festivaly a ověřitelné předprodeje.

## Pravidla pro akce

- Do `events_2026.jsonl` patří koncert nebo festival, pokud je v programu alespoň jedna česká či slovenská punková kapela z prioritního seznamu.
- U festivalu se ukládá celý dohledaný program, tedy i účinkující jiných žánrů.
- Samostatné koncerty kapel jiných žánrů bez punkové kapely se do event seedu nezařazují.
- Kapely jiných žánrů, které se objeví v programech, se přesto ukládají do `bands_2026.jsonl` jako samostatné entity. Jejich koncertní historie se samostatně nerozšiřuje.
- Zahraniční punkové kapely lze evidovat jako účinkující festivalu/akce, ale jejich samostatné koncertní historie se nerozšiřují. Zahraniční koncerty českých a slovenských punkových kapel se naopak evidují včetně míst konání.
- Více koncertů stejné kapely v jeden den na různých místech se ponechává jako samostatné akce. Časová kolize není důvod k vyřazení.
- Turné má nadřazený záznam typu `tour`; každá zastávka je samostatný event.
- Opakované festivalové ročníky jsou samostatné akce. Stejný název sám o sobě neznamená turné.
- Plánované účinkující se zapisují podle zveřejněného programu. Bez důkazu se netvrdí, že skutečně vystoupili.
- Přesunuté a zrušené akce se zachovávají se správným stavem a původním datem.

## Soubory

- `events_2026.jsonl` – akce, zastávky turné, účinkující, stavy a zdroje.
- `bands_2026.jsonl` – samostatný registr všech kapel z dohledaných programů.
- `venues_2026.jsonl` – samostatný registr míst konání; adresy a identity prostor se doplňují po ověření. Prioritní CZ/SK punkové kapely mají `classification=priority_cz_sk_punk`; ostatní kapely zůstávají evidované jako účinkující s neověřeným žánrem, dokud není ověřen.

## Stav výzkumu

Toto je průběžný výzkumný/staging seed, nikoli hotový SQL import do produkční databáze. Každý záznam nese zdroje a úroveň ověření. Po dokončení výzkumu bude nutné data deduplikovat proti skutečnému databázovému schématu a převést do finálních seed SQL.

## Aktuální počty záznamů (29. 11. 2026)

- Akce a festivaly / záznamy: 544
- Kapely: 491
- Místa konání: 318 (291 CZ, 17 SK, 5 PL, 3 DE, 1 GB, 1 FR)

Počty jsou průběžné a mění se s pokračujícím výzkumem. Záznamy míst mají zatím často pouze lokalitu a název převzatý z programu; přesná adresa a identita prostoru nejsou automaticky považovány za ověřené.


## Zahraniční místa ověřená v aktuální etapě

- Polsko: Druid (Ruda Śląska), 2 Koła (Varšava), PDS Punkteon (Pobiedna), Ultra Chaos Piknik (Żelebsko), MOK (Czerwionka-Leszczyny).
- Německo: L'86 (Finsterwalde), Underground Club (Eggenthal), Wunstock Festival (Wunsiedel).
- Velká Británie: The Rock Bottom (Falkirk).
- Francie: Cap Découverte (Le Garric).

U části míst je zatím doložen název a účinkování kapely, ale nikoli přesná adresa nebo přesná identita festivalového areálu. Takové záznamy zůstávají označené odpovídající úrovní ověření a nejsou vydávány za plně ověřené provozovny.
