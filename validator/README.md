# Seed Validator v0.2

## Files and integration

Validator-specific implementation is kept in `/validator/`:

- `controller.php` prepares scan results and category counts.
- `scanner.php` performs the read-only JSON checks.
- `page.php` renders findings and filters.
- `validator.css` and `validator.js` provide page-only presentation and client-side filtering.
- `.htaccess` blocks direct HTTP access to implementation files.

The application integration files are also required and are deployed together with the validator:

- `bootstrap.php` loads `src/routes.php` with the application modules.
- `index.php` maps `seed/validator` to the seed-tools route.
- `src/routes.php` enforces `seed_admin_guard()` and calls `kfv_page_data()`.
- `src/views.php` resolves the dedicated page template and exposes the menu item only to active user ID 2.
- `templates/layout.php` loads validator CSS and JavaScript only on this route, with `filemtime` cache busting.
- `templates/seed_nav.php` adds the validator to seed navigation.
- `lang/cs.php` and `lang/en.php` provide the shared menu label.

Entry point: `/seed/validator`.
Access: only the real, active user with ID 2. The guard is enforced server-side; hiding the menu is not the security boundary.

## Data and behavior

- Data root: `data/seed-priprava/json/`.
- The scanner walks the JSON tree on every page load. The `_examples/` subtree is skipped.
- Category checkboxes and text search filter already-computed findings in the browser; they do not trigger another scan.
- The scanner is read-only. It does not create reports, tasks, IDs, indexes, counters, or modify source JSON.
- The only tour index used is `index/indext.json`; no `_tour.json` is read or expected.

## Checks

JSON syntax and basic entity structure; band/venue/event profile gaps; event-to-band and event-to-venue references; tour stops; source presence and source-link shape; duplicate IDs and same-name review candidates; index file targets and ID consistency; date format/order; bands without an event relation.

## Deliberate limitations

- Same-name matches are low-severity review candidates, never automatic merges.
- Empty or unknown values are reported as research gaps, not auto-filled.
- No automatic repair or production import.
- Findings are recalculated on page load and are not yet persisted as a work queue.
