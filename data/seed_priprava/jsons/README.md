# Seed JSON data

Tento adresář je jediné umístění všech aktivních JSON souborů přípravy seed dat. Dokumentace a vzory `.json.example` sem nepatří.

Patří sem:
- záznamy kapel: `band_*.json`
- záznamy akcí: `event_*.json`
- záznamy míst: `venue_*.json`
- zdroje a důkazy: `source_*.json`
- společný soubor turné: `tour.json`
- mapovací index: `_index.json`
- stav výzkumu a kontrolní metadata: `_status.json` (ukládá se vždy až jako poslední)

Všechny cesty v `_index.json` musí odkazovat na soubory v tomto adresáři. Pořadí ukládání každé jednotky je: datové JSON soubory → `_index.json` → kontrola konzistence → `_status.json` jako úplně poslední soubor. Vzory s příponou `.json.example` zůstávají v `../example/` a nejsou aktivními daty.

Dodržuj závazná pravidla v `install/seed_research/README.md`. Každá entita musí mít úplnou sadu polí podle svého vzoru; neznámé hodnoty ponechávej jako `null`, prázdné pole nebo prázdné pole seznamu podle typu. Každý doložený údaj musí mít odpovídající zdroj.

Aktuální katalog (1. 12. 2026) obsahuje podle `_index.json` 145 kapel, 83 akcí, 24 míst, 1 turné a 103 zdrojů. Přesný obsah se vždy ověřuje načtením indexu a odpovídajících JSON souborů; historické počty v denících nejsou zdrojem aktuálního stavu.

Produkční data se neupravují a žádný import do produkce se neprovádí bez samostatného výslovného pokynu.
