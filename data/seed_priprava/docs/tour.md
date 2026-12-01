# K&F – struktura záznamů turné

Tento dokument stanovuje datový model turné v pracovní seed databázi. Turné je samostatná nadřazená entita; jednotlivé koncerty/zastávky zůstávají samostatnými eventy.

## Umístění a identifikace

- Každé turné má vlastní JSON soubor v `data/seed_priprava/jsons/tour/`.
- Název souboru: `tour_<slug>_<ID>.json`.
- `ID` je číselný řetězec přidělený z `jsons/_counters.json`, položky `tour`. Nikdy jej neodvozuj z počtu souborů.
- Profil má `type: "tour"`, vlastní `id` a společný doložený `name`.
- Cestu souboru a stabilní textový klíč turné eviduj v mapě `tours` v `jsons/_index.json`.
- Každý soubor obsahuje jeden JSON objekt, nikoli pole objektů.

## Zastávky – jediná vazba na koncert

Pole `stops` je seznam objektů, z nichž každý obsahuje pouze `event_id`:

```json
"stops": [
  { "event_id": "00042" },
  { "event_id": "00043" }
]
```

- `event_id` je číselné ID existujícího samostatného eventu.
- Nepřidávej do zastávky datum, `event_key`, název koncertu, název turné, město, zemi, místo, line-up, časy ani jiné kopírované údaje.
- Datum a veškeré podrobnosti zastávky se načítají z profilu eventu podle `event_id`.
- Pokud přesné datum koncertu není známé, zůstává neznámé v event profilu. Záznam zastávky se přesto skládá pouze z `event_id`; žádné `null` datum se do něj nepřidává.
- Zastávky řaď podle data v propojených event profilech. U eventů bez známého data zachovej pouze doložené pořadí; pořadí neodhaduj.
- Každé `event_id` musí být dohledatelné v příslušném `_index_event_YYYY.json` a jeho profil musí mít `type: "event"`.

## Samostatnost eventů a pravidla propojení

- Každá zastávka je plnohodnotný samostatný event se svým vlastním ID a profilem.
- Hosté, předkapely, pořadí účinkujících a časy se evidují u konkrétního eventu; nepřenášej je automaticky na ostatní zastávky turné.
- Eventy se neslučují do jednoho záznamu turné a jejich profily se nekopírují do profilu turné.
- Zpětný odkaz z eventu na turné se zatím nevytváří.
- Podobné názvy koncertů nebo opakování stejné kapely ve více městech samy o sobě nedokládají turné. Turné založ jen při doloženém společném turné od kapely či pořadatele.

## Profil turné

Profil turné používá společné údaje o turné, nikoli údaje jednotlivých zastávek. Doporučený tvar:

```json
{
  "type": "tour",
  "id": "00001",
  "name": "Punk na výletě 2026",
  "description": {
    "period": "2026",
    "text": null
  },
  "urls": [],
  "stops": [
    { "event_id": "00042" },
    { "event_id": "00043" }
  ],
  "sources": []
}
```

Pole `description` používá `period` a `text`; položky `urls[]` mají `type` a `url`; položky `sources[]` mají `url` a `note`. Uváděj pouze doložené údaje. Pokud se skutečný vzor profilu turné později rozšíří nebo upraví, aktualizuj současně tento dokument, metodiku výzkumu a příkladovou dokumentaci.

## Zápis a kontrola integrity

Při založení nebo změně turné:

1. Načti `_index.json`, `_counters.json` a všechny příslušné roční event indexy.
2. Ověř, že turné ani jeho zastávky už nejsou v katalogu zapsané.
3. Přiděl nové ID podle čítače `tour`.
4. Ulož profil do `jsons/tour/`, přidej stabilní klíč a cestu do mapy `tours` v `_index.json` a aktualizuj čítač ve stejné změnové dávce.
5. Ověř, že každý `event_id` existuje, odkazuje na event a neobsahuje duplicitní zastávku.
6. Ověř chronologické pořadí podle dat eventů; neznámá data nedoplňuj odhadem.
7. Seed zůstává v `data/seed_priprava/`; nic se neimportuje do produkce.

