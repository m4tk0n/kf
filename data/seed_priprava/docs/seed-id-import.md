# Stabilní seed ID a bezpečné propojení s produkční databází

Tento dokument stanovuje závazný kontrakt mezi přípravným JSON katalogem a budoucí produkční databází K&F. Řeší identitu záznamů, zachování vazeb, mapování na interní databázová ID, opakovaný import, napojení na starší produkční data a ochranu před nechtěným přepsáním.

**Rozsah této dokumentace:** jde o pravidla pro přípravu seedu a budoucí import. Tento dokument sám o sobě nemění SQL schéma, nespouští migraci, nemění produkční databázi a nepovoluje import. Produkční import zůstává zakázán, dokud nebude samostatně navržen, schválen, implementován a otestován.

## 1. Dvě oddělené identity

Přípravný katalog a produkční databáze používají dvě různá ID, protože každé slouží jinému účelu:

- **Seed ID** je trvalá identita entity v přípravném katalogu. Používají ji JSON záznamy, index a všechny vazby mezi připravovanými entitami.
- **Produkční ID** je interní číselné `id`, které přiděluje databáze po vložení řádku. Používá jej aplikace a produkční cizí klíče.

V aktuálním JSON formátu je kanonickým seed ID pole **`key`**. V produkčních tabulkách bude jeho protějškem samostatný textový sloupec **`seed_id`**.

Nikdy:
- nezapisuj seed ID do produkčního sloupce `id`;
- nepřepisuj existující produkční číselné ID hodnotou ze seedu;
- nepoužívej produkční číselné ID jako identitu v JSON;
- nevytvářej vedle `key` duplicitní JSON pole `id` se stejným významem.

Příklad:

| Položka | Hodnota |
|---|---|
| JSON kapely `key` | `band-stopif` |
| produkční `bands.id` | `184` |
| produkční `bands.seed_id` | `band-stopif` |
| JSON akce `key` | `event-stopif-2026-05-16-brno` |
| produkční `events.id` | `921` |
| produkční `events.seed_id` | `event-stopif-2026-05-16-brno` |

Číselné hodnoty jsou pouze ilustrativní. Skutečné produkční ID vždy přiděluje databáze.

## 2. Pravidla tvorby a životního cyklu seed ID

Každá entita typu band, event, venue a tour musí mít právě jedno neprázdné a stabilní `key`.

Doporučené prefixy:
- `band-` pro kapelu;
- `event-` pro koncert, festivalový ročník nebo samostatnou zastávku;
- `venue-` pro konkrétní fyzické místo;
- `tour-` pro doložené nadřazené turné.

Zbytek ID vytvářej čitelně a deterministicky. Pokud samotný název nestačí k rozlišení, přidej stabilní rozlišující údaj, například město, datum nebo identitu prostoru. Dvě různé entity nesmějí dostat stejné ID, ani když mají stejný název.

Po vytvoření se `key` nemění při:
- opravě názvu, diakritiky nebo interpunkce;
- doplnění země, města, adresy, GPS nebo žánru;
- opravě data či času akce;
- doplnění nebo změně zdrojů;
- změně stavu ověření;
- přesunu záznamu do jiného JSON souboru;
- změně produkčního číselného ID.

Změna samotné identity entity nebo oprava chybně vytvořeného ID je výjimečná řízená migrace. Musí se aktualizovat všechny reference, index a historie změny. Při sloučení duplicit se zvolí jedno kanonické ID, všechny reference se převedou na něj a původní ID se zaznamená jako alias/zrušený identifikátor. Zrušené ID se nikdy znovu nepoužije pro jinou entitu.

Název entity není identifikátor. `_index.json` pouze mapuje `key` na typ a přesný soubor; zdrojem identity zůstává samotný katalogový záznam.

## 3. Které produkční tabulky budou mít `seed_id`

Po samostatném schválení SQL migrace se navrhuje přidat nullable textový sloupec `seed_id` do těchto katalogových tabulek:

| Produkční tabulka | Typ seed entity |
|---|---|
| `bands` | band |
| `events` | event |
| `venues` | venue |
| `events_tour` | tour |

Požadavky na sloupec:
1. Textový typ s dostatečnou délkou; nikoli číselný typ.
2. Povolená hodnota `NULL`, aby stávající produkční záznamy zůstaly beze změny.
3. Unikátní index pro neprázdné hodnoty v rámci příslušné tabulky. Je nutné respektovat konkrétní DBMS a jeho zacházení s více hodnotami `NULL`.
4. Konzistentní znaková sada a kolace, aby porovnávání seed ID nebylo nepředvídatelné.
5. Běžná editace entity v aplikaci nesmí hodnotu `seed_id` měnit.

Jde o cílový návrh, nikoli o tvrzení, že sloupce již v aktuální databázi existují. Před vytvořením DDL se musí znovu načíst aktuální SQL definice a ověřit DBMS, typy, indexy, názvy tabulek a případné novější změny schématu. Tato dokumentace není pokynem k aplikaci migrace na živou databázi.

## 4. Jak se zachovají vazby mezi kapelami, akcemi, místy a turné

Všechny reference uvnitř JSON katalogu používají seed ID (`key`). Při importu se seed ID přeloží na interní číselné ID příslušného produkčního řádku.

| Vazba v seedu | Produkční zápis |
|---|---|
| Event → Band | `event_bands.event_id` + `event_bands.band_id` |
| Event → Venue | `events.venue_id` |
| Tour → Event (zastávka) | `events_tour_events.tour_id` + `events_tour_events.event_id` |

Příklad překladu:

```text
band-stopif                  -> bands.id = 184
event-stopif-2026-05-16-brno -> events.id = 921
venue-melodka-brno           -> venues.id = 37
tour-stopif-spring-2026      -> events_tour.id = 12

event_bands:
  event_id = 921, band_id = 184

events:
  id = 921, venue_id = 37

events_tour_events:
  tour_id = 12, event_id = 921
```

Hodnoty jsou pouze názorné. Importér je nikdy nesmí předpokládat ani natvrdo přebírat.

Z toho plyne zásadní vlastnost: JSON vazby zůstávají stabilní bez ohledu na to, jaká číselná ID databáze přidělí. Pokud se produkční databáze obnoví a interní číselná ID se změní, mapování se znovu sestaví přes `seed_id`; identita seedu ani jeho vazby se tím nezmění.

Zdroje a jejich pracovní metadata zůstávají v přípravném katalogu. Do produkce se nepřidává source tabulka ani další pracovní pole bez samostatného návrhu.

## 5. Povinné pořadí budoucího importu

Import musí nejprve vytvořit koncové entity a teprve poté vazby:

1. Načíst a validovat `_index.json` a příslušné katalogové soubory.
2. Ověřit syntaxi JSON, jedinečnost všech `key`, správný typ souborů, platnost referencí, zdroje a stav schválení.
3. Vyřešit shody s již existujícími produkčními řádky. Automatické propojení je povoleno pouze přes již existující jednoznačné `seed_id`; shoda názvu nestačí.
4. Vložit nebo aktualizovat venues a uložit mapování `venue.key → venues.id`.
5. Vložit nebo aktualizovat bands a uložit mapování `band.key → bands.id`.
6. Vložit nebo aktualizovat events; `venue_id` nastavit až po vyřešení venue mapování.
7. Vložit nebo aktualizovat tours.
8. Vytvořit nebo synchronizovat vazby Event–Band a Tour–Event až poté, co existují obě koncové entity.
9. Ověřit všechny cizí klíče, duplicity, počty vložených/aktualizovaných/vynechaných záznamů a konflikty.
10. Transakci potvrdit pouze tehdy, pokud všechny povinné kontroly projdou. Při chybě provést rollback.

Konkrétní pořadí mezi venues a bands není významově závislé, ale obě skupiny musí být vyřešeny před events a všechny entity před vytvořením vazeb.

## 6. Idempotence a opakované spuštění

Import musí být idempotentní: opakované spuštění stejné dávky nesmí vytvořit kopie entit ani duplicitní vazby.

- Pokud v cílové tabulce existuje řádek se stejným `seed_id`, importér jej identifikuje a aktualizuje pouze podle předem schválených pravidel synchronizace.
- Pokud řádek se seed ID neexistuje, vloží nový řádek a databáze přidělí vlastní číselné `id`.
- Pokud existují dva řádky se stejným seed ID, jde o chybu integrity a import se zastaví.
- Před vložením vazby se ověří unikátnost dvojice cizích klíčů nebo se použije bezpečný upsert.
- Opakovaný import nesmí přepisovat interní číselná ID.
- Chybějící seed záznam nesmí automaticky znamenat smazání produkčního záznamu.
- Každá dávka musí mít protokol s časem, verzí/commitem seedu, počty operací a seznamem chyb a ručních rozhodnutí.

## 7. Napojení na starší produkční záznamy

V produkční DB mohou být záznamy vytvořené ještě před zavedením seed ID. Jejich propojení se provede samostatným kontrolovaným migračním krokem.

Samotná shoda názvu nikdy nestačí:
- **Band:** ověř identitu kapely, zemi a důvěryhodné oficiální profily.
- **Event:** porovnej datum, místo, pořadatele, program a zdrojové doklady.
- **Venue:** porovnej fyzickou adresu, město, provoz a historické období.
- **Tour:** ověř společný název a doloženou posloupnost zastávek.

Jednoznačně ověřenému produkčnímu řádku lze doplnit `seed_id`, aniž se změní jeho číselné `id`. Nejednoznačná shoda zůstane bez mapování a čeká na ruční rozhodnutí. Pokud jde o dvě různé entity, zůstanou oddělené. Dvě fyzické adresy klubu se nesmějí propojit jen kvůli shodnému názvu.

## 8. Konflikty mezi seedem a produkčními editacemi

Před implementací synchronizace musí být definováno, která strana vlastní jednotlivá pole. Import nesmí tiše přepsat změny administrátora nebo uživatelů v produkci.

- Rozdílné hodnoty se zaznamenají jako konflikt, pokud není předem schváleno pravidlo přednosti.
- Pole převzatá ze seedu se aktualizují pouze podle schváleného režimu synchronizace.
- Uživatelské a administrátorské změny se nesmějí bez upozornění ztratit.
- Opravy identity a vazeb se nejprve provedou v seed katalogu a následně promítnou řízeným importem.
- Běžná synchronizace nesmí měnit seed ID.

## 9. Co se do produkce nepřenáší

Bez samostatného návrhu se neimportují:
- výzkumné úkoly, checkpointy a stavové soubory;
- interní poznámky o hledání, dotazech a neúspěšných pokusech;
- kandidáti bez požadovaného ověření a schválení;
- zdrojová metadata a pracovní evidence zdrojů;
- `_index.json` a `_status.json`.

Přenášejí se pouze schválené katalogové údaje a vazby, které mají odpovídající místo v produkčním schématu.

## 10. Kontrolní seznam před povolením importu

Import je zakázán, dokud nejsou splněny všechny podmínky:

- [ ] Je schválena a připravena SQL migrace se `seed_id` pro `bands`, `events`, `venues` a `events_tour`.
- [ ] Databáze vynucuje unikátnost neprázdných seed ID.
- [ ] Aktuální produkční schéma, tabulky a cizí klíče jsou znovu ověřeny.
- [ ] Všechna seed `key` jsou stabilní, neprázdná a jedinečná.
- [ ] Všechny reference v seedu míří na existující entity nebo jsou výslovně označeny jako nevyřešené.
- [ ] Importují se pouze schválené záznamy.
- [ ] Existující produkční záznamy jsou jednoznačně namapované nebo ponechané k ruční kontrole.
- [ ] Import je transakční, idempotentní a podporuje rollback.
- [ ] Jsou otestovány opakovaný běh, konflikty i částečně naplněná databáze.
- [ ] Výsledné vazby a protokol importu jsou ověřeny.

**Dokud nejsou splněny tyto podmínky a uživatel výslovně neschválí samostatnou implementaci a import, produkční import zůstává zakázán.**


## Aktuální umístění a stav přípravného katalogu

Aktivní katalogové JSON soubory, `_index.json` a `_status.json` patří výhradně do `data/seed_priprava/jsons/`. Vzory `.json.example` v `example/` nejsou importovatelná data. Při kontrole dokumentace 1. 12. 2026 obsahoval adresář `jsons/` pouze své README; aktivní katalog tedy zatím není obnoven a neexistují aktuální počty entit. Historické počty v denících nejsou podkladem pro import.

Pořadí budoucího uložení: datové JSON → `_index.json` → kontrola → `_status.json` jako poslední soubor. Tento dokument ani samotná existence stabilních ID import nepovolují.
