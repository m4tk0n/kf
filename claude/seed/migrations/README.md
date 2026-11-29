# Historické změny seed databáze

Tato složka obsahuje číslované databázové migrace seed části. Historické migrace `001_seed_logs.sql` a `002_seed_live_runner.sql` upravují logy a běhový checkpoint.

Základní tabulky a jejich výchozí sloupce se definují v `claude/seed/sql/`. Změny existujících tabulek se přidávají jako nové číslované migrace; instalátor je provádí postupně a eviduje jejich kontrolní součty. Historické jednorázové migrace 003–005 byly sloučeny do základních definic a odstraněny.

## 003 – Ověřování identity kapel a míst

Migrace `003_seed_identity_verification.sql` rozšiřuje existující `seed_bands` a `seed_venues` bez mazání nebo přepisování původních URL:

- `website_domain`: normalizovaná hostitelská doména webu pro porovnávání;
- `website_verification_status` a `website_verified_at`: stav a čas ověření oficiálního webu;
- `facebook_verification_status` a `facebook_verified_at`: stav a čas ověření Facebook profilu;
- u kapel navíc `bandzone_verification_status` a `bandzone_verified_at`.

Výchozí stav všech nových ověřovacích polí je `unverified`. Povolené aplikační hodnoty stavu jsou `unverified`, `verified` a `rejected`. Samotná nalezená URL ani shodná doména tedy není automaticky potvrzenou identitou. Čas ověření se vyplní pouze při skutečném potvrzení.

Migrace je doplňková a opakovatelně bezpečná: instalátor kontroluje existenci každého přidávaného sloupce a indexu. Po nasazení ji aktivní administrátor s ID 2 spustí přes `/claude/seed/install/`.
