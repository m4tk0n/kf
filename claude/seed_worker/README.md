# K&F Autonomous Seed Research Agent

Autonomous Python research agent for the K&F seed database. The agent plans new searches, opens pages, compares sources, follows relevant lineup connections and saves event candidates with their evidence to the existing `seed_*` tables.

## Runtime

- GitHub Actions runs only when manually started with **Run workflow**. There is no cron schedule or automatic push trigger.
- Python uses Gemini function calling as the reasoning engine. The model chooses when to search, which pages to open, what evidence is sufficient, and which related Czech/Slovak bands to investigate next.
- Search and page reading are performed by the Python worker itself; the model does not rely on a built-in ChatGPT browsing session.
- Research checkpoints are stored in `seed_jobs.search_state`. If an Actions run reaches its time limit, the next run resumes from the saved queries, visited pages and event candidates.
- The worker writes only through `/claude/api/seed`. Event, performer, venue, source and source-link proposals remain in the existing `seed_*` tables. The API supplies the existing `genres` catalogue as numeric IDs plus labels; the model sends only `genre_id` numbers, and the PHP writer validates each ID before saving it in `seed_bands.genre_id`. A band's home/base city is stored only when a source explicitly supports it; the concert/festival city is never copied as the band's city. For events, venues and bands, the PHP writer reuses or creates a verified city directly in the shared production `cities` table and stores its `city_id` on the corresponding seed record. It reuses existing cities by country and normalized name; it never creates a city when the country is unknown. New seed records remain pending; this agent does not publish or auto-approve events, bands or venues.
- Events supported by two or more distinct source domains are counted as independently corroborated. One-source candidates are retained as pending research leads, not treated as verified.

## Band genres

- The agent receives the current genre catalogue from the production `genres` table as `id` + label pairs.
- It classifies a band's primary genre only when supported by the research and sends the numeric `genre_id`; it never writes free-text genre names. If uncertain, it leaves the genre empty.
- The PHP writer validates the ID against `genres.id` and stores it in `seed_bands.genre_id`. Unknown IDs are ignored.
- `seed_bands` is created with nullable `genre_id` and `city_id`, each referencing the shared catalogue.

## City handling

- Event/venue cities are created only while saving an event whose supporting page was actually opened and whose city and country are explicit and unambiguous. A band's separate home/base city is created only when the opened evidence explicitly establishes that band's city and country.
- The country is resolved through the production `countries.iso2` table. The city row is inserted into the production `cities` table with the correct `country_id` and a transliterated `name_ascii` value.
- Existing cities are reused; a country-scoped database advisory lock prevents concurrent workers from creating the same city twice. Seed event, venue and band proposals retain the resulting `city_id`.
- If the city or country cannot be resolved, the worker does not create a city row and logs a warning.
- After deployment, the active administrator account with user ID 2 should open `/claude/seed/install` and run the database update. The installer creates missing tables and synchronizes the canonical reference columns on existing tables; separate migrations `003`–`005` are no longer used.

## Required GitHub Actions secrets

- `KF_BASE_URL`: application base ending in `/claude/`, e.g. `https://7x.wz.cz/_kf/claude/`.
- `AI_WRITE_KEY`: existing write key used by the protected Seed API.
- `GEMINI_API_KEY`: API key created in Google AI Studio. This is separate from a ChatGPT subscription and from `AI_WRITE_KEY`.

The default model is `gemini-3.8-flash`; override with `GEMINI_MODEL` if needed. Gemini free-tier limits apply. The free tier's data-use terms should be reviewed before sending any non-public data; this worker sends public research facts only.

## Safety and limits

- Only HTTP(S) pages on public hosts and standard web ports are opened; redirects are checked.
- Search results are leads, not evidence. An event candidate can only cite URLs that the worker actually opened.
- Dates, city and country are mandatory. No missing date or venue is invented.
- Each Actions run has bounded time, model turns, searches and page reads. The job is re-queued with a checkpoint when a run ends before the research is complete.
- The agent respects cancellation requests and does not write to production event/band/venue tables. Its only direct production-catalogue write is the verified city insert/reuse described above.
- Review remains manual in the seed moderation flow.

## Error diagnostics

- Failed search-engine and page HTTP requests are written to the existing seed-job log as structured `HTTP REQUEST FAILURE` records. Each record includes service, requested/final URL, numeric HTTP status (or null for a network failure), elapsed milliseconds, response size, content type, request ID when supplied, error type and detail.
- HTTP 4xx responses are warnings; HTTP 5xx responses and network exceptions are errors. Invalid/non-public URLs are rejected before requesting them and logged as warnings.
- Error logging does not create a new metadata table or alter the metadata persistence flow; it uses the existing job log API.
- The Actions console prints the worker output in real time, including the failing shell command and line number.
- Python exceptions are logged with their full traceback; Gemini and Seed API failures include the model/endpoint context, HTTP status, request ID when available, and response body.
- Tool-level and page-extraction failures are written to the seed job log with the tool name and relevant URL.
- Every run uploads a `kf-seed-worker-log-…` artifact, including failed runs. Open the run in **Actions → K&F seed collector → run → Artifacts** and download the diagnostic log. Artifacts are retained for 14 days.

## Tests

```bash
python -m unittest discover -s claude/seed_worker/tests -v
```
