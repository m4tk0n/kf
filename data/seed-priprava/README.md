Budu se řídit vzorovými JSON soubory v `json/_examples/`; jejich struktura je závazným vzorem pro seed data i validator.

# K&F – autoritativní seed úložiště

Tento adresář je jediným pracovním domovem všech seed JSON dat, výzkumných zdrojů, indexů, čítačů a stavu výzkumu. Je zdrojem pravdy pro další výzkum a přípravu seedu.

**Produkční databáze se tímto úložištěm nemění. Import do produkce je zakázán, dokud nebude výslovně a samostatně schválen.**

## 1. Struktura

```text
data/seed-priprava/
├── README.md
├── counters.json
├── status.json
└── json/
    ├── band/
    │   ├── <iso2>/
    │   │   ├── #/
    │   │   └── a/ ... z/
    ├── venue/
    │   ├── cz/
    │   ├── sk/
    │   └── <iso2>/
    ├── event/
    │   ├── cz/
    │   │   └── <yyyy>/
    │   │       ├── 01/ ... 12/
    │   │       └── #/
    │   ├── sk/
    │   │   └── <yyyy>/
    │   │       ├── 01/ ... 12/
    │   │       └── #/
    │       └── #/
    ├── index/
    │   ├── indext.json
    │   ├── indexb_<iso2>_<letter-or-#>.json
    │   ├── indexv_<iso2>.json
    │   └── indexe_<iso2>_<yyyy>.json
    ├── source/
    │   ├── venue/
    │   └── event/
```

Ukázkové entity jsou výhradně v `json/_examples/` a nikdy se nepočítají jako ostrá data. První ostré záznamy začínají ID `000001`.

## 2. ID – jednotné pravidlo

- Každá entita má ID jako řetězec přesně šesti číslic: `000001`, `000002`, …
- Platí pro čtyři katalogové entity: kapelu, venue, event a tour. Source je důkazní záznam, nikoli katalogová entita, a nemá vlastní ID ani žádné pole `key`.
- `000000` je vyhrazeno výhradně pro ukázkové záznamy. Nikdy se nepřidělí skutečné entitě.
- Číslování ostrých záznamů začíná od `000001`.
- ID je jedinečné v rámci typu entity, stabilní a po přidělení se nikdy nemění.
- ID se nepřiděluje podle počtu souborů ani odhadem. Vždy se načte příslušný čítač.
- V JSON se ID ukládá jako text, nikoli jako číslo, aby se neztratily úvodní nuly.
- Stejné číselné ID může existovat u různých typů entit, protože každý typ má vlastní čítač.

## 3. Názvy a cesty souborů

Všechny cesty níže jsou relativní ke kořeni `data/seed-priprava/json/`.

### 3.1 Kapely

`band/<iso2>/<letter-or-#>/<id>_<slug>.json`

Příklady:
- `band/cz/s/000001_sps.json`
- `band/cz/t/000123_the-fialky.json`
- `band/sk/#/000124_123-punk.json`

Nejprve se použije dvoupísmenný ISO 3166-1 alpha-2 kód ověřené země původu kapely (malými písmeny). Teprve uvnitř této země se soubor zařadí do podsložky podle prvního znaku kanonického zobrazovaného názvu: po odstranění diakritiky a převodu na malá písmena; členy názvu The/Die/Los se neodstraňují. Nealfabetický začátek patří do `#/`. Název souboru tvoří šestimístné ID, podtržítko a normalizovaný slug kanonického názvu. Pořadí je vždy `id_slug`. ISO2 označuje ověřenou zemi původu, nikoli zemi aktuálního působení. Není-li země původu ověřena, ISO2 se nesmí domýšlet a kapela se zatím nezařadí do ostré adresářové struktury; zůstane v pracovním seznamu k ověření.

### 3.2 Venue

`venue/<iso2>/<id>_<slug>.json`

Příklady:
- `venue/cz/000000_melodka.json`
- `venue/sk/000125_collosseum-club.json`

ISO2 určuje zemi fyzického místa. Město a adresa jsou samostatná pole v JSON. Pokud zemi nelze doložit, nepoužívat smyšlený kód ani ji nezařazovat do nesprávné země.

### 3.3 Event

Adresářová struktura rozděluje akce podle země, roku a měsíce, aby se ani při více než 3 000 akcích za rok nehromadily tisíce souborů v jediném adresáři:

- známý rok a měsíc: `event/<iso2>/<yyyy>/<mm>/`;
- známý rok, neznámý měsíc: `event/<iso2>/<yyyy>/#/`;
- neznámý rok: `event/<iso2>/#/`.

Název souboru je vždy `<date>_<id>_<slug>.json`; `slug` vychází z názvu akce (`title`) a nikdy neobsahuje město konání. Město se ukládá výhradně do samostatného pole `city`. Příklady:
- `event/cz/2022/10/2022-10-29_000000_sps-jsme-v-hajzlu-tour-2022.json`
- `event/sk/2002/07/2002-07-20_000123_punk-island-vol-1.json`
- `event/cz/1988/12/1988-12-xx_000124_nazev-akce.json`
- `event/cz/1988/#/1988-xx-xx_000125_nazev-akce.json`
- `event/cz/#/xxxx-xx-xx_000126_nazev-akce.json`

Datum je vždy zachováno v názvu. Neznámé části data se zapisují malými písmeny `xx`; nevynechávají se a nenahrazují odhadem. Měsíční adresář je dvoumístný (`01` až `12`). U vícedenní akce rozhoduje doložený měsíc a datum začátku. Země je zemí konání akce. Neznámý rok se ukládá do společného `event/#/`, nikoli do smyšlené země. `title` obsahuje pouze vlastní název akce; nepřipojuje se k němu město ani název místa konání. Město je pouze v `city` a místo je určeno přes `venue_id` (případné `venue_name` je jen zobrazovací údaj). Ani slug názvu souboru nesmí obsahovat město. U zastávek téhož turné se stejným `title` rozlišují soubory datem a ID, nikoli městem.

### 3.4 Tour

Všechna turné jsou v jediném souboru `index/indext.json`. Každé turné má šestimístné `id`, doložený `name` a pole `stops` obsahující ID samostatných eventů. Turné není náhradou eventů a nevytváří se jen podle podobných názvů nebo opakování kapely.

Vazba je obousměrná:
- event má `tour_id` (nebo `null`);
- ID eventu musí být v `stops[]` odpovídajícího turné;
- každý event smí patřit nejvýše do jednoho turné;
- zastávky jsou seřazeny chronologicky podle doloženého data.

Do `stops[]` se ukládají pouze ID, nikoli kopie údajů o datu, městě, venue nebo line-upu.

### 3.5 Source

Profilové `sources[]` jsou výchozí a dostačující evidence bibliografických odkazů: každá položka obsahuje `url` a konkrétní `note`. Pokud zdroj dokládá pouze údaje jedné kapely, venue nebo akce, patří pouze do `sources[]` příslušného profilu; samostatný source JSON se pro něj nevytváří.

Samostatný source JSON se ukládá pouze pro sdílený důkaz, který propojuje více entit nebo dokládá konkrétní vztah mezi nimi (například plakát či archivní záznam s akcí, místem a line-upem). Ukládá se jednou do `source/event/` nebo `source/venue/` podle hlavního kontextu důkazu. Obsahuje `type`, `title`, `url`, `domain`, `reliability`, `note` a `links[]`; každá položka `links[]` obsahuje `entity_type`, šestimístné `id` a `fields[]`. Jeden sdílený source JSON může přes `links[]` doložit více kapel, venue a eventů. Profilové `sources[]` na něj mohou odkazovat, ale nikdy samy o sobě nezakládají povinnost vytvářet source JSON. Adresář `source/band/` se nepoužívá.

## 4. Indexy

Indexy jsou autoritativní rozcestníky. Všechny cesty `file` jsou relativní ke kořeni `json/`.

- `index/indexb_<iso2>_<letter>.json`: kapely dané země a počátečního písmene.
- `index/indexb_<iso2>_#.json`: kapely dané země s nealfabetickým začátkem.
- `index/indexv_<iso2>.json`: venue dané země.
- `index/indexe_<iso2>_<yyyy>.json`: eventy dané země a roku.
- `index/indext.json`: jediný registr turné včetně jejich zastávek.

Index kapel a venue obsahuje `type` a `items[]`; každá položka obsahuje `id` a `file`. Event index navíc obsahuje `country_code` a `year`. Indexové soubory používají následující tvar:

```json
{
  "type": "band_index",
  "country_code": "CZ",
  "letter": "s",
  "items": [
    { "id": "000123", "file": "band/cz/s/000123_sps.json" }
  ]
}
```

```json
{
  "type": "venue_index",
  "country_code": "CZ",
  "items": [
    { "id": "000045", "file": "venue/cz/000045_melodka.json" }
  ]
}
```

```json
{
  "type": "event_index",
  "country_code": "CZ",
  "year": 2026,
  "items": [
    { "id": "000078", "file": "event/cz/2026/2026-07-04_000078_brnenecfest.json" }
  ]
}
```

`index/indext.json` je JSON pole objektů turné ve formátu `id`, `name`, `stops`; neobsahuje další kopie údajů o zastávkách.

Indexy nesmějí obsahovat ukázkové záznamy s ID `000000`.

Při přesunu nebo přejmenování profilu se musí v jedné změnové dávce aktualizovat jeho index. Každý profil musí být indexován právě jednou a každý indexovaný soubor musí existovat a mít shodné ID a typ. Neznámá země se nesmí zařadit pod CZ/SK jen kvůli městu nebo místu koncertu.

## 5. counters.json a status.json

`counters.json` je jediný zdroj dalších ID. Obsahuje čítače `band`, `venue`, `event` a `tour`. Čítač znamená poslední přidělené ostré ID; při prázdném katalogu je `0`. Při založení další entity se zvýší o jedna a výsledek se uloží jako šestimístný řetězec do entity. Ukázkové ID `000000` čítač neovlivňuje.

`status.json` uchovává stav a checkpoint výzkumu: aktivní větev, poslední dokončenou jednotku, další konkrétní krok, otevřené otázky, datum aktualizace, počty entit a potvrzení, že produkční import nebyl proveden. Aktualizuje se až po ověření a uložení celé pracovní dávky.

## 6. Datová pravidla a kvalita

- Zobrazované názvy zachovávat v původním správném zápisu a s diakritikou.
- Neznámé hodnoty zapisovat jako `null`, prázdné pole nebo vynechané volitelné pole podle typu pole. Nikdy nevymýšlet náhradní hodnotu.
- Zemi ukládat jako ISO 3166-1 alpha-2, pokud je ověřena.
- URL musí vést na konkrétní stránku dokládající údaj; obecný web použít jen tehdy, pokud konkrétní stránka neexistuje.
- Každý důležitý údaj a každá vazba musí mít důkaz. Zdroj musí skutečně podporovat uvedené pole nebo vazbu.
- Rozlišovat ohlášenou účast od skutečně odehraného vystoupení. Plakát dokládá oznámený program, nikoli automaticky uskutečnění.
- U eventu zapsat celý dohledaný program. Ukázkové soubory mohou být záměrně zkrácené, ale ostré eventy nesmějí vynechat doložené účinkující.
- Kapely s doloženými historickými názvy a odlišnými etapami se vedou samostatně. `identity_id` sdílet pouze při doložené kontinuitě.
- U kapel se nevede pole `members`; všichni současní i bývalí členové, období členství, změny sestavy a související personální historie patří výhradně do pole `description`.
- `status` u kapely vyjadřuje její doložený současný stav: `active` (aktivní), `inactive` (neaktivní bez potvrzeného ukončení), `hiatus` (dočasně přerušená činnost), `disbanded` (ukončená činnost). `end_year` je rok definitivního ukončení; při ostatních stavech nebo neznámém roce je `null`. Pole profilových odkazů `bandzone_url`, `spotify_url`, `instagram_url`, `youtube_url`, `bandcamp_url` a `discogs_url` obsahují URL konkrétního profilu, jinak `null`.
- Diskografie patří přímo do profilu kapely; každá položka má `year`, `title`, `format`, `reissue`.
- Stejná budova může obsahovat více samostatných venue. Klub a kulturní dům neslučovat bez důkazu, že jde o totožný prostor.
- Při přestěhování téhož klubu na jinou fyzickou adresu zůstává venue jedním záznamem. Aktuální adresa patří do `address`; historické adresy a období výhradně do `description`, ve formátu `YYYY–YYYY, Ulice číslo` nebo `Od YYYY, Ulice číslo`. V těchto historických řádcích se město neuvádí, protože je v samostatném poli `city`. Přesun akce na fotbalové hřiště nebo jiné dočasné místo není přestěhováním venue; jde o samostatné místo konání eventu. Event se propojí s místem, kde se skutečně konal.
- Každý event má samostatný profil; festivalové ročníky a zastávky turné se neslučují do jednoho záznamu.

### 6.1 Velikost a obsah JSON souborů

- Jeden katalogový záznam zůstává v jednom samostatném JSON souboru: jedna kapela, jedno venue, jeden event nebo jedno turné = jeden soubor.
- Soubor o velikosti přibližně 100 KB je přijatelný a sám o sobě není důvodem k rozdělení profilu.
- Orientační interní hranice: do 20 KB běžná velikost; 20–100 KB bez problému; 100–250 KB sledovat obsah; 250–500 KB prověřit možnost zjednodušení; nad 500 KB zvážit úpravu struktury. Jde o provozní doporučení K&F, nikoli limity GitHubu.
- Profily kapel, venue ani eventy nerozdělovat jen kvůli dosažení určité velikosti. Přednost má úplnost a konzistence údajů.
- Description má být věcný a přiměřeně stručný, ale nesmí se kvůli úspoře místa vypustit doložená historie, členové kapel ani historické adresy venue.
- Zdroje ukládat samostatně do `json/source/`; do profilů vkládat reference a stručné vysvětlení, co dokládají, nikoli celé kopie článků.
- Fotografie, plakáty a další binární soubory nevkládat jako data do JSON; ukládat pouze ověřené URL.
- Diskografii a další opakující se údaje ukládat strukturovaně, bez zbytečného opakování stejných informací.
- Vazby vyjadřovat ID souvisejících entit, nikoli kopírováním jejich celých profilů.

## 7. Povinný pracovní postup

Před každým zápisem:
1. Načti tento README, `counters.json`, `status.json` a relevantní indexy.
2. Při vytvoření každého nového souboru vždy vypiš uživateli jeho přesnou cestu a název relativně od `json/` (například `event/cz/2026/01/2026-01-15_000123_nazev.json`). Prefix `data/seed-priprava/` vynechávej, prefix `json/` vždy uváděj.
3. Vyhledej duplicity podle názvu, aliasů, identity, data, města, místa a již existujících vazeb.
4. Ověř primární zdroje a dohledávej nezávislé potvrzení. Samotný snippet vyhledávače nestačí, pokud lze otevřít zdrojovou stránku.
5. Přiděl ID až po potvrzení, že jde o novou entitu.
6. Zapiš profil, source záznamy a všechny vazby; aktualizuj indexy a čítače v jedné konzistentní dávce.
7. Zkontroluj JSON syntaxi, cesty, ID, duplicity, existenci odkazovaných entit, obousměrné vazby a podporu zdroji.
8. Teprve poté aktualizuj `status.json` jako poslední soubor dávky.

Výzkum je rekurzivní do maximálně tří hran od aktuální kořenové entity. Pokračuj podle posledního nedokončeného checkpointu, nic neopakuj a neukončuj větev, dokud nejsou zpracované relevantní návaznosti v rámci limitu.

## 8. Výslovné zákazy

- Nemazat ani nepřepisovat existující záznam jen proto, že se liší název nebo cesta; nejprve auditovat identitu, vazby a historii.
- Neodstraňovat historické koncerty, kapely ani místa kvůli nejistotě; označit nejistotu a dohledat další důkazy.
- Nevytvářet paralelní indexy, čítače nebo konkurenční zdroje pravdy.
- Nepřidělovat ID `000000` skutečné entitě.
- Nezapočítávat ukázky do katalogu.
- Neprovádět produkční import, synchronizaci ani mazání produkčních dat.

## 9. Ukázkové soubory a kontrakt validatoru

Podrobný postup rekurzivního výzkumu je v `RESEARCH.md`. Všechny JSON soubory v `json/_examples/` jsou závaznou strukturální předlohou pro ostrá data i validator. Validator musí rozlišovat tyto typy:

- `band/**`, `venue/**`, `event/**`: jednotlivé profily; povinný `type` odpovídající adresáři a šestimístné textové `id`.
- `source/{event,venue}/**`: pouze sdílené důkazní záznamy propojující více entit; obsahují `type`, `title`, `url`, `domain`, `reliability`, `note` a `links[]`; nemají vlastní `id`. Pro zdroj dokládající jedinou entitu se používá její profilové `sources[]`.
- `index/indexb_*.json`, `index/indexv_*.json`, `index/indexe_*.json`: typové indexy s `type`, `items[]` a položkami `id` + `file`; event index navíc obsahuje `country_code` a číselný `year`.
- `index/indext.json`: JSON pole turné; každá položka má pouze `id`, `name` a `stops[]`.

Ukázkové profily používají ID `000000`, vyhrazené pouze ukázkám. Indexy používají platná nenulová ukázková ID a relativní cesty ve stejném formátu jako ostré indexy; indexové ukázky se nezapočítávají do ostrého katalogu a validator je kontroluje strukturálně, nikoli jako živé odkazy do ostrých dat. Ukázkový event obsahuje kompletní doložený line-up. V žádném JSON záznamu se nepoužívá `key`, `venue_key`, `band_key` ani `entity_key`; všechny vazby se vyjadřují výhradně šestimístnými ID. Struktura ukázek a ostrých souborů musí zůstat shodná.

### 9.1 Účel a režimy validatoru

Validator má pracovat se dvěma oddělenými režimy:

1. **Kontrola ukázkových souborů** – načte pouze `json/_examples/`, ověří syntaxi JSON, strukturu, datové typy, povinné klíče, povolené hodnoty, názvy souborů a lokální pravidla jednotlivých typů. Ukázky jsou testovací fixtures, nikoli součást katalogu. Jejich ID ani cesty se nesmějí započítat do ostrých statistik, čítačů nebo indexů.
2. **Kontrola pracovního katalogu** – načte ostré soubory v `json/band/`, `json/venue/`, `json/event/`, `json/source/` a registry v `json/index/`; navíc načte kořenové `counters.json` a `status.json`. V tomto režimu provede i všechny globální kontroly odkazů, jedinečnosti, indexů, čítačů a vzájemných vazeb.

Režimy neslučovat. Kontrola příkladů nesmí přidávat ani opravovat ostrá data. Validator je pouze kontrolní nástroj: nesmí automaticky přepisovat, přejmenovávat, přesouvat ani mazat JSON soubory, měnit ID, doplňovat odhadnuté hodnoty, aktualizovat čítače nebo importovat cokoli do produkce. Opravy vypíše jako konkrétní chyby s cestou, JSON cestou/klíčem a vysvětlením.

### 9.2 Společná pravidla JSON

- Každý soubor musí být validní UTF-8 JSON bez duplicitních názvů klíčů. Kořenový typ musí odpovídat typu souboru: profil/source/index je objekt; `index/indext.json` je pole objektů turné.
- JSON nesmí obsahovat komentáře, trailing comma, neplatné escape sekvence ani další text před/za kořenovou hodnotou.
- Klíče jsou case-sensitive. Validator nesmí potichu převádět názvy klíčů, typy hodnot ani formáty.
- Pole `key`, `band_key`, `venue_key`, `event_key`, `tour_key` a `entity_key` jsou zakázaná všude včetně vnořených objektů a polí. Vazby používají výhradně ID.
- ID je vždy řetězec přesně šesti číslic. Číselná hodnota, kratší řetězec, delší řetězec ani prázdná hodnota nejsou platné. `000000` je dovoleno jen v ukázkových profilech a ukázkových vazbách; v ostrém katalogu je zakázáno.
- Validator má rozlišovat povinné klíče od hodnot, které smějí být `null`. Pokud je klíč součástí úplné struktury typu, nesmí být vynechán jen proto, že údaj není známý. `null` není totéž co prázdný řetězec, `[]` nebo chybějící klíč.
- Neznámé nebo nepodporované klíče mají být ve výchozím přísném režimu hlášeny jako schema chyba. Pokud je třeba rozšířit datový model, nejprve se upraví example a tento README; validator se pak přizpůsobí novému kontraktu. Výjimkou mohou být pouze výslovně povolená rozšíření popsaná níže.

### 9.3 Profil kapely – `type: "band"`

Soubor leží v `band/<iso2>/<letter-or-#>/<id>_<slug>.json`. Kořen je objekt a obsahuje úplnou sadu těchto klíčů:

| Klíč | Datový typ | Pravidlo |
|---|---|---|
| `type` | string | přesně `band` |
| `id` | string | šestimístné ID |
| `identity_id` | string | šestimístné ID identity |
| `name` | string | neprázdný kanonický název |
| `short_name` | string nebo null | krátký název |
| `full_name` | string nebo null | plný název |
| `aliases` | array of strings | aliasy bez prázdných položek a duplicit |
| `country` | string nebo null | ISO 3166-1 alpha-2, v příkladu `CZ` |
| `city` | string nebo null | město původu |
| `formed_year` | integer nebo null | čtyřmístný rok |
| `active_since` | integer nebo null | rok začátku aktuální doložené aktivity |
| `end_year` | integer nebo null | rok definitivního ukončení |
| `status` | string | `active`, `inactive`, `hiatus` nebo `disbanded` |
| `genres` | array of strings | žánry |
| `description` | object | obsahuje neprázdný nebo věcně doplnitelný textový klíč `text` |
| `discography` | array of objects | každá položka má přesně `year`, `title`, `format`, `reissue` |
| `web_url`, `bandzone_url`, `spotify_url`, `instagram_url`, `youtube_url`, `bandcamp_url`, `discogs_url`, `facebook_url` | string nebo null | URL profilu |
| `email`, `phone`, `logo_url` | string nebo null | kontakt / URL loga |
| `sources` | array of objects | každá položka obsahuje `url` a `note` |

`identity_id` musí být přítomno i tehdy, když kapela nemá doloženou návaznost na jiný název; v takovém případě se rovná `id`. Validator kontroluje formát ID, ale nesmí sám rozhodovat o historické identitě kapely. Pole `members` je zakázané. Členové a historie sestavy patří do `description.text`.

Roky musí být celé čtyřmístné hodnoty nebo `null`; pokud je `end_year` vyplněno, nesmí být dříve než `formed_year` ani `active_since`. Pro stav `disbanded` se očekává doložený konečný rok, pokud je znám; pro ostatní stavy není `end_year` automaticky dopočítáván. Validator má kontrolovat logické rozpory, ale nesmí odhadovat chybějící roky.

Každá položka `discography[]` má právě čtyři klíče: `year` (integer), `title` (neprázdný string), `format` (string) a `reissue` (boolean). Duplicitní vydání se kontrolují alespoň kombinací roku, názvu, formátu a reedice.

### 9.4 Profil venue – `type: "venue"`

Soubor leží v `venue/<iso2>/<id>_<slug>.json`. Povinná úplná sada klíčů:

| Klíč | Datový typ | Pravidlo |
|---|---|---|
| `type` | string | přesně `venue` |
| `id` | string | šestimístné ID |
| `name` | string | neprázdný název místa |
| `city` | string nebo null | město |
| `country` | string nebo null | ISO 3166-1 alpha-2 |
| `address` | string nebo null | ověřená adresa |
| `gps` | object nebo null | pokud je objekt, obsahuje číselné `latitude` a `longitude` |
| `phone`, `website_url`, `email` | string nebo null | kontakt |
| `description` | string nebo null | historie, provoz a historické adresy |
| `sources` | array of objects | každá položka obsahuje `url` a `note` |

Souřadnice musí být číselné a v rozsahu latitude -90 až 90 a longitude -180 až 180. Nesmí se přijmout textové souřadnice ani GPS odvozené od středu města. Validator kontroluje syntaxi a rozsahy, nikoli geografickou pravdivost adresy.

### 9.5 Profil event – `type: "event"`

Soubor leží v `event/<iso2>/<yyyy>/<mm>/<date>_<id>_<slug>.json`, případně ve složce `#` podle pravidel výše. Úplná sada klíčů:

| Klíč | Datový typ | Pravidlo |
|---|---|---|
| `type` | string | přesně `event` |
| `id` | string | šestimístné ID |
| `title` | string | neprázdný název akce |
| `date` | string nebo null | datum `YYYY-MM-DD`, pokud je přesně známo |
| `start_date`, `end_date` | string nebo null | datum `YYYY-MM-DD`; u vícedenní akce začátek a konec |
| `country` | string nebo null | ISO 3166-1 alpha-2 |
| `city` | string nebo null | město konání |
| `venue_id` | string nebo null | šestimístné ID venue |
| `venue_name` | string nebo null | název místa jako čitelná informace |
| `tour_id` | string nebo null | šestimístné ID turné |
| `event_type` | string | typ akce, např. `concert` nebo `festival` |
| `status` | string | stav akce, např. `performed` |
| `start_time`, `end_time` | string nebo null | čas `HH:MM` |
| `price` | string nebo null | původní text ceny |
| `lineup` | array of objects | účinkující v doloženém pořadí |
| `lineup_note` | string nebo null | vysvětlení programu a jeho doložení |
| `website_url`, `facebook_url`, `email`, `phone`, `poster_url` | string nebo null | kontakty a odkazy |
| `sources` | array of objects | každá položka obsahuje `url` a `note` |

Každá položka `lineup[]` obsahuje `band_id` (šestimístný string nebo null), `name` (neprázdný string), `participation_status` (string) a `billing` (kladné celé číslo nebo null). Pořadí položek v poli je zachováno; pokud je `billing` vyplněno, nesmí být duplicitní v rámci stejného programu. `band_id: null` je přípustné, pokud kapela zatím nemá vlastní profil; její jméno se přesto zachová. Validator nesmí kapelu automaticky zakládat ani párovat pouze podle názvu.

Datumové řetězce musí být skutečná kalendářní data. Pokud jsou známy `date` i `start_date`, musí souhlasit. `end_date` nesmí být před `start_date`. Čas má formát 24hodinového `HH:MM`. U neznámé části data se v hodnotě používá `null`, nikoli text `xx`; `xx` patří pouze do názvu souboru a cesty.

### 9.6 Source – důkazní záznam

Sdílený source soubor leží v `source/<event|venue>/source-<slug>.json`. Kořen je objekt a obsahuje:

| Klíč | Datový typ | Pravidlo |
|---|---|---|
| `type` | string | přesně `band`, `venue` nebo `event`; označuje hlavní typ důkazu, nemusí odpovídat všem cílovým entitám |
| `title` | string | neprázdný název zdroje |
| `url` | string | absolutní HTTP(S) URL |
| `domain` | string | doména odpovídající URL |
| `reliability` | string | `primary` nebo `secondary` |
| `note` | string | konkrétně uvádí, co zdroj dokládá |
| `links` | array of objects | jedna či více vazeb na doložené entity |

Každá položka `links[]` má přesně `entity_type` (`band`, `venue` nebo `event`), `id` (šestimístný string) a `fields` (neprázdné pole názvů polí/vazeb, které zdroj podporuje). Zdroj může dokládat více entit; nevytváří se jeho kopie pro každou z nich. Typ cílové entity nemusí být stejný jako typ v kořenovém `type`, například eventový zdroj může doložit také kapelu a venue. Cílové ID se v ostrém katalogu musí dohledat v odpovídajícím katalogu.

V `sources[]` uvnitř profilu je každá položka objekt s `url` a `note`. Jde o úplnou bibliografickou evidenci zdrojů dokládajících danou entitu a **nevyžaduje odpovídající source JSON soubor**. Sdílený source JSON se vytváří jen pro důkaz propojující více entit; jeho `links[]` se kontrolují na existenci všech cílových entit. Profily zapojených entit mají obsahovat odpovídající URL v `sources[]`, pokud z ní přebírají údaje.

### 9.7 Indexy a turné – přesné kontroly

**Index kapel** `index/indexb_<iso2>_<letter-or-#>.json`:
- kořenový objekt: `type: "band_index"`, `country_code` (dvoupísmenný kód velkými písmeny), `letter` (malé písmeno a–z nebo `#`), `items[]`;
- každá položka má přesně `id` a `file`;
- cílový profil musí být band, jeho `id` se musí shodovat a země i písmeno musí odpovídat indexu i umístění souboru.

**Index venue** `index/indexv_<iso2>.json`:
- kořenový objekt: `type: "venue_index"`, `country_code`, `items[]`;
- každá položka má přesně `id` a `file`;
- cílový profil musí být venue se shodným ID a zemí.

**Index event** `index/indexe_<iso2>_<yyyy>.json`:
- kořenový objekt: `type: "event_index"`, `country_code`, celočíselný `year`, `items[]`;
- každá položka má přesně `id` a `file`;
- cílový profil musí být event se shodným ID, zemí a rokem začátku akce; rok v názvu indexu, v poli `year`, v cestě a v datu souboru musí být konzistentní.

**Registr turné** `index/indext.json`:
- kořen je JSON pole, nikoli objekt;
- každý objekt turné má přesně tři klíče: `id` (šestimístný string), `name` (neprázdný string), `stops` (pole šestimístných ID eventů);
- ID turné jsou jedinečná, názvy a ID zastávek nesmějí být prázdné; zastávka se v jednom turné nesmí opakovat;
- každá zastávka musí odkazovat na existující event a jeho `tour_id` musí ukazovat zpět na ID turné;
- každý event s vyplněným `tour_id` musí být uveden v odpovídajícím `stops[]`;
- každý event může patřit nejvýše do jednoho turné; zastávky musí být chronologicky seřazené podle doloženého data;

### 9.8 Globální kontroly pracovního katalogu

V ostrém režimu validator provede alespoň tyto kontroly:

1. **Úplnost a typy:** všechny profilové a source soubory odpovídají výše uvedeným klíčům a typům; žádné nepovolené klíče, zejména žádné varianty `key`.
2. **ID:** ID je platné, jedinečné v rámci svého typu a nikdy není `000000`. Stejné ID u různých typů je povoleno.
3. **Cesty:** název souboru, složky, ISO2, písmeno, měsíc, rok a slug odpovídají obsahu profilu. Cesty v indexech jsou relativní ke kořeni `json/`, nesmějí obsahovat absolutní cestu, `..` ani odkaz mimo pracovní adresář.
4. **Indexy oběma směry:** každý profil kapely, venue a event je uveden právě v jednom správném typovém indexu; každá položka indexu vede na existující profil správného typu se shodným ID. Žádné duplicitní ID ani duplicitní cesty v rámci typu.
5. **Vazby event–venue:** nenulové `venue_id` odkazuje na existující venue. Pokud je současně vyplněno `venue_name`, má odpovídat názvu odkazovaného místa; případný historický název/adresa se řeší v popisu a zdrojích, nikoli automatickým přepsáním.
6. **Vazby event–band:** každé nenulové `lineup[].band_id` odkazuje na existující band. Opakované ID v jednom line-upu se hlásí jako duplicita, pokud není v datech výslovně zdůvodněno.
7. **Vazby event–tour:** `tour_id` a `stops[]` jsou obousměrně konzistentní podle pravidel výše.
8. **Vazby source:** každý source `links[]` cíl existuje; sdílený source odkazuje na všechny entity a jejich profily obsahují URL v `sources[]`, pokud z něj přebírají údaje. Samostatné profilové `sources[]` nepotřebují protějšek v `json/source/`.
9. **Čítače:** kořenový `counters.json` obsahuje právě celočíselné nezáporné hodnoty `band`, `venue`, `event`, `tour`. Čítač je poslední přidělené ID jako celé číslo (např. `3` odpovídá ID `000003`); musí být alespoň tak vysoký jako nejvyšší přidělené ostré ID daného typu. Ukázková ID `000000` čítač neovlivňují. Čítač se automaticky nemění.
10. **Checkpoint:** kořenový `status.json` je objekt s `schema_version` (kladné celé číslo), `updated_at` (datum `YYYY-MM-DD`), `workspace`, `active_branch`, `last_completed`, `next_step`, `counts`, `next_ids`, `production_import`, `notes`, `branches` a `open_questions`. `counts` obsahuje nezáporné celé počty `bands`, `venues`, `events`, `tours`, `sources`; `next_ids` obsahuje šestimístné řetězce pro `band`, `venue`, `event`, `tour`. `production_import` je boolean a v tomto pracovním režimu musí být `false`. `notes` a `open_questions` jsou pole textů. `branches` je pole objektů s `id`, `root` (objekt s `type`, `id`, `name`), `tour_id` (string nebo null), `status`, `requested_depth` (kladné celé číslo), `last_checkpoint`, `next_step` a `open_questions[]`. Validator kontroluje strukturu a datové typy, ale nesmí status sám aktualizovat ani tvrdit, že import proběhl.
11. **Zdroje a důkazy:** každá položka `sources[]` a každý source `links[]` má neprázdné vysvětlení / seznam podporovaných polí. Validator kontroluje formát a interní propojení, nikoli sémantickou pravdivost obsahu webové stránky.
12. **Duplicitní entity:** hlásit podezřelé duplicity názvů, aliasů, URL, adres, dat a line-upů jako varování k lidskému posouzení. Nikdy automaticky neslučovat ani nemazat.

### 9.9 Výstup validatoru

Každý nález má obsahovat:
- úroveň `ERROR`, `WARNING` nebo `INFO`;
- relativní cestu souboru od `data/seed-priprava/`;
- konkrétní JSON cestu, například `lineup[2].band_id` nebo `sources[0].url`;
- kód chyby, například `INVALID_ID`, `MISSING_REQUIRED_FIELD`, `INDEX_TARGET_MISSING`, `BROKEN_EVENT_BAND_LINK`;
- stručný popis očekávané a nalezené hodnoty;
- návrh bezpečné ruční opravy, pokud je zřejmý.

Na konci vypíše souhrn: počet kontrolovaných souborů podle typu, počet chyb, varování a informačních nálezů, seznam neindexovaných profilů, osiřelých indexových položek a nevyřešených vazeb. Výstup musí rozlišit chyby blokující validaci od varování vyžadujících lidskou kontrolu. Validator nesmí při chybě skončit bez souhrnu ani potichu přeskočit nečitelný soubor.

### 9.10 Co validator nesmí dělat

- Nesmí zapisovat do souborů, opravovat chyby automaticky ani generovat nové profily.
- Nesmí měnit `counters.json`, `status.json`, indexy ani source záznamy.
- Nesmí slučovat entity podle shody názvu, aliasu nebo URL.
- Nesmí přidělovat nebo přečíslovávat ID.
- Nesmí považovat ukázkové soubory za ostrá data ani je importovat.
- Nesmí spouštět produkční import, synchronizaci serveru ani mazání dat.
- Nesmí používat `key` ani jakoukoli variantu tohoto pole.

