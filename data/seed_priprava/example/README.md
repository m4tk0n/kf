# Příklady struktury seed JSON

Soubory `band_priklad_00001.json.example`, `venue_priklad_00001.json.example` a `event_2026-07-04_priklad_00001.json.example` jsou vzory aktuální struktury záznamů. Jejich struktura a názvy polí vycházejí přímo z reálných pracovních záznamů s ID `00001`:

- `jsons/band/band_rozpor_00001.json` – vzor kapely;
- `jsons/venue/venue_areal_hasicskeho_hriste_vitka_00001.json` – vzor místa;
- `jsons/event/2026-07-04_brnenecfest-xxv-aneb-punkovej-klystyr_00001.json` – vzor akce.

## Formát záznamů

Každý soubor obsahuje jeden JSON objekt, nikoli pole objektů. Zachovávej přesnou strukturu a názvy polí podle příslušného vzoru. Volitelné hodnoty bez ověřeného údaje ponechávej jako `null`, prázdné pole používej pouze tam, kde to odpovídá typu pole. Nevytvářej pole, která ve vzoru nejsou, ani nepřeváděj stávající pole na jiný název nebo typ.

- **Kapela:** `type`, `id`, `identity_id`, `name`, `city`, `country`, `genres[]`, `urls[]`, `description`, `discography[]`, `sources[]`, `email`, `phone`.

U kapely platí:

- `id` je jedinečné ID konkrétního profilu.
- `identity_id` je společné ID doložené identity napříč samostatnými profily historických názvů téže kapely. Při doloženém přejmenování mají profily vlastní `id`, ale stejné `identity_id`.
- Pokud neexistuje doložený další profil téže kapely, `identity_id` se rovná `id`.
- Pouhá personální návaznost nebo sdílení členů nestačí ke sdílení identity. Nová kapela založená odchodem části členů má vlastní identitu, pokud není doloženo, že jde o pokračování původní kapely.
- Při nejistotě identity profily neslučuj a ponech samostatná `identity_id` do ověření.

- **Místo:** `type`, `id`, `name`, `city`, `country`, `address`, `gps`, `urls[]`, `description`, `sources[]`.
- **Akce:** `tour_id`, `type`, `id`, `name`, `date`, `city`, `country`, `venue_id`, `price`, `bands[]`, `description`, `urls[]`, `sources[]`. `tour_id` je první pole objektu; obsahuje `null`, pokud akce není součástí turné, jinak ID turné jako řetězec.
- **Turné:** položka v jediném souboru `jsons/_tour.json`; každá položka obsahuje pouze `id`, `name` a `stops[]`, kde jsou přímo číselná ID samostatných eventů.

Objekt `description` má pole `period` a `text`. Položky `urls[]` mají `type` a `url`. Položky `sources[]` mají `url` a `note`. Diskografie kapely je přímo v `discography[]`; každá položka zachovává strukturu podle vzoru kapely. Program akce je v `bands[]`; každá položka propojuje kapelu přes její `id` a může obsahovat pořadí a doložené časy vystoupení.

## Názvy aktivních souborů

Přípona `.json.example` označuje pouze vzor. Aktivní datové záznamy patří do `data/seed_priprava/jsons/` a používají následující podobu názvů, odvozenou od skutečných souborů:

- Kapela: `band_<slug>_<id>.json`, například `band_rozpor_00001.json`.
- Místo: `venue_<slug>_<id>.json`, například `venue_areal_hasicskeho_hriste_vitka_00001.json`.
- Akce: `<datum>_<slug>_<id>.json`, například `2026-07-04_brnenecfest-xxv-aneb-punkovej-klystyr_00001.json`.
- Turné: společný soubor `jsons/_tour.json`.

Slug je čitelná normalizovaná část názvu bez diakritiky; stabilní ID se přiděluje podle aktuální evidence a nesmí se svévolně měnit. Název souboru musí odpovídat typu záznamu, jeho názvu, datu (u akce) a ID uvnitř JSON.

## Zdroje, vazby a bezpečnost

Každý zdroj má samostatný profil v `jsons/source/source_*.json`; jeho klíč a relativní cesta jsou uvedeny v mapě `sources` společného `jsons/_index.json`. Entita zároveň obsahuje `sources[]` s konkrétní důkazní URL a poznámkou, které údaje nebo vazby zdroj dokládá. Obecná domovská stránka se nepoužívá, pokud existuje konkrétnější stránka.

Vazba akce–místo je v aktuálním vzoru vedena přes `venue_id`; vazba akce–kapela přes `bands[].id`. Vazba turné–zastávka je vedena obousměrně: ID eventu je v poli `stops[]` souboru `_tour.json` a event profil obsahuje na prvním místě `tour_id` (ID turné, nebo `null`). Obě strany musí přesně souhlasit; jeden event může patřit nejvýše do jednoho turné. Datum, název, místo a účinkující se v turné neduplikují, ale čtou se z profilu eventu. ID musí odpovídat existujícím záznamům. Nepropojuj entity jen podle podobnosti názvu, města nebo data.

Přípona `.json.example` znamená, že soubor není aktivním záznamem a nesmí být načítán ani importován jako seed. Aktivní záznamy jsou pouze v adresáři `jsons/`. Pracovní seed se nikdy automaticky neimportuje do produkce.

Tyto tři vzory vycházejí z reálných záznamů; jejich konkrétní obsah je pouze ukázkový. Při výzkumu se zapisují výhradně ověřené údaje, zachovávají se existující ID a vazby a nic se nedoplňuje odhadem.


## Centrální indexy – povinné pravidlo práce

Typové indexy jsou autoritativní registry seed dat:

- `jsons/_index_band.json` – centrální registr kapel;
- `jsons/_index_venue.json` – centrální registr klubů a míst;
- `jsons/_index_event_YYYY.json` – centrální registr akcí pro příslušný rok YYYY.

Před založením entity vždy nejdříve prohledej příslušný index a existující profily. Při doplnění existující entity zachovej její ID a soubor. Při založení nové entity vytvoř profil a současně aktualizuj příslušný typový index; akci zařaď do indexu podle roku jejího data. Aktualizuj také společný `_index.json` a podle potřeby čítače a stav.

Po každé změně ověř obousměrnou integritu: každá položka indexu odkazuje na existující profil se shodným ID a každý profil je uveden v odpovídajícím indexu. U akcí musí souhlasit rok v názvu ročního indexu, jeho poli `year` a datu akce. Chybějící profil ani indexovou položku nemaž automaticky bez ověření příčiny.

## Vzory jsou závazným schématem

Při tvorbě nebo úpravě profilu vycházej z odpovídajícího souboru `.json.example` v tomto adresáři a z jeho popisu. Zachovej přesné názvy polí, datové typy, vnořené objekty a pole. Nevymýšlej další pole, nepřejmenovávej existující pole a neměň jejich typy. Volitelné neznámé údaje ponechávej podle vzoru jako `null` nebo prázdné pole. Pokud je nutná změna schématu, musí se nejprve promítnout do vzoru a dokumentace; teprve potom do aktivních profilů.


## Autoritativní stav výzkumu a čítače

Jediným zdrojem aktuálního checkpointu je `jsons/source/_research-progress.md`. Při pokračování výzkumu načti tento JSON; `docs/research-progress.md` je pouze archiv a `research/artist-network/README.md` podpůrný archiv rešerší. Rozpory rozhoduje JSON checkpoint. Tento řídicí soubor není běžný důkazní zdroj a nezapisuje se do mapy `sources` v `_index.json`.

`jsons/_counters.json` je autoritativní evidence dalších ID. Před každým novým profilem načti příslušný čítač; neodvozuj ID z počtu souborů. Čítač aktualizuj současně s profilem a oběma indexy. Po zápisu ověř jedinečnost ID a návaznost čítače. Při nesouladu nejprve proveď audit a nikdy čítač nesnižuj odhadem.
