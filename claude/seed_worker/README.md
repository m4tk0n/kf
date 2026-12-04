# K&F Seed Worker

Samostatný GitHub Actions worker pro seed. Nepoužívá produkční AI frontu ani /api/ai/import.

- Každých 5 minut vyzvedne jednu úlohu přes /claude/api/seed/next.
- Vyhledává otevřeně přes Google, Bing a DuckDuckGo bez omezení site:.
- Prochází nalezené URL a používá HTML/JSON-LD adaptéry z claude/worker/collectors.py.
- Výsledky a logy odesílá výhradně do seed API; PHP je zapisuje pouze do seed_* tabulek.
- Při blokaci zaznamená HTTP status, velikost odpovědi, title a počet odkazů.

Workflow používá stávající GitHub Secrets KF_BASE_URL (např. https://7x.wz.cz/_kf/claude/) a AI_WRITE_KEY.
