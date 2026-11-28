# K&F: automatické sbírání akcí, kapel a klubů

## Co v balíčku je
| Soubor | Kam | Poznámka |
|---|---|---|
| `src/ai_import.php` | `src/` | **nový**: zápis balíčků, hledání, fronta kapel |
| `src/api_ai.php` | `src/` | **nahrazuje** původní (přidává `lookup`, `queue/*`, plný `import`) |
| `bootstrap.php` | `claude/` | používá hlavní `/_kf/bootstrap.php`, tedy společný `/_kf/.env`, `config.php` a DB moduly |
| `index.php` | `claude/` | samostatný vstup `/claude/`, obsluhuje také `/claude/api/ai/...` |
| `worker/kf_worker.py`, `worker/sources.json` | `worker/` | worker pro GitHub Actions |
| `.github/workflows/kf-worker.yml` | `.github/workflows/` | spouštění po ~35 min |
| `config_zmeny.txt` | – | co ručně upravit v `config.php` |

Pozor: `worker/` je potřeba z nasazení na server vyloučit (do `excluded` v `deploy-to-server.yml` přidej `"worker"`), na hostingu ho nepotřebuješ.

## Postup (v tomto pořadí)
1. **Soubory patří do `claude/`**. `claude/bootstrap.php` načítá společný `/_kf/bootstrap.php`; nevytvářej `claude/.env` ani `claude/config.php`.
2. **Nastavení upravuj pouze v `/_kf/config.php`** podle `config_zmeny.txt`. Tím se vyhneš duplicitní konfiguraci.
3. **`/_kf/.env`** musí obsahovat `AI_WRITE_KEY` (dlouhý náhodný řetězec, 40+ znaků). Projekt `/claude/` ho načítá přes hlavní bootstrap; žádný vlastní `.env` nemá.
4. **Commit a push** → tvůj workflow nasadí změny na server.
5. **Zkouška API** (nahraď hodnoty):
   `curl -H "X-AI-Key: TVUJ_KLIC" "https://7x.wz.cz/_kf/claude/api/ai/queue/stats"` → má vrátit `{"todo":0,"doing":0,"done":0,"failed":0}`.
   Při 403 nesedí klíč, při 404 je `ai_import.enabled` vypnuté nebo se nenahrál `index.php`.
6. **GitHub → Settings → Secrets and variables → Actions → New repository secret**:
   - `KF_BASE_URL` = `https://7x.wz.cz/_kf/claude/` (s lomítkem na konci)
   - `AI_WRITE_KEY` = stejný klíč jako na serveru
7. **Spuštění**: GitHub → Actions → „KF worker“ → *Run workflow*, do pole `seed_bands` napiš `The Fialky|CZ;Vision Days|CZ`.
   Worker běží ~35 min, pak se sám spustí znovu, dokud je ve frontě práce. Hodinový cron je jen pojistka.
8. **Kontrola výsledků**: potvrzené akce (≥ 2 nezávislé zdroje) se publikují rovnou. Nepotvrzené nebo sporné jdou do fronty `pending` (stránka *review*), u nich je v JSON `ai` seznam zdrojů a nevyřešených kapel.

## Jak to rozhoduje
- **Hledání duplicit** jde vždy přes `name` (bez rozlišení diakritiky a velikosti písmen), nikdy přes `name_ascii`. Sloupec `name_ascii` v tabulkách `pending` a `cities` je v DB povinný, plní ho stávající kód aplikace; moje kód ho nečte.
- **Akce** se považuje za stejnou, když sedí název + datum, nebo místo + datum. Druhý zdroj pak jen doplní chybějící kapely a zdroje.
- **Klub** bez adresy musí mít souřadnice (worker je dohledá přes OpenStreetMap/Nominatim); uloží se jako odkaz na mapu a `lat/lng` v JSON klubu. Bez adresy i souřadnic se klub nezaloží a akce se uloží bez místa.
- **Kapela** se zakládá jen se známou zemí. Bez země zůstane v hlášení jako nevyřešená.
- **Cizí kapela** (mimo CZ/SK) se do DB založí, ale její akce se neprochází. CZ/SK kapela hrající v zahraničním klubu přidá ten klub (i město a stát se použije z tabulky zemí).
- **Cena** se ukládá do JSON akce (`price`).
- **Zdroje** jsou celý web přes vyhledávání + domény v `worker/sources.json`. Facebook a Instagram se záměrně nečtou (přihlášení a podmínky).
- **Bez AI** (jen GitHub a server): worker čte strukturovaná data `schema.org` (JSON-LD `Event`/`MusicEvent`), která mají mnohé weby akcí. Takové akce se importují (datum, místo, GPS, cena, kapely). Stránky bez těchto dat a plakáty (čte je Tesseract OCR) se nemohou spolehlivě rozebrat na místo a line-up, proto se jen uloží jako **kandidáti** (kapela + datum + úryvek) do artefaktu `kf-candidates-…` u každého běhu. Z kandidátů se píší adaptéry pro konkrétní weby.

## Co jsem ověřil a co ne
- **Ověřeno** na lokální MariaDB se schématem z repa: zápis akce, místa (jen se souřadnicemi), tuzemské i zahraniční kapely, doplnění druhého zdroje do existující akce, pending větev a fronta kapel.
- **Neověřeno**: samotné stahování z webu (moje prostředí smí jen několik domén), vyhledávání přes DuckDuckGo (může omezovat požadavky z GitHubu), pokrytí JSON-LD u tvých zdrojů a kvalita OCR plakátů. Extrakci jsem zkoušel jen na ukázkové stránce. Doporučuju první běh s jednou kapelou a pročíst log.
- Zkontroluj, že hosting Webzdarma nepouští GitHub IP adresy; test je krok 5, ale spusť ho i z jiné sítě než z domova.
