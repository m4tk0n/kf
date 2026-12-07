# K&F – datová struktura

Tento dokument zachycuje dosud schválená pravidla ukládání dat K&F. Cesty jsou uváděny relativně k adresáři `/data/`.

## Společná pravidla ID

- Entity mají vlastní číselné řady: band/účinkující (`b`), event (`e`), venue (`v`) a tour (`t`).
- ID má vždy přesně šest číslic.
- `000000` je rezervováno pro ukázkový záznam (`example`).
- První běžný záznam každé entity má ID `000001`.
- ID je identifikátor entity; název souboru je pouze její čitelná část.

## Band – kapely a účinkující

Kapely a jednotliví účinkující tvoří jednu společnou entitu `band`.

Formát cesty:

```text
band/{iso2}/{skupina}/{id}_{nazev}.json
```

- `iso2` je dvoupísmenný kód země.
- `skupina` je první písmeno názvu A–Z; názvy začínající číslicí patří do skupiny `#`.
- Diakritika se při určení skupiny normalizuje na základní písmeno.
- Příklad: SPS → `S`, Škwor → `S`, 111. Pivní peruť → `#`.

Příklad:

```text
band/CZ/S/000001_sps.json
band/CZ/#/000002_111-pivni-perut.json
```

## Venue – místa konání

Formát cesty:

```text
venue/{iso2}/{skupina}/{id}_{nazev}.json
```

Používá stejná pravidla země, skupiny A–Z a skupiny `#` jako band.

Příklad:

```text
venue/CZ/O/000001_o2-arena.json
```

## Event – akce

Akce se ukládají podle země konání, roku a měsíce:

```text
event/{iso2}/{yyyy}/{mm}/{yyyy-mm-dd}_{id}_{nazev}.json
```

ID je povinné i při známém kompletním datu. Neznámé části data se zapisují jako `xx`; neznámý rok jako `xxxx`.

| Známá část data | Cesta |
|---|---|
| Rok, měsíc a den | `event/CZ/2026/05/2026-05-15_000001_nazev.json` |
| Rok a měsíc | `event/CZ/2026/05/2026-05-xx_000001_nazev.json` |
| Pouze rok | `event/CZ/2026/xx/2026-xx-xx_000001_nazev.json` |
| Datum neznámé | `event/CZ/xxxx/xx/xxxx-xx-xx_000001_nazev.json` |

Poznámka: u neznámého roku je měsícová složka `xx`, aby odpovídala neznámému měsíci v názvu souboru.

## Tour – turné

Turné má vlastní ID řady `t`. Rok ve složce je rok, kdy turné začalo.

Formát:

```text
tour/{yyyy}/{id}_{nazev}.json
```

Index turné:

```text
index/indext_{yyyy}.json
```

Záznam turné obsahuje:
- ID turné,
- název turné,
- jednotlivé zastávky jako seznam ID akcí (`event`).

Zastávky jsou tedy odkazy na event ID, nikoliv přímo na venue. Každá akce samostatně uchovává vazby na účinkující a místo konání.

## Indexy

Indexové soubory jsou v adresáři `index/`. Obsahují pouze identifikátor a název záznamu; cestu k datovému JSON souboru lze odvodit z pravidel dané entity.

Položka indexu má tvar:

```json
{
  "id": "000001",
  "nazev": "Název záznamu"
}
```

Názvy indexů:

- Band: `index/indexb_{iso2}_{skupina}.json`, například `indexb_CZ_S.json` nebo `indexb_CZ_#.json`.
- Event: `index/indexe_{iso2}_{yyyy-mm}.json`, `indexe_{iso2}_{yyyy-xx}.json` nebo `indexe_{iso2}_xxxx-xx.json`.
- Venue: `index/indexv_{iso2}_{skupina}.json`, například `indexv_CZ_O.json` nebo `indexv_CZ_#.json`.
- Tour: `index/indext_{yyyy}.json`.

Index je vyhledávací katalog. Autoritativní data jsou v samostatných JSON souborech entit.

## Limit počtu souborů

Limit úložiště je 3 000 souborů na adresář. U band a venue zatím používáme pouze členění podle země a počáteční skupiny; další úroveň dělení se nebude přidávat předem. Pokud některý adresář dosáhne limitu, bude nutné navrhnout a schválit další způsob dělení.
