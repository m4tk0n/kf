# K&F: automatické sbírání historických akcí a kapel

## Architektura
- Projekt běží samostatně z `/_kf/claude/`, ale používá společný `/_kf/bootstrap.php`, `/_kf/.env`, `/_kf/config.php` a databázi.
- Nevytvářej `claude/.env` ani `claude/config.php`.
- `claude/worker/` běží pouze v GitHub Actions; na webový server se nemusí nahrávat.
- API je na `https://7x.wz.cz/_kf/claude/api/ai/...`; root `.htaccess` předává tyto požadavky do `claude/index.php`.

## Secrets
V GitHub → Settings → Secrets and variables → Actions musí být:
- `KF_BASE_URL` = `https://7x.wz.cz/_kf/claude/`
- `AI_WRITE_KEY` = přesně stejný klíč jako `AI_WRITE_KEY` v `/_kf/.env`.

## API kontrola
`curl -H "X-AI-Key: TVUJ_KLIC" "https://7x.wz.cz/_kf/claude/api/ai/queue/stats"`

Očekávaná odpověď je JSON s počty `todo`, `doing`, `done`, `failed`. HTTP 403 znamená nesprávný nebo nenačtený klíč; 404 znamená chybnou cestu nebo vypnutý `ai_import.enabled`; 500 obvykle znamená chybu bootstrapu, DB nebo PHP modulu.

## Spuštění
1. Otevři GitHub → Actions → `KF worker` → `Run workflow`.
2. Do `seed_bands` můžeš zadat např. `The Fialky|CZ;Vision Days|CZ`.
3. Worker přidá kapely do serverové fronty a začne je zpracovávat. Plánované spuštění každou hodinu pokračuje ve frontě, pokud zůstala nedokončená práce.
4. Výsledky běhu jsou v artefaktu `kf-candidates-<run id>`.

## Co worker dělá
- Vyhledává přes Google na celém webu bez omezení na předem zadané domény. Pro každou kapelu používá několik českých i anglických dotazů; domény v `worker/sources.json` a zdroje z `config.php` přidávají pouze doplňkové cílené dotazy, nejsou whitelistem.
- Stahuje HTML a čte pouze strukturovaná data `schema.org` (`Event`, `MusicEvent`, `Festival`) v JSON-LD.
- Slučuje stejné akce podle názvu, data a města. Dvě různé zdrojové domény označí akci jako ověřenou; jedna doména ji odešle jako neověřenou.
- Neověřené záznamy jdou do `pending`. Ověřené záznamy se publikují pouze pokud je v `config.php` výslovně `ai_import.publish_verified = true`; `auto_approve` zůstává `false`.
- Worker nevolá Anthropic ani jinou placenou AI službu. V této verzi nepoužívá OCR; stránky bez JSON-LD zatím neumí spolehlivě vytěžit.
- Kapely v jednom balíčku jsou omezené na osm položek, aby se vešly do limitu `max_items_per_request = 10` (akce + místo + kapely).

## Bezpečnost a limity
- Klíč se posílá pouze v hlavičce `X-AI-Key`; nevypisuje se do logu.
- Nové záznamy bez ověření dvou nezávislých domén se nevydávají jako ověřené.
- Doporučený první běh: jedna kapela. Zkontroluj výsledek ve frontě schvalování a stáhni artefakt kandidátů.
- Dostupnost výsledků Google a strukturovaných dat závisí na zdrojích a může být omezena poskytovatelem vyhledávače či hostingu. Google může vrátit blokaci nebo CAPTCHA; worker stav a počet výsledků vypisuje do logu.
