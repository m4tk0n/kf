# Historické změny seed databáze

Tato složka obsahuje pouze původní úpravy logů a běhového checkpointu (`001_seed_logs.sql`, `002_seed_live_runner.sql`).

Nové sloupce a vazby seed entit se definují přímo v základních souborech `claude/seed/sql/`; instalátor zároveň bezpečně doplňuje chybějící referenční sloupce do již existujících tabulek. Samostatné soubory 003–005 byly sloučeny do základních definic a odstraněny.

## 003 – Ověřování identity kapel a míst

Migrace `003_seed_identity_verification.sql` rozšiřuje existující `seed_bands` a `seed_venues` bez mazání nebo přepisování původních URL:

- `website_domain`: normalizovaná hostitelská doména webu pro porovnávání;
- `website_verification_status` a `website_verified_at`: stav a čas ověření oficiálního webu;
- `facebook_verification_status` a `facebook_verified_at`: stav a čas ověření Facebook profilu;
- u kapel navíc `bandzone_verification_status` a `bandzone_verified_at`.

Výchozí stav všech nových ověřovacích polí je `unverified`. Povolené aplikační hodnoty stavu jsou `unverified`, `verified` a `rejected`. Samotná nalezená URL ani shodná doména tedy není automaticky potvrzenou identitou. Čas ověření se vyplní pouze při skutečném potvrzení.

Migrace je doplňková a opakovatelně bezpečná: instalátor kontroluje existenci každého přidávaného sloupce a indexu. Po nasazení ji aktivní administrátor s ID 2 spustí přes `/claude/seed/install/`.
