# K&F – závazná metodika výzkumu a provázání seed dat

> Tento dokument je závazným pracovním postupem pro člověka i automatizovaný výzkum. Určuje, co hledat, v jakém pořadí, jak ověřovat informace, jak objevovat další entity, jak zapisovat vazby a kdy lze práci označit za dokončenou. Pokud údaj nelze doložit, nesmí se domýšlet ani nahrazovat odhadem.

> **Aktuální pravidlo umístění seed souborů:** Pro současné katalogové JSON v `data/seed-priprava/json/` je autoritativní struktura popsána v `data/seed-priprava/README.md`. Profily kapel se ukládají jako `band/<iso2>/<letter-or-#>/<slug>_<id>.json`; starší příklady cest v historických částech tohoto dokumentu nepřebíjejí aktuální pravidlo. Turné se evidují pouze v `index/indext.json`, nikoli v `tour/_tour.json`.

## 1. Cíl a princip výzkumu

Cílem není sestavit několik samostatných seznamů kapel, akcí a klubů. Cílem je vybudovat propojenou a doložitelnou síť:

- **kapela** účinkuje na jedné nebo více **akcích**;
- **akce** se koná na konkrétním **místě**;
- **akce** má program složený z jedné nebo více **kapel**;
- **turné** sdružuje více samostatných zastávek, přičemž každá zastávka je samostatnou akcí;
- **zdroj** dokládá konkrétní údaje nebo konkrétní vazby;
- nově objevená prioritní kapela, akce nebo místo může otevřít další větev výzkumu.

Výzkum proto probíhá jako opakovaný cyklus: **kapela → její koncerty → akce → celý program → další kapely → jejich koncerty → další akce a místa → nové zdroje → další kolo**.

Každý záznam musí být dohledatelný ke zdroji. Každá vazba musí být doložena samostatně. Samotná existence kapely, akce nebo místa nedokazuje, že spolu souvisejí.

## 2. Rozsah, priority a pravidla zařazení

### 2.1 Geografický rozsah

- Základní oblastí výzkumu jsou Česká republika a Slovensko.
- U českých a slovenských prioritních kapel se dohledávají také jejich koncerty v zahraničí, včetně zahraničního místa konání.
- Zahraniční kapely se evidují jako účinkující, pokud jsou doložené v programu zařazené české nebo slovenské akce/festivalu, případně v jiné výslovně zahrnuté akci.
- Samostatná koncertní historie zahraničních kapel se v této výzkumné větvi nerozšiřuje.
- Zahraniční místa se nově zařazují, pokud na nich vystoupila česká nebo slovenská kapela spadající do rozsahu výzkumu. Již doložená zahraniční místa z dřívějších větví se zachovávají.
- Zahraniční kapela ani zahraniční místo se nezařadí jen proto, že se objevilo ve výsledcích vyhledávání. Musí existovat konkrétní vazba na akci v rozsahu výzkumu.

### 2.2 Žánrové priority

- V ČR a SR se přednostně vyhledávají punk, punk rock, ska punk, hardcore punk, melodic hardcore punk a blízké odnože.
- V ČR a SR se rozsah rozšiřuje také o rock, metal a jejich příbuzné podžánry.
- U zahraničních koncertů se samostatně rozšiřuje především historie českých a slovenských punkových a příbuzných prioritních kapel.
- Žánr se nesmí odvodit pouze z názvu kapely, vzhledu, festivalu nebo žánru jiné společné kapely. Musí být doložen profilem kapely, jejím oficiálním popisem nebo důvěryhodným hudebním zdrojem.
- Pokud žánr nelze spolehlivě určit, kapela zůstává evidována jako účinkující s klasifikací \`unclassified\`. Nevyřazuje se kvůli tomu z line-upu.

### 2.3 Rozhodnutí, co se zapisuje

- Koncert nebo festival se zařadí do hlavního event seedu, pokud je v jeho doloženém programu alespoň jedna česká nebo slovenská prioritní kapela.
- U takové akce se zapisuje celý dohledaný program, nejen prioritní kapely.
- Kapely jiných žánrů z programu se zapisují do registru kapel jako samostatné entity a propojí se s akcí. Jejich další koncertní historie se automaticky nerozšiřuje.
- Zahraniční kapely se zapisují jako účinkující, pokud jsou součástí doloženého programu zařazené akce.
- Samostatný koncert kapely jiného žánru bez české/slovenské prioritní kapely se do hlavního event seedu nezařazuje, pokud jej výzkumné zadání výslovně nerozšíří.
- Neúplný nebo neověřený kandidát se může uložit do pracovního výzkumu, ale nesmí být vydáván za potvrzený záznam.
- Záznam se nesmí zahodit jen proto, že chybí čas, adresa, kompletní program nebo potvrzení skutečného odehrání. Chybějící údaje se označí jako neznámé a dostanou vlastní úkol k dohledání.

## 3. Základní datový model a význam vazeb

### 3.1 Entity

- **Band (kapela):** samostatná hudební skupina nebo interpret. Název je zobrazovaný název, nikoli spolehlivý identifikátor.

### Identita kapely – pole `id` a `identity_id`

- `id` jednoznačně identifikuje konkrétní profil kapely. Každý samostatný profil historického názvu má vlastní `id`.
- `identity_id` označuje společnou identitu kapely napříč samostatnými profily, pokud je doložená kontinuita téže kapely, například při oficiálním přejmenování. Profily různých historických názvů zůstávají samostatnými záznamy, ale mohou sdílet stejné `identity_id`.
- Pokud profil nemá doloženou návaznost na jiný profil, nastav `identity_id` na stejnou hodnotu jako vlastní `id`.
- Sdílení členů, personální návaznost, podobný název, stejný žánr ani podobný hudební styl samy o sobě nedokládají totožnost. Pokud část členů odejde a založí novou kapelu, jde o novou identitu, pokud zdroje výslovně nedokládají pokračování původní kapely.
- Při změně názvu nebo jiné doložené kontinuitě ponech každému historickému profilu jeho vlastní stabilní `id` a nastav společné `identity_id`. Přímá strukturovaná vazba Band–Band není v aktuálním SQL modelu definována; nevytvářej proto pole `predecessor_band_key` ani `successor_band_key`. Historickou nebo personální návaznost popiš v `description.text`, dolož ji v `sources[]` obou profilů a v příslušném source profilu připoj důkazní `links[]` k oběma kapelám.
- Identitu nikdy neslučuj pouze podle shody názvu. Pokud kontinuita není spolehlivě doložena, ponech profily s oddělenými `identity_id` a založ úlohu k ověření.

- **Event (akce):** konkrétní koncert, festival, samostatná festivalová část nebo zastávka turné v konkrétním termínu a místě.
- **Venue (místo):** konkrétní fyzický prostor nebo areál, ve kterém se akce koná. Název města nebo neurčitý údaj typu „Praha“ není venue.
- **Tour (turné):** nadřazený celek spojující více konkrétních zastávek. Turné není náhradou jednotlivých eventů.
- **Source (zdroj):** konkrétní URL nebo jiný dohledatelný důkaz, který podporuje určité údaje.
- **Relation (vazba):** doložený vztah mezi dvěma entitami, například kapela–akce nebo akce–místo.



### Samostatné profily historických názvů kapel

- Každá doložená kapela, která pod určitým názvem skutečně veřejně vystupovala, musí mít vlastní záznam v registru kapel – i když šlo o krátkou etapu, zákaz činnosti, přechodný název nebo skupinu se stejnými členy jako její předchůdce či nástupce.
- Takový název se nesmí ponechat pouze jako alias v profilu pozdější kapely. Alias lze použít pro pravopisné varianty a nedoložené/nepoužívané varianty, nikoli jako náhradu samostatného profilu doložené koncertní etapy.
- V profilu se uvede přibližné nebo přesné období, sestava pouze v rozsahu doloženém zdroji a okolnosti změny názvu. Historická návaznost na jinou kapelu se popíše v `description.text`; důkazy se uvedou v `sources[]` obou profilů a ve společném source profilu se propojí přes `links[]` na obě kapely. Nevytvářej samostatná pole pro přímou vazbu Band–Band, protože je aktuální SQL schéma nedefinuje.
- Každá doložená koncertní etapa se propojí s akcemi pod názvem, pod kterým kapela vystupovala. Pokud je doloženo vystoupení, ale nikoli datum nebo venue, lze založit nedatovanou událost s `date_from: null`, neznámým místem a přesným vysvětlením v poznámce. Datum ani místo se nesmějí domýšlet.
- Při více přejmenováních se vede řetězec samostatných entit (např. Novodur → Armavir → Telex), nikoli jedna entita s dlouhým seznamem aliasů. Rozpory ve zdrojích se zachovají v popisu a poznámkách.

### 3.2 Povinné vazby

1. **Band–Event:** kapela je uvedena v programu konkrétní akce.
2. **Event–Venue:** konkrétní akce se koná na konkrétním místě.
3. **Tour–Event:** konkrétní event je jednou zastávkou daného turné.
4. **Source–Entity/Relation:** zdroj dokládá konkrétní vlastnosti entity nebo konkrétní vazbu.

Vazba Band–Event se nesmí vytvořit jen proto, že kapela a akce mají stejný název ve výsledcích vyhledávání, že kapela hrála ve stejném městě nebo že se akce konala ve stejný den. Musí existovat důkaz, že kapela byla v programu právě této akce.

Vazba Event–Venue se nesmí vytvořit jen podle města, názvu pořadatele nebo blízké adresy. Musí být doloženo, že se akce konala v daném prostoru.

### Časová kontrola vazby Band–Event

- Před vytvořením každé vazby Band–Event porovnej datum akce s doloženým obdobím existence kapely, rokem vzniku a údajem o prvním koncertu.
- Pokud datum akce předchází nejčasnějšímu možnému vzniku dané identity, vazbu odmítni. U přibližného období vzniku používej nejčasnější doloženou/plausibilní hranici a nejistotu výslovně poznamenej; nevytvářej falešnou jistotu.
- Pokud je znám pouze rok prvního koncertu, nepřipojuj ke kapele akce z předchozích let. Pokud je doloženo přesné datum prvního koncertu, žádná dřívější akce nesmí být přiřazena bez nového důkazu, že šlo o jinou fázi téže identity.
- Shodný název, podobný žánr ani historická zmínka samy o sobě nedokládají kontinuitu. Historické kapely se stejným nebo podobným názvem musí zůstat oddělené, dokud není kontinuita prokázána.
- Pokud je event doložen pro jiné účinkující, ponech jej v databázi; odmítni pouze chybnou vazbu konkrétní kapely.
- Příklad: současný pražský Fosgen 00514 vznikl na přelomu 2022/2023 a první koncerty jsou uváděny od roku 2023. K této identitě proto nelze přiřadit koncerty před rokem 2023. Polský SOS Fosgen / Der Sos Fosgen z Otwocku a pražský jmenovec zmíněný v tisku roku 1987 jsou samostatné historické stopy.

### Evidence oznámených akcí

- Veřejně oznámená nebo pozvaná účast kapely v programu je dostatečný důvod pro založení eventu; nečeká se na post-event potvrzení skutečného vystoupení.
- Vazba Band–Event má v takovém případě stav announced; event má odpovídající stav oznámené/plánované akce a úroveň ověření programového listingu.
- Teprve post-event zdroj může změnit stav na potvrzené odehrání. Pokud se doloží, že kapela nenastoupila, ponech event a doplň tuto skutečnost do description; uprav pouze stav účasti kapely.
- Pokud listing uvádí celý program, zapiš všechny dohledané účinkující a rozvíjej jejich profily a vazby v rámci povolené hloubky.

### 3.3 Stejná budova, různé prostory

- Klub uvnitř kulturního domu, samostatný sál, hospoda nebo venkovní areál mohou být odlišná místa, i když sdílejí adresu nebo budovu.
- Prostor se vede samostatně, pokud zdroje rozlišují jeho vlastní název nebo jde o provozně odlišné místo.
- Například „Národní dům“ a „klub Kladívko“ se nesloučí jen proto, že klub sídlí v budově Národního domu.
- Pokud zdroj uvádí pouze budovu a nelze zjistit konkrétní sál, použije se jen doložená úroveň přesnosti. Konkrétní klub se nesmí domyslet.

## 4. Výzkumný cyklus – přesný postup

Výzkum se vede jako fronta samostatných úloh. Každá úloha musí mít jednoznačný předmět, rozsah, stav, výsledek, použité zdroje a datum kontroly. Nově nalezené entity se zařazují do fronty podle pravidel níže.

### Krok 1 – založení výchozí kapely

U každé výchozí kapely:

1. Zjisti přesný používaný název a případné varianty zápisu.
2. Najdi oficiální web a oficiální profily kapely.
3. Ověř zemi původu; pokud ji nelze potvrdit, ponech ji neznámou.
4. Ověř žánr z více relevantních informací, přednostně z oficiálního popisu a důvěryhodných hudebních zdrojů.
5. Najdi profily a archivy s koncertní historií.
6. Zapiš zdroje včetně toho, co který zdroj dokládá.
7. Urči klasifikaci:
   - \`priority_cz_sk_punk\` – česká/slovenská kapela odpovídající punkové prioritě;
   - jiná výslovně používaná prioritní klasifikace pouze tehdy, pokud ji datový formát a zadání definují;
   - \`unclassified\` – původ nebo žánr není dostatečně ověřen, případně jde o kapelu mimo prioritní okruh, která byla nalezena v programu.
8. Pokud je kapela prioritní, založ úlohu pro dohledání její koncertní historie v určeném časovém rozsahu.



U každé nově zkoumané kapely se zároveň prověří její vydaná diskografie. Zapisují se pouze ověřená vydání přímo do pole `discography` v JSON souboru kapely; její přesný formát je definován v části 10.6. Samostatné soubory diskografie se nevytvářejí.

### Krok 2 – vyhledání koncertní historie kapely

Hledání se nesmí omezit na jediný web, vyhledávač, profil ani seznam předem známých klubů.

Pro každou prioritní kapelu postupně:

1. Projdi její oficiální aktuální koncertní kalendář.
2. Projdi archiv odehraných koncertů, pokud existuje.
3. Projdi oficiální profily kapely na koncertních a hudebních platformách.
4. Prohledej web obecnými dotazy kombinujícími název kapely, rok, město a výrazy jako:
   - koncerty, koncert, akce, festival, line-up, program;
   - odehrané koncerty, archiv koncertů, tour, live, gigs;
   - název města, klubu, festivalu nebo spoluúčinkující kapely.
5. Opakuj dotazy s variantami názvu kapely, diakritikou i bez ní a s obvyklými zkratkami.
6. Vyhledávej v češtině, slovenštině i angličtině; podle země akce případně také v místním jazyce.
7. Projdi relevantní výsledky, otevři původní stránky a hledej další odkazy na detail akce, program, pořadatele, klub a ostatní účinkující.
8. Pokud stránka odkazuje na starší nebo novější archiv, projdi také související archivní roky v rozsahu výzkumu.
9. Zaznamenej i zdroje, které byly prohledány, ale neposkytly žádný použitelný údaj. Zamezí se tak opakování stejné neúspěšné práce.
10. U každého kandidáta založ nebo aktualizuj event až po kontrole, zda nejde o již evidovanou akci.

Příklady dotazů (konkrétní rok a název se vždy dosadí podle úlohy):

- \`"NÁZEV KAPELY" koncerty 2026\`
- \`"NÁZEV KAPELY" odehrané koncerty 2025\`
- \`"NÁZEV KAPELY" festival 2026 program\`
- \`"NÁZEV KAPELY" tour 2026 gigs\`
- \`"NÁZEV KAPELY" "NÁZEV MĚSTA" koncert\`
- \`"NÁZEV KAPELY" "NÁZEV KLUBU"\`
- \`"NÁZEV KAPELY" "NÁZEV SPOLUÚČINKUJÍCÍ KAPELY"\`

Dotazy jsou výchozí vzory, nikoli pevný seznam. Pokud vracejí málo výsledků, musí se změnit formulace, jazyk, rok, varianta názvu nebo hledaný kontext.

### Krok 3 – rozpracování každé nalezené akce

Každý nalezený kandidát se prověří samostatně:

1. Ověř název akce a zda jde o koncert, festival, turné nebo jiný typ.
2. Ověř datum začátku a případně datum konce. Datum zveřejnění, datum předprodeje ani datum vložení příspěvku není datum konání.
3. Ověř město a zemi.
4. Ověř místo konání a jeho přesnou identitu podle části 7.
5. Dohledávej čas začátku akce, konec akce a časy jednotlivých vystoupení odděleně. Čas vystoupení jedné kapely není automaticky časem začátku celé akce.
6. Dohledávej pořadatele, oficiální stránku akce a předprodej, pokud existují.
7. Dohledávej celý program – nejen kapelu, přes kterou byla akce objevena.
8. Ověř, zda jde o samostatnou akci, festivalový ročník, samostatný den festivalu, afterparty nebo zastávku turné.
9. Zaznamenej stav akce: plánovaná, uskutečněná s doloženým výsledkem, zrušená, přesunutá, případně neznámý stav.
10. Zaznamenej, které údaje jsou doložené a které zůstávají neznámé nebo sporné.

Pokud stránka obsahuje pouze stručný výpis, hledej detail akce na webu pořadatele, místa, festivalu, předprodeje a u dalších účinkujících. Každý nalezený odkaz může vést k dalšímu zdroji a dalším údajům.

### Krok 4 – rozšíření line-upu a objevení dalších kapel

Toto je povinný krok u každé akce, která vstupuje do seedu.

1. Projdi celý program akce ve všech dostupných zdrojích.
2. U festivalu projdi celý program všech doložených dnů a pódií, nikoli pouze den, ve kterém vystupuje výchozí kapela.
3. U vícedenní akce rozlišuj účinkující podle dne a případně pódia. Nepřenášej automaticky kapelu z jednoho dne do jiného.
4. U každé uvedené kapely ověř, zda již existuje v registru. Použij normalizaci názvu a kontrolu identity; samotná shoda textu nestačí.
5. Novou kapelu založ jako samostatnou entitu a připoj ji k akci.
   - **Profil musí být založen ihned v úplné struktuře daného typu, nikoli jako minimální zástupný profil.** Při prvním zápisu aktivně dohledávej všechny dostupné údaje: identitu a aliasy, původ, město, žánry, období činnosti, historii, sestavu, diskografii, oficiální web a sociální profily, kontakty, logo a související zdroje. Vyplň vše, co lze doložit, a připoj všechny známé vazby.
   - Pokud některý údaj při prvním průchodu nelze zjistit, ponech jej jako `null` nebo prázdnou hodnotu podle datového formátu; nevymýšlej jej. Zapiš chybějící údaj jako otevřený bod a při dalších průchodech větve jej aktivně doplň. Profil se tedy založí kompletní strukturou ihned a obsahově se průběžně doplňuje.
6. Zemi a žánr doplň pouze po ověření. Neznámé hodnoty ponech prázdné a klasifikaci nastav na \`unclassified\`.
7. U české/slovenské kapely ověř, zda patří do prioritního okruhu. Pokud ano, zařaď ji do fronty samostatného výzkumu koncertní historie.
8. U kapely mimo prioritní okruh ji ponech jako účinkující; její další historii automaticky nerozšiřuj.
9. U zahraniční kapely ji ponech jako účinkující doložené akce. Její samostatnou historii nerozšiřuj, pokud to nové zadání výslovně nepovolí.
10. Pokud se zdroje v line-upu rozcházejí, ulož doložené varianty a rozpor. Nevybírej svévolně jednu verzi.

**Zásadní pravidlo:** Nová prioritní kapela nalezená v line-upu se stává novým výchozím bodem dalšího kola. Výzkum se nesmí zastavit u původně zadané kapely.

### Krok 5 – rozšíření přes místo konání

U každé akce:

1. Zjisti, zda název místa odpovídá konkrétnímu fyzickému prostoru.
2. Vyhledej oficiální web místa, provozovatele nebo pořadatele.
3. Ověř adresu z více relevantních zdrojů; přednost má aktuální oficiální kontakt provozovatele nebo města.
4. Jako doplňkový zdroj adres lze použít katalogy klubů, mapové služby, kulturní portály a Resident Advisor. Resident Advisor je zdroj pro ověřování adres konkrétních nalezených klubů, nikoli povinný seznam míst, která se mají všechna převzít.
5. Ověř, zda se místo nepřejmenovalo, nepřestěhovalo, nezaniklo nebo zda stejný název nepoužívá více prostor.
6. Pokud je akce uvedena pouze s městem, nepřiřazuj jí náhodné místo z tohoto města.
7. Pokud je uveden festivalový areál, rozliš název festivalu od fyzického areálu. Název festivalu není automaticky název venue.
8. Pokud místo nelze přesně identifikovat, ponech kandidáta s nižší úrovní ověření a založ úlohu k dohledání. Nevymýšlej adresu ani GPS.
9. Propoj místo se všemi akcemi, u kterých je jeho použití doložené.
10. Pokud nové místo hostilo další relevantní akce a tyto akce spadají do výzkumného rozsahu, zařaď je jako nové kandidáty a projdi jejich program.

### Krok 6 – rozšíření přes pořadatele, festivaly a další zdroje

U ověřené akce a místa:

1. Otevři web pořadatele a jeho archiv akcí.
2. Otevři program místa konání a jeho archiv.
3. Otevři web festivalu a archivy jednotlivých ročníků.
4. Hledej další akce, na kterých vystupovaly již známé prioritní kapely.
5. Hledej další akce stejného pořadatele nebo ve stejném místě, pokud spadají do geografického, časového a žánrového rozsahu.
6. U každé nově nalezené akce znovu proveď kroky 3–5.
7. Z každého zdroje zaznamenej konkrétní odkazy na další zdroje, pokud mají výzkumnou hodnotu.

Tím se síť rozšiřuje nejen od kapel, ale také od akcí, klubů, festivalů a pořadatelů.

### Krok 7 – opakování a ukončení cyklu

- Každá nově objevená prioritní kapela dostane vlastní úlohu na koncertní historii.
- Každá nová relevantní akce dostane úlohu na úplný program, místo a související zdroje.
- Každé neověřené místo dostane úlohu na identitu a adresu.
- Každý neúplný line-up dostane úlohu na dohledání dalších účinkujících.
- Nově objevené zdroje se zařadí do fronty ke kontrole, pokud nebyly již prohledány.
- Po zpracování jedné dávky se fronta znovu vyhodnotí. Nové prioritní entity se nesmějí ztratit ani zůstat mimo frontu.
- Výzkumná větev je pro daný rozsah vyčerpaná až tehdy, když nejsou žádné neprozkoumané prioritní kapely, relevantní kandidátní akce, neúplné line-upy ani otevřené úlohy na místa a zdroje.
- „Nic dalšího se nepodařilo najít“ znamená pouze výsledek konkrétního zaznamenaného hledání. Neznamená to důkaz, že další koncerty neexistují.

### Výchozí hloubka při zpracování každé kapely

Při každém zpracování konkrétní kapely se současně provede její diskografický a koncertně-vazební průchod. Hloubka se vždy počítá samostatně od kapely, která je právě předmětem výzkumu; nesmí se používat jediná globální hloubka celé propojené sítě jako důvod k zastavení.

- **Diskografie:** prověř všechna dohledatelná a ověřitelná vydání podle části 10.6.
- **Koncertní síť:** od každé právě zkoumané kapely postupuj maximálně do **3 doložených hran**. Hloubka se počítá jako počet doložených vztahů mezi entitami, nikoli počet kliknutí nebo zdrojů.
- Každá nově objevená česká nebo slovenská prioritní kapela, která je zařazena do výzkumné fronty, se stává novým samostatným výchozím bodem a získává vlastní limit 3 hran od svého profilu. Její hloubka se tedy nezačíná odečítat od vzdálenosti původní kořenové kapely.
- Procházej vazby **kapela → akce/festival → další účinkující kapela → její akce**, ale také **akce → místo → další relevantní akce** a související festivalové/pořadatelské vazby. Při přechodu na další prioritní kapelu vždy založ samostatnou hloubkovou větev.
- U každé nalezené akce ověř celý dostupný line-up, datum, místo a stav; založ nebo doplň všechny doložené vazby. U festivalu projdi celý doložený program, nejen vystoupení výchozí kapely.
- Nové entity, zdroje a vazby zapisuj průběžně podle části 9.5. Existující záznamy doplňuj; duplicity nevytvářej. Neověřené údaje ani vazby neodhaduj.
- Tři hrany jsou maximální rozsah od každé samostatně zkoumané prioritní kapely. Po dosažení třetí hrany se tato konkrétní větev dále nerozšiřuje; nově nalezená kapela však dostává vlastní úplný profil a vlastní samostatnou větev s limitem tří hran.
- Zahraniční kapely zapsané pouze jako účinkující nedostávají vlastní koncertní větev. Jejich historii nerozvíjej, pokud to nové zadání výslovně nepovolí.
- Diskografie je souběžná část práce a do počtu koncertních hran se nezapočítává.

## 5. Festivaly, vícedenní akce a turné

### 5.1 Festivalové ročníky

- Každý ročník festivalu je samostatný event.
- Stejný název v různých letech není důvod ke sloučení.
- Program se eviduje podle konkrétního ročníku, dne a pódia, pokud jsou tyto údaje dostupné.
- Do line-upu se zařadí všechny dohledané kapely celého festivalu, včetně jiných žánrů.
- Pokud je zveřejněna pouze část programu, označ ji jako částečně doloženou. Nedoplňuj kapely z jiného ročníku.
- Festival a jeho afterparty jsou samostatné akce, pokud mají vlastní termín nebo samostatný program.
- Pokud se festival koná na více fyzických místech, každé místo se eviduje samostatně a přiřadí se pouze k příslušným částem programu.

### 5.2 Vícedenní festival

- Ulož rozsah data od–do.
- Pokud jednotlivé dny mají vlastní program a samostatný charakter, eviduj jejich účinkující a vazby podle konkrétního dne.
- Nevytvářej umělé samostatné eventy jen kvůli každému dni, pokud jde o jedinou společnou akci bez samostatných denních programů.
- Pokud je denní část samostatně propagována, má samostatný vstup, jiný prostor nebo vlastní program, posuď ji jako samostatný event a ulož důvod rozdělení.
- Neznámé časy zůstávají prázdné.

### 5.3 Turné

- Turné je nadřazená entita se společným názvem, pokud je takto doložené pořadatelem nebo kapelou.
- Každá zastávka má vlastní datum, město, zemi, místo, čas a seznam účinkujících; všechny tyto údaje zůstávají výhradně v samostatném event záznamu.
- Každá zastávka je samostatný event propojený s turné pouze odkazem na její stabilní event ID. Turné nekopíruje žádná data zastávky.
- Hosté a předkapely se evidují u konkrétní zastávky, nikoli automaticky u všech zastávek.
- Pokud se složení programu mezi zastávkami liší, zachovej rozdíly.
- Série koncertů podobného názvu není automaticky turné. Bez důkazu společného turné se evidují samostatné akce.
- Více koncertů stejné kapely v jeden den na různých místech zůstává samostatnými akcemi. Časová kolize není důvod k vyřazení ani ke sloučení.

## 6. Ověřování informací a práce se zdroji

### 6.1 Pořadí důvěryhodnosti zdrojů

Při ověřování konkrétního údaje používej přednostně:

1. Oficiální stránku kapely, pořadatele, festivalu nebo provozovatele místa.
2. Oficiální detail akce nebo archiv odehraných koncertů účinkující kapely.
3. Předprodejní systém s konkrétní stránkou akce a údaji od pořadatele.
4. Oficiální kulturní kalendář města, kulturní instituce nebo provozovatele.
5. Zavedený hudební portál, koncertní databázi nebo regionální médium.
6. Sociální síť pořadatele, kapely nebo místa, pokud je zřejmé, že jde o autentický účet a konkrétní příspěvek.
7. Uživatelské databáze, diskuse a neoficiální katalogy jako vodítko k dalšímu hledání, nikoli automaticky jako konečný důkaz.

Pořadí je vodítko pro konkrétní typ údaje. Oficiální zdroj může být neaktuální nebo neúplný; v takovém případě se musí hledat další důkaz a rozpor zaznamenat.

### 6.2 Zdroj musí dokládat konkrétní údaj

U každého zdroje zaznamenej:
- přesnou URL;
- roli zdroje, například oficiální archiv kapely, detail akce, program místa, předprodej nebo katalog místa;
- které údaje podporuje – například název, datum, čas, místo, adresu, konkrétní kapelu v line-upu nebo pořadatele;
- datum kontroly;
- případně poznámku o omezení zdroje nebo rozporu.

Obecná domovská stránka bez konkrétního relevantního obsahu nedokládá datum ani line-up. Odkaz na vyhledávání není náhradou za otevřenou zdrojovou stránku.

### 6.3 Nezávislost zdrojů

- Dva weby, které pouze přebírají stejnou tiskovou zprávu nebo stejný automatický feed, nejsou dva nezávislé důkazy.
- Přednost má kombinace různých typů zdrojů, například archiv kapely + pořadatel, nebo provozovatel místa + předprodej.
- Počet zdrojů sám o sobě nezaručuje správnost. Rozhoduje, zda zdroj skutečně podporuje daný údaj.
- Jediný přímý oficiální zdroj může být dostatečný pro údaj, který má výhradní autoritu, ale jeho omezení se musí uvést.
- Pokud zdroje odporují, nevybírej automaticky většinovou variantu. Zaznamenej obě tvrzení, jejich původ a důvod, proč zatím nelze rozhodnout.

### 6.4 Rozlišení plánovaného a skutečného vystoupení

- Program, plakát, předprodej nebo oznámení pořadatele dokládá, že kapela byla ohlášena/plánována.
- Archiv kapely označený jako odehraný koncert, fotoreportáž nebo jiný věrohodný doklad může podpořit tvrzení, že kapela skutečně vystoupila.
- Samotné uplynutí data nedokazuje, že se akce uskutečnila nebo že kapela vystoupila.
- Pokud je doloženo pouze oznámení, označ účast jako plánovanou, například \`listed_as_planned\`.
- Pokud je účast doložena archivem odehraných koncertů, označ ji odpovídajícím stavem ověřené účasti.
- Pokud výsledek akce není znám, ponech výsledek neověřený. Nevytvářej tvrzení „odehráno“ jen podle data v minulosti.

### 6.5 Chybějící, nejisté a rozporné údaje

- Neznámá hodnota se ukládá jako neznámá/prázdná, nikoli odhadem.
- Přibližný údaj se nesmí převést na přesný údaj bez důkazu.
- Pokud zdroj uvádí jen město, nesmí se domyslet klub ani adresa.
- Pokud je znám jen název místa, nesmí se domyslet jeho identita podle podobného názvu.
- Pokud se liší datum, místo nebo line-up, zaznamenej varianty a zdroje.
- Oprava musí mít dohledatelný zdroj a nesmí bez vysvětlení přepsat původní doloženou informaci.
- Neověřený záznam může zůstat v pracovním seedu, ale musí být jasně označen.

## 7. Identifikace míst a adresy

### 7.1 Ověření identity místa

U každého venue ověř:
1. používaný název v době konání akce;
2. město a zemi;
3. zda jde o klub, kulturní dům, hospodu, sál, venkovní areál, festivalový areál nebo jiný typ;
4. přesnou fyzickou adresu, pokud ji lze doložit;
5. zda jde o stejný prostor jako již evidované místo;
6. zda se místo nepřestěhovalo nebo nezměnilo název;
7. zda nejde o více různých prostor se stejným nebo podobným názvem.

### 7.2 Aktuální a historická adresa

- Pokud klub změnil adresu a jde o jinou fyzickou lokaci, každá lokace se eviduje jako samostatný venue záznam.
- Historické místo se nesmí sloučit s aktuálním místem jen kvůli stejnému názvu klubu.
- Pokud už adresa není aktuální, u historického místa uveď v popisu období provozu na dané adrese, ale pouze tehdy, pokud lze období ověřit.
- Pokud přesné období nelze ověřit, datumy nevymýšlej a období neuváděj.
- Přejmenování na stejné fyzické adrese samo o sobě nemusí znamenat nové fyzické místo. Rozhodni podle toho, zda jde o stejný prostor a provoz, a dolož vztah v poznámce.
- Adresa musí odpovídat době konání příslušné akce. Současná adresa se nesmí automaticky připsat historické akci.

### 7.3 Zdroje adres

- Primárně používej oficiální kontakt provozovatele, web klubu, městský nebo kulturní katalog.
- Doplňkově lze použít Resident Advisor, mapové služby a důvěryhodné katalogy.
- Resident Advisor slouží jako zdroj pro ověření adresy již nalezeného místa. Není to úplný seznam klubů a není důvod přidávat všechny položky katalogu do seedu.
- GPS souřadnice se ukládají jen tehdy, pokud jsou spolehlivě přiřazeny ke konkrétnímu vchodu nebo areálu. Souřadnice města nejsou souřadnicemi klubu.
- Pokud nelze ověřit adresu ani GPS, místo zůstává neúplným kandidátem. Nesmí se vydávat za ověřené.

## 8. Deduplikace a rozhodování o identitě

### 8.1 Kapely

Před založením nové kapely zkontroluj:
- přesný název, diakritiku a interpunkci;
- běžné zkratky a varianty názvu;
- oficiální web a profily;
- zemi, žánr a členy, pokud jsou veřejně doloženi;
- zda nejde o tribute band, projekt stejného člena nebo jinou kapelu s podobným názvem.

Shoda názvu sama o sobě nestačí ke sloučení. Pokud identita není jistá, ponech samostatné kandidáty a označ nutnost rozlišení.

### 8.2 Akce

Při porovnávání eventů kontroluj společně:
- datum nebo rozsah dat;
- název a varianty názvu;
- město a zemi;
- místo konání;
- pořadatele;
- program a zdrojové odkazy.

Stejný název v jiném roce je jiný event. Stejný den ve stejném městě nemusí znamenat stejnou akci. Dvě různé akce na stejném místě a ve stejný den se neslučují bez důkazu, že jde o jednu událost.

### 8.3 Místa

Při porovnávání venue kontroluj:
- fyzickou adresu;
- město a zemi;
- název v době konání;
- provozovatele;
- typ prostoru a umístění v budově;
- časové období existence.

Stejný název na jiné adrese je zpravidla jiný venue. Stejná adresa může obsahovat více samostatných prostor. Rozhodnutí musí vycházet z fyzické identity, nikoli pouze z názvu.

### 8.4 Bezpečné slučování

- Sloučení je dovoleno jen tehdy, když je identita doložená.
- Před sloučením zachovej všechny zdroje, varianty názvu a poznámky.
- Pokud existuje rozumná pochybnost, neslučuj. Označ kandidáty k ručnímu ověření.
- Deduplikace nesmí odstranit odlišné festivalové ročníky, samostatné afterparty, různé zastávky turné ani historické lokace.

## 9. Fronta výzkumu a stav každé úlohy

Výzkum musí být obnovitelný a nesmí záviset na paměti člověka nebo na tom, že se stejná stránka znovu otevře.

### 9.1 Typy úloh

Minimálně rozlišuj:
- \`band_history\` – dohledání koncertní historie prioritní kapely;
- \`event_verify\` – ověření konkrétní akce;
- \`event_lineup\` – dohledání kompletního programu;
- \`venue_identity\` – identifikace místa a ověření adresy;
- \`tour_expand\` – dohledání a ověření všech zastávek turné;
- \`source_review\` – kontrola nového zdroje nebo dříve neúspěšného zdroje;
- \`conflict_review\` – vyřešení rozporu mezi zdroji;
- \`dedup_review\` – rozhodnutí o možné duplicitě.

### 9.2 Stav úloh

Každá úloha musí mít stav s jednoznačným významem:
- \`todo\` – dosud nezpracováno;
- \`doing\` – právě se zpracovává;
- \`done\` – definovaný rozsah byl prohledán a výsledek uložen; neznamená to, že byly nalezeny všechny existující informace;
- \`failed\` – úloha skončila technickou chybou nebo ji nelze dokončit; důvod musí být zaznamenán;
- \`needs_review\` – výsledek vyžaduje lidské rozhodnutí, například kvůli rozporu nebo nejasné identitě.

Pokud současná implementace používá jinou sadu stavů, zachovej její skutečné hodnoty a tento dokument aktualizuj podle implementace. Význam stavů ale musí zůstat jednoznačný.

### 9.3 Co se ukládá o průběhu

U každé úlohy eviduj podle možností systému:
- typ úlohy a identifikaci zkoumané entity;
- čas vytvoření, posledního pokusu a poslední změny;
- časový a geografický rozsah;
- použité vyhledávací dotazy a jejich varianty;
- prohledané URL;
- nalezené kandidáty a vytvořené vazby;
- zdroje, které byly otevřeny a co doložily;
- chyby, blokace a důvod neúspěchu;
- nevyřešené otázky a navazující úlohy;
- důvod, proč byla úloha označena jako dokončená.

Neúspěšný požadavek na web není důkazem, že informace neexistuje. Technické selhání se eviduje jako chyba a podle možností se opakuje později nebo přes jiný zdroj.



### 9.5 Povinný živý checkpoint a ukládání bez prodlevy

Úplný aktuální stav a deník výzkumu se vede v jediném souboru `data/seed-priprava/docs/research-progress.md`. Tento soubor je povinným bodem obnovení při ztrátě spojení, přerušení relace nebo předání práce jinému běhu asistenta.

- Na začátku každé výzkumné jednotky aktualizuj část **„Právě prohledávám“**: konkrétní entita/ročník, otázka, vyhledávací dotaz, očekávaný výsledek a stav.
- Jakmile otevřeš relevantní zdroj, zapiš jeho přímou URL a stručně, co dokládá. Zaznamenej i zdroj, který hledanou informaci nepotvrdil, pokud je důležitý pro vyloučení kandidáta nebo řešení rozporu.
- Jakmile ověříš údaj, vytvoř nebo doplň odpovídající JSON entitu a její pole `sources[]` s URL a konkrétní poznámkou. **Nečekej na dokončení celé kapely, akce, festivalu ani větve.**
- Po každé malé ucelené jednotce práce ulož změněné datové JSON soubory a aktualizuj výhradně odpovídající typový index: `_index_band.json`, `_index_venue.json` nebo `_index_event_YYYY.json`. Při přidělení nového číselného ID aktualizuj také `_counters.json`; po ověření jednotky aktualizuj `_status.json`. Vhodná jednotka je jeden zdroj, jeden profil, jedna účast nebo jedna opravená vazba.
- Po uložení ověř, že příslušný typový index odkazuje na správné soubory, ID jsou jedinečná, čítače odpovídají přiděleným ID a všechny vazby a povinná pole jsou konzistentní. Zdroje ověř přímo v samostatných souborech `source/source_*.json` a přes `sources[]` u entit.
- Typové indexy jsou oddělené autoritativní registry pro jednotlivé entity; `_status.json` je stavový checkpoint výzkumu. Podrobný deník a přesný další krok zapisuj také do `docs/research-progress.md`.
- Do deníku u každé jednotky zapiš datum/čas, úlohu, dotaz, přímé URL, výsledek, dotčené entity a jejich `key`, změněné soubory, commit SHA, otevřené otázky a přesný následující krok.
- Neúspěšné vyhledávání a technické chyby zapisuj odděleně. Nedostupná stránka nebo selhání vyhledávače neznamená, že údaj neexistuje.
- Historii checkpointů nemaž; přidávej nové záznamy. Aktuální stav úlohy lze aktualizovat, ale starší výsledky a důkazy se zachovávají.
- Při obnovení nejprve načti `research-progress.md` a všechny pomocné soubory v `jsons/` (`_index_band.json`, všechny `_index_event_YYYY.json`, `_index_venue.json`, `_counters.json`, `_status.json`) a datové soubory poslední jednotky. Pokračuj přesně dalším uvedeným dotazem; dokončené hledání neopakuj bez nového důvodu.
- Pokud dojde ke konfliktu mezi deníkem a uloženými JSON daty, za pravdivý považuj katalog a oprav checkpoint. Nevymýšlej chybějící obsah.
- Nesmí zůstat větší neulošená dávka výsledků. Poslední potvrzený GitHub commit musí vždy obsahovat vše potřebné k obnovení práce.

Při přerušení spojení se práce obnovuje z posledního potvrzeného commitu, nikoli z historie konverzace nebo dočasné paměti.

### 9.4 Opakované kontroly

- Dokončená úloha se nesmí bezdůvodně zpracovávat znovu v každém cyklu.
- Znovu se otevře, pokud se objeví nový zdroj, nový kandidát, nový rozpor, změněné zadání nebo uplynul interval plánované kontroly.
- Nový důkaz se připojí ke stávající entitě nebo vazbě, nevytváří automaticky nový záznam.
- Opakovaná kontrola nesmí přepsat starší důkazy ani historii změn.

## 10. Struktura JSON souborů a pravidla zápisu

Aktivní katalog je v `data/seed-priprava/jsons/` a používá samostatné adresáře pro kapely, akce a místa. Turné jsou vedena společně v jediném souboru `_tour.json`. Pomocné indexy a čítače jsou uloženy přímo v kořeni tohoto adresáře.

- `band/` – profily kapel; indexuje je `_index_band.json`.
- `event/` – koncerty a festivaly; každý kalendářní rok má vlastní index `_index_event_YYYY.json`.
- `venue/` – fyzická místa; indexuje je `_index_venue.json`.
- `_tour.json` – společný seznam všech turné; každá položka obsahuje pouze `id`, `name` a `stops` (pole číselných ID samostatných eventů). Nové ID se přiděluje z čítače `tour` v `_counters.json`.
- Zdroje – samostatné soubory `source_*.json` v adresáři `jsons/source/`; jejich vazby jsou uvedené v `sources[]` příslušných entit; společný index zdrojů se nevytváří.
- `_counters.json` – číselné řady ID pro band, venue, tour a event.

### 10.0.1 Formát pomocných souborů

- `_index_band.json`: `type: "band_index"`, pole `items[]`; každá položka obsahuje `id` a relativní cestu `file` do `band/`.
- `_index_event_YYYY.json`: `type: "event_index"`, `year` a `items[]`; každá položka obsahuje `id` a relativní cestu `file` do `event/`. Rok v názvu indexu i jeho poli `year` musí souhlasit s rokem akce.
- `_index_venue.json`: `type: "venue_index"`, pole `items[]`; každá položka obsahuje `id` a relativní cestu `file` do `venue/`.
- `_counters.json`: číselné čítače `band`, `venue`, `tour` a `event`. Před přidělením ID vždy načti aktuální hodnotu; ID nepřiděluj podle odhadu počtu záznamů.
- Cesty v indexech jsou relativní ke kořeni `jsons/`. Každé ID se smí v rámci příslušného typu vyskytovat pouze jednou.
- Zdroje kontroluj přímo v samostatných souborech `source/source_*.json`; jejich konkrétní vazby ověřuj přes `sources[]` u příslušných entit. Samostatný index zdrojů se nevytváří.
- Typové indexy a `_counters.json` jsou pomocné registry katalogu; `_status.json` se aktualizuje po ověření pracovní jednotky.

### 10.0.2 Centrální typové indexy – autoritativní registry

Typové indexy jsou centrální registry a jediný autoritativní rozcestník pro příslušný druh entity. Při práci s nimi se řiď jejich skutečným obsahem a strukturou; nevytvářej paralelní seznamy ani alternativní indexy.

- `_index_band.json` je **centrální mozek kapel**. Eviduje všechny profily kapel, jejich stabilní `id` a relativní cestu `file`.
- `_index_venue.json` je **centrální mozek klubů a míst**. Eviduje všechny profily fyzických míst, jejich stabilní `id` a relativní cestu `file`.
- Každý `_index_event_YYYY.json` je **centrální mozek akcí pro konkrétní kalendářní rok YYYY**. Eviduje akce daného roku; rok v názvu souboru, poli `year` a date záznamu musí souhlasit.
- Společný `_index.json` se nepoužívá. Každý typový index je samostatný autoritativní registr pouze pro svůj typ entity.

Povinný postup při každém zápisu nebo aktualizaci:

1. Nejdříve načti příslušný typový index a vyhledej v něm kandidáta podle názvu, aliasů, identity, data a dalších rozlišovacích údajů. Kontroluj také existující profilové soubory, aby nevznikla duplicita.
2. Pokud entita existuje, zachovej její stabilní ID a cestu; uprav existující profil. Nevytvářej nové ID jen kvůli novému zdroji, aliasu nebo doplnění údajů.
3. Pokud jde o novou entitu, přiděl ID podle `_counters.json`, vytvoř profilový soubor a současně přidej odpovídající položku do typového indexu. U akce použij index roku jejího data.
4. Změnu promítni pouze do příslušného typového indexu a podle povahy změny do `_counters.json` a `_status.json`.
5. Po zápisu proveď obousměrnou kontrolu: každá položka indexu musí odkazovat na existující profil se shodným ID a správným typem; každý profilový soubor musí být uveden v příslušném typovém indexu. Ověř také jedinečnost ID, správnost relativních cest a shodu roku u akcí.
6. Zkontroluj všechny dotčené vazby mezi akcemi, kapelami, místy a zdroji. Samotná položka v indexu nedokládá vztah mezi entitami.

Při zjištění osiřelé položky nebo neindexovaného profilu problém nejprve zaznamenej a ověř jeho příčinu. Index ani profil nemaž automaticky jen proto, že druhý soubor chybí; nejprve rozhodni podle historie a doloženého zadání, zda má být záznam obnoven, opraven, nebo odstraněn. Mazání profilu musí mít odpovídající a zkontrolovanou úpravu všech dotčených indexů a vazeb.

### 10.0.3 Ukládání a kontrola

Po každé malé jednotce práce ulož změněné datové soubory a aktualizuj pouze odpovídající typový index. Při novém číselném ID aktualizuj také `_counters.json`; po ověření jednotky aktualizuj `_status.json`. Ověř cesty, jedinečnost klíčů a ID, source reference, vazby event–band a event–venue i reciproční vazby. Průběžný checkpoint zapisuj do `data/seed-priprava/docs/research-progress.md`.

### 10.1 Záznam turné

Všechna turné se ukládají společně do jediného souboru `data/seed-priprava/jsons/_tour.json`. Soubor obsahuje JSON pole; každá položka představuje jedno turné a má pouze tři klíče: `id`, `name` a `stops`.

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

Pravidla:

- `id` je stabilní číselné ID turné přidělené z čítače `tour` v `_counters.json`; nikdy jej neodvozuj z počtu položek ani neměň při úpravě názvu.
- `name` je doložený společný název turné.
- `stops` je pole číselných ID samostatných eventů. Každé ID musí odkazovat na existující event v příslušném ročním indexu `_index_event_YYYY.json`.
- Každý event profil musí mít na nejvyšší úrovni jako první pole `tour_id`. Hodnota je `null`, pokud event není součástí turné, jinak ID turné jako řetězec ve stejném formátu jako ostatní ID.
- Vazba je povinně obousměrná: ID eventu v `stops[]` musí odpovídat jeho `tour_id` a každé neprázdné `tour_id` musí odkazovat na turné, jehož `stops[]` obsahuje ID daného eventu.
- Jeden event může být součástí nejvýše jednoho turné. Při přidání, odebrání nebo přesunu zastávky aktualizuj `_tour.json` i `tour_id` v dotčených event profilech v jedné změnové dávce.
- Do položky turné ani do `stops` nepřidávej datum, název koncertu, město, místo, line-up, časy, zdroje ani jiné kopie údajů. Všechny podrobnosti zastávky se načítají z profilu eventu.
- Každá zastávka zůstává plnohodnotným samostatným eventem; hosté, předkapely, pořadí účinkujících a časy se evidují u konkrétního eventu.
- Zastávky řaď chronologicky podle dat v event profilech. U neznámých dat zachovej pouze doložené pořadí; nic neodhaduj.
- Jedno event ID se v rámci stejného turné nesmí opakovat.
- Turné založ pouze tehdy, když společné turné dokládá kapela nebo pořadatel. Podobné názvy koncertů nebo opakování kapely ve více městech samy o sobě nestačí.
- `_tour.json` je samostatný soubor; nezavádí se samostatný typový index turné. Čítač `tour` zůstává autoritativním zdrojem dalších ID.
- Při každé změně aktualizuj `_tour.json`, `tour_id` v dotčených event profilech a případně `_counters.json` v jedné změnové dávce. Ověř jedinečnost ID turné, existenci všech event ID, nepřítomnost duplicitních zastávek a obousměrnou shodu `tour_id` ↔ `stops`.
- Neprováděj automatickou migraci existujících turné bez samostatného auditu a kontroly zachování jejich vazeb.

### 10.2 Obecná pravidla

- Zachovávej stávající klíče a datové konvence souborů; nové pole přidávej jen tehdy, pokud má jasný význam a je použitelné napříč záznamy stejného typu.
- \`key\` musí být stabilní a jedinečný identifikátor pracovního záznamu. Nesmí se měnit při doplnění adresy, zdroje nebo opravení názvu.
- Zobrazovaný název zachovávej v původním správném zápisu včetně diakritiky.
- Neznámé hodnoty zapisuj jako \`null\`, prázdné pole nebo vynechané volitelné pole podle konvence daného souboru; nikdy nevymýšlej náhradní hodnotu.
- Datum ukládej jako \`YYYY-MM-DD\`; čas jako \`HH:MM:SS\`, pokud je znám.
- Zemi ukládej jako ISO 3166-1 alpha-2, pokud je ověřena.
- URL ukládej jako přímý odkaz na konkrétní zdrojovou stránku, ne jako výsledek vyhledávání nebo obecnou domovskou stránku, pokud existuje konkrétnější stránka.
- Záznamy aktualizuj, nezdvojuj. Nový zdroj připoj k existujícímu záznamu nebo vazbě.
- Poznámka vysvětluje nejistotu, rozpor, zvláštní rozhodnutí nebo omezení. Nesmí nahrazovat strukturovaná pole.

### 10.3 Záznam kapely

Záznam kapely má obsahovat podle dostupných a ověřených informací:
- typ záznamu \`band\`;
- stabilní \`key\`;
- \`name\`;
- \`country\`, pokud je ověřena;
- \`genres\`, pouze ověřené žánry;
- \`classification\`;
- \`sources\` s rolí a konkrétními údaji, které zdroj podporuje;
- \`discography\` – pole ověřených vydání přímo v profilu kapely;
- \`notes\` pro nevysvětlené okolnosti.

Kapela nalezená pouze v line-upu se přesto zapíše. Neznámá země nebo žánr zůstává neznámá; taková kapela dostane \`unclassified\`, dokud nebude ověřena.

### 10.3.1 Uložení souborů kapel

Profily kapel se ukládají do `data/seed-priprava/jsons/band/` a dále se třídí do podadresářů podle prvního znaku evidovaného názvu kapely.

- Pro písmena se používají adresáře `a/` až `z/`.
- Před určením adresáře se odstraní diakritika a název se převede na malá písmena.
- Členy názvu jako `The`, `Die` nebo `Los` se neodstraňují; rozhoduje první znak skutečného názvu. Například `The Fialky` patří do `t/`.
- Pokud název začíná číslicí, interpunkcí nebo jiným znakem než písmenem a–z po normalizaci, použije se adresář `#/`. Například `123 Punk` patří do `#/`.
- Název souboru má formát `<ID>_<slug-nazvu>-<iso2>.json`, například `00024_sps-cz.json`.
- ID je pětimístné a stabilní. Slug je ASCII, malými písmeny, bez diakritiky a s pomlčkami. ISO2 je malé dvoupísmenné označení ověřené země původu.
- Prefix `band_` se v názvu souboru nepoužívá, protože typ entity určuje adresář.
- Pokud země původu není ověřena, nesmí se vymyslet ISO2 ani použít falešný kód; záznam zůstane do ověření bez finálního názvu s ISO2.
- Centrální index `jsons/_index_band.json` zůstává v kořeni `jsons/`. Hodnota `file` je relativní cesta od tohoto kořene, například `band/s/00024_sps-cz.json`.
- Při každém přesunu nebo přejmenování profilu se současně aktualizuje cesta v indexu. Pole `id`, `identity_id` a identita kapely se nemění.

Podrobný lokální popis a živý příklad existujícího plnohodnotného profilu jsou v `data/seed-priprava/jsons/band/README.md`; ukázkový reálný profil SPS je uložen jako `band/s/00024_sps-cz.json`.

### 10.4 Záznam akce

Záznam akce má obsahovat podle dostupných a ověřených informací:
- typ záznamu \`event\`;
- stabilní \`key\`;
- \`name\` a \`type\`;
- \`date_from\` a \`date_to\`;
- \`time_start\` a \`time_end\`, pokud jsou doložené;
- \`city\`, \`country\` a \`venue\`, pokud jsou doložené;
- případně adresu místa, pokud patří k ověřenému historickému kontextu akce;
- \`bands\` se stavem doložení účasti každé kapely;
- \`event_status\`;
- \`sources\` s rolemi a poli, která podporují;
- \`verification_level\`, \`checked_at\` a vysvětlující \`notes\`.

Line-up musí rozlišovat potvrzenou účast od pouhého ohlášení. Pokud program není kompletní, uveď tuto skutečnost v poznámce; chybějící účinkující nevymýšlej.

#### Název souboru akce podle přesnosti data

Název JSON souboru akce v adresáři `jsons/event/` musí začínat nejpřesnější doloženou částí data. Neznámé části data se v názvu nahrazují znakem `x`; nepoužívá se odhad ani náhradní datum.

- `YYYY-MM-DD_...` – známý rok, měsíc i přesný den.
- `YYYY-MM-xx_...` – známý rok a měsíc, přesný den není znám.
- `YYYY-xx-xx_...` – známý pouze rok; měsíc ani den nejsou doloženy.
- `unknown-xx-xx_...` – není doložen ani rok konání.

Každý název musí mít vždy tři datumové části oddělené pomlčkou. Neznámý měsíc nebo den se zapisuje jako `xx`; části data se nikdy nevynechávají.

Příklady:
- `2026-12-24_nazev-akce_00123.json`
- `2026-12-xx_nazev-akce_00123.json`
- `2026-xx-xx_nazev-akce_00123.json`
- `unknown-xx-xx_nazev-akce_00123.json`

Toto pravidlo určuje pouze pojmenování souboru. V JSON profilu ponech `date_from` a `date_to` podle skutečně doložené přesnosti: neznámý den nebo měsíc se nesmí doplňovat; neznámé datumové hodnoty zůstávají `null`. Pokud je znám pouze rok, zachovej jej v odpovídajícím poli podle aktuálního datového formátu. Rok v názvu souboru a v ročním event indexu musí odpovídat doloženému roku; akce bez známého roku patří do indexu určeného aktuální metodikou pro neznámý rok.

Při přejmenování existujícího souboru aktualizuj také cestu v příslušném indexu. Zachovej stabilní ID a `key`; neměň identitu záznamu jen kvůli opravě názvu souboru.

### 10.5 Záznam místa

Záznam místa má obsahovat podle dostupných a ověřených informací:
- typ záznamu \`venue\`;
- stabilní \`key\`;
- \`name\`;
- \`city\`, \`country\`;
- \`address\`, pouze pokud je ověřena;
- \`sources\` s rolí a údaji, které podporují;
- \`verification_level\`;
- \`notes\`, včetně historického období na adrese, pouze pokud je doloženo.

Místo převzaté pouze z programu akce může zůstat v registru s úrovní \`event_listing_only\`. Tato úroveň nesmí být zaměňována za ověřenou identitu nebo adresu.

### 10.6 Diskografie kapely

Diskografie se ukládá přímo do pole `discography` uvnitř JSON souboru příslušné kapely. Samostatné soubory `discography_*.json` se nevytvářejí. Každá položka diskografie má tato pole:

- `year` – rok vydání jako čtyřmístné číslo;
- `title` – název vydání;
- `format` – typ nosiče nebo média, například `LP`, `EP`, `SP`, `MC`, `CD`, `VHS`, `DVD`, `FILM`, `DIGITAL` nebo jiný doložený typ;
- `reissue` – boolean: `true` pro reedici, `false` pro původní vydání.

Povinný rozsah kontroly diskografie u každé kapely:
1. Projdi kompletní diskografii na oficiálním webu kapely, ne pouze nejnovější alba.
2. Zkontroluj také profily kapely na Bandzone, Bandcampu a streamovacích službách a katalogy vydavatelů nebo distributorů (např. Supraphonline); použij je k doplnění vydání, která oficiální web neuvádí.
3. Zahrň alba, EP, singly, dema, živé nahrávky, kompilace a samostatné rarity, pokud je lze doložit jako vydání kapely. Nezapisuj jednotlivé skladby z cizích kompilací jako samostatná alba.
4. Prověř různé nosiče a reedice. Stejný titul může mít více položek, pokud se liší rok vydání nebo formát; reedice musí mít `reissue: true`.
5. U každé položky ověř rok a formát. Pokud rok nebo nosič nelze doložit, položku nezapisuj s domyšlenou hodnotou; zaznamenej ji jako otevřený bod.
6. Před označením profilu za hotový porovnej výsledný seznam s každým nalezeným katalogem a zkontroluj, že žádná dohledaná položka nechybí a žádná položka není duplicitní.
7. Do `sources[]` profilu připoj všechny zdroje, které diskografii dokládají, a do samostatného source profilu zapiš vazbu na pole `discography`.
8. Při každém dalším výzkumném průchodu znovu prověř nové vydání od poslední kontroly; existující diskografie se nesmí považovat za úplnou jen proto, že už není prázdná.

Příklad:

```json
[
  {
    "year": 1994,
    "title": "Název alba",
    "format": "CD",
    "reissue": false
  },
  {
    "year": 2008,
    "title": "Název alba",
    "format": "LP",
    "reissue": true
  }
]
```

Pravidla:
- Nevkládat do položek další pole, například kapelu, vydavatelství, katalogové číslo, URL ani poznámku. Vazbu na kapelu určuje soubor a index.
- Každé odlišné vydání nebo reedice je samostatná položka.
- Reedice se označí `reissue: true`; pokud není doloženo, že jde o reedici, nesmí se tak označit odhadem.
- Rok je rok konkrétního vydání, nikoli automaticky rok nahrání nebo původního vydání.
- Neznámý rok se nedoplňuje odhadem; položka se zapíše až po ověření roku.
- Stejný titul na různých nosičích může být více položek, pokud jde o doložená samostatná vydání.
- Před zápisem se kontrolují duplicity v daném souboru.
- Zdroje dokládající diskografii se evidují standardním způsobem v registru zdrojů a připojí se k profilu kapely s podporou `discography`; každá položka diskografie zůstává přesně čtyřpolová.

### 10.7 Konzistence vazeb

- Každá kapela uvedená v event souboru \`event_*.json\` musí existovat jako entita v odpovídajícím \`band_*.json\` nebo být jednoznačně určena k vytvoření.
- Každé venue použité u eventu musí odpovídat záznamu v odpovídajícím \`venue_*.json\`, pokud je možné místo identifikovat.
- Pokud místo nelze identifikovat, ponech textový údaj z programu a označ chybějící vazbu; nevytvářej falešný venue záznam.
- Každá vazba musí mít alespoň jeden zdroj, který ji skutečně podporuje.
- Při změně názvu nebo opravení identity se zachová stabilní klíč a všechny dosavadní zdroje.
- Před exportem se kontrolují osiřelé vazby, duplicitní klíče, chybějící entity a neplatné JSON soubory nebo objekty.

## 11. Praktické příklady rozhodování

### Příklad A – kapela objeví festival a další kapely

1. Výzkum kapely Vision Days najde její oficiální archiv s festivalem.
2. Archiv dokládá název, datum, místo a účast Vision Days.
3. Detail festivalu a stránka pořadatele odhalí kompletní line-up.
4. Každá další kapela se porovná s registrem a případně založí.
5. U nových českých/slovenských punkových kapel se založí úloha \`band_history\`.
6. U ostatních kapel se uloží pouze doložená účast na festivalu, pokud nejsou v rozsahu dalšího výzkumu.
7. Ověří se místo a připojí se k akci.
8. Nové kapely rozšíří frontu a výzkum pokračuje.

### Příklad B – festival má více dnů

1. Zdroj uvádí festival od pátku do neděle.
2. Program pro každý den se zpracuje samostatně.
3. Kapela uvedená pouze v sobotním programu se nepřiřadí k pátku ani neděli.
4. Pokud je nedělní afterparty samostatně propagována a má vlastní program, vznikne samostatný event.
5. Každý ročník festivalu zůstává samostatným záznamem.

### Příklad C – místo má historickou a současnou adresu

1. Archiv kapely uvádí koncert v klubu určitého názvu.
2. Historický zdroj dokládá, že klub tehdy sídlil na adrese A.
3. Aktuální oficiální web uvádí adresu B.
4. Pokud jde o přestěhování, vzniknou dvě samostatná venue pro dvě fyzické lokace.
5. Období provozu na adrese A se uvede jen tehdy, pokud je doložené.
6. Historická akce se propojí s adresou A, nikoli automaticky s dnešním sídlem.

### Příklad D – pouze plánovaný line-up

1. Plakát pořadatele uvádí kapelu na akci.
2. Tím je doloženo ohlášení účasti, nikoli skutečné odehrání.
3. Záznam se uloží se stavem plánované účasti.
4. Po datu akce se hledá archiv kapely, reportáž nebo jiný doklad výsledku.
5. Pokud se skutečné vystoupení nepodaří potvrdit, stav zůstane neověřený.

### Příklad E – dvě akce ve stejný den

1. Kapela má podle dvou zdrojů koncert odpoledne v jednom městě a večer jinde.
2. Obě akce se evidují samostatně, pokud mají samostatné zdroje a místa.
3. Časová nebo geografická nepravděpodobnost je důvod k ověření, nikoli automatickému smazání.
4. Bez důkazu se žádná z akcí nevyřadí.

### Příklad F – podobné názvy klubů

1. Dva zdroje uvádějí klub stejného názvu v různých městech.
2. Porovná se adresa, provozovatel a oficiální web.
3. Pokud jde o různé prostory, vzniknou dva venue záznamy.
4. Pokud identitu nelze rozhodnout, záznamy se nesloučí a dostanou úlohu \`dedup_review\`.

## 12. Kontrolní seznam před dokončením výzkumné dávky

Dávku lze označit za zpracovanou pouze po kontrole:

- [ ] Všechny prioritní kapely z dávky mají prověřenou koncertní historii v určeném rozsahu.
- [ ] Všechny nalezené relevantní akce mají ověřené základní údaje nebo jasně označené neznámé hodnoty.
- [ ] U každé akce byl prověřen celý dostupný program.
- [ ] Všechny nové kapely z line-upů jsou v registru a správně klasifikované nebo označené jako neověřené.
- [ ] Nové prioritní kapely byly zařazeny do fronty dalšího výzkumu.
- [ ] U každé akce bylo prověřeno místo konání a případná historická adresa.
- [ ] Nové relevantní akce z archivů míst, pořadatelů a festivalů byly zařazeny k ověření.
- [ ] Turné mají nadřazený záznam a samostatné zastávky, pokud je turné doloženo.
- [ ] Festivalové ročníky, samostatné afterparty a různé fyzické prostory nebyly chybně sloučeny.
- [ ] Každý důležitý údaj a každá vazba mají konkrétní zdroj.
- [ ] Rozpory, chybějící údaje a neúspěšné pokusy jsou zaznamenány.
- [ ] Neexistují duplicitní klíče, neplatné JSON soubory nebo objekty ani nechtěné osiřelé vazby.
- [ ] Všechny navazující úlohy byly vytvořeny a nezůstala skrytá neprozkoumaná větev.

Dokončení dávky neznamená, že je celá hudební scéna kompletně zmapována. Znamená pouze, že byl poctivě dokončen a zaznamenán definovaný rozsah práce.

## 13. Co se nikdy nesmí dělat

1. Nevymýšlet datum, čas, adresu, žánr, zemi, line-up, pořadatele ani historické období.
2. Nepovažovat výsledek vyhledávání, úryvek výsledku nebo obecnou domovskou stránku za dostatečný důkaz, pokud lze otevřít původní zdroj.
3. Nepřiřazovat kapelu k akci jen podle shody data a města.
4. Nepřiřazovat akci ke klubu jen podle města.
5. Nepovažovat plánované vystoupení automaticky za skutečně odehrané.
6. Nepřidávat všechny kluby z katalogu adres do databáze bez vazby na relevantní akci.
7. Neslučovat různé festivalové ročníky, samostatné afterparty, zastávky turné ani historické fyzické lokace.
8. Nerozšiřovat samostatnou koncertní historii zahraničních kapel nebo kapel mimo prioritní žánry bez výslovné změny zadání.
9. Nezahazovat neúplné záznamy, pokud mohou být užitečné jako kandidáti; místo toho je označit a založit úlohu k doplnění.
10. Neoznačovat technicky neúspěšné hledání jako důkaz neexistence informace.
11. Neoznačovat celou výzkumnou větev za dokončenou, pokud z ní nebyly zpracovány nově objevené prioritní kapely a relevantní návaznosti.
12. Nepřepisovat nebo nema­zat důkazy při opravě záznamu.

## 14. Výstup a vztah k produkční databázi

Tato složka je pracovní výzkumné úložiště, nikoli produkční databáze ani automatický import.

- Během výzkumu se ukládají kandidáti, zdroje, ověření, poznámky a vazby do pracovních JSON souborů.
- Produkční tabulky se nemění přímo výzkumným procesem.
- Před vytvořením finálního seedu se data znovu deduplikují a zkontrolují proti skutečnému produkčnímu SQL schématu.
- Do produkčního seedu se převedou pouze údaje, které odpovídají existujícím polím a pravidlům aplikace.
- Výzkumné zdroje a pracovní metadata se nesmějí přidávat do produkčních tabulek jen proto, že jsou užitečné pro výzkum.
- Výsledkem má být jeden konzistentní, deduplikovaný a vzájemně propojený seed, nikoli několik konkurenčních sad SQL souborů.

## 15. Pravidlo změn metodiky

Tento dokument je jediným závazným popisem metodiky výzkumu v této složce.

- Pokud se změní rozsah, priorita, formát dat nebo pravidlo ověřování, musí se nejprve upravit tento dokument.
- Implementace, pracovníci a ruční výzkum musí následně odpovídat aktuální verzi metodiky.
- Pokud skutečný datový formát nebo implementace neumí některé pravidlo splnit, nesmí se předstírat, že je splněno. Omezení se výslovně zaznamená a navrhne se konkrétní úprava.
- Při rozporu mezi tímto dokumentem a staršími poznámkami v jiných souborech má přednost toto README, pokud uživatel výslovně neurčí jinak.


## 16. Stabilní seed ID a bezpečné mapování do produkce

Při zakládání každé entity zachovávej její stabilní JSON `key`. Toto pole je seed ID a nesmí se měnit při opravě názvu, data, adresy ani zdrojů. Produkční číselné `id` je odlišný interní identifikátor; nikdy jej nepřebírej ze seedu ani nepřepisuj. Budoucí import bude používat samostatný textový sloupec `seed_id` v tabulkách `bands`, `events`, `venues` a `events_tour`, přičemž přesný DDL se připraví až po opětovné kontrole aktuálního SQL schématu. Vazby Event–Band, Event–Venue a Tour–Event se při importu přeloží ze seed `key` na interní číselná ID v `event_bands`, `events.venue_id` a `events_tour_events`. Import musí být transakční, idempotentní, bezpečný při opakování a nesmí automaticky mazat produkční záznamy. Shoda názvu nestačí k propojení se starším produkčním řádkem; vyžaduje se jednoznačné ověření identity. Podrobný závazný kontrakt, pořadí importu, konflikty, příklady a kontrolní seznam jsou v [dokumentu seed-id-import.md](../../data/seed-priprava/docs/seed-id-import.md). Produkční import zůstává zakázán, dokud nebude samostatně schválen a otestován.


## SQL jako základ datového modelu a rozšířené identifikátory

Při každém zápisu se vychází z aktuálního výzkumného SQL schématu v `claude/seed/sql/` a z migrací v `claude/seed/migrations/`. JSON nesmí být zjednodušený seznam jmen. Musí zachovat všechna pole, která lze mapovat do těchto tabulek, a vedle nich může nést další ověřené identifikátory a kontakty. Před změnou SQL se znovu načte celé aktuální schéma; samotný výzkum SQL nemění.

### Kapela – mapování na `seed_bands`

Základní SQL pole: `name`, `name_normalized`, `country_code`, `city_id`, `city`, `genre_id`, `genre`, `description`, `website`, `facebook_url`, `bandzone_url`, `confidence`, `status`, `matched_band_id`. Migrace `003_seed_identity_verification.sql` doplňuje ověřovací stav a datum ověření webu, Facebooku a Bandzone.

V JSON se navíc drží podle dostupnosti: `phone`, `email`, `logo_url`, `instagram_url`, `youtube_url`, `bandcamp_url`, `spotify_url`, `aliases[]`, `formed`. Informace o současných i bývalých členech patří výhradně do souvislého textu `description.text`; samostatné pole `members` se nevytváří. Město a země se ukládají samostatně; `country_code` je ISO 3166-1 alpha-2. `city_id` a `genre_id` zůstávají null, dokud nejsou spolehlivě namapované na číselníky.

### Místo – mapování na `seed_venues`

Základní SQL pole: `name`, `name_normalized`, `country_code`, `city`, `address`, `postal_code`, `latitude`, `longitude`, `website`, `facebook_url`, `confidence`, `status`, `matched_venue_id`; migrace doplňuje ověřování webu a Facebooku.

V JSON se navíc ukládají podle dostupnosti: `phone`, `email`, `logo_url`, `instagram_url`, `description`, `operator`, `venue_type`, `capacity`, `opened_year`, `closed_year`. Historické adresy jsou samostatná fyzická místa. Období provozu na adrese se uvede jen s důkazem. GPS se nikdy neodvozuje ze středu města.

### Akce – mapování na `seed_events` a `seed_event_bands`

Základní SQL pole akce: `name`, `event_type`, `date_from`, `date_to`, `time_start`, `country_code`, `city`, `venue_id`, `description`, `official_url`, `confidence`, `status`, `matched_event_id`. Vazba na místo se v pracovním JSON zapisuje přes stabilní `venue_key`, nikdy odhadnutým číselným ID.

V JSON se navíc ukládají podle dostupnosti: `organizer`, `promoter`, `facebook_url`, `ticket_url`, `flyer_url`, `image_url`, `address`, `postal_code`. Každá položka `bands[]` nese `band_key`, roli, pořadí, den a doložený čas vystoupení; odpovídá vazbě `seed_event_bands` (`role`, `sort_order`, `time_play`). Časy začátku a konce vystoupení lze ponechat jako rozšíření JSON, protože SQL zatím obsahuje pouze `time_play`.

### Zdroje a důkazní vazby

Každý zdroj se ukládá jako samostatný záznam do `data/seed-priprava/jsons/source/` v souboru `source_*.json`. Záznamy zdrojů jsou uloženy v samostatných souborech `jsons/source/source_*.json`; žádný společný index zdrojů se nevytváří. Entity si ponechávají vlastní pole `sources[]` jako seznam důkazních odkazů na konkrétní URL a poznámku, co zdroj dokládá. Samostatný source profil je centrální evidencí zdroje, zatímco `sources[]` u entity vyjadřuje, které zdroje podporují její údaje a vazby. Při budoucím SQL importu se zdrojové URL a jejich důkazní vazby mapují do příslušných seed tabulek.

### Povinná úplnost profilů

Každý profil se zakládá s kompletní sadou klíčů pro daný typ, i když některé hodnoty zůstávají null nebo prázdná pole. Při každém průchodu se aktivně dohledává oficiální web, Facebook, další sociální profily, telefon/e-mail, město, země, logo a popis; u míst také adresa, GPS a provozovatel; u akcí oficiální stránka, pořadatel, předprodej, flyer a celý line-up. Každá nalezená hodnota musí mít zdroj, který ji skutečně podporuje. Ověření URL se vede odděleně od pouhé existence odkazu. Neznámá hodnota je null; prázdný profil není důvodem sloupce vynechat. Pole navíc nesmí měnit význam SQL polí ani se vydávat za produkční sloupce.

## Profil kapely – stručná historie a první koncert

- Profil kapely může obsahovat také souvislý stručný popis její historie, nejen strukturovaná pole.
- V popisu uváděj, pokud jsou doloženy: kdy a kde kapela vznikla, zakládající sestavu nebo okolnosti vzniku, žánrový vývoj, přerušení a obnovení činnosti a další důležité historické milníky.
- První koncert kapely je samostatný důležitý údaj. Pokud je známé datum, místo a program, propojí se s odpovídajícím event záznamem. Pokud je doloženo jen přibližné období nebo město, popiš přesně tuto míru jistoty a nevytvářej falešně přesné datum ani venue.
- Rozlišuj první koncert kapely vůbec, první veřejné vystoupení, koncertní premiéru konkrétní sestavy a první koncert po obnovení činnosti. Nezaměňuj je.
- Každé tvrzení v historickém popisu musí mít zdroj v poli `sources` profilu kapely; zdroje musí uvádět, které údaje podporují.
- Strukturovaná data (např. `formed`, `city`, `event_ids`) zůstávají samostatně. Informace o členech se zapisují pouze do `description.text`, nikoli do samostatného pole.
- Pokud současný datový formát kapely nemá samostatné pole `description`, použij existující pole `notes`; nepřidávej nové klíče bez kontroly a sjednocení formátu.
- Tato pravidla platí pro každou kapelu v síti, včetně nově objevených CZ/SK kapel v rozsahu aktivní hloubky. U zahraničních kapel zapsaných pouze jako účinkující se historie samostatně nerozvíjí.


## Autoritativní stav výzkumu – jediný checkpoint

- Jediným zdrojem aktuálního stavu, aktivní větve, posledního dokončeného kroku a dalšího kroku je `data/seed-priprava/jsons/source/_research-progress.md`.
- Před každým pokračováním výzkumu tento Markdown načti jako první stavový dokument. Starší `data/seed-priprava/docs/research-progress.md` se již nepoužívá jako zdroj aktuálního stavu; je pouze archivem historických poznámek.
- Po každé ucelené jednotce aktualizuj `_research-progress.md`: aktivní větev, dosaženou hloubku, provedené zápisy, otevřené rozpory a jediný konkrétní další krok. Neponechávej paralelní aktuální stav v Markdownu.
- Tento soubor je řídicí checkpoint, nikoli běžný důkazní zdroj; není součástí žádného typového indexu ani zdrojového profilu.

## Autoritativní čítače ID – _counters.json

- `jsons/_counters.json` je autoritativní čítač číselných řad `band`, `venue`, `tour` a `event`.
- Před každým založením nové entity načti aktuální čítač příslušného typu. Nikdy neodvozuj další ID z počtu souborů, indexových položek ani odhadem.
- Při založení entity aktualizuj čítač ve stejné změnové dávce jako profil, společný index a příslušný typový index.
- Po zápisu ověř, že přidělené ID je jedinečné a čítač bezpečně ukazuje na další volné ID. Při nesouladu nejprve proveď audit; čítač nesnižuj ani nepřepisuj odhadem.


## Plakát jako rozhodující pramen pro program a denní rozdělení

- Pokud dochovaný plakát uvádí program festivalu po dnech, jeho seznam kapel a denní zařazení jsou rozhodující pro evidenci ohlášeného/plánovaného line-upu.
- Všechny kapely uvedené na plakátu zůstávají v sestavě akce, i když jiný zdroj některou kapelu vynechává nebo uvádí jiný den. Pole `bands[].day` se řídí plakátem; odlišné soupisy jiných pramenů se případně popíší v `description.text` a nesmějí přepisovat plakátový den.
- Pokud je doloženo pozdější zrušení, náhrada nebo neuskutečněné vystoupení, kapela se z plakátové sestavy neodstraňuje. Změna se zaznamená v popisu akce jako následná informace.
- Koncerty jedné kapely na více místech během téhož dne jsou možné. Samotná shoda data ani více vystoupení není důvodem ke zpochybnění některé akce; prověřují se konkrétní časy a reálná možnost přesunu pouze tehdy, pokud jsou dostupné.
- Rozdílný den v dalším soupisu je evidenční odchylka, nikoli automatický důkaz chyby plakátu.

### Globální jedinečnost identifikátorů a kontrola indexů

- ID kapel a venue musí být jedinečná v celém typu, nikoli pouze v jednom souboru nebo ročníku. ID eventu musí být jedinečné napříč všemi ročníkovými event indexy.
- Před přidělením nového ID načti aktuální čítač i všechny relevantní indexy a ověř, že ID ještě není použito. Nikdy nepředpokládej, že čítač nebo `_status.json` je aktuální bez porovnání s indexy.
- Při každém zápisu zkontroluj duplicity ID i cest, existenci cílových souborů a soulad mezi profilem, typovým indexem, ročním event indexem, čítačem a `_status.json`.
- Po opravě kolize nikdy nepřepisuj existující entitu. Zachovej původní ID a konfliktní novou entitu přečísluj na nové globálně volné ID; oprav všechny indexy a reference.

## Neodehraná kapela uvedená na plakátu – povinný popis události

Pokud je kapela uvedena na původním plakátu nebo v původním oznámeném programu, ale následně nevystoupila, její původní účast se z evidence nemaže. Zachovej ji v oznámeném line-upu a v `description.text` události vždy uveď:

1. odkaz na profil neodehrané kapely;
2. výslovný stav, že kapela nakonec nevystoupila;
3. důvod neúčasti, pokud je doložený konkrétním zdrojem;
4. název a odkaz na profil náhradní kapely, pokud někdo skutečně nastoupil místo ní.

Popis musí jasně odlišit původní plakátový line-up od skutečného programu. Pokud důvod nebo náhradní kapela nejsou doloženy, napiš, že nejsou ověřeny; nic neodvozuj. Pokud náhrada nebyla, výslovně to uveď jen tehdy, je-li to doloženo. Vazbu původně ohlášené kapely na akci ponech jako oznámenou/zrušenou podle datového modelu; skutečnou náhradní kapelu eviduj jako účinkující podle doloženého výsledku.
