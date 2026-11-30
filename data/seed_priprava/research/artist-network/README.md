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
