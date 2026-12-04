# Automatická pipeline pro sběr koncertů

## Cíl
Zadat kapelu jednou do fronty a nechat GitHub Actions automaticky objevit její koncertní profily, projít archivy jednotlivých zdrojů, sjednotit výsledky, odstranit duplicity a odeslat záznamy do K&F API. Pipeline je opakovatelná a ukládá průběh do fronty.

## Architektura
- `claude/worker/kf_worker.py` řídí frontu, rozpočet běhu, import a stav zpracování.
- `claude/worker/collectors.py` obsahuje samostatné HTML adaptéry a vyhledávací fallback.
- `claude/worker/sources.json` určuje rozsah archivních roků a aktivní zdroje.
- Worker běží výhradně v GitHub Actions. FTP deploy složku `claude/worker/` záměrně vylučuje.
- Serverové API, DB, `bootstrap.php`, `config.php` a `.env` zůstávají společné; žádná nová tajemství nejsou potřeba.

## Zdroje a adaptéry
1. **Bandzone** – objeví profil kapely a stáhne roční archivy `?at=gig&gy=YYYY`; výchozí historie od roku 2007 do aktuálního roku.
2. **Darkzin** – načte profil kapely a parsuje sekci „Archiv událostí“.
3. **Festivaly.eu** – načte profil interpreta a zpracuje dostupné karty/řádky archivu.
4. **JSON-LD** – doplňkový adaptér pro libovolnou objevenou stránku se Schema.org Event/MusicEvent/Festival.
5. **Vyhledávání** – Google, Bing a DuckDuckGo se používají jako fallback pro objevování profilů. Pokud vyhledávač vrací 403/429, je pro daný běh vyřazen; další zdroje se zkouší dál.

Seznam domén není whitelist pro stahování. Objevené veřejné stránky lze zpracovat, pokud odpovídají podporovanému adaptéru nebo obsahují JSON-LD.

## Průběh
1. Worker počká na dostupnost nového serverového API, obnoví starší dokončené položky a seed přidá do serverové fronty. Ruční seed kapelu vždy znovu zařadí ke zpracování.
2. Worker objeví profily kapely na podporovaných zdrojích.
3. Projde všechny roční archivy v nastaveném rozsahu; limit `--max-pages` je bezpečnostní strop, výchozí 100.
4. Z každé stránky vytěží koncerty z běžného HTML i JSON-LD.
5. Záznamy se seskupí podle data, města a podobnosti názvu.
6. Zdroje se deduplikují. Dvě různé domény znamenají `verified=true`; jediný zdroj se odešle jako neověřený kandidát.
7. K&F API podle své konfigurace publikuje ověřené balíčky nebo uloží návrhy do schvalování.
8. Stav kapely se označí `done` pouze tehdy, když se podařilo stáhnout alespoň jednu zdrojovou stránku. Při neobjevení profilu nebo selhání všech stažení zůstane `todo` a další hodinový běh to zkusí znovu.

## Důležité limity
- Žádný veřejný zdroj negarantuje úplnost historie. Pipeline zvyšuje pokrytí systematickým procházením archivů, nikoliv tvrzením, že našla úplně všechny koncerty.
- Festivaly.eu může vracet blokaci nebo stránku odstranit; parser je best-effort a je potřeba jej udržovat podle skutečného HTML.
- Bandzone může změnit HTML strukturu. Pokud se změní, testy parseru a počty vytěžených akcí to mají odhalit.
- Záznam bez města a země nelze přes stávající API založit; neúplný klub se nezakládá bez adresy nebo GPS.
- Záznamy z jediné domény zůstávají neověřené a podléhají existujícím pravidlům schvalování. Automatické schvalování všech záznamů se nezapíná.

## Spuštění a kontrola
- GitHub Actions → KF worker → Run workflow; worker se také spouští po změnách samotné pipeline nebo jejího serverového API.
- Seed: `Vision Days|CZ`.
- Výchozí běh: 30 minut, nejvýše 100 kapel a 100 archivních stránek na kapelu.
- Log musí obsahovat počty objevených profilů, zdrojových stránek, stažených stránek, vytěžených akcí, sloučených akcí, importů a chyb.
- Python testy: `python -m unittest discover -s claude/worker/tests -v`.
- Workflow success znamená pouze úspěšný běh procesu. Za úspěšné dohledání považuj až neprázdný počet `events_extracted` a zkontrolované výsledky v K&F.
