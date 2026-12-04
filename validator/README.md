# Validátor seed dat K&F

Validátor je součástí aplikace K&F. Stránka je dostupná přes uživatelské menu administrátora ID 2 na adrese `/validator`; přímá adresa `/validator/` používá stejnou autentizaci aplikace.

## Propojení s K&F

- Přihlášení a oprávnění zajišťuje společný K&F bootstrap a `seed_admin_guard()`.
- Jediným zdrojem dat je serverový adresář `data/seed-priprava/`, načítaný automaticky přes chráněné API při otevření stránky.
- Validátor nemá režim katalogu ani ukázek a nepodporuje místní výběr složek, souborů ani přetahování.
- Nepoužívá samostatný přístupový token ani vlastní uživatelské účty.
- CSS a JavaScript jsou v `validator/assets/` a používají `filemtime` pro cache-busting.

## Bezpečnost a omezení

Validátor nic nezapisuje, nepřejmenovává, nepřesouvá ani nemaže. Nemění ID, indexy, čítače ani `status.json` a neprovádí produkční import. Opravy pouze vypisuje jako nálezy s cestou, JSON cestou, kódem a doporučením.

API vrací pouze JSON soubory pod kořenem `data/seed-priprava/`. Symbolické odkazy, skryté cesty, soubory nad 2 MB a data nad celkový limit 64 MB jsou vynechány a uvedeny v seznamu přeskočených souborů.

## Rozložení

- `index.php` – přímý vstup `/validator/`, předává požadavek do K&F route.
- `controller.php` – připravuje neměnná data stránky.
- `page.php` – obsah validátoru uvnitř společného layoutu K&F.
- `api.php` – chráněné read-only API.
- `config.php` – cesta k pracovnímu katalogu a limity.
- `templates/app.html` – rozhraní.
- `assets/js/` – schémata, kontroly, vykreslení a automatické načtení serverových dat.
- `assets/validator.css` – kompaktní responzivní styly.

## Datový kontrakt

Strukturu a povinná pole určuje aktuální `data/seed-priprava/README.md`. Při změně datového modelu se aktualizují schémata a kontroly validátoru.
