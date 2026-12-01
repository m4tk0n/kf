# Příklady struktury seed JSON

Tyto soubory jsou pouze vzory. Přípona `.json.example` je záměrná: nejde o datové záznamy a nesmí se importovat ani načítat jako aktivní seed.

Aktuální pravidla pojmenování:
- Kapela: `band_<nazev-slug>_<iso2>.json` (např. `band_hrdinove-nove-fronty_cz.json`).
- Akce: `event_<rok>_<prefix>.json`, kde rok vychází z `date_from` a prefix jsou první dva znaky normalizovaného názvu (např. `event_2026_pu.json`). Bez známého roku `event_unknown_<prefix>.json`.
- Místo: `venue_<abecedni-skupina>.json`.
- Zdroj: `source_<abecedni-skupina>.json`.
- Turné: vždy jediný soubor `tour.json`; všechna turné jsou objekty v jednom JSON poli. Zastávky jsou samostatné eventy a `stops` obsahuje jejich stabilní `key`, nikoli kopie údajů.

Každý datový soubor obsahuje JSON pole objektů stejného typu. Ukázky níže obsahují jeden objekt. Zachovávej kompletní sadu polí daného typu i tehdy, když hodnota není známá (použij `null`, `[]` nebo prázdný řetězec podle typu pole). Nikdy nevymýšlej hodnoty ani vazby.

Všechny aktivní JSON datové soubory patří výhradně do `data/seed_priprava/jsons/`, nikoli do tohoto adresáře. Vzory `.json.example` nejsou aktivní záznamy, nejsou součástí indexu a nesmějí být importovány. `_index.json` mapuje každé stabilní ID na přesný soubor v `jsons/`; `_status.json` obsahuje pouze stav výzkumu a kontrolní metadata a také patří do `jsons/`. Ukládá se vždy až jako poslední, po uložení a ověření datových JSON souborů a `_index.json`. Produkční import je zakázán, dokud nebude samostatně schválen.

Diskografie je vždy pole `discography` přímo v profilu kapely; samostatné soubory `discography_*.json` se nevytvářejí. Každý profil používá stabilní `key`; zdroje propojují entity přes `links[]` a `entity_key`.

Přednost mají závazná pravidla v `install/seed_research/README.md`.