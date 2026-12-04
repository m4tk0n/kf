# K&F: automatická pipeline pro sběr koncertů

## Architektura
- Projekt běží z `/_kf/claude/`, používá společný `/_kf/bootstrap.php`, `/_kf/.env`, `/_kf/config.php` a databázi.
- Nevytvářej `claude/.env` ani `claude/config.php`.
- `claude/worker/` běží pouze v GitHub Actions; FTP deploy jej záměrně vylučuje.
- API: `https://7x.wz.cz/_kf/claude/api/ai/...`; root `.htaccess` předává požadavky do `claude/index.php`.

## GitHub Actions secrets
- `KF_BASE_URL` = `https://7x.wz.cz/_kf/claude/`
- `AI_WRITE_KEY` = stejný tajný klíč jako v `/_kf/.env`. Klíč nevypisuj do logů ani dokumentace.

## Automatická pipeline
1. GitHub Actions spouští worker po změnách pipeline, ručně nebo každou hodinu.
2. Worker nejprve počká na dostupnost serverového API. Ruční seed kapelu vždy znovu zařadí; plánovaný běh obnoví dokončené položky fronty po intervalu `ai_import.queue_recheck_sec` (výchozí týden), aby se dohledávaly nové koncerty.
3. Pro zadanou kapelu objeví profily pomocí Google, Bing a DuckDuckGo. Pokud vyhledávač vrátí 403/429, přeskočí ho a zkusí další.
4. Zdrojové adaptéry projdou Bandzone roční archivy (od roku 2007 do aktuálního roku), Darkzin archiv a dostupné archivy Festivaly.eu.
5. Každý adaptér zpracovává běžné HTML; JSON-LD je doplňkový univerzální zdroj.
6. Události se sjednotí podle data, města a podobnosti názvu. Dvě různé zdrojové domény znamenají ověření; jediná doména zůstává neověřená.
7. Záznamy se posílají přes stávající chráněné API do K&F. Platí nastavení `ai_import.publish_verified` a `ai_import.auto_approve`; automatické schvalování všech záznamů se nezapíná.
8. Pokud nebyl nalezen profil nebo se nepodařilo stáhnout žádnou stránku, kapela zůstane ve stavu `todo` a další hodinový běh to zkusí znovu.

## API kontrola
```bash
curl -H "X-AI-Key: TVUJ_KLIC" "https://7x.wz.cz/_kf/claude/api/ai/queue/stats"
```
Očekává se JSON s počty `todo`, `doing`, `done`, `failed`. Endpoint `queue/refresh` vrací starší dokončené položky do fronty.

## Spuštění a kontrola
- GitHub → Actions → KF worker → Run workflow.
- Vstupní formát: `Vision Days|CZ;The Fialky|CZ`.
- Výchozí limit: 30 minut, 100 kapel, 100 zdrojových stránek na kapelu.
- Artefakt `kf-pipeline-<run id>` obsahuje souhrn zpracování.
- Log musí uvádět objevené profily, zdrojové stránky, stažené stránky, vytěžené a sloučené akce, importy a chyby.
- Testy parserů se spouštějí před každým sběrem: `python -m unittest discover -s claude/worker/tests -v`.

## Bezpečnost a limity
- Klíč se posílá pouze v hlavičce `X-AI-Key`.
- Worker nevolá placenou LLM službu.
- Neúplný klub se nezakládá bez adresy nebo GPS; samotná akce vyžaduje město a zemi.
- Veřejné archivy nejsou zárukou absolutní úplnosti. HTML se může změnit, zdroje mohou omezit automatické stahování nebo odstranit historii.
- Workflow success znamená, že proces doběhl bez pádu; skutečný výsledek se posuzuje podle počtu vytěžených a importovaných akcí a následné kontroly v K&F.
