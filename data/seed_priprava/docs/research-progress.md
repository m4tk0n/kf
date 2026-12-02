# Výzkumný deník – K&F seed

## 2. 12. 2026 – větev HNF

Výchozí entita: Hrdinové nové fronty (HNF), ID 00402. Rekurzivní hloubka nejvýše 3 hrany. Všechna data zůstávají v `data/seed_priprava/`; produkční import neproveden.

### Založené koncertní uzly
- 00061 – Přehlídka punkových skupin, Zborná, 2. 11. 1985; první koncert HNF.
- 00062 – Punkový parník, Praha, 6. 7. 1985; F.P.B., Už jsme doma, Plexis, Jogurt BB. Hluchý telefon nedorazil.
- 00063 – Rockfest 87, Palác kultury Praha, 24.–26. 4. 1987; fotograficky doložený částečný line-up HNF, F.P.B., Majklův strýček, Modrý tanky, Radegast a Zóna A.
- 00064 – Rockfest 88 – Tvrdé jádro, Malý sál Paláce kultury, 1. 4. 1988 od 17:00; plakátový program, část účasti je samostatně potvrzena.
- 00065 – Rocková bilance 88, Velký sál Lucerny, 4. 12. 1988; částečně doložený line-up Zóna A, HNF, Majklův strýček.
- 00066 – Poslední koncert HNF, Žalák Ostrava, 11. 12. 1988; HNF, Masomlejn, Buřinky II.
- 00067 – HNF Live Brno-Musilka, 1988; přesný den není znám.
- 00068 – Masomlejn, video koncertu v Brankách u Valmezu, 1986; den a prostor neznámé.
- 00069 – Masomlejn, Mixuláš v S-klubu Olomouc, konec 1986; přesný den neznámý.
- 00070 – Masomlejn Live 89, 25. 4. 1989; místo konkrétního záznamu neznámé.
- 00071 – Druhý koncert Buřinky II, Dolní Lhota, jaro 1989; přesný den a venue neznámé.
- 00072 – Radegast, krajské kolo Rockfestu v Ostravě, prosinec 1987; přesný den a venue neznámé.
- 00073 – První ostravský koncert Visacího zámku v Žaláku, před Mikulášem 1988; přesný den neznámý.
- 00074 – Koncert straněných skupin v Teplicích, 1985; Už jsme doma doloženo jako pořadatel, nikoli jako účinkující.
- 00075 – Michael's Uncle Live Brno 1988, klub Rubín, březen 1988; LP vydáno 24. 4. 2022.
- 00076 – Majklův strýček, U Zlatého melouna, 26. 3. 1988.
- 00077 – Michael's Uncle, letní scéna PKOJF v Holešovicích, 24. 6. 1988.
- 00078 – plánovaný koncert Majklova strýčka ve smíchovském Futuru, 23. 11. 1988; uskutečnění není potvrzeno.

### Nové kapely
- 00402 Hrdinové nové fronty
- 00403 F.P.B.
- 00404 Radegast
- 00405 Majklův strýček / Michael's Uncle / M.O.
- 00406 Visací zámek
- 00407 Už jsme doma
- 00408 Plexis
- 00409 Jogurt BB
- 00410 Masomlejn
- 00411 Buřinky II (původní název Knedlík vzor 58)
- 00412 Buřinky III (samostatný historický název, sdílené identity_id 00411)

### Nová místa
- 00050 Palác kultury (dnešní Kongresové centrum Praha)
- 00051 Lucerna – Velký sál
- 00052 Klub Žalák (vedlejší sál hostince)
- 00053 Palác kultury – Malý sál
- 00054 S-klub Olomouc (historická adresa neověřena)
- 00055 Klub Rubín Brno (adresa neověřena)
- 00056 Zlatý meloun – klub, Michalská ulice
- 00057 PKOJF – letní scéna

### Otevřené body
- Kompletní line-up Rockfestu 1987 a přesné dny jednotlivých vystoupení.
- Samostatný záznam HNF „Reálný punk kontra reálný hnůj – Live in Pakul '87“; datum a přesná venue neověřeny, neslučovat s Rockfestem 1987.
- Přesný název parníku a přesná adresa přístaviště Punkového parníku.
- Přesné venue přehlídky ve Zborné.
- Nevyřešené pořadí video koncertu Masomlejnu v Brankách a koncertní premiéry na Mixuláši.
- Plánovaný koncert Majklova strýčka ve Futuru 23. 11. 1988: výsledek neznámý.
- Koncert straněných skupin v Teplicích: UJD je doloženo jako pořadatel, nikoli jako účinkující.

### Stav katalogu
- Kapely: 420 záznamů, poslední ID 00422.
- Místa: 57 záznamů, poslední ID 00057.
- Akce: 78 záznamů v indexech, poslední použité ID 00078.
- Turné: 2 záznamy.
- Produkční import: neproveden.


## 2. 12. 2026 – Rockfest 87 laureáti a Rockfest 88

Rockfest 87 (event `00063`) byl doplněn o laureáty z reportáže ČT24 z 26. 4. 1987: Buty, Z kopce, Laura a její tygři, Titanic, Betula Pendula, Hudba Praha a Precedens. Založeny nové profily `00413`–`00418`. Založen také profil Tří sester `00419`, Jasné Páky `00420` a Minimálního orchestru `00421`; Hudba Praha a Jasná Páka sdílejí identity_id `00417`, Minimální orchestr je třetí hranou přes Betula Pendula.

Rockfest 88 (event `00064`) je nyní veden jako festivalový celek 1.–3. 4. 1988 v Paláci kultury a Lucerně. Zachovaný program Tvrdé jádro z Malého sálu 1. 4. od 17:00 je uložen v `stage_programs`. Tři sestry a Masomlejn jsou potvrzeni jako účastníci festivalu, ale jejich scéna není známa; F.P.B., Majklův strýček a Už jsme doma jsou zatím pouze uvedeni na plakátu bez nezávislého potvrzení odehrání.

Aktuální počty indexovaných záznamů: 419 kapel (poslední ID 00421), 60 míst (poslední ID 00060), 86 akcí (poslední ID 00086), 2 turné. Produkční import neproveden.


Doplněn také profil Ošklid `00422` jako spoluinterpreta split alba Z kopce/Ošklid: Ještě pořád tady je naděje II (1992). Samostatná historie Ošklidu zatím není ověřena. Celkem 420 kapel, poslední ID 00422.


## 2. 12. 2026 – P.V.A. (ID 00061)

Otevřena samostatná větev P.V.A. s limitem 3 hran. Zpracovány dva doložené festivaly roku 2026: PUNKOVÝ ŽNĚ vol.3 (event 00087, Letní parket Žerovice 00061) a Něcobraní 2026 (event 00088, Hostinec Pod Kopcem 00062). Založeno 13 profilů souvisejících hudebních účinkujících 00425–00437, oba kompletní hudební line-upy jsou propojené s P.V.A. Aktualizován profil P.V.A. o doloženou sestavu a vydání 2016, 2020 a 2021. Zdroje jsou v `source_pva_concert_branch_2026.json`; produkční import neproveden.

Další úloha: projít archiv P.V.A. na Plzeňské hudbě – koncerty a festivaly 2010–2026 – a pokračovat třetí hranou přes nově nalezené prioritní kapely.


### Třetí hrana přes Drtimosaz

P.V.A. → PUNKOVÝ ŽNĚ vol.3 → Drtimosaz → koncert Festival na ulici 2026 – Drtimosaz dne 16. 8. 2026, 19:00–20:00, Náplavka U Ježíška, Plzeň (event 00089, venue 00063). Profil Drtimosaz rozšířen o vznik v lednu 2004, historii sestavy a devět vydání z let 2004–2024 podle Bandzone. Městský kulturní katalog potvrzuje Náplavku U Ježíška jako prostor pro koncerty a festivaly. Hloubka větve zůstává přesně do tří hran.


## 2. 12. 2026 – P.V.A. – archiv koncertů 2025

Z profilu P.V.A. na Plzeňské hudbě bylo převzato sedm odehraných koncertů v roce 2025: 25. 1. Loza; 1. 3. Restaurace V Háji; 25. 4. U Šípků; 16. 5. Falcon Club; 20. 6. Pijavice koupaliště; 13. 12. URBEX Club; 20. 12. Nostalgická putyka Bonn. Všechny eventy mají doložený začátek a kompletní line-up dle archivního přehledu. Založeno 12 profilů účinkujících `00438`–`00449` a 7 míst `00064`–`00070`. Source profil `source_pva_archive_concerts_2025.json`. Produkční import neproveden.


## 2. 12. 2026 – P.V.A. – koncerty a festivaly 2025

Z archivu Plzeňské hudby doplněno sedm koncertů P.V.A. z roku 2025 (eventy `00090`–`00096`) a tři festivaly s detailním programem: Raven Fest 2025 (`00097`, P.V.A. 26. 7. v 15:30), Měcholupské dunění (`00098`, P.V.A. 16. 8.) a Setkání pod rokycanskou věží 2025 (`00099`, P.V.A. 20. 9. v 19:10). Založeno 22 profilů účinkujících `00438`–`00449` a `00450`–`00471` (včetně odděleného Benjaming´s Clan), 10 nových míst `00064`–`00073` celkem v této etapě. Všechny eventové vazby na kapely a místa byly ověřeny proti typovým indexům. Produkční import neproveden.


## 2. 12. 2026 – P.V.A. – koncerty 2010–2011

Z archivu Plzeňské hudby doplněno osm odehraných koncertů P.V.A. z let 2010–2011 (eventy `00100`–`00107`) s line-upy, místy a začátky. Přidáno osm kapelních profilů `00472`–`00479` a pět míst `00074`–`00078`; rozšířen profil Adolpho `00462`. Žádnej strach `00479` je oddělen od Žádnej stres `00028`. Vytvořeny roční event indexy 2010 a 2011. Produkční import neproveden.


## 2. 12. 2026 – P.V.A. – koncerty 2012–2013

Doplněno pět koncertů P.V.A. z let 2012–2013 (eventy `00108`–`00112`) s line-upy, místy, začátky a vstupným, pokud bylo uvedeno. Založeno pět profilů kapel `00480`–`00484` a historické místo Vinárna pod věží `00079`. Vytvořeny roční event indexy 2012 a 2013. Kontrola potvrdila všechny vazby na existující kapely a místa. Produkční import neproveden.


## 2. 12. 2026 – P.V.A. – koncerty 2016–2017

Doplněno pět koncertů P.V.A. z let 2016–2017 (eventy `00113`–`00117`), sedm kapelních profilů `00485`–`00491` a tři místa `00080`–`00082`. Profily Budulínek a Sisus Ralsis rozšířeny o žánr a původ. Vytvořeny roční event indexy 2016 a 2017. Kontrola potvrdila všechny vazby na existující kapely a místa. Produkční import neproveden.


## 2. 12. 2026 – P.V.A. – koncerty 2018–2019

Doplněno osm koncertů P.V.A. z let 2018–2019 (eventy `00118`–`00125`) s line-upy, místy, začátky a vstupným, pokud bylo uvedeno. Založeno deset profilů účinkujících `00492`–`00501` a sedm míst `00083`–`00089`. Vytvořeny roční event indexy 2018 a 2019; kontrola potvrdila všechny vazby na kapely a místa. Produkční import neproveden.

## 2. 12. 2026 – P.V.A. → Důležitá in Formace → koncert 15. 2. 2020

### Právě prohledávám / dokončená jednotka
- Kořen: P.V.A. 00061.
- Hrana 1: event 00127, 14. 8. 2020, Depo 2015, P.V.A. + Důležitá in Formace.
- Hrana 2: Důležitá in Formace 00498.
- Hrana 3: koncert 15. 2. 2020 v Podbrdské hospodě, Těně.

### Dotazy a zdroje
- Archiv Důležité in Formace: https://www.plzenskahudba.cz/kapely.php?detail=6265 – dokládá 15. 2. 2020, Do Konce?, Důležitou in Formaci, Nízkou úroveň, Těně, Podbrdskou hospodu a 20:00; profil uvádí punk rock a Rokycany.
- Archiv Do Konce?: https://plzenskahudba.cz/kapely.php?detail=8703 – další profilový pohled potvrzuje shodný line-up, datum, místo a čas; profil uvádí punk rock a Rokycany.
- Profil místa: https://www.plzenskahudba.cz/mista.php?detail=318 – potvrzuje Podbrdskou hospodu (Těně), web místa a archiv koncertů 2010–2020 včetně akce 15. 2. 2020.
- Deduplikace: index eventů 2020 obsahoval pouze eventy 00126 a 00127; datum 15. 2. 2020 v něm nebylo. Index kapel neobsahoval profil Do Konce?; index míst neobsahoval Podbrdskou hospodu.

### Uložené entity a soubory
- Band 00507, key band-do-konce-cz: jsons/band/band_do-konce-cz_00507.json.
- Venue 00093, key venue-podbrdska-hospoda-tene-cz: jsons/venue/venue_podbrdska-hospoda-tene-cz_00093.json. Adresa zůstává null, není ověřena.
- Event 00137, key event-do-konce-dulezita-in-formace-nizka-uroven-2020-02-15-tene: jsons/event/2020-02-15_do-konce-dulezita-in-formace-nizka-uroven_00137.json.
- Source: jsons/source/source_pva_branch_dulezita-in-formace_2020.json.
- Aktualizovány typové indexy kapel, míst a eventů 2020 a čítače.
- Indexované počty po uložení: 505 kapelních profilů, 93 míst, 126 akcí, 2 turné. Nejvyšší přidělená ID: band 00507, venue 00093, event 00137. Čítače ID řad v _counters.json: 507 / 93 / 137 / 2.
- Produkční import neproveden; nové záznamy pending.

### Další přesný krok
Pokračovat archivem Nízké úrovně: https://plzenskahudba.cz/kapely.php?detail=4413 – pouze na třetí hraně z P.V.A. přes její již existující vazbu na event 00129 (21. 8. 2021, U Pardála). Procházet její eventy 2020–2024, kontrolovat datum/místo/program proti typovým indexům a nepřidávat samostatnou historii mimo tento rozsah větve.
## 2. 12. 2026 – P.V.A. → Nízká úroveň → koncert 28. 10. 2023

### Právě prohledávám / dokončená jednotka
- Kořen P.V.A. 00061 → event 00129 (21. 8. 2021, U Pardála) → Nízká úroveň 00080 → event 00138.
- Event 28. 10. 2023 v U Pardála, Rokycany: Důležitá in Formace, Nízká úroveň, Plesnivý fazole, Wosa; začátek 18:30, vstupné 150 Kč.

### Zdroje
- Archiv Nízké úrovně: https://plzenskahudba.cz/kapely.php?detail=4413 – potvrzuje kompletní program, datum, místo, čas a vstupné.
- Archiv Důležité in Formace: https://www.plzenskahudba.cz/kapely.php?detail=6265 – potvrzuje stejnou akci a kompletní line-up.
- Archiv U Pardála: https://www.plzenskahudba.cz/mista.php?detail=1168 – potvrzuje datum, line-up a čas.
- Deduplikace: index 2023 obsahoval pouze eventy 00134 a 00135; akce 28. 10. 2023 nebyla evidována. Všechny čtyři kapely a venue 00073 již měly profily.

### Uložené soubory
- Event 00138: jsons/event/2023-10-28_dulezita-in-formace-nizka-uroven-plesnivy-fazole-wosa_00138.json.
- Source: jsons/source/source_pva_branch_nizka-uroven_2023.json.
- Aktualizován index eventů 2023 a čítač eventů.
- Indexované počty: 505 kapelních profilů, 93 míst, 127 akcí, 2 turné. Nejvyšší ID: band 00507, venue 00093, event 00138.
- Produkční import neproveden; event zůstává pending.

### Další krok
Pokračovat archivem Nízké úrovně v rozsahu 2020–2024; kandidáti musí mít kompletní line-up, konkrétní místo a nesmějí duplikovat eventy 00126–00138.

## P.V.A. → Nízká úroveň – koncertní archiv 2020, pokračování (2. 12. 2026)

V hloubce 3 byly z archivu Nízké úrovně zapsány čtyři další odehrané koncerty:
- Event 00139 – 20. 6. 2020, Myslivna, Hradec u Stoda, 19:00: Nízká úroveň, S.A.S., T.B.N. Potvrzeno archivy Nízké úrovně, S.A.S. a místa Myslivna.
- Event 00140 – 31. 7. 2020, Košutka, házenkářské hřiště, Plzeň, 19:00, vstup zdarma: Nízká úroveň. Potvrzeno archivem kapely a archivem místa.
- Event 00141 – 21. 8. 2020, Sportkemp, Kralovice, 20:00: Chuť, Nízká úroveň. Potvrzeno archivy obou kapel a místa.
- Event 00142 – 20. 9. 2020, Kavárna U Ježíška, Plzeň, 18:00, vstup zdarma: Nízká úroveň. Potvrzeno archivem kapely a archivem místa.

Nová místa: Myslivna 00094, Košutka – házenkářské hřiště 00095, Sportkemp 00096 a Kavárna U Ježíška 00097. Přesné adresy nebyly v použitých zdrojích doloženy a zůstávají null. Všechny kapely měly existující profily; doplněny jejich zdrojové vazby. Source profil: `jsons/source/source_pva_branch_nizka-uroven_2020.json`. Aktualizovány indexy eventů 2020 a míst, čítače a aktivní checkpoint. Indexované počty: 505 kapel, 97 míst, 131 akcí, 2 turné; poslední ID eventu 00142, venue 00097. Produkční import neproveden; záznamy pending.

Otevřené: archiv Nízké úrovně dále uvádí koncerty 7. 3., 3. 7., 24. 7. a 25. 7. 2020. Termín 14. 8. 2020 je nejednoznačný: archiv Nízké úrovně uvádí Easy Riders + Nízká úroveň v Hospůdce U Jána od 18:00, zatímco event 00127 eviduje P.V.A. + Důležitou in Formaci v Depu 2015 od 19:00. Zatím se nevytváří druhý event ani nemění event 00127; nejprve je nutné ověřit, zda šlo o dvě samostatná vystoupení.


## 2. 12. 2026 – F.O.S.GEN. (ID 00514)

Otevřena nová výzkumná větev F.O.S.GEN. s maximální hloubkou 2 hrany. Založen profil `band/band_fosgen-cz_00514.json` a zdrojový profil `source/source_fosgen_profile.json`; doplněn `_index_band.json`, čítač a aktivní checkpoint. Ověřeno: používané zápisy F.O.S.GEN., Fosgen a Fuck Off System Generator; Praha; punk. F.O.S.GEN. je v programech označována jako mladá pražská punková kapela. Koncertní oznámení z 15. 11. 2025 uvádí novou sestavu, ale jména členů nejsou doložena. Přestávka oznámená na listopad 2026 je časově neurčitá (minimálně rok), nikoli ukončení kapely.

Zdroje: https://www.fobiazine.net/news_detail/22378/vzdor-fest-xii-uz-tento-vikend-v-hostasovicich ; https://bandzone.cz/koncert/557181-praha-hospoda-brouk-fuck-off-system-generator-tour ; https://bandzone.cz/koncert/558758-2026-02-21-thepeacemakers-bajkazyl-hradec-kralove ; https://www.afed.cz/text/8530/hudbou-proti-spd?lang=czech ; https://www.facebook.com/share/18FjNAmjzH .

Otevřené koncertní kandidáty: 15. 11. 2025 Hospoda Brouk (Praha); 21. 2. 2026 Bajkazyl (Hradec Králové); 7. 5. 2026 Cross Club (Praha); 23. 5. 2026 JelenFest / U Jelena (Mimoň); 5. 6. 2026 Narozeninoví Marvini (Praha-Motol); 7. 8. 2026 Jump or Die Fest (Prostřední Bečva); 15. 8. 2026 Vzdor Fest (Hostašovice); 6. 11. 2026 Last Fuck Off System Generator Party (Ostrava). U všech je nutné deduplikovat a ověřit skutečné odehrání a úplný line-up. Historický výskyt názvu Fosgen v tisku 80. let zatím není ztotožněn s dnešní kapelou. Diskografie, rok založení a sestava zůstávají otevřené. Produkční import neproveden.


## 2. 12. 2026 – F.O.S.GEN. – vznik a zakladatel

Doplněn profil `00514` o uživatelský podklad: vznik na přelomu let 2022/2023 v Praze, první koncerty a záznamy v roce 2023, zakladatel a zpěvák Dominik „Pudink“ Sikora, DIY způsob fungování a personální obměny na postu kytaristy. Doplněny žánrové a ideové souvislosti: extreme environmental anarcho punk / street punk, hardcore a thrash metalové prvky, antifašismus a environmentální témata.

Uživatel odkázal na rozhovory ve fanzinu The Punkavec: číslo 2, rubrika „Mládí vřed“, a číslo 10, rozhovor se zpěvákem Pudinkem. Přímé skeny, bibliografické údaje a přesné citace zatím nebyly dohledány; tato fakta jsou proto v profilu označena jako uživatelský podklad, nikoli nezávisle ověřená. Environmentální projekty Dominika Sikory v Indonésii a ochrana mořských želv zůstávají samostatným bodem k ověření. Přesné datum prvního koncertu, venue, sestava v jednotlivých obdobích a diskografie zůstávají otevřené. Produkční import neproveden.


## 2. 12. 2026 – Baby Secondhand – koncerty 2014–2015

- Zkontrolován existující profil Baby Secondhand `00606`; nebyl založen duplicitní profil. Profil rozšířen o nové zdroje a historické poznámky.
- Založeny eventy `00308` (17. 5. 2014, Klub Art, Opava), `00309` (17. 7. 2014, Opavské kulturní léto, Dolní náměstí), `00310` (25. 10. 2014, Klub Art, Opava) a `00311` (24. 4. 2015, KD Horní Újezd).
- Event `00309` má stav `occurred` a účast Baby Secondhand `confirmed_performed`, protože vystoupení potvrzuje dobový program i retrospektivní kronika města Opavy.
- Eventy `00308`, `00310` a `00311` zůstávají `announced` / `listed`: použité zdroje dokládají dobové oznámení, nikoli nezávislé zpětné potvrzení odehrání.
- Založena místa `00196` Dolní náměstí – koncertní prostor, Opava, a `00197` Kulturní dům Horní Újezd. Klub Art používá existující místo `00192`.
- Aktualizovány `_index_event_2014.json`, `_index_event_2015.json`, `_index_venue.json`, `_counters.json` a `_status.json`. Přidán zdrojový soubor `source-baby-secondhand-concerts-2014-2015.json`.
- Nový stav katalogu: 971 kapel, 197 míst, 311 akcí, 5 turné. Produkční import neproveden.
- Další krok: dohledat první koncert, přesné datum a místo vystoupení s The Adicts a další koncerty 2012–2013. Roky 2019–2022 se podle pokynu vynechávají.


## 2. 12. 2026 – Baby Secondhand – debut a koncert s The Adicts (2014)

- Oficiální archiv Barrák Music Clubu potvrzuje 14. 2. 2014 v 20:00 koncert Zóna A + Baby Secondhand a výslovně jej označuje jako exkluzivní premiéru Baby Secondhand v Ostravě. Založen event `00313`; první doložené veřejné vystoupení doplněno do profilu kapely `00606`.
- Tentýž archiv potvrzuje 11. 4. 2014 v 19:00 line-up The Adicts (UK), Bulbulators (PL), Degradace a Baby Secondhand v Barráku. Založen event `00312`.
- Založeny plné profily zahraničních účinkujících The Adicts `00972` a Bulbulators `00973`; jejich další koncertní síť se v této větvi nerozvíjí. Degradace `00119`, Zóna A `00185`, Baby Secondhand `00606` a venue Barrák `00098` již existovaly.
- Zdrojové záznamy: `source-baby-secondhand-first-concert-barrak-2014.json` a `source-baby-secondhand-adicts-barrak-2014.json`.
- Aktualizovány typové indexy kapel a eventů 2014, čítače a aktivní checkpoint. Stav katalogu: 973 kapel, 197 míst, 313 akcí, 5 turné. Produkční import neproveden.
- Další krok: pokračovat koncertní historií od debutu a procházet koncerty 2014–2018; roky 2019–2022 se vynechávají dle pokynu.


## 2. 12. 2026 – Baby Secondhand – koncert v Barráku 3. 2. 2018

- Oficiální archiv Barrák Music Clubu potvrzuje 3. 2. 2018 v 19:00 koncert Erar Ešus, Baby Secondhand a Cocaine Party.
- Založen event `00314` – Punk-Rockové narozeniny, Barrák Ostrava. Skutečné odehrání potvrzuje také vlastní historie Erar Ešus, která uvádí více než 150 platících návštěvníků, a živé video „ERAR EŠUS LIVE (Ostrava – Barrák 3.2.2018)“.
- Založeny profily Erar Ešus `00974` a Cocaine Party `00975`; oba účinkující mají zdrojově podloženou historii a diskografii. Baby Secondhand používá profil `00606`, venue Barrák `00098`.
- Přidán zdroj `source-baby-secondhand-barrak-2018.json`; aktualizovány index kapel, event index 2018, čítače, profil Baby Secondhand a aktivní checkpoint.
- Stav katalogu: 975 kapel, 197 míst, 314 akcí, 5 turné. Produkční import neproveden.
- Další krok: pokračovat roky 2015–2016; dohledat přesný termín Tattoo Session Silesia 2016 a další potvrzené koncerty. Roky 2019–2022 vynechat.


## 2. 12. 2026 – Baby Secondhand – Joy Run 2015 a Tattoo Session Silesia 2016

- Event `00315`: Joy Run, 19. 4. 2015, Městské sady Opava. Městská kronika retrospektivně potvrzuje hudební doprovod a výslovně jmenuje Baby Secondhand, Bad Boyz, Špek Band a Urban Robot. Baby Secondhand mají stav `confirmed_performed`; ostatní kapely zůstávají zatím jen v textovém popisu, protože identifikace/profily nebyly v této větvi dokončeny. Zpráva ZŠ ze dne 20. 4. 2015 potvrzuje konání akce.
- Event `00316`: Tattoo Session Silesia, kostel sv. Václava, Opava, sobota 8. 10. 2016. Pořadatel 19. 8. 2016 avizoval Baby Secondhand na sobotní podvečer; ročník se konal 7.–8. 10. 2016. Záznam zůstává `announced` / `listed`, protože nezávislé zpětné potvrzení vystoupení ani přesný čas nebyly nalezeny.
- Založena místa Městské sady Opava `00198` a Kostel sv. Václava `00199`; přidány source soubory `source-baby-secondhand-joy-run-2015.json` a `source-baby-secondhand-tattoo-session-2016.json`.
- Aktualizovány indexy míst a eventů 2015/2016, čítače, profil Baby Secondhand a aktivní checkpoint. Stav katalogu: 975 kapel, 199 míst, 316 akcí, 5 turné. Produkční import neproveden.
- Další krok: ověřit Tattoo Session 2016 zpětným dokladem a dohledat další koncerty 2015–2017; identifikovat další kapely uvedené na Joy Run.


## 2. 12. 2026 – Baby Secondhand – Klub Art, 18. 11. 2017

- Oficiální kulturní kalendář Opavy pro listopad 2017 uvádí 18. 11. v 20:00 v Klubu Art koncert Baby Secondhand + Cheers.
- Založen event `00317`, navázán na existující profily Baby Secondhand `00606`, Cheers `00499` a venue Klub Art `00192`.
- Záznam zůstává `announced` / `listed`: zatím nebyl nalezen nezávislý post-event doklad, který by potvrzoval skutečné odehrání.
- Přidán zdroj `source-baby-secondhand-cheers-opava-2017.json`; aktualizovány event index 2017, čítač, profil Baby Secondhand a aktivní checkpoint.
- Stav katalogu: 975 kapel, 199 míst, 317 akcí, 5 turné. Produkční import neproveden.
- Další krok: prověřit další koncerty 2015–2017 a zpětně potvrdit oznámené termíny.


## 2. 12. 2026 – Baby Secondhand – koncerty 2016–2017 (další nálezy)

- Event `00318`: 19. 2. 2016, Klub Art Opava, Baby Secondhand + Upside Down!cz + speciální host Sidney (Staré Pušky) akusticky. Zdroj: oficiální kulturní kalendář města Opavy; stav `announced`.
- Event `00319`: 4. 11. 2016, Sokolík, Frýdek-Místek, Black and Blue + Boy + Baby Secondhand. Zdroj: PunkGen 2016; stav `announced`, profily Black and Blue a Boy zatím nejsou spolehlivě rozlišeny.
- Event `00320`: 3. 3. 2017, Buben, Praha, Black and Blue + Baby Secondhand + Dezert of the Day + Vole!. Zdroj: PunkGen 2017; stav `announced`, ostatní účinkující čekají na identifikaci.
- Event `00321`: 2. 6. 2017, 20:00, Barrák Ostrava, Davová Psychóza + Baby Secondhand + Antisocial Skills. Oficiální archiv Barráku potvrzuje historický line-up; event má stav `occurred`.
- Založen profil Antisocial Skills `00976`, propojen s existující Davovou Psychózou `00250`; duplicitní záznam Davové Psychózy `00063` nebyl použit. Založena místa Sokolík `00200` a Buben `00201`.
- Přidán zdrojový soubor `source-baby-secondhand-concerts-2016-2017.json`; aktualizovány indexy kapel, míst a eventů 2016/2017, čítače, profil Baby Secondhand a checkpoint.
- Stav katalogu: 976 kapel, 201 míst, 321 akcí, 5 turné. Produkční import neproveden.
- Další krok: prověřit announced koncerty 2016–2017, identifikovat zbývající účinkující a dohledat koncerty 2012–2013.


## 2. 12. 2026 – Baby Secondhand – dokončení line-upu Buben 2017 a Sokolík 2016

- Identifikována a založena kapela Black And Blue `00977` (Frýdek-Místek, punk, aktivní od 2009; profil Bandzone uvádí sestavu a diskografii). Propojena s koncertem Sokolík 4. 11. 2016 (`00319`) a Buben 3. 3. 2017 (`00320`).
- Identifikována a založena kapela Dezert of the Day `00978` (Praha, punk-rock; album Náš punk 2016 a Život je párty 2019) a Vole! `00979` (Praha, punk/hardcore, vznik 2016). Obě propojeny s eventem Buben 3. 3. 2017 (`00320`).
- Event `00320` má nyní kompletní line-up čtyř profilově propojených kapel: Black And Blue, Baby Secondhand, Dezert of the Day a Vole!.
- Event `00319` má nyní propojené Black And Blue a Baby Secondhand; účinkující Boy zůstává bez profilu, protože nebyl jednoznačně rozlišen.
- Aktualizovány index kapel, čítače, oba eventy, profil Baby Secondhand a checkpoint. Stav katalogu: 979 kapel, 201 míst, 321 akcí, 5 turné. Produkční import neproveden.


## 2. 12. 2026 – Baby Secondhand – zrušený koncert v Jeseníku 2015

- Bandzone archiv uvádí plánovaný koncert Baby Secondhand + Upside Down!cz v Jeseníku dne 6. 6. 2015 ve 21:20 a výslovně jej označuje `Zrušeno`.
- Založen event `00322` se stavem `cancelled`; obě kapely mají účast `cancelled`. Není evidován jako odehraný koncert a nebylo založeno místo, protože přesný klub/venue není uveden.
- Přidán zdroj `source-baby-secondhand-jesenik-cancelled-2015.json`; aktualizovány event index 2015, čítač, profil Baby Secondhand a checkpoint.
- Stav katalogu: 979 kapel, 201 míst, 322 akcí, 5 turné. Produkční import neproveden.


## 2. 12. 2026 – Baby Secondhand – doplnění Joy Run 2015

- K již existujícímu eventu `00315` (Joy Run, 19. 4. 2015, Městské sady Opava) doplněny dobové tiskové zprávy Sport.cz (17. 4. 2015) a Behej.com (14. 4. 2015). Oba zdroje uvádějí Baby Secondhand, Špek Band, Urban Robot a Bad Boyz v hudebním doprovodném programu.
- Městská kronika Opavy nadále slouží jako zpětné potvrzení uskutečnění akce; přesný čas setu Baby Secondhand není doložen.
- Urban Robot je identifikován jako reggae/hip-hopové duo Mic-key Dreadalist + Raazyph, Bad Boyz jako opavská reggae/hip-hop crew; nejde o punkové kapely. Špek Band je v opavských zdrojích doložen již dříve, ale bez dostatečného rozlišení konkrétní sestavy. Proto nebyly zakládány nové profily mimo rozsah ani neověřené identity. Všechna jména zůstávají v popisu eventu.
- Výrok Barta o významném koncertu s The Adicts odpovídá již existujícímu eventu `00312` z 11. 4. 2014 v Barráku; nový event nebyl duplicitně vytvořen.
- Aktualizovány event `00315`, profil Baby Secondhand, `_status.json` a tento výzkumný deník. Počet entit se nemění: 979 kapel, 201 míst, 322 akcí, 5 turné. Produkční import neproveden.


## 2. 12. 2026 – Baby Secondhand – ověření počátků kapely 2012–2014

- Znovu prověřeny webové archivy pro roky 2012 a 2013; nebyl nalezen konkrétní veřejný koncert Baby Secondhand z těchto let.
- Bandzone a rozhovor Fakker potvrzují vznik/rozjezd v roce 2012, nejprve duo Bart + Béďa, následné rozšíření sestavy. Nejde ale o doklad konkrétního koncertu.
- První konkrétní veřejné vystoupení v dosud nalezených pramenech zůstává 14. 2. 2014 v Barrák Music Clubu, pořadatelem označené jako ostravská premiéra Baby Secondhand. Formulace „ostravská premiéra“ neprokazuje, že kapela předtím nikde nehrála.
- Rozhovor Fakker z 25. 7. 2017 potvrzuje, že Bart označil vystoupení s The Adicts za jeden z významných úspěchů; vazba je pokryta existujícím eventem `00312` z 11. 4. 2014.
- Aktualizovány profil Baby Secondhand, `_status.json` a tento výzkumný deník. Počet entit se nemění: 979 kapel, 201 míst, 322 akcí, 5 turné. Produkční import neproveden.


## 2. 12. 2026 – Baby Secondhand – opakovaná kontrola oznámených koncertů 2016–2017

- `00318` – 19. 2. 2016, Klub Art Opava: oficiální kulturní kalendář města uvádí Baby Secondhand + Upside Down!cz a speciálního hosta Sidneyho ze Starých Pušek v akustickém setu. Je to důkaz oznámení, nikoli odehrání.
- `00319` – 4. 11. 2016, Sokolík Frýdek-Místek: PunkGen uvádí Black And Blue, Boy a Baby Secondhand ve 20:00; záznam odkazuje na plakát. Zpětný report nebo fotografie s potvrzením vystoupení nebyly nalezeny.
- `00320` – 3. 3. 2017, Buben Praha: PunkGen uvádí Black And Blue, Baby Secondhand, Dezert of the Day a Vole! v 19:00; záznam odkazuje na plakát. Zpětný report nebo fotografie s potvrzením vystoupení nebyly nalezeny.
- `00317` – 18. 11. 2017, Klub Art Opava: oficiální kulturní kalendář města uvádí koncert Baby Secondhand + Cheers! ve 20:00; dobová akční stránka CS MUSIC byla vložena 23. 10. 2017 a uvádí vstupné 100/130 Kč. Oba zdroje dokládají plánování a propagaci, nikoli samotné odehrání.
- Všechny čtyři eventy zůstávají `event_status: announced` a účast kapel `listed`. Žádný nebyl převeden na odehraný koncert bez post-event důkazu.
- Do profilu Baby Secondhand doplněny zdroje a vysvětlující poznámka; u eventu `00317` doplněna CS MUSIC akční stránka a zpřesněna poznámka o stavu důkazů. Aktualizovány `_status.json` a výzkumný deník. Počet entit beze změny: 979 kapel, 201 míst, 322 akcí, 5 turné. Produkční import neproveden.


## 2. 12. 2026 – Baby Secondhand – doplnění koncertů 2018

- `00323` – 2. 2. 2018, Music Club Kotelna, Litomyšl: oficiální měsíční program města uvádí Upside Down!cz + Baby Secondhand ve 20:00, vstupné 130 Kč a afterparty s DJ Saurusem. Jde o oznámení; odehrání zatím není potvrzeno.
- `00314` – 3. 2. 2018, Barrák Ostrava: již existující event; oficiální archiv Barráku a historie/video Erar Ešus potvrzují uskutečnění a line-up Erar Ešus, Baby Secondhand, Cocaine Party.
- `00324` – 7. 5. 2018, Music Club Modrá Vopice, Praha: klubový květnový program přetištěný Pražským magazínem uvádí Kabaret Punk Rock Tour – Baby Secondhand + UpsideDown.cz ve 20:00. Zpětné potvrzení odehrání zatím chybí.
- Nové eventy `00323` a `00324` jsou `announced`; účast kapel `listed`. Žádný z nich není označen jako odehraný. Aktualizovány index 2018, čítač, profil Baby Secondhand, `_status.json` a tento deník. Počet akcí v seed indexu nyní 324; počet kapel a míst se nemění. Produkční import neproveden.


### Doplňující rešerše roku 2018

Po doplnění eventů `00323` (2. 2. Litomyšl) a `00324` (7. 5. Praha-Modrá Vopice) proběhla další kontrola katalogu Plzeňská hudba, Bandzone, Festivaly.eu a veřejně indexovaných programů klubů. Nebyl nalezen další konkrétní koncert Baby Secondhand v roce 2018. Tento výsledek není důkazem, že kapela jinde nehrála; pouze se nepodařilo dohledat další veřejný záznam. Zatím evidujeme tři termíny v roce 2018: dva oznámené (2. 2. a 7. 5.) a jeden potvrzený jako odehraný (3. 2. Barrák). Další krok: kontrola archivů a post-event důkazů pro roky 2015–2017. Roky 2019–2022 zůstávají vynechány dle pokynu.


### 2. 12. 2026 – Baby Secondhand – další zjištění 2016–2017

- `00325` – 4. 3. 2017, Klub Art Opava: oficiální městský časopis Hláska 03/2017 uvádí ve 20:00 „BABY SECONDHAND + SVZ + LDGC“. Nový event je založen jako `announced`; městský program sám nepotvrzuje odehrání. Zkratka LDGC je ponechána přesně podle zdroje, bez samostatného profilu, protože identita není bezpečně ověřena.
- Archiv Plzeňské hudby, profil Baby Secondhand v sekci „Odehrané koncerty“, potvrzuje 16. 4. 2016 (Baby Secondhand, S.V.Z., The Jokers), 22. 4. 2017 (Baby Secondhand, Nežfaleš, The Jokers) a 28. 10. 2017 (Baby Secondhand, Cheers!, Tragedis). Tyto tři eventy již v seed datech existují jako `occurred`; nové zdroje podporují jejich stav.
- Aktualizován profil Baby Secondhand, index 2017, čítač, `_status.json` a výzkumný deník. Počet akcí v indexech nyní 325; kapely a místa beze změny. Produkční import neproveden.


### 2. 12. 2026 – Baby Secondhand – koncert 20. 10. 2016 v Barráku

- Nově ověřen koncert 20. 10. 2016 ve 20:00 v Barrák Music Clubu, Ostrava: Honest John Plain & The Greenowski’s (UK) + Baby Secondhand.
- Primární zdroj: oficiální historický archiv Barráku (https://www.barrak-club.cz/en/history/2016), který uvádí tento line-up a čas.
- Založen event `00326` se stavem `occurred`; zahraniční účinkující je uveden v popisu akce, bez samostatného profilu. Baby Secondhand je propojena existujícím profilem `00606`, venue Barrák existujícím místem `00098`.
- Aktualizován index eventů 2016, čítač a stav výzkumu. Celkový čítač akcí je nyní 326; produkční import neproveden.
- Další krok: pokračovat ověřováním dalších koncertů 2015–2018 a zpětných potvrzení již oznámených termínů. Roky 2019–2022 vynechat dle covidového pokynu.


### 2. 12. 2026 – Baby Secondhand – kontrola Tattoo Session Silesia 2016

- Znovu prověřeny dvě samostatné stránky pořadatele: archivní článek „Kabaret punk-rock v kostele“ (https://www.tattoo-silesia.com/kabaret-punk-rock-v-kostele/) a jeho archivní zařazení (https://www.tattoo-silesia.com/rubrika/kultura-v-opave/page/15/).
- Oba texty představují Baby Secondhand jako součást hudebního programu ročníku 2016, ale jsou propagační/předakční; nebyl nalezen zpětný report, fotogalerie s potvrzením setu ani jiný nezávislý důkaz skutečného vystoupení.
- Event `00316` zůstává proto `announced`, účast kapely `listed`. Doplněn přímý odkaz na samostatný článek pořadatele a přesnější popis důkazní situace. Žádný nový event ani profil nevznikl.
- Pozor na jinou stránku pořadatele „Kapela Baby Secondhand zpátky na Tattoo Session Silesia“: její text se vztahuje k pozdějšímu ročníku po vydání alba z roku 2020; nesmí se zaměnit s akcí z 8. 10. 2016. Navazující Brno/Ostrava v roce 2020 byly podle dobového článku zrušeny.
- Další krok: pokračovat post-event ověřováním oznámených koncertů 2016–2017 a hledáním dalších koncertů 2015–2018. Roky 2019–2022 se pro novou koncertní rešerši vynechávají podle pokynu.


### 2. 12. 2026 – Baby Secondhand – doplnění druhého zdroje k Barrák 2. 6. 2017

- U již existujícího eventu `00321` (Davová Psychóza + Baby Secondhand + Antisocial Skills, Barrák Ostrava, 2. 6. 2017) doplněna dobová tisková zpráva k turné Davové Psychózy: https://hudba.zoznam.sk/spravy/20-04-2017-davova-psychoza-vyraza-za-fanusikmi-tri-dekady-na-scene-oslavi-velkolepym-turne/.
- Zpráva potvrzuje plánovaný line-up a datum; odehrání nadále potvrzuje oficiální historický archiv Barráku. Event zůstává `occurred`, bez změny účastníků či data.
- Kontrolní rešerše dalších termínů zatím nepřinesla nový nezávislý post-event důkaz pro Sokolík 4. 11. 2016, Buben 3. 3. 2017 ani Klub Art 4. 3. 2017. Tyto akce zůstávají v oznámeném stavu.
- Potvrzeno, že 19. 2. 2016 Klub Art Opava je doložen oficiální Hláskou města včetně času 20:00 a akustického hostování Sidneyho; event `00318` již tento zdroj obsahuje a zůstává `announced` bez důkazu odehrání.
- Další krok: pokračovat hledáním koncertů a zpětných potvrzení pro roky 2015–2018; roky 2019–2022 vynechat dle covidového pokynu.


### 2. 12. 2026 – Baby Secondhand – další kontrola archivů 2015–2018

- Znovu prověřen oficiální profil Baby Secondhand na Bandzone včetně sekce koncertů. Profil uvádí 56 koncertů celkem, ale veřejná stránka neposkytuje jejich úplný seznam; tento počet proto nelze převést na jednotlivé eventy bez dalších zdrojů.
- Potvrzeny již evidované akce: 24. 4. 2015 KD Horní Újezd (obecní zpravodaj); 19. 4. 2015 Joy Run (městská kronika); 16. 4. 2016, 22. 4. 2017 a 28. 10. 2017 (archiv Plzeňské hudby); 3. 2. 2018 Barrák (archiv klubu).
- K termínu 7. 5. 2018 Modrá Vopice byl znovu nalezen pouze dobový měsíční program Pražského magazínu: Baby Secondhand + UpsideDown.cz, Kabaret Punk Rock Tour, 20:00. Nebyl nalezen zpětný report, fotografie ani nezávislý záznam odehrání. Event 00324 proto zůstává announced/listed.
- Nový samostatný koncertní event nebyl nalezen. Žádné existující záznamy nebyly smazány ani změněny na odehrané bez důkazu.
- Zdroje: https://bandzone.cz/babysecondhand?at=gig ; https://www.horniujezd.cz/file.php?nid=11043&oid=4323345 ; https://www.opava-city.cz/files/cz/mesto-urad/o-meste/kroniky/seznam-existujicich-kronik/kronika_2015.pdf ; https://plzenskahudba.cz/kapely.php?detail=6075 ; https://www.barrak-club.cz/en/history/2018 ; https://prazsky-magazin.cz/kultura/program-hudebniho-klubu-modra-vopice-kveten-2018/
- Další krok: pokračovat ověřováním post-event důkazů pro oznámené termíny a dohledáváním koncertů 2015–2018; roky 2019–2022 vynechat dle pokynu.


### 2. 12. 2026 – Baby Secondhand – další kontrola archivů a oznámených termínů

- Opakovaně prověřeny termíny 4. 11. 2016 Sokolík, 3. 3. 2017 Buben, 4. 3. 2017 Klub Art a 7. 5. 2018 Modrá Vopice. Veřejně dohledatelné zdroje nadále dokládají pouze oznámení/plakát či měsíční program; nový nezávislý post-event důkaz nebyl nalezen. Všechny eventy zůstávají announced/listed.
- Archiv Plzeňské hudby znovu potvrzuje tři již evidované odehrané koncerty: 16. 4. 2016, 22. 4. 2017 a 28. 10. 2017 v Divadle pod lampou. Záznam 22. 4. 2017 je současně uveden v archivu místa. Nejde o nové eventy.
- Znovu ověřen program 19. 2. 2016 Klub Art Opava: Hláska města uvádí Baby Secondhand + Upside Down!cz + Sidneyho ze Starých Pušek v akustickém setu; zdroj potvrzuje plánování, nikoli odehrání.
- Zdroje: https://ww.plzenskahudba.cz/kapely.php?detail=6181 ; https://plzenskahudba.cz/mista.php?detail=15 ; https://www.opava-city.cz/files/cz/nabidka-temat/media/hlaska/hlaska_2_2016_final.pdf ; https://www.opava-city.cz/files/cz/nabidka-temat/media/hlaska/2017_03_hlaska.pdf ; https://www.opava-city.cz/files/cz/nabidka-temat/media/hlaska/2017_11_hlaska.pdf ; https://prazsky-magazin.cz/zpravodajstvi-prazske/praha/page/2/
- Nový event ani profil nevznikl; existující záznamy nebyly mazány ani měněny. Počty zůstávají 979 kapel, 201 míst, 326 akcí a 5 turné. Produkční import neproveden.
- Další krok: pokračovat v hledání dosud nedohledaných koncertů Baby Secondhand 2015–2018 a archivních fotografií/reportů k oznámeným termínům. Roky 2019–2022 vynechat dle pokynu.


## 2. 12. 2026 – Baby Secondhand – Kolín, U Vodvárků 21. 10. 2017

- Nový event 00327: „Šraňky ještě nespadly!“, 21. 10. 2017 od 18:00, klub U Vodvárků, Kolín. Bandzone archiv kapely Jednota Kolín uvádí line-up Blikající miminko, Baby Secondhand, Prasákův Gauč a Poison Sweets.
- Zpětná fotoreportáž Svoboda.info z 22. 10. 2017 potvrzuje, že se akce v sobotu 21. 10. konala; výslovně ale uvádí pouze vystoupení Blikajícího miminka a Prasákova Gauče. Proto je event occurred, tyto dvě kapely mají confirmed_performed, Baby Secondhand zůstává pouze listed. Poison Sweets jsou uvedeni pouze v koncertním seznamu a nejsou potvrzeni reportáží; profil zatím nebyl založen.
- Založeny plné profily Blikající miminko 00980 a Prasákův Gauč 00981. Blikající miminko: vznik 1996, přerušení činnosti 2004, obnovení 2005, demo Pokuston (2007), další návrat po pauze doložen v letech 2016–2018. Prasákův Gauč: vznik 2013, alba Kluci z Kolína (2016), Je to romantika... (2018), to snad není pravda.... (2021), Lásky pytel (2025) a tři rané singly z roku 2015.
- Založeno místo U Vodvárků 00202; ověřena adresa Veltrubská 330, 280 02 Kolín a GPS 50.0337, 15.203417.
- Zdroje: https://bandzone.cz/jednotakolin?at=gig&cd=1&gy=2017 ; https://www.svoboda.info/galerie/party/priznivci-punku-si-prisli-na-sve-u-vodvarku/ ; https://www.darkzin.cz/kluby-cesko/u-vodvarku/ ; https://bandzone.cz/blikajicimiminko ; https://www.punk.cz/index.asp?menu=602&record=5123 ; https://bandzone.cz/prasakuvgauc
- Aktualizovány profily Baby Secondhand, Blikající miminko a Prasákův Gauč, event 00327, venue 00202, zdrojový soubor, indexy kapel/míst/eventů 2017 a čítače. Nové počty: 981 kapel, 202 míst, 327 akcí, 5 turné. Produkční import neproveden.
- Otevřený bod: ověřit, zda Baby Secondhand na akci skutečně vystoupili; zpětný článek je nezmiňuje. Dále rozvíjet třetí hranu pouze v rozsahu koncertní historie těchto dvou nově založených kapel.


### 2. 12. 2026 – Třetí hrana přes Blikající miminko: Fesťák na tvrzi 2018

- Z profilu Blikající miminko 00980 nalezen a ověřen další koncertní uzel: Fesťák na tvrzi, 25. 8. 2018, Nebovidská tvrz, Nebovidy.
- Vlastní Bandzone video „Zase znova“ výslovně označuje záznam jako živé vystoupení z Fesťáku na tvrzi 2018, Nebovidská tvrz, Nebovidy, 25. 8. 2018. Jde o přímé potvrzení vystoupení Blikajícího miminka.
- Oficiální web pořadatele uvádí začátek 16:30, konec ve 2:00, čtvrtý ročník a 12 hudebních vystoupení; hlavní hvězdou byla Tichá dohoda. Zpětná fotoreportáž Svoboda.info z 26. 8. 2018 potvrzuje, že festival proběhl.
- Založen event 00328, místo Nebovidská tvrz 00203 a source profil source-blikajici-miminko-festak-na-tvrzi-2018.json. Kompletní line-up nebyl v dostupných zdrojích rekonstruován; evidováno je pouze potvrzené vystoupení Blikajícího miminka.
- Založené místo: Nebovidská tvrz, adresa Nebovidy 31, 280 02 Nebovidy, GPS 49.9916278, 15.2193417.
- Aktualizovány profil Blikající miminko, event index 2018, venue index a čítače. Nové počty: 981 kapel, 203 míst, 328 akcí, 5 turné. Produkční import neproveden.
- Třetí hrana větve nyní vede: Baby Secondhand → event 00327 (U Vodvárků 21. 10. 2017) → Blikající miminko 00980 → event 00328 (Fesťák na tvrzi 25. 8. 2018).


### 2. 12. 2026 – Třetí hrana přes Prasákův Gauč: Lednová žízeň 2018

- Z profilu Prasákův Gauč 00981 nalezena další doložená akce: Lednová žízeň, 20. 1. 2018, U Vodvárků, Kolín.
- Archiv odehraných koncertů The Fialky uvádí line-up Nežfaleš, Jednota Kolín, Blikající miminko a Prasákův Gauč.
- Vlastní Bandzone video Prasákova Gauče „Čekání“ je výslovně označeno jako živé vystoupení z 20. 1. 2018 na Lednové Žízni v pivnici U Vodvárků. Prasákův Gauč má proto status confirmed_performed; ostatní účasti jsou vedeny jako listed podle archivu.
- Založen event 00329, venue U Vodvárků 00202 již existovalo. Přidán source profil source-prasakuv-gauc-lednova-zizen-2018.json; aktualizovány event index 2018, profil Prasákův Gauč 00981 a profil Blikající miminko 00980.
- Čítač akcí nyní 329; počet kapel 981, míst 203, turné 5. Produkční import neproveden.
- Třetí hrana přes Prasákův Gauč: Baby Secondhand → event 00327 → Prasákův Gauč 00981 → event 00329.


### 2. 12. 2026 – Třetí hrana přes Prasákův Gauč – koncerty 2016 a 2017

- Event 00330: Prasákův Gauč, Bar Pod hodinami (bývalý One Way), Kolín, 15. 7. 2016. Zpětná fotoreportáž Svoboda.info z 16. 7. 2016 výslovně potvrzuje koncert a návštěvu redakčního fotografa. Založeno místo 00204; přesná adresa nebyla v reportáži uvedena a nebyla domýšlena.
- Event 00331: TPCA Beat festival 2017, Kmochův ostrov, Kolín, 22. 7. 2017. Zpětná fotoreportáž z 24. 7. 2017 potvrzuje konání festivalu a vítězství Prasákova Gauče v soutěži osmi regionálních kapel. Archiv pořadatele Toyota potvrzuje amfiteátr Kmochova ostrova jako místo konání. Založeno místo 00205; GPS není v použitých zdrojích ověřeno.
- Oba eventy mají stav occurred a účast Prasákova Gauče confirmed_performed. Založeny source soubory a aktualizován profil Prasákův Gauč 00981, indexy eventů 2016/2017, index míst a čítače.
- Počet kapel zůstává 981; míst 205; akcí 331; turné 5. Produkční import neproveden.
- Třetí hrana přes Prasákův Gauč nyní zahrnuje eventy 00329 (Lednová žízeň 2018), 00330 (Bar Pod hodinami 2016) a 00331 (TPCA Beat festival 2017).


### 2. 12. 2026 – Třetí hrana přes Prasákův Gauč – Sbírka pro Aleška 2018

- Event 00332: charitativní akce Sbírka pro Aleška, 18. 8. 2018, Přístav U Dvou Vorvaňů, Veltruby.
- Zpětná fotoreportáž Svoboda.info z 19. 8. 2018 potvrzuje konání akce v sobotu 18. 8. a uvádí večerní koncerty Rehab, Merlin a Prasákův Gauč. Účast Prasákova Gauče je potvrzena; ostatní dvě kapely jsou uvedeny v popisu, bez profilového rozvíjení v této punkové větvi.
- Založeno místo Přístav U Dvou Vorvaňů 00206; přesná adresa a GPS nebyly v použitém zdroji doloženy. Založen event 00332 a zdrojový soubor source-prasakuv-gauc-sbirka-pro-aleska-2018.json. Aktualizovány profil Prasákův Gauč 00981, index míst, index eventů 2018 a čítače.
- Počet kapel 981, míst 206, akcí 332, turné 5. Produkční import neproveden.


### 2. 12. 2026 – Třetí hrana přes Prasákův Gauč – F1-Playland 2016

- Nový event 00333: koncert Prasákova Gauče a Akustického tria, 5. 4. 2016, klub F1-Playland, Kolín.
- Zpětná fotoreportáž Svoboda.info z 6. 4. 2016 výslovně potvrzuje konání koncertu v úterý 5. 4. 2016 a jmenuje obě kapely. Prasákův Gauč je propojen jako confirmed_performed; Akustické trio zůstává uvedeno v popisu bez samostatného profilu.
- Založeno místo F1-Playland 00207; přesná adresa a GPS nejsou v použitém zdroji doloženy.
- Založen event 00333 a source soubor source-prasakuv-gauc-f1-playland-2016.json. Aktualizovány profil Prasákův Gauč 00981, index eventů 2016, index míst a čítače.
- Počet kapel 981, míst 207, akcí 333, turné 5. Produkční import neproveden.
- Třetí hrana přes Prasákův Gauč nyní zahrnuje eventy 00329 (Lednová žízeň 2018), 00330 (Bar Pod hodinami 2016), 00331 (TPCA Beat festival 2017), 00332 (Sbírka pro Aleška 2018) a 00333 (F1-Playland 2016).


### 2. 12. 2026 – Třetí hrana přes Prasákův Gauč – GarageFest 2015

- Nový event 00334: GarageFest Kolín, 13. 6. 2015 od 13:00. Dva nezávislé archivy minulých koncertů na Bandzone (RV4 a Houba) uvádějí stejný festival, datum, místo i Prasákův Gauč v line-upu.
- Festival je veden jako occurred na základě archivních záznamů minulých koncertů; účast Prasákova Gauče zůstává pouze listed, protože nebyl nalezen samostatný zpětný report nebo fotografie jeho konkrétního setu.
- Založeno místo Garagefest – garážová kolonie, Kolín 00208; přesná adresa ročníku 2015 a GPS nebyly ověřeny. Současné umístění v Cihelně nelze bez důkazu zpětně přenést na ročník 2015.
- Založen event 00334 a source soubor source-prasakuv-gauc-garagefest-2015.json. Aktualizovány profil Prasákův Gauč 00981, index eventů 2015, index míst a čítače.
- Počet kapel 981, míst 208, akcí 334, turné 5. Produkční import neproveden.
- Další otevřené body: přesný termín narozeninového prvního vystoupení Prasákova Gauče na podzim 2014; ověřit, zda kapela skutečně vystoupila na GarageFestu 2015.


### 2. 12. 2026 – Třetí hrana přes Prasákův Gauč – Garagefest 2016

- Nový event 00335: Garagefest Kolín, 19. 11. 2016. Archiv proběhlých koncertů RV4 uvádí festival, místo, datum a Prasákův Gauč v line-upu spolu s the Oxx, Blank Out, Kazisvět, KriminalRoman, VPV, Ficken Leben, Komplex Viny a Bermudským Kvá­drem.
- Event je veden jako occurred na základě archivu minulých koncertů; účast Prasákova Gauče zůstává listed, protože nebyl nalezen samostatný zpětný report nebo fotografie jeho konkrétního setu.
- Použito existující místo Garagefest – garážová kolonie, Kolín 00208; přesná adresa a GPS pro ročník 2016 nebyly ověřeny.
- Založen event 00335 a source soubor source-prasakuv-gauc-garagefest-2016.json. Aktualizovány profil Prasákův Gauč 00981, index eventů 2016 a čítač akcí.
- Počet kapel 981, míst 208, akcí 335, turné 5. Produkční import neproveden.


### 2. 12. 2026 – Třetí hrana přes Prasákův Gauč – Na Baště, Veltruby 2016

- Nový event 00336: koncert Prasákova Gauče a Los Utřinos, 27. 8. 2016, restaurace Na Baště, Veltruby.
- Zpětná fotoreportáž Svoboda.info z 28. 8. 2016 výslovně potvrzuje vystoupení obou kapel a místo konání. Prasákův Gauč je confirmed_performed; Los Utřinos jsou uvedeni v popisu bez samostatného profilu v této větvi.
- Založeno místo Restaurace Na Baště 00209; přesná adresa a GPS nebyly doloženy.
- Založen event 00336 a source soubor source-prasakuv-gauc-na-baste-veltruby-2016.json. Aktualizovány profil Prasákův Gauč 00981, index eventů 2016, index míst a čítače.
- Počet kapel 981, míst 209, akcí 336, turné 5. Produkční import neproveden.
- Bandzone profil Prasákova Gauče zároveň potvrzuje, že jeho první vystoupení před lidmi proběhlo na podzim 2014 na narozeninách bubeníka Matěje po boku Blank Out a Kronos Combo; přesné datum ani místo zatím nejsou známy, proto nevzniká samostatný event.
- Další otevřené body: přesný termín narozeninového prvního vystoupení; ověřit účast kapely na GarageFestu 2015 a 2016; pokračovat v koncertní historii 2015–2018.


### 2. 12. 2026 – Třetí hrana přes Prasákův Gauč – Noty na pomoc 2017

- Nový event 00337: benefiční festival Noty na pomoc, 6. 5. 2017, Městský společenský dům v Kolíně.
- Zpětná fotoreportáž Svoboda.info z 7. 5. 2017 potvrzuje uskutečnění festivalu a jmenuje čtyři účinkující: Prasákův Gauč, Insignie, Bach O. R. a Blikající miminko. Prasákův Gauč je confirmed_performed; ostatní kapely jsou uvedeny v popisu bez nových profilů v této větvi.
- Založeno místo Městský společenský dům v Kolíně 00210; adresa Zámecká 109, 280 02 Kolín a GPS 50.0287654, 15.2007854.
- Založen event 00337 a source soubor source-prasakuv-gauc-noty-na-pomoc-2017.json. Aktualizovány profil Prasákův Gauč 00981, index eventů 2017, index míst a čítače.
- Počet kapel 981, míst 210, akcí 337, turné 5. Produkční import neproveden.


### 2. 12. 2026 – Oznámený Mikulášský punkový večírek 2017

- Nový event 00338: Mikulášský punkový večírek, 2. 12. 2017, Bar Pod hodinami, Kolín.
- Dobová zpráva Svoboda.info z 8. 11. 2017 oznamuje plánované vystoupení Blikajícího miminka a Prasákova Gauče; jako hosty uvádí Paragraf 2017 a Družbu. Event je založen jako announced, účasti obou propojených kapel mají status listed.
- Zpětné potvrzení konání akce ani jednotlivých vystoupení nebylo nalezeno. Akce se proto nesmí započítat jako odehraný koncert.
- Použito existující místo Bar Pod hodinami 00204. Aktualizovány profily Prasákův Gauč 00981 a Blikající miminko 00980, index eventů 2017 a source soubor source-prasakuv-gauc-mikulassky-punkovy-vecirek-2017.json.
- Počet kapel 981, míst 210, akcí 338, turné 5. Produkční import neproveden.


## SPS – „30 let jsme v hajzlu“ tour 2022 (2. 12. 2026)

- Zapsáno celé turné jako `00006` se 14 samostatnými zastávkami: `00371` Liberec (7. 10.), `00372` Ostrava (8. 10.), `00373` Plzeň (14. 10.), `00374` Praha (21. 10.), `00375` Aš (22. 10.), `00376` Bratislava (28. 10.), `00370` Brno (29. 10.), `00377` Litoměřice (18. 11.), `00378` České Budějovice (19. 11.), `00379` Klatovy (25. 11.), `00380` Jindřichův Hradec (26. 11.), `00381` Pec pod Sněžkou (3. 12.), `00382` Karlovy Vary (9. 12.) a `00383` Teplice (16. 12.).
- Oficiální web SPS zveřejnil všech 14 plánovaných termínů v říjnovém a listopadovo-prosincovém rozpisu a 15. 12. 2022 potvrdil, že kapela odehrála 14 koncertů. Archiv koncertů SPS uvádí stejné zastávky jako proběhlé; všechny eventy jsou proto `occurred` a SPS má `confirmed_performed`.
- U plzeňské zastávky `00373` je potvrzen také S.N.A.D. `00032`. Zpětná reportáž potvrzuje koncert 14. 10. 2022 v Bílej Medvěd. Darkzin listing uvádí Klub Watt; rozpor je zaznamenán, použito místo potvrzené oficiálním rozpisem a reportáží.
- U teplické zastávky `00383` je zachována změna termínu: oficiální oznámení z 31. 10. uvádělo 10. 12., archiv proběhlých akcí eviduje skutečný termín 16. 12. 2022. Založen je pouze jeden event.
- Nová místa `00236–00241`: Bílej Medvěd, Rock Café, Cihellna, Baronka, KlonDike music club a KNAK. U nových míst nebyly bez spolehlivého zdroje doplňovány adresy ani GPS.
- Přidán source `source_sps_30-let-jsme-v-hajzlu-tour-2022.json`; rozšířen profil SPS `00024`; event `00370` doplněn o `tour_id: 00006`; aktualizovány `_tour.json`, `_index_event_2022.json`, `_index_venue.json` a `_counters.json`.
- Čítače: band 1089, venue 241, event 383, tour 6. Produkční import neproveden.
- Další krok: pokračovat samostatnou koncertní větví SPS; prověřit Ska Punk Night 2022 (2.–3. 9., Pivnice Kufr, Vrchlabí) a další koncertní vazby, neopakovat již zapsané zastávky turné.
