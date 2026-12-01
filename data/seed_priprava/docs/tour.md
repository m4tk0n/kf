# K&F – společný soubor turné

Turné je nadřazený celek, který sdružuje více samostatných koncertních akcí. Každá zastávka zůstává plnohodnotným eventem ve vlastním profilu.

## Umístění a struktura

Všechna turné jsou uložena společně v jediném souboru:

`data/seed_priprava/jsons/_tour.json`

Soubor obsahuje JSON pole. Každá položka má pouze tři klíče:

- `id` – stabilní číselné ID turné;
- `name` – doložený společný název turné;
- `stops` – pole číselných ID samostatných eventů.

Příklad:

```json
[
  {
    "id": "00001",
    "name": "Punk na výletě 2026",
    "stops": ["00042", "00043", "00044"]
  },
  {
    "id": "00002",
    "name": "Ať je na co vzpomínat tour 2026",
    "stops": ["00051", "00052"]
  }
]
```

## Pravidla

- Každé turné je jedna položka v `_tour.json`; nevytvářej samostatné soubory pro jednotlivá turné.
- Každá položka obsahuje pouze `id`, `name` a `stops`. Nepřidávej `type`, `description`, `urls`, `sources` ani další pole.
- ID turné přiděluj z čítače `tour` v `jsons/_counters.json`. ID neodvozuj z počtu položek a při změně názvu je neměň.
- Každá hodnota v `stops[]` je číselné ID samostatného eventu a musí existovat v příslušném ročním event indexu.
- Datum, město, místo, line-up, časy, pořadatelé a další údaje zastávky se načítají z profilu eventu. V `_tour.json` se neduplikují.
- Hosté, předkapely, pořadí účinkujících a časy zůstávají u konkrétního eventu.
- Zastávky řaď chronologicky podle dat v event profilech. U neznámých dat zachovej pouze doložené pořadí; nic neodhaduj.
- Jedno event ID se v rámci stejného turné nesmí opakovat.
- Turné založ pouze tehdy, když společné turné dokládá kapela nebo pořadatel. Podobné názvy koncertů ani opakování kapely ve více městech samy o sobě nestačí.
- Soubor `_tour.json` není součástí mapy `tours` v `_index.json`; samostatný typový index turné se nezavádí.
- Při přidání turné aktualizuj `_tour.json` a čítač `tour` v jedné změnové dávce. Po zápisu ověř jedinečnost ID, existenci všech event ID a absenci duplicitních zastávek.
- Existující turné nemigruj ani nemaž automaticky. Před případnou migrací proveď samostatný audit, aby se neztratily žádné vazby.
- Nic se neimportuje do produkce.
