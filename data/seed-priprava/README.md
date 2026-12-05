# Seed preparation data

This directory contains the staging catalogue for K&F seed research. It is not production data.

## Layout

- `counters.json`: last allocated numeric ID for each entity type (`band`, `venue`, `event`, `tour`). IDs are stored as six-character strings in records.
- `status.json`: current aggregate progress and the next research action. Update it last after a batch is verified.
- `json/band/{country}/{initial}/`: band profiles.
- `json/venue/{country}/`: venue profiles.
- `json/event/{country}/{year}/{month}/`: event and festival records.
- `json/tour/`: tour records.
- `json/source/{entity}/`: source records supporting profiles and event records.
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
- Every factual profile/event claim must be traceable to one or more source entries. Keep a separate source JSON under `json/source/` when following the established source-record pattern.
- Use `null` or an explicit uncertainty note for unknown values. Never manufacture dates, venues, billing order, membership or genre.
- Historical band rule (user instruction): record every identifiable band encountered in relevant research sources for activity through 31 December 1990, regardless of genre and even when no direct Czech/Slovak event edge has yet been established. Preserve its documented genre and history; do not invent event or performer links. Keep venue/event creation evidence-based. For post-1990 discoveries, retain the existing graph-boundary rules.

## Safe workflow

1. Read the seed-research instructions, `RESEARCH.md`, the active checkpoint, `counters.json`, `status.json`, and relevant indexes.
2. Check for an existing identity before allocating an ID.
3. Research and record a source-backed profile/event/venue, then update source records and indexes.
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

## Source files and entity numbering

The `json/source/` directory must mirror the catalogue directory tree exactly. Source files are stored under the same entity type and partition directories; do not flatten sources into one directory per entity type.

- Bands: `json/source/band/{iso2}/{initial}/`, mirroring `json/band/{iso2}/{initial}/`.
- Venues: `json/source/venue/{iso2}/`, mirroring `json/venue/{iso2}/`.
- Events: `json/source/event/{iso2}/{year}/{month}/`, mirroring `json/event/{iso2}/{year}/{month}/`.
- Tours: `json/tour/{year}/` and `json/source/tour/{year}/`, where `{year}` is the calendar year of the tour's first concert (its starting date). The source tree mirrors the tour catalogue tree.
- Use the same country code, initial, year and month partition values as the corresponding catalogue entity.
- **Exactly one source file per entity.** A band, event, venue or tour must never have multiple source files. The single source file contains all references, citations, archival identifiers, research notes and evidence for that entity; append new findings to that file rather than creating another one.
- Source filenames include the entity type and its current entity ID, for example `band_000001.json`, `event_000001.json`, `venue_000001.json` or `tour_000001.json`.
- The entity ID in a source filename and its content must match the new record it supports. Never carry an old catalogue ID into a newly created source filename or use an old ID as a current entity link.
- If one document supports several entities, reference it from each entity's own single source file. Do not create a shared source file or duplicate entity source files.
- Existing source files with legacy IDs remain archival research material until their claims and entity associations are rechecked. They are not active source records for the rebuilt catalogue merely because they exist.
- Before writing, check the corresponding source leaf directory for the entity's existing source file. If it exists, update it; do not create a second file.
