# Seed Validator v0.5

## Standalone page

- URL: `/validator`.
- The old `/seed/validator` URL remains as a compatibility alias.
- The Validator is not listed in seed-tool navigation and does not display the seed creation navigation.
- The standard application header remains; the catalogue search/filter bar is hidden on this page.
- Access is restricted server-side to the real, active user with ID 2.
- Validator assets are loaded only on this page with `filemtime` cache busting.

## Files

- `controller.php` prepares scan results and category counts.
- `scanner.php` performs read-only validation.
- `page.php` renders the standalone page.
- `validator.css` and `validator.js` provide page-only styles and filtering.
- `.htaccess` blocks direct HTTP access to implementation files.

## Authoritative schema

The JSON files in `data/seed-priprava/json/_examples/` are the authoritative structural examples. The validator and all new seed records must follow them. If documentation or validator logic differs from the examples, fix the documentation or validator; do not invent a parallel schema.

The examples use the keyless ID model:

- Catalogue entities are bands, venues, events and tours. Band, venue and event profiles use a six-digit string `id`; `000000` is reserved for examples only.
- Band and venue profile fields follow the matching example file. Band descriptions use `description.text`; venue `description` is text.
- Event profiles use `title`, `date`, `venue_id`, `lineup[]`, and `tour_id`. Each lineup item uses `band_id` (or `null` for an unprofiled act) and `name`.
- Tours are stored only in `index/indext.json`; each item has `id`, `name`, and `stops[]`. `stops[]` and `event.tour_id` use IDs.
- Source files live under `source/band/`, `source/venue/` or `source/event/`. Each source file contains one object with `type`, `title`, `url`, `domain`, `reliability`, `note` and `links[]`. Links use `entity_type`, six-digit `id`, and `fields[]`.
- Entity profile `sources[]` entries use `url` and `note`.
- No JSON record may use `key`, `venue_key`, `band_key`, `entity_key`, `field_name` or `evidence`. All relations are expressed by entity IDs.
- `_examples/` is excluded from production counts, indexes and live-record checks. It is included as the schema reference, not as catalogue data.

## Checks

JSON syntax; entity type, six-digit ID and filename; profile completeness and field types against the examples; forbidden legacy key fields; event-to-band and event-to-venue links by ID; tour stops and reverse event links; source URLs and source links by entity type + ID; duplicate entity IDs; index targets, types and ID consistency; date format/order; bands without an event relation.

## Behavior

- Scans on every page load.
- Category checkboxes and text search filter findings in the browser.
- If no live JSON records exist outside `_examples/`, the page explicitly reports that state rather than showing a misleading clean result.
- Read-only: no reports, tasks, IDs, indexes, counters, production writes, or automatic repairs.
