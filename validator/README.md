# Seed Validator v0.3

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
- `index.php`, `src/routes.php`, `src/views.php`, `templates/layout.php`, `templates/seed_nav.php` and the language files integrate the standalone route and remove it from seed navigation.

## Data contract

- Root: `data/seed-priprava/json/`.
- Bands: `band/<iso2>/<letter-or-#>/<id>_<slug>.json`.
- Venues: `venue/<iso2>/<id>_<slug>.json`.
- Events: `event/<iso2>/<yyyy>/<mm>/<date>_<id>_<slug>.json` (with the documented `#` paths for unknown date parts).
- Indexes: `index/indexb_*.json`, `index/indexv_*.json`, `index/indexe_*.json`, and `index/indext.json`.
- Event-to-venue references use `venue_key`; event-to-band references use `bands[].band_key`.
- Tour stops and `event.tour_id` use event/tour IDs.
- `_examples/` is deliberately excluded from all counts and checks.

## Checks

JSON syntax; entity type, six-digit ID, stable key and filename; profile completeness; event-to-band and event-to-venue links by stable keys; tour stops; source presence and source links; duplicate IDs/keys; index targets and ID/type consistency; date format/order; bands without an event relation.

## Behavior

- Scans on every page load.
- Category checkboxes and text search filter findings in the browser.
- If no live JSON records exist outside `_examples/`, the page explicitly reports that state rather than showing a misleading clean result.
- Read-only: no reports, tasks, IDs, indexes, counters, production writes, or automatic repairs.
