# Seed Validator v0.1

- All validator-specific PHP, CSS and JavaScript files live only in `/validator/` (`controller.php`, `scanner.php`, `page.php`, `validator.css`, `validator.js`).
- Entry point: the existing guarded route `/seed/validator`.
- Access: only the real, active user with ID 2, enforced by `seed_admin_guard()`.
- Data root: `data/seed-priprava/json/`.
- The scanner walks the JSON tree on every page load. The `_examples/` subtree is skipped.
- Category checkboxes and text search filter the already-computed findings in the browser; they do not trigger another scan.
- The scanner is read-only. It does not create reports, tasks, IDs, indexes, counters, or modify any source JSON.
- The only tour index used is `index/indext.json`; no `_tour.json` is read or expected.

## Checks in v0.1

JSON syntax and basic entity structure; band/venue/event profile gaps; event-to-band and event-to-venue references; tour stops; source presence and source-link shape; duplicate IDs and same-name review candidates; index file targets and ID consistency; date format/order; bands without an event relation.

## Deliberate limitations

- Same-name matches are low-severity review candidates, never automatic merges.
- Empty or unknown values are reported as research gaps, not auto-filled.
- No automatic repair or production import.
- Findings are recalculated on page load and are not yet persisted as a work queue.
