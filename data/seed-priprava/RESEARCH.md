# K&F – závazná metodika koncertního výzkumu

Tento dokument doplňuje datový kontrakt v `README.md`. Platí pro každou ruční i automatizovanou výzkumnou větev v `data/seed-priprava/`. Při rozporu má přednost novější výslovný pokyn uživatele; jinak platí tato metodika.

## 1. Cíl: doložitelná síť, nikoli izolované seznamy

Budujeme síť propojených entit:

- kapela vystupuje na konkrétní akci;
- akce se koná na konkrétním fyzickém místě;
- akce má doložený program a jednotlivé účinkující;
- turné sdružuje samostatné eventy;
- zdroje dokládají vlastnosti entit i konkrétní vazby.

Každý uzel i každá hrana musí mít důkaz. Shoda názvu, města nebo data sama o sobě vazbu nedokládá.

## 2. Rozsah výzkumu

### 2.1 Základní geografie a žánry

- Primární oblast: Česká republika a Slovensko.
- Prioritní žánry: punk, punk rock, ska punk, hardcore punk, melodic hardcore punk a blízké odnože.
- V ČR a SR lze v rámci doložených line-upů zachytit také související rockové, metalové a alternativní žánry.
- U prioritních českých a slovenských kapel se dohledávají i doložené koncerty v zahraničí.
- Zahraniční kapely se zapisují jako účinkující v doloženém programu relevantní akce. Jejich samostatná koncertní historie se bez výslovného rozšíření zadání nerekurzuje.
- Zahraniční venue se zapisuje, pokud je doložené místo akce, na níž vystoupila česká nebo slovenská prioritní kapela.
- Zahraniční entita se nezařadí jen proto, že se objevila ve výsledcích vyhledávání; musí mít konkrétní doloženou vazbu na výzkumnou síť.

### 2.2 Covid období 2019–2022

Roky 2019, 2020, 2021 a 2022 jsou součástí výzkumu a eventy z těchto let se zapisují. Mají však nižší prioritu a přiměřeně nižší nároky na čas strávený dohledáváním, protože pandemie způsobila rušení, přesuny a nejasnosti v konání akcí.

- Zapisovat dohledané a rozumně doložitelné koncerty, festivaly, line-upy a vazby na kapely a místa.
- Pokud je účast doložena plakátem nebo oznámením, uložit ji jako plánovanou (`announced`); bez dalšího důkazu ji neoznačovat jako skutečně odehranou (`performed`).
- Nejasné datum, místo, line-up nebo skutečné konání ponechat jako neověřené či částečně známé a nejistotu popsat ve zdroji nebo poznámce. Nic nedoplňovat odhadem.
- Pokud se údaj nepodaří ověřit v přiměřeném čase, zaznamenat dosavadní výsledek a otevřenou otázku a pokračovat dál. Nezasekávat výzkumnou větev dlouhým pátráním po jednotlivé nejasné akci.
- Přednost mají doložené vazby mezi kapelami, akcemi, festivaly a místy; úplnost každého detailu z covidních let není podmínkou dokončení větve.
- Nevyřešené nebo jen částečně ověřené eventy z těchto let ponechat v evidenci jako otevřené úkoly pro pozdější návrat. Zachovat jejich existující ID, dosavadní zdroje, známé údaje a přesný popis nejistoty; při návratu pokračovat ověřováním, nikoli zakládat duplicitní event.
- U oznámené, přesunuté, zrušené a skutečně odehrané akce vždy zachovat rozdílné stavy. Zrušený event se nemaže, pokud je jeho oznámení doloženo; zaznamená se jeho zrušení nebo přesun.

### 2.3 Rozhodnutí o zařazení

- Akce vstoupí do hlavního katalogu, pokud její doložený program obsahuje alespoň jednu českou nebo slovenskou prioritní kapelu, případně pokud ji uživatel výslovně zadal.
- U relevantní akce se zaznamená celý dohledaný program, nejen kapela, přes kterou byla akce objevena.
- Nové kapely z line-upu se založí jako samostatné profily. Prioritní české a slovenské kapely mohou otevřít další výzkumnou větev; ostatní se evidují v rozsahu doložené účasti.
- Kapela s neověřeným původem nebo žánrem může být evidována jako účinkující s klasifikací `unclassified`. Nevyřazuje se kvůli chybějícím údajům.
- Neúplný záznam se zachová s označenými neznámými poli a otevřeným úkolem. Nesmí být vydáván za kompletní.

## 3. Hloubka a pořadí rekurze

Maximální hloubka je **3 hrany od kořenové entity**. Příklad:

1. kořenová kapela;
2. její event;
3. další kapely z line-upu eventu;
4. jejich doložené eventy – třetí hrana.

Vazby se počítají jako skutečné doložené vztahy mezi entitami, ne jako počet otevřených webových stránek. Hloubka se nesmí překročit ani skrytě rozšiřovat přes nově nalezené kapely.

Pracuje se vždy podle posledního nedokončeného checkpointu v `status.json`:
1. načíst aktivní větev, hotové kroky, otevřené otázky a další krok;
2. ověřit, že kandidát nebyl již zpracován;
3. pokračovat nejstarší/nevyřešenou úlohou podle uloženého pořadí;
4. nově nalezené prioritní větve zařadit do fronty;
5. po dokončení celé dávky zapsat výsledky a až nakonec aktualizovat `status.json`.

Neopakovat již hotovou rešerši. Neúspěšné dotazy a prohledané archivy zaznamenat, aby se zbytečně neopakovaly. Nedokončenou větev nepřeskakovat bez výslovného důvodu.

## 4. Výzkum kapely

### 4.1 Závazné ukládání profilů kapel

Každý ostrý profil kapely se ukládá výhradně do cesty `json/band/<iso2>/<letter-or-#>/<id>_<slug>.json`, relativně ke kořeni `data/seed-priprava/`. `iso2` je malé dvoupísmenné ISO 3166-1 alpha-2 označení ověřené země původu kapely. Podsložka `letter-or-#` se určuje podle prvního znaku kanonického názvu po odstranění diakritiky a převodu na malá písmena; `The`, `Die` ani `Los` se neodstraňují. Nealfabetický začátek patří do `#`. Název souboru tvoří šestimístné ID, podtržítko a normalizovaný slug kanonického názvu, například `json/band/cz/t/000123_the-fialky.json` nebo `json/band/sk/#/000124_123-punk.json`. Starý tvar `band/<letter-or-#>/<id>_<iso2>_<slug>.json` se pro nové zápisy nesmí používat. Pokud země původu není ověřena, ISO2 se nesmí odhadnout; profil se do ostré adresářové struktury nezařadí, dokud nebude země doložena.

Při každém založení nebo přesunu profilu musí být současně aktualizována odpovídající položka v `json/index/indexb_<iso2>_<letter-or-#>.json`; její `file` musí obsahovat novou cestu relativní ke kořeni `json/`. Před přesunem zachovat ID a obsah profilu, ověřit všechny odkazy a odstranit starou indexovou cestu. Nikdy nezakládat druhý profil jen kvůli změně cesty.


U každé nové kapely:
1. Ověřit kanonický název, pravopisné varianty a případné zkratky.
2. Pokud existuje zkratka i plný název, uvést obě hodnoty v samostatných polích `short_name` a `full_name`. Kanonické zobrazované `name` zvolit podle běžného oficiálního užití.
3. Ověřit zemi původu, město, rok vzniku a případně první koncert. Neznámé údaje neodhadovat.
4. Ověřit žánry z oficiálního profilu a důvěryhodných hudebních zdrojů; nevycházet pouze z plakátu, názvu ani žánru spoluúčinkujících.
5. Dohledat oficiální web, sociální sítě, kontakty, logo a diskografii.
6. Vytvořit plnohodnotný profil ihned při prvním zápisu. Nedělat prázdné nebo provizorní profily, pokud lze dostupné informace dohledat.
7. Do pole `description` uvést souvislou historii, období činnosti, přejmenování a personální vývoj v rozsahu doloženém zdroji.
8. Nezakládat pole `members`; všichni současní i bývalí členové, období členství a změny sestavy patří výhradně do pole `description`.
9. Diskografii zapsat přímo do pole `discography`; ověřit alba, EP, singly, dema, živá vydání, kompilace, formáty a reedice. Každá položka má `year`, `title`, `format`, `reissue`.
10. Připojit zdroje ke konkrétním polím a source záznamům.

### Historické názvy a identita

Každá doložená kapela, která pod daným názvem skutečně veřejně vystupovala, má vlastní profil, i když šlo o krátkou etapu nebo přechodný název. Alias je určen pro pravopisné varianty, nikoli jako náhrada profilu historické kapely.

- Každý profil má vlastní stabilní `id`.
- `identity_id` se sdílí pouze při doložené kontinuitě téže kapely, například při oficiálním přejmenování.
- Personální překryv, podobný název nebo žánr kontinuitu samy nedokládají.
- Historické návaznosti popsat v `description.text` a doložit zdroji obou profilů.
- Pokud je identita sporná, profily neslučovat; založit úkol `dedup_review` nebo `identity_review`.

### Časová kontrola

Před každou vazbou Band–Event porovnat datum akce s obdobím existence kapely, rokem vzniku a prvním koncertem. Akci před vznikem identity nepřiřazovat bez zvláštního důkazu. Shodný název kapely nestačí; historické jmenovce je nutné rozlišovat.

## 5. Výzkum koncertů a eventů

U každého kandidáta samostatně ověřit:
- přesný název a druh akce;
- datum začátku a konce;
- město a zemi;
- konkrétní venue a jeho identitu;
- začátek a konec akce;
- časy jednotlivých vystoupení;
- pořadatele, oficiální web a předprodej;
- celý program, dny a případně pódia;
- stav akce: plánovaná/oznámená, uskutečněná, zrušená, přesunutá nebo neznámý;
- úroveň ověření a nevyřešené rozpory.

Datum příspěvku, vložení události nebo předprodeje není datum konání. Čas setu kapely není automaticky časem začátku akce.

### Oznámená a skutečně odehraná účast

- Plakát nebo oficiální oznámení pořadatele dokládá plánovanou účast a je dostatečný důvod pro založení eventu a vazby.
- Samo o sobě nedokládá, že kapela skutečně vystoupila.
- Skutečné odehrání se potvrzuje post-event reportem, archivem odehraných koncertů, fotografiemi/videem s kontextem nebo jiným vhodným důkazem.
- Pokud kapela nevystoupila, event se zachová a upraví se pouze stav účasti; důvod se popíše.
- U vícedenního festivalu evidovat účinkující podle konkrétního dne a pódia. Nepřenášet kapelu automaticky mezi dny.
- Samostatná afterparty nebo samostatně propagovaný den s vlastním programem může být samostatný event.
- Více koncertů kapely v jeden den je možné evidovat, pokud jsou doložené; časová nebo geografická nepravděpodobnost je důvod k ověření, nikoli automatickému smazání.

## 6. Výzkum venue

Venue je konkrétní fyzický prostor, nikoli město, pořadatel nebo obecná budova bez doložení prostoru.

- Ověřit název, město, zemi, adresu, GPS, oficiální web a sociální profily.
- Adresu a GPS zapisovat jen z důvěryhodného zdroje.
- Klub uvnitř kulturního domu může být samostatným venue, pokud je provozně nebo názvem odlišen.
- Dvě místa se stejnou adresou neslučovat automaticky.
- Při stěhování rozlišit, zda se přestěhoval tentýž klub, nebo vznikla jiná fyzická provozovna. Pokud jde o tentýž klub, zůstává jedním venue záznamem; aktuální adresa je v `address` a historické adresy s obdobím jsou výhradně v `description`, ve formátu `YYYY–YYYY, Ulice číslo` nebo `Od YYYY, Ulice číslo`. Město se v těchto řádcích neopakuje, protože je v poli `city`.
- Přesun koncertu na fotbalové hřiště nebo jiné dočasné místo není přestěhováním klubu/venue; jde o samostatné místo konání konkrétního eventu.
- Přesun koncertu na fotbalové hřiště nebo jiné dočasné místo není přestěhováním klubu/venue; jde o samostatné místo konání konkrétního eventu.
- Event se propojí s místem, kde se konal v daném datu, nikoli automaticky se současnou adresou.
- Pokud zdroj uvádí jen název budovy, nezaměňovat ji za konkrétní klub nebo sál bez důkazu.
- Místo známé pouze z event listingu lze zapsat s nižší úrovní ověření; nedoplňovat neověřenou adresu.

## 7. Turné

Turné se zakládá jen tehdy, když společný název a návaznost zastávek dokládá kapela, pořadatel nebo jiný důvěryhodný zdroj. Podobný název akcí nebo opakovaná účast kapely sama o sobě nestačí.

- Každá zastávka je samostatný event.
- Evidence všech turné je vedena výhradně v `json/index/indext.json`; tento soubor obsahuje záznamy turné s poli `id`, `name`, `stops[]` (ID eventů).
- Event obsahuje `tour_id`.
- Vazba musí být obousměrná a event může patřit nejvýše do jednoho turné.
- Zastávky řadit chronologicky podle doložených dat.
- Změnu turné zapisovat společně do `indext.json` a dotčených eventů.

## 8. Vyhledávání a ověřování zdrojů

Hledání se nesmí omezit na jediný web, vyhledávač, archiv nebo jazyk.

Postupně používat:
1. oficiální web kapely, klubu, festivalu a pořadatele;
2. oficiální koncertní kalendáře a archivy odehraných koncertů;
3. detailní stránky akcí a ticketing;
4. hudební databáze a koncertní platformy;
5. dobové články, reportáže, fotografie, videa a regionální média;
6. archivní a komunitní weby jako doplňující zdroje.

Dotazy kombinovat s názvem kapely, variantami názvu, rokem, městem, venue, festivalem a spoluúčinkujícími. Vyhledávat česky, slovensky, anglicky a případně místním jazykem. Otevírat původní stránky a pokračovat přes jejich odkazy na detail akce, pořadatele, venue a další účinkující.

### Hodnocení zdrojů

- `primary`: oficiální web kapely/pořadatele/venue/festivalu, původní plakát, oficiální archiv.
- `secondary`: důvěryhodná média, hudební databáze, nezávislý archiv s konkrétním obsahem.
- `tertiary`: agregátor nebo katalog, který může pomoci najít kandidáta, ale sám nemusí stačit k potvrzení sporného údaje.
- Každý bibliografický odkaz se zapisuje přímo do `sources[]` příslušného profilu jako `url` + konkrétní `note`; to je dostačující evidence pro zdroj dokládající pouze údaje dané entity.
- **Nevytvářet source JSON pro každý odkaz, kapelu, venue ani event.** U kapely s deseti URL zůstane deset položek v jejím `sources[]`, nikoli deset dalších souborů.
- Samostatný source JSON vytvářet pouze pro důkaz, který propojuje více entit nebo dokládá jejich konkrétní vztah (typicky plakát/event listing s eventem, místem a line-upem). V něm evidovat URL, doménu, název, typ, spolehlivost, poznámku a `links[]`.
- Jeden sdílený source JSON může přes `links[]` doložit více kapel, venue a eventů; ukládá se pouze jednou a další profily na něj odkazují přes své `sources[]`.
- Profilová reference `sources[]` nikdy sama o sobě nezakládá povinnost vytvořit source JSON. Source JSON také není náhradou bibliografických odkazů v profilech.
- Výsledek vyhledávače nebo jeho snippet není náhradou otevřeného původního zdroje.
- Pokud se zdroje rozcházejí, zachovat rozpor a popsat jej. Nevybrat svévolně jednu variantu.
- Neúspěšné hledání není důkaz, že informace neexistuje.

## 9. Deduplikace a kontrola vazeb

Před založením každé entity porovnat:
- normalizovaný název a aliasy;
- zemi a město;
- historické názvy a identitu;
- datum, místo, pořadatele a program;
- již existující indexy a soubory;
- existující source záznamy.

Povinné vazby:
- Band–Event: kapela je uvedena v programu dané akce.
- Event–Venue: akce se koná v konkrétním prostoru.
- Tour–Event: event je doloženou zastávkou turné.
- Source–Entity/Relation: zdroj skutečně podporuje uvedené pole nebo vazbu.

Po každé dávce ověřit:
- validní JSON;
- šestimístná ID a jedinečnost v rámci typu;
- že žádné ostré ID není 000000;
- správné relativní cesty;
- každý indexovaný profil existuje a má shodné ID a typ;
- každý ostrý profil je v indexu právě jednou;
- neexistují duplicitní entity;
- event odkazuje na existující kapely a venue;
- tour stops a event tour_id souhlasí oběma směry;
- source links vedou na existující entity a odpovídají jejich šestimístným ID;
- žádná vazba nepřesahuje třetí hranu.

## 10. Dokončení větve

Větev lze označit za dokončenou pouze tehdy, když:
- byly zpracovány relevantní koncerty v určeném rozsahu;
- u každé akce byl prověřen celý dostupný program;
- všechny nové kapely mají úplné profily podle dostupných důkazů;
- byla prověřena identita a místo konání;
- všechny zdroje a vazby jsou zapsané;
- rozpory a otevřené otázky jsou explicitně uvedeny;
- další kroky jsou buď dokončené, nebo jasně zařazené do fronty;
- nedošlo k produkčnímu importu.

Checkpoint aktualizovat v `status.json` jako poslední soubor po dokončení a validaci dávky. Uvést kořenovou entitu, hloubku, poslední hotový krok, další přesný krok a otevřené otázky. Nepoužívat cron; běhy jsou ruční.

## 11. Správa souběžných výzkumných větví a historie

- Je povoleno vést více výzkumných větví současně. Každá větev má vlastní checkpoint, stav, seznam již prověřených kroků, otevřené otázky a přesně určený další krok.
- Centrální evidence větví musí uvádět jejich identifikátor, kořenovou entitu/téma, stav (např. `active`, `paused`, `completed`), poslední checkpoint a návazný úkol.
- Každá větev se zpracovává do maximální hloubky 3 hran podle této metodiky. Sdílené kapely, venue, eventy a source záznamy se ukládají pouze jednou; další větev na ně odkazuje existujícím ID.
- Při pokračování se nejprve načte centrální přehled větví a checkpoint konkrétní větve. Již dokončené kroky se neopakují. Pokud uživatel řekne pouze „pokračuj“, naváže se na poslední nedokončenou větev a její uložený další krok.
- Dokončená větev se standardně označí jako `completed`. Samostatný pracovní/checkpoint soubor větve lze následně smazat, pokud už není potřebný a jeho podstatné výsledky, vazby, zdroje, otevřené závěry a stručná historie jsou bezpečně zapsané v katalogových datech a centrální evidenci větví. Před smazáním ověřit, že nezmizí žádná jedinečná informace a že větev lze z centrální evidence dohledat nebo znovu otevřít.
- Mazání pracovních souborů slouží k omezení zbytečného růstu adresářů. Není důvod uchovávat každý průběžný checkpoint jako samostatný soubor, pokud už jeho obsah není potřebný.
- Toto pravidlo se nevztahuje na katalogové JSON kapel, venue, eventů a turné ani na source záznamy, které dokládají data a vazby. Ty se nemažou jen proto, že výzkumná větev skončila.
- Přerušení běhu nesmí znamenat ztrátu výsledků: po každé ověřené dávce se uloží entity, vazby, zdroje a checkpoint. `status.json` se zapisuje jako poslední soubor dávky.
- Výzkumné větve jsou datové pracovní jednotky, nikoli samostatné Git větve. Standardně se pracuje na Git větvi `main`, pokud uživatel neurčí jinak.

## 12. Bezpečnost pracovního úložiště

- Veškerý výzkum a všechny pracovní JSON záznamy se ukládají do `data/seed-priprava/` podle aktuální struktury v `README.md`.
- Existující katalogové profily, source záznamy, indexy a čítače se nesmějí mazat ani přepisovat jen kvůli nejistotě, duplicitě nebo dokončení výzkumné větve.
- Před každou změnou ověř identitu záznamu, jeho vazby, zdroje, indexové položky a přidělená ID.
- Opravy prováděj jako konzistentní dávku. Po každé dávce ověř syntaxi JSON, vzájemné reference, indexy a čítače; `status.json` aktualizuj jako poslední.
- Pracovní checkpoint lze upravit při pokračování větve, ale zachovej všechny dosud platné výsledky, otevřené otázky a konkrétní další krok.
- Produkční databáze zůstává mimo tento proces. Žádný seed JSON se automaticky neimportuje do produkce.
