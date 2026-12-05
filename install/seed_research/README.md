> **ZMĚNA REŽIMU (2026-12-05):** Výzkum nyní probíhá pouze jako mapování a ověřování vazeb. Katalogové zápisy, profily, JSON, ID, indexy, čítače a status se nepoužívají. Zachovávají se pouze metodické dokumenty. Výsledky vazeb se vedou v samostatném Markdownovém výzkumném registru, odděleně od katalogu. Při každém návratu nejprve ověř poslední pracovní krok, otevřené úkoly a neuzavřené vazby; nic neoznačuj za dokončené bez kontroly.

# K&F – metodika rekurzivního koncertního výzkumu

Tento soubor je vstupním bodem pro výzkumnou práci. Závazná pravidla jsou udržována v aktuálních dokumentech pracovního úložiště; tento soubor jejich obsah neduplikuje.

## Autoritativní dokumenty

Před zahájením práce načti v tomto pořadí:

1. `data/seed-priprava/README.md` – struktura katalogu, JSON schémata, ID, indexy, čítače, source záznamy a pravidla zápisu.
2. `data/seed-priprava/RESEARCH.md` – rozsah výzkumu, ověřování zdrojů, rekurze, deduplikace a dokončování větví.
3. `data/seed-priprava/status.json` – aktuální souhrnný stav, čítače a další krok.
4. `data/seed-priprava/research/artist-network/README.md` – checkpoint aktivní větve, její kořen, dokončené kroky, otevřené otázky a přesné pokračování.

Pokud se dokumenty dostanou do rozporu, datovou strukturu určuje `data/seed-priprava/README.md`, výzkumnou metodiku `data/seed-priprava/RESEARCH.md` a aktuální postup checkpoint v `data/seed-priprava/research/artist-network/README.md`. Výslovný novější pokyn uživatele má přednost.

## Rozsah a hloubka

- Výzkum rozvíjej jako propojenou síť kapel, koncertů, festivalů, míst a zdrojů.
- Základní geografický a žánrový rozsah určuje `data/seed-priprava/RESEARCH.md`.
- Rekurzivní cesty rozvíjej do **10 hran hloubky** podle aktuálního výslovného pokynu uživatele. Hloubka není počet všech hran v síti: souběžně rozvíjej síť do šířky a eviduj všechny nové doložené vazby. Dřívější objemový cíl až 1 000 ověřených hran pro nově zkoumanou kapelu zůstává dlouhodobým cílem, pokud jej uživatel později nezmění.
- Navazuj na poslední nedokončený checkpoint. Dokončené hledání neopakuj, pokud se neobjeví nový důvod nebo zdroj.
- Průběžně ověřuj celé line-upy, návazné koncerty a identitu míst. Každou vazbu podlož konkrétním zdrojem.
- Časová výjimka pro HNF: u koncertů a souvisejících vazeb do 31. 12. 1990 lze zahrnovat také hardcore, metalové a rockové kapely, i když nemají přímou punkovou složku. Po roce 1990 zahrnuj punk, punk rock, ska-punk a další žánry pouze s doloženou punkovou vazbou; čistý metal a rock bez ní vyřazuj. Každou klasifikaci dolož zdrojem.
- Neúplné údaje označ jako neověřené; nic nedoplňuj odhadem.

## Zápis a bezpečnost

- Všechny pracovní výsledky ukládej výhradně do `data/seed-priprava/` podle jeho aktuální README a příkladů v `json/_examples/`.
- Před přidělením ID načti aktuální `counters.json`, relevantní indexy a existující profily.
- Vazby vyjadřuj výhradně šestimístnými ID podle aktuálních JSON schémat. Nepřidávej pole `key` ani jeho varianty.
- Aktualizuj profily, source záznamy, indexy a čítače v jedné konzistentní dávce; `status.json` aktualizuj až po ověření dávky.
- Nic nemaž ani nepřepisuj jen kvůli nejistotě nebo možné duplicitě. Nejprve ověř identitu a zachovej důkazy.
- **Neprováděj produkční import, synchronizaci ani mazání produkčních dat.**

