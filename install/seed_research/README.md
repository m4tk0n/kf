> **AKTUÁLNÍ POSTUP (2026-12-08):** Výzkum se vede přímo do katalogu K&F. Každý dostatečně ověřený nález se bez odkladu zapíše nebo opraví v příslušném katalogovém JSON, navazujícím indexu a čítači. Markdownový výzkumný registr je pouze doplněk. Již správně ověřené a uložené záznamy se znovu neduplikují. Starší pokyn z 5. 12. 2026 o výzkumu bez katalogových zápisů je překonán novějším výslovným pokynem uživatele.

# K&F – metodika rekurzivního koncertního výzkumu

Tento soubor je vstupním bodem pro výzkumnou práci. Závazná pravidla jsou udržována v aktuálních dokumentech pracovního úložiště; tento soubor jejich obsah neduplikuje.

## Autoritativní dokumenty

Před zahájením práce načti v tomto pořadí:

1. `data/seed-priprava/research/PRAVIDLA_ZPRACOVANI_NALEZU.md` – závazný postup pro okamžité zpracování nálezů a kontrolu zápisů.
2. `data/seed-priprava/research/artist-network/README.md` – checkpoint aktivní výzkumné větve, otevřené otázky a dosavadní výsledky.
3. `data/_example/` – aktuální příklady katalogových JSON.
4. `data/index/` a `data/counters.json` – indexy a čítače; jejich hodnoty vždy ověř proti skutečnému stromu souborů.
5. Odpovídající existující soubory v `data/band/`, `data/event/`, `data/venue/` a `data/tour/` – schéma a stav záznamů, které se mají vytvořit nebo opravit.

Některé dříve odkazované soubory `data/seed-priprava/README.md`, `RESEARCH.md` a `status.json` v aktuálním repozitáři nejsou; nepředpokládej jejich existenci. Výslovný novější pokyn uživatele má přednost před staršími instrukcemi v metodických souborech.

## Rozsah a hloubka

- Výzkum rozvíjej jako propojenou síť kapel, koncertů, festivalů, míst a zdrojů.
- Základní geografický a žánrový rozsah určuje `data/seed-priprava/RESEARCH.md`.
- Rekurzivní cesty rozvíjej do **10 hran hloubky** podle aktuálního výslovného pokynu uživatele. Hloubka není počet všech hran v síti: souběžně rozvíjej síť do šířky a eviduj všechny nové doložené vazby. Dřívější objemový cíl až 1 000 ověřených hran pro nově zkoumanou kapelu zůstává dlouhodobým cílem, pokud jej uživatel později nezmění.
- Navazuj na poslední nedokončený checkpoint. Dokončené hledání neopakuj, pokud se neobjeví nový důvod nebo zdroj.
- Průběžně ověřuj celé line-upy, návazné koncerty a identitu míst. Každou vazbu podlož konkrétním zdrojem.
- Časová výjimka pro HNF: u koncertů a souvisejících vazeb do 31. 12. 1990 lze zahrnovat také hardcore, metalové a rockové kapely, i když nemají přímou punkovou složku. Po roce 1990 zahrnuj punk, punk rock, ska-punk a další žánry pouze s doloženou punkovou vazbou; čistý metal a rock bez ní vyřazuj. Každou klasifikaci dolož zdrojem.
- Neúplné údaje označ jako neověřené; nic nedoplňuj odhadem.

## Zápis a bezpečnost

- Každý dostatečně ověřený nález ihned zapiš do správného katalogového JSON v `data/band/`, `data/event/`, `data/venue/` nebo `data/tour/`. Výzkumné Markdown nikdy nenahrazuje katalogový záznam.
- Před přidělením ID načti aktuální `data/counters.json`, relevantní indexy, existující profily a celý Git strom; čítače mohou být zastaralé. ID přiděluj nad nejvyšším skutečně použitým ID příslušného typu a čítače následně srovnej.
- V jedné konzistentní dávce vytvoř nebo aktualizuj entity, source záznamy, indexy a čítače. Po každém zápisu znovu načti soubor a ověř skutečně uložený obsah.
- Vazby vyjadřuj výhradně šestimístnými ID podle aktuálních JSON schémat. Nepřidávej pole `key` ani jeho varianty.
- Pokud záznam již existuje a je správně ověřen, přeskoč zápis a nevytvářej duplicitu. Pokud je neúplný, oprav původní soubor.
- Nejisté nebo rozporné údaje ponech jako neověřené stopy; nevyplňuj je odhadem.
- **Neprováděj produkční import, synchronizaci ani mazání produkčních dat.** Zápis katalogových JSON do tohoto repozitáře není totéž co produkční import.

