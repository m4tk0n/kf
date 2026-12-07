# K&F – datová struktura

Tento dokument zachycuje dosud schválená pravidla ukládání dat K&F. Cesty jsou uváděny relativně k adresáři `/data/`.

## Společná pravidla ID

- Entity mají vlastní číselné řady: band/účinkující (`b`), event (`e`), venue (`v`) a tour (`t`).
- ID má vždy přesně šest číslic.
- `000000` je rezervováno pro ukázkový záznam (`example`).
- První běžný záznam každé entity má ID `000001`.
- ID je identifikátor entity; název souboru je pouze její čitelná část.

## Požadavky pro budoucí migraci do MySQL

Všechny JSON soubory musí být navrženy tak, aby jejich obsah bylo možné později převést do relační databáze MySQL bez nutnosti zásadně měnit datový model nebo ručně opravovat data.

Při návrhu JSON se proto dodržují tato pravidla:

- **Stabilní identifikátory:** každá entita má vlastní jednoznačné ID. ID se ukládá jako řetězec, aby zůstaly zachované úvodní nuly (například `"000001"`).
- **Jednoznačné vazby:** vztahy mezi entitami se zapisují pomocí ID, nikdy pouze pomocí názvu. Odkazované ID musí odpovídat existující entitě.
- **Samostatné atributy:** každá informace má vlastní pojmenované pole. Neslučovat několik různých údajů do jednoho textu, pokud mají být později samostatně vyhledatelné nebo filtrovatelné.
- **Stabilní datové typy:** stejné pole má ve všech souborech stejný typ. Text je řetězec, číselná hodnota číslo, příznak boolean a seznam pole JSON.
- **Datumy:** úplná data zapisovat ve formátu `YYYY-MM-DD`. Neznámé datum nevyplňovat smyšlenými hodnotami. Částečně známá data musí být reprezentována jednoznačně a konzistentně tak, aby šla bezpečně převést do databáze.
- **Neznámé hodnoty:** používat `null`, pokud hodnota není známa nebo není k dispozici. Nezaměňovat neznámou hodnotu za prázdný řetězec, nulu nebo `false`.
- **Více hodnot:** seznamy, například žánry nebo zastávky turné, ukládat jako JSON pole. Při migraci se mohou převést do samostatných relačních tabulek.
- **Žádné proměnlivé názvy polí:** názvy klíčů musí být stabilní; nepoužívat názvy kapel, roky nebo jiné hodnoty jako názvy vlastností objektu.
- **Jednotný formát:** používat UTF-8, platný JSON, dvojité uvozovky, bez komentářů a bez koncových čárek.
- **Oddělení dat a souborové organizace:** adresáře a názvy souborů slouží k organizaci JSON souborů. Nejsou náhradou za ID ani za vazby uvnitř dat.
- **Bez duplicitních autoritativních údajů:** stejná vazba nebo informace nemá být uložena na více místech jako nezávisle upravovaná pravda. Pokud je kvůli přehledu někde zopakována, musí být určeno, které místo je autoritativní.
- **Ověřitelnost údajů:** stav ověření a případné zdroje informací musí být strukturované údaje, ne pouze volný text. Konkrétní podoba těchto polí bude stanovena samostatně.

Při návrhu je nutné počítat s tím, že JSON pole obsahující seznamy nebo vnořené objekty se při převodu do relační databáze mohou rozdělit do více tabulek. Například seznam zastávek turné může být v JSON uložen jako pole ID akcí a v MySQL převeden na vazební tabulku. Samotná migrace proto nesmí vyžadovat změnu významu dat.

Cílem je, aby JSON byl přenosným zdrojem dat a MySQL pouze jiným způsobem jejich uložení.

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

### Rozlišení kapel se stejným názvem

Několik různých kapel může používat stejný název (například Selfish nebo Fosgen). Samotný název proto není dostatečný pro určení, zda jde o stejnou kapelu.

- `rok-od` zaznamenává rok vzniku kapely.
- `prvni koncert` zaznamenává datum jejího prvního koncertu.
- Tyto údaje slouží mimo jiné k rozlišení kapel se stejným názvem a k zabránění jejich nechtěnému sloučení do jednoho záznamu.
- Při identifikaci je vhodné porovnat také zemi, město a případně členy kapely.
- Rok vzniku ani datum prvního koncertu nenahrazují jedinečné ID kapely; každá odlišná kapela má vlastní ID.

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
| Datum neznámé | `event/CZ/xxxx/xxxx-xx-xx_000001_nazev.json` |


## Tour – turné

Turné má vlastní ID řady `t`. Samostatné soubory turné se nevytvářejí; všechna data turné jsou uložena přímo v indexu.

Index turné:

```text
index/indext_{yyyy}.json
```

Rok v názvu indexu je rok, kdy turné začalo. Každá položka indexu obsahuje:
- ID turné,
- název turné,
- seznam zastávek jako ID akcí (`event`).

Zastávky jsou tedy odkazy na event ID, nikoliv přímo na venue. Každá akce samostatně uchovává vazby na účinkující a místo konání.

## Indexy

Indexové soubory jsou v adresáři `index/`. Obsahují pouze identifikátor a název záznamu; cestu k datovému JSON souboru lze odvodit z pravidel dané entity.

Běžné položky indexů band, event a venue mají tvar:

```json
{
  "id": "000001",
  "nazev": "Název záznamu"
}
```

Položka indexu turné navíc obsahuje zastávky jako seznam ID akcí:

```json
{
  "id": "000001",
  "nazev": "Název turné",
  "zastavky": ["000101", "000102"]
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
