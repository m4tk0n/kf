> **AKTUÁLNÍ REŽIM (uživatelský pokyn 2026-12-05): VÝZKUM POUZE VAZEB.** Katalogové entity, profily kapel, koncertů, festivalů, míst a turné se nyní nevytvářejí. Nevytvářejí se ani JSON záznamy, ID, čítače, katalogové indexy ani status katalogu. Zjištění se zapisují výhradně jako výzkumné poznámky/vazby v Markdownu, s přesnými zdroji, mírou jistoty a otevřenými úkoly. Historické metodické části níže zůstávají referencí, ale jakýkoli pokyn k vytváření entit či katalogovým zápisům je do odvolání pozastaven.

# Seed preparation data

This directory contains the staging catalogue for K&F seed research. It is not production data.

## Layout

- `counters.json`: last allocated numeric ID for each entity type (`band`, `venue`, `event`, `tour`). IDs are stored as six-character strings in records.
- `status.json`: current aggregate progress and the next research action. Update it last after a batch is verified.
- `json/band/{country}/{initial}/`: band profiles.
- `json/venue/{country}/`: venue profiles.
- `json/event/{country}/{year}/{month}/`: event and festival records.
- `json/tour/`: tour records.
- `json/source/`: preserved legacy research dossiers from the previous catalogue. Do not create new entity source files here; new entity sources belong directly in each entity record's `sources` array. Keep legacy dossiers intact until their evidence and identity links are reconciled.
- `json/index/`: lookup indexes for bands, venues, events and tours; `indexf.json` is the separate research register of historical fanzines and samizdat periodicals.
- `json/_examples/`: schema examples.
- `research/`: research checkpoints and branch notes.

## Record conventions

- Every entity has `type`, a six-digit string `id`, and `identity_id` where supported by the schema.
- Allocate new IDs only after reading `counters.json`; check indexes and the target path before writing. Never reuse an allocated or retired ID.
- Band profiles use the existing profile shape: `name`, `short_name`, `full_name`, `aliases`, `country`, `city`, activity dates/status, `genres`, `description`, `discography`, public contact/link fields and `sources`. Do not add a `members` field; historical members and line-up changes belong in `description.text`.
- Venue profiles use the existing venue shape and keep only verified address/contact/location details. Do not infer an exact venue from a town or an ambiguous historical description.
- Event records use `title`, `date`, `start_date`, `end_date`, country/city, `venue_id`, `venue_name`, `tour_id`, `event_type`, `status`, time/price/contact fields, `lineup`, `lineup_note` and `sources`. The event title and filename must not contain a city merely to duplicate the `city` field.
- Event filenames follow the known date precision: `YYYY-MM-DD_{id}_{slug}.json`, `YYYY-MM-xx_{id}_{slug}.json`, or `YYYY-xx-xx_{id}_{slug}.json`. Do not put city in the title or filename unless it is part of the actual event name.
- Index entries point to paths relative to `json/`. Update the relevant index whenever a record is added or its path changes.
- Every factual profile/event claim must be traceable to one or more source entries stored directly in that entity's `sources` array. Include the source URL or archival reference and a concise note stating exactly what it supports. Never rely on a separate source file as the only evidence attached to a new entity.
- Use `null` or an explicit uncertainty note for unknown values. Never manufacture dates, venues, billing order, membership or genre.
- Historical band rule (user instruction): record every identifiable band encountered in relevant research sources for activity through 31 December 1990, regardless of genre and even when no direct Czech/Slovak event edge has yet been established. Preserve its documented genre and history; do not invent event or performer links. Keep venue/event creation evidence-based. For post-1990 discoveries, retain the existing graph-boundary rules.

## Multi-file write safety and recovery

A catalogue operation that creates or changes an entity is a transaction spanning the entity JSON, its index, the type counter and (for batches) the final status/checkpoint. GitHub commits these files separately, so a process interruption can leave a partially written transaction. Never assume that a successful individual file write means the entity is complete.

Use `research/artist-network/WRITE-STATE.json` as the single write-ahead journal:

1. Before changing any catalogue file, write a `prepared` transaction to `WRITE-STATE.json`. Include a unique transaction key, timestamp, operation, entity type, reserved ID(s), exact target entity path(s), index path(s), counter path, expected links and a checklist of pending writes/validations. For edits, also record the existing IDs and paths.
2. Reserve the ID in `counters.json` before writing the entity. The journal is the recovery authority if interruption occurs between these two writes. Never assign a reserved ID to another entity.
3. Write the entity JSON, then its index entry. Do not write `status.json` or mark the transaction complete yet.
4. Re-read every changed file from GitHub and validate: JSON parses; entity type and ID match filename; ID is unique within its type; index contains the path exactly once; every referenced entity exists and has the expected type; every source is present; no dangling or duplicate links exist.
5. Re-read `counters.json` and confirm it is at least the reserved ID and no lower than any ID found in the repository. Only after all checks pass, update `status.json` and the active checkpoint.
6. Finally update `WRITE-STATE.json` to `committed`, recording the verified file paths, IDs, commit SHAs and validation results. A transaction is complete only in this state.

Recovery after interruption:
- On every return, read `WRITE-STATE.json` before allocating IDs or editing catalogue data.
- If state is `prepared` or `recovering`, stop all new research writes. Inspect the exact files and counters named in the journal, determine which steps succeeded, and finish or repair that same transaction. Do not blindly repeat a create operation.
- If an ID was reserved but the entity was never written, keep the ID reserved; either complete the same transaction or explicitly retire the ID in the journal. Never roll the counter backward or reuse the ID.
- If an entity exists but its index/counter/links are incomplete, repair those exact parts before any new allocation.
- If the journal and repository disagree, record the discrepancy and repair in `REPAIR-LOG.md`; do not guess which value is correct.
- A transaction may be marked `committed` only after a fresh read-back of all affected files. A failed or interrupted validation must remain visibly pending.

For operations affecting multiple entities, reserve all IDs and list every expected file/link in one transaction before the first entity write. Prefer small transactions; do not combine unrelated research branches. The rolling five-step WORK-LOG remains the activity trace, while WRITE-STATE is the live recovery journal and REPAIR-LOG is the permanent history.

## Safe workflow

1. Read the seed-research instructions, `RESEARCH.md`, the active checkpoint, `counters.json`, `status.json`, and relevant indexes.
2. Check for an existing identity before allocating an ID.
3. Research and record a source-backed profile/event/venue. Store its citations directly in the entity's `sources` array, then update the relevant indexes.
4. Validate IDs, paths, links, date precision and duplicate identity.
5. Update counters after successful writes; update `status.json` last.
6. Keep all work in this directory. Never import, sync, delete or alter production data as part of research.


## Československý underground jako samostatná historická výzkumná větev

- Československý underground / druhá kultura je hlavní historický zdroj vedle punkové a alternativní scény. Zkoumat jej v širším kulturním a koncertním kontextu, nikoli jen jako žánrovou kategorii.
- Pro období do 31. 12. 1990 ukládat všechny identifikovatelné hudební kapely a projekty nalezené v relevantních pramenech bez ohledu na žánr a bez požadavku na přímou punkovou vazbu. Platí také předchozí pravidlo historického katalogu kapel.
- Sledovat festivaly druhé kultury, soukromé a neveřejné koncerty, svatby a jiné zástupné příležitosti, venkovské usedlosti, hospody, ateliéry, kluby a kulturní prostory; vedle účinkujících také pořadatele, organizátory, dokumentátory, samizdat a represivní zásahy. Osoby a nekapelní aktéry zaznamenávat v popisech, line-upech a zdrojích; nevytvářet z nich kapely.
- První pracovní časová osa: kořeny 1968–1972; vznik a koncerty DG 307 a okruhu PPU 1973–1975; Rudolfov a Postupice 1974; Bojanovice 1976; Hrádeček 1977; Nová Víska 1979; další soukromé koncerty a festivaly do roku 1989. Dále navázat alternativní scénou, Jazzovou sekcí, samizdatem a punkovou scénou, ale neslévat různé proudy do jedné identity.
- U každé akce rozlišovat plánované, skutečně vystupující, zakázané/zrušené a pouze zmíněné účastníky. Represivní zásah není důkazem, že ohlášená kapela vystoupila. Neznámá místa venkovských akcí neodvozovat z bydliště pořadatele.
- Preferovat dobové plakáty, letáky, samizdat, Vokno, záznamy a svědectví účastníků; doplňovat archivní dokumenty StB/SNB, soudní spisy, akademické práce a institucionální hudební archivy. Zaznamenávat rozdíly mezi svědectvími a pozdějšími rekonstrukcemi.
- Základní orientační zdroje: ČT Bigbít – Underground I/II a profily kapel (https://www.ceskatelevize.cz/specialy/bigbit/); Český archivní výzkum k undergroundu (https://usd.cas.cz/wp-content/uploads/CS_dejiny_web_komplet.pdf); ÚSTR – dokumenty a studie (https://www.ustrcr.cz/); historie PPU (https://plastic-people.cz/historie-skupiny/1971-1975/). Tyto přehledy slouží jako rozcestník, nikoli jako náhrada primárního ověření každé akce.

## ID allocation and collision checks

The staging database is being rebuilt from scratch. Apply these rules to every new catalogue record:

- Each entity type has its own independent ID sequence starting at `000001`: bands, events, venues and tours.
- Numeric IDs may be equal across different entity types (for example, band `000001` and event `000001`). They must never collide within the same entity type.
- Before creating a band, event or venue, always perform a collision check against the current records and indexes of that entity type. Check exact names, aliases, alternate spellings and known identity/history information. Resolve whether a match is the same entity before creating anything.
- Read the relevant type-specific counter and inspect existing/retired IDs before allocating an ID. Never reuse an ID that has already been allocated, including IDs belonging to deleted records.
- After a successful write, update only that entity type's counter. Keep all work in staging; do not import these records into production as part of research.

## Band research and event chronology

- Research each band from the beginning of its history: establish its formation, development, lineup/history, releases and relevant scene connections from the earliest verifiable period.
- Record the band's events chronologically from the beginning of the band's existence, not merely from the currently researched period. Include concerts, festivals and other verifiable performances, with dates and venues at the precision supported by sources.
- Continue this historical coverage through the band's documented activity unless the user explicitly sets a different starting point, end point, period or scope.
- Do not infer that a band performed at an event from an announcement, planned billing or retrospective mention alone. Distinguish confirmed performances from planned, cancelled, prohibited or uncertain appearances.
- Keep every event and relationship source-backed; record uncertainty explicitly rather than filling gaps with assumptions.

## Sources and entity numbering

- Store all sources for a new or updated band, event, venue or tour directly in that entity JSON file's `sources` array.
- Each source entry must identify the exact URL, archival reference or publication and explain which claims it supports. Keep original spellings, issue/page references, archive signatures and uncertainty notes where available.
- When a single source supports several entities, cite it separately in each relevant entity file. This keeps every entity independently auditable and avoids shared or detached source records.
- Do not create new per-entity files under `json/source/`. That directory contains legacy research dossiers from the former catalogue and is preserved as archival material only.
- Legacy dossiers may contain retired IDs and old associations. Never treat those IDs as current links. Reconcile their claims against the rebuilt catalogue before transferring any information; do not delete or rewrite the archive merely because an entity is recreated.
- The six-digit ID in an entity filename and its content must match the current record. Source citations do not receive independent entity IDs.


## Výzkumný pracovní deník – posledních pět kroků

- V `research/artist-network/WORK-LOG.md` udržuj průběžný deník posledních **5 jednotlivých pracovních kroků**. Nejde o pět výzkumných větví ani pět commitů, ale o pět konkrétních akcí, aby šlo zpětně určit, kde vznikla chyba.
- Každý krok musí obsahovat pořadové číslo, datum/čas (časové pásmo Europe/Prague), stručný záměr, přesné soubory/ID/URL nebo archivní signatury, co bylo skutečně provedeno, výsledek a stav ověření.
- Rozlišuj **plán**, **provedenou akci**, **zjištění** a **ověřený výsledek**. Nezapisuj plán jako hotovou práci. Pokud se krok nepodařil nebo odhalil chybu, ponech jej v deníku a popiš dopad.
- Po každém výzkumném kroku přidej nový záznam na konec a odstraň pouze nejstarší záznam tak, aby zůstalo přesně nejvýše 5 posledních kroků. Historické opravy a zásadní rozhodnutí patří navíc do `REPAIR-LOG.md` a nesmějí se zkracovat.
- Před zápisem entity zapiš rešeršní kroky a ověření; po zápisu přidej samostatný krok pro validaci souboru, indexu, čítače a vazeb. Tím bude dohledatelné, zda chyba vznikla při rešerši, interpretaci zdroje, zápisu nebo validaci.
- Při každém návratu načti WORK-LOG jako první auditní stopu. Pokud deník chybí nebo je neúplný, výslovně to uveď a nic nedoplňuj zpětným odhadem.

## Povinný audit při každém pokynu „Pokračuj“

Každý pokyn uživatele **„Pokračuj“** v projektu seed-priprava automaticky znamená, že se před jakýmkoli novým výzkumem nebo zápisem musí provést kontrola poslední práce. Toto pravidlo je povinné a má přednost před okamžitým rozšiřováním databáze.

### Pořadí povinných kontrol

1. Načti aktuální HEAD repozitáře, `WRITE-STATE.json`, poslední checkpoint, `WORK-LOG.md` a `REPAIR-LOG.md`. Navazuj pouze na skutečně uložený stav; ne na předchozí tvrzení asistenta.
2. Zkontroluj poslední výzkumné kroky a všechny soubory změněné v posledních commitech. Proveď čerstvý read-back uložených dat.
3. Proveď kontrolu kolizí a duplicit ID samostatně pro kapely, místa, akce a turné. Ověř také shody názvů/aliasů, duplicitní soubory a nesprávné názvy souborů.
4. Prověř referenční integritu každé dotčené akce: existenci místa, všech účinkujících a případného turné; ověř správnost data, stavů účasti a obousměrné návaznosti tam, kde ji datový model vyžaduje.
5. Porovnej entity s indexy, čítači, `status.json` a aktivní strukturou katalogu. Zkontroluj, že indexy neobsahují osiřelé nebo duplicitní položky a že žádný existující záznam není vynechán.
6. Prověř nedokončené nebo chybně označené transakce v `WRITE-STATE.json`, chybějící zápisy, nesoulad checkpointu a deníku a případné nechtěné změny mimo staging.
7. Pokud se najde chyba, nejprve ji oprav. Každou opravu zaznamenej do `REPAIR-LOG.md`, pracovní postup do `WORK-LOG.md` a aktuální místo pokračování do checkpointu. Opravu následně znovu načti a ověř.
8. Nový výzkum a přidělování ID začni až po dokončení auditu a oprav. Před zápisem rezervuj ID podle aktuálních čítačů a zkontroluj je proti skutečnému stromu souborů; nikdy nepředpokládej, že samotný čítač je úplný nebo správný.
9. Každou novou nebo opravenou dávku ověř čerstvým read-backem včetně všech vazeb, indexů a čítačů. Transakci označ jako `committed` až po úspěšné validaci všech položek checklistu.

### Pravidlo pro hlášení stavu

- V odpovědi stručně uveď, co bylo zkontrolováno, jaké chyby/kolize/duplicity byly nalezeny, co bylo opraveno a odkud se pokračuje.
- Nikdy netvrď, že jsou „všechny kolize opraveny“, pokud nebyl proveden úplný audit příslušného aktivního katalogu.
- Pokud audit nelze dokončit, jasně odděl ověřené části od neověřených a nepokračuj zápisem nových entit, který by mohl prohloubit nekonzistenci.
- Samotný commit nebo úspěšné volání zápisu není důkaz správnosti. Rozhodující je následný read-back a kontrola integrity.
