# Seed Validator v0.4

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

## Data contract

The validator follows `data/seed-priprava/README.md` and the live seed JSON structure.

- Root: `data/seed-priprava/json/`.
- Catalogue entities are bands, venues, events and tours. Band, venue and event profiles use a six-digit string `id`; entity relations use IDs.
- Bands: `band/<iso2>/<letter-or-#>/<id>_<slug>.json`.
- Venues: `venue/<iso2>/<id>_<slug>.json`.
- Events: `event/<iso2>/<yyyy>/<mm>/<date>_<id>_<slug>.json`, with documented `#` paths for unknown date parts.
- Event-to-venue references use `venue_id`.
- Event-to-band references use `lineup[].band_id`. A null `band_id` is allowed for a named performer without a catalogue profile.
- Tours are stored in `index/indext.json`; `stops[]` and `event.tour_id` use event/tour IDs.
- Source records live under `source/band/`, `source/venue/` or `source/event/`. Their `links[]` use `entity_type` and six-digit `id`; `fields[]` lists the documented fields.
- Entity/source `key`, `venue_key`, `band_key`, `entity_key`, `field_name` and `evidence` are not required by the validator.
- `_examples/` is deliberately excluded from all counts and checks.

## Checks

JSON syntax; entity type, six-digit ID and filename; profile completeness against the live field names; event-to-band and event-to-venue links by ID; tour stops and reverse event links; source URLs and source links by entity type + ID; duplicate entity IDs; index targets, types and ID consistency; date format/order; bands without an event relation.

## Behavior

- Scans on every page load.
- Category checkboxes and text search filter findings in the browser.
- If no live JSON records exist outside `_examples/`, the page explicitly reports that state rather than showing a misleading clean result.
- Read-only: no reports, tasks, IDs, indexes, counters, production writes, or automatic repairs.
