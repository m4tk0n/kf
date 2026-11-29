# K&F Autonomous Seed Research Agent

Autonomous Python research agent for the K&F seed database. The agent plans new searches, opens pages, compares sources, follows relevant lineup connections and saves event candidates with their evidence to the existing `seed_*` tables.

## Runtime

- GitHub Actions polls the persistent seed queue every five minutes and can also be started manually.
- Python uses Gemini function calling as the reasoning engine. The model chooses when to search, which pages to open, what evidence is sufficient, and which related Czech/Slovak bands to investigate next.
- Search and page reading are performed by the Python worker itself; the model does not rely on a built-in ChatGPT browsing session.
- Research checkpoints are stored in `seed_jobs.search_state`. If an Actions run reaches its time limit, the next run resumes from the saved queries, visited pages and event candidates.
- The worker writes only through `/claude/api/seed`. Events, performers, venues, sources and source links remain in the existing `seed_*` tables. New records remain pending; this agent does not publish or auto-approve them.
- Events supported by two or more distinct source domains are counted as independently corroborated. One-source candidates are retained as pending research leads, not treated as verified.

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
- The agent respects cancellation requests and does not write to production event/band/venue tables.
- Review remains manual in the seed moderation flow.

## Tests

```bash
python -m unittest discover -s claude/seed_worker/tests -v
```
