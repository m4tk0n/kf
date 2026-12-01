# K&F – aktuální stav rekurzivního výzkumu

> **Jediný autoritativní checkpoint.** Při každém pokračování výzkumu nejprve načti tento soubor. Starší stavové záznamy v jiných dokumentech nejsou zdrojem aktuálního stavu.

## Základní údaje

- **Aktualizováno:** 1. 12. 2026
- **Aktivní větev:** Hrdinové nové fronty (HNF)
- **Klíč kořene:** `band-hrdinove-nove-fronty-cz`
- **Aktuální úkol:** HNF – Rockfest 87 → F.P.B. → Punkový parník 1985
- **Požadovaná maximální hloubka:** 3 hrany
- **Pravidlo nových kapel:** ihned založit úplný profil včetně všech známých údajů a vazeb; chybějící údaje evidovat a průběžně doplňovat
- **Stav větve:** kontrola úplnosti katalogových zápisů před pokračováním

## Kde navázat

Tříhranná výzkumná cesta byla dříve označena jako zpracovaná. Není však potvrzeno, že všechny její výsledky byly úplně zapsány do katalogu. Než se začne další větev, ověř u HNF propojení na Rockfest 87, F.P.B. a Punkový parník 1985.

**Nejbližší konkrétní krok:** porovnat doložené hrany této větve s existujícími profily kapel, akcí a míst, jejich vztahy, zdrojovými profily a indexy. Doplnit pouze chybějící ověřené údaje. Již hotové rešerše neopakovat.

## Další kořeny ve frontě

Po dokončení kontroly aktivní větve pokračovat v tomto pořadí:

1. Bon Pari — `band-bon-pari-cz`
2. Soukromey pozemek — `band-soukromey-pozemek-cz`
3. IQ:60 — `band-iq-60-cz`

## Závazná pravidla výzkumu

1. **Hloubka:** od každé právě zkoumané výchozí kapely prozkoumej nejvýše 3 hrany. Hloubka se počítá po jednotlivých doložených vazbách; nově nalezená kapela se může stát samostatným kořenem vlastní větve s vlastním limitem 3 hran.
2. **Vazby:** průběžně dohledávej, ověřuj a zapisuj všechny relevantní doložené vazby mezi kapelami, koncerty, festivaly, pořadateli a místy. Záznam entity bez příslušných vazeb nestačí.
3. **Úplný profil kapely ihned:** každá nově nalezená kapela musí být ihned založena jako úplný profil podle předepsaného datového schématu. Vyplň všechny údaje, které lze v daném okamžiku doložit, a připoj všechny známé vazby a zdroje. Nezakládej pouze minimální ani provizorní profily.
4. **Průběžné doplňování:** pokud některé informace nejsou při prvním průchodu dohledatelné, nevymýšlej je. Ponech je prázdné nebo jako `null` podle schématu, eviduj je jako otevřené body a aktivně je doplňuj při dalších průchodech.
5. **Průběžný zápis:** nové kapely, místa, akce, zdroje a jejich vzájemné vazby zapisuj rovnou do seed struktury a příslušných indexů.

- Zahrnutí: Česká republika a Slovensko (CZ/SK).
- Přednostně ověřovat existující záznamy a doplňovat je; nezakládat duplicity.
- Produkční import: **zakázán**.
- Změny produkčních dat: **zakázány**.

## Umístění dat a indexů

Všechny cesty jsou relativní ke kořeni repozitáře:

- **Seed JSON:** `data/seed_priprava/jsons/`
- **Společný index:** `data/seed_priprava/jsons/_index.json`
- **Centrální index kapel:** `data/seed_priprava/jsons/_index_band.json`
- **Centrální index míst:** `data/seed_priprava/jsons/_index_venue.json`
- **Centrální indexy akcí:** `data/seed_priprava/jsons/_index_event_YYYY.json`
- **Čítače ID:** `data/seed_priprava/jsons/_counters.json`
- **Stav katalogu:** `data/seed_priprava/jsons/_status.json`
- **Profily zdrojů:** `data/seed_priprava/jsons/source/`

Tento checkpoint je řídicí dokument, nikoli důkazní zdroj. Nezapisuje se do mapy `sources` v `_index.json`.

## Kontrolní upozornění

- Po dřívějším mazání profilů mohou typové indexy obsahovat odkazy na neexistující soubory. Před dalším zápisem zkontroluj integritu indexů vůči profilům. Bez auditu nic automaticky nemaž ani nepřepisuj.
- Čítače ID mohou být vyšší než počet aktuálních profilů, protože zachovávají historicky přidělené řady. Nikdy je nesnižuj podle počtu souborů.
- Před přidělením nového ID vždy načti odpovídající hodnotu z `_counters.json`. Čítač aktualizuj ve stejné změnové dávce jako profil a oba příslušné indexy.
- Po každém zápisu ověř jedinečnost ID, návaznost čítače a obousměrnou integritu indexů.

## Postup při každém pokračování

1. Načti tento soubor a pokračuj od uvedeného konkrétního kroku.
2. Načti závaznou metodiku `install/seed_research/README.md`.
3. `data/seed_priprava/research/artist-network/README.md` používej pouze jako podpůrný archiv detailních rešerší; jeho starší stavové hlavičky nejsou autoritativní.
4. Před každým zápisem načti společný index, příslušný typový index, `_counters.json` a relevantní profily.
5. Každý nový důkazní zdroj ulož jako samostatný profil do `jsons/source/`, zaregistruj jej v mapě `sources` v `_index.json` a připoj jej k entitám, které dokládá.
6. Nové entity a vztahy zapisuj průběžně. Po každé dokončené výzkumné jednotce aktualizuj tento checkpoint: stav větve, hotové kroky, otevřené otázky a následující konkrétní krok.
7. Dodržuj maximálně 3 hrany a neprováděj žádný import ani změny v produkci.

## Historie checkpointu

- Předchozí Markdown deník `data/seed_priprava/docs/research-progress.md` byl nahrazen tímto souborem a odstraněn.
- Poslední potvrzený výchozí commit před zavedením tohoto checkpointu: `ad428eed42d0f8e728863c22f087fdc0a20e347d`.
