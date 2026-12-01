# Příklady struktury seed JSON

Soubory `band_priklad_00001.json.example`, `venue_priklad_00001.json.example` a `event_2026-07-04_priklad_00001.json.example` jsou vzory aktuální struktury záznamů. Jejich struktura a názvy polí vycházejí přímo z reálných pracovních záznamů s ID `00001`:

- `jsons/band/band_rozpor_00001.json` – vzor kapely;
- `jsons/venue/venue_areal_hasicskeho_hriste_vitka_00001.json` – vzor místa;
- `jsons/event/2026-07-04_brnenecfest-xxv-aneb-punkovej-klystyr_00001.json` – vzor akce.

## Formát záznamů

Každý soubor obsahuje jeden JSON objekt, nikoli pole objektů. Zachovávej přesnou strukturu a názvy polí podle příslušného vzoru. Volitelné hodnoty bez ověřeného údaje ponechávej jako `null`, prázdné pole používej pouze tam, kde to odpovídá typu pole. Nevytvářej pole, která ve vzoru nejsou, ani nepřeváděj stávající pole na jiný název nebo typ.

- **Kapela:** `type`, `id`, `identity_id`, `name`, `city`, `country`, `genres[]`, `urls[]`, `description`, `discography[]`, `sources[]`, `email`, `phone`.
- **Místo:** `type`, `id`, `name`, `city`, `country`, `address`, `gps`, `urls[]`, `description`, `sources[]`.
- **Akce:** `type`, `id`, `name`, `date`, `city`, `country`, `venue_id`, `price`, `bands[]`, `description`, `urls[]`, `sources[]`.

Objekt `description` má pole `period` a `text`. Položky `urls[]` mají `type` a `url`. Položky `sources[]` mají `url` a `note`. Diskografie kapely je přímo v `discography[]`; každá položka zachovává strukturu podle vzoru kapely. Program akce je v `bands[]`; každá položka propojuje kapelu přes její `id` a může obsahovat pořadí a doložené časy vystoupení.

## Názvy aktivních souborů

Přípona `.json.example` označuje pouze vzor. Aktivní datové záznamy patří do `data/seed_priprava/jsons/` a používají následující podobu názvů, odvozenou od skutečných souborů:

- Kapela: `band_<slug>_<id>.json`, například `band_rozpor_00001.json`.
- Místo: `venue_<slug>_<id>.json`, například `venue_areal_hasicskeho_hriste_vitka_00001.json`.
- Akce: `<datum>_<slug>_<id>.json`, například `2026-07-04_brnenecfest-xxv-aneb-punkovej-klystyr_00001.json`.

Slug je čitelná normalizovaná část názvu bez diakritiky; stabilní ID se přiděluje podle aktuální evidence a nesmí se svévolně měnit. Název souboru musí odpovídat typu záznamu, jeho názvu, datu (u akce) a ID uvnitř JSON.

## Zdroje, vazby a bezpečnost

Zdroje se zapisují přímo do `sources[]` příslušného záznamu. Každý zdroj musí mít konkrétní URL a poznámku popisující, které údaje nebo vazby skutečně dokládá. Obecná domovská stránka se nepoužívá, pokud existuje konkrétnější stránka.

Vazba akce–místo je v aktuálním vzoru vedena přes `venue_id`; vazba akce–kapela přes `bands[].id`. ID musí odpovídat existujícím záznamům. Nepropojuj entity jen podle podobnosti názvu, města nebo data.

Přípona `.json.example` znamená, že soubor není aktivním záznamem a nesmí být načítán ani importován jako seed. Aktivní záznamy jsou pouze v adresáři `jsons/`. Pracovní seed se nikdy automaticky neimportuje do produkce.

Tyto tři vzory vycházejí z reálných záznamů; jejich konkrétní obsah je pouze ukázkový. Při výzkumu se zapisují výhradně ověřené údaje, zachovávají se existující ID a vazby a nic se nedoplňuje odhadem.
