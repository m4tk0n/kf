Budu se řídit vzorovými JSON soubory v `json/_examples/`; jejich struktura je závazným vzorem pro seed data i validator.

# K&F – autoritativní seed úložiště

Tento adresář je jediným pracovním domovem všech seed JSON dat, výzkumných zdrojů, indexů, čítačů a stavu výzkumu. Je zdrojem pravdy pro další výzkum a přípravu seedu. Starší umístění a dokumenty jsou pouze historické podklady; nesmějí být automaticky používány jako souběžný zdroj pravdy.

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
    │   ├── band/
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
- neznámý rok: `event/<iso2>/#/` (pro neznámý rok se nepoužívá složka `unknown`).

Název souboru je vždy `<date>_<id>_<slug>.json`. Příklady:
- `event/cz/2022/10/2022-10-29_000000_sps-tour-brno.json`
- `event/sk/2002/07/2002-07-20_000123_punk-island-vol-1.json`
- `event/cz/1988/12/1988-12-xx_000124_nazev-akce.json`
- `event/cz/1988/#/1988-xx-xx_000125_nazev-akce.json`
- `event/cz/#/xxxx-xx-xx_000126_nazev-akce.json`

Datum je vždy zachováno v názvu. Neznámé části data se zapisují malými písmeny `xx`; nevynechávají se a nenahrazují odhadem. Měsíční adresář je dvoumístný (`01` až `12`). U vícedenní akce rozhoduje doložený měsíc a datum začátku. Země je zemí konání akce. Neznámý rok se ukládá do společného `event/#/`, nikoli do smyšlené země ani adresáře `unknown`.

### 3.4 Tour

Všechna turné jsou v jediném souboru `index/indext.json`. Každé turné má šestimístné `id`, doložený `name` a pole `stops` obsahující ID samostatných eventů. Turné není náhradou eventů a nevytváří se jen podle podobných názvů nebo opakování kapely.

Vazba je obousměrná:
- event má `tour_id` (nebo `null`);
- ID eventu musí být v `stops[]` odpovídajícího turné;
- každý event smí patřit nejvýše do jednoho turné;
- zastávky jsou seřazeny chronologicky podle doloženého data.

Do `stops[]` se ukládají pouze ID, nikoli kopie údajů o datu, městě, venue nebo line-upu.

### 3.5 Source

Source soubory jsou rozdělené podle hlavní entity, kterou zdrojový soubor dokumentuje:

- `source/band/source-<slug>.json`
- `source/venue/source-<slug>.json`
- `source/event/source-<slug>.json`

Source záznam je objekt bez `id` a bez `key`; identifikuje jej umístění souboru a URL. Obsahuje `type`, `title`, `url`, `domain`, `reliability`, `note` a `links[]`. Každá položka `links[]` obsahuje `entity_type`, šestimístné `id` a pole `fields[]`. Jeden source záznam může přes `links[]` dokládat více entit a konkrétní pole/vazby. Zdroj se nekopíruje do více souborů jen proto, že dokládá více entit. V profilech entit je zároveň stručná reference `sources[]` s `url` a `note`.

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

`counters.json` je jediný zdroj dalších ID. Obsahuje čítače `band`, `venue`, `event` a `tour`. Čítač znamená poslední přidělené ostré ID; při prázdném katalogu je `0`. Při založení další entity se zvýší o jedna a výsledek se uloží jako šestimístný řetězec do entity. Demo ID `000000` čítač neovlivňuje.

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
- Staré umístění `data/seed_priprava/` a starší dokumenty nemaž automaticky. Případné odstranění je samostatný krok až po ověření úplnosti nového úložiště a výslovném pokynu uživatele.

## 9. Ukázkové soubory a kontrakt validatoru

Podrobný postup rekurzivního výzkumu je v `RESEARCH.md`. Všechny JSON soubory v `json/_examples/` jsou závaznou strukturální předlohou pro ostrá data i validator. Validator musí rozlišovat tyto typy:

- `band/**`, `venue/**`, `event/**`: jednotlivé profily; povinný `type` odpovídající adresáři a šestimístné textové `id`.
- `source/{band,event,venue}/**`: důkazní záznamy; `type` odpovídá hlavnímu typu zdroje, obsahují `title`, `url`, `domain`, `reliability`, `note` a `links[]`; nemají vlastní `id`.
- `index/indexb_*.json`, `index/indexv_*.json`, `index/indexe_*.json`: typové indexy s `type`, `items[]` a položkami `id` + `file`; event index navíc obsahuje `country_code` a číselný `year`.
- `index/indext.json`: JSON pole turné; každá položka má pouze `id`, `name` a `stops[]`. Samostatné soubory entit turné v adresáři `tour/` nejsou součástí aktuálního formátu.

Ukázkové profily používají ID `000000`, vyhrazené pouze ukázkám. Indexy používají platná nenulová ukázková ID a relativní cesty ve stejném formátu jako ostré indexy; indexové ukázky se nezapočítávají do ostrého katalogu a validator je kontroluje strukturálně, nikoli jako živé odkazy do ostrých dat. Ukázkový event obsahuje kompletní doložený line-up. V žádném JSON záznamu se nepoužívá `key`, `venue_key`, `band_key` ani `entity_key`; všechny vazby se vyjadřují výhradně šestimístnými ID. Struktura ukázek a ostrých souborů musí zůstat shodná.
