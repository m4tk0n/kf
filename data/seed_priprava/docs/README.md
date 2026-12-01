# K&F – příprava seed dat

> Jediná dokumentace pracovní přípravy seed dat. Závazná metodika výzkumu je dále v `install/seed_research/README.md`; tento dokument popisuje datovou strukturu, ukládání, stav výzkumu a návazné pracovní větve. Produkční data se při výzkumu nemění.

## 1. Účel a zásady

Cílem je vybudovat propojenou, deduplikovanou a doložitelnou síť kapel, koncertů, festivalů, míst, turné a zdrojů pro K&F.

- **Seed databáze je jediný zdroj pravdy.** Žádné paralelní JSON archivy se stejnými entitami ani kopie katalogů podle kapel/roků.
- Všechny nové nebo upravené záznamy zůstávají `pending`, dokud neprojdou kontrolou a schválením.
- Nic se neimportuje do produkce během výzkumu.
- Každá entita má stabilní ID. Název není identifikátor.
- Každá vazba musí mít důkaz: kapela–akce, akce–místo, turné–zastávka a zdroj–údaj/vazba.
- Neověřené údaje zůstávají `null`, prázdné nebo výslovně neověřené. Nic se neodhaduje.
- Sdílená akce má jedno event ID, i když se objeví v archivech více kapel.
- Historické fyzické adresy míst jsou samostatná místa, pokud jde o odlišné prostory.
- Výzkum pokračuje rekurzivně až do hloubky 10 hran od příslušného kořene.

## 2. Rozsah výzkumu

- Základní geografický rozsah: Česká republika a Slovensko.
- U českých a slovenských prioritních kapel se dohledávají i jejich zahraniční koncerty a místa konání.
- Zahraniční kapely se evidují jako účinkující na relevantních akcích; jejich samostatná koncertní historie se běžně nerozvíjí.
- Prioritní jsou punk, punk rock, ska punk, hardcore punk, melodic hardcore punk a příbuzné směry; v ČR/SR také rock, metal a příbuzné žánry podle zadání.
- Do hlavního event seedu patří akce, v jejichž doloženém programu vystupuje alespoň jedna česká nebo slovenská prioritní kapela. U takové akce se zapisuje celý dohledaný line-up.
- Kandidáti bez úplných údajů se nezahazují, ale nesmějí být prezentováni jako potvrzené záznamy.

Podrobný závazný postup hledání, ověřování zdrojů, rozšiřování line-upů, identifikace míst, turné a festivalů stanovuje `install/seed_research/README.md`. Při rozporu se řídí výzkum tímto dokumentem; tato README jej shrnuje pro práci se seedem.

## 3. Datový model

### 3.1 Druhy záznamů

- **Band** – kapela nebo interpret.
- **Event** – konkrétní koncert, festivalový ročník, samostatná festivalová část nebo zastávka turné.
- **Venue** – konkrétní fyzický prostor/areál, nikoli pouze město nebo pořadatel.
- **Tour** – doložené nadřazené turné, které propojuje samostatné eventy.
- **Source** – konkrétní zdroj s URL, typem, rozsahem a datem kontroly.
- **Vazby** – vztahy mezi záznamy, zejména Band–Event, Event–Venue, Tour–Event a Source–Entity/Relation.

### 3.2 Základní pravidla vazeb

- Každá akce obsahuje seznam účinkujících a jejich vazby na stabilní ID kapel.
- Akce má venue ID pouze tehdy, když je fyzické místo doloženo.
- Každá zastávka turné je samostatná akce; hosté se evidují pro konkrétní zastávku.
- Každý údaj a každá důležitá vazba musí být dohledatelná ke konkrétnímu zdroji.
- U vícedenních festivalů se zachovává rozsah data a rozlišení dnů/pódií, pokud je zdroj uvádí. Nevytvářejí se umělé denní akce bez věcného důvodu.
- Zrušená, přesunutá a pouze ohlášená akce musí mít odpovídající stav; ohlášení samo o sobě nedokazuje odehrání.

## 4. Ukládání JSON – rozdělení, umístění a důvody

### 4.1 Proč se JSON rozdělí

Jeden velký soubor pro všechny kapely, akce nebo zdroje rychle narůstá na stovky kilobajtů až megabajty. To způsobuje několik problémů:

1. Při každé malé změně se musí načíst a znovu uložit celý soubor.
2. Velké soubory narážejí na limity GitHub API, nástrojů a automatizovaného zpracování.
3. Hůře se kontrolují změny v commitech a hledají chyby.
4. Při souběžné práci hrozí přepsání změn, které udělal jiný průchod výzkumu.
5. Duplicitní pracovní archivy podle kapel a roků vedou k více verzím stejné akce nebo místa.
6. Ověření integrity vyžaduje zbytečné procházení velkých souborů.

Rozdělení tedy není rozdělení databáze na nezávislé kopie. Je to technické rozdělení jednoho logického katalogu do menších souborů. Stabilní ID a centrální index zachovají jednotný celek.

### 4.2 Cílová adresářová struktura

Všechny datové JSON soubory se ukládají přímo do jednoho adresáře `data/seed_priprava/`. Nevytvářejí se podadresáře podle typu entity, roku, kapely ani jiného kritéria.

```text
data/seed_priprava/
├── docs/
│   └── README.md
├── index.json
├── status.json
├── band_the-fialky_cz.json
├── band_vision-days_cz.json
├── event_ab.json
├── event_zp.json
├── venue_ab.json
├── venue_zp.json
├── tour.json
├── source_ab.json
└── ...
```

- `docs/README.md` je jediná dokumentace uvnitř `data/seed_priprava/`.
- `index.json` mapuje každé stabilní ID na typ záznamu a relativní cestu k souboru.
- `status.json` obsahuje stav přípravy, počty, poslední kontrolu integrity a frontu otevřených úkolů. Není kopií katalogových záznamů.
- Všechny soubory `band_*.json`, `event_*.json`, `venue_*.json`, `source_*.json` a jediný společný `tour.json` leží přímo v tomto adresáři.
- Předpona určuje typ záznamu. Soubory kapel se nově pojmenovávají podle normalizovaného názvu a ISO 3166-1 alpha-2 kódu země; ostatní typy se nadále řídí pravidly níže.
- Každá entita existuje právě jednou. Event se nekopíruje do souborů jednotlivých kapel.
- Výzkumné větve se vedou přes stejné katalogové záznamy a úkoly v `status.json`; nesmí vznikat paralelní katalog.

### 4.3 Rozdělení katalogových souborů

Místa, turné a zdroje se ukládají podle prvních dvou písmen normalizovaného názvu entity; kapely používají samostatné pojmenování podle normalizovaného názvu a ISO2 země. **Akce se povinně rozdělují podle kalendářního roku začátku akce**.

- **Kapely:** `band_<nazev>_<iso2>.json`, například `band_the-fialky_cz.json` nebo `band_vision-days_cz.json`. Název se zapisuje jako čitelný slug normalizovaného jména: malá písmena, bez diakritiky, mezery a oddělovače se převedou na pomlčky, odstraní se interpunkce. `iso2` je malé ISO 3166-1 alpha-2 `country_code` kapely. Pokud již existuje soubor se stejným normalizovaným názvem i stejným ISO2, další dostane pořadové rozlišení před kódem země: `band_<nazev>-2_<iso2>.json`, dále `-3`, `-4` atd. Pořadí se přiděluje podle již obsazených názvů souborů; existující soubor se nepřepisuje ani neslučuje automaticky. Stejný název kapely v jiné zemi má jiný ISO2 a tedy samostatný soubor.
- Akce: `event_<YYYY>_<písmena>.json`, například `event_2004_dp.json`, `event_2008_pu.json`.
- Místa: `venue_<písmena>.json`.
- Turné: všechna turné jsou společně v jediném souboru `tour.json`.
- Zdroje: `source_<písmena>.json`.

U akcí se rok bere z `date_from` a prefix z prvních dvou znaků normalizovaného `name`. Například „Punk Island vol. 7“ → `punkislandvol7` → `event_2008_pu.json`. Pokud název nemá žádný použitelný znak, použije se stabilní ID; pokud `date_from` není známé, použije se zvláštní pracovní soubor `event_unknown_<písmena>.json` a po zjištění roku se záznam přesune. Akce s rozsahem přes dva kalendářní roky patří podle roku `date_from` pouze do jednoho souboru.

Normalizace pro abecední skupiny ostatních typů: převést na malá písmena, odstranit diakritiku, mezery, interpunkci a všechny znaky kromě písmen a číslic; použít první dva zbývající znaky. Pokud zůstane jediný znak, použít jeden znak; pokud nezůstane žádný, použít stabilní ID. Pro kapely platí samostatné pojmenování čitelným slugem uvedené výše.

Příklad pro kapely: „The Fialky“ (CZ) → `the-fialky` → `band_the-fialky_cz.json`; druhý samostatný záznam se stejným normalizovaným názvem v CZ → `band_the-fialky-2_cz.json`. Příklad pro akce: „Punk Island vol. 7“ s `date_from=2008-07-18` → `event_2008_pu.json`.

Každý soubor obsahuje JSON pole objektů stejného typu a skupiny. U akcí musí všechny záznamy sdílet stejný rok `date_from` a stejný dvoupísmenný prefix názvu. Při překročení doporučené velikosti se použije pokračovací soubor, například `event_2008_pu_2.json`; přesné cesty všech ID se aktualizují v indexu.

### 4.4 Velikost souborů a index

- Cílová velikost jednoho souboru je přibližně **50–100 KB**.
- **150 KB je maximální doporučená velikost**. Při přiblížení k limitu se založí pokračovací soubor pro stejnou abecední skupinu.
- Názvy souborů jsou stabilní podle typu a identifikace entity; u kapel se používá normalizovaný název + ISO2 a případný pořadový suffix při kolizi, u ostatních typů platí jejich abecední skupina; nepoužívá se číslování celého katalogu.
- Existující ID se aktualizuje v souboru určeném jeho aktuální abecední skupinou. Při opravě názvu, která změní skupinu, se záznam přesune do odpovídajícího souboru a současně se aktualizuje index; ID zůstává stejné.
- Při mazání nebo sloučení duplicit se aktualizují všechny vazby a index.
- Při přeuspořádání nebo rozdělení souborů se současně přegeneruje `index.json` a provede kontrola všech referencí.

`index.json` mapuje každé stabilní ID na typ a relativní cestu, například:

```json
{
  "bands": {
    "vision-days": "band_vi.json"
  },
  "events": {
    "punk-island-vol-7-2008-dobrohost": "event_2008_pu.json"
  },
  "venues": {
    "melodka-pisarecka-brno": "venue_me.json"
  }
}
```

Ukázka je pouze ilustrativní. Skutečné ID a cesty se zapisují výhradně podle existujících dat. Index se generuje z katalogových souborů; ruční změna indexu bez odpovídající změny dat je zakázaná.

### 4.5 Formát záznamů a vazby

- Každý objekt musí mít stabilní `id`.
- Kapela obsahuje profilové údaje, členy, diskografii v poli `discography` a vazby na eventy/zdroje podle jednotného schématu. Diskografie se neukládá do samostatných souborů.
- Event obsahuje datum nebo rozsah, město, zemi, stav, venue ID, účinkující, časy vystoupení a zdroje, pokud jsou doložené.
- Venue obsahuje název, město, stát, adresu, GPS, kontakty a zdroje; neověřené hodnoty zůstávají `null`.
- Tour obsahuje stabilní `tour_id`, společný `name`, nepovinné `url` a pole `stops` se stabilními ID eventů. Všechna turné jsou v jediném `tour.json`.
- Source obsahuje URL, typ, datum kontroly, popis toho, co dokládá, a případná omezení.
- Zpětné vazby (například event IDs u kapely) se udržují konzistentní s primárními vazbami. Po každé dávce se ověří obě strany vztahu.
- Jeden zdroj může dokládat více záznamů; zdroj se neduplikuje jen kvůli tomu, že je použit u více entit.

### 4.6 Pravidla práce se soubory

1. Před zápisem načti z indexu soubor odpovídající ID.
2. Ověř, zda záznam již neexistuje pod stejným nebo variantním názvem.
3. Aktualizuj existující záznam nebo přidej nový do správného abecedního souboru.
4. Aktualizuj všechny dotčené vazby.
5. Přegeneruj index a aktualizuj status/checkpoint.
6. Proveď kontrolu duplicit ID, osiřelých vazeb, chybějících zdrojů a velikosti souborů.
7. Změny zapisuj do GitHubu po logických dávkách; nikdy nepřepisuj starší obsah bez načtení aktuální verze.
8. Do produkce se nic neimportuje. SQL pending se připravuje až samostatně z ověřených souborů a pouze pro instalační seed.

### 4.7 Co do souborů nepatří

- Výzkumné poznámky, seznamy dotazů a checkpointy se nevkládají do katalogu kapel/akcí jako falešné entity.
- Tentýž event se nekopíruje do samostatných souborů jednotlivých kapel.
- Neověřené kandidáty lze evidovat jako pracovní entity se stavem a zdroji, ale nesmějí se vydávat za ověřené.
- Obrázky se neukládají jako base64 do JSON; eviduje se ověřená URL a její zdroj.

## 5. Kontrola kvality a integrita

Po každé výzkumné dávce zkontrolovat:

- jedinečnost všech band/event/venue/tour/source ID;
- neexistenci duplicit stejné fyzické akce nebo místa;
- platnost všech odkazů mezi entitami;
- existenci zdrojů u nových údajů a vazeb;
- konzistenci zpětných vazeb;
- správné stavy `pending`, `announced`, `cancelled` nebo jiný definovaný stav;
- správné rozlišení festivalových ročníků, dnů a turné;
- velikost každého souboru a správnost `index.json`;
- skutečnost, že se nezměnila produkční databáze ani produkční katalog.

Chybějící venue, lineup nebo čas se nesmí automaticky doplnit odhadem. Kontrola integrity má chybu nebo mezeru nahlásit, nikoli ji maskovat.

## 6. Výzkumný cyklus a rekurze

Základní cyklus:

**kapela → koncertní archiv → akce → kompletní line-up → další kapely → jejich koncerty → místa a pořadatelé → další akce → nové zdroje → další kolo.**

- Projít celý dostupný archiv každé prioritní kapely.
- Každou nalezenou akci deduplikovat podle stabilní identity, data a místa.
- U každé relevantní akce dohledat kompletní program, nikoli jen kapelu, přes kterou byla nalezena.
- Každou novou CZ/SK prioritní kapelu zařadit do fronty dalšího průzkumu.
- U každého nového místa ověřit identitu, adresu a historii; při změně adresy vést samostatné fyzické místo.
- Přes pořadatele, festivaly a kluby hledat další relevantní akce.
- Hloubka se počítá od konkrétního kořene; maximem je 10 hran. Větve se nesmějí zaměňovat ani ztratit.
- Průběžně zaznamenávat, co bylo prohledáno, co se našlo a co zůstává otevřené, aby se práce neopakovala.

## 7. Festivaly, turné a zvláštní případy

- Každý ročník festivalu je samostatná akce.
- Vícedenní festival má rozsah od–do; denní program se rozlišuje, pokud je doložen.
- Festivalový areál a název festivalu nejsou automaticky totéž.
- Turné je samostatný nadřazený záznam jen tehdy, když je společný název/trasa doložena.
- Každá zastávka turné je samostatná akce se svým datem, místem, line-upem a časy.
- Předkapely a hosté se nepřenášejí automaticky na všechny zastávky.
- Zrušené termíny se evidují jako zrušené, nikoli jako odehrané.
- U historického klubu se eviduje konkrétní adresa a období působení pouze tehdy, když je doloženo.

## 8. Specifická pravidla větve Vision Days

- Výchozí kapela: Vision Days (CZ), původ Brněnec.
- Každá akce musí mít doloženou vazbu na Vision Days a konkrétní místo, pokud je místo ve zdroji uvedeno.
- U každé akce se hledá kompletní lineup a časy, nikoli pouze spoluúčinkující uvedení v názvu.
- CZ/SK kapely z line-upů vstupují do rekurzivního výzkumu; zahraniční kapely se evidují jako účinkující bez samostatného rozvíjení historie.
- Zahraniční koncerty Vision Days a jejich místa se evidují stejně jako domácí.
- Místa bez ověřené adresy se dohledávají samostatně podle názvu a města. Historické adresy se vedou odděleně.
- Oficiální historie kapely, její koncertní kalendář a archiv Darkzin jsou hlavními seznamovými zdroji. Setlist.fm a Concert Archives jsou doplňkové; absence záznamu neznamená, že se koncert nekonal.
- Anomálie Rakovník 26. 4. 2025: zdrojový název uvádí „E!E & Vision Days - Rakovník 2024“, přestože datum je 2025; nutno ověřit.
- Rozpor v Rakovníku: oficiální kalendář Vision Days uvádí Dům osvěty, Darkzin Multižánrový Klub Živák. Nezaměňovat bez ověření.
- Kontaktní pole: kapela `name`, `country_code`, `city`, `url`, `phone`; místo `name`, `city`, `country_code`, `address`, `gps`, `phone`, `url`; akce `url`, `phone` vedle ostatních údajů. Neznámé hodnoty jsou `null`.
- GPS musí odpovídat fyzické adrese, nikoli středu města. Telefon se ukládá v mezinárodním formátu, pokud je doložen.
- Volitelné `logo_url` u kapely a `poster_url` u akce musí odkazovat na ověřené logo/plakát a mít odpovídající zdroj. Fotografie není logo ani plakát.
- Cena akce má strukturu měny a jednotlivých cenových hladin; zdarma lze uvést jako částku 0 s poznámkou. Neověřená cena se vynechá.

## 9. Aktuální stav po vyčištění JSON

Dne 30. 11. 2026 bylo na žádost uživatele odstraněno všech 115 tehdejších JSON souborů z `data/seed_priprava/`. README dokumentace a historické výzkumné poznámky zůstaly zachovány. Produkční data nebyla změněna.

Nový katalog se začal znovu plnit 1. 12. 2026. Aktuálně obsahuje:
- 1 profil kapely: `band_hrdinove-nove-fronty_cz.json`;
- diskografii HNF uloženou přímo v profilu kapely (18 doložených vydání);
- 15 záznamů zdrojů v `source_hn.json`;
- centrální `index.json` a `status.json`.

Aktuální počty po první obnovené dávce HNF jsou 6 kapel, 3 akce, 1 místo, 0 turné a 30 zdrojů. HNF má 20 položek diskografie přímo ve svém profilu. Zapsán je první oficiální koncert HNF ve Zborné (2. 11. 1985), koncert 10 let punku (4. 10. 1986) a návratový koncert na PUNK PICNIC 15 (6. 8. 2022). U druhé akce jsou čtyři účasti potvrzeny post-event reportem a dvě zůstávají pouze announced podle archivu místa.

Další práce pokračuje koncertní historií HNF 1985–1988 a ověřováním dalších koncertů po návratu. Pět dalších profilů vzniklo kvůli line-upu PUNK PICNIC 15; jejich samostatný výzkum historie a diskografie je otevřený. Nesmí se obnovit starý model kapelních a ročních JSON kopií.

### Historický snapshot před odstraněním

Poslední zaznamenaná kontrola uváděla přibližně 2 120 akcí, 966 kapel, 724 míst, 991 zdrojů a 22 turné; tyto počty pocházejí z různých kontrolních okamžiků a v původních poznámkách se mírně rozcházejí. Všechny připravované záznamy měly stav `pending`. Uváděné SQL soubory 70–74 byly pouze instalační seed a jejich regenerace byla označena jako nutná. Tyto SQL soubory nejsou součástí nového pracovního JSON katalogu a produkce nebyla změněna.

## 10. Historický výzkumný deník a převzaté poznámky

Následující části zachovávají dosavadní výzkumné poznatky, rozhodnutí a otevřené úkoly z původních dokumentů. Odkazy na dřívější JSON archivy jsou historické názvy souborů; tyto soubory byly odstraněny. Nejde o aktuální umístění dat.

### 10.1 Původní deník artist-network

# Koncertní síť – výchozí kapely

Tato pracovní větev rozšiřuje seed K&F přes koncertní archivy výchozích kapel a dále přes line-upy jejich akcí. Všechny nové návrhy zůstávají `pending`; produkční katalog ani databáze nebyly měněny.

## Výchozí kapely
- Stopif
- Davová Psychóza
- Slobodná Európa
- Inseminační stanice
- Zuby nehty

## Zapsané koncertní archivy
- `festivals/punk-island/events.json` – historické ročníky Punk Island 2002–2008 a obnovená série Cestujúci Punk Island Fest 2025–2027; 12 samostatných akcí, neúplné historické line-upy označeny.
- `bands/stopif/events-2021-2026.json` – 7 akcí z let 2021–2026 včetně festivalů, klubových koncertů a společných line-upů.
- `bands/davova-psychoza/events-2022.json` – 20 záznamů 35 rokov tour 2022, včetně doložených supportů a festivalových sestav.
- `bands/davova-psychoza/events-2025.json` – 24 záznamů: 23 zastávek 2025 tour a společná akce Marcel & Davová Psychóza na Subzero.
- `bands/slobodna-europa/events-2020.json` – koncertní záznam 2020.
- `bands/slobodna-europa/events-2022.json` – 10 koncertních uzlů z jarního a prosincového Kristove roky Tour 2022; neúplně ověřené venue zůstávají bez katalogové vazby.
- `bands/slobodna-europa/events-2022-followup.json` – dalších 10 uzlů: Pohoda 2022, Punkáči deťom 2022, letní koncert v Bratislavě, zrušený koncert v Košicích a 6 prosincových zastávek turné.
- `bands/slobodna-europa/events-2023.json` – Grape, Topfest a Majestic Music Club 2023.
- `bands/slobodna-europa/events-2024.json` – 10 koncertních a festivalových záznamů.
- `bands/slobodna-europa/events-2025.json` – 5 koncertních a festivalových záznamů.
- `bands/slobodna-europa/events-2026.json` – 9 záznamů včetně společných koncertů s Chiki Liki Tu-a.
- `bands/inseminacnistanice/events-2022-2026.json` – 10 dostupných festivalových záznamů; ročníky Brněnecfestu 2025 a 2026 mají kompletní oznámené line-upy.
- `bands/zuby-nehty/events-2025.json` – společná akce na Subzero s Chorobopop, Lidské zdroje a Marcel & Davová Psychóza.
- `bands/zuby-nehty/events-2026.json` – koncert KC Kaštan Praha.
- `bands/fajront/events-2025-2026.json` – 13 koncertů Fajrontu a 50 vazeb na účinkující.
- `bands/fajront/events-2023-2024.json` – 17 koncertů a 64 vazeb na účinkující.
- `bands/fajront/events-2020-2022.json` – 17 koncertů a 70 vazeb na účinkující.
- `bands/dasa-fon-flasa/events-2020.json` – 14 vybraných akcí z archivu 2020 (celkem 42 evidovaných akcí v tomto roce; další záznamy se doplní).
- `bands/pivnica/events-2026.json` – společný koncert Pivnica, Fajront a Sicherhatesystem.

## Vazby
- Každá akce obsahuje `performers_announced`, `band_ids` a `venue_id`.
- Všechny dosud zapsané akce mají vazbu na katalogové ID místa.
- Nově objevené kapely jsou doplněny do `bands.json`; jejich koncertní vazby jsou v poli `band_ids`.
- Nově objevená místa jsou doplněna do `venues.json`; přesné adresy se nevyplňují bez samostatného ověření.
- U neúplných sestav se používá `named_co_performers_only`; kompletní sestava se označuje pouze tam, kde ji zdroj skutečně uvádí.
- Jedna kapela může být nalezena přes více kořenů; entity se deduplikují podle stabilního ID.
- Hloubka průzkumu je až 10 hran od výchozích kapel; počet záznamů v jedné vrstvě není omezen.

## Průběžný stav k 30. 11. 2026
- 163 záznamů akcí napříč kapelními archivy, 161 unikátních ID akcí (sdílené akce zahrnují Subzero, koncert Davové Psychózy + My o Vlkoch 31. 10. 2025 a Benefit pre VLKa 7. 11. 2026).
- 91 nově doplněných profilů kapel v centrálním katalogu.
- 70 nových míst doplněných do centrálního katalogu.
- 22 nových zdrojů doplněných do `sources.json`.
- Aktuální počty pracovních katalogů při kontrole 30. 11. 2026: 762 kapel, 681 míst a 806 zdrojů (počty převzaty přímo z bands.json, venues.json a sources.json).
- Další archivní ročníky a další úrovně kapelních vazeb zůstávají k průzkumu.

## Pravidla dalšího průzkumu
1. Projít celý dostupný koncertní archiv každé výchozí kapely.
2. Z každé akce převzít všechny doložené účinkující a místo.
3. Přes každou nově nalezenou CZ/SK kapelu pokračovat do jejího koncertního archivu.
4. Evidovat společné koncerty, festivalové line-upy, split nahrávky a personální vazby jako odlišné typy vztahů.
5. Nepovažovat podobný žánr ani pouhou zmínku za doloženou vazbu.


## Pokračování výzkumu – Dáša Fon Fľaša 2020 (30. 11. 2026)
- Navázáno na nedokončený archivní rok 2020, ve kterém Bandzone uvádí 42 koncertních záznamů; původní výběr obsahoval 14 akcí.
- Jednotlivě otevřeno a zkontrolováno prvních 10 položek archivu (2.–23. 1. 2020). Výsledek je uložen v `bands/dasa-fon-flasa/audit-2020-first10.json`.
- Zkontrolované kandidáty zatím nepřičítat k počtu seed akcí: nejprve je nutné porovnat jejich identitu s existujícími 14 záznamy. Stav auditu je `dedup_required`.
- V line-upech se nově objevují kandidáti Zatmenie Mysle, Punkreas, Ctib a Johnny Násilník. U Johnny Násilník je nutné samostatně ověřit identitu; Bandzone uvádí, že kapela nemá profil.
- Záznamy z Koperu, Postojny, Rijeky, Puly a Novi Marofu jsou zahraniční koncerty slovenské prioritní kapely, proto zůstávají v rozsahu. U TBA v Koperu se nesmí vytvářet konkrétní venue.
- Další pokračování: otevřít položky archivu od 24. 1. 2020, ověřit jejich detaily, deduplikovat proti stávajícím akcím a následně rozšířit koncertní historii nových prioritních CZ/SK kapel. Hloubka celé sítě zůstává maximálně 10 hran od výchozích kapel.


## Pokračování výzkumu – Slobodná Európa 2022 (30. 11. 2026)
- Doplněna samostatná větev `bands/slobodna-europa/events-2022.json` s 10 koncertními uzly z jarního a prosincového Kristove roky Tour 2022.
- Jarní část: Zvolen 1. 4., Košice 2. 4., Vrútky 22. 4., Nitra 23. 4., Brno 28. 4., Praha 29. 4., Trenčín 7. 5. a Bratislava 13. 5. 2022.
- Prosincová část: Piešťany 2. 12. a Trnava 3. 12. 2022. U trnavského koncertu oficiální detail místa potvrzuje také čas 20:00 a sál Malý Berlín – Hlavná sála.
- Zaznamenáni výslovně uvedení hosté: Catastrofy (Brno, Praha) a Bez ladu a skladu (Bratislava). Neúplné sestavy nebyly domýšleny.
- Bratislavský koncert byl přesunut z původně avizovaného 6. 5. na 13. 5.; do sítě je vložen pouze platný aktualizovaný termín.
- Doplněny 3 zdroje do `sources.json` a 10 event vazeb do profilu `slobodna-europa` v `bands.json`.
- Některá místa (Dom kultúry ŽSR, Frankie Rock Club, Piano Club a Žiwell) zatím nemají bezpečně potvrzené katalogové ID; vazby zůstávají prázdné a čekají na ověření. Nejsou vytvářeny odhadem.
- Stav nových záznamů zůstává `pending`; část termínů je doložena oznámením turné, nikoli samostatným potvrzením skutečného odehrání.
- Další úloha: dohledat detailní potvrzení zbývajících zastávek, ověřit čtyři nepropojená místa a rozšířit line-upy tam, kde existují další doložené účinkující.


## Pokračování výzkumu – Slobodná Európa 2022, další uzly (30. 11. 2026)
- Doplněn soubor `bands/slobodna-europa/events-2022-followup.json` s 10 dalšími uzly. Navazuje na první desítku jarního/zimního turné a neopakuje její event IDs.
- Letní uzly: Pohoda Festival (7.–9. 7.; přesný den vystoupení Slobodné Európy není doložen), zrušený koncert Slobodná Európa & Catastrofy v Košicích 22. 7., Punkáči deťom (24.–27. 8.; přesný den kapely není doložen) a koncert na Pláži pod Ufom v Bratislavě 27. 8. s harmonogramem Catastrofy 20:00 / Slobodná Európa 21:00.
- Prosincové uzly: Banská Bystrica 9. 12., Skalica 10. 12., Žilina 17. 12., Bratislava 24. 12., Košice 25. 12. a Prešov 26. 12. 2022. První dvě zastávky mají doplňující nezávislé potvrzení; zbylé čtyři jsou doloženy přehledem turné Nádvorie a zůstávají ohlášené, dokud nebude nalezen report.
- Zrušený koncert v Košicích je veden jako `cancelled`, nikoli jako odehraná akce. Festivalové datum se nesmí zaměnit za přesný hrací den kapely.
- Doplněno 8 zdrojů do `sources.json` a 10 event vazeb do profilu `slobodna-europa` v `bands.json`.
- Doplněna 3 místa do `venues.json`: Robotnícky dom (adresa potvrzena městským programem), Orlovňa (místo potvrzeno, adresa neověřena) a Pláž pod Ufom (místo potvrzeno, adresa neověřena). Všechna zůstávají `pending`.
- U Punkáči deťom je uložen zveřejněný lineup jako názvy účinkujících. Jednotlivé band IDs se doplní až po deduplikaci; nevytvářet nové kapely jen podle textové varianty názvu.
- Další úloha: dohledat přesný hrací den Slobodné Európy na Pohodě a Punkáči deťom, ověřit čtyři zbývající prosincové zastávky a rozpracovat festivalový lineup Punkáči deťom jako samostatnou síť kapel a dalších akcí.


## Pokračování výzkumu – Punk Island, všechny dohledané ročníky (30. 11. 2026)
- Založena samostatná větev `festivals/punk-island/events.json`.
- Historická open-air řada v Dobrohošti: 2002 (vol. 1), 2003 (pravděpodobně vol. 2 – číslování není přímo potvrzeno), 2004 (vol. 3), 2005 (IV), 2006 (vol. 5), 2007 (vol. 6) a 2008 (poslední původní ročník).
- Roky 2003–2007 mají doložená data 18.–19. 7. 2003, 16.–17. 7. 2004, 22.–23. 7. 2005, 21.–22. 7. 2006 a 20.–21. 7. 2007. Pro rok 2002 je doložen 19. 7.; pro 2008 18.–19. 7.
- U ročníků 2004, 2005, 2006 a 2007 jsou zapsány dostupné sestavy; 2007 má časový program po dnech. U 2002, 2003 a 2008 zůstává lineup částečný. Nejsou přenášena jména z jiných ročníků.
- Návrat po 17 letech proběhl v klubovém formátu Cestujúci Punk Island Fest: Bratislava 19. 12. 2025 (MMC), Košice 24. 1. 2026 (Collosseum). Další pokračování vol. 2 je oznámeno pro Bratislavu 18. 12. 2026, Košice 23. 1. 2027 a Banskou Bystrici 20. 2. 2027.
- Zapsáno celkem 12 samostatných event uzlů; festivalový areál Dobrohošť a Urban Spot byly doplněny do `venues.json`. Existující místa MMC, Collosseum a Randal Club jsou propojena na existující venue IDs.
- Přidány zdroje k ročníkům 2002–2008 a obnovené sérii 2025–2027. Do katalogu kapel byla doplněna ZÓNA A a existující profily byly propojeny s příslušnými festivalovými akcemi.
- Všechna data zůstávají `pending`; produkce nebyla změněna.
- Otevřené úkoly: ověřit úplné line-upy 2002, 2003 a 2008; dohledat dobové plakáty a původní oficiální archiv festivalu; potvrdit přesné venue/adresu areálu Dobrohošť; rozšířit line-upy 2004–2006 z plakátů a fotografií; dohledat další účinkující a jejich koncertní síť do hloubky 10 hran.


## Dohledání line-upů a místa – Punk Island 2002–2008 (30. 11. 2026)
- Zpřesněn archiv `festivals/punk-island/events.json` podle dobových a nezávislých zdrojů.
- 2002: oficiální koncertní archiv ZÓNY A potvrzuje 19. 7. 2002 „Punk Island vol. 1“ a spoluúčast Konfliktu a Auróry. Kompletní lineup ani časový program se nepodařilo dohledat.
- 2003: Setlist.fm eviduje 18.–19. 7. a devět kapel rozdělených podle dnů; archiv Totálního nasazení potvrzuje 19. 7. a uvádí navíc Zónu A, N.V.Ú., Davovou psychózu, Horkýže slíže a Volant. Číslování jako vol. 2 je pravděpodobné z návaznosti ročníků 2002 vol. 1 a 2004 vol. 3, ale přímý plakát nebyl nalezen. Setlist.fm navíc chybně/rozporně označuje 2003 jako první festival – rozpor je ponechán v poznámce, neřešen odhadem.
- 2004: report Metalopolis doplnil další skutečně popsané účinkující: Mladé rozlety, Pexeso, Lecsapunk a Taumaturgia; popisuje také vystoupení Zóny A, Hétköznapi Csalódások, Konfliktu, Slobodné Európy, Prosektury, S.P.S., HT, Regatta 69 a Speichelbroiss. Setlist.fm eviduje jen šest kapel, proto není považován za úplný lineup.
- 2005: opraveno rozdělení programu na pátek 22. 7. a sobotu 23. 7. PUNKGEN a dobový Punk Portál zveřejňují podobné, ale ne zcela totožné sestavy. Obě verze jsou uloženy odděleně v `lineup_variants`; sjednocený seznam je jen souhrn názvů, nikoli definitivní pořadí ani definitivní denní program.
- 2006: doplněn podrobný dvoudenní lineup z PUNKGEN. Setlist.fm potvrzuje menší výběr 17 kapel a rozdělení hlavních jmen mezi oba dny.
- 2007: doplněn kompletní časový program 38 vystoupení z dobového Punk Portálu. Časy jsou uloženy po dnech v poli `performances`; páteční a sobotní lineup se neslévá.
- 2008: PUNKGEN rozšiřuje lineup na 39 uvedených názvů. Cicušky nezávisle potvrzují svůj páteční slot 18. 7. 2008 ve 14:40 a označují ročník za poslední původní ročník. Časy ostatních kapel nejsou domýšleny.
- Místo: Ticketportal 2007 popisuje areál jako umělý ostrov mezi starým a novým ramenem Dunaje, přibližně 7 km od Šamorína. Potvrzuje tím širší polohu festivalového areálu, nikoli přesnou adresu, parcelu ani GPS fotbalového hřiště. Adresa a souřadnice proto zůstávají prázdné.
- Z line-upů 2002–2008 je evidováno 194 výskytů názvů účinkujících. V `bands.json` bylo nově založeno 99 pracovních profilů pro dosud neevidované účinkující; země a žánry zůstávají nevyplněné, pokud je nelze bezpečně určit. Každý profil je propojen s konkrétním festivalovým eventem a zdrojem.
- Kontrola integrity po zápisu: 12 eventů v celé větvi (historické ročníky + obnovená série), žádné duplicitní event ID, žádné chybějící vazby na band/venue/source a žádné neplatné vazby Band–Event.
- Všechna nová a doplněná data zůstávají `pending`; produkce nebyla změněna.
- Další úkoly: dohledat plakát/kompletní lineup 2002, původní oficiální archiv festivalu a přesnou polohu hřiště; ověřit identitu a původ 99 nově evidovaných účinkujících; prozkoumat jejich další CZ/SK koncerty podle priority a pokračovat rekurzí do hloubky 10 hran.

## Ověřování identit účinkujících Punk Island (30. 11. 2026)
- Zahájena samostatná kontrola 133 profilů propojených s ročníky Punk Island 2002–2008; kontrolují se identita, země původu, žánry, domovské město, oficiální URL a zdrojové vazby.
- Doložené profily byly doplněny nebo opraveny: Hasiaci prístroj, Dritte Wahl, Barackca, Pexeso, Benjaming Band, A bude hůř, Uliczny Opryszek, Hoten Toten (HT), Švablast, Obliterate, Dogma Inc., Prosectura, Karpina, Kundotkov Syndróm, Zhoda Náhod, The Kľemones, Szakadék, Lükopodium, Vyčůrat a spát, Rockin' RockCats, Aurora, Rómeó Vérzik, Speichelbroiss a Frustkiller.
- U části dalších kapel byl doplněn pouze stát, pokud jej dobový program PUNKGEN/Punk Portál uvádí přímo vedle názvu. Takový štítek nedokládá automaticky město, žánr ani oficiální web.
- Zjištěny důležité žánrové odchylky od punku: Švablast, Obliterate a Dogma Inc. jsou metalové/hardcore projekty; Rockin' RockCats jsou rockabilly; Rómeó Vérzik je rock/hard rock. Tyto kapely zůstávají účinkujícími festivalu, ale nesmějí být chybně klasifikovány jako punk.
- Regatta 69, Mensen, Suffocate a další stejnojmenné kandidáty je nutné dále ověřit proti konkrétnímu festivalovému účinkujícímu; shoda názvu sama o sobě nestačí. U nejednoznačných identit zůstávají pole nevyplněná.
- Přidány přímé zdrojové záznamy do sources.json; aktualizace zůstávají v pracovním seedu data/seed_priprava/. Žádný import do produkce neproběhl.
- Další krok: pokračovat zbývajícími profily, zejména nejednoznačnými názvy z let 2002–2008, a následně rozšířit koncertní historii ověřených prioritních CZ/SK kapel do hloubky 10 hran.

## Průběžná kontrola profilu všech účinkujících Punk Island (30. 11. 2026, aktualizace)
- Kontrola registru proti 12 festivalovým eventům našla 133 unikátních band ID; všech 133 odkazuje na existující profil a všechny vazby na zdroje existují. Nejsou duplicitní band ID ani source ID.
- U 54 profilů jsou vyplněna všechna čtyři základní pole country_code, genres, city a url. Tento počet vyjadřuje úplnost polí, nikoli automaticky definitivní potvrzení identity každého stejnojmenného účinkujícího.
- Aktuálně zůstává bez země 61 profilů, bez žánru 72, bez města 78 a bez URL 77. Pole zůstávají prázdná, pokud nalezené zdroje nepotvrzují konkrétní údaj.
- Opraveny také žánrové záměny: Akela je maďarský power/thrash metal; Imodium český rock/post-grunge; Cadaveres maďarský hardcore/thrash metal; Hétköznapi Csalódások maďarský punk; Suffocate slovenský death metal/grindcore; Regatta 69 americký ska-punk; Sham 69 a Anti-Nowhere League britský punk; Sitňan a Začiatok konca slovenský punk; Vision Days český punk/ska-punk.
- U Regatta 69, Mensen, Suffocate, Bankrupt a dalších podobně pojmenovaných interpretů se musí zachovat rozdíl mezi doloženou existencí kapely a definitivním spárováním s konkrétním festivalovým účinkujícím. Poznámky u profilů výslovně zachycují případy, kde je identita pravděpodobná, ale nikoli nezávisle potvrzená.
- Další pokračování: došetřit zbývající profily s prázdnými poli, zejména jména z denních programů 2007 a 2008; následně dohledat oficiální profily, koncertní archivy a navazující CZ/SK koncertní historii ověřených prioritních kapel. Hloubka výzkumu zůstává až 10 hran.
- Kontrola se týkala pouze pracovních souborů data/seed_priprava/. Produkční databáze ani produkční seed nebyly změněny.
## Další ověření účinkujících – program 2007 a slovenské kapely (30. 11. 2026)
- Z programu PUNKGEN 2007 byly doplněny doložené země původu u Trvalé Následky (CZ), Brambilla (AT), Falošní Obvinení (CZ), Noman's Band (RO), Wergljuv Pjos (CZ), Titosbojs (HR), Schlepphoden (DE), Lay Out The Traps (GB) a Menace (GB). Samotný programový štítek země nedokládá žánr ani město.
- Zpřesněny profily PDP / Poďme do práce, Hospital Bukra, Drek u pest, Przeciw, Ska-Pécs a Ex-Tip podle specializovaných a lokálních zdrojů.
- Oficiální biografie nyní dokládají také Slobodnou Európu (Bratislava, punk rock) a Odpad (Martin, punk). Hasiaci prístroj má doplněn další nezávislý profilový zdroj.
- U nejednoznačných jmen zůstávají pole prázdná. Nejsou doplňovány domnělé profily podle podobného názvu.
- Aktuální kontrola po této dávce: 133/133 band ID má existující profil, všechny zdrojové vazby jsou platné a bez duplicit. Úplná pole country + genres + city + url má 59 profilů; zbývá doplnit zemi u 46, žánr u 67, město u 72 a URL u 70 profilů. Neznámé údaje se nedoplňují odhadem.


## Pokračování výzkumu – Punkreas, prvních 10 koncertních uzlů (2026-11-30)
- Založena větev `bands/punkreas/events-2004-2016.json` s deseti samostatnými koncertními uzly z let 2004–2016.
- Zdroje: oficiální koncertní archiv Ravenclaw (2 koncerty v Redutě, Moldava nad Bodvou), archiv PUNKGEN 2005 (6 koncertů v Košicích, Bardejově, Trenčíně, Zvolenu a Železné Breznici) a archiv Sitňanu (koncert v KD Podlavice 2006 a Punkáči deťom v Opatovcích 2016).
- Nově potvrzené vazby na existující profily: HOTEN TOTEN (HT), ODPAD, PICASSO BLOT, FATAL ERROR, ŠHT, SITŇAN, NEKULTÚRA, DIMENZIA X, KONFLIKT, TRI GROŠE a KARPINA. Nejednoznační účinkující zůstávají pouze jako názvy v line-upu bez automatického spárování.
- Do `venues.json` přidáno 7 historických míst: Reduta (Moldava nad Bodvou), Butterfly Club (Košice), Rocker café (Bardejov), Hala Somer – Merina (Trenčín), Ave pub (Zvolen), Ranč 38 (Železná Breznica) a KD Podlavice (Banská Bystrica). Adresy a GPS zůstávají prázdné, protože použité archivy je nedokládají.
- Punkreasův profil byl doplněn o ověřený žánr punk-metal, město Moldava nad Bodvou a oficiální web; všech deset event ID bylo připojeno k existujícímu profilu. Existující profily spoluúčinkujících byly propojeny pouze tam, kde byla identita jednoznačná.
- Všech 10 uzlů je `pending`; jde o retrospektivní archivní evidence, nikoli vždy o nezávislý report z koncertu. U Punkáči deťom 2016 zůstává přesný areál neověřený a venue_id prázdné.
- Žádná data nebyla importována do produkce. Další rekurzivní větev: projít koncertní archivy nově propojených prioritních CZ/SK kapel, začít HT, Sitňan, Nekultúra a Odpad; současně dohledat kompletní line-upy a přesné prostory u nových akcí. Hloubka celé sítě zůstává maximálně 10 hran.


## Rekurzivní pokračování přes spoluúčinkující Punkreasu – další koncertní uzly (2026-11-30)
- Navázáno přes kapely ODPAD, SITŇAN a HOTEN TOTEN (HT), které byly nalezeny v line-upech koncertů Punkreasu. Zapsány tři samostatné archivní větve; všechny záznamy zůstávají `pending`.
- `bands/odpad/events-2023-2025.json`: 10 nových akcí od 3. 3. 2023 do 17. 1. 2025. Oficiální koncertní archiv Odpad potvrzuje datum, akci a místo. U 3. 3. 2023 PUNKGEN nezávisle potvrzuje line-up DF, Odpad, Cliftons; u 21. 10. 2023 je sestava částečně doložena databází Festivaly.eu.
- `bands/sitnan/events-2026.json`: 3 nové akce – Včelín Martin (14. 3.), Weranda Bratislava (9. 5.) a Mariatchi Nitra (30. 5.). Zapsány všechny doložené názvy účinkujících; Pankhart a Hochštapleri nebyli automaticky spárováni s neověřenými profily.
- `bands/ht/events-2026.json`: Zatrest Fest vol. 5 v Chomoutově (20. 6. 2026), včetně kompletního oznámeného programu. HT je propojeno s existujícím profilem `ht`; duplicitní kandidátní profil `hoten-toten` zatím nebyl sloučen.
- Doplněny zdroje pro archiv Odpad, PUNKGEN 2023, koncertní archiv Sitňanu, detailní event stránky 2026 a program Zatrest Festu. Doplněna dvě místa: Vibes (Prešov) a TJ Sokol Chomoutov; adresy zůstávají prázdné, pokud nebyly doloženy.
- Nové event IDs byly před zápisem porovnány s event IDs všech existujících profilů kapel; duplicity nebyly nalezeny. Všechny vazby na katalogová band/venue/source IDs byly kontrolovány před zápisem.
- Další fronta: pokračovat přes DF, Cliftons, Editor, ŠHT, Zločin, Dimenzia X, Polnapol, Punk Floid a Čertůf Punk; nejprve ověřit identitu a prioritu CZ/SK, poté procházet koncertní archivy prioritních kapel. Hloubka celé sítě zůstává maximálně 10 hran.
- Produkční katalog ani databáze nebyly změněny.


## Punkreas – další dohledané koncerty 2022–2026 (2026-11-30)
- Přidán soubor `bands/punkreas/events-2022-2026-followup.json` s pěti novými, deduplikovanými uzly: The Casualties + Punkreas (Košice 12. 12. 2022), Punk Night Rebels (Ružomberok 21. 2. 2026), The Casualties + Punkreas (Košice 9. 6. 2026), Punkáči deťom 2026 (Opatovce 27.–29. 8.; přesný den Punkreasu neznámý) a Punkreas + Odpad + Sistem Error (Košice 13. 11. 2026).
- Punk Night Rebels má kompletní program potvrzený městským kalendářem: Punkreas, Municia, Rozruch, RRor a Zločin. Doplněno venue Piváreň Nové Korzo, Panská 1, Ružomberok.
- Koncert 13. 11. 2026 potvrzuje Metalmania, oficiální koncertní archiv Odpad a nezávislý kalendář Capeet; čas začátku 19:00. Třetí účinkující je zachován jako název „Sistem Error/Erorr“ bez automatického spárování profilu.
- Propojeny existující profily Punkreas, Odpad, Municia, Rozruch, RRor, Zločin a The Casualties. U The Casualties je rozšířena pouze vazba na konkrétní akce; samostatná zahraniční koncertní historie se nerozvíjí.
- Přidány čtyři zdroje a jedno místo. Všechna data zůstávají `pending`; produkce nebyla změněna.


## Další rekurze – Zločin, DF a Dimenzia X (2026-11-30)
- Z nových line-upů větví Punkreas/ODPAD/Sitňan pokračováno přes Zločin, DF a Dimenzia X. Zapsány 4 nové akce do samostatných větví `bands/zlocin/events-2026.json`, `bands/df/events-2026.json` a `bands/dimenzia-x/events-2026.json`.
- 20. 3. 2026 Bardejov, Bašta: POSTEA, ASO-NAGA, DF.
- 21. 3. 2026 Poprad, Tatran pub: POSTEA, ASO-NAGA, Zločin.
- 14. 5. 2026 Košice, Collosseum: M.D.C., Barackca, Dimenzia X.
- 7. 11. 2026 Košice, Collosseum: Benefit pre VLKa – Causa Motiva, My o Vlkoch, Dimenzia X. Program potvrzuje PUNKGEN a detail akce Corobime.sk.
- Propojeny existující profily POSTEA, ASO-NAGA, Zločin, DF, Dimenzia X, Barackca, Causa Motiva a My o Vlkoch. M.D.C. zůstává pouze oznámeným zahraničním účinkujícím bez samostatného rozvoje.
- Všechny čtyři event IDs byly před zápisem porovnány s existujícími vazbami; nové záznamy zůstávají pending a produkce nebyla změněna.


## Další rekurze – My o Vlkoch (2026-11-30)
- Z větví Dimenzia X a Causa Motiva pokračováno přes MY O VLKOCH. Zapsáno 5 nových koncertních uzlů v `bands/my-o-vlkoch/events-2026.json`.
- 17. 4. Bratislava – garáže pod Prístavným mostom: Godot Youth, My o Vlkoch, Pipesh, PLESEŇ.
- 29. 5. Prešov – 263 Klub: My o Vlkoch, UCHAFU, Causa Motiva; PUNKGEN a Hapsy uvádějí začátek 20:00.
- 5. 6. Banská Bystrica – Bosorka: Nabosoposkle, My o Vlkoch, Tvoi Postoi, xCHARLESDeLONGEx.
- 6. 6. Olomouc – SF Mini: My o Vlkoch, Tvoi Postoi, Nabosoposkle, Mekenzy.
- 11. 9. Košice-Kavečany – Chata Hrešná: FÄT, The Pau, Incriminate, My o Vlkoch, Causa Motiva.
- Propojeny existující profily všech jednoznačně identifikovaných kapel. xCHARLESDeLONGEx a FÄT zůstávají v oznámeném line-upu bez automatického spárování profilu.
- Všechna data zůstávají pending; produkce nebyla změněna.


## Rekurzivní pokračování – MY O VLKOCH, archivy 2025–2026 (2026-11-30)
- Prošel jsem další záznamy PUNKGEN 2025 a doplnil samostatnou větev `bands/my-o-vlkoch/events-2025.json` s pěti novými uzly: Bašta Bardejov (25. 1.), Collosseum Košice (20. 6.), HidePark Nitra (25. 7.), FFUD fest Sereď (8.–9. 8.) a Bašta Bardejov (14. 11.).
- Koncert Davové Psychózy, My o Vlkoch a Distax v Popradu 31. 10. 2025 nebyl duplikován; už je evidován ve větvi Davové Psychózy pod ID `davova-psychoza-2025-10-31-poprad`.
- Rozšířen archiv `bands/my-o-vlkoch/events-2026.json` o tři další uzly: Sibiř Brno (18. 4.), Collosseum Košice (1. 5.) a Fiesta Snina (30. 10.). Benefit pre VLKa 7. 11. 2026 je připojen pod existujícím sdíleným ID z větve Dimenzia X, bez vytvoření duplicitní akce.
- U všech nových uzlů jsou použita existující katalogová ID míst. Jednoznačně identifikované kapely byly propojeny s jejich profily; Berlin Manson, Kathaa a Nic Śmiesznego zůstávají pouze jako názvy účinkujících, dokud nebude ověřena jejich identita.
- U FFUD festu je zachováno datum festivalu 8.–9. 8.; přesný den vystoupení My o Vlkoch není doložen. Přeškrtnuté/zrušené kapely z programu nejsou vedeny jako vystupující.
- Přibylo 9 archivních záznamů, z toho 8 nových unikátních event ID a jedna vazba na již existující sdílenou akci. Katalogové počty kapel a míst se nemění; nebyly vytvářeny neověřené profily ani nová místa.
- Všechna data zůstávají `pending`; produkční katalog ani databáze nebyly změněny.
- Další fronta z této větve: ověřit identitu Berlin Manson, Kathaa a Nic Śmiesznego; následně projít koncertní archivy nově propojených prioritních kapel, zejména PIPESH, NABOSOPOSKLE, TVOI POSTOI, FUKOTY a SUMA. Pokračovat rekurzivně do hloubky 10 hran.


## Rekurzivní větev – Pod Parou 2008, první průchod 30 hran (2026-11-30)
- Výchozí festivalový uzel: Pod Parou 2008 (21.–23. 8. 2008, Liščí stezka u Moravské Třebové). Dobový line-up zveřejněný 24. 4. 2008 uvádí 48 účinkujících včetně PUNK FLOID; nezávislý dobový článek TN.cz potvrzuje konání festivalu 21.–23. 8. 2008 a vystoupení The Casualties, Totálního nasazení, Vyčůrat a spát a Čertůf Punk.
- Jako první rekurzivní větev zvolen PUNK FLOID, jehož účast na festivalu dokládá line-up a jehož oficiální archiv koncertů obsahuje samostatné záznamy pro rok 2008.
- Založen audit `festivals/pod-parou-2008/edges-01.json` s přesně 30 hranami PUNK FLOID → koncertní event IDs z roku 2008. Všech 30 event IDs již existovalo v profilu kapely v `bands.json`; nebyly znovu vytvořeny ani duplikovány.
- Rozsah první dávky: 19. 1. až 21. 6. 2008. Zahrnuje klubové koncerty i festivalové akce. Archiv uvádí u řady položek spoluúčinkující (např. Houba, Volant, Vision Days, N.V.Ú., Werglův Pjos, Znouzectnost, Tleskač a další); tyto vazby budou v následujícím průchodu ověřeny a napojeny na existující eventy, nikoli odhadnuty z pouhé žánrové podobnosti.
- Použitý oficiální archiv PUNK FLOID: https://www.punkfloid.com/2008-archiv-koncertu. Festivalový lineup: https://www.punk.cz/index.asp?menu=3&pgf0=20&record=7886&tot0=36. Nezávislé potvrzení konání a vybraných účinkujících: https://tn.nova.cz/zpravodajstvi/clanek/103879-galerie-punkovych-ucesu-tisice-pankacu-radi-pod-parou.
- Důležitá kontrola: archivní položka Pod Parou 23. 8. 2008 je již součástí výchozího festivalového uzlu a nesmí být založena podruhé jako samostatný koncert PUNK FLOID.
- Stav: pracovní audit pending. Produkční data nebyla změněna.
- Další průchod: z 30 existujících eventů doplnit a ověřit účinkující, venue IDs a případné další kapely; následně pokračovat přes další prioritní CZ/SK kapely z festivalového line-upu tak, aby celková rekurze nepřekročila 10 hran od kořene.


## Pod Parou 2008 – druhý a třetí průchod (2026-11-30)
- `edges-02-lineups-venues.json` doplňuje prvních 30 auditovaných koncertních uzlů o spoluúčinkující opsané z oficiálního archivu PUNK FLOID a o jednoznačně odpovídající existující `venue_id`.
- `edges-03-lineups-venues.json` pokračuje dalšími 29 uzly od 21. 6. do 20. 11. 2008. Výchozí festival Pod Parou 23. 8. je z dávky vynechán, protože jde o kořenovou akci a nesmí se duplikovat.
- V tomto průchodu nebyly vytvořeny duplicitní eventy ani venue entity. Event ID byla ověřena proti profilu PUNK FLOID v `bands.json`; místa byla připojena pouze při jednoznačné shodě v `venues.json`.
- Uvedení spoluúčinkující jsou jména z archivních položek, nikoli automaticky kompletní sestavy. Neznámé identity zůstávají bez `band_id`; neurčená místa bez `venue_id`. Všechny nové výzkumné vazby zůstávají `pending`.
- Další fronta: dokončit zbytek archivu PUNK FLOID 2008 (od 21. 11. do 27. 12.), následně rozšířit celé programy festivalových uzlů (Mighty Sounds, Sitňan Fest, Punk do Police, Útulek Fest, Recykl Fest a Pod Parou) a prioritní CZ/SK kapely z nich zařadit do dalších rekurzivních větví. Hloubka maximálně 10 hran; produkce beze změny.


## Pod Parou 2008 – dokončení archivu PUNK FLOID 2008 (2026-11-30)
- `edges-04-lineups-venues.json` doplňuje posledních 8 položek oficiálního archivu PUNK FLOID od 21. 11. do 27. 12. 2008. Tím je průchod archivem 2008 dokončen; kořenová akce Pod Parou 23. 8. zůstává jediným festivalovým uzlem a není duplikována.
- Závěrečné položky přidávají doložené spoluúčinkující: Sex Deviants a Kohout plaší smrt (Hořovice/Plzeň), The Fialky, Nežfaleš a Proti směru (Matrix), Dying Passion a další (Hajčuk), Confession (Lesnice), Exni!To a Vyčůrat a spát (Bunkr), Tass/RV4/Pray for Death/LPS (Kutná Hora), Wajgl a SPS (Kladno).
- Celý rok 2008 je nyní pokryt dávkami `edges-01` až `edges-04`: 30 + 29 + 8 nově zpracovaných archivních hran, mimo kořenový festival. Všechny event ID byly ověřeny proti profilu PUNK FLOID; žádný nový event nebyl vytvořen duplicitně.
- Následuje rozšíření festivalových line-upů a prioritních kapel z těchto společných akcí. Vše zůstává `pending`; produkce beze změny.


## Rekurzivní rozšíření přes Mighty Sounds 2008 (2026-11-30)
- Přes archivní koncertní uzel PUNK FLOID 18. 7. 2008 navázáno na ročník Mighty Sounds 2008. Oficiální festivalový archiv uvádí 88 položek line-upu na čtyřech stránkách.
- Celý oznámený roster je uložen v `festivals/pod-parou-2008/mighty-sounds-2008-lineup.json`. Zachováno všech 88 položek, přičemž po normalizaci zůstává 86 unikátních názvů kvůli variantám Random Hand a Pipes and Pints/Pipes & Pints.
- Připojeno 10 přesných shod na již existující profily: The Turbo AC's, PUNK FLOID, Sto zvířat, VOLANT, Totální Nasazení, Polemic, N.V.Ú., Exni!To, Apple Juice a Fast Food Orchestra. Ostatní identity zůstávají k ověření; žádné země ani nové profily nebyly domýšleny.
- Přidán zdroj `src-mighty-sounds-lineup-2008`. Oficiální line-up dokládá oznámené účinkující a žánrové štítky, nikoli skutečné odehrání, časy ani pořadí vystoupení.
- Další rekurze: ověřit CZ/SK původ a identitu nevyřešených kapel, propojit ty s existujícími profily a rozšířit koncertní historii prioritních CZ/SK kapel. Ostatní zahraniční interpreti zůstanou pouze účinkujícími festivalu. Vše pending, bez produkčního importu.


## Pod Parou 2008 – kompletní dobový line-up a rozšíření katalogu (2026-11-30)
- Ověřen celý seznam 48 ohlášených kapel z dobového článku Punk.cz z 24. 4. 2008. Přehled je uložen v `festivals/pod-parou-2008/lineup-48-punkcz.json`.
- Festivalový event byl navázán na existující ID `punkfloid-2008-08-23-moravska-trebova-pod-parou` z archivu PUNK FLOID; nebylo vytvořeno nové event ID ani duplicitní festivalová akce.
- Přesné shody byly napojeny na existující band profily. Po ověření původu byly do `bands.json` přidány nové CZ profily: HEEBIE JEEBIES (Hronov), SOUKROMEY POZEMEK (Příbram), MAD PIGS (Brno), IN PUBLIC ILL (Strašice), BELLA FICA (Ústí nad Labem) a zakázanÝovoce (Říčany). Každý profil má vlastní zdroj a vazbu na existující festivalový event ID.
- Zdroje identity: oficiální historie Heebie Jeebies; dobový katalog Punk.cz pro Soukromey pozemek a Bella Fica; Bandzone profily Mad Pigs a In Public Ill; oficiální historie zakázanÝovoce. Nové zdroje jsou zapsány v `sources.json`.
- Ostatní nepropojená jména (např. Tleskač, Werglův Pjos, Ska´N´Daal, Kulturní Zřízenost, Družba, Bojkot a další) zůstávají kandidáty k identifikaci. Země nejsou odvozovány z toho, že chybí v dobovém line-upu.
- Zdroj dokládá ohlášení účasti, nikoli skutečné odehrání každé kapely. Všech 48 položek je proto vedeno jako `announced_in_contemporary_lineup` a celý výzkum zůstává pending. Produkce nebyla změněna.
- Další rekurze: pro nově ověřené CZ kapely dohledat archivy koncertů a další sdílené akce; současně identifikovat dosud nerozpoznané položky festivalového programu a doplnit další relevantní CZ/SK kapely. Hloubka maximálně 10 hran.


## Rekurzivní větev IN PUBLIC ILL – koncertní archiv 2008 (2026-11-30)
- Z festivalového line-upu Pod Parou 2008 byla identifikována a ověřena česká kapela IN PUBLIC ILL (Strašice). Její Bandzone archiv uvádí 14 koncertních položek v roce 2008 včetně Pod Parou 23. 8.
- V `bands/in-public-ill/events-2008.json` je uloženo 14 položek. Třináct nových koncertních uzlů bylo připojeno do profilu IN PUBLIC ILL; festival 23. 8. používá již existující sdílené event ID `punkfloid-2008-08-23-moravska-trebova-pod-parou` a nebyl duplikován.
- Připojena existující ID spoluúčinkujících: SEX DEVIANTS, ZNOUZECTNOST, VISION DAYS, SAS, SVINĚ! a S.N.A.D. Jejich profily byly doplněny o nové event vazby. Ostatní názvy spoluúčinkujících zůstávají nerozpoznané a nebyly zakládány bez ověření.
- Jednoznačně nalezená existující místa byla připojena: Mlejn (Praha), Pod Kopcem (Plzeň) a Labe (Hořovice). Ostatní místa zůstávají pouze textovými údaji archivních záznamů, bez falešných venue ID.
- Zdroj `src-in-public-ill-archive-2008` byl přidán do `sources.json`. Archiv dokládá koncertní záznamy, nikoli vždy úplný line-up nebo čas vystoupení. Vše pending; produkce beze změny.
- Další fronta: rozšířit archiv zakázanÝovoce 2008 a dohledat koncertní archivy HEEBIE JEEBIES, MAD PIGS, SOUKROMEY POZEMEK a BELLA FICA; z nově nalezených společných akcí pokračovat přes další prioritní CZ/SK kapely.


## Rekurzivní větev zakázanÝovoce – koncertní archiv 2008 (2026-11-30)
- Přes oficiální archiv kapely byl zpracován celý seznam 58 položek koncertů roku 2008 v `bands/zakazany-ovoce/events-2008.json`.
- Založeno 57 nových event vazeb; záznam 22. 8. 2008 Moravská Třebová – Pod Parou byl připojen ke stávajícímu festivalovému ID `punkfloid-2008-08-23-moravska-trebova-pod-parou` (festival probíhal 21.–23. 8.). Nebyl vytvořen duplicitní event.
- U jednoznačných shod byla doplněna existující venue ID a zpětné `event_ids` v `venues.json`. U míst bez jednoznačné shody zůstává pouze text názvu/města a stav rozlišení.
- Zdroj `src-zakazany-ovoce-concert-archive` je oficiální archiv odehraných koncertů. Neuvádí line-up dalších účinkujících ani časy, proto nebyly domýšleny.
- Společně s větví IN PUBLIC ILL jsou nyní rozpracovány dvě nové CZ kapely nalezené v line-upu Pod Parou 2008. Další průchod: ověřit shody archivů proti již existujícím eventům, pokračovat HEEBIE JEEBIES, MAD PIGS, SOUKROMEY POZEMEK a BELLA FICA a z jejich koncertů rozšiřovat síť do maximální hloubky 10 hran.
- Všechny nové vazby zůstávají pending; produkce nebyla změněna.


## Koncertní síť 2026 – první průchod se dvěma hranami (30. 11. 2026)
- Vytvořen soubor `events-2026-known-bands.json` s 12 konkrétními akcemi a 12 unikátními event ID. Každá akce má doložené vazby na existující kapely a katalogové místo (Band → Event → Venue, dvě hrany).
- Zpracované akce: PUNKROCK ON THE ROAD (Bratislava 14. 3., Brno 28. 3., Pardubice 10. 4.), Tři sestry open air (Praha 22. 5.), Zakoule Punk Fest (Praha 18. 6.), Brněnecfest (4. 7.), Nežfaleš + Houba (Litoměřice 4. 9.), Punk Floid & Volant (Brno 3. 10.), Punk Floid / Volant tour (Lesnice 7. 11.), Krásný Volant fest (Pardubice 14. 11.), Nežfaleš + Volant (Jindřichův Hradec 21. 11.) a Punk Floid & Volant (Praha 27. 11.).
- Zásadní rozšíření line-upu: Zakoule Punk Fest má 8 doložených kapel a časy vystoupení; Brněnecfest má 18 doložených kapel a časový program 08:55–03:45. U Lesnice je neověřený textový účinkující Punkce ponechán bez band_id.
- Propojeno 25 různých existujících kapel; nebylo nutné zakládat duplicitní profily. Bylo doplněno 8 zdrojů do `sources.json`, 12 event vazeb do katalogu míst a odpovídající event IDs do profilů kapel.
- Zdroje: oficiální koncertní archivy Punk Floid, Volant, Nežfaleš a Totální nasazení a konkrétní detaily akcí Punk Floid.
- Rozsah této dávky je první ověřený výběr, nikoli úplná kontrola všech 768 kapel. Další průchod má pokračovat po prioritních CZ/SK kapelách a hledat alespoň jednu doloženou akci 2026 na kapelu, kde existuje veřejný archiv.
- Všechna data zůstávají `pending`; produkce nebyla změněna.


## Koncertní síť 2026 – druhý průchod (30. 11. 2026)
- Doplněno dalších 11 akcí: Pivnica/Fajront v Liptovském Mikuláši; koncerty Pivnica, NÄ, Empty Hall of Fame, Thalidomie, Causa Motiva, My o Vlkoch a Dimenzia X v Nitře a Košicích; šest akcí Slobodné Európy včetně posledních koncertů před pauzou; Zuby nehty v KC Kaštan.
- Nové propojené kapely z této dávky: Pivnica, Fajront, The Plan C, NÄ, Empty Hall of Fame, Thalidomie, Causa Motiva, My o Vlkoch, Dimenzia X, Adacta, Remdik, Tvoi Postoi, Slobodná Európa, Chiki Liki Tu-a, Bez ladu a skladu a Zuby nehty. Všechny už mají existující profily.
- Doplněno nové místo Sakura klub Zvolen s adresou z oficiálního webu. Ostatní místa byla propojena na existující venue IDs.
- PUNKGEN uvádí line-upy 31. 1., 6. 11., 7. 11. a 4. 12. 2026; oficiální web Slobodné Európy a tisková zpráva dokládají podzimní a vánoční termíny. Zuby nehty / Pěnička kurpunk je doloženo událostním katalogem; druhá kapela zůstává textovým účinkujícím bez profilu.
- Souhrn po dvou průchodech: 23 akcí, 25 kapel z první dávky + další existující kapely v druhé dávce, 5 zdrojů přidaných v této druhé dávce a 1 nové místo. Každá akce má doložené vazby Band → Event → Venue; hloubka je přesně 2 hrany.
- Všechny záznamy zůstávají `pending`; produkce nebyla změněna.


## Koncertní síť 2026 – třetí průchod přes PUNKGEN (30. 11. 2026)
- Doplněno dalších 16 akcí z koncertního kalendáře PUNKGEN: Trnava, Žilina, Malá Bystrica, Košice, Banská Bystrica, Námestovo, Nitra, Brno, Snina, Martin a Praha.
- Rozšířeny vazby pro 50M ZNAK, BUCHTY/NOUZE, BARREN, STERN, ÚHOR, CTIB, HORY, OMĚJ, VČERA BYLO POZDĚ, VOLE, ACID FORCE, ORBITAL DAMAGE, SEE YOU IN HELL, KRIMINALITÄT, CONCUSSA, DR. PAKO, NEKULTÚRA, DF, THE PLAN C, RUMASKA, TRUE REASON, FLASHBACK, CANCER VOID, IDIOCRACY, KAOSQUAD, KANDAR, FÖRTELEM, DECIS, AMOCLEN, THORWALD, BLATOIDEA, RITALIN, ROŽAVA, SEKEROMLAT, DPS, KOITU-SS, HELLCHOKE, SKIPLIFE a další již evidované účinkující.
- Všechny nové akce mají existující katalogové venue ID; nebylo nutné zakládat další místa ani duplicitní kapely. Záznamy z kalendáře bez samostatného reportu zůstávají `announced`.
- Souhrn tří průchodů: 39 akcí, 28 různých katalogových míst a 79 různých kapel s doloženou vazbou na alespoň jednu akci roku 2026. Všechny akce mají dvě hrany Band → Event → Venue.
- Všechna data zůstávají `pending`; produkce nebyla změněna.


## Koncertní síť 2026 – čtvrtý průchod: Jakofakt?, Zeměžluč a festivalové line-upy (30. 11. 2026)
- Doplněno 15 akcí: 11 koncertních termínů Jakofakt? (Blatná, Písek, Poděbrady, Praha, Třeboň, Jistebnice, Hlavatce, Strakonice), Zelesa fest 2026 (22.–23. 5.), Punk Fest Chrudim VI (7.–8. 8.) a 40 LET ZEMĚŽLUČ (20. 11.).
- U Zelesa festu je zachováno všech 17 účinkujících. U Punk Festu Chrudim je zachováno rozdělení 4 pátečních a 10 sobotních kapel. U výroční akce Zeměžluče je uvedeno všech 5 kapel a doložený začátek v 19:00.
- Doplněno 18 nových kapelních profilů, které v dosavadním katalogu chyběly: ABH92, El Grafofuna, TrubaDůry, Ohlašovna Požáru, T.B.N., Gomerova pauza na pivo, P.V.A., Skandální přirození, Sladkobol, Bijolit, Lucky Four, Víme proč, Korkonto, Na Hraně, Insania, Idiot Crusoe, Oldskulls a Neklan. Profily jsou záměrně bez ověřené země a žánru, protože použité programy potvrzují zatím pouze název a účast.
- Přidáno místo Letní kino Chrudim; Areál Zelesa, Sibiř a ostatní místa byla propojena na existující venue záznamy. Nové zdroje dokládají festivalový program a adresu Letního kina Chrudim, kulturní kalendář Blatné, přesné časy Zimního Jakofakt mini FESTu a archiv akce 40 LET ZEMĚŽLUČ.
- Souhrn po čtyřech průchodech: 54 unikátních akcí; 115 různých kapel s vazbou na rok 2026; 39 různých míst. Každá akce má doložené dvě hrany Band → Event → Venue.
- Koncerty uvedené pouze v kalendáři kapely jsou ponechány jako `announced`, i když datum již uplynulo; samotný kalendář nedokazuje, že se vystoupení skutečně uskutečnilo. Produkce beze změny, vše pending.


## Koncertní síť 2026 – pátý průchod: Zeměžluč a sdílené festivaly (30. 11. 2026)
- Doplněno 6 akcí: POSLEDNÍ PUNKOVÁ SHOW (Hodonín 11. 4.), Chlév náš VII. (Otovice 11. 7.), Kravín fest (31. 7.–1. 8.), Otovickej Punk VI. (Otovice 15. 8.), The Vile + Zeměžluč (Bohuslavice 28. 8.) a Klopinafest (5. 9.).
- U Kravín festu je zachováno 22 účinkujících v konečném programu a všech 22 doložených časových slotů včetně rozdělení na oba dny. Původně plánované Totální nasazení bylo nahrazeno !V.V.Ú.; do konečného programu se nepřenáší.
- U Klopinafestu je zachováno osm kapel; u The Vile jsou zapsány časy všech čtyř vystoupení; u Chlév náš VII. je zachován celý program z archivu Silver Rocket.
- Doplněno 6 nových profilů: Queens of Everything, Myši v Savu, Psychohlína, J.Z.L.F., Jet8 a IZS. Zůstávají bez země a žánru, dokud je nepotvrdí samostatný profil nebo důvěryhodný zdroj.
- Přidána místa Přírodní koupaliště Klopina a Villa Strooikaas s ověřenou adresou; ostatní akce používají existující venue IDs.
- Souhrn po pěti průchodech: 60 akcí, 137 různých kapel a 44 míst. Všechny eventy mají doloženou vazbu Band → Event → Venue.
- Vše pending; produkce nebyla změněna.


## Sloučení koncertní sítě 2026 do centrálního event seedu (30. 11. 2026)
- Z výzkumného archivu bylo do `events.json` přeneseno 54 nových eventů; šest dalších už v centrálním seedu existovalo a nebyly duplikovány.
- U St. Patrick's Party v Písku 14. 3. 2026 bylo sjednoceno stabilní ID `jakofakt-2026-03-14-pisek-dpc`. U Zimního Jakofakt mini FESTu byl opraven chybný zápis Benjamini na Benjaming's Clan a doplněny časy všech šesti vystoupení.
- Centrální `events.json` nyní obsahuje 2 104 akcí, z toho 363 akcí v roce 2026. Všechny nové vazby Band → Event → Venue byly ověřeny.
- Vše pending; produkce nebyla změněna a SQL seed nebyl regenerován.


## SOUKROMEY POZEMEK – první desetice koncertních uzlů (30. 11. 2026)
- Založen pracovní archiv `bands/soukromey-pozemek/events-2010-2024.json` s přesně 10 samostatnými kandidátními uzly z let 2010–2024.
- Zdroje zahrnují dobové oznámení Punc Punk Open Air Festivalu, koncertní archivy MHD, The Fialky a Bandzone, archiv Moskyta na Plzeňské hudbě a retrospektivní program Města Březnice.
- Nově doplněné profily kapel: V3SKA (Stod, ska s prvky reggae a punku), Košutka Hills (Plzeň, punk rock) a Punkus Humbertos (Hořovice, punk). Všechny mají přímý profilový zdroj.
- Nová pracovní místa: Moskyto (Domažlice), Druhý Patro (Libochovice) a Staré kluziště (Březnice). Adresy zůstávají prázdné, pokud je použitý zdroj nedokládá. Existující Křemelka, Modrá Vopice a Hospoda Pod Kopcem jsou znovu použity pod stávajícími ID.
- Dvě položky Bandzone z 15. 1. 2011 pro stejnou akci byly sloučeny do jednoho kandidátního uzlu. Koncert 4. 11. 2011 v Club Jam zůstává mimo tuto desítku jako otevřená stopa, protože Bandzone a Plzeňská hudba uvádějí rozdílný line-up.
- Kontrola proti známým event vazbám v profilech kapel neodhalila shodu ID; úplná kontrola centrálního `events.json` a následné sloučení proto zůstávají otevřené. Všechny eventy jsou `pending_dedup`; zatím nejsou přidány do centrálního event katalogu.
- Produkční databáze nebyla změněna.

- Kontrola referencí po zápisu: 10/10 event ID je unikátních v tomto výzkumném souboru; všechny použité `band_id`, `venue_id` a `source_id` odkazují na existující pracovní záznamy. Pracovní katalogy po doplnění: 795 kapel, 688 míst a 855 zdrojů. Centrální event deduplikace zůstává před sloučením povinná.

- Dodatečné ověření Moskyta: detail koncertu 7. 5. 2011 potvrzuje adresu Kozinova 46; adresa byla doplněna k historickému venue záznamu a zdroj připojen k akci.
- Aktualizovaný počet zdrojů: 857.


## PUNKGEN 2026 – další propojení (30. 11. 2026)
- Přidáno 12 záznamů do výzkumné sítě z koncertního kalendáře PUNKGEN. Jeden záznam (Brno 18. 4.) byl sjednocen s již existujícím ID `punkgen-2026-brno-04-18`, takže do centrálního `events.json` přibylo 11 nových akcí.
- Doplněny akce PUNKREAS v Ružomberku a Košicích, DF v Bardejově, ZLOČIN v Popradu a koncertní větev MY O VLKOCH v Bratislavě, Brně, Košicích, Prešově, Banské Bystrici a Olomouci.
- Doplněn report PUNKGEN pro Chatu Hrešná 11. 9. 2026. Všechny nové akce mají existující kapelní profily a místa; nové band ani venue profily nebylo třeba zakládat.
- Centrální seed nyní: 2 115 akcí, z toho 374 v roce 2026. Vše pending; produkce beze změny.


## SOUKROMEY POZEMEK – druhá desetice a dvě turné (30. 11. 2026)
- Založen pracovní archiv `bands/soukromey-pozemek/events-2023-2024.json` s přesně 10 samostatnými koncertními uzly: pět zastávek turné 2023 a pět zastávek turné 2024.
- Založeny dvě nadřazené entity turné: `soukromey-pozemek-zasekly-stroje-tour-2023` (14. 1.–18. 2. 2023) a `soukromey-pozemek-zasekly-stroje-tour-2024` (6. 1.–17. 2. 2024). Každá zastávka zůstává samostatným eventem.
- Nově založené profily kapel: Zaseklý stroje (Příbram, thrash punk), Stále nič (Praha, punk), Zbytkáč (Plzeň, punk), Stamp Out System (Libořice, punk) a Flaška visočini (Temelín, punk). Každý profil má vlastní zdroj.
- Nová místa: Bowling Bar Chmelnice (Příbram), Parlament Club (Plzeň), AUTO DA FÉ music pub (Kladno), Habeš Club (Strakonice) a Rockle Klub (České Budějovice). Adresy jsou doplněny pouze tam, kde je podporuje zdroj; Habeš Club zůstává bez adresy.
- U každé zastávky je zapsán čas začátku a konce, line-up a vazba na tour. Zdrojem koncertních údajů je archiv kapely na Bandzone; adresy míst mají samostatné zdroje.
- Zastávky jsou zatím pouze v rekurzivním výzkumném archivu. Kontrola centrálního `events.json` a deduplikace zůstávají otevřené; produkce nebyla změněna.

- Kontrola druhé desetice: 10/10 event ID unikátních v novém výzkumném souboru; všechna ID kapel, míst, zdrojů a turné existují. Obě turné mají přesně 5 zastávek; zpětné vazby jsou zapsány v profilech kapel a míst.
- Pracovní katalogy po druhé desítce: 800 kapel, 693 míst, 22 turné a 880 zdrojů. Centrální `events.json` nebyl změněn; před sloučením zůstává povinná kontrola duplicit.
- Další rekurzivní fronta: koncertní archiv Zaseklý stroje (včetně dalších akcí s SPS a dalších kapel), koncertní archiv Zbytkáče (včetně 24. 6. 2023 s Evakuačním výtahem a Soukromey pozemek), poté samostatné archivy Stále nič, Stamp Out System a Flaška visočini. Zatím jde o kandidátní stopy pro další ověření, nikoli nové event zápisy.


## Další CZ/SK koncerty a festivaly 2026 – šestý průchod (30. 11. 2026)
- Do výzkumné sítě přidáno dalších 8 akcí: Hřebejkárna, Zatrest Fest, Tři sestry Open Air v Bučovicích, dvě akce Sitňan, MACHI 50, Punkreas / Odpad / Sistem Error a Cestujúci Punk Island vol. 2.
- Pět akcí bylo nových v centrálním `events.json`; tři už existovaly a byly pouze obohaceny o zdroje nebo časy. Cestující Punk Island je nadcházející akce 18.–19. 12. 2026. Časy prostředních tří kapel jsou ponechány prázdné kvůli rozporu mezi TicketLIVE a Openrock.
- Přidán nový profil PANKHART ze Šurian (SK, punk rock) na základě rozhovoru Angelusfest. Sistem Error a Hochštapleri zůstávají textovými účinkujícími, dokud nebude jednoznačně ověřena jejich identita.
- Centrální seed nyní obsahuje 2 120 akcí, z toho 379 začínajících v roce 2026; 801 kapel, 693 míst a 880 zdrojů. Vše pending; produkce beze změny.


## Nové kapely a místa – rozšíření přes PUNKGEN 2026 (30. 11. 2026)
- Hlavní sběr byl přesunut na nové profily kapel a fyzická místa z programu PUNKGEN 2026; koncertní kalendář sloužil jako rozcestník a důkaz účasti, ne jako důvod zakládat duplicitní eventy.
- Nově založeno 7 profilů kapel: Favorite Obsession (Most, shoegaze/dream pop), Forrest Trump (Domažlice; žánr ponechán neklasifikovaný podle profilu), FVCK_KVLT (Trnava, rap/trap s punkovými DIY vlivy), BIGGER HALF (Nowy Sącz, PL; punk/dub), xCHARLESDeLONGEx (SK, hardcore punk), LASKAR (Prievidza, SK; screamo/emoviolence/post-hardcore) a CLAVV (DE, occult punk/black punk).
- Ověřeny a doplněny již existující profily GOOFY GINZ (opraven původ na Polsko, město Rzeszów a doplněny žánry) a LUCIFER EFEKT (Rožnov pod Radhoštěm, CZ; punk rock). Nebyly vytvořeny duplicitní záznamy.
- U již existujících kapel byly doplněny ověřené lokality a žánry: MUNICIA (Bratislava, oi/crust), ZLOČIN (Liptovský Mikuláš, hardcore punk), RROR (Brezová pod Bradlom, rock'n'roll) a ROZRUCH (Znojmo, oi punk).
- Nově založeno jedno místo: Robot (Budapest, HU), navázané na koncertní stopu české kapely MÄRNO. Adresa Akácfa utca 49 je doložena samostatným katalogovým zdrojem.
- Doplněny adresy u 7 existujících míst: Včelín (Martin), Chata Hrešná (Košice), SF Mini (Olomouc), Pallasit (Zruč nad Sázavou), Déjà vu (Čadca), Tatran Pub (Poprad) a Hospůdka Nad Viktorkou (Praha). U adres bez čísla popisného zůstává zachována pouze doložená úroveň přesnosti.
- Přidáno 17 zdrojů pro profily kapel a adresy míst. Všechny nové a doplněné záznamy zůstávají pending.
- Pracovní katalogy po tomto průchodu: 808 kapel, 694 míst a 897 zdrojů. Centrální event katalog ani produkční databáze nebyly změněny; žádné nové eventy nebyly importovány.
- Další fronta sběru: projít další řádky PUNKGEN 2026 a jeho profily kapel, se zaměřením na chybějící CZ/SK kapely a zahraniční účinkující doložené na CZ/SK akcích; současně dohledat adresy míst, která v katalogu stále zůstávají bez adresy.


## Zahraniční účinkující z CZ/SK koncertních programů (30. 11. 2026)
- Doplněny další dva profily zahraničních kapel doložených v programech českých a slovenských akcí: HEMIPTERA (Brighton and Hove, GB; melodic anarchist crust) a BULLSHIT DETƎCTÖR (San Antonio, US; Oi!/street punk).
- HEMIPTERA je uvedena v programu koncertu s Mekenzy v Košicích; BULLSHIT DETƎCTÖR v programu akce s Remdik a Gauner v Bratislavě. Jejich další samostatná koncertní historie se nerozšiřuje, protože jde o zahraniční účinkující.
- Přidány 3 profilové zdroje. Katalogy po doplnění: 810 kapel, 694 míst a 900 zdrojů. Vše pending; eventy ani produkce nebyly změněny.


## Rekurzivní větev FOSGEN – koncertní vazby 2024–2026 (30. 11. 2026)
- Založen profil `fosgen` (CZ; environmental street punk podle programu Jump or Die Fest 2026). Město původu a oficiální profil zatím nebyly ověřeny.
- Vytvořen archiv `bands/fosgen/events-2024-2026.json` se 7 koncertními uzly: Číro Fest 2024, benefiční punkový koncert v Papíráku (Písek) 2024, BARBAR FEST 2025, happening Hudbou proti SPD 2025, Pardubice 2025 s účinkujícím F.O.S.GEN. (pravděpodobná identita), PUNK NIGHT v Cross Clubu 2026 a Jump or Die Fest 2026.
- Potvrzené odehrání: video Fosgenu z Číro Festu 2024 a report AFed z happeningu 18. 9. 2025. Ostatní programové záznamy jsou ponechány jako `announced`; oznámený lineup není důkazem skutečného odehrání.
- U Jump or Die Festu je zapsán celý desetipoložkový program a doložený slot Fosgenu 7. 8. 2026 ve 23:30. U Cross Clubu je zapsán kompletní lineup punkové stage, začátek 18:00 a konec 05:00; čas Fosgenu není znám.
- Doplněny zdroje pro všech 7 uzlů. Z katalogových míst znovu použita Modrá Vopice a cross][club; přidána pracovní místa Papírák, Barbarská Osada a Hostinec Skokan. U protestního happeningu a koncertu v Pardubicích zůstává konkrétní venue ID prázdné.
- Varianty `Fosgen` a `F.O.S.GEN.` jsou spojeny s profilem s poznámkou o pravděpodobné identitě; italská kapela `Fosgene` a polská `Sos Fosgen` jsou odlišné entity a nejsou sloučeny.
- Všechny nové záznamy zůstávají `pending`. Produkční data ani centrální event katalog nebyly změněny. Další rekurze: ověřit úplné koncertní archivy Fosgenu za 2024–2026, vyjasnit identitu F.O.S.GEN. z Pardubic, doplnit další koncerty a rozšířit síť přes prioritní kapely z uvedených line-upů.


## FOSGEN / F.O.S.GEN. – druhý průchod a rozšíření koncertní sítě (30. 11. 2026)
- Zpřesněna identita: jde o současnou pražskou punkovou kapelu F.O.S.GEN. / Fosgen, veřejný profil je propojen z Bandzone události Punk Rock Night a VZDOR FEST ji označuje jako punk z Prahy; Jump or Die Fest používá žánrové označení Environmental Street Punk. Nezaměňovat se starším metalovým Fosgenem z Batuj (zdroj Rockline 2008) ani s dalšími jmenovci.
- Rozšířen archiv `bands/fosgen/events-2024-2026.json` o 7 nových akcí: Číro Fest 2025 (Praha), FUCK OFF SYSTEM GENERATOR TOUR (Praha 15. 11. 2025), Punk Rock Night (Hradec Králové 21. 2. 2026), Detonator Punk Fest (Frýdek-Místek 18. 4. 2026), Narozeninoví Marvini (Praha 5. 6. 2026), VZDOR FEST XII. (Hostašovice 14.–15. 8. 2026) a Last Fuck Off System Generator Party (Ostrava 6. 11. 2026).
- Doplněny přesné časy: F.O.S.GEN. na FUCK OFF SYSTEM GENERATOR TOUR 15. 11. 2025 hrálo podle programu 19:45–20:15; Punk Rock Night začínala 20:00; Detonator Punk Fest 17:00; narozeninový koncert V.T. Marvin 19:00. Na VZDOR FESTU je F.O.S.GEN. v sobotním programu 15. 8., přesný slot chybí.
- U každé nové akce je uložen dostupný celý program a denní rozdělení, pokud je zdroj uvádí. U Číro Festu je lineup výslovně neúplný („a další“). Nové účinkující se deduplikují proti `bands.json`; neověřené profily zůstávají pending/unclassified.
- Znovu použito místo Zkušebna Art Club ve Frýdku-Místku a Modrá Vopice v Praze; doplněna nová pracovní místa Hospoda Brouk, Bajkazyl Hradec Králové, Výletiště u Zrzávky a F O S GEN Ostrava. U venkovního koncertu V.T. Marvin není založeno falešné venue – zdroj popisuje místo jen jako bývalý kemp u restaurace Železná Panna.
- Všechna nová data zůstávají `pending`; koncertní kalendář produkce ani centrální event seed nebyly měněny. Otevřené ověření: skutečné odehrání ohlášených akcí, oficiální profily nově nalezených kapel, přesná identita ostravského prostoru F O S GEN a případné další zastávky zimního turné.


## Rekurzivní pokračování přes Antistress a Interpunkce (30. 11. 2026)
- Z line-upů akcí Fosgenu byly vybrány dvě další prioritní české punkové kapely: Antistress (Praha, punk rock) a INTERPUNKCE (Praha, hardcore punk). Jejich historie byla rozšířena v samostatných souborech `bands/antistress/events-2025-2026.json` a `bands/interpunkce/events-2025-2026-followup.json`.
- Antistress: doplněny 3 koncertní uzly – Moskyto Domažlice 3. 5. 2025 (odehraný záznam s kompletní čtveřicí), SPOTS – 30 let na Krenovce 28. 11. 2025 a E!E + Antistress ve Vagonu 20. 3. 2026. Existující Fosgen tour 15. 11. 2025 zůstává propojena v původním archivu, bez duplikace.
- Interpunkce: doplněny 4 nové uzly – SPOTS na Krenovce 28. 11. 2025, SEKEC SYPEC MAZEC v Boskovicích 29. 5. 2026, 17 let Azylu v Liberci 29. 8. 2026 a Hardcore Night v Kolíně 28. 11. 2026. Starší koncerty PUNKGEN již propojené v katalogu nebyly duplikovány.
- Line-upy byly rozšířeny o další účinkující a jejich pracovní profily; existující kapely a místa byla znovu použita. Nová místa: Usedlost Krenovka, Prostor Boskovice, Azyl Pivní Bar a BAR Pod Hodinama.
- Všechny nové uzly zůstávají pending; oznámený program se nepovažuje automaticky za důkaz odehrání. Produkce ani centrální event seed nebyly měněny.


## Další rekurze – Riot Chaos, Fogi & S. P., Nátěrová Hmota a The Peacemakers (30. 11. 2026)
- Přes Antistress a line-upy společných akcí byly dohledány další návaznosti: Riot Chaos a Fogi & S. P. na Pěkně Slanej festu 30. 5.–1. 6. 2025; Riot Chaos na Vinobraní Litoměřice 19. 9. 2026; Nátěrová Hmota na DOUBLE SHOT vol. 1 v České Skalici 21. 3. 2026 a na akci Temča slaví 50! v Litvínově 29. 8. 2026; The Peacemakers na stejné litvínovské akci.
- Založeny samostatné pracovní archivy `bands/riotchaos/events-2025-2026.json`, `bands/fogi-s-p/events-2025.json`, `bands/naterova-hmota/events-2026.json` a `bands/the-peacemakers/events-2026.json`. Sdílené akce se mezi archivy opakují jako vazby na stejný event ID, nikoli jako duplicitní event entity.
- U Vinobraní Litoměřice byl oddělen program klubu Baronka od programu Tržnice F. Holzmanna; Riot Chaos má na Baronku doložený slot 20:15. U Pěkně Slanej festu zůstává lineup neúplný, protože pořadatel uvádí jen výběr účinkujících.
- Přidáno místo Hospoda U Konvalinků v České Skalici s adresou z oficiálního městského kalendáře; existující Plochá dráha Slaný, Baronka Litoměřice a Hudební klub Ponorka Litvínov byly znovu použity.
- Všechny nové uzly zůstávají pending. Neimportovat do produkce; dále ověřovat skutečné odehrání a pokračovat přes nově nalezené české/slovenské prioritní kapely.


## Stav po automatickém pokračování větve Fosgen – 30. 11. 2026
- Výzkum rozšířen přes Fosgen/F.O.S.GEN. do dalších prioritních kapel Antistress, INTERPUNKCE, Riot Chaos, Fogi & S. P., Nátěrová Hmota a The Peacemakers.
- V sedmi samostatných kapelních archivech je nyní 27 záznamů vazeb Band–Event; po deduplikaci podle event ID jde o 24 unikátních akcí. Sdílené akce (např. SPOTS – 30 let, Pěkně Slanej fest a Temča slaví 50!) mají jedno event ID a více kapelních vazeb.
- Pracovní katalogy po této dávce: 859 kapel, 706 míst a 926 zdrojů. Všechny nové entity a vazby zůstávají pending.
- Automatická kontrola sedmi archivů: žádné chybějící `band_id`, `venue_id` ani `source_id`; zpětné vazby Band–Event a Band–Source jsou doplněny; žádné duplicitní stabilní ID kapel nebo míst nebylo nalezeno.
- Produkční databáze, produkční SQL seed ani centrální event katalog nebyly měněny. Další fronta: úplnější koncertní archivy Interpunkce, Antistress, Riot Chaos a Nátěrové Hmota; následně nové prioritní kapely z line-upů jejich akcí. Hloubka výzkumu zůstává omezena na 10 hran od výchozí kapely Fosgen.


## Rekurzivní pokračování – Interpunkce, release party v Tunel baru (30. 11. 2026)
- Z koncertního přehledu Czechcore přidána budoucí akce 12. 12. 2026 v Tunel baru na Žižkově: release party split 12'' Brünner Todesmarsch a Interpunkce. Program uvádí Sarayevo, Brvdboi, Interpunkci a Brünner Todesmarsch; čas 18:00–22:00.
- Doplněna nová vazba Band–Event do archivu Interpunkce a zpětné vazby do profilů Interpunkce a Brünner Todesmarsch. Pro dosud neověřené identity Sarayevo a Brvdboi byly založeny pouze pracovní profily s nevyplněným původem a žánrem.
- Přidáno místo Tunel bar, Hartigova 895/59, Praha 3, s polohou doloženou samostatným profilem místa. Akce zůstává `announced`; k datu kontroly se ještě nekonala.
- Produkční databáze, centrální `events.json` ani SQL seed nebyly změněny. Pokračovat ověřením koncertních archivů Interpunkce a dalších CZ/SK prioritních kapel z dosavadních line-upů; hloubka větve zůstává maximálně 10 hran od Fosgenu.


## Další koncertní vazby – Riot Chaos a The Peacemakers (30. 11. 2026)
- Riot Chaos: doplněn Jelen Fest 2025 v Mimoni (24. 5. 2025), včetně osmi účinkujících a časového programu; Riot Chaos má doložený slot v 17:00. Doplněna také Garáž na Statku vol. 7 (Lužerady/Louny, 30. 8. 2025), kde Riot Chaos uvádí archiv spoluúčinkující německé kapely Endstation Chaos. Její seznam je neúplný, proto zůstává `named_co_performers_only`.
- The Peacemakers: doplněn Rock fest – Růžová 2026 (20. 6. 2026), kde Bandzone uvádí kapelu a čas akce 11:00–23:45. Konkrétní místo konání nebylo pojmenováno, proto zůstává `venue_id` prázdné.
- Přidány samostatné zdroje, pracovní místa Restaurace U JELENA a Statek Lužerady bez neověřených adres a zpětné vazby Band–Event. Ohlášené akce zůstávají `announced`, protože nebyl nalezen nezávislý report o odehrání.
- Produkční databáze, centrální `events.json` ani SQL seed nebyly změněny.


## Antistress – potvrzení Punkdistro Festu 2025 (30. 11. 2026)
- Doplněn Punkdistro Fest 2025 (13. 9. 2025, Modrá Vopice, Praha) do koncertního archivu Antistress. GoOut uvádí začátek 13:00 a kompletní desetijmenný program; živé video na Bandzone je výslovně označeno jako vystoupení Antistress z této akce.
- Stav akce je `performed_reported` pouze na základě přímého videozáznamu Antistress. Nevyvozuje se z toho automaticky odehrání všech ostatních ohlášených kapel.
- Doplněny profily No More Hiroshima a Kal'i Cipa jako účinkujících s potvrzeným názvem a zemí; jejich žánr a město zůstávají nevyplněné. Ostatní kapely byly propojeny s existujícími profily.
- Produkční databáze, centrální `events.json` ani SQL seed nebyly změněny.


## Rekurzivní větev The Fialky – festivalové sestavy 2026 (30. 11. 2026)
- Z oficiálního koncertního archivu The Fialky byly vybrány dva existující uzly s úplnějšími programy: Summer Punk Party ve Volyni (15. 8. 2026) a Starák Fest v Říčanech u Prahy (14. 8. 2026). Event IDs: fialky-2026-08-15-volyne a fialky-2026-08-14-ricany-u-prahy.
- Nově založeno 14 profilů účinkujících: H2O (US), Rat Boy (GB), Krav Boca (FR), Mad Rabbits, Hopes, ravebombs, Skyline, Skarface (FR), Elektrïck Mann, United Flavour, MoveBreakers, Discoballs, Krang a The Shifty Grifts. Původ, město a žánry jsou vyplněny pouze tam, kde je podporují profilové zdroje.
- Osm existujících profilů dostalo zpětné event vazby: The Drowns, Rabies, Bez Šance, Znouzectnost, Fail Together, Zputnik, !V.V.Ú. a Kohout Plaší Smrt.
- Přidáno 15 profilových zdrojů. Line-upy jsou doloženy existujícími zdroji src-fialky-summer-punk-party-2026 a src-fialky-bandzone-gigs-2026; nevznikly duplicitní eventy ani místa.
- Další rekurze prioritních CZ kapel: Mad Rabbits, Hopes, ravebombs, Elektrïck Mann, Krang, The Shifty Grifts a Discoballs. Skyline, United Flavour a MoveBreakers zůstávají v této fázi jako účinkující mimo punkovou prioritu; zahraniční kapely se samostatně nerozšiřují.
- Všechna data zůstávají pending. Produkční data, centrální events.json a SQL seed nebyly touto dávkou měněny.

- Místní vazby: existující Koupaliště Volyně propojeno s akcí; nově založeno Staré koupaliště (Říčany u Prahy) bez adresy. Adresa nebyla z dostupného zdroje doložena.


## Rekurzivní větev Hopes – 2026 (30. 11. 2026)
- Z větve The Fialky → Summer Punk Party → Hopes pokračuje síť přes tři další společné koncerty Hopes.
- Do events-2026-known-bands.json přidány tři nové pracovní event uzly: 24. 1. Plzeň (Boost / Curselife / Hopes / Thotal), 27. 2. České Budějovice (Hopes / Krang / YI / Last Encounter) a 28. 2. Brno (Hopes / Krang / Hyacinth / Incriminate / Kölmo / YI). Všechny mají existující venue_id a doložené band_ids.
- Doplněno 7 nových profilů kapel/interpretů: Boost, Curselife (DE), Thotal, Hyacinth, Kölmo, YI a Last Encounter. Existující Incriminate doplněn o původ v Lučenci.
- Přidáno 13 zdrojů a zdrojové vazby ke třem existujícím místům. Žádné nové místo ani centrální event nebyly vytvořeny.
- Rekurze pokračuje přes CZ/SK účinkující Hyacinth, YI, Boost, Thotal, Last Encounter a Kölmo; zahraniční Curselife zůstává pouze účastníkem české akce.
- Hloubka této větve dosahuje 4 hran od kořene The Fialky. Vše pending; produkce beze změny.


## Rekurzivní větev Hyacinth – 13 akcí 2021–2026 (30. 11. 2026)
- Navázáno přes Hopes → koncert 28. 2. 2026 → Hyacinth. Archiv Plzeňské hudby byl projit celý; vznikl soubor bands/hyacinth/events-2021-2026.json s 13 uzly.
- U pěti festivalů byly otevřeny samostatné programové detaily a převzaty úplné sestavy: Netáhlofest II 2021, Dřemfest 10 2022, Šumava Against 2022, Slap Fest 2023 a Toutatis fest 2025. Dalších osm klubových koncertů má kompletní sestavy podle kapelního archivu.
- Doplněno 43 nových profilů účinkujících a 8 míst. Neověřená metadata zůstávají prázdná; Trigger (D) je veden odděleně od existující kapely Trigger.
- Hloubka větve The Fialky → Summer Punk Party → Hopes → společné koncerty → Hyacinth dosahuje 5 hran. Další rekurze: ověřit identitu a koncertní archivy nově nalezených CZ/SK kapel; zahraniční účinkující nerozšiřovat mimo doložené místní akce.
- Všechno pending, před sloučením do centrálního event katalogu nutná deduplikace. Produkce beze změny.


## Rekurzivní větev Eat Me Fresh → The Dropp – hloubka 7 (30. 11. 2026)
- Z Hyacinthovy sítě navázáno přes Eat Me Fresh na čtyři další koncerty 2024–2026 a následně přes společný koncert 25. 10. 2025 na The Dropp.
- Přidány soubory bands/eat-me-fresh/events-2024-2026.json (4 nové uzly) a bands/the-dropp/events-2026.json (5 nových uzlů). Sdílené koncerty z dřívějších archivů se neopakovaly.
- U The Dropp bylo dohledáno dalších pět koncertů až do 5. 11. 2026, včetně účinkujících Libido Challenge, Object, Something Like, Looks Like Hell, Don Gatto, Infarkt, Zvýšený riziko, Bellatrix, DDuckies, Inner Perception a Post omnes.
- Doplněno 16 profilů a 3 místa. Zahraniční kapely Layback, Silica, Repressed a Wrecked Culture jsou zařazeny pouze kvůli doloženým českým koncertům.
- Hloubka větve od The Fialky dosahuje 7 hran. Další rekurze bude pokračovat přes nově nalezené české účinkující; u jmen bez nezávislého profilu zůstávají metadata prázdná.


## Rekurzivní větev Infarkt – hloubka 8 (30. 11. 2026)
- Z větve The Dropp → Infarkt byly dohledány a uloženy tři další koncertní uzly z let 2025–2026. Sdílený koncert 31. 10. 2026 se neopakuje.
- Ověřeny profily Libido Challenge (Blatná), Object (Kraslice), Something Like (Tachov), Looks Like Hell (Plzeň), Don Gatto (Szekszárd, HU), Infarkt (Plzeň), Zvýšený riziko (Klatovy), Bellatrix (Blovice), Inner Perception (Praha) a Post omnes (Praha).
- Přidány profily Diverze a Bohužel; u nich zůstává původ a žánr nevyplněn. Přidáno místo Letní scéna v Hlohové.
- Hloubka větve od The Fialky dosahuje 8 hran. Další rekurze bude pokračovat přes Zvýšený riziko a Something Like, jejichž archivy obsahují další společné koncerty a nové kapely.


## Rekurzivní větev Zvýšený riziko / Something Like – hloubka 9 (30. 11. 2026)
- Z archivu Zvýšený riziko doplněny tři nové koncerty 2026 (14. 3., 18. 4. a 28. 11.). Koncert 31. 10. s Infarkt a The Dropp nebyl opakován.
- Z archivu Something Like doplněny tři nové koncerty 2024–2025. Koncert 17. 1. 2026 s Libido Challenge, Object a The Dropp nebyl opakován.
- Přidáno 15 minimálních profilů účinkujících a místo Kulturní dům ve Svrčovci. Neověřený původ a žánry zůstávají prázdné.
- Hloubka větve od The Fialky dosahuje 9 hran. Další krok: ověřit profily a koncertní archivy nových jmen, potom pokračovat k hloubce 10.


## Hloubka 10 – Severals → Seeing Things (30. 11. 2026)
- Desátá hrana vedla přes společný koncert Severals a Seeing Things v Divadle pod lampou 20. 11. 2026.
- Z koncertní historie Severals doplněno pět uzlů 2026. Čtyři mají pouze potvrzeného účinkujícího Severals; kompletní sestavy nebyly zdroji doloženy, proto nejsou domýšleny.
- Profil Severals ověřen přes oficiální press kit a Bandcamp; Seeing Things přidána jako česká modern metalová kapela z Brna podle popisu akce.
- Hloubka 10 dosažena. Další průzkum bude pokračovat v nové větvi až po deduplikaci pracovních archivů. Vše pending, produkce beze změny.


## Kontrola integrity – 30. 11. 2026
- Ověřeno 119 unikátních event ID napříč osmi pracovními archivy.
- Žádné duplicitní band, venue, source ani event ID; všechny eventové vazby na kapely, místa a zdroje existují.
- Centrální event katalog zůstává beze změny (2 120 akcí); research data nebyla importována do produkce.


### 10.2 Původní deník Vision Days

# Vision Days – průběžný výzkum a seed

## Pravidla provázání
- Výchozí kapela: Vision Days (CZ), původ Brněnec.
- Každá akce má vazbu na Vision Days a konkrétní místo.
- U akcí se zjišťuje kompletní lineup a časy, nikoli jen spoluúčinkující uvedení v názvu.
- CZ/SK kapely nalezené v lineupech se přidávají do rekurzivního výzkumu: jejich další akce, lineupy, místa a vazby.
- Zahraniční kapely na českých/slovenských akcích se evidují pouze jako účinkující dané akce; jejich další historie se nerozvíjí.
- Zahraniční akce a zahraniční místa se ukládají stejně jako české; zahraniční kapely se dále nerozvíjejí.
- Každé místo bez ověřené adresy se hledá samostatně podle názvu + města. Při změně adresy se vede samostatné historické fyzické místo.
- Kandidáti z archivů nejsou automaticky potvrzené/publikovatelné záznamy. Neúplný lineup zůstává prázdný, nikdy se nevymýšlí.

## Soubory
- `band.json` – profil Vision Days, původ, žánr, doložená sestava a diskografie.
- `sources.json` – zdroje, jejich rozsah a omezení.
- `events-2026.json` – kandidátní akce roku 2026.
- `venues-2026.json` – místa akcí 2026.
- `events-2025.json` – 53 kandidátních akcí z archivu Vision Days / Darkzin a doplněných lineupů 2025.
- `venues-2025.json` – 43 pracovních záznamů míst pro akce 2025; před sloučením nutné deduplikovat proti ostatním rokům.
- `events-2024.json`, `events-2023.json`, `events-2022.json`, `events-2021.json`, `events-2020.json` – kandidátní roční archivy.
- `venues-2024.json` až `venues-2020.json` – samostatné pracovní inventáře míst.
- `related-bands-to-research.json` – fronta CZ/SK kapel nalezených v sestavách.
- `../bands/<slug>/band.json` – samostatné profily šesti navazujících CZ kapel.
- `checkpoint.json` – přesné místo pokračování a otevřené úkoly.

## Stav výzkumu
- Oficiální historie kapely uvádí sestavy po jednotlivých letech, včetně 2025–2020.
- Oficiální koncertní kalendář Vision Days a archiv Darkzin jsou hlavními seznamovými zdroji. Darkzin poskytuje datum, název akce, místo, město a stát, ale ne vždy úplnou sestavu ani adresu.
- Setlist.fm a Concert Archives jsou doplňkové zdroje; absence záznamu neznamená, že se koncert nekonal.
- 2025: 51 kandidátních záznamů zachyceno z archivu. Akce označené festival nebo akce s neznámou sestavou mají prázdný seznam účinkujících, dokud nebude dohledán program.
- V záznamu 26. 4. 2025 je anomálie: název zdroje uvádí „E!E & Vision Days - Rakovník 2024“, přestože datum je 2025. Nutno ověřit.
- Adresy potvrzené z oficiálních/městských zdrojů: Vagon Praha, Multižánrový Klub Živák Rakovník, První Patro Brno, Kotelna Litomyšl, Club Na Rampě Mariánské Lázně. Další místa čekají na samostatné ověření.
- V Rakovníku je rozpor názvu místa v různých zdrojích: oficiální koncertní kalendář Vision Days uvádí Dům osvěty, Darkzin uvádí Multižánrový Klub Živák. Nezaměňovat; ověřit, zda jde o dvě akce, chybu zdroje nebo přesun místa.
- Bratislava / Žilina / Opatovce jsou slovenské zastávky; evidovat akce a místa, ale nerozvíjet zahraniční kapely.

## Další postup
1. Ověřit kompletní lineupy všech akcí 2025–2020, včetně festivalových programů a časů.
2. Samostatně dohledat adresu, identitu a případnou historii každého místa podle názvu + města; rozlišit současné a historické provozovny.
3. Deduplikovat fyzická místa napříč roky a zachovat odlišné adresy jako samostatné záznamy.
4. Z každého potvrzeného CZ/SK spoluúčinkujícího vytvořit samostatnou výzkumnou větev a doplnit jeho koncertní historii.
5. Zahraniční kapely evidovat pouze u konkrétních akcí; neprohlubovat jejich vlastní historii.
6. Zpracovat samostatné soubory pro kapely, akce, místa a vazby; připravit SQL pending až po ověření.

## Identifikátory
- Stabilní ID kapely: `vision-days`.
- ID akce používají prefix `vision-days-YYYY-MM-DD-...`.
- ID místa je samostatné pro konkrétní fyzickou lokalitu; při změně adresy vzniká nové místo.


## Povinná kontaktní a lokalizační pole

Všechny roční i souhrnné JSON soubory používají jednotnou strukturu:

- **Kapela:** `name`, `country_code`, `city`, `url`, `phone`. Zachovávají se také žánry, vznik, sestava, zdroje a stav ověření.
- **Místo:** `name`, `city`, `country_code`, `address`, `gps`, `phone`, `url`. `gps` je objekt `{"latitude": číslo, "longitude": číslo}`, případně `null`.
- **Akce:** `url`, `phone` vedle názvu, dat, města, země, místa, účinkujících a vazeb na kapely.

Nezjištěné údaje mají hodnotu `null`, nikoli odhad. U telefonů ukládat mezinárodní formát, pokud jej zdroj uvádí. URL má být přednostně oficiální stránka kapely, místa nebo konkrétní akce. GPS musí odpovídat fyzické adrese daného místa, ne pouze středu města. Pokud se klub přestěhoval, každá historická adresa je samostatné fyzické místo a období působení se uvádí jen při doložení.

U každého doplněného kontaktu, adresy a GPS uvést zdroj v příslušném `source_ids` / `sources` poli a stav ověření. Samotné doplnění prázdných polí do starších záznamů neznamená, že jsou údaje ověřené.


## Média kapel a akcí
- **Kapela:** volitelné pole `logo_url` obsahuje přímou URL ověřeného loga kapely. Použít logo z oficiálního webu nebo oficiálního profilu; nezaměňovat za fotografii kapely. Pokud ověřitelné logo není dostupné, hodnota je `null`.
- **Akce:** volitelné pole `poster_url` obsahuje přímou URL plakátu konkrétní akce. Upřednostnit plakát pořadatele nebo oficiální události; nezaměňovat za obecnou fotografii místa či kapely. Pokud plakát není dohledatelný nebo nelze bezpečně přiřadit ke konkrétní akci, hodnota je `null`.
- Odkazy na loga a plakáty evidovat i jako zdroj v `sources.json` a přiřadit je k příslušnému profilu/akci. Přednost má stabilní přímá URL obrázku; pokud zdroj nabízí pouze stránku s plakátem, uložit URL této stránky a typ zdroje jasně označit.
- Tato pole jsou volitelná a doplňují stávající schéma; nepřidávat vymyšlené nebo neověřené URL.


## Cena, plakát a logo

- **Akce:** volitelné pole `price` má tvar `{"currency":"CZK","tiers":[{"amount":300,"note":"předprodej"},{"amount":350,"note":"na místě"}]}`. Každá doložená cenová hladina je samostatná položka; `note` může být `null`. U zdarma lze použít částku 0 s poznámkou `zdarma`. Pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce; neukládat běžnou fotografii nebo výchozí obrázek stránky.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.


### 10.3 Historické poznámky centrálního seedu

1. Časový rozsah akcí je 2020–2026 včetně.
2. Kapely a místa se evidují jako samostatné entity, pokud mají vazbu na akci v tomto období.
3. Zahraniční koncerty českých a slovenských kapel se evidují jako akce v zemi konání.
4. Turné se zakládá pouze tehdy, když je jeho název nebo trasa doložena zdrojem; jednotlivé koncerty se automaticky nespojují do turné.
5. Záznamy obsahují pouze doložené údaje a vazby.
6. Neznámý původ kapely zůstává null; stát se neodhaduje.
7. Neověřená přesná adresa zůstává null.
8. Záznamy z komunitních archivů jsou označeny zdrojem a vyžadují případné další ověření.
9. Doplnění dalších ročníků festivalů, koncertů a zahraničních akcí pokračuje.
10. Koncertní archiv SPS byl rozšířen podle oficiálního archivu kapely; zrušené termíny nebyly importovány.
11. U SPS jsou samostatně evidovány doložené zastávky turné 2022–2026; nejde o automatické spojování koncertů.
12. Pro SPS a The Fialky jsou doplněny samostatné koncertní archivy za roky 2020–2026; u vícedenních festivalů jsou vystoupení vedena v rámci jedné akce.
13. Další koncertní archivy byly rozšířeny pro NEŽFALEŠ, HOUBA, PUNK FLOID, TOTÁLNÍ NASAZENÍ, E!E, DILEMMA IN CINEMA, VISION DAYS, DRIÁK, VOLANT, ZEMĚŽLUČ, VISACÍ ZÁMEK, ZPUTNIK, P.U.M., ZNOUZECTNOST, N.V.Ú., PLEXIS, STARÉ PUŠKY, KONFLIKT, ROZPOR, !V.V.Ú. a S.A.S.
14. Po posledním rozšíření proběhla kontrola: bez duplicitních ID akcí, bez chybějících vazeb na kapely, zdroje a zastávky turné.
15. Po dohledání míst podle veřejných webových zdrojů bylo doplněno 27 dalších míst (celkem 64) a přiřazeno 102 akcí; nyní má místo přiřazeno 147 z 1 318 akcí. U každého doplněného místa je uveden zdroj. Další dohledávání pokračuje.
16. Aktuální počty po doplnění míst: 1 318 akcí, 129 kapel, 17 doložených turné, 64 míst a 80 zdrojů.
17. Při dalším ověřování adres bylo doplněno 11 adres míst (včetně souřadnic u Klubu Mír a Klubu Gromka); u 5 akcí byla doplněna vazba na ověřené místo.
18. Adresy jsou doplňovány pouze při dohledání ve veřejném zdroji; neověřené adresy a souřadnice zůstávají null.
19. Aktuální počty po doplnění adres: 1 318 akcí, 129 kapel, 17 doložených turné, 64 míst a 90 zdrojů.
20. Další ověřovací vlna doplnila adresy 8 míst: Zarazická Hospoda, Sibiř, Kubík, Smer Klub 77, MMC, MeetFactory, AKC Attack a Gogo. U pěti z nich byly doplněny také ověřené souřadnice.
21. Aktuální počty po druhé vlně oprav míst: 1 318 akcí, 129 kapel, 17 doložených turné, 64 míst a 98 zdrojů; přesnou adresu má 47 míst.
22. Třetí vlna dohledávání doplnila adresy míst Fläk, Druid Pub, The Rock Bottom a Arena Beisl. U Koľaje 22 je ponechána adresa null, protože se prostor po požáru přestěhoval a starší koncertní záznamy mohou odkazovat na původní areál.
23. Aktuální počty po třetí vlně oprav míst: 1 318 akcí, 129 kapel, 17 doložených turné, 64 míst a 102 zdrojů; přesnou adresu má 51 míst.
24. U areálu Pod Chlístovskou skálou byla podle dodaných údajů doplněna popisná poloha mezi Perknovem a Chlístovem v obci Okrouhlice a souřadnice 49.622000, 15.531750; nejde o poštovní adresu.
25. U Youth Center CK13 v Novém Sadu byla doplněna adresa Vojvode Bojovića 13, 21000 Novi Sad, Srbsko podle údaje dodaného uživatelem; souřadnice zůstávají null.
26. U klubu Podrum v Rijece byla doplněna adresa Delta 5/I, 51000 Rijeka, Chorvatsko podle údaje dodaného uživatelem; souřadnice zůstávají null.
27. U AKAB Okretnica v Bělehradě byla doplněna popisná poloha podle oficiální kontaktní stránky: pod Pančevačkim mostem, vedle železniční stanice Pančevački most; nejde o přesnou poštovní adresu. Prostor ukončil činnost 23. 11. 2024.
28. Seed je propojený pomocí stabilních ID: akce → místa a vystoupení → kapely; turné → zastávky akcí a kapely. Zpětné vazby event_ids a tour_ids slouží ke kontrole vztahů.
29. Všechny záznamy v events.json, bands.json, venues.json, tours.json a sources.json mají status=pending; žádný záznam není označen jako publikovaný.
30. Při propojení seed balíčku bylo opraveno 137 chybných event_type, přesunuto 137 kódů zemí do country_code a doplněny 2 jednoznačné vazby akcí na existující místa.
31. Neověřené údaje, neznámé země původu, chybějící místa a chybějící data vystoupení zůstávají null nebo nedoplněné; jsou určeny ke kontrole před schválením.
32. Byly vytvořeny SQL seed soubory 70–74_seed_pending_*.sql. Při instalaci vkládají všech 1 631 připravených záznamů (akce, kapely, místa, zdroje, turné) do skutečné tabulky pending a ukládají celý původní JSON záznam do sloupce pending.payload. Všechny záznamy zůstávají pending; nejde o přímé publikování.
33. SQL seed soubory se vykonávají při instalaci, nikoli při běžném FTP deployi. FTP deploy pouze nahraje soubory na server.
34. 2026-11-30: doplněno šest koncertů VISION DAYS v prosinci 2026. Pět zastávek 4.–19. 12. tvoří doložené Ať je na co vzpomínat tour 2026; 5. 12. Košice s Volantem je samostatná akce mimo toto turné.
35. 2026-11-30: doplněna místa Melodka (Pisárecká), Zkušebna Art Club a Divadlo pod lampou; nové akce byly napojeny na již evidované Smer Klub 77, Collosseum a Bunkr Rock Club.
36. 2026-11-30: znovu vygenerovány všechny SQL pending seed soubory 70–74 přímo z aktuálních JSON dat; JSON a instalační SQL mají shodné počty.
37. 2026-11-30: doplněny dvě další zastávky oficiálně uvedené na koncertním kalendáři VISION DAYS: 27. 11. Rakovník (Dům osvěty, Driák) a 28. 11. Karlovy Vary (Klub Máčko, ADHD Helmut). Turné Ať je na co vzpomínat 2026 nyní zahrnuje všech sedm doložených zastávek 27. 11.–19. 12.; samostatná akce VISION DAYS & Volant v Košicích 5. 12. zůstává mimo turné.
38. 2026-11-30: doplněna kapela ADHD Helmut podle vlastního profilu Bandzone (punk, Hájek, vznik 2017) a dvě místa s doloženými adresami: Dům osvěty Rakovník a Klub Máčko Karlovy Vary.
39. 2026-11-30: kontrola oficiálního archivu NEŽFALEŠ odhalila čtyři chybějící koncerty 2026: 28. 11. Brno (Melodka na Střeláku), 16. 10. Bezno (MACHI 50), 19. 9. Trutnov (Otevřené hospody) a 31. 7. Bučovice (Tři sestry Open air Tour). Doplněny také chybějící vazba NEŽFALEŠ na existující akci 22. 5. Praha.
40. 2026-11-30: doplněny profily SUPERTESLA, DERATIZÉŘI, TŘI SESTRY a G.O.C.; u Melodky na Střeláku je evidována nová fyzická adresa odděleně od staršího prostoru.
41. 2026-11-30: další vlna ověřování adres doplnila 6 míst: 2Koła (Warszawa), KAPU (Linz), L'86 (Finsterwalde), Raiffeisenhof/HIP Stage (Dinkelscherben), Monte Paradiso Club (Pula) a AG Club (Sarajevo).
42. 2026-11-30: záznam Smer Klub v Žilině z koncertu The Fialky 22. 3. 2025 byl sjednocen s týmž fyzickým místem Smer Klub 77; adresa a kontakty jsou doloženy oficiálním webem. Koľaj 22 Poprad a Underground Club Eggenthal zůstávají bez adresy, protože se nepodařilo spolehlivě ověřit přesnou lokaci.
43. 2026-11-30: porovnání oficiálního archivu The Fialky za rok 2026 s propojeným seedem odhalilo osm dalších chybějících akcí: Summer Punk Party Volyně, Farák Fest, Staré Pušky Fest Hlučín, Den fotbalu Polička, Motozraz Drienok, Moták Fest, Hand on heart tour Praha a Punk rock večírek Domažlice. Doplněny také chybějící vazby na existující akce v Chválkově, Třebízi, Táboře, Praze a Mostišti.
44. 2026-11-30: doplněno sedm míst s ověřenou adresou pro tuto vlnu: Koupaliště Volyně, Farský kopec, Štěrkovna Hlučín, Stadion SK Polička, ŠRZ Drienok, Lucerna Music Bar a KD Mrákov.
45. 2026-11-30: další kontrola koncertního archivu The Fialky a Bandzone doplnila 7 akcí: Ostrava 28. 2., Rock for People 11. 6., Benátská! 23. 7., YESFEST 29. 8., Motosraz Kameňák 5. 9. a Punkrock X-MAS v Jablonci 11. 12. a Praze 12. 12. Doplněna také vazba The Fialky na Hřebejkárnu 12. 6. v Chomutově.
46. 2026-11-30: Punkrock X-MAS 2026 je nově modelováno jako nadřazený záznam se dvěma zastávkami a společným seznamem kapel.
47. 2026-11-30: sloučeny duplicitní záznamy Bez Šance Fest XII. v Polici nad Metují. SPS uvádí začátek 24. 7., The Fialky odehrály svůj set 25. 7.; jde o jednu dvoudenní akci s rozsahem 24.–25. 7. 2026.
48. 2026-11-30: doplněno nadřazené PUNKROCK ON THE ROAD – TOUR 2026 se všemi 12 zastávkami od 14. 2. do 17. 4. 2026. Propojuje The Fialky, Nežfaleš, Totální nasazení a Dilemma in Cinema; jednotlivé zastávky zůstávají samostatnými akcemi.
49. 2026-11-30: doplněno KC Falcon v Klatovech pro SPS 14. 11. 2025 podle oficiálního webu klubu a GoOut; adresa a telefon jsou ověřeny.
50. 2026-11-30: doplněno Cart & Horses v Londýně pro dvě doložená vystoupení SPS 31. 10. a 1. 11. 2025; adresa a telefon jsou ověřeny na oficiálním webu klubu a koncertní archiv potvrzuje obě vystoupení.
51. Po doplnění KC Falcon a Cart & Horses je nutné znovu vygenerovat instalační SQL seed 70–74 z aktuálních JSON; do té doby zůstává SQL seed na předchozí verzi.
52. 2026-11-30: propojeny další tři akce SPS s již existujícími místy: 15. 11. Znojmo – Gogo, 21. 11. České Budějovice – MC Fabrika a 22. 11. Bratislava – Randal Club. Konkrétní vazby potvrzuje archiv koncertů SPS na Darkzin.
53. 2026-11-30: doplněno šest dalších míst s ověřenými adresami: Baronka Litoměřice, Sklářská chalupa Harrachov, Hospoda Pod Kopcem Plzeň, KD Klobučan, RO Sninské rybníky a Auto DA FÉ Kladno. Zároveň propojeno 22 starších akcí na tato místa a na již evidované KC Falcon a Smer Klub 77.
54. 2026-11-30: propojeno 40 akcí SPS z roku 2025 s místy podle archivu Darkzin; přidáno 26 míst s ověřeným názvem/městem, bez neověřených adres. SQL seed 70–74 vyžaduje regeneraci.
55. 2026-11-30: doplněny ověřené adresy/kontakty u 7 míst a propojeno dalších 18 akcí SPS z roku 2024 s místy podle koncertního archivu.
56. 2026-11-30: propojeno dalších 14 akcí SPS z roku 2024 s místy podle archivu Darkzin; přidáno 13 míst s ověřeným názvem/městem, bez neověřených adres.
57. 2026-11-30: individuálně dohledáno a doplněno 15 adres míst; u 12 míst doplněny ověřené GPS souřadnice. Přidáno 15 samostatných zdrojových záznamů. SQL seed vyžaduje regeneraci.
58. 2026-11-30: další individuální ověřování adres doplnilo 8 míst; u dostupných záznamů byly doplněny také GPS souřadnice. Přidáno 8 zdrojových záznamů.
59. 2026-11-30: třetí ověřovací vlna doplnila adresy a GPS u 3 dalších míst. Zbývající místa bez adresy nemají dosud spolehlivě dohledanou přesnou polohu.
60. 2026-11-30: doplněna poloha Kravínu Chválkov a Amfiteátru Jihlava; opraven překlep v názvu města Chrášťany.
61. 2026-11-30: doplněna ověřená adresa Koľaje 22, Klubu Sadov a fotbalového hřiště Prysk; u motosrazu Strašice a areálu Zelesa doplněny ověřené GPS polohy bez vymyšlené poštovní adresy.
62. 2026-11-30: doplněny adresy Koľaje 22, Klubu Sadov, fotbalového hřiště Prysk a výletiště Mostiště.
63. 2026-11-30: instalační SQL seed 70–74 byl znovu vygenerován ze všech aktuálních JSON souborů (2018 záznamů: 1345 akcí, 137 kapel, 130 míst, 386 zdrojů, 20 turné). Payload se ukládá přes MySQL FROM_BASE64() v UTF-8; SQL a JSON mají shodné počty.
64. 2026-11-30: rozšířen samostatný katalog kapel a klubů podle koncertního archivu Punkgen 2026. Přidáno 140 nových kapel s výslovně uvedeným původem a 34 míst s doloženým názvem a městem; přesné adresy nebyly odhadovány. Vazby na akce a vystoupení zůstávají pro další fázi.
65. 2026-11-30: po rozšíření katalogu bylo doplněno 18 jednoznačných vazeb akcí na existující místa a 5 vazeb vystoupení na nové české/slovenské kapely. Nejednoznačné názvy zůstaly nepropojené.
66. 2026-11-30: kontrola obousměrnosti vazeb odhalila a opravila 1 chybějící zpětnou vazbu kapely a 4 chybějící zpětné vazby míst na již propojené akce.
67. 2026-11-30: druhá a třetí archivní vlna Punkgen 2024–2025 přidala 108 nových českých a slovenských kapel a 22 míst. Záznamy obsahují jen doložený název, stát a město; přesné adresy ani žánry se bez dalšího zdroje neodhadují.
68. 2026-11-30: opraveno přiřazení zdrojů Punkgen 2024 a 2025 ke kapelám a místům podle konkrétního ročníku archivu; odstraněno původní nepřesné automatické rozdělení zdrojů.
69. 2026-11-30: doplněny další 2 přesné vazby akcí na místa Fuga a Pink Whale podle shody názvu, města a státu.
70. 2026-11-30: doplněny čtyři profily z festivalové sestavy Punkáči deťom 2025: RAID SIREN, TRI GROŠE, ODPAD a POLEMIC. Původ a město byly ověřeny v samostatných profilech; doplněny také vazby jejich vystoupení na festival.
71. 2026-11-30: doplněny profily kapel SEKTOR 20,0 (Žilina; punk/hardcore/metal; vznik 2012) a MEKENZY (Trnava; punk/powerviolence). Každý profil má samostatné zdroje a zůstává pending.
72. 2026-11-30: doplněno nové místo Hospoda Santov, Malá Bystřice 148, včetně ověřené adresy, telefonu, webu a GPS. Adresa a kontakt jsou z oficiálního webu, souřadnice z koncertního katalogu Darkzin. Záznam zůstává pending.
73. 2026-11-30: aktuální počty po této vlně katalogového doplnění: 391 kapel, 563 míst, 514 zdrojů; akce a vazby na akce nebyly touto vlnou měněny. Instalační SQL seed 70–74 vyžaduje regeneraci z aktuálních JSON.
74. 2026-11-30: doplněny ověřené profily již evidovaných kapel HORY (Olomouc; post-punk/punk/hardcore punk; oficiální Bandcamp a profil Mighty Sounds) a NIČITEĽ (Spišská Nová Ves; crust/sludge/hardcore/blackened; Bandcamp, Hradby Samoty a rozhovor Radio Wave).
75. 2026-11-30: po doplnění profilů kapel je v seed katalogu 391 kapel, 563 míst a 518 zdrojů; záznamy zůstávají pending.
76. 2026-11-30: kompletní porovnání sestav Brněnecfestu 2022–2026 a Festu Pod Parou 2023–2025 proti katalogu bands.json. Doplněno 57 nových profilů kapel a rozšířeny zdrojové vazby u 2 již existujících kapel. Stát původu je vyplněn pouze tam, kde jej uvádí zdroj; u ostatních zůstává null. Žánry, města a oficiální profily budou doplňovány samostatným ověřením. Všechny nové záznamy jsou pending.
77. 2026-11-30: koncertní průzkum kapel z festivalových sestav a navazujících klubových kalendářů. Doplněny ověřené profily 13 již evidovaných kapel, přidáno 6 nových kapel (S.N.A.D., Jakofakt?, Nízká Úroveň, Indiánská Rezervace, Plesnivý Fazole a Doživotní lekce) a 12 nových míst podle koncertních archivů a oficiálních programů. Neověřené adresy zůstaly null; všechny nové záznamy jsou pending. Koncertní zdroje byly připojeny ke kapelám a místům; jednotlivé nové záznamy akcí a vazby vystoupení budou doplněny v samostatné importní vlně.
78. 2026-11-30: další koncertní průzkum přes oficiální program Klubu 007 Strahov a klubové koncertní archivy. Přidáno 17 nových kapel z punk/hardcore/metal/alternative sestav včetně zahraničních účinkujících jen tam, kde hráli na stejné akci s CZ/SK kapelami; doplněny profily Born2Drill a Doživotní Lekce. Doplněny zdroje a adresa Klubu 007, aktualizována adresa historického záznamu Agora Chrudim a přidán Sport Bar Penalta v Přerově. Nové kapely a místo zůstávají pending; vazby na jednotlivé eventy čekají na samostatné zpracování.
79. 2026-11-30: rozlišen historický záznam Agora z koncertů roku 2003 od současného Klubu Agora, který byl znovu otevřen v roce 2025. Protože zdroje uvádějí rozdílné číslo domu 91/92, současné místo má zatím adresu null; souřadnice jsou převzaté z profilu Darkzin.
80. 2026-11-30: pokračování koncertního průzkumu přes oficiální program Klubu 007 Strahov (listopad 2026 až leden 2027) a koncertní archiv Jakofakt? (2021–2026). Přidáno 40 nových kapel z doložených společných sestav, včetně zahraničních pouze při společném koncertě s CZ kapelou; přidáno 12 nových míst z koncertního archivu. Neověřené adresy zůstaly null, všechny nové záznamy jsou pending. Samostatné event záznamy a vazby účinkujících se doplní až po ověření struktury event seed souboru.
81. 2026-11-30: doplněny ověřené adresy a GPS u míst objevených v koncertním archivu Jakofakt? (Pohoda Club Sedlčany, Rockle České Budějovice, Hostinec U Králů Mirotice, U Vodníka Třeboň, Vildův mlýn Jistebnice a Hostinec U Štálichů Čížová); Palackého sady doplněny o oficiální městský zdroj. Neověřené adresy ostatních míst zůstaly null.
82. 2026-11-30: do events.json přidáno 24 koncertních záznamů z oficiálního programu Klubu 007 Strahov (listopad 2026 až leden 2027), včetně sestav a vazeb na kapely. Uloženy i nové minimální profily 8 českých interpretů uvedených v programu. Záznamy jsou pending.
83. 2026-11-30: doplněno 28 koncertních záznamů z oficiálního koncertního archivu Jakofakt? za roky 2022–2026. Záznamy obsahují doložené sestavy, místa a vazby na existující kapely; nové spoluúčinkující byly přidány jako pending profily s dosud neověřenými podrobnostmi. U festivalového koncertu 21.11.2026 doplněna sestava podle webu Benjaming's Clan a Písek.info.
84. 2026-11-30: ověřeny a doplněny profily kapel Indiánská Rezervace (vznik 2011, Hrádek u Rokycan), Plesnivý Fazole (Karlovy Vary, vznik 1998), Doživotní Lekce (Horní Loděnice, sestava a vydání) a Nízká Úroveň (Rokycany, vznik 2013, ska punk); přidán ověřený profil a adresa klubu U Pardála, U Spilky 90, Rokycany. Přidány tři zdroje, všechny záznamy zůstávají pending. Instalační SQL seed 70–74 zůstává k regeneraci.
85. 2026-11-30: doplněny ověřené adresy klubů cross][club Praha (oficiální web: Plynární 1096/23) a HiFi Club Plzeň (Firmy.cz a bbkult.net: náměstí Republiky 105/12, shodný telefon). U historického Cross v Plzni a současné Agory Chrudim nebyla identita/adresa zaměněna; nejednoznačnost Agory zůstává otevřená. Všechny záznamy pending; SQL seed vyžaduje regeneraci.
86. 2026-11-30: doplněny profily Horkýže Slíže (Nitra, SK, vznik 1992), Hoten Toten (Žilina, SK, vznik 1989) a Priessnitz (Jeseník, CZ, vznik 1989). Zároveň doplněno místo Nicoteens Martin – Sever, Zvolenská 29, kde je oznámen koncert Hoten Toten 12. 12. 2026. Všechny nové záznamy jsou pending; propojení koncertu do events.json zůstává samostatným krokem.
87. 2026-11-30: doplněny čtyři profily z ověřených CZ/SK koncertních sestav: Me Against All (Bratislava; hardcore-punk), Cybo (Žilina; punk), Dafy and the Rafters (Bratislava; punk-rock'n'roll) a Upside Down!cz (Litomyšl; punk-rock, vznik 2014). Profily mají samostatné zdroje, všechny záznamy zůstávají pending; vystoupení budou propojena při importu odpovídajících akcí.
88. 2026-11-30: rozsáhle rozšířen výzkum kapely RozpoR. Doplněny profily dalších 17 účinkujících z doložených sestav 2022–2026, nové zdroje ke koncertní historii a biografii, nová místa Rock Hill Ostrava, 10BAR Trnava a Hospůdka U Pavla; ověřeny/doplněny adresy Pink Whale, BarBar Zvolen, Nové Korzo Ružomberok a Noise Bar Bohuslavice. Neověřená identita a původ kapel zůstaly prázdné/null, všechny záznamy pending.
89. 2026-11-30: při následné kontrole odstraněn kolizní druhý záznam JUST WAR; koncertní zdroj byl připojen k již existujícímu profilu JUST WÄR. Opravena úplná adresa Pink Whale podle oficiálního kontaktu.
90. 2026-11-30: doplněn další nezávislý zdroj ke kapele KONFLIKT (SK): Punk Rock Open Air Kováčová 7. 6. 2025, lineup KONFLIKT, Alternative, Minority a Hrubý domáci produkt. Existující profil kapely byl ponechán bez duplikace; event a vazby účinkujících je nutné samostatně ověřit/propojit v events.json. Vše pending.
91. 2026-11-30: rekurzivní průzkum KONFLIKTu rozšířen přes doložená společná turné: ALKEHOL–KONFLIKT (2009), HSPK – Horkýže Slíže, Polemic a Konflikt (2012) a Doga–KONFLIKT (2013). Přidány ověřené profily ALKEHOL a DOGA, doplněny koncertní archivní zdroje pro Alkehol, Doga, Horkýže Slíže a Polemic. Alkehol revival zůstává samostatný záznam a nebyl sloučen s ALKEHOL. Přesné zastávky starších turné a jejich akce nejsou bez jednotlivých dokladů doplněny. Všechny nové záznamy jsou pending.
92. 2026-11-30: další úroveň rekurzivního průzkumu vede z koncertní historie Horkýže Slíže na Slížovicu 2025. Podle zveřejněného lineupu doplněny profily KABÁT, VYPSANÁ FIXA, LE PAYACO a ZOČI VOČI; původ a základní údaje mají samostatné biografické zdroje. Samostatný event Slížovica 2025 a vazby účinkujících se doplní až při zpracování event archivu. Všechny nové profily jsou pending.
93. 2026-11-30: další větev přes ALKEHOL odhalila společné A+A Tour 2025 s ARAKAINEM; oficiální oznámení obsahuje 14 termínů 21. 2.–18. 4. 2025. Přes koncertní historii POLEMIC byl dohledán Majáles Nitra 2025 a z jeho sestavy doplněny profily HEĽENINE OČI, HEX a GLADIATOR. Původ a základní údaje mají samostatné biografické zdroje. Samostatné akce a zastávky turné budou propojeny při doplnění event dat. Všechny nové profily jsou pending.
94. 2026-11-30: přidán profil STOPIF (Brno, punk-hardcore) a osm zdrojů. Koncertní síť zatím potvrzuje: 17.12.2021 M13 Brno (Pořád Stejně, Barcha), 18.2.2023 Unleaded coffee Brno (Voltage, Údolí dutých hlav, Koupím si kulomet), 29.3.2025 Piksla Břeclav (Zeměžluč, Glejt, Toxic Future), 14.3.2025 Klub Oko Havlíčkův Brod (T.D.O., Inseminační stanice, 111. Pivní peruť, Koblych, I.Z.S.) a 1.11.2025 Melodka na Střeláku (Evil Conduct, Pilsner Oiquell, S.A.S.). Ne všechny nově objevené kapely mají zatím samostatný profil ani propojenou akci v seed datech. Všechny přidané záznamy pending.
95. 2026-11-30: rozšířena koncertní síť výchozích kapel STOPIF, DAVOVÁ PSYCHÓZA, SLOBODNÁ EURÓPA, INSEMINAČNÍ STANICE a ZUBY NEHTY. Do samostatných archivů v data/seed_priprava/bands/ přidáno 91 řádků koncertních záznamů (90 unikátních ID; společná akce Subzero je sdílena mezi archivy Davové Psychózy a Zuby nehty). Záznamy obsahují band_ids a venue_id; kontrola potvrdila 192 vazeb na profily kapel, 90 vazeb na katalogová místa, žádná neexistující band ID ani venue ID. Doplněno 21 kapel, 38 míst a 19 zdrojů; centrální katalog nyní obsahuje 592 kapel, 635 míst a 692 zdrojů. Vše pending; centrální events.json a produkční databáze nebyly touto vlnou změněny.
96. 2026-11-30: další větev od Davové Psychózy vede přes společný koncert na Záhradě CNK k FAJRONTu (Banská Bystrica). Přidán profil FAJRONT a 13 koncertních záznamů za roky 2025–2026 z jeho Bandzone archivu, včetně účinkujících a míst; doplněno 14 nových kapelních profilů včetně kandidátů s neověřeným původem, 4 nová místa a zdroj archivu. Každý z 13 koncertů má propojené band_ids, 12 má venue_id; neznámé místo u Šarišských Michaľan zůstává null. Vše pending.
97. 2026-11-30: rozšířen archiv FAJRONTu o další ročníky 2023–2024 (17 akcí) a 2020–2022 (17 akcí). Celkem je nyní v samostatných archivech Fajrontu 47 koncertů z let 2020–2026. Zapsány další kapely z line-upů a jejich band_ids, doplněna místa včetně Bajkazylu Brno. Kontrola ověřila cílová ID všech vazeb v těchto dvou souborech. Vše pending.
98. 2026-11-30: další větev přes FAJRONT rozšířena na Dášu Fon Fľašu a Pivnicu. Přidán profil a 14 vybraných akcí Dáši Fon Fľaše z roku 2020 (archiv uvádí 42 akcí v roce 2020; zbylé záznamy a roky 2021–2023 zůstávají k vytěžení). Přidán profil Pivnica a doložená společná akce Pivnica + Fajront + Sicherhatesystem v Noise baru 18. 9. 2026; Bandzone uvádí 252 koncertů celkem a split vydání se SVINĚ! a Active Minds. Doplněno 16 kapelních profilů, 13 míst a 2 zdroje. V těchto nových souborech jsou všechny band_ids a venue_id ověřené.
99. 2026-11-30: centrální events.json rozšířen o 54 nových akcí z koncertní sítě 2026; šest již existujících akcí nebylo duplikováno. Opraven line-up Zimního Jakofakt mini FESTu a sjednoceno ID St. Patrick's Party v Písku. Aktuální počty: 2104 akcí (363 v roce 2026), 792 kapel, 685 míst, 843 zdrojů a 20 turné. SQL seed zůstává zastaralý; všechny katalogové entity zůstávají pending (stav zdrojů vyjadřuje ověření zdroje, nikoli publikaci) a produkce beze změny.
100. 2026-11-30: další vlna PUNKGEN 2026 přidala 11 nových koncertů do centrálního events.json; jeden duplicitní záznam Brno 18. 4. byl sjednocen s existujícím punkgen-2026-brno-04-18. Aktuální počty: 2115 akcí (374 v roce 2026), 795 kapel, 688 míst, 857 zdrojů a 20 turné. Vše pending; SQL seed zůstává zastaralý a produkce nebyla změněna.
101. 2026-11-30: šestý průchod doplnil 5 nových akcí a obohatil 3 existující záznamy (Hřebejkárna, Bučovice, MACHI 50); přidán profil Pankhart. Aktuální počty: 2120 akcí (379 v roce 2026), 801 kapel, 693 míst, 880 zdrojů a 22 turné. Vše pending; SQL seed zůstává zastaralý a produkce nebyla změněna.
102. 2026-11-30: Rekurzivní větev The Fialky rozšířila sestavy Summer Punk Party 15. 8. 2026 a Starák Festu 14. 8. 2026. Doplněno 14 nových profilů kapel/interpretů a 15 profilových zdrojů; osm existujících profilů získalo doložené vazby na tyto akce. Eventy a místa nebyly duplikovány ani importovány; vše zůstává pending.
103. 2026-11-30: U The Fialky byly doplněny vazby na dva již evidované srpnové koncerty. Koupaliště Volyně bylo propojeno s akcí Summer Punk Party; pro Starák Fest bylo založeno místo Staré koupaliště v Říčanech u Prahy bez neověřené adresy. Produkce beze změny.
104. 2026-11-30: Rekurzivní větev Hopes rozšířila výzkumný archiv o tři potvrzené koncerty v Plzni, Českých Budějovicích a Brně. Do centrálního katalogu doplněno 7 profilů (Boost, Curselife, Thotal, Hyacinth, Kölmo, YI, Last Encounter), rozšířen profil Incriminate o doložené město Lučenec a přidáno 13 zdrojů. Tři akce zůstávají v pracovním research archivu, nikoli v centrálním events.json.
105. 2026-11-30: Větev Hopes → Hyacinth rozšířena o 13 archivních koncertních/festivalových uzlů z let 2021–2026. Doplněno 43 nových profilů účinkujících a 8 míst; neověřená identita/původ zůstává pending. Archiv je pracovní a před sloučením do centrálních events vyžaduje deduplikaci.
106. 2026-11-30: Větev Hyacinth pokračovala přes Eat Me Fresh a The Dropp. Do pracovních archivů přidáno 9 koncertů (2024–2026), 16 nových profilů účinkujících a 3 místa; River House dostal doplněný zdroj a ověřené město/žánr. Centrální events.json zůstává beze změny.
107. 2026-11-30: Větev The Dropp pokračovala přes Infarkt. Do pracovního archivu přidány tři nové akce 2025–2026, dva nové minimální profily (Diverze, Bohužel), rozšířeno deset profilů o ověřené původy/žánry a přidáno místo Letní scéna v Hlohové.
108. 2026-11-30: Větev The Dropp pokračovala přes Zvýšený riziko a Something Like. Do pracovních archivů přidáno šest koncertů, 15 nových minimálních profilů a místo Kulturní dům ve Svrčovci. Sdílené akce z archivů The Dropp nebyly opakovány.

### 10.4 Doplňující závěrečný záznam z původního dokumentu

## Hloubka 10 – Severals / Seeing Things (30. 11. 2026)

- Větev Something Like → Severals rozšířena o pět koncertních uzlů roku 2026: Futurum Music Bar, Nová Melodka, Rock Café, Pečky Fest a Divadlo pod lampou.
- Profil Severals doplněn o Plzeň, ČR a žánry metalcore/djent/modern metal. Přidán profil Seeing Things (Brno, modern metal), doložený společným koncertem 20. 11. 2026.
- Přidáno místo AFK Pečky – hřiště; ostatní místa už v katalogu existovala.
- Aktuální centrální počty: 966 kapel, 723 míst, 991 zdrojů; centrální events.json zůstává na 2 120 akcích. Pět koncertů je zatím v pracovním archivu.

- Opraveno propojení koncertu 28. 11. 2026 ve Svrčovci doplněním pracovního místa Kulturní dům (bez neověřené adresy). Aktuální počet míst: 724.


## Kontrola rekurzivního výzkumu – 30. 11. 2026

- 8 pracovních archivů obsahuje celkem 119 event záznamů; všechna event ID jsou unikátní.
- Všechny vazby band_ids, venue_id a source IDs v archivech jsou platné. Kontrola nenalezla duplicitní ID ani osiřelé reference.
- Centrální katalog: 2 120 akcí, 966 kapel, 724 míst, 991 zdrojů a 22 turné. Nové eventy zůstávají pouze v research archivech.
- Všechny nové a doplněné záznamy zůstávají pending. Produkce ani SQL seed nebyly změněny.

## 11. Jediná dokumentace a další pokračování

- Jediný README dokument v `data/seed_priprava/` je tento soubor: `data/seed_priprava/README.md`.
- `data/seed_priprava/research/artist-network/README.md` a `data/seed_priprava/vision-days/README.md` se po bezpečném sloučení odstraní.
- Závazná obecná metodika `install/seed_research/README.md` zůstává samostatně v instalační části repozitáře; nejde o další README uvnitř datové přípravy.
- Další výzkum naváže na poslední nedokončené úlohy uvedené v historickém deníku, ale všechny kandidáty znovu deduplikuje a ukládá už pouze do nových katalogových souborů.
- Před první novou dávkou se musí připravit a ověřit `index.json`, `status.json` a první soubory. Produkční import zůstává zakázán.


## Stabilní seed ID a budoucí import

Závazná pravidla identity záznamů, mapování na produkční ID, zachování vazeb, idempotence, napojení na starší data a podmínek importu jsou rozepsána v [dokumentu Stabilní seed ID a bezpečné propojení s produkční databází](seed-id-import.md). V JSON je kanonickým seed identifikátorem pole `key`; produkční tabulky budou mít samostatný sloupec `seed_id`. Interní číselná `id` produkce se nikdy nepřepisují. Tento dokument nepovoluje produkční import ani nemění SQL schéma.


## Průběžný stav výzkumu a obnovení po výpadku

Aktuální úloha, právě prohledávané dotazy a URL, průběžné výsledky, poslední uložené soubory, commit a přesný další krok se povinně zapisují do [živého checkpointu a deníku výzkumu](research-progress.md). Po každém ověřeném zdroji, profilu, účasti nebo vazbě se výsledek ihned ukládá do JSON katalogu a indexu a současně se aktualizuje checkpoint. Větší neuložené dávky nejsou povoleny. Při ztrátě spojení se pokračuje od posledního potvrzeného GitHub commitu podle tohoto deníku; dokončené hledání se bez nového důvodu neopakuje.


## SQL jako základ datového modelu a rozšířené identifikátory

Při každém zápisu se vychází z aktuálního výzkumného SQL schématu v `claude/seed/sql/` a z migrací v `claude/seed/migrations/`. JSON nesmí být zjednodušený seznam jmen. Musí zachovat všechna pole, která lze mapovat do těchto tabulek, a vedle nich může nést další ověřené identifikátory a kontakty. Před změnou SQL se znovu načte celé aktuální schéma; samotný výzkum SQL nemění.

### Kapela – mapování na `seed_bands`

Základní SQL pole: `name`, `name_normalized`, `country_code`, `city_id`, `city`, `genre_id`, `genre`, `description`, `website`, `facebook_url`, `bandzone_url`, `confidence`, `status`, `matched_band_id`. Migrace `003_seed_identity_verification.sql` doplňuje ověřovací stav a datum ověření webu, Facebooku a Bandzone.

Každý profil kapely má vždy klíče `facebook_url`, `web_url` a `email`; pokud údaj není známý, hodnota je `null`. Dále se podle dostupnosti ukládají `bandzone_url`, `logo_url`, `instagram_url`, `youtube_url`, `bandcamp_url`, `spotify_url`, `aliases[]`, `formed`, `members[]`. `web_url` se při mapování převádí na SQL pole `website`. Město a země se ukládají samostatně; `country_code` je ISO 3166-1 alpha-2. `city_id` a `genre_id` zůstávají null, dokud nejsou spolehlivě namapované na číselníky.

### Místo – mapování na `seed_venues`

Základní SQL pole: `name`, `name_normalized`, `country_code`, `city`, `address`, `postal_code`, `latitude`, `longitude`, `website`, `facebook_url`, `confidence`, `status`, `matched_venue_id`; migrace doplňuje ověřování webu a Facebooku.

Každé místo má vždy klíče `phone`, `web_url` a `email`; pokud údaj není známý, hodnota je `null`. Dále se podle dostupnosti ukládají `logo_url`, `instagram_url`, `description`, `operator`, `venue_type`, `capacity`, `opened_year`, `closed_year`. `web_url` se při mapování převádí na SQL pole `website`. Historické adresy jsou samostatná fyzická místa. Období provozu na adrese se uvede jen s důkazem. GPS se nikdy neodvozuje ze středu města.

### Akce – mapování na `seed_events` a `seed_event_bands`

Základní SQL pole akce: `name`, `event_type`, `date_from`, `date_to`, `time_start`, `country_code`, `city`, `venue_id`, `description`, `official_url`, `confidence`, `status`, `matched_event_id`. Vazba na místo se v pracovním JSON zapisuje přes stabilní `venue_key`, nikdy odhadnutým číselným ID.

Každá akce má vždy klíče `facebook_url`, `web_url`, `email` a `phone`; pokud údaj není známý, hodnota je `null`. Dále se podle dostupnosti ukládají `organizer`, `promoter`, `ticket_url`, `flyer_url`, `image_url`, `address`, `postal_code`. `web_url` se při mapování převádí na SQL pole `official_url`. Každá položka `bands[]` nese `band_key`, roli, pořadí, den a doložený čas vystoupení; odpovídá vazbě `seed_event_bands` (`role`, `sort_order`, `time_play`). Časy začátku a konce vystoupení lze ponechat jako rozšíření JSON, protože SQL zatím obsahuje pouze `time_play`.

### Zdroje a důkazní vazby

Záznam `source` odpovídá `seed_sources`: konkrétní `url`, `url_hash` (při importu), `domain`, `title`, `source_type`, `published_at`, `accessed_at`, `http_status`, `content_hash`, `page_excerpt`, `reliability`. Vazby zdroje na entity a konkrétní pole odpovídají `seed_source_links` (`field_name`, `evidence`). Každý důležitý údaj musí být dohledatelný přes `sources[]` a přesné `supports[]`.

### Povinná úplnost profilů

Každý profil se zakládá s kompletní sadou klíčů pro daný typ, i když některé hodnoty zůstávají null nebo prázdná pole. Při každém průchodu se aktivně dohledává oficiální web, Facebook, další sociální profily, telefon/e-mail, město, země, logo a popis; u míst také adresa, GPS a provozovatel; u akcí oficiální stránka, pořadatel, předprodej, flyer a celý line-up. Každá nalezená hodnota musí mít zdroj, který ji skutečně podporuje. Ověření URL se vede odděleně od pouhé existence odkazu. Neznámá hodnota je null; prázdný profil není důvodem sloupce vynechat. Pole navíc nesmí měnit význam SQL polí ani se vydávat za produkční sloupce.


## Výzkumná větev – český a slovenský punk (30. 11. 2026)

- Zkontrolován seznam 11 zadaných kapel. Existující profily nebyly duplikovány: NVÚ, Mladé Rozlety, Konflikt, Zeměžluč a Punkreas (SK).
- Doplněny existující profily NVÚ (Hradec Králové, vznik 1987, punk rock), Zeměžluč (Brno, vznik 1986, punk) a Punkreas (Moldava nad Bodvou, SK, punk-metal, vznik v polovině 90. let; přesný rok zůstává null).
- Založeny samostatné profily !V.V.Ú. (vznik 2019; personální návaznost na NVÚ, nikoli totožná kapela), Bella Fica (Ústí nad Labem, vznik 2005, činnost doložena 2006–2010), Znouzectnost (Plzeň, vznik 1986), Inseminační stanice (Brno, vznik 2008), Punk Floid (Zábřeh; vznik na přelomu 1999/2000, přesný rok ponechán null) a VPV – Veteráni příští války (Bystřice pod Hostýnem, vznik 2009).
- Ke všem novým profilům a doplněným údajům přidány konkrétní zdroje. Punk Floid má založené samostatné zdroje koncertních archivů 2004, 2006 a 2007; archivní koncerty se budou převádět na samostatné eventy po deduplikaci a rozpracování celého line-upu.
- První propojení doložená ve veřejných zdrojích: Punk Floid – N.V.Ú. (archivy 2004, 2006 a 2007), Punk Floid – Konflikt (2006/2007), Punk Floid – Znouzectnost (2006/2007). Punk Island vol. 3 (2004) již propojuje Konflikt, Mladé Rozlety a Punkreas; existující event se nebude duplikovat.
- Oficiální kalendář !V.V.Ú. uvádí 18. 12. 2026 Cestujúci Punk Island vol. 2 v Randal Clubu Bratislava s Konfliktem, Punkreasem a dalšími kapelami. Plakát potvrzuje také samotné !V.V.Ú.; akce je zatím kandidát na samostatný event a vyžaduje doplnění všech účinkujících a kontrolu venue ID.
- Všech 11 záznamů zůstává pending. Produkční import je zakázán.
- Další krok: zpracovat jednotlivé koncertní záznamy Punk Floid 2004–2007, oficiální archiv !V.V.Ú. včetně prosincové akce 2026, a koncertní kalendář Zeměžluč; následně rozšířit koncertní historii Inseminační stanice, Punkreasu a dalších prioritních kapel z úplných line-upů.


## Cestujúci Punk Island vol. 2 – Bratislava (18. 12. 2026)

- Z oficiálního kalendáře !V.V.Ú., plakátu a detailu TicketLIVE doložena bratislavská zastávka festivalu v Randal Clubu.
- Založen event `event-cestujuci-punk-island-vol-2-bratislava-2026-12-18` do `event_2026_ce.json`, propojen s existujícím místem `venue-randal-club-bratislava`.
- Line-up podle TicketLIVE: The Trousers, P.U.M., Hrubý domácí produkt, !V.V.Ú., Punkreas, Konflikt a Lecsapunk. Zapsány i jednotlivé časy vystoupení; poslední kapela hraje po půlnoci.
- Doplněny profily P.U.M. a Hrubého domácího produktu, přidán minimální záznam The Trousers. Existující profily !V.V.Ú., Punkreas, Konflikt a Lecsapunk byly znovu použity bez duplikace.
- TicketLIVE uvádí !V.V.Ú. 21:00–21:50, Openrock 23:30–00:20. Do eventu byla převzata varianta TicketLIVE a rozpor přidán do otevřených úkolů; čas není považován za definitivně vyřešený.
- U Lecsapunk je doplněna země HU podle označení (H) v programu; identita vůči starší položce Punk Island 2004 zůstává k ověření.
- Event má stav scheduled, nikoli historical/performed. Produkční import zakázán.


## Neziskovky neziskovkám – Ústí nad Labem (28. 10. 2006)

- Z koncertního archivu Punk Floid a nezávislého přehledu Punk.cz dohledána akce Neziskovky neziskovkám III; archiv odehraných koncertů Houby uvádí stejný den a město, ale číslování II.
- Založen event `event-neziskovky-neziskovkam-iii-usti-nad-labem-2006-10-28` v `event_2006_ne.json`, bez venue, protože zdroje konkrétní prostor nedokládají.
- Zapsány doložené varianty line-upu: společné kapely Houba, NVÚ, Punk Floid a Benjaming Band; Punk Floid dále uvádí Totální Nasazení, Konflikt, Peshatu a Flaming Cocks; Punk.cz uvádí Exni!to! a Kulturní zřízenost. Celý program zůstává částečný.
- Přidány minimální profily Houba, Peshata, Flaming Cocks, Exni!to! a Kulturní zřízenost; původ a žánry zůstávají null, dokud nebudou ověřeny.
- Akce je historical podle archivu odehraných koncertů Houby; line-up a název ročníku zůstávají rozporné. Otevřen úkol `NEZISKOVKY-2006-LINEUP-DISCREPANCY`.
- Produkční import zakázán.


## Punk Fest 2025 – Inseminační stanice (Havlíčkův Brod, 14. 3. 2025)

- Darkzin archiv potvrzuje akci Punk Fest 2025 v klubu OKO, Smetanovo nám. 30, Havlíčkův Brod, začátek 19:00.
- Založen event `event-punk-fest-2025-havlickuv-brod-2025-03-14` v `event_2025_pu.json` s kompletním zveřejněným seznamem šesti kapel: Inseminační stanice, T.D.O., 111. Pivní peruť, STOPIF, Koblych a I.Z.S.
- Založeno místo `venue-klub-oko-havlickuv-brod` s adresou a souřadnicemi převzatými z profilu místa.
- Přidány minimální profily T.D.O., 111. Pivní peruť, STOPIF, Koblych a I.Z.S. Neznámé údaje zůstávají null. I.Z.S. se automaticky neslučuje s Inseminační stanicí.
- Event je historical jako minulá akce v archivu; účast jednotlivých kapel zůstává listed, nikoli independently performed.
- Produkční import zakázán.
