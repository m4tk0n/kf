# K&F – datová struktura

Tento dokument zachycuje dosud schválená pravidla ukládání dat K&F. Cesty jsou uváděny relativně k adresáři `/data/`.

## Společná pravidla ID

- Entity mají vlastní prefixy a číselné řady: band/účinkující (`b`), event (`e`), venue (`v`) a tour (`t`).
- Úplné ID má tvar `{prefix}{šestimístné pořadové číslo}{skupinový znak}`. Například `b000107#`.
- Poslední znak je první znak názvu entity převedený na velké písmeno a normalizovaný bez diakritiky; pokud název začíná číslicí nebo jiným znakem mimo A–Z, použije se `#`. Toto pravidlo platí pro band, event, venue i tour.
- Příklady: kapela Hrdinové nové fronty `b000001H`, akce začínající slovem Premiéra `e000001P`, místo Lucerna `v000001L`, turné začínající slovem Rock `t000001R`.
- `000000` je rezervováno pro ukázkový záznam (`example`); i ukázkové ID obsahuje prefix a skupinový znak, například `b000000E`.
- První běžný záznam každé entity má pořadové číslo `000001`.
- Úplné ID se ukládá jako řetězec a používá se beze změny v JSON, indexech, názvech souborů i ve všech vzájemných odkazech.

## Rozdělení údajů mezi JSON a MySQL

K&F používá kombinovaný model: **JSON obsahuje úplné informace o entitách, zatímco MySQL uchovává pouze vybrané základní údaje potřebné pro přehledy, seznamy, filtrování, vyhledávání a vazby v aplikaci.** Údaje, které se zobrazují až v detailu kapely, místa nebo akce, zůstávají pouze v příslušném JSON souboru a do MySQL se nekopírují.

Při návrhu JSON je nutné dodržovat tato pravidla:

- **Stabilní identifikátory:** každá entita má vlastní jednoznačné ID. V JSON se úplné ID ukládá jako řetězec ve tvaru prefix + šest číslic + skupinový znak (například `"b000001H"`).
- **Jednoznačné vazby:** vztahy mezi entitami se zapisují pomocí ID, nikdy pouze pomocí názvu.
- **Samostatné atributy:** každá informace má vlastní pojmenované pole. Neslučovat různé údaje do jednoho textu, pokud mají být samostatně zpracovatelné.
- **Stabilní datové typy:** stejné pole má ve všech souborech stejný typ. Používat řetězce, čísla, boolean, `null` a JSON pole podle významu údaje.
- **Datumy:** úplná data zapisovat ve formátu `YYYY-MM-DD`. Neznámé nebo částečně známé datum nezapisovat jako smyšlené úplné datum.
- **Neznámé hodnoty:** používat `null`, pokud hodnota není známa. Nezaměňovat neznámou hodnotu za prázdný řetězec, nulu nebo `false`.
- **Více hodnot:** seznamy, například žánry, URL, členové nebo zastávky turné, ukládat jako JSON pole nebo strukturované objekty podle jejich povahy.
- **Jednotný formát:** používat UTF-8 a platný JSON, dvojité uvozovky, bez komentářů a bez koncových čárek.
- **Oddělení dat a souborové organizace:** adresáře a názvy souborů slouží k organizaci JSON souborů. Nejsou náhradou za ID ani za vazby uvnitř dat.
- **Ověřitelnost údajů:** stav ověření a zdroje informací budou uloženy strukturovaně. Konkrétní podoba těchto polí bude stanovena samostatně.

### Úloha MySQL

Struktura MySQL je definována SQL soubory v `install/sql/tables/`. Tyto tabulky jsou určeny pro základní údaje a aplikační vazby, nikoliv jako úplná kopie detailních JSON záznamů.

Při návrhu datových souborů je nutné respektovat existující rozdělení tabulek, zejména:

- `countries` a `cities` – číselníky zemí a měst;
- `genres` – číselník žánrů;
- `bands` – základní údaje o kapelách;
- `venues` – základní údaje o místech;
- `events` – základní údaje o akcích;
- `event_bands` – vazba akcí na účinkující;
- `events_tour` a `events_tour_events` – turné a vazba turné na jednotlivé akce.

Při vytváření nebo úpravě JSON struktury se musí rozlišovat, která pole jsou určena pro MySQL a která zůstávají pouze v JSON pro detailní zobrazení. Pole uložená pouze v JSON není nutné násilně převádět na sloupce MySQL.

### Identifikátory při přenosu do MySQL

JSON používá vlastní textová ID ve tvaru prefix + šestimístné pořadové číslo + skupinový znak. Aktuální SQL tabulky používají u hlavních entit celočíselná `AUTO_INCREMENT` ID. Převod proto musí mít jednoznačný způsob mapování JSON ID na databázová ID; nesmí se předpokládat, že jde automaticky o totožné identifikátory. Při importu je nutné zachovat možnost dohledat původní JSON záznam.

Cílem je, aby MySQL obsahovala efektivní základní data pro chod aplikace a JSON zůstal úplným zdrojem detailních informací.

## Zdroje a ověřování v JSON souborech

Každý datový JSON záznam (band, event i venue) obsahuje přímo na nejvyšší úrovni:

- `sources`: pole zdrojů. Může obsahovat libovolný počet položek; každý zdroj má vlastní stabilní ID, název, vydavatele, URL, datum přístupu, typ a poznámku, jaké informace dokládá. Pokud záznam zatím nemá dohledaný zdroj, je pole prázdné, nikoliv vynechané.
- `field_verification`: objekt, ve kterém má každé datové pole vlastní záznam. Klíčem je JSON Pointer cesta k poli (například `/name`, `/urls/web` nebo `/diskografie`). Každý záznam obsahuje `verified` jako boolean a `source_ids` jako pole ID zdrojů, které dané pole dokládají.

Příklad:

```json
{
  "sources": [
    {
      "id": "S1",
      "title": "Název zdroje",
      "publisher": "Vydavatel",
      "url": "https://example.org",
      "accessed_at": "2026-12-07",
      "type": "article",
      "notes": "Které konkrétní údaje zdroj dokládá."
    }
  ],
  "field_verification": {
    "/name": {
      "verified": true,
      "source_ids": ["S1"]
    },
    "/city": {
      "verified": false,
      "source_ids": []
    }
  }
}
```

Pravidla:
- Každé pole datového záznamu musí mít odpovídající položku ve `field_verification`, včetně vnořených polí a položek seznamů; u polí objektů a polí lze evidovat i jejich podřízené cesty.
- `verified: true` znamená, že hodnota je doložena uvedenými zdroji. U interně přidělených identifikátorů může být `source_ids` prázdné.
- `verified: false` znamená, že hodnota zatím není spolehlivě doložena; její přítomnost v JSON neznamená, že je ověřená.
- Každé `source_ids` smí odkazovat pouze na ID existující v poli `sources`.
- Jeden zdroj může dokládat více polí a jedno pole může být doloženo více zdroji.
- Zdroje se ukládají v každém příslušném JSON samostatně, nikoli pouze v centrálním seznamu.
- Nový zdroj se přidá jako další položka pole `sources`; existující zdroje se nepřepisují ani neomezují na jeden odkaz.
- Pokud zdroj potvrzuje pouze obecný údaj (například rok nebo město), nesmí se jím automaticky označit jako ověřený přesnější údaj (například konkrétní den nebo adresní číslo).
- Při změně hodnoty je nutné znovu posoudit její ověření a vazbu na zdroje.

### Rozporná a různě přesná data akcí

U akcí lze na nejvyšší úrovni použít také pole `date_claims`. Slouží k zachování jednotlivých datových tvrzení ze zdrojů, zejména pokud se zdroje rozcházejí nebo uvádějí různou přesnost data.

Každá položka obsahuje:
- `date`: datum nebo jeho známou část; například `1988-12-11`, `1988-12` nebo `1985`;
- `precision`: přesnost tvrzení (`day`, `month` nebo `year`);
- `source_ids`: zdroje, které právě toto tvrzení uvádějí;
- `notes`: vysvětlení kontextu, případně rozdílu oproti jiným tvrzením.

Příklad:
```json
{
  "date_claims": [
    {
      "date": "1986-10-04",
      "precision": "day",
      "source_ids": ["S1"],
      "notes": "Dobový pramen uvádí přesný den."
    },
    {
      "date": "1986-10-05",
      "precision": "day",
      "source_ids": ["S2"],
      "notes": "Jiný pramen uvádí následující den; rozpor zůstává zachován."
    }
  ]
}
```

Pole `datum_od` a `datum_do` představují aktuálně vyhodnocené datum akce. Pokud přesný den není doložen, musí zůstat pouze známá část data (například `1985-xx-xx`); nesmí se doplnit odhadovaný den. Jednotlivá tvrzení v `date_claims` se nepřepisují podle vyhodnoceného data a musí zůstat dohledatelná přes své zdroje. Každé pole v `date_claims` má zároveň vlastní položku ve `field_verification`.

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
band/CZ/S/b000001S_sps.json
band/CZ/#/b000002#_111-pivni-perut.json
```

### Rozlišení kapel se stejným názvem

Několik různých kapel může používat stejný název (například Selfish nebo Fosgen). Samotný název proto není dostatečný pro určení, zda jde o stejnou kapelu.

- `rok-od` zaznamenává rok vzniku kapely.
- `prvni koncert` zaznamenává datum jejího prvního koncertu.
- Tyto údaje slouží mimo jiné k rozlišení kapel se stejným názvem a k zabránění jejich nechtěnému sloučení do jednoho záznamu.
- Při identifikaci je vhodné porovnat také zemi, město a případně členy kapely.
- Rok vzniku ani datum prvního koncertu nenahrazují jedinečné ID kapely; každá odlišná kapela má vlastní ID.

### Historické názvy a samostatná evidence kapel

Samostatný záznam `band` zakládáme pro každý název, pod kterým kapela prokazatelně odehrála alespoň jeden koncert.

- **Doložený koncert je podmínkou samostatného záznamu.** Pouhá existence názvu, zkušební období, personální etapa nebo přejmenování bez doloženého koncertu pod tímto názvem samostatné ID nezakládá.
- Pokud kapela používala několik názvů, ale koncert odehrála až pod jedním z nich, předchozí názvy bez doloženého koncertu uvedeme v popisu výsledné kapely jako její historické či vývojové etapy. Popis chronologicky vysvětlí posloupnost názvů a uvede, pod kterým názvem kapela odehrála první doložený koncert.
- Pokud kapela odehrála koncert pod více různými názvy, každý takový koncertně doložený název dostane vlastní záznam a vlastní ID, i když šlo o krátkodobou sestavu nebo vývojovou etapu téže skupiny.
- U souvisejících záznamů v popisu přirozeně vysvětlíme historickou, personální nebo vývojovou návaznost a uvedeme odkaz na ID související kapely. Pokud je to relevantní, odkazy budou vzájemné.
- Historické souvislosti formulujeme podle konkrétních doložených skutečností. Neoznačujeme dvě kapely za totožné ani jednu za přímého předchůdce druhé, pokud to zdroje nepotvrzují.
- Koncertní činnost pod daným názvem musí být doložitelná zdrojem. Pokud se ji nepodaří ověřit, samostatný záznam zatím nezakládáme; nejistotu lze popsat u souvisejícího záznamu.

Příklad formulace popisu, pokud skupina před prvním koncertem změnila několik názvů:

> Skupina během svého vzniku prošla několika názvovými etapami. Zpočátku používala názvy Jméno 1 a Jméno 2. Později přijala název Jméno 3, pod kterým odehrála svůj první doložený koncert. Předchozí názvy představují vývojové etapy skupiny, nikoliv samostatné koncertně doložené kapely.

Formulace se vždy přizpůsobí konkrétní historii a pramenům; uvedený text je pouze ilustrační.

## Venue – místa konání

Formát cesty:

```text
venue/{iso2}/{skupina}/{id}_{nazev}.json
```

Používá stejná pravidla země, skupiny A–Z a skupiny `#` jako band.

Příklad:

```text
venue/CZ/O/v000001O_o2-arena.json
```

## Event – akce

Akce se ukládají podle země konání, roku a měsíce:

```text
event/{iso2}/{yyyy}/{mm}/{yyyy-mm-dd}_{id}_{nazev}.json
```

ID je povinné i při známém kompletním datu. Neznámé části data se zapisují jako `xx`; neznámý rok jako `xxxx`.

| Známá část data | Cesta |
|---|---|
| Rok, měsíc a den | `event/CZ/2026/05/2026-05-15_e000001N_nazev.json` |
| Rok a měsíc | `event/CZ/2026/05/2026-05-xx_e000001N_nazev.json` |
| Pouze rok | `event/CZ/2026/xx/2026-xx-xx_e000001N_nazev.json` |
| Datum neznámé | `event/CZ/xxxx/xxxx-xx-xx_e000001N_nazev.json` |

## Tour – turné

Turné má vlastní ID řady `t`. Samostatné soubory turné se nevytvářejí; všechna data turné jsou uložena přímo v indexu.

Index turné:

```text
index/indext_{yyyy}.json
```

Rok v názvu indexu je rok, kdy turné začalo. Každá položka indexu obsahuje:
- úplné ID turné,
- název turné,
- seznam zastávek jako úplná ID akcí (`event`).

Zastávky jsou tedy odkazy na event úplná ID, nikoliv přímo na venue. Každá akce samostatně uchovává vazby na účinkující a místo konání.

## Indexy

Indexové soubory jsou v adresáři `index/`. Obsahují pouze identifikátor a název záznamu; cestu k datovému JSON souboru lze odvodit z pravidel dané entity.

Položky indexů band, event a venue mají stejnou strukturu; hodnota `id` vždy obsahuje správný prefix entity a skupinový znak:

```json
{
  "id": "b000001N",
  "nazev": "Název záznamu"
}
```

Položka indexu turné navíc obsahuje zastávky jako seznam ID akcí:

```json
{
  "id": "t000001N",
  "nazev": "Název turné",
  "zastavky": ["e000101A", "e000102B"]
}
```

Názvy indexů:

- Band: `index/indexb_{iso2}_{skupina}.json`, například `indexb_CZ_S.json` nebo `indexb_CZ_#.json`.
- Event: `index/indexe_{iso2}_{yyyy-mm}.json`, `indexe_{iso2}_{yyyy-xx}.json` nebo `indexe_{iso2}_xxxx-xx.json`.
- Venue: `index/indexv_{iso2}_{skupina}.json`, například `indexv_CZ_O.json` nebo `indexv_CZ_#.json`.
- Tour: `index/indext_{yyyy}.json`.

Indexy band, event a venue jsou vyhledávací katalogy; autoritativní data těchto entit jsou v samostatných JSON souborech. U turné je index `indext_{yyyy}.json` zároveň jediným úložištěm záznamů turné včetně jejich zastávek.

## Limit počtu souborů

Limit úložiště je 3 000 souborů na adresář. U band a venue zatím používáme pouze členění podle země a počáteční skupiny; další úroveň dělení se nebude přidávat předem. Pokud některý adresář dosáhne limitu, bude nutné navrhnout a schválit další způsob dělení.
