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
- `json/index/`: lookup indexes for bands, venues, events and tours.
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
