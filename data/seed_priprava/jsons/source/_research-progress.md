# K&F – aktuální stav rekurzivního výzkumu

> **Jediný autoritativní checkpoint.** Při každém pokračování načti tento soubor jako první stavový dokument. `research/artist-network/README.md` je pouze podpůrný archiv.

## Základní údaje

- **Aktualizováno:** 2. 12. 2026
- **Dokončená pracovní jednotka:** Fest Pod Parou 2022 (`00198`) – doplněna úplná páteční Stage A podle oficiálního finálního plakátu, opraveny festivalové dny setů a nově potvrzeny Barbar Punk a Totální nasazení. Aktuální stav po ověření UK Subs a Los Fastidios: 36 confirmed_performed, 1 not_performed, 28 announced z 65 setů.

- **Předchozí jednotka:** I.Z.S. → Kravín Fest 2026 (31. 7.–1. 8. 2026, Chválkov), úplný 22kapelový program.
- **Aktivní větev:** Kompletní ročníkový průchod 2022; nepokračovat do roku 2021, dokud nebude rok 2022 uzavřen podle metodiky. Hloubka maximálně 3 hrany.

- **Druhá větev:** Driák → Punks and skins united vol.11 (event 00021).
- **Hloubka:** maximálně 3 doložené hrany od každé samostatné prioritní kapely; nové prioritní kapely získávají vlastní kořen.
- **Produkční import:** zakázán; produkční data nebyla měněna.

## Aktuální katalog a čítače

| Typ | Počet | Poslední ID |
|---|---:|---:|
| Kapely (položky indexu) | 835 | `00841` |
| Místa | 173 | `00173` |
| Akce | 266 | `00266` |
| Turné | 5 | `00005` |

Autoritativní čítače v `jsons/_counters.json`: `band=841`, `venue=173`, `event=266`, `tour=5`.

Používají se pouze oddělené typové indexy `_index_band.json`, `_index_venue.json`, `_index_event_YYYY.json`; turné zůstávají v jediném `_tour.json`. Společný index se nevytváří.

## Starší dokončená jednotka – Buřinky II → Marcel Club 1998

- Event `00146`: koncert Buřinek II v Marcel Clubu / Hospodě Na hřišti, Ostrava-Třebovice, rok 1998.
- Přesné datum není v oficiální historii uvedeno; `date`, `date_from` a `date_to` zůstávají null.
- Nové historické místo `00100`: Marcel Club / Hospoda Na hřišti. Současná Hospůdka Na hřišti je na adrese Kochova 5539/6, ale její totožnost s provozovnou Marcel Clubu z roku 1998 není potvrzena; historická adresa proto zůstává null.
- Source profil: `source_burinky-ii_marcel-club-1998.json`.
- Produkční import neproveden.

## Předchozí dokončená jednotka – Buřinky II → Festival/Noc mrtvých kapel 2003

- Event `00145`: 4. 7. 2003, Tenisák – areál TJ Sokol Děhylov, Děhylov; Buřinky II, Marxova tchýně, Úspěch, Hazard a Vabank.
- Název se v primárních retrospektivních profilech liší: Buřinky II uvádějí „Festival mrtvých kapel“, Hazard „Noc mrtvých kapel“. Zachováno jako jedna akce.
- PUNKWORLD archiv obsahuje živé záznamy Buřinek II, Marxovy tchýně, Úspěchu a Hazardu s datem a místem 4. 7. 2003. Vabank je potvrzen v line-upu dvěma retrospektivními kapelními profily, samostatný živý záznam nalezen nebyl.
- Nové profily: Úspěch `00511`, Hazard `00512`, Vabank `00513`; nové venue Tenisák – areál TJ Sokol Děhylov `00099`.
- Vabank zůstává s neúplně ověřenou identitou, bez města a žánru; nezaměňovat s jinými kapelami stejného jména.
- Source profil: `source_burinky-ii_festival-mrtvych-2003.json` (7 zdrojů).
- Produkční import neproveden.

## Předchozí dokončená jednotka – koncerty Buřinek II v roce 2025

- Event `00143`: 25. 1. 2025, Barrák Music Club, Ostrava, 19:00; Buřinky II, IQ:60 a Marxova tchýně. Ověřeno oficiálním archivem klubu, historií Buřinek II a archivem IQ:60.
- Event `00144`: 20. 12. 2025, Barrák Music Club, Ostrava, 20:00; Buřinky II a Malignant Tumour. Oficiální program a oznámení potvrzují ohlášení akce, nikoli její uskutečnění.
- Nové profily: IQ:60 `00508`, Marxova tchýně `00509`, Malignant Tumour `00510`; nové venue Barrák Music Club `00098`.
- Profil Buřinky II `00411` opraven a rozšířen; doplněno demo Mrtvot (1990), opraven duplicitní text a doplněny zdroje.
- Source profil: `source_burinky-ii_concert-branch_2025.json`.
- Otevřeno: Festival mrtvých kapel 4. 7. 2003, Marcel Club 1998, koncerty Rockhill/C5/Žalák a potvrzení odehrání akce 20. 12. 2025.
- Produkční import neproveden.

## Předchozí dokončená jednotka

### První průchod diskografiemi devíti kapel z Upside Down!cz Fest

- Znouzectnost: doplněny reedice Odrhovaček (1997) a Obludného Neználka (1999), živé demo Happy X-mas a kompilace; předchůdčí demo Zastávka Mileč (1984) bylo vyňato z diskografie ZNC.
- Upside Down!cz: doplněno digitální re-vydání To je můj punk! (2022).
- Vision Days: opraven rok Na háku na 2006; doplněna video vydání Brněnecfest 5–11 a DVD Živák z Brněnecfestu.
- Proti Směru: tři doložená vydání potvrzena; úplnost katalogu zůstává otevřená.
- Tragedis: doplněn vznik 4. 4. 2008 v Lodhéřově, první vystoupení v létě 2008 a samostatné singly 2015–2021.
- !V.V.Ú.: doplněno debutové album na CD i LP (2023).
- Existence nové doby: potvrzeno šest alb z let 2003–2018.
- Sex Deviants: opraven katalog na demo Nečum (1998) a šest studiových alb; odstraněny chybné položky.
- I.Z.S.: doplněno pět singlů z let 2025–2026 a první koncert 14. 3. 2025; rok vzniku zůstává jako přelom 2024/2025.

### Větev I.Z.S. → Punkáči na sněhu fest V.

- Event `00020`: 14. 3. 2026, Jihlava; line-up I.Z.S., Punk Floid, Vision Days, Houba, Driák a P.U.M.
- Venue `00020`: D-Club Jihlava, Žižkova 1696/15; samostatný klub uvnitř budovy Dělnického domu.
- Nové profily kapel `00018`–`00021`: Punk Floid, Houba, Driák, P.U.M.
- Pořadí a časy setů 18:00–23:00 převzaty z detailu Bandzone; otevření 17:00, akce skončila po půlnoci.
- Source profil: `source_izs_concert_branch_2026.json` (19 záznamů).

### Samostatná větev Driák → Punks and skins united vol.11

- Event `00021`: 24. 1. 2026, Brno; line-up Proti Směru, Driák, Bratislavské Dievčatá a Plesnivý Fazole.
- Venue `00021`: Unleaded Coffee, Hybešova 46, Brno.
- Nové profily kapel `00022`–`00023`: Bratislavské Dievčatá (SK) a Plesnivý Fazole (CZ).
- Bandzone uvádí čas 19:00–23:55, archiv pořadatele na AllEvents 18:00; rozpor je zachován.
- Source profil: `source_driak_punks_skins_2026.json` (12 záznamů).

### Ověření

- Indexy: 23 kapel, 21 míst a 21 akcí; ID jsou jedinečná.
- Obě nové akce odkazují na existující profily všech účinkujících a na existující venue.
- Zdrojové profily jsou uloženy samostatně a entity mají odpovídající `sources[]`.
- Produkční import nebyl proveden.

## Otevřené body

- Proti Směru: dohledat úplnější katalog a ověřit, zda existují další vydání.
- Houba: prověřit nejasnou položku „Různé“ (2018) a úplnost singlů 2025–2026.
- Znouzectnost: ověřit fyzický nosič kompilace „Znouzectnost uvádí své hosty na vlnách rádia Bla Bla Plus“.
- I.Z.S.: přesný rok vzniku není doložen přesněji než přelom 2024/2025.
- Punks and skins united vol.11: začátek 18:00 vs. 19:00; místo je podpořeno archivem pořadatele a oficiálním webem klubu, nikoli detailem Bandzone.
- U dalších akcí I.Z.S. je nutné ověřit kompletní line-up a přesné místo; samotný přehled kapely nestačí k založení eventu.

## Další konkrétní krok
Pokračovat v úplném průchodu ročníkem 2022: projít oficiální koncertní archivy všech prioritních CZ/SK kapel, porovnat je s ročníkovým indexem, rozpracovat každý relevantní event včetně kompletního line-upu a místa, ověřit skutečné odehrání a rozvinout nové prioritní kapely a místa do hloubky nejvýše 3 hran. Rok 2021 nezačínat, dokud nebude 2022 kompletní.

## Pravidla pokračování

1. Před novým zápisem načti tento checkpoint, příslušný typový index, čítače a relevantní profily.
2. Zachovej stávající ID; nové ID přiděluj výhradně podle `_counters.json`.
3. Každou novou kapelu, akci, místo a zdroj ihned zapiš do existující struktury seed a připoj doložené vazby.
4. U každé zastávky turné musí souhlasit ID v `_tour.json` a `tour_id` v event profilu.
5. Nepoužívej společný index, nevytvářej paralelní JSON úložiště a nic neimportuj do produkce.
6. Po každé dokončené pracovní jednotce aktualizuj tento checkpoint s přesným stavem a dalším konkrétním krokem.


## Upřesnění struktury profilů kapel

- Samostatné pole `members` se nepoužívá a nesmí se vytvářet.
- Informace o současných i bývalých členech, nástrojích a obdobích působení patří výhradně do `description.text`.
- Profily kapel `00002–00008` byly převedeny: údaje z původního pole `members` byly začleněny do popisu a pole odstraněno.


## Audit a doplnění diskografií kapel 00002–00008 (2. 12. 2026)

Na výslovný pokyn byl proveden úplný kontrolní průchod diskografiemi všech sedmi profilů. Předchozí seznamy nebyly považovány za úplné. Byly porovnány oficiální diskografie, profily Bandzone/Bandcamp/Apple Music a katalogy vydavatelů či distributorů. Do `discography[]` byly zapsány pouze položky s doloženým rokem a formátem.

| Kapela | ID | Položek po auditu |
|---|---:|---:|
| The Fialky | 00002 | 33 |
| Totální nasazení | 00003 | 44 |
| Nežfaleš | 00004 | 26 |
| Deratizéři | 00005 | 15 |
| Dilemma In Cinema | 00006 | 12 |
| Beautiful Bastards | 00007 | 3 |
| Peshata | 00008 | 7 |

Důležité doplnění:
- The Fialky: doplněny reedice, starší live nahrávky a singly doložené na oficiálním webu; kompilace bez jednoznačného roku nejsou datovány odhadem.
- Totální nasazení: doplněna raná dema 1991–1994, živá nahrávka, další živá/kompilační vydání a doložené LP reedice.
- Nežfaleš: doplněno MC Best of Cecek Years, reedice, singly, demo a raritní/live položky.
- Deratizéři: doplněna alba Myšketýři, Best of, reedice Zbloudilá & V pasti a LP reedice Výběrofka.
- Dilemma In Cinema: doplněna vydání 2014, 2015, 2020, 2021 a samostatné digitální album Dilemma in Cinema I. (2026).
- Beautiful Bastards: Bandzone potvrzuje tři vydání; seznam odpovídá dostupnému katalogu.
- Peshata: sedm položek potvrzuje oficiální web a Bandcamp.

Nový source profil: `jsons/source/source_discography_audit.json` (10 záznamů). Doplňující důkazní vazby jsou v `sources[]` příslušných kapel. Existující source profil kapel byl opraven tak, aby žádný důkaz neodkazoval na zakázané pole `members`; tyto důkazy podporují `description`.

Metodika `install/seed_research/README.md`, část 10.6, nyní výslovně vyžaduje kontrolu kompletní oficiální diskografie, dalších katalogů, reedicí, singlů, dem, live nahrávek a kontrolu úplnosti před uzavřením profilu. Existující diskografie se nesmí považovat za úplnou jen proto, že už obsahuje položky.

Všechny změny zůstávají pouze v `data/seed_priprava/`; produkční import neproběhl.


## Rozšíření hran od PUNKROCK ON THE ROAD – TOUR 2026 (2. 12. 2026)

### Nově založené turné a akce

- Z původních účastníků Deratizéři, Peshata a Dilemma In Cinema byla doložena další samostatná koncertní větev **DERATIZAČNÍ ZOO TOUR 2026**.
- Nové turné má ID `00002` a je uloženo ve stejném `_tour.json`; pět chronologických zastávek tvoří event ID `00013`–`00017`.
- Zastávky: 9. 10. Plzeň – Divadlo pod lampou; 10. 10. Praha – Vagon Music Pub & Club; 17. 10. České Budějovice – mcFABRIKA; 23. 10. Liberec – Bunkr Music Club; 24. 10. Brno – Metro Music Bar.
- Všech pět eventů má `tour_id: "00002"`, tři účinkující (Dilemma In Cinema, Deratizéři, Peshata) a doložené vazby na konkrétní místa. U Plzně a Brna jsou zapsány přesné časy setů; jinde časy zůstávají nevyplněné, protože nebyly ověřeny.
- Samostatně byl založen event **MACHI 50** (ID `00018`) dne 16. 10. 2026 v Kulturním domě Bezno. Line-up: Totální nasazení, Nežfaleš, Deratizéři a Dilemma In Cinema.

### Nová místa

- `00013` Divadlo pod lampou, Plzeň
- `00014` Vagon Music Pub & Club, Praha
- `00015` mcFABRIKA, České Budějovice
- `00016` Bunkr Music Club, Liberec
- `00017` Metro Music Bar, Brno
- `00018` Kulturní dům Bezno

### Zdroje a kontrola

- Nový source profil: `jsons/source/source_tour_edges_2026.json`; obsahuje 17 záznamů událostí a míst s vazbami na eventy, venues, kapely a turné.
- Aktualizovány `_tour.json`, `_index_event_2026.json`, `_index_venue.json`, `_counters.json` a tento checkpoint.
- Hloubka větve Deratizéři → zastávka DERATIZAČNÍ ZOO TOUR → další zastávky stejného turné je nejvýše 3 hrany. Dál se z těchto zastávek nepokračuje bez založení samostatné větve od nové prioritní kapely.
- MACHI 50 je propojeno s již existujícími profily čtyř kapel; jeho další vazby jsou otevřenou větví.
- Kontrola před zápisem: původní eventy 00001–00012, původní venue 00001–00012 a kapely 00001–00008 zachovány; nová ID navazují na čítače. Produkční import neproveden.


## Upside Down!cz Fest no.2 – rozšíření z větve MACHI 50 (2. 12. 2026)

- Ověřena akce 17. 10. 2026 od 12:00 v Music clubu Kotelna, Litomyšl; event ID `00019`, venue ID `00019`.
- Místo: Kpt. Jaroše 1129, 570 01 Litomyšl; GPS podle regionálního turistického katalogu.
- Vstupné: 500 Kč v předprodeji, 580 Kč na místě.
- Městský kalendář a regionální turistický portál uvádějí devět kapel: Znouzectnost, Vision Days, Proti Směru, Tragedis, !V.V.Ú., Nežfaleš, Existence nové doby, Sex Deviants a I.Z.S. Informační centrum Litomyšl a další festivalové přehledy uvádějí také Upside Down!cz; v eventu je proto deset účinkujících a rozdíl zdrojů je zachován.
- Nové profily: 00009 Znouzectnost, 00010 Upside Down!cz, 00011 Vision Days, 00012 Proti Směru, 00013 Tragedis, 00014 !V.V.Ú., 00015 Existence nové doby, 00016 Sex Deviants, 00017 I.Z.S. Nežfaleš je propojena se stávajícím profilem 00004.
- Profily jsou založeny bez pole `members`; dostupné údaje o členech jsou v `description.text`. Diskografie obsahuje ověřené položky, ale některé katalogy vyžadují další audit.
- Nový source profil: `jsons/source/source_upside_down_fest_2026.json` (18 záznamů).
- Aktualizovány typové indexy kapel, míst a akcí, čítače a tento checkpoint. Nové čítače: band 17, venue 19, event 19, tour 2.
- Hloubka větve MACHI 50 → Nežfaleš → Upside Down!cz Fest → další kapely nepřekračuje tři hrany. Nové prioritní kapely mohou být samostatnými výchozími body. Produkční import nebyl proveden.

### Otevřené body
- Provést úplný audit diskografií nových kapel; zejména I.Z.S., Proti Směru, !V.V.Ú. a Existence nové doby potřebují doplnit katalogy.
- U Znouzectnosti ověřit reedice, další živé nahrávky a kompilace.
- U Sex Deviants vyjasnit rozdíl v katalogových letech/počtu alb; Bandzone uvádí jedno demo a šest studiových alb, katalogy uvádějí další položky.
- U Tragedis doplnit rok vzniku a historii sestavy.
- U Proti Směru doplnit úplnou historii z oficiálního historického videa a diskografii.
- Ověřit oficiální zobrazovaný název prostoru (Music Club Kotelna / MC Kotelna).

### Historický další krok (splněn v navazující jednotce)
Pokračovat úplným auditem diskografií a profilů devíti nových prioritních kapel. Poté založit samostatné koncertní výzkumné větve podle limitu tří hran. Následně navázat na doložené koncerty Nežfaleš s Houbou: 3. 10. 2026 Liberec – Bunkr; 6. 11. 2026 Znojmo – Gogo; 7. 11. 2026 Praha – Rock Café. Před zápisem ověřit duplicity v indexech.


## Rekurzivní pokračování – audit diskografií a dvě nové koncertní větve (2. 12. 2026)

### První průchod diskografiemi devíti kapel z Upside Down!cz Fest
- Znouzectnost: doplněny CD reedice Odrhovaček (1997) a Obludného Neználka (1999), živé demo Happy X-mas, kompilace Znouzectnost uvádí své hosty; předchůdčí demo Zastávka Mileč (1984) bylo vyňato z diskografie ZNC, protože předchází vzniku Znouzectnosti.
- Upside Down!cz: doplněno digitální re-vydání To je můj punk! (2022), původní CD z roku 2015 zachováno.
- Vision Days: opraven rok vydání Na háku na 2006 podle oficiálního seznamu CD; doplněna video vydání Brněnecfest 5–11 a DVD Živák z Brněnecfestu; upřesněny formáty live CD a split CD.
- Proti Směru: znovu ověřena tři doložená vydání, další katalog zůstává otevřený.
- Tragedis: doplněn vznik 4. 4. 2008 v Lodhéřově, první vystoupení v létě 2008 a doložené samostatné singly 2015–2021; skladby z alba Periferie nebyly duplicitně zapisovány jako singly.
- !V.V.Ú.: doplněno vydání debutu ve formátu CD i LP (2023).
- Existence nové doby: potvrzeno šest alb 2003–2018.
- Sex Deviants: opraven katalog na demo Nečum (1998) a šest studiových alb; odstraněna chybná položka Punkémon (2020) a nesprávná položka Známý interpret (2014), doplněno eponymní album Sex Deviants (2014).
- I.Z.S.: diskografie rozšířena na pět singlů (2025–2026), vznik ponechán jako přelom 2024/2025 bez falešně přesného roku; první koncert 14. 3. 2025 v klubu OKO v Havlíčkově Brodě.
- Přidán samostatný source profil `source_discography_upside_down_bands_2026.json`; profily mají zdroje přímo v `sources[]`. Jde o první auditní průchod, nikoli definitivní uzavření všech diskografií; otevřené katalogové rozpory a neověřené položky zůstávají výslovně označeny.

### Větev I.Z.S. → Punkáči na sněhu fest V.
- I.Z.S. jako výchozí kapela: doložený koncert 14. 3. 2026 v Jihlavě.
- Event ID `00020`: Punkáči na sněhu fest V., 14. 3. 2026, D-Club Jihlava; line-up I.Z.S., Punk Floid, Vision Days, Houba, Driák a P.U.M. Pořadí a časy setů 18:00–23:00 převzaty z detailu Bandzone; otevření 17:00, akce pokračovala do 02:00.
- Venue ID `00020`: D-Club Jihlava, Žižkova 1696/15; odlišen jako samostatný hudební klub uvnitř budovy Dělnického domu.
- Při kontrole indexu byly zachovány již existující profily F.O.S.GEN. `00514` a Krang `00519`; nové profily proto dostaly ID `00520`–`00524`, aby nevznikly kolize.

Nové profily kapel: 00018 Punk Floid, 00019 Houba, 00020 Driák, 00021 P.U.M. Diskografie a profily doplněny z oficiálních katalogů a profilů kapel.
- Source profil: `source_izs_concert_branch_2026.json` (19 záznamů).

### Samostatná větev Driák → Punks and skins united vol.11
- Event ID `00021`: Punks and skins united vol.11, 24. 1. 2026, Brno; čtyři účinkující: Proti Směru, Driák, Bratislavské Dievčatá a Plesnivý Fazole.
- Venue ID `00021`: Unleaded Coffee, Hybešova 46, Brno. Umístění potvrzuje archiv pořadatele na AllEvents a oficiální web prostoru. Bandzone uvádí 19:00–23:55, AllEvents 18:00; časový rozpor je ponechán otevřený.
- Nové profily: 00022 Bratislavské Dievčatá (SK), 00023 Plesnivý Fazole (CZ), včetně doložené diskografie a zdrojů.
- Source profil: `source_driak_punks_skins_2026.json` (12 záznamů).
- Větev je samostatně počítána od Driáku: Driák → event → další kapely; nepřekračuje hloubku 3.

### Kontrola a čítače
- Aktualizovány typové indexy kapel, míst a akcí, source profily a checkpoint.
- Nové počty: band 23, venue 21, event 21, tour 2.
- Produkční import nebyl proveden.

### Historický návrh dalšího kroku (nahrazen novým checkpointem)
Pokračovat v koncertní větvi I.Z.S. podle potvrzeného přehledu roku 2026: 25. 4. Praha – Čírofest; 23. 5. Sobíňov – Underground festival 3; 11. 7. Sopřeč – Čmoudfest; 1. 8. Chválkov – Kravínfest; 22. 8. Lesní punk; 10. 10. Praha – Distrofest II.; 23. 10. Havlíčkův Brod – Zimní underground festival. U každé akce ověřit úplný line-up, místo, pořadí a časy; před zápisem prověřit duplicity. Alternativní otevřené větve: koncertní archivy Punk Floid, Houba, Driák a P.U.M. Nové kapely z právě založených eventů dále nerozvíjet v původních větvích, pokud by to překročilo tři hrany.


## I.Z.S. → Číro Fest 2026 (2. 12. 2026)

- Ověřen dvoudenní festival **Číro Fest 2026**, 24.–25. 4. 2026, Music Club Modrá Vopice, Praha. I.Z.S. ve svém profilu Bandzone uvádí koncert 25. 4. 2026 a video „Pospolu – live Čírofest 2026“ s datem vzniku 25. 4. 2026; tím je potvrzeno skutečné vystoupení I.Z.S.
- Festivalový přehled České televize a GoOut uvádějí 24 účinkujících: SPS, Punk Floid, Houba, Tragedis, P.U.M., Vision Days, Stará puška, !V.V.Ú., Záviš, Budweis Drunken Bastards, Žádnej stres, Jednota Kolín, Štamgasti, Upside Down, Bez Šance, S.N.A.D., RV4, Švindl, Blank Out, Bermudskéj kvádr, Wosa, Šoulet, I.Z.S. a Husý krk.
- Založen event **00022** (2026-04-24_ciro-fest-2026_praha_00022.json) a venue **00022** (venue_modra-vopice-praha_00022.json). Festival je veden jako dvoudenní; pole date používá počáteční den 24. 4. a rozsah 24.–25. 4. je výslovně uveden v popisu. Rozdělení kapel do dnů, pořadí a časy setů nejsou doložené, proto zůstávají null.
- Modrá Vopice: oficiální web potvrzuje polohu na rohu ulic Spojovací a K Žižkovu a GPS 50°5'57.829\"N, 14°29'37.477\"E. Katalogy GoOut a Festivaly.eu používají odlišné adresní zápisy; seed proto zachovává přesné oficiální určení polohy, nikoli neověřenou uliční adresu.
- Nové profily kapel **00024–00039**: SPS, Stará puška, Záviš, Budweis Drunken Bastards, Žádnej stres, Jednota Kolín, Štamgasti, Bez Šance, S.N.A.D., RV4, Švindl, Blank Out, Bermudskéj Kvádr, Wosa, Šoulet a Husý krk. U části kapel byly doplněny ověřené základní údaje z profilů/stránek; Stará puška, Šoulet a Husý krk zůstávají pouze s doloženou účastí v line-upu a jejich profily vyžadují další doplnění. Diskografie nových profilů zatím nebyla auditována.
- Nový source profil source_cirofest_2026.json obsahuje šest zdrojových záznamů: Bandzone I.Z.S., Česká televize, GoOut, Festivaly.eu, oficiální kontakt Modré Vopice a Městskou část Praha 9.
- Aktualizovány _index_band.json, _index_venue.json, _index_event_2026.json a _counters.json. Aktuální počty: **39 kapel, 22 míst, 22 akcí 2026, 2 turné**.
- Produkční import nebyl proveden. Všechny změny zůstávají v data/seed_priprava/.


## I.Z.S. → Underground Festival Sobíňov 2026 (2. 12. 2026)

- Ověřen třetí ročník **Underground Festival 2026 (vol. 3)**, 23. 5. 2026, Sobíňov. I.Z.S. uvádí akci ve svém koncertním přehledu. Mediální programy RockShock, Metal-Line a CS MUSIC uvádějí deset účinkujících a kompletní časy setů od 13:00 do 01:40; začátek akce je 12:00 a vstupné 350 Kč.
- Line-up: I.Z.S., Michaela Šedivá, Donrvetr, Schrödingerova kočka, The Winter Sounds, 100na100, Ilegality, T-Bone, SešLOST a Aggressive Tyrants. Darkzinův archivní záznam uvádí pouze devět jmen a vynechává The Winter Sounds; pozdější přehledy CS MUSIC, RockShock a Metal-Line uvádějí všech deset. Rozpor je zachován, bez svévolného výběru jedné varianty.
- Založen event **00023** (2026-05-23_underground-festival-sobinov_00023.json) a venue **00023** (venue_letni-parket-sobinov_00023.json). Místo je vedeno jako „Letní parket Sobíňov“ na úrovni event_listing_only; další zdroje používají obecné označení „Přírodní areál“. Přesná adresa ani GPS nejsou doložené, proto zůstávají null.
- Nové profily kapel **00040–00048**: Michaela Šedivá, Donrvetr, Schrödingerova kočka, The Winter Sounds, 100na100, Ilegality (SK), T-Bone, SešLOST a Aggressive Tyrants. U českých a slovenských prioritních kapel bude následně nutné zvážit samostatné kořeny; zahraniční/nejednoznačný profil The Winter Sounds zůstává unclassified. Diskografie nových profilů zatím nebyla auditována.
- Nový source profil source_underground_sobinov_2026.json obsahuje šest zdrojů: RockShock, Metal-Line, CS MUSIC, Darkzin a koncertní archivy Bandzone I.Z.S. a Aggressive Tyrants.
- Aktualizovány typové indexy a čítače. Aktuální počty: **48 kapel, 23 míst, 23 akcí 2026, 2 turné**.
- Skutečné odehrání akce je doloženo jako festivalový termín v archivních katalozích; samostatné post-event potvrzení vystoupení I.Z.S. nebylo nalezeno. Účasti jsou proto evidovány podle zveřejněného programu, nikoli jako individuálně potvrzené odehrání. Produkční import nebyl proveden.

## Doplnění historických důkazních vazeb – Zastávka Mileč a Znouzectnost (2. 12. 2026)

- Opraveno zařazení identity podle potvrzené kontinuity: Zastávka Mileč je přímým předchůdcem Znouzectnosti, tedy předchozí etapou téže kapely. Profily zůstávají samostatné (`id` 00052 a 00009), ale sdílejí `identity_id` 00009. Caine přišel z Kuličkového ložiska; Bowí působil v ZNC později v letech 1988–1989. Znouzectnost hrála také několik písní Zastávky Mileč.
- Důkazy: profily Bigbítu České televize pro obě kapely, přehled „Plzeň a okolí“ a oficiální chronologie Znouzectnosti.
- Do `jsons/source/source_band_profiles.json` byly doplněny čtyři samostatné source záznamy. Každý obsahuje důkazní `links[]` k oběma profilům kapel.
- Oba profily mají vzájemně odpovídající `sources[]` a zpřesněný historický popis. Samostatná `id` zůstala zachována; `identity_id` byl sjednocen na 00009, protože jde o dvě historické etapy jedné kapely.
- Přímá strukturovaná vazba Band–Band není v aktuálním SQL schématu definována. Nebyla přidána žádná pole `successor_band_key`, `predecessor_band_key` ani jiná nepodporovaná pole. Metodika `install/seed_research/README.md` byla opravena, aby odpovídala skutečnému SQL modelu.
- Produkční import nebyl proveden.



## Profily požadovaných kapel a první kontrola vazeb (2. 12. 2026)

- Založeno 13 nových profilů: 00059 Konflikt (SK), 00060 Nekultúra (SK), 00061 P.V.A. (CZ), 00062 Šanov 1 (CZ), 00063 Davová psychóza (SK), 00064 nabosoposkle (SK), 00065 Ztráta Času (CZ), 00066 Vráťa Hošek (CZ, sólový interpret), 00067 Apple Juice (CZ), 00068 Takhle Vole (CZ), 00069 Rozruch! (CZ), 00070 Emergency Brake (CZ) a 00071 Lepší Stavy (CZ).
- Existující profil Sex Deviants (00016) byl ověřen a nebyl duplikován. Jeho diskografie již byla v předchozí jednotce auditována.
- Doložené mezikapelní vazby: Konflikt ↔ Totální nasazení (společné 20. výročné turné 2010); Davová psychóza ↔ Zeměžluč (split EP 2001). Číro Fest 2025 spojuje v jednom line-upu Vráťu Hoška, Apple Juice, Lepší Stavy, Takhle Vole a Emergency Brake; oba festivalové přehledy jsou uloženy jako zdroje příslušných profilů.
- Další dohledané koncertní propojení: Rozruch! + Total Chaos + Nerva, Kabinet MÚZ, 24. 5. 2024. Samostatný event zatím nebyl vytvořen; nejprve je nutné ověřit, zda jeho účastníci spadají do aktuálního seed rozsahu a doplnit chybějící profil Nerva.
- Rozlišení identit: Ztráta Času z Chomutova (punk-ska) není totožná s pražskou metalovou formací Ztráta času. Vráťa Hošek je veden odděleně od doprovodné kapely Vadnej Hrošík. Lepší Stavy mají v roce 2021 doložený přechod k názvu Stav ztráty; samostatný profil této pozdější etapy zůstává otevřený.
- Otevřené: úplná diskografie Nekultúry, P.V.A. po návrate v roce 2014, nabosoposkle a Takhle Vole; dohledat kompletní koncertní archivy nových prioritních kapel; doplnit samostatné profily Vadnej Hrošík, Stav ztráty a Nerva, pokud budou potvrzeny v rámci rozsahu.
- Aktuální index kapel obsahuje 71 položek. Opraven také rozpor, kdy _index_band.json již obsahoval ID 00049–00058, ale _counters.json zůstával na 48; čítač band je nyní 71. Venue 23, event 23, tour 2.
- Produkční import nebyl proveden; všechny změny zůstávají v data/seed_priprava/.

## Další konkrétní krok

Pokračovat přes vazbu Davová psychóza ↔ Zeměžluč: dohledat konkrétní akce a festivaly, kde obě kapely vystoupily, a rozpracovat koncertní historii Davové psychózy do maximální hloubky 3 hran. Následně dokončit úplný line-up Číro Festu 2025 a založit event až po doplnění všech chybějících profilů a kontrole indexu 2025.


## I.Z.S. → Čmoudfest X. (2. 12. 2026)

- Ověřen event **Čmoudfest X.**, 11. 7. 2026 od 12:00, Areál pohostinství Sopřeč, Sopřeč 72, 533 16, vstupné 500 Kč; oficiální obecní web uvádí pořadatele Patrika Valoucha.
- Oficiální plakát obce potvrzuje devět účinkujících: Punk Floid (00018), !V.V.Ú. (00014), Houba (00019), E!E (00074), Nežfaleš (00004), Žádnej stres (00028), V.P.R. (00072), Bez Šance (00031) a I.Z.S. (00017). CS MUSIC uvádí jen sedm jmen a vynechává !V.V.Ú. a I.Z.S.; jako primární zdroj byl použit plakát. Některé agregátory uváděly VHS, ale ta na oficiálním plakátu není.
- U VHS byla navíc ověřena zásadní chronologická okolnost: zpěvák Adam Vitásek zemřel 28. 4. 2026 a kapela 29. 4. 2026 oznámila ukončení činnosti. Proto VHS není zapsána jako účinkující Čmoudfestu a případné předběžné listingy jsou označeny jako neaktuální/nepotvrzené.
- Založeny nové profily V.P.R. (00072), VHS (00073) a E!E (00074); V.P.R. je propojena zdrojově s Volantem přes sdílené kytaristy, bez slučování identit. Doplněna ověřená diskografie VHS a E!E, u E!E zůstává další katalogový audit otevřený.
- Založen event 00024 a venue 00024. Venue je veden jako venkovní letní parket v areálu pohostinství; GPS převzata z katalogu místa a popsána jako lokalizace areálu, nikoli přesné zaměření pódia.
- Zdroje v `source_izs_cmoudfest_2026.json` (8 záznamů). Programové účasti jsou vedeny podle oficiálního plakátu; samostatný post-event report potvrzující skutečné odehrání všech setů nebyl nalezen. Časy jednotlivých vystoupení zůstávají null.
- Hloubka větve I.Z.S. → Čmoudfest → další kapely = 2 hrany. Nové prioritní kapely V.P.R., E!E a VHS mohou být samostatnými kořeny, ale jejich koncertní historie se rozvíjí v oddělených větvích. Produkční import neproveden.


## I.Z.S. → Kravín Fest 2026 – 10. ročník (2. 12. 2026)

- Ověřen dvoudenní festival **Kravín Fest 2026**, 31. 7.–1. 8. 2026, areál Kravín Fest na okraji Chválkova u Kamenice nad Lipou. Oficiální pořadatel uvádí areál zemědělského objektu; sekundární eventový přehled uvádí adresu Chválkov 41, 394 93 Mnich. GPS není doložena.
- Oficiální program pořadatele potvrzuje 22 účinkujících a přesné časy: pátek Born2Drill, J.Z.L.F., Bratislavské Dievčatá, E!E, The Fialky, The Cloverhearts, Zeměžluč, Jet8 a 111. Pivní Peruť; sobota Psychohlína, Nízká Úroveň, Punk Floid, Nežfaleš, Volant, Driák, Tragedis, !V.V.Ú., Vision Days, Rumkicks, Total Chaos, The Mistakes a I.Z.S. Závěrečný set I.Z.S. je na oficiální stránce uveden v sobotním programu 00:45–01:45; čas po půlnoci je převzat bez vlastní korekce data.
- Starší předběžná verze uváděla Totální nasazení; organizátoři 3. 6. 2026 oznámili jeho odpadnutí a náhradu !V.V.Ú. Aktuální oficiální program obsahuje !V.V.Ú. a Totální nasazení neuvádí.
- Založeno 11 nových profilů: Born2Drill (00075), Jablko znetvořené lidským faktorem/J.Z.L.F. (00076), Jet8 (00077), 111. Pivní peruť (00078), Psychohlína (00079), Nízká Úroveň (00080), The Cloverhearts (00081), Rumkicks (00082), Total Chaos (00083), The Mistakes (00084) a historický Funus Band (00085). Funus Band a JZLF mají samostatná ID, ale sdílejí identity_id 00076 podle doložené kontinuity. Born2Drill a 111. Pivní peruť jsou propojeny přes baskytaristu Honzu Šinákla; Jet8, Nízká Úroveň a Born2Drill jsou české prioritní kapely, další koncertní historie se rozvíjí pouze jako samostatné kořeny.
- Event 00025 a venue 00025 jsou zapsány. Event obsahuje všech 22 kapel, pořadí a časy setů; u festivalu je zachován dvoudenní rozsah v description.period. Zdrojový profil `source_izs_kravin_fest_2026.json` obsahuje 8 záznamů a důkazní vazby na všech 22 účinkujících, event a venue.
- Hloubka větve I.Z.S. → Kravín Fest → J.Z.L.F. → Funus Band = 3 hrany. Z dalších kapel v line-upu se nepokračuje v rámci stejné větve; nové prioritní kapely mají vlastní kořeny. Produkční import neproveden.


## Funkce šroubu (2. 12. 2026)

- Založen profil 00086 Funkce šroubu. Ověřeno: Blatná, vznik 1997, hardcore punk/punk rock, první koncert 19. 9. 1997 ve staré škole v Buzicích, původní název Incident a přejmenování na jaře 1998.
- Doplněna diskografie včetně dema Dobrý den (1999), alb 2003/2005/2009/2017 a reedice 2023. Zdroje: CS MUSIC, Bandzone, Punk Dalik, Fobiazine, Darkzin a Supraphonline.
- Otevřené vazby: Kašel (kytarista Bafalo a společný první koncert), Fléglův Syndrom (společný první koncert), Kroužek kolečko (Ymrich/Strachy). Historický název Incident vyžaduje ověření veřejného vystupování před založením samostatného profilu.
- Další koncertní historie zůstává otevřená; Darkzin eviduje více koncertních kandidátů 2023–2027, které je nutné jednotlivě ověřit včetně celého line-upu a venue. Produkční import neproveden.


## Funkce šroubu – koncertní propojení 14. 2. 2026 (2. 12. 2026)

- Zapsána ověřená akce Funkce šroubu + Galanti, 14. 2. 2026, 19:00–22:00, Klub 007 Strahov, vstupné 300 Kč. Bandzone uvádí kompletní line-up dvou kapel; oficiální web klubu potvrzuje adresu Chaloupeckého 1903/6, Praha 6.
- Nový profil Galanti: band-galanti-cz, ID 00087; Praha, shoegaze-violence. Rok vzniku a sestava zůstávají nevyplněné, protože nebyly ověřeny.
- Nové místo: venue-klub-007-strahov-cz, ID 00026. Nová akce: event-funkce-sroubu-galanti-2026-02-14, ID 00026.
- Aktualizovány typové indexy a čítače: kapely 87, místa 26, akce 2026 26, turné 2. Produkční import neproveden.
- Další konkrétní krok: zpracovat 10. 4. 2026 Loud Undrground v Hospůdce U Datla (Funkce šroubu, KAKKTUS, Commodore 64) a 16. 5. 2026 Eger Fest v Bohušovicích nad Ohří; následně navázat přes další účinkující do hloubky 3.


## Funkce šroubu – Loud Undrground, Blatná (2. 12. 2026)

- Zapsána akce Loud Undrground, 10. 4. 2026, Hospoda U Datla, Nádražní 633, Blatná; začátek 20:50. Kompletní line-up: Funkce šroubu, KAKKTUS a Commodore 64.
- Nové profily KAKKTUS (00088, Šternberk, punk-rock'n'roll) a Commodore 64 (00089, Strakonice, hardcore punk, vznik 2013); nové místo Hospoda U Datla (00027); event 00027.
- Typové indexy a čítače aktualizovány: 89 kapel, 27 míst, 27 akcí 2026, 2 turné. Žádný produkční import.
- Další krok: Eger Fest 16. 5. 2026 v Bohušovicích nad Ohří, potom God Save the Chaos 13. 6. 2026 ve Střelských Hošticích.


## I.Z.S. → Lesní Punk 2026 (2. 12. 2026; oprava ID)

- Ověřen event **Lesní Punk 2026**, 22.–23. 8. 2026, Pecova usedlost, Vrbětice 17; vstupné 350 Kč. Bandzone uvádí kompletní devítičlenný line-up: The Rawers Garage Raw, Barkas, I.Z.S., Nechápadla, Vigor, PPB – Prášek proti Blbosti, P.L.H., Sicherhatesystem a Cyrax (IT). Časy setů nejsou zveřejněny.
- Oficiální archiv pořadatele potvrzuje DIY charakter, tradici od roku 2007, místo na Pecově usedlosti u Dřeveše a adresu Vrbětice 17 včetně GPS. GPS je vedena jako poloha areálu, nikoli přesné zaměření pódia.
- Založeno osm nových profilů: The Rawers (00090), Barkas (00091), Nechápadla (00092), Vigor (00093), PPB – Prášek proti Blbosti (00094), P.L.H. (00095), Sicherhatesystem (00096) a Cyrax (00097). I.Z.S. zůstává 00017. Vigor je unclassified a identita s historickou skupinou Aleše Bajgera není potvrzena; Cyrax je italský progresivní metal a je veden pouze jako zahraniční účinkující.
- Při kontrole byla nalezena kolize: první zápis použil ID 00086–00093, která byla částečně obsazena Funkcí šroubu, Galanti, KAKKTUS a Commodore 64. Kolize byla opravena: osm profilů Lesního Punku má nyní ID 00090–00097; původní duplicitní soubory byly odstraněny. Event byl přečíslován na 00028 a venue Pecova usedlost na 00028; event nyní odkazuje na správné profily kapel i správné místo. Typové indexy a čítače jsou synchronizovány.
- Aktuální čítače: 97 kapel, 28 míst, 28 akcí 2026, 2 turné. Zdrojový profil `source_izs_lesni_punk_2026.json` obsahuje event, místo, historii festivalu a identifikační důkazy. Produkční import neproveden.
- Hloubka větve I.Z.S. → Lesní Punk → jednotlivé účinkující = 2 hrany; další rozvoj se vede přes samostatné prioritní kapely, bez automatického přidávání dalších koncertů zahraničního Cyrax.
- Další konkrétní krok: ověřit I.Z.S. → Distrofest II. (10. 10. 2026, Praha) a úplný program i přesné místo; před zápisem prověřit, zda existuje event pod jiným názvem.


## I.Z.S. → Nechápadla fest 2026 – třetí hrana (2. 12. 2026)

- V rámci třetí hrany od I.Z.S. byla rozpracována kapela Nechápadla z line-upu Lesního Punku 2026 a její vlastní festival **Nechápadla fest 2026**, 11.–12. 4. 2026, Sokolovna Chotěboř. Bandzone potvrzuje deset účinkujících, místo a vstupné 500 Kč v předprodeji / 600 Kč na místě.
- Line-up: Psychohlína (00079), Banda (00098), Fousatej Had (00103), Agtergat (00099), Kanárci (00100), Pivo Zdarma! (00101), Hellraisers (acoustic covers) HK (00104), Bermudskej Kvádr (00036), Pozor Mamut (00102) a Nechápadla (00092). U třetího jména je zachován rozpor „Fousatej Had“ v seznamu vs. „Fousatej Hat“ v popisu.
- Nové profily: Banda 00098, Agtergat 00099, Kanárci 00100, Pivo Zdarma! 00101, Pozor Mamut 00102, Fousatej Had 00103 a Hellraisers (acoustic covers) HK 00104. U posledních dvou bez vlastního profilu zůstává klasifikace unclassified a informace minimální.
- Nové místo Sokolovna Chotěboř 00029 a event Nechápadla fest 2026 00029. Zdrojový profil `source_nechapadla_fest_2026.json` obsahuje doložení akce, místa a všech deseti účastníků.
- Aktualizované čítače: 104 kapel, 29 míst, 29 akcí 2026, 2 turné. Hloubka I.Z.S. → Lesní Punk → Nechápadla → Nechápadla fest = 3 hrany. Produkční import neproveden.
- Další konkrétní krok: ověřit Distrofest II (10. 10. 2026, Praha) z koncertního archivu I.Z.S.; dohledat samostatný eventový zdroj, celý line-up a přesné místo. Pokud nebude doložen kompletní program, ponechat pouze výzkumný kandidát.


## Stará Puška (sólový projekt Petra „Sydneyho“ Matěje) – koncertní vazby 2026 (2. 12. 2026)

- Existující profil **Stará puška 00025** byl rozšířen; nový profil nebyl zakládán. Výzkum rozlišuje sólový projekt Stará Puška od skupiny Staré pušky 00049. Český rozhlas popisuje sólovou podobu jako komornější podobu skupiny; obě identity zůstávají oddělené a koncertní vazby se nepřenášejí automaticky.
- Založeny tři doložené akce a místa:
  - **GOD SAVE THE CHAOS fest volume 12**, 13.–14. 6. 2026, U potoka za kempem, Střelské Hoštice, 450 Kč; event 00030, venue 00030. Bandzone uvádí 10 účinkujících; aftermovie potvrzuje odehrání. Stará Puška má set 21:00 podle programu Darkzin. Propojeny také Funkce šroubu 00086, PPB 00094 a nové profily Modrý Pondělí 00105, Do řady! 00106, TOSH! 00107, Crow to Crow 00108, Krwawý Koleno 00109, Garage Rattlesnakes 00110 a zahraniční účastník Death in Your Yard (IL) 00111. U názvu Modrý Pondělí vs. Pondělníci je ponechán rozpor; čas 19:00 proto není přiřazen profilu Modrý Pondělí.
  - **Střepy a střípky – Akustický Žižkov podruhé**, 13. 11. 2026, Hospůdka Nad Viktorkou, Praha; event 00032, venue 00032. Doložen sólový akustický program Sydneyho. Čas je nejednotný (19:00 vs. 20:00), proto zůstává null.
  - **Punk Rock Xmas vol. 19**, 12. 12. 2026, Futurum Music Bar, Praha; event 00031, venue 00031. Oficiální klubový program uvádí set Staré Pušky 20:00–21:00, The Fialky 21:20–22:20, Nežfaleš 22:40–23:40 a Štamgasti 18:50–19:40; dveře 18:00. Vstupné 550 Kč je doloženo sekundárním archivem.
- Aktualizovány profily Stará Puška 00025, Staré pušky 00049 (pouze vztah přes Sydneyho, nikoli sloučení), Funkce šroubu 00086, PPB 00094, The Fialky 00002, Nežfaleš 00004 a Štamgasti 00030. Zdroje jsou centralizovány v `source_stara_puska_2026.json`.
- Čítače a indexy po zápisu: **111 kapel, 32 míst, 32 akcí 2026, 2 turné**. Všechny eventové vazby na profily a místa byly ověřeny proti typovým indexům. Produkční import neproveden.
- Další konkrétní krok: pokračovat podle hlavní fronty I.Z.S. → Distrofest II (10. 10. 2026, Praha); u Staré Pušky následně dohledat další sólové koncerty pouze s potvrzením, že jde o Sydneyho sólový projekt, nikoli o kapelu Staré pušky.


## Staré pušky (skupina) → vlastní festival a navazující koncertní síť (2. 12. 2026)

- Rozpracována výhradně skupina **Staré pušky 00049**; sólový projekt **Stará Puška 00025** zůstává samostatnou identitou. Oficiální profil skupiny potvrzuje, že jako celek vystoupila v roce 2026 pouze na vlastním festivalu v Hlučíně 10. 7.
- Doloženy personální a historické vazby na **Degradaci**, **Proti směru** a **Naarden**: Sydney odešel z Degradace; Bart pochází z Proti směru; oficiální historie uvádí, že bubeníka Standu Sydney znal z dřívějšího hostování v Degradaci. Bandzone a Mighty Sounds uvádějí také Naarden jako součást hudebních kořenů.
- Zapsán event **Staré pušky festival 2026 (vol. 3)**, 10.–11. 7. 2026, Hlučínská štěrkovna, event **00033**, venue **00033**. Line-up propojuje Staré pušky s The Fialky 00002, !V.V.Ú. 00014, Houbou 00019, Driákem 00020, Volantem 00058, Bratislavskými Dievčatami 00022, Švindlem 00034, Jednotou Kolín 00029 a sólovým projektem Stará Puška 00025; nové profily Springless 00112, Dafy and the Rafters 00113, Prinz von Sternberg 00114, Jiří Drtil 00115 a Jarek Murin 00116.
- Programové zdroje se rozcházejí: předběžný Darkzin a městský přehled uvádějí Dafy and the Rafters a Jirku Drtila; následný archiv The Fialky uvádí varianty „The Rafters“, „Pavel Kejba Matěj“, „Hally Band“ a „Sirytil“. Tyto názvy nebyly bez důkazu sloučeny. The Fialky potvrzují set 11. 7. ve 22:20, Volant potvrzuje set 10. 7. ve 20:30.
- Hloubka 3: **Staré pušky → Staré pušky festival 2026 → Dafy and the Rafters → Springless + Louty + Dafy and the Rafters**, 30. 10. 2026, Klub 007 Strahov. Založen event **00034**, využito existující venue **00026**; doplněny profily Springless 00112, Dafy and the Rafters 00113 a Louty 00117.
- Nový source profil `source_stare_pusky_network_2026.json` obsahuje městské a festivalové zdroje, archiv The Fialky, koncertní archiv Volantu a detail navazujícího koncertu na 007.
- Aktuální čítače po zápisu: **119 kapel, 33 míst, 34 akcí 2026, 2 turné**. Indexy a všechna použitá ID byla ověřena. Produkční import neproveden.
- Další krok: návrat k hlavní frontě **I.Z.S. → Distrofest II (10. 10. 2026, Praha)**; u Starých pušek zůstávají otevřené další historické koncerty před rokem 2026 a ověření rozdílných festivalových line-upů.


### Doplnění původu Starých pušek – Degradace, Proti směru a Naarden (2. 12. 2026)

- Doplněny nové profily **Naarden 00118** (historická alternativně punková kapela z Jeseníku) a **Degradace 00119** (Ostrava, vznik 1999; pod tímto názvem od 2001). Naarden je doložen dobovým koncertním plakátem z roku 2006; personální vazba na členy Starých pušek zůstává nepotvrzená.
- Zpřesněny vazby: Petr „Sydney“ Matěj působil v Degradaci do roku 2010 a po odchodu založil Staré pušky; Martin „Bart“ Hájek byl zakládajícím členem Proti směru a později působil ve Starých puškách. Starší rozhovor Degradace potvrzuje také hostování bubeníka Standy z Jeseníku; jeho totožnost s členem Naardenu není doložena.
- Do `source_stare_pusky_network_2026.json` přidán samostatný source záznam pro historické kořeny. Profil Proti směru 00012 a Staré pušky 00049 mají vzájemně odpovídající důkazní odkazy. Kapely zůstávají samostatnými identitami.
- Nový počet kapel: **119**; místa 33, akce 2026 34, turné 2. Produkční import neproveden.


## Punk Island – obnovený festival, ročníky 2026 (2. 12. 2026)

- Rozlišena původní festivalová řada Punk Island v Dobrohošti a obnovená klubová podoba **Cestujúci Punk Island Fest**. Návrat po 17 letech byl oznámen pro 19. 12. 2025 (MMC Bratislava) a 24. 1. 2026 (Collosseum Košice); obnovení souvisí s 35. výročím kapely Konflikt a pořadatelskou historií frontmana Jury.
- Založeny a zapsány dvě akce roku 2026: **00035 Cestujúci Punk Island Fe(a)st – Košice**, 24. 1. 2026, venue 00034; **00036 Cestujúci Punk Island vol. 2 – Bratislava**, 18. 12. 2026, venue 00035. Košický program: Hrubý Domáci Produkt, Punkreas, Auróra, Konflikt. Bratislavský program: The Trousers, P.U.M, Hrubý Domáci Produkt, Punkreas, Konflikt, !V.V.Ú., Lecsa-Punk; uloženy publikované časy setů.
- Nové kompletní profily: Hrubý Domáci Produkt **00120** (SK, prioritní), Punkreas **00121** (SK, prioritní), Auróra **00122** (HU, zahraniční účinkující), The Trousers **00123** (HU, garage/hard rock, unclassified), Lecsa-Punk **00124** (HU, zahraniční hardcore-punkový účinkující). Existující profily Konflikt 00059, P.U.M 00021 a !V.V.Ú. 00014 byly doplněny o festivalové vazby.
- Nová místa: Collosseum Club Košice **00034** a Randal Club Bratislava **00035**. Zdrojový soubor `source_punk_island_2026.json` obsahuje ticketingové, pořadatelské a venue zdroje.
- Předběžné obecné oznámení zmiňuje také Načo Názov, ZakázanÝovoce, Zputnik a Fishing Strip, ale jejich rozdělení mezi Bratislavu 2025 a Košice 2026 nebylo v košickém konkrétním programu potvrzeno. Nepřipojovat je automaticky k eventu 00035; prověřit samostatně při zápisu ročníku 2025.
- Původní festivalové ročníky: doložený vol. 3 (16.–17. 7. 2004), vol. 4 (22.–23. 7. 2005), vol. 5 (21.–22. 7. 2006), vol. 6 (20.–21. 7. 2007) a poslední ročník 18.–19. 7. 2008. Rok 2003 je evidován v timeline setlist.fm jako starší edice, ale zatím chybí dostatečně ověřený kompletní program. Následující výzkumná dávka: 2025 Bratislava + historické ročníky 2003–2008, vždy s úplným line-upem a profily kapel.
- Čítače po zápisu: **131 kapel, 36 míst, 37 akcí 2026, 2 turné**. Opraven dřívější nesoulad čítače kapel 117 proti 119 položkám indexu. Produkční import neproveden.


### Doplnění třetí zastávky Punk Island 2026 – Banská Bystrica (2. 12. 2026)

- Po ověření kompletního programu byla doplněna třetí klubová zastávka obnoveného festivalu: **Cestujúci Punk Island Stred – Banská Bystrica**, 14. 3. 2026, event **00037**, venue **Urban Spot 00036**. TicketLIVE uvádí otevření 17:30 a sety Veľkosklad 18:00, Hrubý Domáci Produkt 19:00, Hasiaci Prístroj 20:10, N.V.Ú. 21:20, Konflikt 22:30, The Trousers 00:00 a Punkreas 01:10; Hapsy uvádí konec 02:00.
- Nové profily: **Veľkosklad 00125**, **Hasiaci Prístroj 00126**, **N.V.Ú. 00127**. N.V.Ú. je odlišná kapela od !V.V.Ú. 00014; zdroje dokládají odchod Štěpána Málka z N.V.Ú. a vznik !V.V.Ú. v roce 2019.
- Rozšířeny vazby profilů Veľkosklad, Hrubý Domáci Produkt, Hasiaci Prístroj, N.V.Ú., Konflikt, The Trousers a Punkreas. Zdrojové záznamy doplněny do `source_punk_island_2026.json`.
- Nové čítače: **127 kapel, 36 míst, 37 akcí 2026, 2 turné**.


### První obnovená zastávka Punk Island – Bratislava 2025 (2. 12. 2026)

- Zapsán event **00038 Cestujúci Punk Island F(w)est – Bratislava**, 19. 12. 2025, MMC (existující venue 00005). TicketLIVE potvrzuje program: Zputnik 18:00, Hrubý Domáci Produkt 18:50, zakázanÝovoce 19:45, Auróra 20:45, Konflikt 22:00, Načo Názov 23:25, Fishing Strip 00:25.
- Nové profily: Zputnik **00128**, zakázanÝovoce **00129**, Načo Názov **00130**, Fishing Strip **00131**. Profily jsou doplněny o biografie, dostupnou diskografii a koncertní vazbu na event 00038. Stávající profily HDP 00120, Auróra 00122 a Konflikt 00059 mají také doplněnou vazbu.
- Vytvořen ročníkový index `jsons/_index_event_2025.json` a zdrojový profil `source_punk_island_2025.json`.
- Aktuální čítače: **253 kapel, 37 míst, 45 akcí celkem (37 akcí 2026 + 1 akce 2025), 2 turné**.


## Původní Punk Island – ročník 2008 (2. 12. 2026)

- Zapsán historický event **Punk Island vol. 7 (2008)**, 18.–19. 7. 2008, Dobrohošť, event **00039**, venue **00037**. Archiv Punkgen uvádí vstupné 500 / 590 SKK a line-up **38 kapel**; všechny položky jsou propojeny s profily.
- Nově vytvořeno 28 profilů **00132–00159**: Polemic, HT, HétköznaPICSAlódások, DPH, Odpad, Sitňan, Ska-Pécs, Tri Groše, Devil Street 13, Gauneři, Barackca, Clockwork Rebels, Psycho Killers, Fegyelmező Részleg, Werglův Pjos, BSC, Grobiani, Zotrwačnosť, Cenzúra, Vyčůrat a spát, Last Voice, Street Spirit, Prípad pre Samantu, Antivirus, Škandál, Editor, 17 a Anti-Nowhere League. Existující profily účinkujících byly doplněny o historickou koncertní vazbu.
- Zahraniční kapely jsou vedeny jen v minimálním rozsahu podle pravidla pro zahraniční účastníky. U méně dohledatelných názvů BSC a Clockwork Rebels zůstávají město a další biografické údaje neověřené; nedošlo k automatickému slučování jmen.
- Zdrojový soubor `source_punk_island_2008.json`; ročníkový index `jsons/_index_event_2008.json`. Čítače: **159 kapel, 37 míst, 39 akcí celkem**.
- Další ročník k rekonstrukci: Punk Island vol. 6 (20.–21. 7. 2007), poté vol. 5 (2006), vol. 4 (2005), vol. 3 (2004) a starší ročníky 2003. Zároveň je nutné dohledat program 2008 u názvů BSC a Clockwork Rebels.


## Původní Punk Island – vol. 6 (2007)

- Zapsán event **Punk Island vol. 6**, 20.–21. 7. 2007, Dobrohošť, event **00040**, venue **00037**. Ticketportal potvrzuje šestý ročník a ceny 500 SKK předprodej / 590 SKK na místě / 350 SKK sobotní vstup. Dobový program Punk Portálu uvádí 38 kapel a přesné časy setů obou dnů.
- Nové profily **00160–00184**: Trvalí Následky, Na pointu zabudnuté, Szakadék, No a Čo, Brambilla, Falošní Obvinení, The Kľemones, Noman's Band, Extip (v programu Ex-Tip), Titosbojs, Začiatok Konca, Speichelbroiss, Sham 69, Náhodný Wiskit, Fatal Error, Parasite, PDP, Hospital Bukra, Schlepphoden, Drek u Pest, Lay Out The Traps, Przeciw, Benjaming Band, Menace a Prosectura. Profily existujících účinkujících byly doplněny o historickou vazbu.
- Zdroje: `source_punk_island_2007.json`; ročníkový index `jsons/_index_event_2007.json`. Čítače: **184 kapel, 37 míst, 40 akcí celkem**.
- Další ročník k rekonstrukci: Punk Island vol. 5 (21.–22. 7. 2006), následně vol. 4 (2005), vol. 3 (2004) a ročník 2003.


## Původní Punk Island – vol. 5 (2006)

- Zapsán event **Punk Island vol. 5**, 21.–22. 7. 2006, Dobrohošť, event **00041**, venue **00037**. Dobový maďarský program potvrzuje pátý ročník, fotbalové hřiště Doborgaz, ceny 500 SKK předprodej / 590 SKK na místě / 350 SKK sobota a hlavní zahraniční účinkující. Punkgen uvádí kompletní line-up **36 kapel** ve dvou dnech.
- Nové profily **00185–00206**: Zóna A, Awariat Nato, The Eccos, Red Insect, Yellow Spots, Digitus in Recto, Lord Alex, Bumper, ŠHT, Katéter, Pivnica, Brutal Polka, Imodium, Valium 77, Cadaveres, Ska2tonic, Tragic Vision, Dogma Inc., How?No!Cuc, Zhoda Náhod, Prikázaný Smer a Toy Dolls. Existující profily účinkujících byly doplněny o historickou vazbu.
- Zahraniční interpreti jsou vedeni v minimálním rozsahu. U The Eccos a Valium 77 zůstává země původu neověřena; Bumper je podle dobového článku německý Oi-punk, Yellow Spots a Katéter jsou maďarské, Tragic Vision německá kapela.
- Zdroje `source_punk_island_2006.json`; ročníkový index `jsons/_index_event_2006.json`. Čítače: **206 kapel, 37 míst, 41 akcí celkem**.
- Další ročník k rekonstrukci: Punk Island vol. 4 (2005), poté vol. 3 (2004) a starší ročník 2003.


## Původní Punk Island – vol. 4 (2005)

- Zapsán event **Punk Island vol. 4**, 22.–23. 7. 2005, Dobrohošť, event **00042**, venue **00037**. Punkgen uvádí kompletní line-up **40 kapel** ve dvou dnech; Punk Portál potvrzuje dobový program a národnosti části účinkujících.
- Nové profily **00207–00230**: Karpina, Scrapy, The Vendetta, Uliczny Opryszek, Jan. feat UDSSR, Dance Trauma, Bankrupt (v Punkgenu chybně Baunkrupt), Švablast, A bude hůř, Zatrest, Obliterate, Lükopodium, SAS, Frontális Ütközés, Skampararas, Inerdzia, Akela, AnalOGH, Rockin' RockCats, S.N.T.!, Kundotkov Syndróm, Stanaz, Pancierové Muchy a Nikdy Viac. Existující profily účinkujících byly doplněny o koncertní vazbu.
- Zahraniční kapely jsou vedeny minimálně podle pravidla K&F; u Bankrupt byla varianta „Baunkrupt“ ověřena jako chybný přepis téhož maďarského interpreta. U názvů Jan. feat UDSSR, SAS a některých slovenských undergroundových projektů zůstávají další biografické údaje omezené.
- Zdroje `source_punk_island_2005.json`; ročníkový index `jsons/_index_event_2005.json`. Čítače: **230 kapel, 37 míst, 42 akcí celkem**.
- Další ročník k rekonstrukci: Punk Island vol. 3 (16.–17. 7. 2004), následně starší ročník 2003.


## Původní Punk Island – vol. 3 (2004)

- Zapsán event **Punk Island vol. 3**, 16.–17. 7. 2004, Dobrohošť, event **00043**, venue **00037**. Předfestivalové oznámení potvrzuje 40 kapel, vstupné 500 SKK za oba dny a 300 SKK za sobotu. Report Metalopolis jmenovitě popisuje páteční a sobotní vystupující; Setlist.fm doplňuje CPG, Regatta 69 a Up to Vegas.
- Zatím je propojeno **29 doložených kapel**; kompletní seznam 40 jmen se nepodařilo dohledat, proto 12 účinkujících zůstává otevřených. Nové profily **00231–00244**: Svině!, Protest, Mladé Rozlety, Pexeso, Taumaturgia, Regatta 69, CPG, Up to Vegas, Karavana, De Lorains Stray Bullets, Soupshop, Mum is Trunk, Los Pogos a Znouzectnost. Existující profily účinkujících byly doplněny o vazbu.
- Zdrojové soubory `source_punk_island_2004.json`; ročníkový index `jsons/_index_event_2004.json`. Čítače: **244 kapel, 37 míst, 43 akcí celkem**.
- Další ročník k rekonstrukci: Punk Island 2003. U roku 2004 zůstává otevřený úplný line-up 40 kapel.


## Původní Punk Island – vol. 2 (2003)

- Zapsán event **Punk Island vol. 2**, 18.–19. 7. 2003, Dobrohošť, event **00044**, venue **00037**. Datum 18. 7. potvrzuje archiv Zóny A, sobotu 19. 7. potvrzuje Totální nasazení; obě data potvrzuje Setlist.fm. Punkgen fotogalerie má datum 25. 7. 2003, ale to je datum archivace/zveřejnění fotek, nikoli datum koncertu.
- Doloženo **14 účinkujících**: Auróra, Rómeó vérzik, Speichelbroiss, Suffocate, Barackca, Dritte Wahl, Frustkiller, Konflikt, Mensen, Zóna A, N.V.Ú., Davová Psychóza, Horkýže Slíže a Volant. Nové profily **00245–00252**: Rómeó vérzik, Suffocate, Dritte Wahl, Frustkiller, Mensen, Davová Psychóza, Horkýže Slíže a Volant. Existující profily účinkujících byly doplněny o vazby.
- Zdroje `source_punk_island_2003.json`; ročníkový index `jsons/_index_event_2003.json`. Čítače: **252 kapel, 37 míst, 44 akcí celkem**.
- Zbývá dohledat první ročník **Punk Island vol. 1 (2002)** a ověřit úplné line-upy 2003–2004; pro rok 2003 je nyní doloženo 14 jmen.


## Původní Punk Island – vol. 1 (2002)

- Zapsán event **Punk Island vol. 1**, 19. 7. 2002, Dobrohošť, event **00045**, venue **00037**. Oficiální koncertní archiv Zóny A potvrzuje Zónu A, Konflikt a Auróru. Úplný line-up ani vstupné se zatím nepodařilo dohledat; event proto obsahuje pouze tato tři potvrzená jména.
- Nové profily nebyly potřeba; existující profily Zóna A 00185, Konflikt 00059 a Auróra 00122 byly doplněny o historickou vazbu.
- Zdroj `source_punk_island_2002.json`; ročníkový index `jsons/_index_event_2002.json`. Čítače: **252 kapel, 37 míst, 45 akcí celkem**.


### Doplnění line-upu 2004 – Le Lindows (2. 12. 2026)

- Předfestivalové oznámení Vasárnap jmenuje navíc polskou kapelu **Le Lindows**; vytvořen profil **00253** a přidán do eventu 00043. Počet jmenovitě doložených účinkujících ročníku 2004 se zvýšil na **29 z avizovaných 40**. Zbývá dohledat dalších 11 jmen.


## Souhrnná rekonstrukce série Punk Island

- Původní ročníky jsou nyní zapsány jako samostatné eventy: **vol. 1 – 19. 7. 2002 (3 potvrzené kapely), vol. 2 – 18.–19. 7. 2003 (14), vol. 3 – 16.–17. 7. 2004 (29 z avizovaných 40), vol. 4 – 22.–23. 7. 2005 (40), vol. 5 – 21.–22. 7. 2006 (36), vol. 6 – 20.–21. 7. 2007 (38), vol. 7 – 18.–19. 7. 2008 (38). Všechny ročníky jsou v Dobrohošti a používají historické venue 00037.
- Festival se po ročníku 2008 odmlčel; oznámení obnovení v roce 2025 výslovně uvádí návrat po 17 letech, tedy bez doložených ročníků 2009–2024.
- Obnovená série: **Cestujúci Punk Island F(w)est – Bratislava 19. 12. 2025** (event 00038); **Cestujúci Punk Island vol. 2 – Košice 24. 1. 2026** (event 00035); **Cestujúci Punk Island vol. 2 – Banská Bystrica 14. 3. 2026** (event 00037); **Cestujúci Punk Island vol. 2 – Bratislava 18. 12. 2026** (event 00036). U bratislavské akce 2026 bylo pořadí a časy opraveny podle TicketLIVE.
- Zdroje po ročnících: `source_punk_island_2002.json` až `source_punk_island_2008.json`, dále `source_punk_island_2025.json` a `source_punk_island_2026.json`.
- Aktuální čítače po doplnění Le Lindows: **253 kapel, 37 míst, 45 akcí celkem, 2 turné**. Produkční import nebyl proveden.


### Otevřené historické nesrovnalosti – Punk Island

- **2003:** Zóna A, Totální nasazení a Setlist.fm potvrzují 18.–19. 7.; Punkgen fotogalerie má popisek 25. 7. 2003. Hlavní event zůstává 18.–19. 7., neshoda je zaznamenána v eventu 00044 a zdroji.
- **2006:** koncertní archiv Punkgen a dobové oznámení potvrzují 21.–22. 7.; Punkgen fotogalerie uvádí 14.–15. 7. Event 00041 používá 21.–22. 7. podle koncertního programu a oznámení, alternativní datum je zachováno jako rozpor.
- **2007:** Ticketportal uvádí hlavní program 20.–21. 7., ale otevření festivalových bran již 19. 7. ve 12:00. Event 00040 má období 19.–21. 7. a hlavní koncertní datum 20.–21. 7.
- **2008:** Punkgen fotogalerie uvádí 17.–18. 7.; Punkgen koncertní archiv, Punk Portal a archiv The Fialky potvrzují program 18.–19. 7. Event 00039 zachycuje širší rozpětí 17.–19. 7. a uvádí hlavní program 18.–19. 7. Čas The Fialky je rovněž rozporný: jejich archiv uvádí 12:00, festivalový program 12:55–13:30.
- Neúplné line-upy: 2002 má 8 potvrzených jmen z 27, 2003 má 19 doložených jmen z odhadovaných 38, 2004 má 29 z avizovaných 40. Další výzkum má přednostně hledat dobové plakáty, programy a archivní stránky k těmto třem ročníkům.


## Punk Island 2003 – doplnění předfestivalového článku (2. 12. 2026)

- Vasárnap 4. 7. 2003 zveřejnil předfestivalový přehled „Doborgazi underground“ pro Punk Island 18.–19. 7. 2003. Jmenuje mimo jiné Cool Head Clan, Argies, Scrapy, Skeptic Eleptic a Ex-Tip; výslovně však upozorňuje, že jde pouze o výběr účinkujících.
- Event 00044 doplněn o pět vazeb. Ex-Tip je alias již existujícího profilu Extip 00168; Scrapy používá existující profil 00208. Nové minimální zahraniční profily: Argies 00255, Cool Head Clan 00256 a Skeptic Eleptic 00257.
- Celkový počet doložených jmen ročníku 2003 se zvýšil ze 14 na 19; z historicky uváděných 38 kapel zůstává 19 jmen neidentifikovaných. Nový source záznam je v `source_punk_island_2003.json`; profily Extip a Scrapy mají doplněn důkazní odkaz.
- Opraveno také počítání neúplného ročníku 2004: 29 doložených z 40 znamená 11 chybějících, nikoli 12.
- Aktuální čítače po této dávce: 257 kapel, 37 míst, 45 akcí, 2 turné. Produkční import neproveden.
- Další konkrétní krok: dohledat úplný program 38 kapel ročníku 2003; následně hledat další jména ročníků 2002 a 2004.


## Punk Island 2004 – personální hrana Konflikt ↔ Galadriel (2. 12. 2026)

- V dobovém reportu Metalopolis z Punk Islandu vol. 3 (16.–17. 7. 2004) je u vystoupení Konfliktu uveden nový kytarista Tomáš, označený jako kmenový člen doommetalové Galadriel. Zpráva Šamorínčan z 12. 10. 2020 identifikuje hudebníka jako Tomáše „Tomax“ Gábriše a potvrzuje jeho působení v Konfliktu v letech 2004–2005 i návrat do kapely v roce 2020.
- Založen profil související, nikoli punkové kapely Galadriel (00258): Bratislava, Slovensko, vznik 1995, gothic/doom metal. Doplněna základní diskografie a zdroje k historii. Galadriel není přidána do line-upu Punk Islandu; jde výhradně o personální vazbu přes Tomaxe Gábriše.
- Profil Konflikt 00059, event Punk Island vol. 3 00043 a zdrojový profil source_punk_island_2004.json byly doplněny o tuto hranu. V souladu se schématem nebylo vytvořeno přímé pole Band–Band; společná osoba je popsána v obou profilech a propojena přes důkazní source links[].
- Čítače: 258 kapel, 37 míst, 45 akcí celkem, 2 turné. Line-up ročníku 2004 zůstává 29/40; tato rešerše nepřidává dalšího účinkujícího. Produkční import neproveden.
- Další krok: pokračovat v hledání úplného programu Punk Islandu 2003 (20/38), neznámých účinkujících ročníku 2002 (8/27) a zbývajících 11 jmen ročníku 2004.


## Punk Island 2003 – Cenzúra a personální vazba na Zhoda Náhod (2. 12. 2026)

- Oficiální historie Cenzúry na Bandzone výslovně potvrzuje, že Cenzúra zahajovala Punk Island vol. 2 v Dobrohošti v červenci 2003. Stejnou informaci uvádí historický profil na Punk.cz. Do eventu 00044 byla doplněna existující kapela Cenzúra 00150; nový profil nebyl zakládán.
- Po doplnění Cenzúry je doloženo **20 účinkujících z historického odhadu 38**. Zdrojový profil `source_punk_island_2003.json` obsahuje samostatný primární záznam Bandzone s vazbou na event a kapelu. Profil Cenzúry i event mají doplněn důkazní odkaz.
- Tentýž profil Cenzúry uvádí další personální hranu: v roce 2006 kapele na několika koncertech vypomáhal Dawyt z nitrianské kapely **Zhoda Náhod**, nejprve na baskytaru a později jako kytarista. Tato vazba byla doplněna do profilů Cenzúra 00150 a Zhoda Náhod 00204 a do `links[]` stejného source profilu. Přímé pole Band–Band nebylo vytvořeno.
- Počet kapel se nemění: **258 kapel, 37 míst, 45 akcí, 2 turné**. Event 00044 nyní obsahuje 20 kapel. Produkční import neproveden.
- Další krok: pokračovat v rekonstrukci chybějících jmen ročníků Punk Island 2003, 2002 a 2004; při průchodu Cenzúry samostatně prověřit koncertní archivy Zhoda Náhod, ale nepřekročit hloubku tří doložených hran.


## Zhoda Náhod – personální a koncertní hrany (2. 12. 2026)

- Profil Zhoda Náhod 00204 byl rozšířen z vlastního historického profilu kapely na personální síť. Článek Gregi.net z 13. 11. 2011 (kapelní historie) potvrzuje, že Horala před Zhoda Náhod působil v nitrianské punkové kapele D.P.H. jako baskytarista; D.P.H. má již existující profil 00135, který byl doplněn o zdrojovou vazbu.
- Stejný článek uvádí, že Ešus před příchodem do Zhoda Náhod hrál na kytaru v punkové kapele Intoxicate. Samostatný profil Intoxicate zatím nebyl založen: nalezené výsledky neumožňují spolehlivě potvrdit, že jde o totožnou kapelu, a nikoli o stejně pojmenovaný zahraniční projekt. Jde o otevřenou identifikační úlohu, nikoli potvrzený katalogový uzel.
- Zhoda Náhod je doložena také v sobotním programu Punk Islandu vol. 5 (21.–22. 7. 2006), event 00041, spolu s dalšími 35 kapelami. Vazba na event již existovala; doplněna byla explicitní hrana v source profilu source_punk_island_2006.json a odpovídající důkaz v profilu kapely.
- Nový source profil source_zhoda_nahod_history_2011.json propojuje Zhoda Náhod a D.P.H. přes doloženou personální historii. Vazby Cenzúra ↔ Zhoda Náhod přes Dawyta zůstávají doložené samostatným profilem Cenzúry. Přímé neexistující schéma Band–Band nebylo přidáno.
- Hloubka: Zhoda Náhod → Punk Island 2006 → ostatní kapely = 2 hrany; Zhoda Náhod → personální historie → D.P.H. / Cenzúra = nejvýše 2 doložené hrany. Intoxicate zůstává pouze neověřenou identifikační stopou.
- Čítače beze změny: 258 kapel, 37 míst, 45 akcí, 2 turné. Žádná nová kapela ani akce nebyla založena. Produkční import neproveden.
- Další krok: vrátit se k neúplnému line-upu Punk Island vol. 2 (2003), nyní 20/38 doložených jmen; hledat další dobové programy a koncertní archivy, přičemž každou nalezenou kapelu deduplikovat proti _index_band.json.


## Punk Island 2003 – kontrola maďarského archivu a sjednocení počtu (2. 12. 2026)

- Event 00044 byl znovu porovnán s typovým indexem kapel a jeho skutečným seznamem účinkujících. Obsahuje **20 doložených kapel**; starší formulace 14/38 a 19/38 v předchozích průběžných zápisech zachycují dřívější stav před doplněním kapel a nejsou aktuálním počtem.
- Prověřen index Punk Portálu (`https://www.punkportal.hu/articlesall.php?toa=k`), který eviduje report z Punk Islandu 18.–19. 7. 2003. Otevřený index ale nezpřístupňuje text reportu ani program; nelze z něj vyvodit další účinkující. Záznam je pouze evidencí neúspěšně dohledané obsahové stopy, nikoli důkazem line-upu.
- Popis eventu 00044 byl opraven tak, aby uváděl všech 20 současně propojených jmen, vysvětloval výběrový charakter článku Vasárnap a zachovával rozpor v datu Punkgen.
- Odhad 38 kapel zůstává orientační; proti 20 jmenovitě doloženým účinkujícím zůstává **18 neidentifikovaných**. Čítače zůstávají **258 kapel, 37 míst, 45 akcí, 2 turné**. Žádný nový profil ani vazba nebyly založeny. Produkční import neproveden.
- Další krok: hledat úplný archivní program 2003, zejména archivní kopii původního reportu Punk Portálu nebo starý web Punk Islandu/Konfliktu; poté pokračovat otevřenými line-upy 2002 (8/27) a 2004 (29/40).


## Punk Island 2003 – účast DPH a Odpad potvrzená fotogalerií (2. 12. 2026)

- Otevřena konkrétní fotogalerie Punkgen „25.7.2003 PUNK ISLAND II. – Dobrohosť“ (album 206). Pět fotografií nese popisky DPH, Konflikt a Odpad; DPH a Odpad jsou tak doloženými účinkujícími, Konflikt byl v eventu již evidován.
- Do eventu 00044 byly doplněny existující profily DPH 00135 a Odpad 00136. Oba profily dostaly zdrojovou vazbu na konkrétní album Punkgen a zdrojový profil source_punk_island_2003.json byl rozšířen o samostatné vazby k oběma kapelám. Žádný nový profil nebyl vytvořen.
- Album uvádí datum 25. 7. 2003. To je nadále v rozporu s Setlist.fm, Punk Portálem, dobovým oznámením Vasárnap a koncertními archivy, které potvrzují 18.–19. 7. 2003. Fotografie dokazují účast kapel na Punk Island II, ale neumožňují určit, zda 25. 7. je chybné datum, datum zveřejnění či další samostatný termín. Rozpor zůstává otevřený; datum eventu nebylo změněno.
- Aktuální stav ročníku 2003: **22 doložených jmen z historického odhadu 38; 16 jmen zůstává neidentifikovaných**. Čítače zůstávají 258 kapel, 37 míst, 45 akcí a 2 turné. Produkční import neproveden.
- Další krok: dohledat, zda lze z fotografií/archivu potvrdit přesný termín a další kapely; poté pokračovat otevřenými line-upy Punk Island 2002 (8/27) a 2004 (29/40).


## Punk Island 2003 – rekonstrukce reportu Punk Portálu a denního programu (2. 12. 2026)

- Otevřen celý dobový report Pap Dávida: https://www.punkportal.hu/article.php?id=142, publikovaný 9. 8. 2003. Článek popisuje 17. 7. jako nultý den příjezdu a táboření; vlastní hudební dny jsou 18. a 19. 7. Dne 20. 7. autor pouze popisuje odjezd a dopravu, nikoli další festivalový program.
- Páteční report (18. 7.) výslovně zmiňuje Auróru a LecsaPUNK. Identita odpovídá maďarské kapele Lecsa-Punk (Bandcamp a oficiální YouTube uvádějí maďarskou hardcore-punkovou kapelu založenou 1993). Založen nový zahraniční profil Lecsa-Punk 00259 a propojen s eventem 00044. První kapelu pátečního programu autor zaznamenal kolem poledne, ale její název neznal; nevytváří se proto spekulativní profil.
- Sobotní report (19. 7.) výslovně jmenuje Barackcu, Speichelbroiss, Konflikt, Cool Head Clan a Mensen. U Speichelbroiss vzniká rozpor: report ji řadí na sobotu, Setlist.fm na pátek. Rozpor je zapsán, den není sjednocen.
- Další denní rozpory: report i Setlist.fm řadí Auróru na pátek, ale archiv Totálního nasazení ji uvádí v sobotním přehledu. Zóna A má vlastní archivní záznam 18. 7., zatímco archiv Totálního nasazení ji rovněž uvádí v soupisu sobotního programu. Tyto rozdíly jsou ponechány jako rozpory, nikoli řešeny odhadem.
- Datum 25. 7. v titulku Punkgen galerie je nyní evidováno jako datum nahrání/umístění fotogalerie, nikoli jako další termín festivalu. Fotografie DPH, Konflikt a Odpad nadále dokládají účast těchto kapel; den vystoupení neurčují.
- Event 00044 nyní obsahuje **23 propojených kapel**. Z toho některé mají doložený konkrétní den a některé pouze účast na ročníku. Historický odhad 38 účinkujících ponechává **15 zatím neidentifikovaných**. 17. 7. se eviduje jako nultý příjezdový den, nikoli jako doložený den koncertního programu.
- Čítače po založení Lecsa-Punk: **259 kapel, 37 míst, 45 akcí, 2 turné**. Aktualizovány event 00044, source_punk_island_2003.json, nový profil kapely, index kapel, čítače a oba výzkumné dokumenty. Produkční import neproveden.
- Další krok: prohledat report a navázané profily účinkujících pro další jména, zvláště maďarské kapely a neznámou páteční kapelu; poté dohledat úplný sobotní line-up. Otevřený report Incipitum se zatím nepodařilo načíst.


## Punk Island 2003 – doplnění Totálního nasazení jako účinkujícího (2. 12. 2026)

- Při opětovné kontrole řádku 435 oficiálního koncertního archivu Totálního nasazení bylo ověřeno, že archiv eviduje vlastní koncert kapely 19. 7. 2003 v Dobrohošti na Punk Islandu. Předchozí zápis chybně zachytil pouze seznam dalších uvedených kapel a opomenul samotné Totální nasazení.
- Do eventu 00044 byla doplněna existující prioritní kapela Totální nasazení 00003 s dnem 19. 7. 2003. Profil kapely a source profil `source_punk_island_2003.json` dostaly odpovídající důkazní vazbu.
- Aktuální počet účinkujících ročníku 2003 je **24 doložených kapel z historicky uváděných 38; 14 jmen zůstává neidentifikovaných**. Čítače: 259 kapel, 37 míst, 45 akcí, 2 turné. Produkční import neproveden.


## Punk Island 2003 – doplnění fyzického popisu areálu z úplného svědeckého reportu (2. 12. 2026)

- Uživatel poskytl úplný text dobového reportu Pap Dávida z Punk Portálu (publikován 9. 8. 2003), který byl již evidován jako zdroj pro event 00044. Kontrola celého textu potvrdila dosavadní denní rozdělení: 17. 7. příjezdový/nultý den bez popsaného programu; 18. 7. páteční program, včetně Auróry a LecsaPUNK; 19. 7. sobotní program, včetně Barackcy, Speichelbroiss, Konfliktu, Cool Head Clanu a Mensen; 20. 7. odjezd.
- Nový účinkující z reportu identifikován nebyl. První kapela začala v pátek kolem poledne, ale autor její název neznal. Její identita zůstává otevřená; žádný spekulativní profil nebyl vytvořen.
- Nově vytěžena prostorová informace pro existující venue 00037: areál ležel za hrází v záplavovém území jednoho z dunajských ramen na okraji Dobrohoště. Pódium bylo u fotbalového hřiště; report popisuje také vstupní cestu, parkoviště, občerstvení a stánky, sociální zázemí a stanovou plochu za hřištěm. Údaj byl doplněn do profilu venue, eventu a vazeb zdrojového profilu source_punk_island_2003.json.
- Report neobsahuje přesnou adresu ani GPS; tyto hodnoty zůstávají null. Popis zachycuje podobu areálu v roce 2003 a není vydáván za současný stav místa.
- Line-up zůstává 24 doložených kapel z historického odhadu 38; 14 jmen neidentifikováno. Čítače: 259 kapel, 37 míst, 45 akcí, 2 turné. Produkční import neproveden.
- Další krok: pokračovat v dohledávání neznámé páteční kapely a úplného programu ročníku 2003; poté otevřít další nedokončené ročníky Punk Islandu podle fronty výzkumu.


## Punk Island II. 2003 – rozšíření line-upu podle dochovaného plakátu (2. 12. 2026)

- Uživatel dodal OCR přepis dochovaného plakátu sdíleného v komunitní skupině Databáza slovenského punku. Facebookový příspěvek nebylo možné přímo načíst, proto je zdroj veden jako komunitně sdílený archivní plakát se sekundárně dodaným přepisem.
- Event `00044` rozšířen z 24 na **31 propojených kapel**. Nově připojené existující profily: B.S.C. `00147`, Punkreas `00121`, Tri groše `00139`, S.P.S. `00024`. Nové profily: Naša Vec `00260`, Happy Cocks `00261`, Druhá L!ga `00262` (Databáza slovenského punku uvádí variantu Dedo Jozef).
- Bandzone ověřuje identitu Naša Vec (Košice, vznik 1999, punk-hardcore) a Happy Cocks (Nitra, vznik 1999, punk rock). Databáza slovenského punku uvádí Druhá L!ga (Dedo Jozef) z Lučence. Nové profily jsou zapsány s minimem ověřených údajů.
- Poškozené a nejednoznačné názvy „Patllnk Problém“, „Shart“, „Sorota Spots“, „Názon“, „Vérzik“, „Analong“, „Lecsápunk Revolt“ a české „...DNI (CZ)“ zůstávají kandidáty. Nebyly vytvořeny spekulativní profily ani vazby. „Gool Head Clan“ je pravděpodobně OCR varianta Cool Head Clan, který už je v eventu; „Analong“ může být AnalOGH `00224`, ale shoda zatím není potvrzena.
- Aktuální známý line-up: **31/38**, sedm jmen stále neidentifikovaných; přesné denní rozdělení nových jmen z plakátu není známo. Den u nově přidaných záznamů proto zůstává null.
- Čítač kapel opraven na `262`, index rozšířen o `00260`–`00262`. Produkční import nebyl proveden.
- Další krok: získat čitelný originál plakátu nebo jeho vyšší rozlišení, vyřešit poškozené názvy a pokračovat v dohledávání zbývajících účinkujících ročníků Punk Island 2002–2004.


## Punk Island II. 2003 – úplný plakátový program a denní rozdělení (2. 12. 2026)

- Uživatel poskytl přepis plakátu s nadpisem 18.–19. 7. 2003. Plakát uvádí **19 kapel v pátek a 19 v sobotu, celkem 38 jmen**. Denní rozdělení je nyní zapsáno přímo u každého účinkujícího v eventu `00044`.
- Páteční program: Cenzúra, Dedo Jozef, Fatálny Problém, Odpad, WC (I), Happy Cocks, Anti Smart (A), Suffocate, Operace Artaban, Rómeó Vérzik, Argies, Scrapy, Auróra, Zóna A, N.V.Ú., Speichelbroiss, Načo Názov, Lecsa-Punk a Revolt (H).
- Sobotní program: SPOTS, B.S.C., Skeptic Eleptic, Naša Vec, Tri groše, Totální nasazení, Barackca, Horkýže Slíže, AnalOGH, Ex-Tip, Frustkiller, S.P.S., Mensen, Konflikt, Dritte Wahl, Davová Psychóza, Cool Head Clan, Volant a Punkreas.
- Propojeno 38 plakátových jmen. Použity existující profily včetně Načo Názov `00130`, AnalOGH `00224` a Lecsa-Punk `00124`; Dedo Jozef je identifikován jako Druhá L!ga `00262` podle Databázy slovenského punku. Předchozí duplicitní profil Lecsa-Punk `00259` byl odstraněn a jeho indexová položka vyřazena; správným dlouhodobým profilem je existující `00124`.
- Založeno šest nových profilů: Fatálny Problém `00263`, Operace Artaban `00264`, SPOTS `00265`, WC `00266`, Anti Smart `00267` a Revolt `00268`. U WC, Anti Smart a Revolt jsou biografické údaje omezeny na název a zemi uvedenou na plakátu; zůstávají neklasifikované, dokud nebude ověřena jejich identita.
- Předchozí OCR kandidáti „Názon“, „Analong“ a „Lecsápunk Revolt“ jsou nyní rozlišeni: plakát uvádí Načo Názov, Analohg (odpovídá existujícímu AnalOGH) a dvě samostatné položky Lescapunk a Revolt. „Dedo Jozef“ je páteční položka; „Revolt“ je samostatná maďarská kapela. Staré OCR kandidáty Patllnk Problém, Shart, Sorota Spots a nečitelný český název nebylo možné z tohoto přepisu potvrdit a nejsou do line-upu přidány.
- Plakát uvádí vstupné 500 SKK na oba dny, sobotní jednodenní vstup 300 SKK a pivo 20 SKK. Cena vstupného je zapsána v eventu.
- Zůstávají denní rozpory mezi plakátem a dalšími prameny u Auróry, Speichelbroiss a Zóny A; plakátové rozdělení je zachováno jako samostatný důkaz, nikoli přepsáno přes starší zdroje. Punkgen fotografie nadále zachycují DPH, které na plakátu uvedeno není; účast/role DPH zůstává oddělenou otevřenou otázkou a DPH není započítáno do 38 plakátových položek.
- Čítač kapel je nyní `268` (ID 00259 bylo vyřazeno jako duplicitní profil, čítač zůstává monotónní). Event obsahuje 38 plakátových kapel; počet míst 37, akcí 45 a turné 2. Produkční import neproveden.


## Upřesnění pravidla plakátového programu a souběžných koncertů (2. 12. 2026)

- Plakát je rozhodující pro evidenci ohlášené sestavy a denního rozdělení. Všechny jeho kapely zůstávají propojené; pole `bands[].day` odpovídá plakátu. Odlišné denní soupisy dalších pramenů patří pouze do popisu akce a plakátový den nepřepisují.
- Později doložené zrušení, náhrada nebo neuskutečněné vystoupení se zaznamená v `description.text`; plakátová položka se nemaže.
- Kapela může běžně odehrát dva až tři koncerty za den a mezi místy se přesouvat autem. Více koncertů stejné kapely v jednom dni proto samo o sobě není podezřelé ani důvodem k pochybnostem.
- U Zóny A není souběh záznamu Punk Islandu a dalšího koncertu téhož dne důvodem k pochybnostem. Zóna A zůstává v páteční sestavě podle plakátu. Odlišný sobotní soupis v archivu Totálního nasazení je pouze odchylka mezi prameny, nikoli důvod měnit plakátový den.
- Event `00044` byl opraven: denní pole všech 38 kapel obsahují čisté datum podle plakátu; komentáře o rozdílných soupisech jsou pouze v popisu. Produkční import neproveden.


## Punk Island vol. 1 – kontrola dobového reportu a denního programu (2. 12. 2026)

- Znovu vytěžen dobový report Új Szó „Kinek kell ma egy sziget?“ z 26. 7. 2002. Potvrzuje dvoudenní festival 19.–20. 7. 2002 na fotbalovém hřišti v Doborgazu, přibližně 1 200 návštěvníků a 27 účinkujících.
- Jmenovitě potvrzených osm kapel: Zóna A, Auróra, N.V.Ú., Speichelbroiss, Konflikt, Rómeó Vérzik, Sodn Dan a Frustkiller. Článek výslovně řadí Speichelbroiss, Konflikt, Rómeó Vérzik, Sodn Dan a Frustkiller k sobotnímu programu 20. 7.; u Zóny A, Auróry a N.V.Ú. konkrétní den jednoznačně nevyplývá. U pěti kapel bylo doplněno `bands[].day=2002-07-20`, u zbývajících zůstává den null.
- Oficiální archiv Zóny A nezávisle potvrzuje 19. 7. 2002 Punk Island vol. 1 a uvádí Zónu A, Konflikt a Auróru. 
- Citace Imre Norberta, zpěváka Prosectury, v reportu sama o sobě nedokládá vystoupení kapely; Prosectura nebyla do line-upu připojena.
- Aktualizován event `00045`, source profil `source_punk_island_2002.json` a zdrojové vazby všech osmi již evidovaných kapel. Nové kapely ani místa nebyly založeny; nebyl nalezen další bezpečně identifikovatelný účinkující.
- Otevřeno zůstává 19 jmen z dobově uváděných 27. Další krok: pokračovat přes koncertní archivy osmi potvrzených kapel a dobové zdroje pořadatele; poté ročník 2004. Produkční import neproveden.


## Navazující koncertní větev Zóny A – Pohoda 2002 (2. 12. 2026)

- Při kontrole oficiálního koncertního archivu Zóny A byla vedle Punk Islandu 19. 7. 2002 nalezena další samostatná akce: festival Pohoda v Trenčíně dne 20. 7. 2002.
- Oficiální archiv Pohody 2002 uvádí Zónu A a Slobodnou Európu v programu Kofola stage; dobový report Frenky.sk potvrzuje pořadí vystoupení: nejprve Slobodná Európa, poté Zóna A. Oficiální archiv Zóny A samostatně potvrzuje její vystoupení 20. 7. 2002.
- Aktualizovány profily Zóna A `00185` a Slobodná Európa `00051` a založen source profil `source_pohoda_2002.json`. Nový event ani venue zatím nebyly vytvořeny: je nutné převést kompletní více-scénový program z oficiálního archivu a samostatně ověřit identitu historického areálu Pod Sokolicami + Výstavisko TMM; festival se v roce 2004 přesunul na letiště, proto se areály nesmějí sloučit.
- Další krok: založit samostatný event Pohoda 2002 a historické venue po kontrole kompletního programu a duplicity; následně pokračovat dalšími doloženými koncertními vazbami Zóny A a Slobodné Európy v rámci hloubky 3 hran.


## Punk Island vol. 1 – úplný program z uživatelského přepisu plakátu (2. 12. 2026)

- Uživatel dodal denní přepis plakátu pro 19.–20. 7. 2002. Obsahuje 28 kapel: 14 v pátek a 14 v sobotu. Plakátové rozdělení je uloženo v `event/2002-07-19_punk-island-vol-1_dobrohost_00045.json` v `bands[].day`; plakát je rozhodující pro ohlášený program.
- Vstupné: 250 SKK na den, 400 SKK na oba dny; pivo 15 SKK. Cena vstupného je v poli `price`, cena piva v popisu akce.
- Dobový report Új Szó z 26. 7. 2002 uvádí 27 účinkujících a jmenuje osm kapel; počet 27 versus 28 plakátových položek je zachován jako rozpor, nikoli sjednocen odhadem.
- Připojeno 28 profilů. Nové profily: Pandana `00269`, Bez Identity `00270`, Disident `00271`, Plus Mínus `00272`, Wärters Schlechte `00273`, Toy Pištoľs `00274` a VERDIKT-P `00275`. Ostatní kapely byly propojeny s již existujícími profily; Prosectura `00184` je nyní zařazena podle plakátového přepisu, nikoli podle citace jejího zpěváka v reportu.
- U Plus Mínus byl zachován slovenský původ (vznik v Bratislavě), přestože se kapela v daném období přesouvala do Prahy. VERDIKT-P je slovenská kapela z Nitry; písmeno P je součást názvu, nikoli označení Polska. Wärters Schlechte je německá kapela a její historická varianta názvu „Waerters Schlechte“ je doložena archivem Zóny A.
- Zdrojový profil `source_punk_island_2002.json` obsahuje samostatný záznam uživatelského přepisu plakátu a vazby na event i všech 28 kapel. U všech 21 již existujících účinkujících byly doplněny zdrojové poznámky; sedm nových profilů obsahuje úplnou strukturu a dostupné ověřené údaje.
- Čítače: 275 kapel, 37 míst, 45 akcí, 2 turné. Event `00045` a venue `00037` zachovány. Produkční import neproveden.
- Další krok: pokračovat aktivní větví Pohoda 2002 a kompletním více-scénovým programem, jak je uvedeno výše.


## Deduplikace profilu Mladé rozlety (2. 12. 2026)

- Profily `00056` a `00233` představovaly tutéž bratislavskou kapelu a měly shodný klíč. Jako kanonický byl zachován starší a již dříve evidovaný profil `00056`.
- Event Punk Island vol. 3 (`00043`) byl přepojen z `00233` na `00056`. Do kanonického profilu byly sloučeny doplňující zdroje, první koncert a vydání z profilu `00233`; duplicitní soubor a indexová položka `00233` byly odstraněny. Čítač zůstává monotónní na `275`.


## Bažant Pohoda 2002 – kompletní hudební program a venue (2. 12. 2026)

- Vytvořen samostatný event `00046` **Bažant Pohoda 2002**, datum od 19. 7. 2002, rozsah 19.–20. 7. 2002, Trenčín, Slovensko. Oficiální archiv uvádí návštěvnost přibližně 20 000 osob denně.
- Vytvořeno historické venue `00038` **Areál Pod Sokolicami + Výstavisko TMM**. Adresa a GPS zůstávají null. Oficiální historie potvrzuje využívání Pod Sokolicami do roku 2003, rozšíření scén na výstavisko a přesun festivalu na letiště v roce 2004. Historický areál není zaměněn s letištěm.
- Zapsáno 122 hudebních účinkujících a jejich scény: Main stage 17, Blaupunkt stage 27, Durex stage 19, Kofola stage 23, Smint stage 18, Kenvelo stage 18. Denní rozdělení a časy archiv neuvádí, zůstávají prázdné. Program kina, literární čtení a doprovodné aktivity nejsou součástí hudebního line-upu.
- „ČS.S.R. párty“ je zachováno jako označení party v programu, nikoli samostatná kapela; účinkující dvojicí je Vrťo&Ivo. Tři již existující profily Polemic `00132`, Slobodná Európa `00051` a Zóna A `00185` byly znovupoužity, nikoli duplikovány.
- Vytvořeny profily účinkujících `00276`–`00394` (119 nových profilů); doplněny ověřené biografické a diskografické údaje u dostupných českých a slovenských kapel. U ostatních účinkujících zůstávají neověřené údaje null/empty, bez domýšlení.
- Zdrojový profil `source_pohoda_2002.json` nyní obsahuje oficiální vazby na všech 122 účinkujících, event a venue; celkem 25 zdrojových záznamů. Indexy a čítače ověřeny: band 394, venue 38, event 46, tour 2. Event obsahuje 122 unikátních kapelních vazeb a všechny ID jsou v indexu.
- Produkční import neproveden.
- Další krok: pokračovat archivy Zóny A a Slobodné Európy do hloubky 3; poté navázat dalšími prioritními kapelami z festivalového programu a Punk Islandem 2004.


## Zóna A → Slobodná Európa → Plzeň (26. 11. 2004), hloubka 3

- Z oficiálního koncertního archivu Zóny A vybrána zastávka 26. 11. 2004, Plzeň, Divadlo Pod lampou; line-up Zóna A `00185`, Slobodná Európa `00051`, Bradavice `00395`.
- Vytvořen event `00047`; použito existující venue `00013` (Divadlo pod lampou, Havířská 11, Plzeň). Časy a vstupné zůstávají neznámé.
- Vytvořen nový úplný profil Bradavice `00395`: plzeňská punková skupina, historické počátky 1978, původní sestava a zdroje Bandzone/Plzeňská hudba. Žádná doložená diskografie nebyla domýšlena.
- Profily Zóny A a Slobodné Európy i venue byly propojeny s koncertem; vytvořen zdrojový profil `source_zonaa_slobodna-europa_2004.json`.
- Oficiální archiv a historie Zóny A uvádí deset společných koncertů se Slobodnou Európou v říjnu–listopadu 2004. Tento event je jednou z deseti zastávek; zbývá zpracovat dalších devět. Bez doloženého názvu turné se nezakládá turné entita.
- Kontrola potvrdila event `00047`, profil `00395`, indexy a všechny tři vazby na účinkující. Čítače: band 395, venue 38, event 47, tour 2. Produkční import neproveden.


## Zóna A + Slobodná Európa – deset společných koncertů (říjen–listopad 2004)

- Z oficiálního archivu Zóny A zpracováno všech deset uvedených společných koncertů se Slobodnou Európou: Plzeň 26. 11. (`00047`), Praha 27. 11. (`00048`), Zlín 13. 11. (`00049`), Brno 12. 11. (`00050`), Košice 30. 10. (`00051`), Banská Bystrica 29. 10. (`00052`), Poprad 16. 10. (`00053`), Žilina 15. 10. (`00054`), Nitra 2. 10. (`00055`) a Šaľa 1. 10. (`00056`).
- Založeno osm historických venue `00039`–`00046`; pro Šaľu archiv neuvádí konkrétní místo, proto `venue_id=null`. Využito existující Divadlo Pod lampou `00013`.
- Nové profily účinkujících: R.A.F. `00396`, KSS `00397`, V.P.N. `00398`, Šibenica `00399`. Existující profily podpůrných kapel a hlavních účinkujících byly propojeny se zdrojem.
- Samostatný název společného turné není doložen; turné entita nebyla vytvořena. Zdrojový profil `source_zonaa_slobodna-europa_2004.json` obsahuje archivní a profilové vazby.

## Zóna A – 20. výročí a větev Princovia (2004)

- Event `00057`: oslava 20. výročí Zóny A s původními členy, 24. 9. 2004, Babylon Bratislava; line-up Zóna A `00185`, Slobodná Európa `00051`, Extip `00168` (v archivu Ex Tip), Brickfield `00400`, Princovia `00401`. Vytvořeno venue Babylon `00047`.
- Princovia `00401` doložili první koncert nové trojčlenné sestavy 19. 2. 2004 v pražském Vagonu; vytvořen event `00058` a venue Vagon `00048`.
- Punkgen report popisuje Princovia + Davová Psychóza ve dnech 4.–5. 3. 2004. Vytvořeny eventy `00059` a `00060` a venue Holíčstvo `00049` pro páteční opakování. U čtvrtečního eventu `00059` zůstává město i venue null: nadpis reportu uvádí Svidník/Holíčstvo, ale tělo textu označuje svidnické vystoupení jako páteční opakování a čtvrteční místo neupřesňuje.
- Nové profily: Brickfield `00400` (identita zatím jen částečně doložena), Princovia `00401`. Existující profily Extip, Zóna A, Slobodná Európa a Davová Psychóza aktualizovány.
- Kontrola indexů a vazeb: band 401, venue 49, event 60, tour 2. Produkční import neproveden.



## HNF – rozšíření koncertní sítě a katalogových vazeb (2. 12. 2026)

### Nové koncertní eventy
- `00061` **Přehlídka punkových skupin – Zborná**, 2. 11. 1985. První koncert HNF; přesné venue a další účinkující nejsou doloženi, proto `venue_id:null`.
- `00062` **Punkový parník**, 6. 7. 1985, Praha. Potvrzený program: F.P.B. `00403`, Už jsme doma `00407`, Plexis `00408`, Jogurt BB `00409`. Hluchý telefon byl na pozvánce, ale nedorazil. Akce začala na parníku a pokračovala u přístaviště v Braníku; konkrétní loď ani přesná adresa přístaviště nejsou potvrzeny, venue zůstává null. HNF zde nevystupovali.
- `00063` **Rockfest 87**, 24.–26. 4. 1987, Palác kultury Praha, venue `00050`. Fotografický archiv potvrzuje HNF, F.P.B., Majklův strýček, Modrý tanky `00057`, Radegast `00404` a Zónu A `00185`; jde o doložený výběr fotograficky zachycených kapel, nikoli úplný program.
- `00064` **Rockfest 88 – Tvrdé jádro**, 1. 4. 1988 od 17:00, Malý sál Paláce kultury, venue `00053`. Archivní plakát potvrzuje Radegast, F.P.B., Majklův strýček, VZ, Zónu A, HNF a Už jsme doma. Zkratka VZ je ztotožněna s Visacím zámkem podle oficiálního archivu Zóny A. Záznam zachycuje konkrétní scénu, ne celý třídenní festival.
- `00065` **Rocková bilance 88**, 4. 12. 1988, Velký sál Lucerny, venue `00051`. Zóna A, HNF a Majklův strýček jsou doloženou částí programu; úplný line-up není znám.
- `00066` **Poslední koncert HNF – Žalák**, 11. 12. 1988, Ostrava, venue `00052`. HNF, Masomlejn `00410` a Buřinky II `00411`; Buřinky II zde odehrály první koncert.
- `00067` **HNF – Live Brno-Musilka**, koncertní záznam datovaný rokem 1988, Brno, existující venue Kulturní dům Musilka `00041`. Přesný den zůstává null.

### Nové kapely a místa
- Kapely `00404`–`00411`: Radegast, Majklův strýček, Visací zámek, Už jsme doma, Plexis, Jogurt BB, Masomlejn a Buřinky II. U posledních tří zůstává profil unclassified, dokud nebude ověřena širší identita a historie.
- Místa `00050`–`00053`: Palác kultury, Lucerna – Velký sál, Klub Žalák (vedlejší sál hostince) a Palác kultury – Malý sál. Malý sál a celý Palác kultury jsou odděleny, protože dobový plakát výslovně rozlišuje konkrétní prostor.
- Source profily: `source_hnf_concert_events.json` a `source_hnf_related_band_profiles.json`. U všech nových profilů jsou vyplněny zdroje a důkazní poznámky.

### Otevřené otázky
- Kompletní program Rockfestu 1987: archivní stránka má obrazový program; zatím není ověřen úplný přepis ani konkrétní den setu HNF.
- `Reálný punk kontra reálný hnůj – Live in Pakul '87`: samostatný koncertní záznam; datum a přesná identita místa nejsou doloženy. Neslučovat automaticky s Rockfestem 1987.
- Punkový parník: přesný název parníku a přesná adresa přístaviště v Braníku zůstávají neověřené.
- Zborná: úplný program a konkrétní prostor zatím neznámé.
- Třetí hrana se nyní rozšíří přes Radegast, Majklův strýček, Visací zámek, Masomlejn a Buřinky II; zahraniční koncerty těchto CZ/SK kapel se budou evidovat podle metodiky, samostatné koncertní historie zahraničních kapel se nerozšiřují.

### Kontrola katalogu
- Kapely: 411, poslední ID `00411`.
- Místa: 53, poslední ID `00053`.
- Akce: 67, poslední ID `00067`; nové typové indexy `_index_event_1985.json`, `_index_event_1987.json`, `_index_event_1988.json`.
- Čítače: `band=411`, `venue=53`, `event=67`, `tour=2`.
- Produkční import neproveden; změny zůstávají v `data/seed_priprava/`.

## HNF – třetí hrana přes Masomlejn a Buřinky (2. 12. 2026)

- Masomlejn 00410 byl doplněn z profilu České televize BIGBÍT: vznik v Havířově 1986, členové, styl crazy punk/hardcore, nahrávky a koncertní vazby. Zapsány samostatné záznamy 00068 (video koncertu v Brankách u Valmezu, 1986; den a prostor neznámé), 00069 (Mixuláš 86 v S-klubu Olomouc, konec 1986; přesný den neznámý) a 00070 (Live 89, 25. 4. 1989; město a venue zůstávají neznámé).
- U Masomlejnu existuje nevyřešený rozpor v pořadí koncertních záznamů: ČT označuje Mixuláš v S-klubu za koncertní premiéru, zároveň ale archivuje video z „1. koncertu“ v Brankách. Obě události zůstávají oddělené; žádné pořadí není odhadnuto.
- Buřinky II 00411 jsou nově doloženy jako ostravská kapela vzniklá na konci roku 1987 pod názvem Knedlík vzor 58. Před prvním koncertem 11. 12. 1988 v Žaláku se přejmenovaly na Buřinky II; před vystoupením přijaly zpěváka Rosťu Petříka. Druhý koncert se konal na jaře 1989 v Dolní Lhotě; event 00071 má datum null a období jaro 1989.
- Historická etapa pod názvem Buřinky III má samostatný profil 00412, sdílené identity_id=00411. Oficiální web uvádí přejmenování kolem roku 2006, poslední koncert pro Libora Smejkala 9. 11. 2019 a návrat názvu Buřinky II po obnovení 25. 1. 2025.
- Nové místo 00054: S-klub Olomouc, současná adresa 17. listopadu 43. ČT potvrzuje koncert Masomlejnu na Mixuláši v S-klubu na konci 1986; historická adresa roku 1986 nebyla samostatně ověřena.
- Nové indexy: _index_event_1986.json (eventy 00068–00069) a _index_event_1989.json (eventy 00070–00071). Čítače nyní band=412, venue=54, event=71, tour=2.
- Třetí hrana je nyní doložena: HNF → Žalák 1988 → Masomlejn → Live 89 a HNF → Žalák 1988 → Buřinky II → Dolní Lhota 1989. Produkční import neproveden.

## HNF – rozšíření třetí hrany přes Radegast, Visací zámek, Už jsme doma a Majklův strýček (2. 12. 2026)

- Radegast `00404` → `00072` krajské kolo Rockfestu v Ostravě (prosinec 1987). ČT potvrzuje město, období a postup do pražského finále; přesný den, sál a další line-up nejsou známy.
- Visací zámek `00406` → `00073` první ostravský koncert v klubu Žalák před Mikulášem 1988. Přesný den a další účinkující nejsou doloženi.
- Už jsme doma `00407` → `00074` ilegální Koncert straněných skupin v Teplicích po Punkovém parníku 1985. UJD je doloženo jako pořadatel; účast jako vystupující kapely není potvrzena a proto je v eventu vedeno pouze v roli organizer.
- Majklův strýček `00405` → `00075` koncert v brněnském klubu Rubín v březnu 1988, jehož záznam vyšel jako LP Live Brno 1988 (PHR Records, vydáno 24. 4. 2022). Hostující dechová sekce u skladby Světlo zahrnovala členy Už jsme doma a Extempore; obě kapely nejsou vedeny jako samostatní účinkující celého koncertu.
- Majklův strýček → `00076` vystoupení U Zlatého melouna 26. 3. 1988 a → `00077` letní scéna PKOJF v Holešovicích 24. 6. 1988. Obě vystoupení jsou doložena citací hlášení StB v akademické studii.
- Majklův strýček → `00078` plánovaný koncert ve smíchovském Futuru 23. 11. 1988. Záznam StB potvrzuje pouze plán; event_status je unknown a status účasti listed_as_planned. Není započítán jako odehraný koncert a venue není spojeno s dnešním Futurum Music Bar bez potvrzení identity prostoru.
- Nová místa `00055`–`00057`: klub Rubín Brno, Zlatý meloun – klub v Michalské ulici a letní scéna PKOJF v Holešovicích. U Rubínu a PKOJF zůstává přesná adresa neznámá; u Zlatého melouna je ověřena pouze Michalská ulice bez čísla domu.
- Nové eventy `00072`–`00078` jsou indexovány do let 1985, 1987 a 1988. Čítače nyní band=412, venue=57, event=78, tour=2. Produkční import neproveden.


## Rockfest 87 – laureáti a další návazné profily (2. 12. 2026)

ČT24 zveřejnila reportáž z posledního dne Rockfestu 1987 (26. 4. 1987) a jmenovala laureáty Buty, Z kopce, Laura a její tygři, Titanic, Betula Pendula, Hudba Praha a Precedens. Tito účastníci byli doplněni do eventu 00063; přesný den a čas jejich setů zůstávají neznámé. Založeny profily Z kopce 00413, Laura a její tygři 00414, Titanic 00415, Betula Pendula 00416, Hudba Praha 00417, Precedens 00418, Tři sestry 00419, Jasná Páka 00420 a Minimální orchestr 00421. Hudba Praha a Jasná Páka sdílejí identity_id 00417; samostatné veřejné názvové etapy nejsou sloučeny. Minimální orchestr je třetí hranou přes Betula Pendula. Rockfest 88 (event 00064) byl rozšířen na festivalový celek 1.–3. 4. 1988; program Tvrdé jádro z Malého sálu 1. 4. v 17:00 je zachován v stage_programs. Tři sestry a Masomlejn jsou potvrzeni jako účastníci Rockfestu 88, ale jejich scéna není určena.


Třetí hrana přes záznamy: Z kopce `00413` → split album Ještě pořád tady je naděje II (1992) → Ošklid `00422`. Ošklid je zatím veden pouze jako spoluinterpret alba; město, období činnosti a další samostatná tvorba nejsou ověřeny.


Další třetí hrany koncertní historie: Laura a její tygři `00414` → první koncert v Mostě 15. 1. 1986 (`00079`); Hudba Praha `00417` → první vystoupení v Junior klubu Na Chmelnici v květnu 1984 (`00080`); Precedens `00418` → první koncert v dubnu 1982 (`00081`). Založena místa Junior klub Na Chmelnici `00058` (historická adresa Koněvova 219) a Neprakta klub `00059` (historická adresa zatím neověřena; první koncert Laury není automaticky přiřazen Nepraktě).


Precedens `00418`: vedle prvního koncertu v dubnu 1982 (`00081`) je doložen také koncert v Brně v prosinci 1982 (`00082`), z něhož se zachovaly nahrávky nejstarších písní; ty vyšly v kompletním CD vydání Co nám zbejvá v roce 2013.


Tři sestry `00419` → první oficiální koncert v Klubu 001 na Strahově na jaře 1986 (`00083`); soukromý večírek Hollywood I v létě 1985 není veřejným koncertem. Založena venue Klub 001 Strahov `00060`, odlišná od Klubu 007. Přes Tři sestry jsou na třetí hraně doplněny předchozí kapely/projekty Spálená Tlumivka `00423` a Traktor `00424`.


Radegast `00404` → koncerty v roce 1985: Valašské Meziříčí `00084`, Havířov `00085` a Stará Lysá `00086`. ČT BIGBÍT potvrzuje všechna tři města po návratu bubeníka na jaře 1985; přesné dny a venue nejsou uvedeny.


## 2. 12. 2026 – větev P.V.A.

Výchozí kapela: P.V.A. `00061`, Plzeň, punk rock. Hloubka maximálně 3 hrany. Předchozí aktivní větev HNF je pozastavena, její záznamy zůstávají zachovány.

### Zpracované festivaly a propojení

- **PUNKOVÝ ŽNĚ vol.3** – 9. 5. 2026, Letní parket Žerovice, event `00087`, venue `00061`. Program: Bijolit `00425`, P.V.A. `00061`, Drtimosaz `00427`, Falešný obvinění `00426`, Indiánská rezervace `00428`, Čtyřlístek `00432`, KT Bandits `00430`, D.B.H! `00431` a Švagrův punk `00429`. Bandzone uvádí žánry a domovská města kapel; Plzeňská hudba potvrzuje časový rámec 12:00–22:00.
- **Něcobraní 2026** – 20. 6. 2026, Hostinec Pod Kopcem, Plzeň-Božkov, event `00088`, venue `00062`. Hudební program: Zdeněk Bína `00433`, Faith Is More `00434`, Sebevrány `00435`, Brighter Days `00436`, P.V.A. `00061` a Extensia `00437`. Městský kalendář uvádí začátek v 16:00, vstupné 399 Kč a adresu Božkovské náměstí 101/18. Divadelní společnost DIPOLD je zmíněna v popisu, nikoli v seznamu hudebních kapel.
- Aktualizován profil P.V.A. o současnou sestavu uváděnou Bandzone (Majkl, Kochy, Přemek) a doložená vydání Masopust s P.V.A. (2016), 25 let Prasat Vyšší Autority (2020) a Pět Vohranejch Akordů (2021).
- Nový zdrojový profil: `source_pva_concert_branch_2026.json`.

### Další krok

Projít celý archiv P.V.A. na Plzeňské hudbě (koncerty 2010–2026 a festivaly 2010–2026), ověřovat úplné programy, deduplikovat proti stávajícím ročním indexům, doplňovat profily účinkujících a samostatná fyzická místa. Následně otevřít třetí hranu přes nové prioritní punkové kapely. Produkční import neproveden.


Třetí hrana P.V.A. `00061` → PUNKOVÝ ŽNĚ vol.3 `00087` → Drtimosaz `00427` → Festival na ulici 2026 – Drtimosaz `00089` na Náplavce U Ježíška `00063` v Plzni (16. 8. 2026, 19:00–20:00). Profil Drtimosaz doplněn o vznik v lednu 2004, personální historii a devět vydání 2004–2024. Samostatný source profil rozšířen o Bandzone historii, koncert a městský profil venue.


### Archiv P.V.A. – odehrané koncerty 2025

Zdrojový archiv Plzeňské hudby potvrzuje sedm odehraných koncertů P.V.A. v roce 2025; zapsány eventy `00090`–`00096`:

- 25. 1. – Restaurace (Loza), Loza; Arbes, P.V.A., Snail; začátek 20:00.
- 1. 3. – Restaurace V Háji, Plzeň-Bílá Hora; Antabus, Bradavice, Játro, P.V.A., Spheres; 18:00.
- 25. 4. – U Šípků, Horní Bělá; Antabus, Arbes, P.V.A.; 20:00.
- 16. 5. – Falcon Club, Klatovy; Bijolit, P.V.A., Znouzectnost; 20:00.
- 20. 6. – Pijavice koupaliště, Kaznějov; Antabus, Arbes, P.V.A.; 17:00.
- 13. 12. – URBEX Club, Plzeň; Bloody Mary, Bouchací šrouby, Bradavice, D.B.H!, Johnny Service, Na ToSeRePes, P.V.A., Pouliční ponoški, Přestupková komise, Špuntqaně; 16:00.
- 20. 12. – Nostalgická putyka Bonn, Plzeň-Zruč; Antabus, P.V.A.; 20:00.

Založeno 12 nových profilů účinkujících `00438`–`00449` (Antabus, Arbes, Snail, Játro, Spheres, Bloody Mary, Bouchací šrouby, Johnny Service, Na ToSeRePes, Pouliční ponoški, Přestupková komise, Špuntqaně) a 7 venue `00064`–`00070`. U míst nebyly doplňovány adresy, které katalogový zdroj neuvádí. Source profil: `source_pva_archive_concerts_2025.json`. Archiv uvádí, že jde o odehrané koncerty; pořadatelství nepřisuzuje sám sobě.

Další krok: ověřit tři festivaly P.V.A. z roku 2025 – Raven Fest, Měcholupské dunění a Setkání pod rokycanskou věží – přes detailní programy.


### Archiv P.V.A. – koncerty a festivaly 2025

**Odehrané koncerty** – založeny eventy `00090`–`00096`:
- 25. 1. – Restaurace (Loza), Loza; Arbes, P.V.A., Snail; 20:00.
- 1. 3. – Restaurace V Háji, Plzeň-Bílá Hora; Antabus, Bradavice, Játro, P.V.A., Spheres; 18:00.
- 25. 4. – U Šípků, Horní Bělá; Antabus, Arbes, P.V.A.; 20:00.
- 16. 5. – Falcon Club, Klatovy; Bijolit, P.V.A., Znouzectnost; 20:00.
- 20. 6. – Pijavice koupaliště, Kaznějov; Antabus, Arbes, P.V.A.; 17:00.
- 13. 12. – URBEX Club, Plzeň; Bloody Mary, Bouchací šrouby, Bradavice, D.B.H!, Johnny Service, Na ToSeRePes, P.V.A., Pouliční ponoški, Přestupková komise, Špuntqaně; 16:00.
- 20. 12. – Nostalgická putyka Bonn, Plzeň-Zruč; Antabus, P.V.A.; 20:00.

**Festivaly** – založeny eventy `00097`–`00099` podle detailních programů:
- Raven Fest 2025, 24.–26. 7., Pivovar Raven, Plzeň; P.V.A. 26. 7. v 15:30; deset účinkujících.
- Měcholupské dunění, 16.–17. 8., Pergola, Měcholupy; P.V.A. 16. 8.; pět účinkujících, set time neuveden, vstupné 300 Kč.
- Setkání pod rokycanskou věží 2025, 19.–20. 9., U Pardála, Rokycany; P.V.A. 20. 9. v 19:10; jedenáct účinkujících.

Doplněno 22 profilů účinkujících `00450`–`00471` a 3 místa `00071`–`00073`. U Benjaming´s Clan byl vytvořen samostatný profil; neztotožňovat jej s Benjaming Band `00182`. U Znouzectnosti v koncertu `00093` je použita kanonická vazba na bohatší profil `00009` (`band-znouzectnost-cz`), nikoli stručný duplicitní profil `00244`. Source profily: `source_pva_archive_concerts_2025.json`, `source_pva_festivals_2025.json`.

**Další krok:** starší koncerty P.V.A. 2010–2024, začít obdobím 2010–2013; následně festivaly 2010–2024.


### Archiv P.V.A. – koncerty 2010–2011

Zapsáno osm koncertů z archivu Plzeňské hudby:
- `00100` – 11. 9. 2010, Areál ZŠ Podmostní, Plzeň; Adult Misery (AM), P.V.A., Taras Bullba; 20:00.
- `00101` – 27. 10. 2010, Coffee shop, Nepomuk; P.V.A.; 21:00.
- `00102` – 29. 1. 2011, Watt Music Club, Plzeň; Adolpho, Infuzze, P.V.A., Taras Bullba; 21:00.
- `00103` – 23. 4. 2011, Watt Music Club, Plzeň; A bude hůř, Delusion, Košutka Hills, Oběti doby, P.V.A., Zputnik, Žádnej strach; 20:00.
- `00104` – 27. 8. 2011, Skatepark Lipky, Horažďovice; Muerta Mente, P.V.A., Snail; 17:00; archivní poznámka Babí léto 6.
- `00105` – 27. 9. 2011, U Mrože, Plzeň; P.V.A., Taras Bullba; 19:00.
- `00106` – 1. 10. 2011, Divadlo pod lampou, Plzeň; P.V.A., SAS, Vyčůrat a spát; 21:00.
- `00107` – 27. 10. 2011, Coffee shop, Nepomuk; P.V.A.; 21:00.

Doplněno 8 profilů kapel `00472`–`00479` a 5 míst `00074`–`00078`. Profil Adolpho `00462` byl doplněn o world music a Plzeň podle jeho profilu v katalogu. **Žádnej strach** `00479` je samostatná kapela a nesmí být sloučena se **Žádnej stres** `00028`. Roční indexy: `_index_event_2010.json` a `_index_event_2011.json`. Source profil: `source_pva_archive_concerts_2010_2011.json`.

Další krok: koncerty P.V.A. 2012–2013 (`7. 1. 2012`, `28. 4. 2012`, `12. 10. 2012`, `3. 5. 2013`, `26. 10. 2013`).


### Archiv P.V.A. – koncerty 2012–2013

Doplněno pět koncertů:
- `00108` – 7. 1. 2012, Watt Music Club, Plzeň; P.V.A., Vyčůrat a spát, Zputnik; 20:30.
- `00109` – 28. 4. 2012, Watt Music Club, Plzeň; Inseminační stanice, P.V.A., Siláž, Sociální teror; 20:00, vstupné 80 Kč.
- `00110` – 12. 10. 2012, Divadlo pod lampou, Plzeň; Kohout plaší smrt, P.V.A., Sociální teror, Žádnej strach; 20:00, vstupné 100 Kč.
- `00111` – 3. 5. 2013, Divadlo pod lampou, Plzeň; Adolpho, Inseminační stanice, P.V.A., Ucházím; 20:00, vstupné 100 Kč.
- `00112` – 26. 10. 2013, Vinárna pod věží, Horažďovice; Děti chaosu, Kohout plaší smrt, P.V.A., Taras Bullba; 20:00, vstupné 60 Kč.

Doplněno pět kapelních profilů `00480`–`00484` a místo Vinárna pod věží `00079`, Kalikovák `00080`, Pivnice Husovka `00081`, Černý orel `00082`, Černý kafe `00083`, Pohoda Music Club `00084`, RH bar `00085`, Club Mrtvej kostelník `00086`, Music Club Carlos `00087`, Kulturní dům Hadačka `00088`, Hostinec Pankrác u Nýřan `00089`. Roční indexy: `_index_event_2012.json` a `_index_event_2013.json`. Source profil: `source_pva_archive_concerts_2012_2013.json`.

Další krok: koncerty P.V.A. 2016–2024 a poté kontrola úplnosti festivalového archivu 2010–2024.


### Archiv P.V.A. – koncerty 2016–2017

Doplněno pět koncertů:
- `00113` – 29. 6. 2016, Kalikovák, Plzeň; Dominik Kotyza, P.V.A., Positive Mind, Znouzectnost, Zoey; 20:00, vstupné 120 Kč; křest CD P.V.A.
- `00114` – 21. 10. 2016, Pivnice Husovka, Plzeň; Adult Misery, Budulínek, Dukla Vozovna, P.V.A., Rambanbám, Volant; 20:00; Plzeňská noc.
- `00115` – 25. 11. 2016, Černý orel, Horažďovice; Adolpho, Dominik Kotyza, P.V.A.; 20:00; vstupné dobrovolné.
- `00116` – 10. 2. 2017, Divadlo pod lampou, Plzeň; Kohout plaší smrt, Leniwiec, P.V.A.; 20:00; předprodej 120 Kč / na místě 150 Kč.
- `00117` – 6. 10. 2017, Divadlo pod lampou, Plzeň; Adolpho, P.V.A., Rough Religion, Sisus Ralsis; 20:00, vstupné 90 Kč.

Doplněno 7 profilů `00485`–`00491` a tři místa `00080`–`00082`; profily Budulínek `00468` a Sisus Ralsis `00463` doplněny o ověřený žánr a původ. Volant je propojen přes podrobnější profil `00252`. Roční indexy `_index_event_2016.json` a `_index_event_2017.json`. Source profil: `source_pva_archive_concerts_2016_2017.json`. Kontrola potvrdila všechny kapelní a venue reference.

Další krok: koncerty P.V.A. 2018–2024.


### Archiv P.V.A. – koncerty 2018–2019

Doplněno osm koncertů:
- `00118` – 9. 3. 2018, Černý kafe, Horažďovice; Adolpho, P.V.A., Sisus Ralsis; 20:00, vstupné 80 Kč.
- `00119` – 10. 3. 2018, Pohoda Music Club, Plzeň; Adolpho, P.V.A., Sisus Ralsis; 20:00.
- `00120` – 21. 4. 2018, RH bar, Žihle; Adolpho, Dominik Kotyza, P.V.A., Ukulele Jack; 20:00.
- `00121` – 21. 9. 2018, Pohoda Music Club, Plzeň; Dva gramy v mrazáku, Lister, P.V.A.; 18:00, vstupné dobrovolné.
- `00122` – 15. 6. 2019, Club Mrtvej kostelník, Plzeň; P.V.A., Ramones Plzeň; 20:00.
- `00123` – 12. 7. 2019, Music Club Carlos, Starý Plzenec; A.D.Z., P.V.A.; 18:00.
- `00124` – 26. 10. 2019, Kulturní dům, Hadačka; Arbes, Morgiana Project, P.V.A.; 20:00.
- `00125` – 14. 12. 2019, Hostinec, Pankrác u Nýřan; Do řady!, N.V.Ú., P.V.A., S.A.S., T.B.N.; 20:00.

Doplněno 10 profilů `00492`–`00501` a sedm míst `00083`–`00089`. Roční indexy `_index_event_2018.json` a `_index_event_2019.json`; source profil `source_pva_archive_concerts_2018_2019.json`. Kontrola potvrdila všechny kapelní a venue reference.

Další krok: koncerty P.V.A. 2020–2024.


### P.V.A. → Nízká úroveň – koncertní archiv 2020, pokračování (2. 12. 2026)

V hloubce 3 byly z archivu Nízké úrovně zapsány čtyři další odehrané koncerty:
- Event 00139 – 20. 6. 2020, Myslivna, Hradec u Stoda, 19:00: Nízká úroveň, S.A.S., T.B.N. Potvrzeno archivy Nízké úrovně, S.A.S. a místa Myslivna.
- Event 00140 – 31. 7. 2020, Košutka, házenkářské hřiště, Plzeň, 19:00, vstup zdarma: Nízká úroveň. Potvrzeno archivem kapely a archivem místa.
- Event 00141 – 21. 8. 2020, Sportkemp, Kralovice, 20:00: Chuť, Nízká úroveň. Potvrzeno archivy obou kapel a místa.
- Event 00142 – 20. 9. 2020, Kavárna U Ježíška, Plzeň, 18:00, vstup zdarma: Nízká úroveň. Potvrzeno archivem kapely a archivem místa.

Nová místa: Myslivna 00094, Košutka – házenkářské hřiště 00095, Sportkemp 00096 a Kavárna U Ježíška 00097. Přesné adresy nebyly v použitých zdrojích doloženy a zůstávají null. Všechny kapely měly existující profily; doplněny jejich zdrojové vazby. Source profil: `source_pva_branch_nizka-uroven_2020.json`. Aktualizovány indexy eventů 2020 a míst, čítače a aktivní checkpoint. Indexované počty: 505 kapel, 97 míst, 131 akcí, 2 turné; poslední ID eventu 00142, venue 00097. Produkční import neproveden; záznamy pending.

Otevřené: archiv Nízké úrovně dále uvádí koncerty 7. 3., 3. 7., 24. 7. a 25. 7. 2020. Termín 14. 8. 2020 je nejednoznačný: archiv Nízké úrovně uvádí Easy Riders + Nízká úroveň v Hospůdce U Jána od 18:00, zatímco event 00127 eviduje P.V.A. + Důležitou in Formaci v Depu 2015 od 19:00. Zatím se nevytváří druhý event ani nemění event 00127; nejprve je nutné ověřit, zda šlo o dvě samostatná vystoupení.

Další krok: dokončit zbylé koncerty Nízké úrovně z roku 2020 (7. 3., 3. 7., 24. 7. a 25. 7.), prověřit kolizi 14. 8., pokračovat archivem 2021–2024 a poté projít festivalové seznamy P.V.A. 2010–2024.


### P.V.A. → Nízká úroveň – dokončení koncertního archivu 2020 (2. 12. 2026)

Doplněno pět dosud neevidovaných odehraných koncertů z archivu Nízké úrovně a křížově ověřených archivů dalších účinkujících nebo míst:
- Event `00147` – 7. 3. 2020, Club Mrtvej kostelník, Plzeň, 20:00, vstupné 150 Kč; Easy Riders a Nízká úroveň.
- Event `00148` – 3. 7. 2020, Depo 2015, Plzeň, 19:00; Nízká úroveň a Pesopír.
- Event `00149` – 24. 7. 2020, parket pod hradem, Vlčtejn, 18:00; Inekafe, Nízká úroveň a SP-25.
- Event `00150` – 25. 7. 2020, letní kino, Hrádek u Rokycan, 17:00, vstup zdarma; Důležitá in Formace, Nízká úroveň, P.U.M. a Soukromey pozemek.
- Event `00151` – 14. 8. 2020, Hospůdka U Jána, Plzeň, 18:00; Easy Riders a Nízká úroveň.

Kolize 14. 8. 2020 je vyřešena jako dvě samostatné akce: event `00127` zůstává koncertem P.V.A. a Důležité in Formace v Depu 2015 od 19:00; nový event `00151` je koncert Easy Riders a Nízké úrovně v Hospůdce U Jána od 18:00. Obě akce mají odlišné místo i line-up a Hospůdka U Jána má samostatný archiv, který druhý koncert potvrzuje. Event `00127` nebyl měněn.

Nové profily kapel: Easy Riders `00520`, Pesopír `00521`, Inekafe `00522`, SP-25 `00523` a Soukromey pozemek `00524`. U SP-25 je zachována doložená návaznost na název Septic People; Inekafe je slovenská prioritní punková kapela, Soukromey pozemek česká prioritní punková kapela. Jejich samostatné koncertní historie se v této třetí hraně dále nerozvíjejí.

Nová místa: Parket pod hradem, Vlčtejn `00102`; Letní kino, Hrádek u Rokycan `00103`; Hospůdka U Jána, Plzeň `00104`. U všech zůstává přesná adresa/GPS null, protože nebyla ověřena.

Source profil `source_pva_branch_nizka-uroven_2020.json` byl rozšířen o archivní stránky kapel a míst a vazby na všech pět nových eventů. Aktualizovány profily, typové indexy, čítače a tento checkpoint. Nové indexované počty: 518 kapel, 104 míst, 140 akcí a 2 turné; čítače posledních ID: band 00524, venue 00104, event 00152, tour 00002. Produkční import neproveden.

Další krok: pokračovat koncertní historií Nízké úrovně v letech 2021–2024, deduplikovat ji proti existujícím eventům 00126–00151 a následně prověřit festivalové archivy P.V.A. 2010–2024. Nové prioritní kořeny Inekafe a Soukromey pozemek zařadit do fronty po dokončení této větve.


## Staré pušky 00049 → Barrák Music Club, 15. 2. 2025 (2. 12. 2026)

- Z oficiálního archivu Barrák Music Clubu doplněn koncert **Staré pušky, Krang, Dafy and the Rafters**, sobota 15. 2. 2025, začátek 19:00, Barrák Music Club, Ostrava.
- Nový event `00152`, roční index `_index_event_2025.json`; použita existující venue Barrák Music Club `00098`.
- Nový úplný profil Krang `00519`: česká čtyřčlenná skatepunková kapela z Valašska, vznik 2015, členové Dan, Henny, Stanley a Gabo; doplněna čtyři studiová alba 2015–2024. Dafy and the Rafters `00113` a Staré pušky `00049` zůstávají existujícími profily.
- Source profil `source_stare_pusky_network_2026.json` rozšířen o archiv Barráku a profil Krang na SoundCzech. Aktualizovány profily Starých pušek a Dafy and the Rafters, oba typové indexy a čítače.
- Hloubka: Staré pušky → koncert → Krang / Dafy and the Rafters (3 hrany). Historie těchto účinkujících se v této větvi dále nerozvíjí.
- Event i nový profil zůstávají `pending`. Produkční import neproveden.

Další krok: pokračovat archivními a oficiálními koncertními zdroji Starých pušek v letech 2024–2025; zvlášť rozpracovat potvrzené zastávky STARÝ NEŽ tour 2025 a úplný program Staré pušky festivalu 2025.

### P.V.A. → Nízká úroveň – koncertní archiv 2021 (2. 12. 2026)

Z archivu Nízké úrovně bylo ověřeno 11 koncertních záznamů roku 2021. Deset dosud neevidovaných akcí bylo založeno jako eventy `00153`–`00162`; koncert 21. 8. 2021 v U Pardála již existoval jako event `00129`, proto byl pouze doplněn nezávislý zdroj z archivu Nízké úrovně.

Nové eventy:
- `00153` – 11. 6. 2021, Pod parou, Malesice, 19:30, vstupné dobrovolné; Nízká úroveň.
- `00154` – 26. 6. 2021, U Pardála, Rokycany, 16:30; Budulínek, E!E, Nízká úroveň, Sex Deviants, Strakator.
- `00155` – 2. 7. 2021, Myslivna, Hradec u Stoda, 19:00; Nízká úroveň, T.B.N.
- `00156` – 24. 7. 2021, letní kino, Hrádek u Rokycan, 17:00, vstupné 100 Kč; Nízká úroveň, Píchlá duše, Sex Deviants, Volant.
- `00157` – 13. 8. 2021, Hospůdka U Vodníka, Tachov, 17:00, vstupné 180/250 Kč; Nirvana tribute - In The Name Of Cobain, Nízká úroveň, The New Morning.
- `00158` – 10. 9. 2021, Pod parou, Malesice, 19:30; Civilní obrana, Nízká úroveň.
- `00159` – 25. 9. 2021, kulturní dům, Volduchy, 16:00; benefiční Koncert pro Natálku vol.2 s osmi kapelami.
- `00160` – 15. 10. 2021, Stodola Music Club & Bowling, Přeštice, 21:00; Civilní obrana, Nízká úroveň.
- `00161` – 5. 11. 2021, Na Střelnici, Rokycany, 19:00, vstupné 130 Kč; Do Konce?, Futro, Nízká úroveň.
- `00162` – 6. 11. 2021, Penzion u Laury, Rabštejn nad Střelou, 20:00; Nízká úroveň.

Stávající event `00129` z 21. 8. 2021 zůstává jediným záznamem koncertu Kullt Sklla, Nízké úrovně, P.V.A. a Zputnik v U Pardála. Byl doplněn o druhý zdroj; duplicita nevznikla.

Nové kapely: Strakator `00525`, Píchlá duše `00526`, Nirvana tribute - In The Name Of Cobain `00527`, The New Morning `00528`, Civilní obrana `00529`, Crossed Fingers `00530`, Don´t panic `00531`, Stamp Out System `00532`, Futro `00533`. Nová místa: Pod parou, Malesice `00105`; Hospůdka U Vodníka, Tachov `00106`; kulturní dům, Volduchy `00107`; Stodola Music Club & Bowling, Přeštice `00108`; Na Střelnici, Rokycany `00109`; Penzion u Laury, Rabštejn nad Střelou `00110`. Přesné adresy/GPS nebyly ověřeny a zůstávají null.

Volant je propojen na stávající profil `00252`; v databázi zůstává starší duplicitní profil `00058`, ale nový záznam ani sloučení nebylo provedeno. Všechny nové koncerty a místa jsou propojeny přes zdrojový profil `source_pva_branch_nizka-uroven_2021.json`. Aktualizovány indexy, čítače a profily. Indexované počty: 527 kapel, 110 míst, 150 akcí a 2 turné; čítače posledních ID: band `00533`, venue `00110`, event `00162`, tour `00002`. Produkční import neproveden.

Další krok: pokračovat koncerty Nízké úrovně v letech 2022–2024 a festivalovými sestavami 2021–2024. Při dalším průchodu ověřit, zda existující duplicita profilu Volant `00058` / `00252` vyžaduje sloučení, a samostatné prioritní kapely z třetí hrany zařadit do fronty po dokončení větve P.V.A.


## F.O.S.GEN. / Fosgen – doplňující historická identita (2. 12. 2026)

Při pokračování výzkumu pražské kapely Fosgen `00514` byl nalezen samostatný historický polský soubor **SOS Fosgen / Der Sos Fosgen z Otwocku**. Oficiální Powiatowy Młodzieżowy Dom Kultury v Otwocku uvádí, že skupina je s městem spojena od svého vzniku v roce 1984; v prosinci 2026 se vrací na scénu PMDK po jedenáctileté přestávce. Polský historický index uvádí varianty „SOS Fosgen aka Der Sos Fosgen (Otwock)“ a archiv raritních punkových nahrávek eviduje „DER SOS FOSGEN – demo 86 Jarocin tape“.

Zásadní dobový doklad: `Mašurkovské podzemné 1–87` v reportáži z Jarocinu uvádí vystoupení DER SOS FOSGEN a výslovně dodává „ani nevím jak se líbila pražskému jmenovci“. Tato formulace potvrzuje, že autoři v roce 1987 rozlišovali kapelu DER SOS FOSGEN od dalšího pražského jmenovce. Identita tohoto pražského souboru není v článku určena.

Závěr pro deduplikaci: (1) SOS Fosgen / Der Sos Fosgen, Otwock, založený 1984, je samostatná historická polská kapela; (2) dobový pražský jmenovec z 80. let je zatím neidentifikovaná samostatná stopa; (3) současný pražský Fosgen / F.O.S.GEN. `00514` vznikl podle uživatelského podkladu na přelomu 2022/2023. Tyto identity se neslučují. Polská kapela nebyla založena jako samostatný CZ/SK seed profil, protože je mimo geografický rozsah hlavního katalogu; její důkazní odkazy jsou připojeny k poznámkám a source profilu `source_fosgen_profile.json`.

Zdroje:
- https://files.scriptum.cz/scriptum/masurkovske-podzemne/masurkovske-podzemne_1987_01_ocr.pdf#page=6 – dobová zmínka o Der Sos Fosgen a pražském jmenovci.
- https://pmdk-otwock.pl/ – oficiální informace o SOS Fosgen, Otwock, vznik 1984.
- https://www.przegladotwocki.pl/wydarzenie/1653,koncert-zespolu-sos-fosgen-w-pmdk-w-otwocku – potvrzení vazby na Otwock od roku 1984.
- https://punkoirarerecording.net/ – archivní stopa demo 86 Jarocin tape.
- https://independentzambrow.blogspot.com/2026/07/index-zespoow-o-o-p-q-r-s-s.html – polský index názvových variant a města Otwock.

Další krok: pokusit se identifikovat pražského jmenovce z 80. let v českých dobových fanzinech a koncertních soupisech; samostatně dohledat první koncerty současného F.O.S.GEN. z roku 2023 a skeny/obsah čísel 2 a 10 fanzinu The Punkavec. Hloubka větve F.O.S.GEN. zůstává nejvýše 2 hrany. Produkční import neproveden.


## F.O.S.GEN. 00514 – koncertní historie od roku vzniku (2. 12. 2026)

### Časová kontrola identity

- Profil `00514` je současná pražská kapela vzniklá na přelomu 2022/2023; první koncerty jsou podle uživatelského podkladu z roku 2023.
- **Tvrdá časová hranice:** žádná akce do 31. 12. 2022 nemůže být koncertem této identity. Historické výskyty Fosgen/Der Sos Fosgen z 80. let se nesmí připojit k profilu `00514`. Koncertní záznamy 2023+ vyžadují doloženou vazbu na současnou kapelu.
- Prohledány koncertní archivy Punkgen 2024 a 2025, cílené dotazy na první koncert 2023, a kandidátní akce 2025–2026. V dostupném archivu Punkgen 2024 nebyl nalezen žádný záznam F.O.S.GEN.; to není důkaz, že kapela v roce 2024 nekoncertovala.

### Nově dohledané koncertní kandidáty

1. **7. 11. 2025 – Žlutý pes, Pardubice:** Punkgen uvádí Davovou psychózu a F.O.S.GEN. jako program koncertu. Zatím jde o koncertní listing; nebylo nalezeno post-event potvrzení odehrání ani úplný časový program. Venue zatím nevytvářet bez dalšího ověření detailu a adresy.
2. **15. 11. 2025 – Hospoda Brouk, Praha:** Bandzone uvádí F.O.S.GEN. 19:45–20:15 v programu s Fogi & S. P., Antistress, Interpunkce a Riot Chaos; popis uvádí zimní tour a novou sestavu. Listing potvrzuje plánovaný program, nikoli samostatně skutečné odehrání.
3. **21. 2. 2026 – Bajkazyl, Hradec Králové:** Bandzone a Darkzin uvádějí F.O.S.GEN. v programu společně s Nátěrovou Hmotou a The Peacemakers, začátek 20:00; adresa Československé armády 216/41. Dva nezávislé programové zdroje, ale zatím bez post-event reportu.
4. **23. 5. 2026 – JelenFest Open Air, areál hostince U Jelena, Mimoň:** městský zpravodajský dokument uvádí datum, začátek 14:00, F.O.S.GEN. a další programové kapely J.T.N, ASO-NAGA, Továrna na Absolutno, RV-4, Duše, Roztrhlej děda a Osliz. Oznámený program, nikoli potvrzení odehrání.
5. **5. 6. 2026 – Narozeninoví Marvini v Motole:** Hapsy přebírá facebookovou událost pořadatele V.T. Marvin; uvádí F.O.S.GEN. jako společně vystupující kapelu, 19:00, areál bývalého kempu u restaurace Železná Panna, Plzeňská 279, Praha 5. Zatím sekundární agregace původní události, bez post-event potvrzení.
6. **14.–15. 8. 2026 – Vzdor Fest XII., Výletiště u Zrzávky, Hostašovice:** F.O.S.GEN. je v sobotním programu uvedena ve Fobiazine, Bandzone a Czechcore; celý vícedenní festivalový program obsahuje také další kapely. Více shodných programových zdrojů, ale post-event doklad konkrétního setu F.O.S.GEN. nebyl nalezen.
7. **6. 11. 2026 – Last Fuck Off System Generator Party, F O S GEN, Ostrava:** Vikendo uvádí F.O.S.GEN. a Duck, BackFlippingDog a Deafect. Text oznamuje přestávku kapely minimálně na rok. Zatím listing akce; nezaměňovat název prostoru F O S GEN za ověřený název venue bez dalšího zjištění.

### Zdroje nového průchodu

- https://punkgen.sk/koncerty.php?year=2024 – archiv koncertů 2024; v dostupném obsahu nebyl F.O.S.GEN. nalezen.
- https://punkgen.sk/koncerty.php?year=2025 – koncertní listing 7. 11. 2025 Pardubice.
- https://bandzone.cz/koncert/557181-praha-hospoda-brouk-fuck-off-system-generator-tour – listing 15. 11. 2025, čas setu a sestava.
- https://bandzone.cz/koncert/558758-2026-02-21-thepeacemakers-bajkazyl-hradec-kralove – listing 21. 2. 2026, kompletní trojice kapel a místo.
- https://www.darkzin.cz/archiv-probehlych-akci/punk-rock-night-hradec-kralove-2026/ – nezávislý soupis Punk Rock Night 2026.
- https://www.mestomimon.cz/modules/file_storage/download.php?file=06765610%7C4013&inline=1#page=23 – městský dokument Mimoně s kompletním oznámeným programem JelenFestu 23. 5. 2026.
- https://hapsy.co/e/narozeninovi-marvini-v – agregovaný záznam facebookové události pořadatele V.T. Marvin pro 5. 6. 2026.
- https://www.fobiazine.net/news_detail/22378/vzdor-fest-xii-uz-tento-vikend-v-hostasovicich – kompletní oznámený program Vzdor Fest XII.
- https://bandzone.cz/koncert/560754-hostasovice-vyletiste-u-zrzavky-vzdor-fest-xii – program, datum a venue Vzdor Fest XII.
- https://www.czechcore.cz/Vzdor-Fest-XII.-P7046172.html – další nezávislé programové oznámení Vzdor Fest XII.
- https://vikendo.cz/events/last-fuck-off-system-generator-party – listing 6. 11. 2026, jméno místa a oznámená přestávka.

### Stav a další krok

- Zatím nebyl vytvořen žádný nový event ani venue: dostupné zdroje potvrzují programy/listingy, ale ne vždy skutečné odehrání a u některých akcí není přesná identita fyzického prostoru jednoznačná. Kandidáty nezahazovat; po získání post-event dokladu založit event i s neznámými údaji, které nelze doložit.
- Prioritně dohledat fotoreporty, videa, příspěvky pořadatelů a kapely po 7. 11. 2025, 15. 11. 2025, 21. 2. 2026, 23. 5. 2026, 5. 6. 2026, 14.–15. 8. 2026 a 6. 11. 2026.
- Dále vyhledat první koncert 2023, The Punkavec č. 2 (Mládí vřed) a č. 10 (rozhovor s Pudinkem), a další koncertní stopy z let 2023–2024. V roce 2024 nebyl v Punkgen archivu nalezen záznam, ale hledání není uzavřeno.
- Hloubka větve zůstává 2 hrany; neprohlubovat koncertní historii ostatních kapel z line-upů. Produkční import neproveden.


### Korekce evidence modelu a zápis pozvaných akcí (2. 12. 2026)

Na základě uživatelského upřesnění se koncertní pozvánky a veřejně oznámené programové účasti ukládají jako eventy i tehdy, když zatím není ověřeno, zda kapela skutečně nastoupila. Nevyžaduje se post-event potvrzení pro samotné založení eventu. Vazba kapely je označena `announced`, nikoli `confirmed_performed`. Pokud se později ověří, že kapela nenastoupila, doplní se tato informace výslovně do `description.text` příslušného eventu a opraví se stav vazby. Předchozí poznámka v této větvi, že eventy zatím nebyly vytvořeny, je tímto nahrazena.

**Založené eventy:**

- `00163` – 7. 11. 2025, Davová psychóza + F.O.S.GEN., Žlutý pes, Pardubice.
- `00164` – 15. 11. 2025, Fuck Off System Generator Tour, Hospoda Brouk, Praha.
- `00165` – 21. 2. 2026, Punk Rock Night, Bajkazyl, Hradec Králové.
- `00166` – 23. 5. 2026, JelenFest Open Air 2026, areál hostince U Jelena, Mimoň.
- `00167` – 5. 6. 2026, Narozeninoví Marvini v Motole, areál u restaurace Železná Panna, Praha.
- `00168` – 14.–15. 8. 2026, Vzdor Fest XII., Výletiště u Zrzávky, Hostašovice; F.O.S.GEN. je v sobotním programu.
- `00169` – 6. 11. 2026, Last Fuck Off System Generator Party, prostor F O S GEN, Ostrava.

Ke každé akci byl vytvořen samostatný venue záznam `00111`–`00117`. Aktualizovány roční event indexy 2025/2026, venue index, čítače a `_status.json`. U všech sedmi eventů je `event_status: announced` a vazba kapely `status: announced`; neznamená to potvrzené odehrání. U 5. 6. 2026 pozvánka pořadatele výslovně uvádí, že F.O.S.GEN. bude hrát společně s V.T. Marvin. U ostatních jde o zveřejněné programy/listingy. Produkční import neproveden.


### Fosgen / F.O.S.GEN. – aktuální stav větve (2. 12. 2026)

Kořen větve: kapela Fosgen / F.O.S.GEN. 00514. Maximální hloubka je 3 hrany. Oznámené koncerty se ukládají do seedu se stavem účasti announced; není nutné čekat na post-event potvrzení. Skutečné odehrání se následně ověřuje a stav účasti se aktualizuje.

**Potvrzená odehraná akce**
- Event 00170 – 18. 9. 2025, „Hudbou proti SPD – protestní happening s Fosgenem“, Praha 11 – Jižní Město, venue 00118. Reportáž Anarchistické federace z 24. 9. 2025 potvrzuje vystoupení Fosgenu a cituje prohlášení podepsané F.O.S.GEN.; oficiální harmonogram jarmarku upřesňuje roh ulic Bajkonurská a Opatovská naproti metru Háje. Přesný čas setu a přesný bod na trávníku nejsou doloženy.

**Oznámené akce uložené k dalšímu ověření**
- 00163 – 7. 11. 2025, Davová psychóza + F.O.S.GEN., Žlutý pes, Pardubice. TicketLive označuje koncert jako proběhlý; Punkgen uvádí F.O.S.GEN. v line-upu. Přímé potvrzení konkrétního setu zatím chybí.
- 00164 – 15. 11. 2025, Fuck Off System Generator Tour, Hospoda Brouk, Praha. Bandzone uvádí F.O.S.GEN. 19:45–20:15 a další účinkující Fogi & S. P., Antistress, Interpunkce a Riot Chaos.
- 00165 – 21. 2. 2026, Punk Rock Night, Bajkazyl, Hradec Králové; Nátěrová hmota, The Peacemakers a F.O.S.GEN.
- 00166 – 23. 5. 2026, JelenFest Open Air, Mimoň; F.O.S.GEN. v programu městského zpravodaje.
- 00167 – 5. 6. 2026, Narozeninoví Marvini v Motole; pozvánka V.T. Marvin uvádí F.O.S.GEN. společně s pořadateli.
- 00168 – 14.–15. 8. 2026, Vzdor Fest XII, Výletiště u Zrzávky, Hostašovice; F.O.S.GEN. v sobotním programu.
- 00169 – 6. 11. 2026, Last Fuck Off System Generator Party, Ostrava; oznámený program Duck, BackFlippingDog, Deafect a F.O.S.GEN.

Pro oznámené akce jsou založeny samostatné venue profily 00111–00117; protestní happening má dočasnou venue 00118. Eventy 00163–00169 zatím nemají kompletně strukturované všechny spoluúčinkující kapely. Další průchod má doplnit plné line-upy, časy a vazby na existující nebo nové profily kapel; nové kapely se zakládají pouze po ověření identity.

**Další otevřené úkoly**
- Dohledat první přesný koncert současné kapely v roce 2023 a koncerty z roku 2024; profil zatím uvádí pouze rok 2023 podle dodaného podkladu.
- Ověřit úplné line-upy a skutečnou účast F.O.S.GEN. u eventů 00163–00169; případné nenastoupení zaznamenat místo automatického potvrzení.
- Získat bibliografické údaje a obsah The Punkavec č. 2 (rubrika Mládí vřed) a č. 10 (rozhovor s Pudinkem). Shop The Fialky potvrzuje tištěný fanzine, ale veřejná stránka neuvádí čísla ani obsah.
- Zachovat rozlišení současné pražské kapely Fosgen / F.O.S.GEN. od zahraniční kapely FOSGENE.

Historické počty v této starší části jsou překonané; aktuální počty jsou uvedeny v posledním checkpointu níže.


## F.O.S.GEN. – Punk Night v Cross Clubu (2. 12. 2026)

- 00172 – 7. 5. 2026, Punk Night 18:00 & DNB DBear Night, Cross Club, Praha; program 18:00–05:00.
- Venue 00120 – Cross Club, Plynární 1096/23, Praha 7, Česko; doloženo oficiálním programem klubu.
- Oficiální program: https://www.crossclub.cz/cs/program/8517-punk-night-18-00-dnb-dbear-night/ – Scheiss Böhmen, Sharp, Haters, 111. Pivní Peruť, Cripplekorps, Fosgen a DJ Hrubián.
- Nezávislé potvrzení oznámeného programu: https://ja.ra.co/events/2433212.
- Nové profily: Scheiss Böhmen 00536 (Praha, vznik 2009, punk/Deutschpunk; album 2025), Sharp 00537 (neidentifikovaný stejnojmenný účinkující; provizorní unclassified profil), Haters 00538 (Šumperk, hardcore-crust), Cripplekorps 00539 (město původu ponecháno null kvůli rozporu Praha/Kostelec nad Černými lesy). 111. Pivní Peruť propojena na existující profil 00078.
- DJ Hrubián je v popisu programu uveden jako DJ, nikoli jako kapela; samostatný band profil nebyl vytvořen.
- Vazba F.O.S.GEN. na event 00172 má stav announced; post-event potvrzení konkrétního setu nebylo nalezeno.
- Hloubka větve zůstává nejvýše 3 hrany. Produkční import neproveden.

### The Punkavec – bibliografická stopa

Dohledán rozhovor s redakcí The Punkavec publikovaný 26. 1. 2026 na https://muzika-komunika.blogspot.com/2026/01/punkavec-punkovy-fanzin-z-ciech.html. Redakce uvádí, že první číslo vyšlo v roce 2025, v lednu 2026 už vyšlo šest čísel a první číslo je dostupné k online prolistování. Rozhovor potvrzuje kontakt na redakci (Facebook a thepunkavec@centrum.cz), ale nedokládá obsah čísel 2 a 10 ani rozhovory s Fosgenem; tyto informace zůstávají zatím uživatelským podkladem. Přesné kopie čísel 2 a 10 je třeba získat od redakce nebo z fyzických výtisků.

Další krok: dohledat fotky/report z Punk Night a ověřit, zda F.O.S.GEN. skutečně vystoupil; následně dohledat koncerty 2023–2024 a materiály The Punkavec č. 2 a č. 10.


## Haters – samostatná navazující větev (2. 12. 2026)

- Haters `00538` bylo nalezeno v line-upu Punk Night v Cross Clubu; jako CZ/SK hardcore-crust kapela je vedeno také jako samostatná větev.
- `00173` – 14. 2. 2026, Nesvatý Valentýn v Bajkazylu, Hradec Králové; Crushing Caspars, Haters, Johnny Stalk. Bandzone uvádí stav Zrušeno, proto event_status=cancelled a všechny tři vazby zůstávají pouze announced.
- Venue je již existující Bajkazyl Hradec Králové `00113`; neduplikováno.
- Crushing Caspars `00540`: zahraniční účinkující z Rostocku (DE), Baltic Sea Hardcore; samostatná zahraniční koncertní historie se nerozvíjí.
- Johnny Stalk `00541`: Heřmanův Městec, hardcore/thrash, vznik 2009; profil a diskografie ověřeny na Bandzone.
- Zdroje: https://bandzone.cz/koncert/558832-2026-02-14-_113547-bajkazyl-hradec-kralove a https://bandzone.cz/johnnystalk.

Další nalezené kandidátní akce Haters, které je nutné dále zpracovat včetně úplných lineupů a míst:
- 14. 3. 2026 – Punk & hardcore v klubu Ve Zdi, Zábřeh; Haters, Ztracená generace, Punkce, Existence nové doby. Zdroj https://bandzone.cz/koncert/558745-zabreh-klub-ve-zdi-punk-hardcore-v-klubu-ve-zdi.
- 25. 4. 2026 – Klobouk GRIND/PUNK Birthday Party, Klub Rockle, České Budějovice; Haters, Alien fucker, Carnal Diafragma, Legalizace music, Flaška visočini. Zdroj https://www.kdykde.cz/akce/klobouk-grind-punk-birthday-party/.
- 20. 11. 2026 – 20 let v Kriminále…, Uničov / Na Střelnici; Haters, Kriminalität, Šrouby, Ravage of Age. Zdroj https://bandzone.cz/koncert/563061-2026-11-20-kriminalitat-4-unicov-na-strelnici.
- 14. 2. 2026 – zrušená akce v Bajkazylu již uložena jako event 00173.

Produkční import neproveden.

### Dodatečné post-event potvrzení protestu proti SPD

Anarchistická revue Existence 1/2026, s. 4: https://www.afed.cz/download/Existence_1_2026.pdf#page=4 – článek potvrzuje, že Fosgen uskutečnil protestní hudební happening na trávníku opodál pódia během projevu Tomia Okamury a cituje prohlášení kapely F.O.S.GEN. Tím je účast na eventu 00170 potvrzena i nezávislým post-event textem; vazba zůstává confirmed_performed. Záznam eventu i profil kapely doplněny o tento zdroj.


### Zpracování dalších tří koncertů Haters (2. 12. 2026)

- `00174` – 14. 3. 2026, Punk & hardcore v klubu Ve Zdi, Zábřeh; Ztracená generace `00542`, Punkce `00543`, Existence nové doby `00015`, Haters `00538`. Venue `00121`, Havlíčkova 523, Zábřeh. Zdroj Bandzone.
- `00175` – 25. 4. 2026, Klobouk GRIND/PUNK Birthday Party, Klub Rockle, České Budějovice; Alien fucker `00544`, Carnal Diafragma `00545`, Haters `00538`, Legalizace music `00546`, Flaška visočini `00506`. Venue `00122`, Na Sadech 18. Zdroj Kdykde; listing označuje akci za proběhlou.
- `00176` – 20. 11. 2026, 20 let v Kriminále…, Na Střelnici, Uničov; Kriminalität `00547`, Šrouby `00548`, Haters `00538`, Ravage of Age `00549`. Venue `00123`, Městský park, Sadová 519. Zdroj Bandzone.
- Profily nových účinkujících `00542–00549` vytvořeny; tam, kde listing neposkytuje ověřitelný původ nebo další identifikační údaje, zůstávají pole nevyplněná a profil je označen jako unclassified/event_listing_only.
- Eventy 00174 a 00176 jsou vedeny jako announced, protože chybí post-event potvrzení samotného konání; 00175 je occurred podle výslovného upozornění Kdykde, že akce již proběhla. Vazby kapel ve všech třech případech zůstávají `announced`; bez post-event zdroje nelze tvrdit, že Haters skutečně nastoupili.
- Index band má 543 jedinečných záznamů, venue 123, event 2026 index 51; duplicity ID nebyly zjištěny. Čítače: band 00549, venue 00123, event 00176. Produkční import neproveden.


### The Punkavec – dohledání digitálního výtisku

Nalezen digitální výtisk: https://cdnc.heyzine.com/files/uploaded/v3/6fa1c1dc27004943feece0f7bd059d29ddb241f4.pdf. Strana 22 uvádí Pudinka jako zpěváka F.O.S.GEN. a popisuje jeho a Blindinu dobrovolnickou práci na ochraně mořských želv, mangrovů a korálových útesů v Indonésii; strana 39 obsahuje redakční kredit The Punkavec a kontakt thepunkavec@centrum.cz. Jde tedy o výtisk The Punkavec, ale číslo vydání není v dostupném textovém výstupu jednoznačně určeno. Nelze jej proto bez kontroly obálky/tiráže označit za číslo 10. Vyhledávání čísla 2 a sekce „Mládí vřed“ nepřineslo veřejně dostupnou kopii. Zdroj byl přidán do profilu Fosgenu jako podpůrný doklad zpěváka a environmentální činnosti.


## Pokračování výzkumu – kontrola post-event zdrojů a metodiky (2. 12. 2026)

**Aktivní kořen:** Fosgen / F.O.S.GEN. `00514`; maximální hloubka 3 hrany. Navazující větev Haters `00538` se zpracovává jako samostatný CZ/SK kořen v rámci třetí hrany. Produkční import neproveden.

### Fosgen – post-event kontrola

- StreetPárty 10. 4. 2026, event `00171`: dohledaný článek ParlamentníListy.cz publikovaný přímo v den akce potvrzuje oznámený program Duck, Noize Fucktory a F.O.S.GEN. na Náměstí Míru. Jde o před-event/denní oznámení, nikoli report po skončení; účast F.O.S.GEN. zůstává `announced`. Zdroj: https://www.parlamentnilisty.cz/arena/monitor/Pochod-pro-zivot-Na-rodice-s-kocarky-si-muze-pockat-Antifa-i-Oganesjan-789729.
- Punk Night 7. 5. 2026, event `00172`: oficiální archiv Cross Clubu potvrzuje termín, celý program, začátek 18:00 a konec 05:00 dne 8. 5. 2026. Stránka je programový archiv, ne post-event report; účast F.O.S.GEN. zůstává `announced`. Zdroj: https://www.crossclub.cz/cs/program/8517-punk-night-18-00-dnb-dbear-night/.
- Vyhledávání post-event reportů, fotografií a koncertních záznamů pro obě akce nepřineslo nezávislý doklad konkrétního odehraného setu ani nenastoupení. Stavy se proto nemění.
- U Vzdor Fest XII `00168` existuje podrobný program Fobiazine a archivní záznam Darkzin; oba potvrzují F.O.S.GEN. v sobotním programu, nikoli individuální odehrání. Zdroje: https://www.fobiazine.net/news_detail/22378/vzdor-fest-xii-uz-tento-vikend-v-hostasovicich a https://www.darkzin.cz/archiv-probehlych-akci/vzdor-fest-xii-2026-.
- U Last Fuck Off System Generator Party `00169` pořadatelský listing potvrzuje datum 6. 11. 2026, lineup a oznámenou nejméně roční pauzu; nejde o post-event report. Zdroj: https://vikendo.cz/events/last-fuck-off-system-generator-party.

### Haters – kontrola konání akcí

- `00175` Klobouk GRIND/PUNK Birthday Party, 25. 4. 2026: Kdykde označuje akci za proběhlou a Festivaly.eu ji uvádí mezi uskutečněnými koncerty Carnal Diafragma. Event je `occurred`; individuální set Haters zůstává `announced`. Doplněn zdroj https://festivaly.eu/interpreti/carnal-diafragma/278066/uskutecnene-akce.
- `00174` (14. 3. 2026, Zábřeh) a `00176` (20. 11. 2026, Uničov): nalezené Bandzone stránky dokládají oznámený program, ale zatím ne nezávislý post-event výsledek; event i účast Haters zůstávají bez změny.

### Chronologická metodika

Do `install/seed_research/README.md` doplněna povinná kontrola data vzniku a prvního koncertu před vytvořením vazby Band–Event, oddělení historických identit a výslovné rozlišení `event_status` od `bands[].status`. Oznámený program stačí pro založení eventu; neznamená potvrzené vystoupení.

**Aktuální počty podle `_status.json`:** 543 kapel (poslední ID 00549), 123 míst (00123), 176 akcí (00176), 2 turné. Čítače `_counters.json`: band 00549, venue 00123, event 00176, tour 00002. Typové indexy byly před zápisem zkontrolovány bez duplicitních ID.

**Jediný další krok:** pokračovat v doplnění plných line-upů a třetí hrany u eventů Fosgenu 00163–00169 (nejprve existující profily kapel, potom pouze ověřené nové CZ/SK profily); paralelně dohledat první přesný koncert Fosgenu 2023/2024. Bez důkazu neměnit stav účasti.

### Doplnění line-upu Fuck Off System Generator Tour – event 00164

- Bandzone uvádí kompletní pořad večera a časy: Fogi & S. P. 18:00–18:45, Antistress 19:00–19:30, F.O.S.GEN. 19:45–20:15, Interpunkce 20:30–20:50 a Riot Chaos 21:05–21:40.
- Založeny a propojeny profily Antistress `00550` (Praha, punk rock), Interpunkce `00551` (Praha, hardcore punk) a Riot Chaos `00552` (Peruc, punk).
- Fogi & S. P. je ponecháno jako textová položka v popisu; zdroj nedokládá, zda jde o jednu kapelu, nebo dvě samostatná vystoupení, proto nebyl vytvořen profil ani vazba.
- Všechny vazby jsou `announced`; Bandzone dokládá plánovaný program a časy, nikoli samostatně odehrání každého setu.
- Zdroj: https://bandzone.cz/koncert/557181-praha-hospoda-brouk-fuck-off-system-generator-tour.

### JelenFest VIII – úplný program z Mimoňského zpravodaje (event 00166)

- Oficiální Mimoňský zpravodaj, květen 2026, s. 23, potvrzuje JelenFest Open Air v sobotu 23. 5. 2026 od 14:00 v areálu hostince U Jelena. Program uvádí J.T.N., ASO-NAGA, Továrnu na Absolutno, RV-4, Duši, F.O.S.GEN., Roztrhlého dědače a Osliz.
- Propojeny profily J.T.N. – Já to nebyl `00555` (Stráž pod Ralskem, punk, vznik 1996), Aso-Naga `00554` (Krupka, hardcore punk), RV4 `00033` (Benešov, hardcore punk), Roztrhlej Dedáč `00556` (Slaný, rock punk) a Osliz `00553` (Mimoň, hardcore punk).
- Továrna na Absolutno a Duše zůstávají v popisu eventu bez band vazby: první projekt se nepodařilo bezpečně identifikovat, druhý má příliš obecný název. Nevytvářet profily pouze odhadem.
- Bandzone má dva dílčí záznamy stejného data a místa: Jelen Fest VIII (Osliz, Aso-Naga, RV4, Roztrhlej Dedáč) a Jelenfest (J.T.N.). Jsou použity jako podpůrné zdroje, nikoli jako důvod k založení duplicitních eventů.
- Zdroje: https://www.mestomimon.cz/modules/file_storage/download.php?file=06765610%7C4013&inline=1#page=23; https://bandzone.cz/koncert/560965-2026-05-23-osliz-hospoda-u-jelena-jelenfest; https://bandzone.cz/koncert/560368-2026-05-23-jtn-hospoda-u-jelena-jelenfest.

### Punk Rock Night – doplnění profilu The Peacemakers (event 00165)

- Bandzone potvrzuje The Peacemakers jako punk-rockovou kapelu z Teplic a uvádí její sestavu i vydané singly z roku 2022: https://bandzone.cz/thepeacemakers.
- Profil `00557` byl vytvořen a propojen s eventem `00165` jako announced.
- Nátěrová Hmota zůstává v textu programu jako účinkující, ale bez samostatného band profilu; zatím nebyl nalezen dostatečně spolehlivý identifikační profil.

### Doplnění line-upů eventů 00165, 00167 a 00169

- Event `00165` Punk Rock Night: vytvořen profil Nátěrová hmota `00558` (Hradec Králové, punk, vznik 1984) a propojen s F.O.S.GEN. a The Peacemakers `00557`. Zdroje: https://ww.plzenskahudba.cz/kapely.php?detail=5091; https://www.novinky.cz/clanek/kultura-u-hradce-konecne-zaznel-koncert-ktery-pred-40-lety-rozehnaly-obusky-40484463.
- Event `00167` Narozeninoví Marvini v Motole: vytvořen profil V.T. Marvin `00561` (Praha/Břevnov, punk rock, vznik 1990) a propojen s F.O.S.GEN. Zdroje: https://bandzone.cz/vtmarvin; https://www.mightysounds.cz/kapela/v-t-marvin; https://hapsy.co/e/narozeninovi-marvini-v.
- Event `00169` Last Fuck Off System Generator Party: doplněny vazby Duck `00534`, BackFlippingDog `00559` (hardcore, Horní Bečva) a Deafect `00560` (Praha). BackFlippingDog a Deafect jsou zatím pouze event_listing_only podle pořadatelského zdroje https://vikendo.cz/events/last-fuck-off-system-generator-party; další identifikace a historie se nesmí domýšlet.
- Všechny nově přidané vazby zůstávají announced; programové listingy neprokazují odehrání jednotlivých setů.

### Vzdor Fest XII – kompletní line-up a denní rozdělení (event 00168)

- Fobiazine zveřejňuje páteční program: LAGOS, HORY, SEE YOU IN HELL, ITAI, AGNOSY, MOB 47, GARGULEC, THE PAU.
- Sobotní program: ROZRUCH, RANA, SEDEM MINÚT STRACHU, LIFE DISAPPOINTMENT, ANTINORM, HOW LONG?, ZŁE OKO, BRATAKUS, GELDSHIT, FAUL TECHNICZNY a F.O.S.GEN.
- Vytvořeno 17 profilů účinkujících `00562–00578`; existující Rozruch `00069` a Fosgen `00514` propojeny bez duplikace. Profily zahraničních účinkujících jsou označeny `foreign_performer`; nejasný původ u How Long? a Geldshit zůstává null/unclassified.
- Každá vazba nese `day` pátek/sobota a `status=announced`. Zdroj: https://www.fobiazine.net/news_detail/22378/vzdor-fest-xii-uz-tento-vikend-v-hostasovicich.
- Festivalový program dokládá plánovanou sestavu, nikoli odehrání každého setu; post-event potvrzení zůstává otevřené.

## Aktuální checkpoint po doplnění Vzdor Fest XII (2. 12. 2026)

- Aktivní kořen: Fosgen / F.O.S.GEN. `00514`, maximální hloubka 3 hrany. Navazující kapela Haters `00538` zůstává zaznamenána jako samostatná větev v rámci síťového průchodu.
- Event `00168` má nyní všech 19 kapel včetně denního rozdělení: pátek 8, sobota 11. Nově založené profily `00562–00578`; existující Rozruch `00069` a Fosgen `00514` propojeny.
- U eventů `00164–00169` byly doplněny ověřené CZ/SK a zahraniční účinkující tam, kde existují dostatečné identifikační podklady. Neidentifikované položky zůstávají v popisu bez vymyšlených profilů.
- Post-event účast Fosgenu na StreetPárty `00171` a Punk Night `00172` zůstává neověřená; obě vazby jsou `announced`. Event `00170` zůstává jediným potvrzeným vystoupením z protestního happeningu.
- Chronologická validace Band–Event a rozlišení `event_status` vs. `bands[].status` jsou nyní součástí `install/seed_research/README.md`.
- Aktuální indexované počty: **572 kapel**, **123 míst**, **176 akcí**, **2 turné**. Poslední ID: band `00578`, venue `00123`, event `00176`, tour `00002`. `_index_band`, `_index_venue`, `_index_event_2025` a `_index_event_2026` byly zkontrolovány; duplicity ID nenalezeny.
- Čítače `_counters.json`: band `00578`, venue `00123`, event `00176`, tour `00002`. `_status.json` souhlasí. Produkční import neproveden.

**Jediný další krok:** dohledat post-event fotky, reporty nebo přímé potvrzení účasti Fosgenu na Vzdor Fest XII (event `00168`) a případně aktualizovat konkrétní vazbu; bez takového důkazu ponechat `announced`. Následně pokračovat přesným prvním koncertem 2023 a koncerty 2024.

### Vzdor Fest XII – post-event potvrzení konání (event 00168)

- Oficiální web See You In Hell zveřejnil 31. 8. 2026 poděkování: „VZDOR fest XII. byl excelentní“, poděkoval Arnoštu Vzdorovi za pozvání a návštěvníkům za podporu v kotli. Zdroj https://www.seeyouinhell.cz/novinky.html.
- Event `00168` je proto nyní `event_status=occurred`. Vazba See You In Hell `00564` je `confirmed_performed`.
- Tento zdroj nepotvrzuje individuálně vystoupení F.O.S.GEN.; jeho vazba `00514` zůstává `announced`. Stejně tak zůstávají announced ostatní kapely bez vlastního post-event důkazu.

### Vzdor Fest XII – starší vs. novější program a doplnění profilu How Long?

- Starší informační stránka Fobiazine https://www.fobiazine.net/article/14755/vzdor-fest-xii-info uvádí navíc MENTAL TENSION a THE BASTARD. Novější denní rozpis z 12. 8. 2026 https://www.fobiazine.net/news_detail/22378/vzdor-fest-xii-uz-tento-vikend-v-hostasovicich je již neuvádí. Profily `00579` a `00580` a vazby v eventu `00168` jsou proto zachovány jako dříve oznámené (`announced`), bez dne a bez potvrzení vystoupení.
- How Long? `00574` bylo doplněno podle Darkzin: česká kapela, vznik 1995, crust core / d-beat, původ Ostrava, Karviná a Český Těšín. Zdroj https://buyer-api.darkzin.cz/shlednute-kapely/how-long-/.
- Počet kapel po doplnění: 574; poslední ID `00580`. Ostatní indexy a entity zůstávají beze změny.

### Davová psychóza – propojení eventu 00163

- Event `00163` Davová psychóza + F.O.S.GEN., 7. 11. 2025, Žlutý pes Pardubice, nyní obsahuje vazbu na Davovou psychózu `00250` a Fosgen `00514`.
- Zdroj Punkgen: https://punkgen.sk/koncerty.php?year=2025. Vazby zůstávají announced; programový archiv nepotvrzuje samostatně odehrání obou setů.
- V indexu existuje starší duplicitní profil Davové psychózy `00063`; nebyl automaticky sloučen. Profil `00250` byl zvolen pro vazbu, protože obsahuje oficiální web a novější zdroje. Deduplikace zůstává otevřená.

## Aktualizovaný stav po post-event potvrzení Vzdor Fest XII (2. 12. 2026)

- `00168` Vzdor Fest XII je `occurred`; oficiální aktualita See You In Hell z 31. 8. 2026 potvrzuje jejich vlastní vystoupení (`00564` = `confirmed_performed`). F.O.S.GEN. `00514` zůstává `announced`, protože individuální důkaz jeho setu nebyl nalezen.
- Starší informační program festivalu uváděl také MENTAL TENSION `00579` a THE BASTARD `00580`; novější denní rozpis je vynechal. Záznamy zůstávají announced bez dne, nikoli potvrzené odehrané.
- Event `00163` nyní propojuje Davovou psychózu `00250` a F.O.S.GEN. `00514`; duplicitní profil Davové psychózy `00063` nebyl bez samostatného rozhodnutí sloučen.
- Aktuální počty: **574 kapel**, **123 míst**, **176 akcí**, **2 turné**. Poslední ID: band `00580`, venue `00123`, event `00176`, tour `00002`. Čítače a `_status.json` souhlasí; indexy bez duplicit.
- Aktivní kořen Fosgen `00514`, maximální hloubka 3 hrany. Produkční import neproveden.

**Další krok:** najít individuální post-event důkaz setu F.O.S.GEN. na Vzdor Fest XII, zejména ve fotografiích V. Bednarze; pokud se nepodaří, pokračovat dohledáním prvního koncertu současné kapely v roce 2023 a koncertů z roku 2024.

### Negativní rešerše Fosgen 2023–2024 a fotogalerie Vzdor Fest

- Prohledány veřejně indexované výsledky pro varianty Fosgen / F.O.S.GEN. / Fuck Off System Generator v kombinaci s roky 2023–2024 a místy Cross Club, Klub FAMU, Náměstí Míru, Brno, Ostrava, Příbram a Bajkazyl. Nebyl nalezen veřejně indexovaný koncertní záznam, který by šel bezpečně přiřadit současné pražské kapele `00514`.
- Oficiální web See You In Hell odkazuje na fotogalerii Vzdor Fest XII od V. Bednarze, ale odkaz vede na Facebook album, které není přes dostupný prohlížeč přístupné. Zatím proto nelze z fotografií potvrdit konkrétní set F.O.S.GEN.
- Tato negativní rešerše nevylučuje existenci příspěvků v neveřejných/nezindexovaných Facebook událostech nebo na osobních profilech. Rok prvního koncertu 2023 zůstává jen přibližným údajem z dodaného podkladu; přesné datum a místo se nepřidávají.

**Další krok:** pokračovat v dohledávání primárních příspěvků kapely, pořadatelů a fotografů pro roky 2023–2024; u Vzdor Fest hledat veřejně dostupné reposty fotografií V. Bednarze nebo jiný přímý doklad setu F.O.S.GEN.


### Historický polský SOS Fosgen – samostatný profil (2. 12. 2026)

- Vytvořen band profil `00581`, klíč `band-sos-fosgen-pl`, název SOS Fosgen, aliasy Der Sos Fosgen / DER SOS FOSGEN.
- PMDK Otwock potvrzuje vznik v roce 1984 a spojení kapely s Otwockem; oznámený návratový koncert po jedenáctileté přestávce je plánován na 12. 12. 2026. Zdroj: https://pmdk-otwock.pl/ a https://www.przegladotwocki.pl/wydarzenie/1653,koncert-zespolu-sos-fosgen-w-pmdk-w-otwocku.
- Archiv punkových nahrávek eviduje „DER SOS FOSGEN – demo 86 jarocin tape“: https://punkoirarerecording.net/.
- Dobová reportáž Mašurkovské podzemné 1/87 výslovně zmiňuje pražského jmenovce Der Sos Fosgen. Polská kapela a pražský jmenovec jsou proto samostatné historické identity; pražský jmenovec zůstává neidentifikován: https://files.scriptum.cz/scriptum/masurkovske-podzemne/masurkovske-podzemne_1987_01_ocr.pdf#page=6.
- Profil `00581` není propojen s žádnou událostí a není sloučen se současnou pražskou F.O.S.GEN. `00514`. Polská koncertní historie se dále nerozšiřuje, protože je mimo geografický rozsah CZ/SK seedu.
- Aktuální počet kapel: 575; poslední ID `00581`. Produkční import neproveden.


### Rešerše pražského jmenovce Fosgen z roku 1987 (2. 12. 2026)

- Znovu otevřen historický odkaz z `Mašurkovské podzemné 1/87`. OCR na s. 6 (PDF strana s reportáží „Jak bylo letos v Jarocinu“) ukazuje, že text popisuje polský festival Jarocin 5. 8. 1987 a vystoupení polské kapely DER SOS FOSGEN. Věta „ani nevím jak se líbila pražskému jmenovci“ je autorská poznámka k existenci jmenovce v Praze; neobsahuje jeho plný název, členy, adresu, koncert ani výslovné potvrzení, že šlo o samostatnou kapelu.
- Veřejné vyhledávání variant Fosgen / FOSGEN s Prahou, českým punkem a roky 1986–1988 nepřineslo další nezávislý záznam, který by šlo bezpečně přiřadit pražskému jmenovci. Zatím proto nezakládám další band profil ani koncertní vazby.
- Nalezen samostatný, ale zjevně jiný výskyt přezdívky Fosgen: historie kapely Našrot vzpomíná na Jindřicha Svobodu, přezdívaného Fosgen, jako na kamaráda havlíčkobrodské undergroundové scény, který navštěvoval koncerty Křečových žil a Našrotu. Zdroj neříká, že šlo o pražského jmenovce, ani že byl členem kapely; neztotožňovat jej s hledaným subjektem.
- Zdroje: https://files.scriptum.cz/scriptum/masurkovske-podzemne/masurkovske-podzemne_1987_01_ocr.pdf#page=6 ; https://www.nasrot.cz/page/historie-2012-2014/s61.aspx ; https://www.nasrot.cz/tisk/30-let-nasrot-vagabundi-v-kozenejch-bundach-nezkraceny-rozhovor-pro-headliner-brezen-2018/s31n1294.aspx
- Stav identity: polský SOS Fosgen `00581` a současný F.O.S.GEN. `00514` zůstávají oddělené; pražský jmenovec z roku 1987 zůstává neidentifikovaný. Další krok: hledat v dalších číslech samizdatových fanzinů a dobových soupisech pražských kapel; prioritně ověřit, zda jmenovec byl kapela, nebo přezdívka jednotlivce.


### Pražský jmenovec Fosgen – rozšíření rešerše archivů fanzinů (2. 12. 2026)

- Rozšířena rešerše v archivu Scriptum a v digitálním archivu Mašurkovského podzemného. Katalog Scriptum potvrzuje, že časopis vycházel v letech 1987–1989, první číslo 1/87, další čísla v malých nákladech (obvykle šest kusů); obsahoval koncertní a festivalové reportáže, recenze i informace o vzniku a zániku kapel. To z něj činí relevantní primární pramen pro hledaného jmenovce, ale zároveň vysvětluje, proč je veřejné dohledání neúplné. Zdroj: https://scriptum.cz/cs/periodika/masurkovske-podzemne.
- Veřejný archiv Guerilla zpřístupňuje obsah MP 2–5. Obsah MP 2 uvádí mimo jiné rozhovor s Bakerem a interview s nezávislým rómským hudebníkem, MP 3 a MP 4 obsahují hudební a festivalové reportáže; MP 5 je označeno jako vánočně-silvestrovské číslo leden 1988. Samotné veřejné obsahy těchto čísel jméno Fosgen neuvádějí. Jde však jen o obsahové soupisy, nikoli úplnou textovou kontrolu všech stran, takže nelze tvrdit, že jmenovec v číslech není. Zdroje: https://www.guerilla.cz/masurky/archiv-news.htm ; https://www.guerilla.cz/masurky/masur2.htm ; https://www.guerilla.cz/masurky/masur3.htm ; https://www.guerilla.cz/masurky/masur4.htm ; https://www.guerilla.cz/masurky/masur5.htm.
- Ověřen další relevantní titul: Oslí uši byl punkový fanzin vydávaný v Lipníku nad Bečvou v letech 1989–1990, podle katalogu ve třech číslech. Scriptum zatím nabízí pouze retrospektivní text o historii fanzinu, nikoli kompletní čísla. Šot je v katalogu Scriptum veden jako samostatný titul, ale dostupná stránka neposkytla konkrétní záznam o Fosgenu. Zdroje: https://scriptum.cz/cs/periodika/osli-usi ; https://scriptum.cz/cs/periodika/sot.
- Prošel také širší přehled českého punku na ČT Bigbít a text o českém punku druhé poloviny 80. let. Přehledy uvádějí řadu pražských a mimopražských kapel, ale Fosgen mezi vyjmenovanými formacemi není. Jde o výběrové historické přehledy, nikoli úplné katalogy, proto je to pouze slabá negativní indicie. Zdroje: https://www.ceskatelevize.cz/specialy/bigbit/ceskoslovensko/punk-hardcore/clanky/158-punk-v-tvorbe-tuzemskych-kapel-prvni-polovina-80-let/ ; https://old.mkuh.cz/index.php?id=kshow&kid=2304.
- Objeveny dva další homonymní, ale územně a žánrově odlišné výskyty názvu Fosgen: (1) polský jednočlenný industrial/mechanicore projekt Bogdana z Gliwic, jehož počátek je uváděn v roce 1988; (2) polský hc/punk fanzin FOSGEN z Konina, nejméně jedno číslo z roku 1989. Ani jeden zdroj je nespojuje s Prahou nebo s větou v MP 1/87. Nezakládat záznam do CZ/SK seed větve a nezaměňovat s hledaným pražským jmenovcem. Zdroje: https://poliszmetaltop.blogspot.com/2013/10/ ; https://www.scribd.com/document/899191301/Antologia-zinow.
- Závěr tohoto průchodu: nový identifikační údaj o pražském jmenovci nalezen nebyl. Nezakládám profil ani koncertní vazbu; polský SOS Fosgen 00581, současný pražský F.O.S.GEN. 00514, gliwický projekt a fanzin z Konina zůstávají oddělené výskyty názvu.
- Další konkrétní krok: získat úplné skeny čísel MP 2–5 a případně 1/87 z archivu Scriptum/Libri prohibiti nebo od redakce Mašurkovského podzemného; následně projít úplné ročníky Oslích uší a dobové pražské koncertní letáky 1986–1989. Produkční import neproveden.


### Pražský jmenovec Fosgen – další kontrola archivu MP a upřesnění přezdívky (2. 12. 2026)

- Oficiální archiv Mašurkovského podzemného na Guerilla.cz nyní zpřístupňuje navigaci pro čísla MP 0–25. Zkontrolovány dostupné obsahové stránky MP 7–12. MP 7 obsahuje mimo jiné reportáže „Vlnobytí 89, Olomouc“, „Orlová 1989“ a „Místo koncertu policejní fraška“; MP 8 přináší festival v Tovačově 1989 a další hudební texty; MP 9 obsahuje reportáž z olomouckého Vlnobytí 1990; MP 10–11 mají hudební profily, recenze a rozhovory; MP 12 uvádí mimo jiné profil pražských Sonic Renegates. Ve zveřejněných obsahových seznamech MP 7–12 není Fosgen uveden. Jde pouze o kontrolu obsahů, nikoli úplných skenů jednotlivých čísel. Zdroj: https://www.guerilla.cz/masurky/archiv-news.htm a jednotlivé stránky masur7.htm až masur12.htm.
- Některé stránky archivu (MP 6, 13–15) nejsou přes dostupný webový nástroj načitatelné; zbytek čísel 16–25 zatím nebyl plně prověřen. Nevyvozovat z toho, že se v jejich plných textech jméno nevyskytuje.
- Historie Našrotu výslovně identifikuje Fosgen jako Jindřicha Svobodu. V retrospektivě roku 2013 je uveden mezi známými účastníky undergroundové „50 Party“ v Chrudimi; samostatný odstavec téhož roku uvádí, že zemřel ve Vysokých Tatrách po koncertě ve Žďáru nad Sázavou, a že od cca 1984 jezdil za havlíčkobrodským undergroundem na koncerty Křečových žil a později Našrotu. To spolehlivě dokládá konkrétní osobu s přezdívkou Fosgen, ale žádný z těchto údajů ji nespojuje s Prahou ani s poznámkou v MP 1/87. Nepřiřazovat ji k pražskému jmenovci. Zdroj: https://www.nasrot.cz/page/historie-2012-2014/s61.aspx.
- Nové vyhledávání přes přesné varianty „Fosgen“ + Praha + roky 1987/1988 a přes archivní doménu nepřineslo další identifikovatelnou kapelu z Prahy.
- Stav: pražský jmenovec zůstává neidentifikovaný; nevytvořen band profil, event ani venue. SOS Fosgen 00581, současný F.O.S.GEN. 00514 a Jindřich Svoboda zůstávají oddělené identity/výskyty.
- Další krok: získat úplné skeny MP 1–6 a 13–25 (zejména MP 6 a 13–15, jejichž obsahové stránky jsou nyní nedostupné), případně kontaktovat redakci přes masurky@seznam.cz; poté projít dobové pražské koncertní letáky a další samizdatové tituly. Produkční import neproveden.


### Mašurkovské podzemné – pokračování kontroly archivních obsahů MP 16–25 (2. 12. 2026)

- Dodatečně zkontrolovány dostupné obsahové stránky MP 16, 19, 21, 22, 23, 24 a 25. MP 16/93 obsahuje mimo jiné text o pražské kapele Terra Ignota, festivalové vzpomínky a koncert MP v Ostravě; MP 19 obsahuje rozsáhlou punkovou rubriku a texty o undergroundu; MP 21 zmiňuje mimo jiné pražskou kapelu Pod Černý vrch; MP 22 profil Bratří Karamazových; MP 23–25 převážně undergroundová interview, punkové a kulturní materiály. Ve zveřejněných obsazích těchto čísel není Fosgen uveden. Jde pouze o obsahové soupisy, nikoli kompletní prohledání stran.
- Stránky MP 17, 18 a 20 nejsou dostupné přes webový nástroj; MP 13–15 také zůstávají nedostupné. Čísla MP 6 a úplné skeny všech čísel vyžadují přímý přístup k archivním kopiím.
- Zdroje: https://www.guerilla.cz/masurky/masur16.htm ; https://www.guerilla.cz/masurky/masur19.htm ; https://www.guerilla.cz/masurky/masur21.htm ; https://www.guerilla.cz/masurky/masur22.htm ; https://www.guerilla.cz/masurky/masur23.htm ; https://www.guerilla.cz/masurky/masur24.htm ; https://www.guerilla.cz/masurky/masur25.htm.
- Závěr: v dostupných obsahových seznamech MP 2–5, 7–12 a 16, 19, 21–25 se pražský Fosgen neobjevuje. To nevylučuje zmínku uvnitř plných textů nebo v nedostupných číslech. Identita pražského jmenovce z MP 1/87 zůstává nevyřešena; žádný nový profil, event ani venue nevzniká. Produkční import neproveden.


### Pražský jmenovec Fosgen – rozšíření pramenné základny o punkové samizdaty a archivní sbírky (2. 12. 2026)

- **Attack:** Scriptum kataloguje pražský punkový fanzin z let 1988–1989, dvě čísla, redaktor Pepíno; obsahuje zprávy o punkových koncertech a portréty skupin. Číslo 1/88 vyšlo 23. 3. 1988. Scriptum uvádí OCR obou čísel a kopie vydavatele Václava Žufana jsou odkazovány přes Archive.org. Plné skeny se v tomto průchodu nepodařilo otevřít, proto výskyt Fosgenu uvnitř čísel zůstává neověřen. Zdroje: https://scriptum.cz/cs/periodika/attack ; https://archive.org/details/attack-1-1988 ; https://archive.org/details/attack-1-1988_punk-zine ; https://muzika-komunika.blogspot.com/2026/07/attack-c1-1988.html?m=0 ; https://muzika-komunika.blogspot.com/2026/?m=0.
- **Sračka:** Scriptum zpřístupňuje OCR záznamy čísel olomouckého punkového fanzinu z let 1988–1990. Bibliografický popis uvádí koncertní a festivalové reportáže. Přímé OCR soubory se nepodařilo načíst; indexované vyhledávání přes doménu Scriptum zatím nepřineslo konkrétní výskyt Fosgenu. Zdroje: https://scriptum.cz/cs/periodika/sracka ; https://dspace.cuni.cz/bitstream/handle/20.500.11956/99934/120299261.pdf?isAllowed=y&sequence=1#page=102.
- **Voknoviny:** katalog Scriptum uvádí pražský bulletin od října 1987, s informacemi o rockových koncertech, hudebním samizdatu a aktivitách druhé kultury. Dostupné jsou OCR skeny, např. 1/1987 a 7/1988. Úvodník prvního čísla vyzývá čtenáře k zasílání zpráv o koncertech a hudebních nahrávkách. Jde o prioritní primární korpus pro další průchod, ale zatím bez konkrétní identifikace Fosgenu. Vyhledávání indexovaného OCR s variantami Fosgen / F.O.S.GEN nepřineslo konkrétní výskyt. Zdroje: https://files.scriptum.cz/scriptum/voknoviny/voknoviny_1987_01_ocr.pdf#page=1 ; https://files.scriptum.cz/scriptum/voknoviny/voknoviny_1988_07_ocr.pdf#page=1 ; https://files.scriptum.cz/scriptum/pomucky/posset_ceska-samizdatova-periodika-1968-89_ocr.pdf#page=160.
- Katalog Moravské zemské knihovny *Brněnský samizdat* (2024) potvrzuje širší síť titulů relevantních pro punkovou scénu: Attack, Punk Maglajz, Sračka, Rock Scene, Vokno/Voknoviny, Šot, Oslí uši aj. Akademická práce UK doplňuje kontext fanzinové scény, nikoli identifikační stopu k hledanému jmenovci. Zdroje: https://www.mzk.cz/sites/mzk.cz/files/souboryMZK/samizdat_katalog_online.pdf#page=21 ; https://dspace.cuni.cz/bitstream/handle/20.500.11956/200462/130417915.pdf?isAllowed=y&sequence=1#page=36.
- Archiv hlavního města Prahy eviduje **Sbírku soudobé dokumentace do roku 1989**, jejíž popis zahrnuje plakáty, letáky, cirkuláře a další drobné tisky. Jde o možný archivní korpus dobových koncertních oznámení; jednotlivé archivní jednotky zatím nebyly prozkoumány a konkrétní plakát s Fosgenem nalezen nebyl. Zdroj: https://www.proark.cz/index.html?mid=158.
- Kontrolní vyhledávání variant „Fosgen“, „F.O.S.GEN“ a „pražský Fosgen“ v návaznosti na uvedené tituly nepřineslo další identifikátor, sestavu, koncert ani adresu. Nedostupnost OCR/PDF nebo absence výsledku ve webovém indexu není důkazem, že jméno v originálních číslech není.
- Pražský jmenovec z *Mašurkovského podzemného* 1/87 zůstává neidentifikovaný. Nezakládá se band profil, event ani venue. Polský SOS Fosgen 00581, současný pražský F.O.S.GEN. 00514 a Jindřich Svoboda přezdívaný Fosgen zůstávají oddělené výskyty/identity.
- Další krok: projít plné OCR Voknovin 1987–1989 (koncertní aktuality a rubriky s kontakty), následně získat a prohledat obě čísla Attack přes Scriptum/Archive.org, potom OCR čísla Sračky 1988–1990. Paralelně zjistit konkrétní signatury plakátové a letákové sbírky AHMP pro hudební akce 1986–1989. Produkční import neproveden.

## Fosgen 00514 → I Ježíšek má číro, Písek 6. 12. 2024 (2. 12. 2026)

- Doplněn event `00177`: benefiční punkový koncert I Ježíšek má číro v Papíráku, Písek. Oficiální archiv Dětského domova Písek potvrzuje uskutečnění koncertu, výtěžek 17 010 Kč a původní pozvánku s line-upem TOSH!, 3,14 JUICY, FOSGEN a Švagrův Punk; začátek 18:45.
- Nové venue `00124`: Papírák, U Vodárny, 397 01 Písek; identita hudebního klubu a adresa ověřeny katalogem Kultura.cz.
- Nový profil `00582`: 3,14 JUICY. Zatím `unclassified`; obecní listy z roku 2023 potvrzují dvoučlenné obsazení a frontmana Mitina, nikoli spolehlivý žánr nebo původ.
- Doplněn profil TOSH! `00107` o vazbu na koncert. Profil Švagrův Punk `00429` rozšířen z vlastního Bandzone o vznik 2020, první veřejné vystoupení 2021 a sestavu. Švagrův Punk je prioritní CZ punková kapela a dostává vlastní kořenovou větev po dokončení Fosgena.
- U eventu je `event_status: occurred`, ale vazby všech čtyř kapel zůstávají `announced`: post-event zpráva potvrzuje uskutečnění benefice, nikoli individuálně odehrání každého setu.
- Source profil `source_fosgen_pisek_2024.json`; aktualizovány band/event/venue indexy, čítače a `_status.json`. Produkční import neproveden.

Další krok: pokračovat koncertní historií Starých pušek v roce 2025 – ověřit Brněnecfest 5. 7., Slánský Valník 22.–24. 8. a další samostatné koncerty; poté projít archiv 2024 mimo festival. Sólový projekt Stará Puška `00025` zůstává oddělený.


### Průběžná kontrola koncertní historie F.O.S.GEN. 2023–2024 (2. 12. 2026)

- Po přidání eventu `00177` proběhlo další cílené hledání variant Fosgen / F.O.S.GEN., „Pudink“, „The Punkavec“ a kombinací s roky 2023–2024, Prahou a Pískem. Ve veřejně indexovaných výsledcích nebyl nalezen další konkrétní datovaný koncertní listing.
- Profilový medailonek Pudinka v dostupném digitálním výtisku The Punkavec potvrzuje jeho spojení s F.O.S.GEN., ale neobsahuje v indexovaném výřezu datum prvního koncertu. Plný výtisk se přes webový nástroj nepodařilo otevřít; nelze z něj proto doplňovat datum ani místo.
- Fotogalerie Fobiazine k Vzdor Fest XII je odkazována z článku, ale přímý obrazový soubor se nepodařilo načíst; individuální set Fosgenu zůstává nepotvrzen.
- Tato rešerše F.O.S.GEN. zůstává archivní; aktivní výzkumný kořen je Staré pušky `00049`.


### Staré pušky – festivaly 2024/2025 a koncert 17. 1. 2025 (2. 12. 2026)

- Event `00186`: Staré pušky festival 2024 (vol.1), 12.–13. 7. 2024, Hlučínská Štěrkovna. Zapsán program 14 kapel včetně Starých pušek, The Fialky, Nežfaleš, Bratislavských Dievčat, Princovia, !V.V.Ú., Degradace, sólové Staré Pušky, Zatrest, Štamgastů, Ramones Bratislava, Dafy and the Rafters, Copycats a Žádný Ostych. SAK Hlučín potvrzuje uskutečnění festivalu; individuální sety zůstávají announced.
- Event `00187`: Staré pušky festival 2025 (vol.2), 11.–12. 7. 2025, Hlučínské jezero – Terasa / Hlučínská Štěrkovna. Zapsán 12členný program podle regionálního článku Deníku; oficiální SAK potvrzuje termín a místo: Staré Pušky, Nežfaleš, Extip, Bratislavské Dievčatá, Frankie & The Deadbeats, Štamgasti, Jednota Kolín, Upside Down!cz, Sex Deviants, Bez Šance, Princovia a Stará Puška. Nežfaleš má potvrzené odehrání 12. 7.; ostatní sety zůstávají announced.
- Event `00188`: Svět sám pro sebe ´25 / HOUBA 30 LET + HOSTÉ, 17. 1. 2025, Národní dům, Ústí nad Labem. Bandzone uvádí sety Tragedis 19:00, V.T. Marvin 20:00, Houba 21:00, Totální nasazení 22:30 a Staré pušky 23:30. Zdroje dokládají program před akcí; event_status zůstává unknown.
- Nové kapely: Ramones Bratislava `00583` (punk, SK), Copycats `00584` a Žádný Ostych `00585` (obě unclassified, identita zatím nedostatečná), Frankie & The Deadbeats `00586` (country, Praha; unclassified v K&F). Nové místo `00132` Národní dům, Ústí nad Labem; adresa zůstává null.
- Zdrojový profil: `source_stare-pusky-festivals-2024-2025.json`. Aktualizovány band/venue/event indexy, čítače a `_status.json`. Produkční import neproveden.
- Další krok: pokračovat koncertní historií Starých pušek v roce 2023: ověřit pět dohledaných festivalových vystoupení (Tři Sestry Open Air, Mighty Sounds, Punkrock Beach Party, Fest Pod Parou a Punkáči deťom), jejich místa a programy.


- **Kontrola zdrojové záměny:** stránka `hlucin770.cz/probehle-akce/` s programem The Fialky, Houba, Driák, V.V.Ú. a dalšími patří ke třetímu ročníku Staré pušky festivalu 2026, nikoli k ročníku 2025. Byla odstraněna z důkazů eventu `00187`; ročník 2025 stojí na oficiální stránce SAK, předakčním článku Deníku a post-event archivu Nežfaleš.


### Staré pušky – Brněnecfest XXIV 2025 (2. 12. 2026)

- Event `00189`: Brněnecfest XXIV aneb Punkovej Klystýr, 5.–6. 7. 2025, areál hasičského hřiště Vitka / Composite Components, Brněnec. Bandzone uvádí 19 kapel s časy od 08:55 do 04:20; Staré pušky mají set 12:35–13:35. The Fialky ve svém archivu odehraných koncertů potvrzují festival a uvádějí Staré pušky i vlastní set od 00:30.
- Rozpor v programu: Bandzone uvádí VHS v 08:55, zatímco archiv Darkzin místo VHS uvádí Muerti a neuvádí jejich čas. Obě varianty jsou zachovány jako announced; není doloženo, zda šlo o změnu programu.
- Nové profily: Vysoké Napětí `00587` (Vsetín, punk/ska-punk), Plexisovjanka `00588` (samostatný vzpomínkový projekt od Plexis) a Muerti `00589` (Jablonec nad Nisou, street punk/Oi!). U Plexisovjanky je zachováno oddělení od původní kapely Plexis `00408`.
- Zdroje: Bandzone detail s rozpisem, archivní program Darkzin a post-event archiv The Fialky. Aktualizovány indexy, čítače a `_status.json`; produkční import neproveden.
- Další krok: ověřit účast a program Slánského Valníku 22.–24. 8. 2025 a další samostatné koncerty Starých pušek; poté projít archiv 2024 mimo festival.


### Staré pušky – Slánský open air festival Valník No. 26 (2. 12. 2026)

- Event `00190`: Valník No. 26, 22.–23. 8. 2025, Letní kino Slaný. Oficiální plakát uvádí 29 účinkujících včetně Starých Pušek; podrobný program jednotlivých dnů a časy setů nejsou doloženy.
- Oficiální pořadatel po akci zveřejnil zprávu o 1 907 návštěvnících, takže uskutečnění festivalu je potvrzeno. Archiv Nežfaleš potvrzuje jejich vlastní vystoupení 23. 8. 2025. U Starých Pušek zůstává status announced, protože samostatné post-event potvrzení jejich setu nebylo nalezeno.
- Nové místo `00133` Letní kino Slaný; adresa Politických vězňů 1493/9 je doložena Bandzone. Nové minimální profily účinkujících `00590`–`00602` jsou unclassified a obsahují pouze údaje potvrzené plakátem; další identifikace zůstává otevřená.
- Zdroje: oficiální plakát Valník.cz, oficiální ohlédnutí pořadatele, Bandzone, Darkzin a archiv odehraných koncertů Nežfaleš. Indexy a čítače aktualizovány; produkční import neproveden.
- Další krok: prověřit koncerty Starých pušek v roce 2024 mimo festival, zejména Brněnecfest 22. 6. 2024 a další samostatné akce.


### Staré pušky – Prasofest vol. 11 (2. 12. 2026)

- Event `00191`: Prasofest vol. 11, 19.–20. 7. 2024, koncertní areál pod hradem Vlčtejn (`venue 00102`). iREPORT potvrzuje páteční vystoupení Starých pušek po Zvlášňý škole a před S.A.S.; páteční program začínal ve 21:00.
- Zapsán dohledaný program 12 účinkujících z fotoreportáže; Staré pušky, Zvlášňý škola a S.A.S. mají status confirmed_performed, ostatní zůstávají announced.
- Nové minimální profily účinkujících `00603`–`00607`: Zvlášňý škola, Poletíme?, Cocotte Minute, Baby Secondhand a Protheus. Další identifikace zůstává otevřená.
- Zdroje: iREPORT post-event report, fotoreportáž Luděk Blovský a archiv Prasofestu. Indexy a čítače aktualizovány; produkční import neproveden.
- Další krok: ověřit Punkrock Xmas 7. 12. 2024 a koncert Horkýže Slíže + Staré Pušky v Ostružné 15. 3. 2024.


### Staré pušky – další koncerty 2024 (2. 12. 2026)

- Event `00192`: Punkrock X-MAS! 2024, 7. 12. 2024, Storm Club Prague, Praha. Post-event archiv The Fialky uvádí Staré Pušky, Nežfaleš, Muerti, Proti Směru, Štamgasty a vlastní set The Fialky v 21:50. Všech šest kapel je evidováno jako confirmed_performed.
- Event `00193`: Horkýže Slíže + Staré Pušky – narozeninový koncert J&W, 15. 3. 2024 od 19:30, Sál IPOS, Jeseník. Oficiální kalendář obce Ostružná a archiv odehraných koncertů Festivaly.eu potvrzují datum, místo i účast obou kapel.
- Nová místa: `00134` Storm Club Prague (ukončil provoz na konci dubna 2025) a `00135` Sál IPOS Jeseník. Aktualizovány indexy, čítače a `_status.json`; produkční import neproveden.
- Negativní kontrola: Brněnecfest 22. 6. 2024 byl prověřen, ale dostupný program Staré Pušky neuvádí; žádný event pro Staré Pušky proto nevznikl.
- Další krok: pokračovat dalšími samostatnými koncerty Starých pušek v roce 2024; poté dohledat koncerty v letech 2023–2024.


### Staré pušky – Punkrock X-MAS 2025 (2. 12. 2026)

- Event `00194`: Punkrock X-MAS 2025, 6. 12. 2025, Futurum Music Bar, Praha. Festivaly.eu uvádí The Fialky + Staré Pušky + další; archiv Nežfaleš potvrzuje uskutečnění akce a jejich vlastní vystoupení.
- Staré Pušky zůstávají announced, protože použitý post-event zdroj nepotvrzuje samostatně jejich odehrání; line-up je neúplný, další účinkující nejsou v použitém zdroji jmenováni.
- Další krok: pět dohledaných festivalových vystoupení Starých pušek v roce 2023 – Tři Sestry Open Air, Mighty Sounds, Punkrock Beach Party, Fest Pod Parou a Punkáči deťom.


## Staré pušky → Punkáči deťom 2023 (2. 12. 2026)

- Event `00195`: Punkáči deťom 2023, 23.–26. 8. 2023, Kemping Rybníky Opatovce, Opatovce (SK), venue `00136`. Dvanáctý ročník, dvě pódia, více než 60 účinkujících. TASR a Trenčín Region potvrzují termín a místo; aftermovie zveřejněné 9. 10. 2023 potvrzuje uskutečnění.
- Line-up obsahuje 54 jmen doložených archivem Darkzin a GoOut; není vydáván za úplný, protože zdroje uvádějí více než 60 účinkujících. The Baboon Show odpadli a nejsou v line-upu.
- Staré pušky `00049` jsou potvrzeny archivem odehraných koncertů Festivaly.eu; přesný den a čas setu nejsou uvedeny. Nežfaleš `00004` potvrzuje oficiální archiv na 26. 8. 2023. Degradace `00119` a Bratislavské Dievčatá `00022` jsou uvedeny v jejich gigografiích Festivaly.eu. Ostatní účastníci zůstávají announced bez individuálního post-event důkazu.
- Aftermovie používá skladbu „Naše firma“ projektu Stará Puška `00025`; nejde o důkaz vystoupení skupiny Staré pušky `00049`, projekty zůstávají oddělené.
- Přidáno místo `00136`, 35 nových minimálních profilů `00608`–`00642`, source profil `source_stare-pusky_punkaci-detom-2023.json`; aktualizovány indexy a čítače. Produkční import neproveden.
- Další krok: dohledat přesný den/čas setu Starých pušek a individuální post-event potvrzení dalších prioritních CZ/SK kapel; poté pokračovat zbývajícími festivalovými větvemi 2023.


### Staré pušky – Tři sestry 38 let Open Air 2023 (2. 12. 2026)

- Event `00196`: Tři sestry 38 let Open Air 2023, 26.–27. 5. 2023, A-park Ledárny Braník, Praha; venue `00137`.
- Zapsáno 11 doložených účinkujících: Pirates of the Pubs, Totální nasazení, Staré pušky, SPS, The Toy Dolls, MZH, Synové výčepu, Doctor P.P., E!E, Vypsaná fiXa a Tři sestry. Post-event reporty potvrzují vystoupení všech jedenácti; Staré pušky hrály 26. 5. přibližně od 17:30.
- Nové plné profily `00643`–`00647` a venue `00137`; šest zdrojů. Aktualizovány profily již existujících kapel, indexy a čítače. Produkční import neproveden.
- Další krok: Mighty Sounds 2023, Punkrock Beach Party 2023 a Fest Pod Parou 2023; hloubka nejvýše 3 hrany.


## Staré pušky → Fest Pod Parou 2023 (2. 12. 2026)

- Event `00197`: Fest Pod Parou 2023 (20. ročník), 27.–29. 7. 2023, areál na Bojišti, Trutnov; venue `00138`.
- AtlasČeska uvádí kompletní rozpis 37 kapel po dnech a časech. Staré Pušky mají set 29. 7. 2023 14:45–15:30. Archiv odehraných koncertů Festivaly.eu uvádí festival mezi odehranými koncerty Starých pušek, proto je jejich účast confirmed_performed.
- Darkzin potvrzuje termín, místo, začátek akce 12:00 a seznam 37 kapel; u Starých pušek má překlep „Steré pušky“. Identifikace je podpořena samostatnou gigografií kapely.
- Nové venue `00138` na Bojišti, Trutnov. Nesmí se zaměnit s existujícím venue Pod parou v Malesicích `00105`.
- Všech 37 účinkujících je propojeno s eventem. Nové profily `00648`–`00667`: Démophobia, Barbar Punk, Paragraf 219, Censorshit, Streetmachine, Ostrov P, G.B.H., Defused, The Ruffianz, Public Serpents, Mad Sin, Non Servium, Colah Colah, N.T.Ä., Blatoidea, Pestpocken, The Carburetors, The Exploited, Dummy Toys a Call the Cops. U 36 účinkujících zatím není individuálně potvrzeno odehrání; Staré pušky jsou potvrzeny.
- Zdrojový profil: `source_fest-pod-parou-2023.json`. Aktualizovány event a venue indexy, čítače, status a profil Starých pušek. Produkční import neproveden.
- Další krok: dohledat a založit zbývajících 14 kapel v kompletní struktuře, připojit je k eventu a potom rozvíjet nové prioritní CZ/SK kořeny do hloubky nejvýše 3 hran.

- Nové profily zahraničních účinkujících `00654`–`00667` doplněny a propojeny; Colah Colah je veden jako samostatný reggae artist, nikoli jako punková kapela. Ostrov P a Public Serpents zůstávají s neúplně ověřenou identitou.
- Další krok: post-event ověřování účasti a rozšíření pěti nových prioritních CZ/SK kořenů (Démophobia, Barbar Punk, Paragraf 219, Censorshit, Streetmachine) do hloubky 3 hran.


## Další objevená větev – Fest Pod Parou 2022

- Oficiální pořadatel potvrzuje XIX. ročník na 28.–30. 7. 2022 v areálu Bojiště Trutnov; venue je již evidováno jako `00138`.
- Oficiální finální programový plakát: `https://podparou.cz/data/2022/foto_interpreti_2022/LINEUP_oprava.png`. Zobrazuje 63 setů na dvou stage během tří dnů.
- Z aktivních nových kořenů jsou v programu Censorshit (`00651`, 29. 7. 2022, Stage B, 20:30) a Streetmachine (`00652`, 30. 7. 2022, Stage A, 16:45). Zpracování eventu 2022 ještě nezačalo; nejprve je nutné deduplikovat všech 63 účinkujících proti `_index_band.json` a dohledat post-event potvrzení.
- Další krok po této rešerši: založit event FPP 2022, propojit existující profily, doplnit chybějící profily a zachovat stage + časy. ID eventu zatím nepřidělovat; aktuální event čítač zůstává `197`.


## Staré pušky → Fest Pod Parou 2022 (2. 12. 2026)

- Event `00198`: Fest Pod Parou 2022 (XIX. ročník), 28.–30. 7. 2022, areál na Bojišti, Trutnov (`00138`).
- Rozhodujícím pramenem je finální oficiální harmonogram zveřejněný 30. 6. 2022: [programový obrázek](https://podparou.cz/data/2022/foto_interpreti_2022/LINEUP_oprava.png), [stránka harmonogramu](https://podparou.cz/novinky/detail/id/2377). Obsahuje 52 setů na Stage A a Stage B; plakát uvádí začátky, nikoli délky setů.
- Pořadatel 25. 6. 2022 výslovně oznámil, že BillyBio a Thalidomide vypadli; v konečném line-upu proto nejsou.
- Všech 52 účinkujících má profil a vazbu na event; nově doplněné profily `00668`–`00686`: Veselí Koníci, Prawda, Acidez, Ignite, Stále Nič, Out of Control, Svoloč, Tass, Ga-Ga Zielone Żabki, Deez Nuts, Perkele, The Varukers, Breakout, Čertůf Punk, Zkrat, Flashback, Biblbroxx, Izerbejdžan a Adam Bomb.
- Časy po půlnoci jsou přiřazeny ke skutečnému kalendářnímu datu: Dukla Vozovna 29. 7.; Breakout a Čertůf Punk 30. 7. V JSON je navíc zachováno pódium `stage`.
- Všech 52 vazeb zůstává `announced`; program dokládá plán, nikoli individuální odehrání. Další krok je dohledat post-event zprávy a kapelní archivy, prioritně pro Staré pušky, Censorshit a Streetmachine.
- Profily Out of Control, Prawda, Breakout a Izerbejdžan zůstávají `unclassified` kvůli nejednoznačné identitě nebo nedostatku spolehlivých biografických údajů.
- Produkční import neproveden.


### Staré pušky → Mighty Sounds 2023 (2. 12. 2026)

- Event `00199`: Mighty Sounds 2023 (17. ročník), 23.–25. 6. 2023, Letiště Čápův dvůr, Tábor; nová venue `00139`.
- Oficiální roční zpráva pořadatele obsahuje harmonogram po dnech a čtyřech scénách; oficiální archiv line-upu uvádí 66 kapel. Event je založen a zatím propojuje 13 již existujících profilů; zbývajících 53 účinkujících čeká na deduplikaci a doplnění.
- Staré pušky `00049`: 25. 6. 2023, 13:45–14:30, Mighty Stage. iREPORT post-event report výslovně popisuje jejich vystoupení – stav `confirmed_performed`.
- Další post-event potvrzení podle iREPORT: Houba `00019`, SPS `00024`, Nežfaleš `00004`, Fast Food Orchestra `00593`, Hentai Corporation `00595` a Paddy and the Rats `00610`. Ostatní aktuálně připojené profily zůstávají `announced`.
- Připojené profily: Staré pušky, Houba, SPS, Vision Days, Nežfaleš, Fast Food Orchestra, Hentai Corporation, V3SKA, Cheers!, Ignite, Paddy and the Rats, Frankie and the Deadbeats a The Rocket Dogz.
- Nová venue `00139`: Letiště Čápův dvůr. Oficiální Aeroklub uvádí Měšice 477, 391 56 Tábor a GPS 49.3960389, 14.7025822; festivalové reporty potvrzují využití letiště.
- Poznámka k dataci: oficiální roční zpráva uvádí provozní období do 26. 6. a warm-up 22. 6.; hlavní koncertní program a post-event reporty pokrývají 23.–25. 6. 2023. Warm-up není sloučen do hlavního festivalového eventu.
- Produkční import neproveden.
- Další krok: dokončit deduplikaci všech 66 kapel z oficiálního archivu, doplnit plné profily a propojení; poté Punkrock Beach Party 15. 7. 2023 a další koncertní síť Starých pušek do hloubky 3 hran.


## Dokončená jednotka – Staré pušky → Mighty Sounds 2023 (2. 12. 2026)

- Event `00199`, venue `00139` – Letiště Čápův dvůr, Tábor.
- Oficiální archiv ročníku má 66 kapel na třech stránkách. Všechny profily jsou deduplikovány a propojeny s eventem; finální programový PDF navíc uvádí Polemic, proto event obsahuje 67 doložených kapelních vazeb (66 archivních + Polemic z finálního programu).
- Program a časy jsou převzaty z oficiálního finálního PDF a zkontrolovány proti roční zprávě pořadatele. Festivalový provoz: 23.–26. 6. 2023; hlavní hudební program: 23.–25. 6.; warm-up 22. 6. je oddělený.
- Nové profily `00687`–`00738`: 52 kapel, každá má samostatný profil, zemi původu z plakátu, důkazní zdroje a unclassified/event-only klasifikaci bez domýšlené biografie.
- 28 kapel má individuální post-event potvrzení ve třech reportech iREPORT z 23., 24. a 25. 6. 2023. Ostatní vazby zůstávají announced.
- Opravené rozpory: V3SKA je v archivním katalogu, ale bez setového času; Polemic je ve finálním programu, ale chybí v katalogu 66; Houba má rozdílný čas konce; finální plakát a roční zpráva se rozcházejí v zařazení Straightline a Swallow's Rose; u Rogers není z dostupných zdrojů určena scéna.
- Čítač kapel `738`, typový index obsahuje `732` profilů (šest starších ID je v indexu vynecháno; žádné z nich nebylo znovu použito). Produkční import neproveden.
- Další krok: navázat koncertní historií prioritních CZ/SK kapel z line-upu do hloubky 3 hran; nejprve prověřit profily Catastrofy, Vision Days, SPS, Nežfaleš, Fast Food Orchestra, Hentai Corporation, Cheers!, V3SKA, Staré pušky a dalších CZ/SK účinkujících.


## Catastrofy – identita, biografia a diskografia (2. 12. 2026)

- Aktivní kořen: Catastrofy `00716` (`band-catastrofy-sk`), Slovensko, Bratislava, thrash metal, vznik 2005. Vlastní Bandzone historie uvádí původní pracovní název Bastards a přejmenování v létě 2005; první koncert koncem června 2006 bez přesného dne a místa.
- Doplněn kompletní profil kapely včetně oficiálních profilů, biografie, ověřených členů v popisu a 18 vydání 2007–2026. Zdrojový profil `source_catastrofy_network_2026.json` obsahuje 7 záznamů.
- První koncert zůstává bez přesného data/venue; Bastards není samostatný profil, protože veřejné vystoupení pod tímto názvem nebylo doloženo.
- Klasifikace zůstává `unclassified`: metodika nemá samostatný kód pro metalové priority, ale Catastrofy spadá do geografického a žánrového rozsahu.
- Mighty Sounds 2023 (`00199`) zůstává announced; individuální post-event potvrzení Catastrofy zatím chybí.
- Festivaly.eu eviduje 33 uskutečněných koncertů/podujatí; jde o index kandidátů, nikoli samostatný důkaz účasti.
- Produkční import neproveden.
- Další krok: ověřit a zpracovat 9 zastávek turné „20 rokov apokalypsy“ (28. 3.–17. 5. 2025), včetně kompletních účinkujících, venues a post-event potvrzení; následně turné Catastrofy & ČAD 2024 a další koncertní síť.

## Brněnecfest XXIII–XXV (2024–2026)

- Založen Brněnecfest XXIII, 22.–23. 6. 2024, nový event 00200; 19 účinkujících, časy 09:00–04:00, venue 00001. Vlastní archiv The Fialky potvrzuje festival a jejich set v 18:55; ostatní účasti zůstávají announced.
- Doplněn Brněnecfest XXIV, 5.–6. 7. 2025, existující event 00189; zachováno 19 kapel v časovaném rozpisu a samostatná alternativní stopa Muerti bez času. The Fialky potvrzují festival a vlastní set v 00:30; Staré pušky jsou také potvrzeny post-event archivem.
- Opraven Brněnecfest XXV, 4.–5. 7. 2026, existující event 00001: původní záznam měl chybně namapované band ID 00004–00021, které odkazovaly na jiné kapely. Vazby byly opraveny na kanonické profily podle indexu kapel; doplněno 18 časovaných účinkujících podle finální tiskové zprávy pořadatele a Houba jako nečasovaná alternativní programová stopa.
- Programové rozpory zachovány: 2025 VHS vs. Muerti; 2026 Inseminační stanice/VHS a Volant/Houba. Finální tisková zpráva 2026 má přednost pro časovaný harmonogram; archiv The Fialky a starší Darkzin varianta jsou připojeny jako samostatné důkazy. Individuálně potvrzené odehrání se nepřenáší na celý line-up.
- Doplněn profil Jaksi Taksi 00739 (Praha, punk rock; rok vzniku ponechán neznámý, pět ověřených alb). Využit existující profil Acidez 00670. Nejednoznačná Banda dostala samostatný event-only profil 00740; neslučovat s jmenovcem Banda z Chrudimi 00098.
- Všechny tři ročníky používají existující fyzické venue 00001; nevznikla duplicitní místa. Zdroje evidují varianty adres Nádražní 270, Podlesí 9 a Composite Components bez svévolného přepisování adresy.
- Vytvořen zdrojový profil source_brnenecfest_2024_2026.json s 8 zdroji. Aktualizovány band profily o koncertní vazby, indexy, čítače a _status.json.
- Aktuální čítače: band 740 (734 profilů v indexu), venue 139, event 200, tour 3. Produkční import neproveden.
- Další krok: individuálně ověřovat post-event účasti a rozvíjet koncertní historii prioritních kapel z Brněnecfestu do hloubky nejvýše 3 hran; přednostně Jaksi Taksi, SPS, Nežfaleš, Vision Days, Driák, Inseminační stanice a E!E.


## Ročníkový průchod 2022 – zahájení (2. 12. 2026)

- Na pokyn uživatele se výzkum nově řídí prioritou celých ročníků: nejprve kompletně 2022, poté 2021 a stejným způsobem všechny další starší roky. Žádná větev z novějšího ročníku nesmí přeskočit nedokončený rok.
- Při zahájení obsahoval `_index_event_2022.json` čtyři eventy: `00132`, `00133`, `00198` a `00202`. To samo o sobě nedokládá úplnost ročníku.
- Oficiální archivy Houby, E!E, The Fialky, !V.V.Ú. a Punk Floid odhalují další koncerty a festivaly 2022, které je nutné deduplikovat proti existujícím eventům a postupně zpracovat.
- Nový kandidát `00216`: Houba + Kohout plaší smrt + Sex Deviants, 15. 4. 2022, Bunkr Music Club, Liberec. Založen podle oficiálního archivu Houby; všechny tři účasti zůstávají `announced`, protože samostatný post-event důkaz zatím chybí.
- Použito existující venue `00016` a existující profily kapel `00019`, `00482`, `00016`; nové entity nebyly vytvořeny. Zdroj `source_2022_houba_bunkr_liberec.json` propojuje důkaz s eventem, kapelami a místem.
- Další dohledané kandidáty z oficiálního archivu Houby (15. 4., 23. 4., 23.–24. 6., 22.–23. 7., 19.–20. 8., 26. 8., 23.–24. 9. a 15. 10. 2022) je nutné rozlišit podle úplného programu; samotné stránky Houby často uvádějí jen místo a kapely „festival“.
- Produkční import neproveden.


## Krásný Volant Fest 2022 – Punk Floid (2. 12. 2026)

- Event `00217`: Krásný Volant Fest 2022, 19.–20. 11. 2022, ABC Klub Pardubice (`00010`).
- Oficiální stránka Punk Floid uvádí kompletní line-up osmi účinkujících a harmonogram: V.P.R., Záviš, Tragedis, Peshata, Punk Floid, Volant, The Fialky a Žádnej stres. Poslední set 00:00–00:45 patří 20. 11.
- Všech osm kapel je propojeno na existující profily; žádná nová kapela ani venue nebyla založena.
- Účasti zůstávají `announced`, protože stránka je programový listing a individuální post-event potvrzení zatím chybí.
- Source profil: `source_krasny_volant_fest_2022_punkfloid.json`. Produkční import neproveden.
- Další krok: zpracovat další doložené akce z oficiálního archivu Punk Floid 2022 a porovnat je s archivy ostatních prioritních kapel.


## Punk Floid + Volant – Vagon Praha (2. 12. 2026)

- Event `00218`: Punk Floid + Volant, 11. 11. 2022, Vagon Music Pub & Club, Praha (`00014`).
- Oficiální stránka Punk Floid uvádí dveře 19:30, Punk Floid 21:00, Volant 22:00, vstupné 200 Kč a afterparty od půlnoci.
- Použity existující profily Punk Floid `00018`, Volant `00058` a venue `00014`. Druhý záznam Vagon `00048` má stejnou adresu; pro novou vazbu byl zvolen existující záznam s oficiálním názvem Vagon Music Pub & Club `00014`, duplicita zůstává k auditu.
- Účasti zůstávají announced; chybí nezávislé post-event potvrzení.
- Source profil: `source_punk_floid_volant_vagon_2022.json`. Produkční import neproveden.


## Fest jak Pěst 2022 – Zábřeh (2. 12. 2026)

- Event `00219`: Fest jak Pěst 2022, 5. 11. 2022, velký sál Kulturního domu Zábřeh (`00142`).
- Oficiální stránka Punk Floid a program Zábřežské kulturní uvádějí šest kapel: Blank Out, E!E, Volant, Punk Floid, Muerti a Zatrest; doložené začátky setů 17:30–23:00 a vstupné 290/350 Kč.
- Nové venue `00142`: Kulturní dům Zábřeh, Československé armády 835/1, 789 01 Zábřeh; provozovatel Zábřežská kulturní, s.r.o. Adresa doložena dokumentem provozovatele.
- Účasti zůstávají announced; programové zdroje zatím nedokládají individuální odehrání.
- Source profil: `source_fest_jak_pest_2022_zabreh.json`. Produkční import neproveden.


## Za koule punk fest 2022 – Praha (2. 12. 2026)

- Event `00220`: Za koule punk fest 2022, 23. 6. 2022, Music Club Modrá Vopice, Praha (`00022`).
- Oficiální stránka Punk Floid uvádí osm účinkujících: Punk Floid, The Fialky, E!E, Volant, Houba, Kohout plaší smrt, Blank Out a Supertesla. Přesné časy setů nejsou uvedeny.
- Všech osm účinkujících má existující profily; použito existující venue `00022`.
- Účasti zůstávají announced; chybí individuální post-event potvrzení.
- Source profil: `source_za_koule_punk_fest_2022.json`. Produkční import neproveden.


## Happy Punk 8! 2022 – Nové Mesto nad Váhom (2. 12. 2026)

- Event `00222`: Happy Punk 8! (2020+2021+2022), 14.–15. 5. 2022, Klub Za Rampami, Nové Mesto nad Váhom (`00143`).
- Oficiální program Punk Floid uvádí 10 kapel a kompletní harmonogram 14:00–01:00; poslední set BOX začíná po půlnoci 15. 5. Vstupné 13 €.
- Retrospektiva kapely Skôr či Neskôr potvrzuje, že se akce uskutečnila; Skôr či Neskôr a Punk Floid jsou označeni confirmed_performed, ostatní kapely zatím announced.
- Nové venue `00143`: Klub Za Rampami, Trenčianska 1189, 915 01 Nové Mesto nad Váhom, SK; provoz 2012–leden 2024. Historický záznam zůstává samostatný.
- Nová kapela `00767`: BOX, Trenčín, SK; Bandzone profil dokládá žánr rock'n'roll a diskografii 2015–2019. Zařazena mezi prioritní CZ/SK punkové kapely.
- U event ID byla zjištěna nekonzistence: předchozí `_counters.json` uváděl `event:220`, ale v indexu 2026 již existoval event `00221`. Po vytvoření eventu `00222` je čítač opraven na 222. Čítače venue a band jsou nyní 143 a 767.
- Source profil: `source_happy_punk_8_2022.json`. Produkční import neproveden.


## Punkový večírek 16 a Melodka – Punk Floid 2022 (2. 12. 2026)

- Event `00223`: Punkový večírek 16, 15. 10. 2022, areál Na Bojišti, Trutnov (`00138`). Oficiální stránka Punk Floid uvádí N.V.Ú., Punk Floid, Houba, Volant, Dukla Vozovna, VHS, Zaseklý stroje a Anti Anti Anti; archiv Volantu doplňuje čas vlastního setu 17:30 a název 16. ročníku. Všechny účasti zatím announced.
- Nové profily `00768` Zaseklý stroje (Příbram, CZ, thrash-punk; prioritní) a `00769` Anti Anti Anti (Köln, DE, thrash-punk; event-only rozsah pro zahraniční kapelu).
- Event `00224`: Punk Floid + Volant, 27. 10. 2022, Melodka Brno (`00127`). Dveře 19:00, Punk Floid 20:30, Volant 21:45, vstupné 200 Kč.
- Oba eventy mají samostatné source profily. Produkční import neproveden.
- Další krok: pokračovat dalšími kandidáty z roku 2022; rok 2021 zůstává blokovaný do úplného uzavření 2022.


## Fesťák pro Ukrajinu 2022 – Zábřeh (2. 12. 2026)

- Event `00225`: Fesťák pro Ukrajinu (alternativní název Koncert pro Ukrajinu), 22. 3. 2022, Kulturní dům Zábřeh (`00142`), 17:00–24:00, volitelné vstupné 100–400 Kč + dobrovolný příspěvek.
- Městský zpravodaj Zábřehu uvádí úplný program: O5 a Radeček, Punk Floid, Vlny, Sioux, Atom, A.M.Úlet, Junior Big Band Zábřeh, DJs Wentoline a Hanyss.
- Vytvořeno osm event-only profilů `00770`–`00777` pro účinkující bez ověřené identity/biografie; všechny zůstávají unclassified a jejich další koncertní historie se nesmí rozšiřovat bez identifikačního důkazu. Punk Floid používá existující profil `00018`.
- Místo je existující Kulturní dům Zábřeh `00142`; žádná duplicita venue.
- Stav eventu zůstává unknown, protože program a předkoncertní zprávy neprokazují skutečné odehrání.
- Source profil: `source_festak_pro_ukrajinu_2022.json`. Produkční import neproveden.


## Lucky Pery – Punk Floid, Tragedis a Do řady! (2. 12. 2026)

- Event `00226`: Punk Floid + Tragedis + Do řady!, 2. 4. 2022, Lucky Pery club, Jindřichův Hradec (`00144`). Oficiální archiv Punk Floid a archiv Darkzin potvrzují datum, místo a všechny tři kapely.
- Nové venue `00144`: Lucky Pery club, 9. května 256, 377 01 Jindřichův Hradec II, GPS 49.1537985, 14.9975952, kapacita přibližně 250. Adresu potvrzují Firmy.cz, GoOut a Darkzin; Bandzone uvádí alternativní adresní zápis Rezkova 256, který zůstává otevřený.
- Časy ani vstupné nebyly v použitých zdrojích doloženy. Účasti zůstávají announced; post-event potvrzení chybí.
- Source profil: `source_lucky_pery_2022.json`. Produkční import neproveden.


## 35 let E!E – Junior Klub Příbram (2. 12. 2026)

- Event `00227`: 35 let E!E, 7. 5. 2022, Junior Klub Příbram (`00145`), venkovní stage, začátek 14:00.
- Dobová zpráva uvádí kompletní line-up: Přísun Povolen, Totální nasazení, The Fialky, Volant, SPS a E!E. Post-event report z 13. 11. 2022 potvrzuje, že se oslava uskutečnila a uvedené kapely vystoupily.
- Známé časy: Přísun Povolen 14:00, Totální nasazení 15:30, The Fialky 16:45, SPS 19:45, E!E 20:30. Přesný čas Volantu nebyl doložen a zůstává null.
- Nové venue `00145`: Junior Klub Příbram, Příbram VIII 39, 261 01 Příbram, CZ; událost proběhla na venkovní stage v areálu klubu.
- Nová prioritní kapela `00778`: Přísun Povolen, Praha, CZ, punk-rock, vznik 2016.
- Source profil: `source_35_let_ee_2022.json`. Produkční import neproveden.


## E!E + Nástroj snahy – Vagon a Sportkemp Orlík (2. 12. 2026)

- Event `00228`: E!E + Nástroj snahy, 12. 3. 2022, Vagon Praha (`00014`). Oficiální archiv E!E uvádí Nástroj snahy jako hosta; časy a vstupné nebyly dohledány. Stav účastí announced.
- Event `00229`: E!E + Nástroj snahy, 11. 6. 2022, Sportkemp Orlík – Velký Vír (`00146`), 20:00–00:00, vstupné 250 Kč. Archiv proběhlých koncertů Nástroje snahy potvrzuje uskutečnění akce a oba účinkující.
- Nová prioritní kapela `00779`: Nástroj snahy, Příbram, CZ, schoolpunk, vznik 1993; doplněna diskografie 27 položek podle Bandzone a oficiálního webu.
- Nové venue `00146`: Sportkemp Orlík – Velký Vír, lokalita Kožlí; adresní katalogy používají různé zápisy, proto není doplněna přesná GPS.
- Source profily: `source_ee_nastroj_snahy_vagon_2022.json` a `source_ee_nastroj_snahy_sportkemp_2022.json`. Produkční import neproveden.


## Punk Rock Night Harrach off – Harrachov (2. 12. 2026)

- Event `00230`: Punk Rock Night Harrach off, 5. 2. 2022, Sklářská chalupa, Harrachov (`00147`).
- Archivy E!E a Volantu uvádějí Volant, E!E a Veselé Koníky; oficiální archiv odehraných koncertů The Fialky uvádí stejný den a stejné místo. Line-up propojen se čtyřmi existujícími profily.
- Volant uvádí vlastní set od 18:00; archiv E!E uvádí čas akce 20:00–23:55. Rozdílné údaje jsou zachovány jako samostatné důkazy.
- Nové venue `00147`: Sklářská chalupa, Harrachov 416, 512 46 Harrachov, GPS 50.7768258, 15.4217838; ověřeno oficiálním webem a katalogy.
- Event je označen occurred na základě archivů odehraných koncertů kapel.
- Source profil: `source_punk_rock_night_harrachov_2022.json`. Produkční import neproveden.


## E!E unplugged – Palác Akropolis (2. 12. 2026)

- Event `00231`: E!E unplugged – Na Kovárně, 13. 4. 2022, Klub Palác Akropolis, Praha (`00148`), začátek 19:00.
- Archiv proběhlých koncertů E!E potvrzuje datum, čas, název vystoupení a fyzické místo. „Na Kovárně“ zůstává součástí názvu vystoupení, nikoli samostatnou venue.
- Nové venue `00148`: Palác Akropolis, Kubelíkova 1548/27, 130 00 Praha 3 – Žižkov; oficiální web a Prague City Tourism potvrzují adresu a historii budovy.
- Event status occurred; source profil `source_ee_unplugged_palac_akropolis_2022.json`. Produkční import neproveden.


## E!E a SPS – Divadlo Pod čarou, Písek (2. 12. 2026)

- Event `00232`: E!E a SPS, 23. 4. 2022, Divadlo Pod čarou, Písek (`00129`). Detail koncertu Bandzone potvrzuje datum, obě kapely a adresu Tyršova 431/28, 397 01 Písek.
- Event status occurred; oba účinkující confirmed_performed. Čas a vstupné nebyly uvedeny.
- Použity existující profily E!E `00074`, SPS `00024` a venue `00129`; žádná nová entita.
- Source profil: `source_ee_sps_pisek_2022.json`. Produkční import neproveden.


## E!E v Ponorce – Litvínov (2. 12. 2026)

- Event `00233`: E!E v Ponorce, 29. 4. 2022, Hudební klub Ponorka, Litvínov (`00149`), začátek 20:00.
- Archiv proběhlých koncertů E!E potvrzuje datum, místo, vlastní vystoupení a jméno dalšího účinkujícího George. E!E je confirmed_performed; George zůstává announced.
- Nové venue `00149`: Hudební klub Ponorka, Podkrušnohorská 1720, 436 06 Litvínov, otevřen 12. 6. 2010; oficiální web a Citadela potvrzují, že jde o samostatný klub v podzemí komplexu.
- Nový event-only profil `00780` George: identita a původ nejsou ověřeny; další historie se nerozšiřuje.
- Source profil: `source_ee_ponorka_litvinov_2022.json`. Produkční import neproveden.


## Punkrock na Hřebíkárně – Chomutov (2. 12. 2026)

- Event `00234`: Punkrock na Hřebíkárně 2022, 17. 6. 2022, areál Hřebíkárna, Chomutov (`00150`), 15:30–22:00.
- Detail koncertu Bandzone uvádí kompletní line-up a časy: Dilemma in Cinema 16:15–17:00, Volant 17:30–18:15, Znouzectnost 18:45–19:30, Totální nasazení 20:00–20:45, E!E 21:15–22:00. Kronika města Chomutova potvrzuje, že se akce uskutečnila.
- Nové venue `00150`: Hřebíkárna Chomutov, Bezručova 5877, 430 03 Chomutov; oficiální kontakt a městská kronika potvrzují adresu a kulturní využití areálu.
- Opraven chybný odkaz na Znouzectnost: správný profil je `00009` (`band-znouzectnost-cz`), nikoli `00011` (Vision Days). V indexu existuje i duplicitní profil Znouzectnosti `00244`; pro event byl zvolen starší profil `00009` s více zdroji, duplicita zůstává k auditu.
- Event status occurred; všech pět účastí confirmed_performed.
- Source profil: `source_punkrock_hrebikarna_2022.json`. Produkční import neproveden.


## Koupák fest 2022 – Strašice (2. 12. 2026)

- Event `00235`: Koupák fest 2022, 18.–19. 6. 2022, Areál Koupák, Strašice (`00151`). Detail Bandzone uvádí 10 účinkujících: Našrot, V.T. Marvin, Apple Juice, Sex Deviants, E!E, Bradavice, Drunken Rabbits, N.V.Ú., Rambanbám a Petr a písně.
- E!E je confirmed_performed díky archivu proběhlých koncertů; ostatní účasti zatím announced. Časy setů nejsou doloženy.
- Nové venue `00151`: Areál Koupák, Strašice; přesná uliční adresa a GPS nebyly nalezeny, proto zůstává pouze lokalizační adresa bez souřadnic.
- Nové profily `00781` Našrot (Havlíčkův Brod, hardcore-crossover; prioritní), `00782` Drunken Rabbits a `00783` Petr a písně (event-only, unclassified).
- Source profil: `source_koupak_fest_2022_strasice.json`. Produkční import neproveden.


## E!E a Tragedis – Katovice (2. 12. 2026)

- Event `00236`: E!E a Tragedis, 22. 7. 2022, Klubovna Kluziště Katovice (`00152`). Detail Bandzone potvrzuje oba účinkující, datum a místo; archiv proběhlých koncertů E!E potvrzuje účast E!E.
- Nové venue `00152`: Klubovna Kluziště Katovice. Přesná ulice, GPS, čas a vstupné nebyly v dostupných zdrojích uvedeny, proto zůstávají null.
- E!E je confirmed_performed; Tragedis zůstává announced.
- Source profil: `source_ee_tragedis_katovice_2022.json`. Produkční import neproveden.


## XV. Punk Fest – Chlístov (2. 12. 2026)

- Event `00237`: XV. Punk Fest, 1.–2. 7. 2022, Pod Chlístovskou skalou, Chlístov u Havlíčkova Brodu (`00153`). Dvě položky Bandzone se stejným názvem a termínem byly sloučeny do jednoho festivalu.
- Hlavní detail uvádí 15 účinkujících včetně Našrot, The Exploited, Los Fastidios, Starts, Human DogFood, PURGEN, SPS, Just War, HNF, Konflikt, VT Marvin, Totální nasazení, Zeměžluč, Aggressive Tyrants a E!E. Druhá položka doplňuje Projekt-X. Text uvádí i další nejmenované účinkující, takže line-up zatím není úplně uzavřen.
- E!E je confirmed_performed podle archivu proběhlých koncertů; ostatní účasti zatím announced.
- Nové venue `00153`: Pod Chlístovskou skalou, Chlístov; přesná uliční adresa a GPS nejsou uvedeny.
- Nové profily `00784` Starts (DE, event-only), `00785` Human DogFood (FR, event-only), `00786` Projekt-X (Havlíčkův Brod, thrash metal) a `00787` HNF (event-only, identita neověřena).
- Source profil: `source_xv_punk_fest_2022_chlistov.json`. Produkční import neproveden.


## Altros Rockfest 2022 – Roudnice nad Labem (2. 12. 2026)

- Event `00238`: Altros Rockfest 2022, 8.–9. 7. 2022, letní scéna Zámecké zahrady v Roudnici nad Labem (`00154`), 13:00–23:59, vstupné 250–450 Kč.
- Festivalový přehled uvádí Gaia Mesiah, Törr, E!E, Hentai Corporation, SPS, Fatal Punishment, Steelfaith, DC Radio a další. E!E je potvrzeno v archivu proběhlých koncertů; ostatní účasti zatím announced.
- Nové venue `00154`: Zámecká zahrada Roudnice nad Labem; přesná uliční adresa a GPS nejsou uvedeny.
- Nové event-only profily `00788`–`00792`: Gaia Mesiah, Törr, Fatal Punishment, Steelfaith a DC Radio; jejich další historie se nerozšiřuje bez identifikačního ověření.
- Úplný line-up zůstává otevřený, protože festivalový přehled uvádí také další nejmenované kapely.
- Source profil: `source_altros_rockfest_2022.json`. Produkční import neproveden.


## Tři sestry – Letní open air tour 2022 (2. 12. 2026)

- Nové turné `00004`: Tři sestry – Letní open air tour 2022. Založen nadřazený záznam v `_tour.json`; první tři doložené zastávky jsou eventy `00239`–`00241`.
- `00239` – 27. 5. 2022, Pardubický pivovar – Pernštejn, Pardubice (`00155`); E!E, Tři Sestry, MZH.
- `00240` – 4. 6. 2022, Koupaliště a kemp Jablonné v Podještědí (`00156`); E!E, Tři Sestry, MZH.
- `00241` – 10. 6. 2022, Amfiteátr Plaza, Plzeň (`00157`); E!E, Tři Sestry, MZH.
- Nová místa `00155`–`00157` mají ověřené adresy/GPS a samostatné profily. U Jablonného je zaznamenán rozdílný zápis adresy Markvartice č. 21/22; ponechán katalogový zápis a ověřené GPS.
- E!E je confirmed_performed podle archivu proběhlých koncertů; Tři Sestry a MZH zatím announced podle detailů koncertů. Časy setů nebyly uvedeny.
- Turné je zatím částečné: další zastávky z roku 2022 budou dohledány a připojeny k témuž tour ID. Produkční import neproveden.


## Tři sestry 37 let open-air – Praha (2. 12. 2026)

- Event `00242`: Tři sestry 37 let open-air, 20.–21. 5. 2022, Stadion u Erpetu Smíchov, Praha (`00158`).
- Oficiální detail Bandzone uvádí adresu Strakonická 1235/19 a kompletní harmonogram 11 kapel ve dvou dnech: Apple Juice, Plexis, SPS, Inekafe, The Varukers, Ešus, Pirates of the Pubs, MZH, Doctor P.P., E!E a Tři Sestry.
- E!E je confirmed_performed podle vlastního archivu; ostatní účasti zatím announced podle programu.
- Nové venue `00158`: bývalé fotbalové hřiště u Erpetu na Smíchově, využité jako dočasný open-air areál pro výroční akci.
- Nová prioritní kapela `00793`: Ešus, Kozojedy, CZ, punk rock; diskografie a další historie zůstávají otevřené.
- Akce je samostatná výroční oslava, není součástí turné `00004`.
- Source profil: `source_tri_sestry_37_let_open_air_2022.json`. Produkční import neproveden.


## Petrovice fest 2022 – Petrovice u Sedlčan (2. 12. 2026)

- Event `00243`: Petrovice fest 2022, 18.–19. 6. 2022, Tréninkové hřiště SK Petrovice (`00159`), začátek 16:00, vstupné 590 Kč v předprodeji.
- Line-up a časy: E!E 18:00–18:50, Visací Zámek 19:30–20:45, Tři Sestry 21:30–23:30, MZH 00:00–00:50 (už 19. 6.). Všechny účasti confirmed_performed.
- Oficiální historie Petrovice festu potvrzuje, že ročník 2022 byl sedmý a vystoupily Tři Sestry a Visací Zámek; archiv akce doplňuje E!E a MZH i kompletní harmonogram.
- Nové venue `00159`: Tréninkové hřiště SK Petrovice, Petrovice u Sedlčan 197, 262 55 Petrovice, GPS 49.552621, 14.336261; oficiální web festivalu.
- Event je samostatný festival, není součástí turné `00004`. Produkční import neproveden.


## E!E a Slobodná Európa – Hrad Špilberk (2. 12. 2026)

- Event `00244`: E!E a Slobodná Európa, 11. 8. 2022, Hrad Špilberk – hlavní nádvoří, Brno (`00160`). Detail Bandzone potvrzuje obě kapely, datum a adresu Špilberk 210/1.
- E!E je confirmed_performed podle archivu proběhlých koncertů; Slobodná Európa zatím announced. Čas a vstupné nebyly uvedeny.
- Nové venue `00160`: Hrad Špilberk – hlavní nádvoří; samostatný koncertní prostor v areálu hradu, nikoli celý hrad.
- Source profil: `source_ee_slobodna_europa_spilberk_2022.json`. Produkční import neproveden.


## Magmafest 2022 – Jihlava (2. 12. 2026)

- Event `00245`: Magmafest 2022, 12.–13. 8. 2022, Letní kino / Amfiteátr Březinovy sady Jihlava (`00161`).
- Archiv festivalu potvrzuje termín a místo; archiv proběhlých koncertů E!E potvrzuje vystoupení E!E 12. 8. 2022. Ostatní line-up zatím není ověřen.
- Nové venue `00161`: Amfiteátr Březinovy sady Jihlava, Březinovy sady 4733/16, 586 01 Jihlava; aliasy Letní kino Jihlava a Letní kino Heulos jsou sloučeny do jedné fyzické lokace.
- Event status occurred, E!E confirmed_performed; úplný line-up a časy zůstávají otevřené.
- Source profil: `source_magmafest_jihlava_2022.json`. Produkční import neproveden.


## Podzimní (mini)turnE!Ečko 2022 (2. 12. 2026)

- Nové turné `00005`: Podzimní (mini)turnE!Ečko 2022, pět zastávek `00246`–`00250`.
- `00246` – 15. 9. 2022, BassWood Republic, Náchod (`00162`), 18:00; E!E, The Fialky, Bez Šance, Nukleární Hovada, Dewdrop.
- `00247` – 14. 10. 2022, 15 minut music club, Olomouc (`00163`); E!E, The Fialky, Zákaz vězdu. Tři duplicitní záznamy stejného dne a místa byly sloučeny do jediného eventu; třetí detail doplnil Zákaz vězdu.
- `00248` – 15. 10. 2022, BassWood Republic, Náchod (`00162`); E!E, The Fialky, Bez Šance.
- `00249` – 28. 10. 2022, mcFABRIKA, České Budějovice (`00015`); E!E, The Fialky.
- `00250` – 29. 10. 2022, Pohoda, Sedlčany (`00164`); E!E, The Fialky, Zlomená čtrnáctka.
- Nové prioritní profily `00794` Nukleární Hovada (Jičín, punk rock, 2007), `00796` Zákaz vězdu (Myslechovice, punk rock, 2002) a `00797` Zlomená čtrnáctka (Sedlčany, punk rock, 2012); `00795` Dewdrop je unclassified death-grind.
- Nová místa `00162` BassWood Republic (historická, uzavřeno; Kladská 101, Náchod), `00163` 15 minut music club (Komenského 914/31, Olomouc), `00164` Pohoda (Havlíčkova 514, Sedlčany). mcFABRIKA zůstává existující venue `00015`.
- E!E a The Fialky jsou confirmed_performed; další účasti jsou zatím announced podle detailů koncertů. Produkční import neproveden.


## Open air 37 let Tři sestry / Braník – Erpet Smíchov (2. 12. 2026)

- Event `00251`: Open air 37 let Tři sestry / Braník, 21. 4. 2022, Erpet Smíchov, Praha (`00158`).
- Bandzone detail uvádí Tři Sestry, E!E, Doctor PP a Nízkou úroveň. E!E je confirmed_performed podle archivu proběhlých koncertů; ostatní účasti jsou zatím announced.
- Použita existující venue `00158` Stadion u Erpetu Smíchov, protože jde o stejný fyzický areál jako open-air akce 20.–21. 5. 2022; adresa je doložena u květnové akce.
- Event status occurred; čas a vstupné nebyly doloženy. Produkční import neproveden.


## E!E, Vysoké Napětí a VPV – Bařice-Velké Těšany (2. 12. 2026)

- Event `00252`: E!E, Vysoké Napětí a VPV, 4. 11. 2022, Beseda, Bařice-Velké Těšany (`00165`). Detail Bandzone a archiv E!E potvrzují datum, místo a tři kapely.
- E!E je confirmed_performed; Vysoké Napětí a VPV zatím announced. Čas a vstupné nebyly uvedeny.
- Nové venue `00165`: Beseda, Bařice-Velké Těšany; přesná budova, ulice a GPS nejsou potvrzeny. Není zatím slučována s obecním kulturním domem.
- Source profil: `source_ee_vysoke_napeti_vpv_beseda_2022.json`. Produkční import neproveden.


## Křest alba E!E – PBbowling Na Chmelnici (2. 12. 2026)

- Event `00253`: Křest nového alba E!E – Poslední Me!eNU, 11. 11. 2022, PBbowling bar Na Chmelnici, Příbram (`00166`), 20:00, vstupné 200 Kč.
- Detail Bandzone potvrzuje datum, čas, místo, cenu a E!E.
- Nové venue `00166`: PBbowling bar Na Chmelnici, Aloise Jiráska 264, 261 01 Příbram IV; podnik má dvě bowlingové dráhy, salonky a pořádá živé koncerty.
- Event status occurred; E!E confirmed_performed. Produkční import neproveden.


## Punk Party v Rendě – Roudnice nad Labem (2. 12. 2026)

- Event `00254`: Punk Party v Rendě, 12.–13. 11. 2022, Club Renda, Roudnice nad Labem (`00167`), 20:00–00:55, vstupné 200 Kč v předprodeji / 250 Kč na místě.
- Detail Bandzone potvrzuje E!E, datum, místo, adresu Rvačov 136 a časy; E!E je confirmed_performed.
- Nové venue `00167`: Club Renda, Rvačov 136, 413 01 Roudnice nad Labem, GPS 50.423559, 14.257469.
- Source profil: `source_punk_party_v_rende_2022.json`. Produkční import neproveden.


## Brněnecfest XXI 2022 – post-event ověření (2. 12. 2026)

- Existující event `00202` zůstává jediným záznamem Brněnecfestu XXI; žádná duplicita nevznikla. Datum 25.–26. 6. 2022, areál hasičského hřiště za teplárnou / hasičské hřiště Vitka, Brněnec (`venue 00001`).
- Archiv Darkzin uchovává 19 setů od 09:20 do 04:00. Festivaly.eu uvádí 18 kapel; Bandzone profily Vision Days, Zputnik, Totální nasazení a Malomocnost Prázdnoty potvrzují festivalový záznam, ale v agregovaném programu uvádějí jen část kapel. Rozpor 18 vs. 19, zejména P.U.M., zůstává otevřen.
- Oficiální dokument Vision Days zveřejněný 28. 12. 2024 výslovně označuje záběry jako dokument Brněnecfest 2022 a uvádí po jedné písni od The Fialky, Volant, Inseminační stanice, Malomocnost Prázdnoty a Muerti. U těchto pěti účastí změněn stav na `confirmed_performed`; dalších 14 zůstává `announced`.
- Identita Průser v eventu (`00759`, `band-pruser-event-unknown`) zůstává neověřená; neslučovat s jinými kapelami stejného jména bez důkazu.
- Zdroje: Darkzin (archivní program a časy), Festivaly.eu (datum a lineup 18), Bandzone (koncertní archiv účinkujících), oficiální Vision Days YouTube (post-event důkaz pěti setů), oficiální historie Vision Days (kapela uvádí, že 25. 6. pořádala Brněnecfest).
- Další krok: dokončit individuální potvrzení zbývajících 14 účastí a identitu Průser; prověřit koncertní síť prioritních účinkujících v roce 2022 do hloubky nejvýše 3 hran. Ročník 2022 není uzavřen a rok 2021 se nesmí začít.
- Produkční import neproveden.


## Brněnecfest XXI 2022 – další post-event ověření (2. 12. 2026)

- Devět dalších účastí je potvrzeno samostatnými archivními profily kapel Darkzin, které uvádějí Brněnecfest XXI dne 25. 6. 2022 mezi minulými akcemi: Tragedis, Driák, Totální nasazení, Vision Days, SPS, Acidez, E!E, Dukla Vozovna a Zputnik.
- Spolu s pěti kapelami doloženými přímo dokumentem Vision Days (The Fialky, Volant, Inseminační stanice, Malomocnost Prázdnoty, Muerti) je nyní `confirmed_performed` 14 z 19 kapel.
- Zbývajících pět: P.U.M., VHS, Punk Floid, Průser a Bez šance. Zůstávají `announced`; pouhý archivní program ani společný Bandzone listing nepovyšujeme na post-event důkaz.
- Festivaly.eu stále uvádí 18 jmen a vynechává P.U.M.; Darkzinův archivní program uvádí 19 jmen. Rozpor zachovat.
- Další krok: dohledat individuální post-event důkaz zbývajících pěti kapel a ověřit identitu Průser bez slučování jmenovců. Rok 2021 nezačínat.
- Produkční import neproveden.


## Brněnecfest XXI 2022 – potvrzení 4 dalších kapel (2. 12. 2026)

- P.U.M. (`00021`) – `confirmed_performed`; individuální koncertní archiv Bandzone uvádí Brněnecfest XXI 25. 6. 2022.
- VHS (`00073`) – `confirmed_performed`; archiv uskutečněných koncertů Festivaly.eu uvádí Brněnecfest 2022 dne 25. 6. 2022.
- Punk Floid (`00018`) – `confirmed_performed`; individuální koncertní archiv Bandzone uvádí Brněnecfest XXI 25. 6. 2022.
- Bez šance (`00031`) – `confirmed_performed`; oficiální historie kapely uvádí, že v létě 2022 odehrála festivaly včetně Brněnec Festu.
- Celkem je potvrzeno 18 z 19 programových účastí. Jedinou otevřenou položkou je Průser (`00759`), u něhož je třeba ověřit identitu i skutečné odehrání. Neslučovat stejnojmenné kapely bez důkazu.
- Zdroje uloženy do eventu `00202`; produkční import neproveden. Rok 2021 nezačínat.


## Brněnecfest XXI 2022 – identifikační prověření Průser (2. 12. 2026)

- Jediná stále nepotvrzená položka je Průser (`00759`), plánovaný podle harmonogramu Darkzin na 02:20–03:10.
- Byly nalezeny nejméně dva odlišné veřejné profily stejného jména: (a) Průser punk-rock / Litvínov, Bandzone profil uvádí vznik v roce 1993 a repertoár z let 1993–1996; (b) Průser / Bohušovice nad Ohří, Bandzone profil uvádí začátek zkoušení na jaře 2014. Bez důkazu je neslučovat.
- Darkzin archiv Vagonu eviduje 5. 2. 2022 koncert „VISION DAYS + DRIÁK + PRůSER“ v Praze. Je to stopa, že Průser vystupoval v koncertním okruhu těchto kapel, ale neprokazuje Brněnecfest a sama o sobě neidentifikuje festivalový Průser.
- Festivaly.eu uvádí Průser v lineup Brněnecfestu 2022; Darkzin archiv uvádí časový slot. To potvrzuje pozvání / plánovaný program, nikoli skutečné odehrání. Stav proto zůstává `announced`.
- Zdroje: Bandzone Průser Litvínov (`https://bandzone.cz/pruser?at=info`), Bandzone Průser Bohušovice (`https://bandzone.cz/proosaires`), Darkzin Vagon (`https://collaborate.darkzin.cz/kluby-cesko/vagon/`).
- Další krok: hledat fotografie, reportáž, video, příspěvek kapely nebo pořadatele z noci 25./26. 6. 2022, který jmenuje Průser a ideálně uvádí sestavu či město. Neprovádět automatické sloučení.
- Rok 2021 nezačínat; produkční import neproveden.


## Brněnecfest XXI 2022 – další primární zdroje a kontrola (2. 12. 2026)

- Punk Floid (`00018`): potvrzeno vlastní stránkou kapely „BRNĚNEC – Brněnec Fest“, s datem 25. 6. 2022 a komentářem po vystoupení.
- E!E (`00074`): oficiální koncertní archiv uvádí Brněnec fest 25. 6. 2022, 23:30–00:40. Tentýž den je uveden také Kouty fest 17:30–18:20; časový rozestup nevylučuje obě vystoupení.
- SPS (`00024`): oficiální novinky SPS z 4. 6. 2022 uvádějí 25. 6. Rousínov – RousFest 16:45 a Brněnec – Punkfest 21:00. Dva koncerty jsou časově možné; Brněnec je výslovně uveden.
- Vision Days (`00011`): nalezen celý oficiální záznam koncertu natočeného na Brněnec fest, zveřejněný 26. 6. 2022.
- Po zapracování zdrojů je stav 18/19 potvrzených účastí. Jedinou otevřenou položkou je Průser (`00759`), plánovaný 02:20–03:10 dne 26. 6. 2022. Festivalový program prokazuje plánování, nikoli skutečné odehrání.
- Opraven popis eventu tak, aby odpovídal skutečnému stavu 18/19; odstraněno zastaralé tvrzení, že P.U.M., VHS, Punk Floid a Bez šance jsou stále neověřené.
- Zdroje: Punk Floid `https://www.punkfloid.com/brnenec-brnenec-fest`; E!E `https://www.eecka.eu/concerts/?year=2022`; SPS `https://sps.litvinoff.cz/_novinky.html`; Vision Days `https://www.youtube.com/watch?v=FcWnYGcb16A`.
- Produkční import neproveden; rok 2021 nezačínat.


## Brněnecfest 2022 – návazná koncertní větev Průser / Driák / Vision Days (2. 12. 2026)

- V archivech proběhlých koncertů Driáku a Vision Days nalezena společná akce 12. 11. 2022 v Kutné Hoře: Driák, Vision Days, Průser, Svoloč a Malomocnost Prázdnoty.
- Založen event `00255` (`2022-11-12_driak-vision-days-pruser-svoloc-malomocnost_kutna-hora_00255.json`). Datum, město a sestava jsou doloženy dvěma nezávislými kapelními archivy; přesný název akce a venue zůstávají neznámé, proto `venue_id: null`.
- Založen samostatný event-only profil Průser `00798` pro Kutnou Horu. Není sloučen s Brněnecfest profilem Průser `00759`; podobné jméno a společný okruh kapel zatím nestačí k prokázání totožnosti.
- Propojení v hloubce 3: Brněnecfest 2022 → Driák / Vision Days → koncert Kutná Hora 12. 11. 2022 → Průser / Svoloč / Malomocnost Prázdnoty.
- Zdroje: `https://bandzone.cz/driak?at=gig&gy=2022&np=12`; `https://bandzone.cz/visiondays?at=gig&gy=2022`.
- Další úkol: dohledat název akce a konkrétní místo v Kutné Hoře; ověřit, zda Průser 00798 může být totožný s Brněnec profilem 00759. Do vyřešení zachovat oddělené profily.
- Rok 2021 nezačínat; produkční import neproveden.


## Brněnecfest XXI 2022 – vyřešení identity Průser (2. 12. 2026)

- Detail Bandzone Brněnecfestu XXI 25. 6. 2022 přímo odkazuje u účinkujícího Průser na profil `https://bandzone.cz/proosaires`, který uvádí Bohušovice nad Ohří a začátek zkoušení na jaře 2014. Festivalový Průser (`00759`) je tedy identifikován jako bohušovická kapela.
- Detail koncertu 12. 11. 2022 v Kutné Hoře přímo odkazuje na jiný profil `https://bandzone.cz/pruser`, který uvádí Litvínov a vznik v roce 1993 z Dědičného krumpáče. Kutnohorský Průser (`00798`) je starší litvínovská kapela.
- Jde o dvě samostatné kapely stejného jména. Profily zůstávají oddělené, každá má vlastní `identity_id`; nepřenášet diskografii ani historii jedné na druhou.
- Brněnecfest: identita posledního účinkujícího je vyřešena, ale skutečné odehrání setu 02:20–03:10 dne 26. 6. 2022 není doloženo. Stav zůstává `announced`; festival má 18/19 potvrzených vystoupení.
- Kutná Hora: Bandzone detail nazývá akci „Driák, Vision Days a Průser… v Kutná Hora“ a uvádí 12. 11. 2022; přesné venue chybí.
- Zdroje: `https://bandzone.cz/koncert/510238-2022-06-25-_92800-areal-hasicskeho-hriste`; `https://bandzone.cz/proosaires`; `https://bandzone.cz/koncert/522831-2022-11-12-driak-kutna-hora`; `https://bandzone.cz/pruser`.
- Další krok: hledat post-event důkaz skutečného vystoupení bohušovického Průseru na Brněnecfestu; dohledat konkrétní venue koncertu v Kutné Hoře. Rok 2021 nezačínat; produkční import neproveden.


## Eger Fest 2021+2022 – nová větev z Průseru (2. 12. 2026)

- Založena akce `00256` Eger Fest 2021+2022, 21.–22. 5. 2022, Park u řeky Ohře, Bohušovice nad Ohří.
- Založeno místo `00168` Park u řeky Ohře, Tylova 44, Bohušovice nad Ohří, GPS 50.4931323, 14.1567569.
- Detail Bandzone uvádí 11 účinkujících: M3ta, Tragedis, Vision Days, Exorcizphobia, Nežfaleš, Konfront, P.U.M, Bez Šance, Průser (Bohušovice), Toxic Pancreas a Paragraf 219. Propagační text zmiňuje 13 kapel, ale dvě další jména nebyla nalezena; zůstává otevřeno.
- Propojení hloubky 3: Brněnecfest 2022 → Průser (Bohušovice, `00759`) → Eger Fest 2021+2022 → dalších 10 kapel a místo Park u řeky Ohře.
- Aktualizován profil M3ta (`00596`) – Třebíz, vznik 2012, pop/punk; přidány nové profily Exorcizphobia (`00799`) a Toxic Pancreas (`00800`) podle jejich Bandzone/official profilů.
- Kapely jiných žánrů Exorcizphobia (thrash metal) a Toxic Pancreas (big-beat) jsou zařazeny pro úplnost line-upu; jejich další koncertní historie se v této prioritní punkové větvi nerozšiřuje.
- Zdroje: `https://bandzone.cz/koncert/521751-2022-05-21-m3ta-park-u-reky`; `https://www.darkzin.cz/festivaly-cesko/eger-fest/`; `https://collaborate.darkzin.cz/mista-cesko/park-u-reky-ohre/`; archiv Nežfaleš `https://www.nezfales.cz/odehrane-koncerty/`.
- Otevřeno: dohledat dvě chybějící kapely z avizovaných 13 a případné další post-event důkazy; Brněnecfest Průser má identitu potvrzenou jako bohušovická kapela, ale skutečné odehrání zůstává announced.
- Produkční import neproveden; rok 2021 nezačínat.


## Eger Fest 2021+2022 – kontrola skutečného odehrání (2. 12. 2026)

- U akce `00256` je po kontrole individuálních archivů potvrzeno odehrání pěti kapel: Tragedis, Vision Days, Exorcizphobia, Nežfaleš a P.U.M.
- Šest dalších účastí zůstává `announced`: M3ta, Konfront, Bez Šance, Průser (Bohušovice), Toxic Pancreas a Paragraf 219. Detail akce potvrzuje jejich zařazení do line-upu, nikoli jejich skutečné vystoupení.
- M3ta (`00596`) má nově ověřenou identitu: Třebíz, vznik jaro 2012, pop/punk; zařazena mezi prioritní CZ/SK punkové kapely.
- Dvě další kapely z reklamního tvrzení „13 kapel“ se stále nepodařilo identifikovat; do programu se nedoplňují odhadem.
- Další rozšiřování této větve je omezeno hloubkou 3; další úkoly zůstávají v rámci ročníku 2022 a následného uzavření Brněnecfestu.


## DETONATOR PUNK FEST 2021 (No. 8) – Frýdek-Místek (2. 12. 2026)

- Založen event `00257` DETONATOR PUNK FEST 2021 (No. 8), skutečný termín 15.–16. 4. 2022, Zkušebna Art Club, Frýdek-Místek.
- Založeno venue `00169` Zkušebna Art Club, Heydukova 85, 738 01 Frýdek-Místek, GPS 49.69091, 18.3417508.
- Detail Bandzone a archiv Darkzin obsahují kompletní dvoudenní program: 20 kapel s časy (10 v pátek, 10 v sobotu) a Garlands navíc v seznamu účinkujících bez časového slotu.
- Individuální archivy proběhlých koncertů potvrzují vystoupení šesti kapel: Tragedis, IQ:60, Zeměžluč, !V.V.Ú., Vision Days a P.U.M. Ostatní položky jsou zatím pouze `announced`.
- Založeno devět event-only profilů: Mletý Standard (`00801`), The Neunikneš (`00802`), Raise Your Middle Finger (`00803`), Positive (`00804`), Dáša Fon Fľaša (`00805`), Zlomená Játra (`00806`), Nitrocel (`00807`), Hobití Noha (`00808`) a Garlands (`00809`).
- Opraven alias existujícího profilu BackFlippingDog (`00559`) o podoby „Backfliping Dog“ a „Backfliping Dog (BFD)“ z programu.
- Positive z Frýdku-Místku (`00804`) je odlišný profil od Positive Mind (`00486`). U Zlomené Játry je rozpor lokality: program uvádí Opavu, Bandzone profil Prahu; město proto zůstává prázdné.
- Hloubka větve: Tragedis → Detonator Punk Fest → účinkující kapely / Zkušebna Art Club. Další hrany za třetí úroveň nerozvíjet.
- Zdroje: `https://bandzone.cz/koncert/522502-frydek-mistek-zkusebna-art-detonator-punk-fest`; `https://www.darkzin.cz/archiv-probehlych-akci/detonator-punk-fest-2021-no-8-/`; `https://collaborate.darkzin.cz/kluby-cesko/zkusebna-art-club/`.
- Produkční import neproveden; rok 2021 nezačínat.


## DETONATOR PUNK FEST 2021 (No. 8) – potvrzení The Neunikneš (2. 12. 2026)

- Oficiální fotogalerie The Neunikneš obsahuje samostatnou položku „Detonator Fest 2022“, uvádí Klub Zkušebna, Frýdek-Místek, datum 15. 4. 2022 a fotografku Weroniku Bersz-Letki. Jde o přímý post-event důkaz; účast kapely `00802` změněna na `confirmed_performed`.
- Detonator má nyní individuálně potvrzených 7 vystoupení z 20 časovaných kapel + Garlands bez slotu. Zbývajících 14 položek zůstává `announced`.
- Profil The Neunikneš (`00802`) rozšířen podle Bandzone a oficiálního webu: vznik 1989, Ostrava, punk-hardcore, původní název OSM, přestávka a obnovení 2002, dema Prázdnota / Čas je čas, album Bez problému a novější album Bez kontaktu.
- OSM zatím není založeno jako samostatný profil: zdroj potvrzuje dřívější název, ale dosud neprokazuje veřejné koncertování pod tímto jménem. OSM není přidáno do aliasů.
- Zdroje: `https://neuniknes.net/fotogalerie/`; `https://bandzone.cz/theneuniknes`; `https://neuniknes.net/`.
- Produkční import neproveden; rok 2021 nezačínat.


## Fest Pod Parou 2022 – potvrzení pěti vystoupení (2. 12. 2026)

- Individuálně potvrzeno 5 z 52 setů finálního harmonogramu: Inseminační stanice (29. 7., Stage A 13:50), Do řady! (29. 7., živé video), Driák (29. 7., Stage A 12:55), Streetmachine (29. 7., Stage A 16:45) a Zeměžluč (29. 7., Stage A 17:45).
- Do řady! dokládá přímé kapelní živé video Bandzone „Do řady! - Fest Pod Parou 2022“, datované 29. 7. 2022. U Inseminační stanice a Streetmachine byly použity jejich archivy uskutečněných koncertů Festivaly.eu; u Zeměžluči gigografie Festivaly.eu; u Driáku archiv proběhlých akcí Darkzin. Časy a stage přebíráme z konečného oficiálního harmonogramu pořadatele.
- Účasti těchto pěti kapel byly změněny na `confirmed_performed`; v jejich profilech jsou přidány příslušné zdroje. Zbývajících 47 účastí zůstává `announced`, protože pro ně nebyl v tomto průchodu nalezen individuální post-event důkaz.
- Staré pušky, Censorshit a Muerti zůstávají mezi prioritními otevřenými položkami; jejich uvedení v programu ani na oficiálním plakátu není samo o sobě potvrzením odehrání.
- Finální oficiální harmonogram obsahuje 52 setů. Širší seznam Darkzin uvádí více jmen, ale obsahuje i účinkující mimo finální rozpis; pro přesné sloty a stav konečného programu zůstává rozhodující oficiální harmonogram. Nezaměňovat 52 setů s širším archivním seznamem.
- Zdroje: `https://bandzone.cz/dorady/video/79628-do-rady-fest-pod-parou-2022.html`; `https://festivaly.eu/sk/interpreti/inseminacni-stanice/2161/uskutocnene-akcie`; `https://collaborate.darkzin.cz/shlednute-kapely/driak/`; `https://festivaly.eu/interpreti/streetmachine/226533/uskutecnene-akce`; `https://festivaly.eu/en/artists/zemezluc/2171/gigography`; oficiální harmonogram `https://podparou.cz/novinky/detail/id/2377`.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – Muerti odvoláno, Volant potvrzen (2. 12. 2026)

- Pořadatel zveřejnil 27. 7. 2022 ve 23:04 zprávu „X-CORE“, v níž výslovně oznamuje, že musí omluvit kapelu MUERTI ze zdravotních důvodů. Jde o přímé potvrzení, že Muerti (00589) nenastoupilo; vazba zůstává zachována v programu a stav účasti je změněn na not_performed.
- Oficiální archiv Volantu uvádí 30. 7. 2022 Trutnov – letní kino – Pod Parou fest a konkrétní čas 21:30 na Stage B. Účast Volantu (00058) změněna na confirmed_performed; jeho profil doplněn o oficiální archiv.
- Stav Festu Pod Parou 2022 (00198): 6 z 52 vystoupení potvrzeno jako odehraná, 1 doloženě neodehrané (Muerti) a 45 stále pouze oznámených / bez individuálního post-event potvrzení.
- Staré pušky (00049) a Censorshit (00651) zůstávají neověřené. U Starých pušek se nepodařilo najít odpovídající záznam v jejich dohledané gigografii; Censorshit je doložen v programu, nikoli dosud post-event důkazem.
- Zdroje: pořadatel – https://podparou.cz/novinky/detail/id/2382 (27. 7. 2022, 23:04); oficiální archiv Volantu – https://www.volant.cz/html/archiv.php?rok=&ukaz=koncerty; konečný harmonogram – https://podparou.cz/novinky/detail/id/2377.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – další potvrzené sety (2. 12. 2026)

- Oficiální seznam odehraných koncertů Nežfaleš uvádí 30. 7. 2022, Trutnov, Bojiště, Pod Parou 2022. Účast kapely 00004 je potvrzena jako confirmed_performed.
- Gigografie Festivaly.eu v sekci uskutečněných koncertů uvádí Zatrest na Festu Pod Parou 2022, 28.–30. 7. 2022, Bojiště Trutnov. Účast kapely 00216 je potvrzena jako confirmed_performed.
- Stav eventu 00198: 8 z 52 vystoupení potvrzeno jako odehraná, 1 doloženě neodehrané (Muerti) a 43 stále announced bez individuálního post-event potvrzení.
- Zdroje: https://www.nezfales.cz/odehrane-koncerty/; https://festivaly.eu/fr/artistes/zatrest/2111/evenements-passes.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – další čtyři kapelní archivy (2. 12. 2026)

- V sekci „Archiv proběhlých koncertů“ na Bandzone uvádějí Fest Pod Parou 2022 v Trutnově tyto kapely: Punk Floid (00018), Dukla Vozovna (00488), Zputnik (00128) a Kohout plaší smrt (00482). Jejich eventové vazby jsou změněny na confirmed_performed a zdroje přidány do profilů.
- Jde o post-event archivní záznamy kapel za rok 2022; samostatný čas odehraného setu z těchto stránek nevyvozujeme.
- Při porovnání kandidátů byly vyřazeny tři záměny: archivy Malomocnost Prázdnoty, Totální nasazení a Bloody Mary uvádějí festival, ale tyto kapely nejsou mezi 52 položkami aktuálního eventu 00198. Jejich zdroje proto nebyly připojeny k eventu ani jejich profily ponechány s touto vazbou.
- Censorshit zůstává announced: oficiální pořadatel jej potvrdil v předfestivalovém line-up oznámení z 6. 5. 2022, ale zatím nebyl nalezen nezávislý post-event důkaz. Staré pušky zůstávají announced; jejich dohledaná gigografie uvádí jiné koncerty v létě 2022, nikoli tento festival.
- Aktuální kontrolovaný stav eventu 00198: 12 confirmed_performed, 1 not_performed (Muerti) a 39 announced z celkových 52 položek.
- Zdroje: https://bandzone.cz/punkfloid?at=gig&gy=2022; https://bandzone.cz/duklavozovna?at=gig&gy=2022; https://bandzone.cz/zputnik?at=gig&cd=1&gy=2022; https://bandzone.cz/kohoutplasismrt?at=gig&gy=2022; oficiální oznámení Censorshit https://podparou.cz/novinky/detail/id/2368; gigografie Starých pušek https://festivaly.eu/de/interpreten/stare-pusky/2228/gespielt-events.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – potvrzení Vision Days (2. 12. 2026)

- Bandzone profil Vision Days má sekci „Archiv proběhlých koncertů“ a pro 30. 7. 2022 eviduje Fest Pod Parou v Trutnově, Na Bojišti. Účast kapely 00011 změněna na confirmed_performed; zdroj doplněn do profilu i eventu.
- Jde o post-event archivní záznam kapely, nikoli o důkaz konkrétního času nebo délky setu.
- Stav eventu 00198 po kontrole: 13 confirmed_performed, 1 not_performed (Muerti), 38 announced z celkových 52 položek.
- Zdroj: https://bandzone.cz/visiondays?at=gig&gy=2022.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – další tři kapelní archivy Darkzin (2. 12. 2026)

- Individuální archivy „Shlédnuté kapely“ na Darkzin uvádějí Fest Pod Parou 2021 + 2022 (vol. 19), 28.–30. 7. 2022, na Bojišti v Trutnově u kapel Plexis (00408), Malignant Tumour (00510) a Znouzectnost (00009). Vzhledem k tomu, že jde o post-event archiv konkrétní kapely, byly tyto tři účasti změněny na confirmed_performed; záznamy byly přidány do profilů i eventu.
- Archivy nedokládají přesný čas setu. Samotný souhrnný seznam kapel festivalu Darkzin nadále nepoužíváme jako automatický důkaz odehrání.
- Censorshit zůstává announced: dostupné zdroje potvrzují předfestivalové oznámení a program, nikoli nezávislý post-event záznam. Staré pušky zůstávají announced; jejich dohledaná gigografie festival neuvádí.
- Aktuální kontrola eventu 00198: 16 confirmed_performed, 1 not_performed a 35 announced z 52 položek.
- Zdroje: https://collaborate.darkzin.cz/shlednute-kapely/plexis/; https://collaborate.darkzin.cz/shlednute-kapely/malignant-tumour/; https://collaborate.darkzin.cz/shlednute-kapely/znouzectnost/.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – potvrzení Bez Šance (2. 12. 2026)

- Individuální archiv „Shlédnuté kapely“ na Darkzin uvádí u kapely Bez Šance (00031) Fest Pod Parou 2021 + 2022 (vol. 19), 28.–30. 7. 2022, na Bojišti v Trutnově. Účast byla změněna na confirmed_performed; zdroj doplněn do profilu i eventu.
- Jde o post-event archiv konkrétní kapely, bez doložení přesného času setu.
- Stav eventu 00198: 17 confirmed_performed, 1 not_performed (Muerti), 34 announced z 52 položek.
- Zdroj: https://collaborate.darkzin.cz/shlednute-kapely/bez-sance/.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – potvrzení RV-4 a The Varukers (2. 12. 2026)

- Individuální archiv „Shlédnuté kapely“ na Darkzin uvádí Fest Pod Parou 2021 + 2022 (vol. 19), 28.–30. 7. 2022, na Bojišti v Trutnově u RV-4 (00033) i The Varukers (00679). Obě účasti byly změněny na confirmed_performed; zdroje doplněny do profilů kapel a eventu.
- Jde o post-event záznamy v individuálních archivech kapel, nikoli o doklad přesného času setu.
- Aktuální kontrola eventu 00198: 20 confirmed_performed, 1 not_performed (Muerti), 31 announced z 52 položek.
- Zdroje: https://collaborate.darkzin.cz/shlednute-kapely/rv-4/; https://collaborate.darkzin.cz/shlednute-kapely/the-varukers/.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – potvrzení Ignite, RV-4 a The Varukers (2. 12. 2026)

- Individuální archivy „Shlédnuté kapely“ na Darkzin uvádějí Fest Pod Parou 2021 + 2022 (vol. 19), 28.–30. 7. 2022, na Bojišti v Trutnově u Ignite (00671), RV-4 (00033) a The Varukers (00679). Všechny tři účasti jsou změněny na confirmed_performed; zdroje doplněny do profilů kapel i eventu.
- Jde o post-event záznamy v individuálních archivech kapel, nikoli o doklad přesného času setu.
- U Starých pušek Bandzone archiv proběhlých koncertů za rok 2022 uvádí 13 koncertů, ale Fest Pod Parou mezi nimi není. Jde pouze o negativní stopu v neúplném koncertním archivu, nikoli o důkaz neúčasti; status proto zůstává announced. Censorshit je zatím doložen jen programem a předfestivalovým oznámením.
- Aktuální kontrola eventu 00198: 20 confirmed_performed, 1 not_performed (Muerti), 31 announced z 52 položek.
- Zdroje: https://collaborate.darkzin.cz/shlednute-kapely/ignite/; https://collaborate.darkzin.cz/shlednute-kapely/rv-4/; https://collaborate.darkzin.cz/shlednute-kapely/the-varukers/; https://bandzone.cz/starepusky?at=gig&gy=2022.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – potvrzení Just Wär (2. 12. 2026)

- Individuální archiv „Shlédnuté kapely“ na Darkzin uvádí u Just Wär (00623) Fest Pod Parou 2021 + 2022 (vol. 19), 28.–30. 7. 2022, na Bojišti v Trutnově. Účast byla změněna na confirmed_performed; zdroj doplněn do profilu i eventu.
- Jde o post-event archiv konkrétní kapely, bez doložení přesného času setu.
- Stav eventu 00198: 22 confirmed_performed, 1 not_performed (Muerti), 29 announced z 52 položek.
- Zdroj: https://collaborate.darkzin.cz/shlednute-kapely/just-war/.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – potvrzení VPV (2. 12. 2026)

- Individuální archiv „Shlédnuté kapely“ na Darkzin uvádí u VPV (00599) Fest Pod Parou 2021 + 2022 (vol. 19), 28.–30. 7. 2022, na Bojišti v Trutnově. Účast byla změněna na confirmed_performed; zdroj doplněn do profilu i eventu.
- Jde o post-event archiv konkrétní kapely, bez doložení přesného času setu. Identita kapely VPV zůstává podle dosavadních podkladů nevyřešena; potvrzení účasti není důvodem slučovat ji s jinou stejnojmennou kapelou.
- Stav eventu 00198: 22 confirmed_performed, 1 not_performed (Muerti), 29 announced z 52 položek.
- Zdroj: https://collaborate.darkzin.cz/shlednute-kapely/vpv/.
- Produkční import neproveden; ročník 2022 zůstává otevřený.


## Fest Pod Parou 2022 – silnější primární doklad pro Punk Floid (2. 12. 2026)

- Oficiální koncertní archiv Punk Floid výslovně uvádí „POD PAROU FEST“ dne 29. 7. 2022. Již potvrzená účast kapely 00018 tak nyní stojí také na primárním kapelním zdroji s konkrétním dnem, nejen na obecném ročníkovém archivu.
- Censorshit: pořadatel jej zahrnul do oznámení line-upu 6. 5. 2022 a Bandzone událost jej uvádí mezi účinkujícími; zatím nebyl nalezen nezávislý post-event záznam ani fotoreport pro konkrétní vystoupení. Status zůstává announced.
- Staré pušky: Festivaly.eu v seznamu odehraných koncertů za rok 2022 uvádí 8. 4., 19.–20. 8. a 12. 11., nikoli Fest Pod Parou. Jde o neúplný negativní doklad, nikoli potvrzení neúčasti. Darkzin souhrnný seznam uvádí odlišný text „STARÁ PUŠKA“; bez potvrzení identity jej nelze ztotožnit s kapelou Staré pušky (00049).
- Zdroje: https://www.punkfloid.com/koncerty; https://podparou.cz/novinky/detail/id/2368; https://bandzone.cz/koncert/526601-trutnov-na-bojisti-fest-pod-parou; https://festivaly.eu/de/interpreten/stare-pusky/2228/gespielt-events; https://collaborate.darkzin.cz/archiv-probehlych-akci/fest-pod-parou-2021-vol-19-/.
- Počet účastí v eventu 00198 se nemění: 22 confirmed_performed, 1 not_performed (Muerti), 29 announced. Produkční import neproveden.


## Fest Pod Parou 2022 – retrospektivní potvrzení Bez Šance (2. 12. 2026)

- Vlastní historie kapely Bez Šance na Bandzone v oddílu 2022 výslovně uvádí Fest Pod Parou mezi festivaly, které kapela během druhé poloviny jara a celého léta odehrála. Jde o retrospektivní vyjádření kapely, které posiluje již uložené potvrzení účasti 00031.
- Zdroj byl přidán do profilu Bez Šance i eventu 00198. Počet stavů se nemění: 22 confirmed_performed, 1 not_performed, 29 announced.
- Zdroj: https://bandzone.cz/bezsance?at=info.
- Produkční import neproveden.


## Fest Pod Parou 2022 – potvrzení Konflikt (2. 12. 2026)

- Oficiální YouTube kanál slovenské kapely **Konflikt** zveřejnil 1. 8. 2022 živé video „Konflikt - Vzor 1 |Live Show| (Trutnov-Fest pod Parou 2022)“. Název videa výslovně identifikuje festival i místo; jde o přímý post-event důkaz skutečného vystoupení.
- Účast kapely `00059` v eventu `00198` byla změněna z `announced` na `confirmed_performed`. Finální harmonogram pořadatele uvádí plánovaný set 28. 7. 2022 ve 20:50 na Stage A; video samo přesný den ani čas nedokládá.
- Video bylo přidáno do `sources[]` profilu Konfliktu i eventu. Založen samostatný source profil `source_konflikt_live_pod_parou_2022.json`.
- Aktuální stav eventu `00198`: **23 confirmed_performed, 1 not_performed (Muerti), 28 announced z 52 setů**.
- Prioritní kontrola Censorshit (`00651`) nepřinesla nový post-event důkaz. Oficiální oznámení pořadatele z 6. 5. 2022 a archivní line-up potvrzují pouze plánované zařazení; stav zůstává `announced`. Totéž platí pro Staré pušky (`00049`): dostupné gigografie Festivaly.eu jejich vystoupení na festivalu neuvádějí, ale tato absence není důkazem neúčasti.
- Zdroje: https://www.youtube.com/watch?v=DvERzWZ8jBo (oficiální kanál Konflikt); https://podparou.cz/novinky/detail/id/2377 (finální harmonogram); https://podparou.cz/novinky/detail/id/2368 (předfestivalové oznámení Censorshit); https://festivaly.eu/de/interpreten/stare-pusky/2228/gespielt-events (archiv Starých pušek).
- Další krok: pokračovat post-event kontrolou zbývajících 28 oznámených účastí eventu `00198`, prioritně Staré pušky a Censorshit, bez změny statusu bez přímého důkazu. Rok 2021 nezačínat; produkční import neproveden.


## Fest Pod Parou 2022 – další potvrzené účasti (2. 12. 2026)

- **Bermudskéj Kvádr** (`00036`): individuální archiv Darkzin „Reporty z událostí“ uvádí Fest Pod Parou 2022 mezi odehranými akcemi kapely. Potvrzený slot podle oficiálního harmonogramu: 29. 7. 2022, 23:30, Stage B.
- **Tass** (`00675`): gigografie Festivaly.eu v sekci uskutečněných koncertů uvádí Fest Pod Parou 2022, 28.–30. 7. 2022, Trutnov. Slot: 29. 7. 2022, 14:30, Stage B.
- **Zputnik** (`00128`): individuální archiv Darkzin „Shlédnuté kapely“ uvádí Fest Pod Parou 2022 mezi odehranými akcemi. Slot: 30. 7. 2022, 13:30, Stage B.
- Všechny tři účasti byly změněny na `confirmed_performed`; důkazy byly doplněny do profilů kapel a eventu `00198`. Pro každou kapelu byl založen samostatný source profil.
- **Oprava počtů:** kontrolní přepočet kompletního pole `bands[]` po zápisu dává **25 confirmed_performed, 1 not_performed a 26 announced** (celkem 52). Předchozí checkpoint uváděl 23/1/28; tento součet neodpovídal aktuálním stavům v event JSON a byl opraven.
- Censorshit (`00651`) zůstává `announced`: programové zařazení je doloženo, individuální post-event důkaz zatím chybí. Původní vazba eventu na Staré pušky (`00049`) byla následně opravena – oficiální pořadatel uvádí sólový projekt Stará Puška (`00025`), nikoli celou kapelu Staré pušky.
- Zdroje: https://ostravskymajales2023.darkzin.cz/shlednute-kapely/bermudskej-kvadr/; https://festivaly.eu/pl/artysci/tass/2112; https://collaborate.darkzin.cz/shlednute-kapely/zputnik/; https://podparou.cz/novinky/detail/id/2377.
- Další krok: pokračovat ověřováním zbývajících 26 účastí `announced` v eventu `00198`, přednostně Staré pušky a Censorshit. Rok 2021 nezačínat, dokud nebude rok 2022 uzavřen; produkční import neproveden.


## Fest Pod Parou 2022 – oprava identity účinkujícího Stará Puška (2. 12. 2026)

- Oficiální oznámení pořadatele z 23. 6. 2022 „CALL THE COPS, STARÁ PUŠKA, NAŠROT, ROZTRHLEJ DEDÁČ NA FPP 2022“ výslovně popisuje „Starou Pušku“ jako akustické vystoupení se Šponym, členem skupiny Staré pušky, a repertoár tvořený písněmi Starých pušek i sólového alba *Maminko, vzbuďte mě, až bude vidět moře*.
- To není vystoupení celé kapely **Staré pušky** (`00049`). Event `00198` byl opraven: původní účast `00049` byla nahrazena sólovým projektem **Stará puška** (`00025`, key `band-stara-puska-cz`).
- Status setu zůstává `announced`: oznámení potvrzuje plánovaný program, nikoli odehrání. Čas zůstává podle finálního harmonogramu 29. 7. 2022, 11:55, Stage A.
- Zdroj byl přidán do profilu Stará puška, eventu `00198` a samostatného source profilu `source_stara-puska_fest_pod_parou_2022.json`.
- Tato oprava nemění celkový počet setů ani jejich stavy: **25 confirmed_performed, 1 not_performed, 26 announced**.
- Zdroj: https://www.podparou.cz/index.php/novinky/detail/id/2375.
- Další krok: pokračovat post-event kontrolou zbývajících oznámených účastí eventu `00198`, prioritně Censorshit (`00651`) a dalších kapel bez individuálního potvrzení. Rok 2021 nezačínat; produkční import neproveden.


## Fest Pod Parou 2022 – úplný program a oprava dnů (2. 12. 2026)

- Při porovnání eventu `00198` s oficiálním finálním plakátem pořadatele byla nalezena chybějící celá páteční Stage A. Doplněno 13 plánovaných setů: Záviš (11:55), Bloody Mary (12:50), Barbar Punk (13:45), Našrot (14:40), Hannibal Lecter (15:35), The Twinkles (16:35), Totální nasazení (17:35), Los Fastidios (18:40), Davová psychóza (19:50), UK Subs (21:05), The Locos (22:25), BZFOs / Bloodsucking Zombies from Outer Space (23:40) a Malomocnost Prázdnoty (00:40), vše Stage A dne označeného plakátem jako pátek 29. 7. 2022.
- Opraveno také chybné přiřazení festivalového dne u 12 sobotních setů Stage A: Stará Puška, Driák, Inseminační stanice, Do řady!, Muerti, Streetmachine, Zeměžluč, Ga-Ga Zielone Żabki, N.V.Ú., Deez Nuts, Perkele a The Varukers byly přesunuty z 29. 7. na sobotu 30. 7. 2022. Dukla Vozovna (00:30 po čtvrtečním programu) byla opravena na festivalový den 28. 7. 2022. Pole `bands[].day` nyní respektuje denní označení na plakátu, včetně setů po půlnoci.
- Celkový program eventu `00198` nyní obsahuje **65 setů**. Po přepočtu: **27 confirmed_performed, 1 not_performed (Muerti), 37 announced**. Pořadí `order` bylo přepočítáno podle časového sledu v rámci festivalových dnů.
- Nově potvrzeny dvě účasti na základě individuálních post-event archivů: **Barbar Punk** (`00649`) a **Totální nasazení** (`00003`), obě Stage A 29. 7. 2022. Jejich kapelní profily a event byly doplněny o zdroje Darkzin; pro každý byl založen samostatný source profil.
- Založeny čtyři event-only profily pro kapely bez existujícího profilu: Hannibal Lecter (`00838`), The Twinkles (`00839`), The Locos (`00840`) a Bloodsucking Zombies from Outer Space / BZFOs (`00841`). Ostatních devět existujících kapelních profilů doplněno o odkaz na oficiální harmonogram. V eventu je Davová psychóza navázána na profil `00063`; souběžný profil `00250` má shodný `key` a zůstává otevřeným duplicitním záznamem, bez automatického slučování.
- Založen oficiální source profil `source_fest_pod_parou_2022_official_final_timetable.json`; doplněny eventové i kapelní `sources[]`. Aktualizovány `_index_band.json`, `_counters.json` (`band=841`) a počty v `_status.json`.
- Kontrolní validace: 65 eventových vazeb, žádné duplicitní ID v `bands[]`, všechny odkazy na kapely existují v `_index_band.json`, pořadí `order` je souvislé 1–65. Čítače: band 841, venue 173, event 266, tour 5.
- Censorshit (`00651`) i ostatní dosud neověřené účasti zůstávají `announced`; samotný oficiální plakát potvrzuje plánovaný program, nikoli odehrání. Další krok: pokračovat post-event kontrolou zbývajících 37 účastí `announced`, prioritně Censorshit. Rok 2021 nezačínat; produkční import neproveden.
- Zdroje: https://podparou.cz/novinky/detail/id/2377; https://podparou.cz/data/2022/foto_interpreti_2022/LINEUP_oprava.png; https://collaborate.darkzin.cz/shlednute-kapely/barbar-punk/; https://www.darkzin.cz/shlednute-kapely/totalni-nasazeni/.


## Fest Pod Parou 2022 – další dvě potvrzené účasti (2. 12. 2026)

- Vlastní archivy proběhlých koncertů Bandzone za rok 2022 uvádějí Fest podparou 2022 v Trutnově u **Bloody Mary** (`00443`) a **Malomocnosti Prázdnoty** (`00053`). Obě účasti byly změněny na `confirmed_performed`.
- Přesné sloty podle oficiálního plakátu: Bloody Mary 29. 7. 2022, 12:50, Stage A; Malomocnost Prázdnoty v pátečním festivalovém programu 29. 7. 2022, 00:40, Stage A. Čas po půlnoci zůstává přiřazen k festivalovému dni označenému na plakátu.
- Zdroje byly doplněny do obou profilů i eventu `00198`; založeny source profily `source_bloody-mary_fest_pod_parou_2022.json` a `source_malomocnost-prazdnoty_fest_pod_parou_2022.json`.
- Aktuální kontrolní součet eventu: **29 confirmed_performed, 1 not_performed (Muerti), 35 announced z 65 setů**.
- Další krok: pokračovat post-event kontrolou zbývajících 35 oznámených účastí, prioritně Censorshit (`00651`) a dále Záviš, Našrot a další nově doplněné páteční Stage A kapely. Rok 2021 nezačínat; produkční import neproveden.
- Zdroje: https://bandzone.cz/bloodymary?at=gig&cd=1&gy=2022; https://bandzone.cz/malomocnostprazdnoty?at=gig&gy=2022.


## Fest Pod Parou 2022 – potvrzení Našrot (2. 12. 2026)

- Oficiální koncertní archiv kapely Našrot výslovně uvádí 29. 7. 2022, Trutnov – Bojiště, Pod Parou, přibližně 14:40–15:35. Účast kapely `00781` byla změněna na `confirmed_performed`.
- Zdroj byl doplněn do profilu Našrot i eventu `00198`; založen source profil `source_nasrot_fest_pod_parou_2022.json`. Čas souhlasí s oficiálním plakátem: 14:40, Stage A.
- Aktuální kontrolní součet eventu: **30 confirmed_performed, 1 not_performed (Muerti), 34 announced z 65 setů**.
- Další krok: pokračovat post-event kontrolou zbývajících 34 oznámených účastí, prioritně Censorshit (`00651`) a Záviš. Rok 2021 nezačínat; produkční import neproveden.
- Zdroj: https://www.nasrot.cz/akce/koncerty/s35.aspx.


## Fest Pod Parou 2022 – další tři post-event potvrzení (2. 12. 2026)

- **Davová psychóza** (`00063`): Festivaly.eu v gigografii „Uskutočnené koncerty“ uvádí Fest Pod Parou 2022, Bojiště Trutnov, 28.–30. 7. 2022. Účast změněna na `confirmed_performed`; slot podle oficiálního plakátu 29. 7. 2022, 19:50, Stage A.
- **Bloodsucking Zombies from Outer Space** (`00841`): Festivaly.eu v gigografii „Uskutečněné koncerty“ uvádí Fest Pod Parou 2022, Bojiště Trutnov, 28.–30. 7. 2022. Účast změněna na `confirmed_performed`; slot podle oficiálního plakátu 29. 7. 2022, 23:40, Stage A.
- **The Twinkles** (`00839`): profil interpreta Festivaly.eu uvádí Fest Pod Parou 2022 v sekci „Conciertos celebrados“ (uskutečněné koncerty). Účast změněna na `confirmed_performed`; slot podle oficiálního plakátu 29. 7. 2022, 16:35, Stage A.
- Zdroje byly doplněny do eventu `00198` a příslušných kapelních profilů; založeny source profily `source_davova-psychoza_fest_pod_parou_2022.json`, `source_bloodsucking-zombies-from-outer-space_fest_pod_parou_2022.json` a `source_the-twinkles_fest_pod_parou_2022.json`.
- Aktuální kontrolní součet eventu: **33 confirmed_performed, 1 not_performed (Muerti), 31 announced z 65 setů**. Davová psychóza je vedena přes profil `00063`; duplicitní profil `00250` zůstává otevřený a nebyl sloučen.
- Další krok: pokračovat post-event kontrolou zbývajících 31 oznámených účastí, prioritně Censorshit (`00651`), Záviš (`00026`), Los Fastidios (`00613`) a UK Subs (`00608`). Rok 2021 nezačínat; produkční import neproveden.
- Zdroje: https://festivaly.eu/sk/interpreti/davova-psychoza/2421/uskutocnene-akcie; https://festivaly.eu/interpreti/bloodsucking-zombies-from-outer-space/2918/uskutecnene-akce; https://festivaly.eu/es/artistas/the-twinkles/86956.


## Fest Pod Parou 2022 – potvrzení VHS živým videem (2. 12. 2026)

- Oficiální YouTube kanál kapely VHS (`00073`) zveřejnil 2. 3. 2024 video „VHS Pod parou 2022“ s popisem „Záznam z festivalu Pod parou Trutnov 2022“. Jde o přímý post-event audiovizuální doklad skutečného vystoupení.
- Účast VHS v eventu `00198` byla změněna na `confirmed_performed`; slot podle oficiálního plakátu: 30. 7. 2022, 18:30, Stage B. Zdroj byl doplněn do profilu kapely i eventu; založen source profil `source_vhs_live_pod_parou_2022.json`.
- Aktuální kontrolní součet eventu: **34 confirmed_performed, 1 not_performed (Muerti), 30 announced z 65 setů**.
- Další krok: pokračovat post-event kontrolou zbývajících 30 oznámených účastí, prioritně Censorshit (`00651`), Záviš (`00026`), Los Fastidios (`00613`) a UK Subs (`00608`). Rok 2021 nezačínat; produkční import neproveden.
- Zdroj: https://www.youtube.com/watch?v=XECg2JvIcU8.


## Fest Pod Parou 2022 – potvrzení UK Subs a Los Fastidios (2. 12. 2026)

- **UK Subs** (`00608`): recenze iREPORTu „Top 15 koncertních zážitků roku 2022“ popisuje autorův osobní zážitek z vystoupení UK Subs na festivalu Pod parou v Trutnově 29. 7. 2022. Účast změněna na `confirmed_performed`; slot podle oficiálního plakátu 21:05, Stage A.
- **Los Fastidios** (`00613`): živé video „Los Fastidios - Fest Pod Parou 2022“, zveřejněné 21. 8. 2022 kanálem HavranNB, dokládá skutečné vystoupení. Účast změněna na `confirmed_performed`; slot podle oficiálního plakátu 29. 7. 2022 v 18:40, Stage A.
- Zdroje byly přidány do eventu `00198` a obou kapelních profilů; založeny samostatné source profily `source_uk-subs_fest_pod_parou_2022.json` a `source_los-fastidios_fest_pod_parou_2022.json`.
- Kontrolní součet eventu `00198`: **36 confirmed_performed, 1 not_performed (Muerti), 28 announced z 65 setů**.
- Censorshit (`00651`) a Záviš (`00026`) zůstávají `announced`; zatím nebyl nalezen přímý post-event důkaz. Rok 2021 nezačínat; produkční import neproveden.
- Zdroje: https://www.ireport.cz/clanky/style/top-15-koncertnich-zazitku-roku-2022-redakce-ireport-skveli-green-day-talentovana-dua-lipa-i-stromboli-v-lomu-velka-amerika; https://www.youtube.com/watch?v=Km1b2t25mUA; https://podparou.cz/data/2022/foto_interpreti_2022/LINEUP_oprava.png.


## Fest Pod Parou 2022 – potvrzení Breakout (2. 12. 2026)

- **Breakout** (`00680`) nově potvrzen přímým živým videem „BREAKOUT - Fest Pod Parou 2022“, zveřejněným 21. 8. 2022 kanálem HavranNB. Video výslovně identifikuje festival a zachycuje vystoupení kapely.
- Účast v eventu `00198` změněna z `announced` na `confirmed_performed`; slot podle oficiálního finálního harmonogramu: 30. 7. 2022, 00:15, Stage A.
- Zdroj doplněn do profilu kapely i eventu; založen source profil `source_breakout_fest_pod_parou_2022.json`. Identita a další biografické údaje kapely zůstávají neověřené.
- Aktuální kontrolní součet eventu: **37 confirmed_performed, 1 not_performed (Muerti), 27 announced z 65 setů**.
- Rok 2021 zůstává odloženou covidovou edicí; nepovažovat její původní lineup za uskutečněný. Výzkum pokračuje v ročníku 2022, produkční import neproveden.
- Zdroj: https://www.youtube.com/watch?v=Mxw8_PFPVgM.


## Fest Pod Parou 2022 – potvrzení Ilegality a Uliczny Opryszek (2. 12. 2026)

- **Ilegality** (`00045`): gigografie Festivaly.eu v oddílu uskutečněných koncertů uvádí Fest Pod Parou 2022 v Trutnově; samostatný koncertní seznam člena kapely Patrika Árendáse uvádí přesné datum 30. 7. 2022. Set v eventu `00198` změněn na `confirmed_performed`; slot podle oficiálního harmonogramu 23:30, Stage B.
- **Uliczny Opryszek** (`00210`): oficiální koncertní archiv kapely eviduje odehraný koncert č. 192 „Trutnov (CZECHY) POD PAROU (2022)“. Set změněn na `confirmed_performed`; slot podle oficiálního harmonogramu 30. 7. 2022 ve 22:30, Stage B.
- Zdroje doplněny do obou profilů a eventu; založeny source profily `source_ilegality_fest_pod_parou_2022.json` a `source_uliczny-opryszek_fest_pod_parou_2022.json`.
- Kontrolní součet eventu `00198`: **39 confirmed_performed, 1 not_performed (Muerti), 25 announced z 65 setů**.
- Výzkum pokračuje v ročníku 2022; ročník 2021 zůstává covidově odloženou edicí. Produkční import neproveden.


## XIII. století – CK Wiatrak, Zabrze (20. 5. 2023)

- Založen event `00267`: **XIII. století – Zabrze 2023**, datum 20. 5. 2023, CK Wiatrak, Zabrze (Polsko), začátek 20:00.
- Založeno venue `00174`: CK Wiatrak, ul. Wolności 395, 41-806 Zabrze. Adresu potvrzuje oficiální kontaktní stránka klubu.
- Programový listing KupBilecik a detail Student NEWS uvádějí 20. 5. 2023; souhrnný chronologický výpis Student NEWS uvádí 19. 5. Datumový rozpor je výslovně zachován, bez primárního dokladu pořadatele.
- Jediným doloženým účinkujícím v dostupných programech je XIII. století (`00810`). Účast zůstává `announced`, protože nebyl nalezen nezávislý post-event doklad; event_status je `unknown`.
- Založen source profil `source-xiii-stoleti-ck-wiatrak-zabrze-2023`; aktualizován profil kapely a typové indexy. Čítače: band 841, venue 174, event 267, tour 5.
- Další krok: pokračovat chronologicky koncertními kandidáty XIII. století roku 2023: Dny Ježka (9.–10. 6.), Vltavotýnské slavnosti (14.–15. 7.), Festival malých pivovarů Jihlavska (15. 7.), Ostrava v plamenech (29. 7.), SudRock Fest (4. 8.), NB.foot fest (19. 8.) a Tolenstein fest (16. 9.).
- Hloubka nejvýše 3 hrany; roky 2019–2022 u HNF zůstávají vynechány; produkční import neproveden.


## Fest Pod Parou 2022 – fotografické potvrzení Acidez (2. 12. 2026)

- **Acidez** (`00670`) potvrzeno identifikovatelnou fotografií na webu zkoncertu.cz. Fotografie je zařazena do sekce „Fest Pod Parou 2022“ a na pódiovém snímku je čitelný nápis ACIDEZ na kopáku.
- Účast v eventu `00198` změněna na `confirmed_performed`; slot podle oficiálního harmonogramu 28. 7. 2022 v 19:40 na Stage A.
- Zdroj doplněn do profilu Acidez a eventu; založen source profil `source_acidez_fest_pod_parou_2022.json`.
- Kontrolní součet eventu `00198`: **40 confirmed_performed, 1 not_performed (Muerti), 24 announced z 65 setů**.
- Fotografie: https://zkoncertu.cz/wp-content/uploads/2023/07/295820659_3487425798162049_9141645112420383331_n.jpg; kontext galerie: https://zkoncertu.cz/; harmonogram: https://podparou.cz/data/2022/foto_interpreti_2022/LINEUP_oprava.png.
- Výzkum pokračuje v ročníku 2022; ročník 2021 zůstává covidově odloženou edicí. Produkční import neproveden.


## Fest Pod Parou 2022 – kontrola fotodokumentace a navazujících archivů (2. 12. 2026)

- Prohlédnuto 21 náhledových fotografií zkoncertu.cz spojených s fotodokumentací Festu Pod Parou 2022. Jediný snímek s jednoznačně čitelným označením další dosud neověřené kapely je Acidez; jeho účast byla potvrzena a zapsána samostatně. Další zobrazené fotografie bez čitelného názvu kapely nebo jednoznačného identifikátoru nebyly použity k potvrzení účasti.
- Prověřeny také další koncertní archivy Bandzone (Vision Days, Zeměžluč, Totální nasazení, Bloody Mary, Punk Floid, Kohout plaší smrt). Jejich festivalové záznamy podporují již potvrzené účasti, ale samotný společný roster „a 41 dalších“ není důkazem odehrání každé uvedené kapely.
- Nezměněné účasti zůstávají `announced`, pokud pro ně nebyl nalezen individuální post-event doklad. Samotná absence v neúplném koncertním archivu se nepovažuje za důkaz zrušení.
- Aktuální kontrolní součet eventu `00198`: **40 confirmed_performed, 1 not_performed (Muerti), 24 announced z 65 setů**.
- Další krok: pokračovat ověřováním 24 zbývajících položek, zejména Censorshit, Záviš, Call the Cops, Prawda a Stále Nič. Zohledňovat covidové rušení/přesuny v letech 2019–2022, ale nevyvozovat z pouhé absence, že konkrétní set byl zrušen. Rok 2021 nezačínat; produkční import neproveden.


## XIII. století – Vltavotýnské slavnosti města 2023 (14.–15. 7. 2023)

- Založen event `00268`: **Vltavotýnské slavnosti města 2023**, 14.–15. 7. 2023, náměstí Míru, Týn nad Vltavou.
- Založeno venue `00175`: Náměstí Míru, Týn nad Vltavou; adresa podle oficiálního městského kalendáře, souřadnice podle archivního záznamu místa.
- Oficiální kalendář města uvádí kompletní hlavní program a časy: 14. 7. Claymore (18:00), Sto zvířat (20:00), Flám (22:00); 15. 7. Olympic revival (15:00), Milan Peroutka & Perutě (17:00), XIII. století (19:00), Michal Hrůza a kapela Hrůzy (21:00), The People (23:00).
- Následný městský report potvrzuje, že se 18. ročník uskutečnil a na pódiu vystoupili uvedení interpreti včetně XIII. století. Všech osm účastí je proto `confirmed_performed`.
- Založeno sedm nových event-only profilů `00842`–`00848`; XIII. století používá existující profil `00810`. Založen source profil `source-vltavotynske-slavnosti-2023`.
- Pozor na archivní stránku: její doprovodný program je označen datem 16. 7. 2022; tyto položky nebyly chybně přidány do line-upu roku 2023.
- **Dny Ježka 2023 (9.–10. 6.) zůstávají nevyřešeným kandidátem:** Darkzin a agregátor festivaly.net spojují XIII. století s akcí, ale dostupné oficiální zdroje pivovaru a Ticketstream uvádějí jiné interprety (mimo jiné Morava, Jacker’s, Panoptiko, Limetall, Protheus, Anna K. a David Koller) a XIII. století v programu nepotvrzují. Event ani vazba XIII. století zatím nebyly založeny.
- Aktualizovány typové indexy, čítače a tento checkpoint: band 848, venue 175, event 268, tour 5. Produkční import neproveden.
- Další krok: pokračovat Ostrava v plamenech 29. 7. 2023, SudRock Fest 4. 8. 2023, NB.foot fest 19. 8. 2023 a Tolenstein fest 16. 9. 2023.


## XIII. století – Festival malých pivovarů Jihlavska 2023 (oprava profilu Vigo, 2. 12. 2026)

- Event `00269` a venue `00176` zůstávají zachovány; všech pět programových účastí je announced, protože chybí individuální post-event potvrzení.
- Profil `00850` **Vigo** byl doplněn z event-only na ověřenou jihlavskou hardrockovou kapelu založenou roku 1998. Identitu potvrzuje Rádio Beat, oficiální web a Bandzone; doplněna diskografie Zapomeň… (2007), Hra s osudem (2010), Pekelnej mejdan (2014) a Soumrak andělů (2019). ID `00850`, key i vazba v eventu `00269` zůstaly beze změny.
- Profil `00851` **Morava** byl doplněn na základě oficiální historie, diskografie a koncertního archivu; vznik 1987, původní návaznost na Laser, přesun do Třebíče. ID a vazby zůstaly zachovány.

## XIII. století – Dny Ježka 2023 (9.–10. 6. 2023)

- Programový plakát potvrzuje XIII. století v sobotu 10. 6. 2023 v 16:40 na Stage A. Předchozí závěr, že oficiální zdroje účast nepotvrzují, byl chybný; plakát byl dohledán na webu obce Smrčná a pořadatel má vlastní archiv Dnů Ježka.
- Založen event `00270` a venue `00177` Pivovar Ježek – pivovarský areál, Vrchlického 2084/2, Jihlava. Plakát uvádí kompletní časový program 17 vystoupení ve dvou dnech a na dvou scénách.
- XIII. století je propojeno s existujícím profilem `00810`; Morava a Vigo jsou propojeny s ověřenými profily `00851` a `00850`. Pro dalších 13 interpretů byly založeny event-only profily `00853`–`00865` po kontrole indexu.
- Všech 17 účastí zůstává `announced`; plakát potvrzuje plán, nikoli skutečné odehrání. Stage je zachována v poznámce eventu, protože samostatné pole stage datový model nemá.
- Zdroje: https://www.smrcna.cz/aktuality/jihlava-dny-jezka-96-1062023; https://www.pivo-jezek.cz/category/dny-jezka/; https://pivo-jezek.cz/kontakty/; https://www.radiobeat.cz/cs/178/18658/vigo/; https://www.morava-rock.cz/history.html; https://www.morava-rock.cz/discography.html; https://www.morava-rock.cz/tour_2023.html.
- Čítače po aktualizaci: band 865, venue 177, event 270, tour 5. Produkční import neproveden.
- Další krok: Ostrava v plamenech 29. 7. 2023.


## XIII. století – Ostrava v plamenech 2023 (29. 7. 2023)

- Založen event `00271`: **Ostrava v plamenech 2023**, 29. 7. 2023, Dolní oblast Vítkovice, Ostrava; venue `00178`.
- Oficiální pořadatel potvrzuje datum, místo, začátek 12:00 a skutečnost, že akce proběhla. GoOut uvádí kompletní rozpis 12 kapel; XIII. století má slot 18:10. Godiva (00:10) a Hot Sunday Blood (01:15) jsou přiřazeny k 30. 7. 2023.
- Založeno 10 event-only profilů `00866`–`00875`; existující profily XIII. století `00810` a Lautr `00817` zachovány. Setlist.fm eviduje záznamy jen pro část účinkujících; všech 12 účastí zůstává announced bez individuálního post-event potvrzení.
- Zdroje: https://www.pragokoncert.com/cs/koncerty/2023-ostrava-v-plamenech; https://goout.net/cs/ostrava-v-plamenech-2023/szycufv/; https://www.setlist.fm/festival/2023/ostrava-v-plamenech-2023-4bd4076e.html.
- Čítače: band 875, venue 178, event 271, tour 5. Produkční import neproveden.
- Další krok: SudRock Fest 4. 8. 2023.


## XIII. století – SudRock Fest 2023 (vol. 2), 4. 8. 2023

- Založen event `00272`: **SudRock Fest 2023 (vol. 2)**, 4. 8. 2023, Dostihová dráha Slušovice; venue `00179`.
- Festivaly.eu uvádí začátek v 15:00 a čtyři účinkující: Doga, Harlej, Morčata na útěku a XIII. století. Všechny účasti zůstávají announced bez individuálního post-event potvrzení.
- Důsledně rozlišeno od samostatné edice SudRock Fest 2023 (vol. 1), která se konala 3. 6. 2023 na stejném místě.
- Založeny plnější profily Doga `00876`, Harlej `00877` a Morčata na útěku `00878`; XIII. století používá existující profil `00810`.
- Zdroje: https://festivaly.eu/sudrock-fest-2023-ii; https://www.darkzin.cz/mista-cesko/dostihova-draha-slusovice/; https://www.dogamusic.cz/; https://www.harlej.cz/historie-skupiny-1995-2009/; https://web.kurzy.cz/wiki/Mor%C4%8Data_na_%C3%BAt%C4%9Bku.
- Čítače: band 878, venue 179, event 272, tour 5. Produkční import neproveden.
- Další krok: NB.foot fest 19. 8. 2023.


## XIII. století – NB.FOOT.FEST 2023 (19. 8. 2023)

- Založen event `00273`: **NB.FOOT.FEST 2023 (vol. 10)**, 19. 8. 2023, fotbalové hřiště Nová Bystřice; venue `00180`.
- Festivaly.eu uvádí osm interpretů: Bermudskéj Kvádr, Biblbroxx, Colectiv, Deloraine, Foggy Dude, Hannibal Lecter, Povodí Ohře a XIII. století. CS MUSIC uvádí sedm jmen a Colectiv vynechává; rozpor je zachován a Colectiv zůstává pouze oznámenou položkou.
- CS MUSIC uvádí vstup od 14:00, Festivaly.eu začátek akce v 15:00; event používá 15:00, vstupní čas je zaznamenán jako rozpor.
- Založeny event-only profily Deloraine `00879`, Povodí Ohře `00880`, Foggy Dude `00881` a Colectiv `00882`; existující profily XIII. století `00810`, Hannibal Lecter `00838`, Biblbroxx `00684` a Bermudskéj Kvádr `00036` zůstaly zachovány.
- Všech osm účastí zůstává announced; individuální post-event důkaz nebyl nalezen. Zdroje: https://www.csmusic.cz/action-32701-folk-metal-fest-%7C-kulturni-leto-2023-kurim; https://festivaly.eu/nb-foot-fest-2023; https://www.nbfootfest-official.cz/.
- Čítače: band 882, venue 180, event 273, tour 5. Produkční import neproveden.
- Další krok: Tolenstein fest 16. 9. 2023.


## XIII. století – Tolenstein fest 2023 (16. 9. 2023)

- Založen event `00274`: **Tolenstein fest 2023**, 16. 9. 2023, zřícenina hradu Dalečín; venue `00181`.
- Následný report Rocksound z 1. 10. 2023 potvrzuje všech pět odehraných vystoupení: Embrace the Darkness, Interitus, Surma, XIII. století a Rammstein revival. Všechny účasti jsou `confirmed_performed`.
- Program Motorkáři.cz uvádí časy: Embrace the Darkness 17:30–18:20, Interitus 19:00–19:50, Surma 20:30–21:20, XIII. století 22:00–23:00, Rammstein revival 23:40–00:40 (17. 9.).
- Založeny event-only profily `00883` Embrace the Darkness, `00884` Surma a `00885` Rammstein revival; existující profily Interitus `00816` a XIII. století `00810` zachovány a doplněny o post-event zdroj.
- Místo je vedeno jako **Zřícenina hradu Dalečín**. Označení Tolenstein je alias podle festivalu; zdroje se rozcházejí v historické doloženosti názvu, rozpor je zaznamenán.
- Zdroje: https://rocksound.cz/2023/10/01/tolenstein-fest-2023-alternativni-festival-v-mystickem-prostredi/; https://www.motorkari.cz/motoakce/akce/?aid=14809; https://www.vysocina.eu/turisticke-cile/zricenina-hradu-dalecin; https://www.jednoustopouceskem.cz/listing/hrad-dalecin/.
- Čítače: band 885, venue 181, event 274, tour 5. Produkční import neproveden.
- Další krok: audit již existujících eventů 00263, 00264, 00265 a 00266; nepřidávat duplicity.


## Uzavření koncertního průchodu XIII. století – rok 2023

- Prověřeny existující eventy `00263` Svitavy 13. 10., `00264` Ostrava Garage 21. 10., `00265` Futurum 17. 11. a `00266` Prague Death Mass 27.–28. 10. 2023.
- U eventů `00263`, `00264` a `00265` zůstávají účasti announced: nové vyhledávání nepřineslo individuální post-event důkaz; oficiální či archivní programy dokládají plánované termíny. Event `00266` již obsahuje post-event report, který potvrzuje XIII. století a většinu účinkujících; čtyři kapely zůstávají announced podle původní poznámky.
- Další kandidáti z archivu kapely pro rok 2023 jsou v seedu nebo byly vyhodnoceny jako přesunuté; prosincový MC Fabrika 2. 12. 2023 nebyl založen jako samostatný event.

## XIII. století – MC Fabrika, České Budějovice (3. 2. 2024)

- Založen event `00275`: **XIII. Století – České Budějovice 2024**, MC Fabrika (venue `00015`), 3. 2. 2024 ve 20:00, vstupné 390 Kč předprodej.
- Archivní detail MC Fabrika/Darkzin je aktualizován k 25. 12. 2023 a uvádí termín 3. 2. 2024. Starší záznam 2. 12. 2023 je podle předchozího ověření oficiálního kalendáře klubu přesunut na únor; nevytvářet duplicitní event v roce 2023.
- Účast XIII. století zůstává announced, protože nebyl nalezen individuální post-event důkaz.
- Zdroj: https://www.darkzin.cz/archiv-probehlych-akci/xiii-stoleti-ceske-budejovice-2024/; oficiální identita a adresa klubu: https://www.mcfabrika.cz/.
- Čítače: band 885, venue 181, event 275, tour 5. Produkční import neproveden.
- Další krok: koncertní kandidáti XIII. století v roce 2024, začít 8. 3. Havlíčkův Brod.


## XIII. století – klub OKO, Havlíčkův Brod (8. 3. 2024)

- Založen event `00276`: **XIII. Století – Havlíčkův Brod 2024**, 8. 3. 2024 ve 20:00, klub OKO, Smetanovo nám. 30; venue `00182`.
- Archivní detail uvádí tři účinkující: XIII. století, Výsměch? a Alvaréz Peréz. Vstupné 350 Kč předprodej / 400 Kč na místě. Časy jednotlivých setů nejsou uvedeny.
- Existující profil Výsměch? `00811` byl znovu použit (zdroj v textu uvádí Výsměch bez otazníku); nový event-only profil `00886` založen pro Alvaréz Peréz.
- Všechny tři účasti zůstávají announced; post-event report nebyl nalezen. Zdroje: https://www.darkzin.cz/archiv-probehlych-akci/xiii-stoleti-havlickuv-brod-2024/; https://www.kluboko.cz/.
- Čítače: band 886, venue 182, event 276, tour 5. Produkční import neproveden.
- Další krok: Palác Akropolis, Praha, 23. 3. 2024.


## XIII. století + All My Thorns – Palác Akropolis, Praha (23. 3. 2024)

- Založen event `00277`: **XIII. STOLETÍ + All My Thorns – Praha 2024**, Palác Akropolis (venue `00148`), 23. 3. 2024.
- Oficiální pořadatel uvádí 19:00, Velký sál a All My Thorns jako speciálního hosta. Orbis Metallum uvádí 18:30; Festivaly.eu 20:00. Časový rozpor je zaznamenán, jako začátek je použit oficiální údaj 19:00.
- Vstupné podle Orbis Metallum: 436 Kč v předprodeji s poplatky / 490 Kč na místě. Založen event-only profil britské gothic-rockové čtveřice All My Thorns `00887`.
- Obě účasti zůstávají announced; post-event report nebyl nalezen. Zdroje: https://www.palacakropolis.cz/?event_id=37550&lng=cs&page_id=33824; https://forum.metallum.cz/viewtopic.php?f=53&t=10416; https://festivaly.eu/pl/xiii-stoleti-all-my-thorns-palac-akropolis-praha-2024.
- Čítače: band 887, venue 182, event 277, tour 5. Produkční import neproveden.
- Další krok: Kutná Hora, Česká 1, 27. 4. 2024.


## XIII. století – Česká 1, Kutná Hora (27. 4. 2024)

- Založen event `00278`: **XIII. Století – Kutná Hora 2024**, 27. 4. 2024 od 20:30, klub Česká 1; venue `00183`.
- Oficiální program PB Production uvádí XIII. Století jako jediného účinkujícího a vstupné 400 Kč. Koncert avizují také Kutnohorské listy 22. 4. 2024.
- Účast zůstává announced; nebyl nalezen individuální post-event důkaz. Zdroje: https://www.pb-production.cz/program.php; https://kutnohorskelisty.cz/kultura/blues-cafe-hostil-koncert-vladivojny-la-chia-v-ceske-1-je-26-dubna-koncert-skupiny-torrax-a-o-den-pozdeji-skupiny-xiii-stoleti.
- Čítače: band 887, venue 183, event 278, tour 5. Produkční import neproveden.
- Další krok: Tloskov Fest 2024 (vol.2), 25. 5. 2024.


## XIII. století – Dny Ježka 2024 (15. 6. 2024)

- Založen event `00280`: **Dny Ježka 2024**, 15. 6. 2024, pivovarská zahrada Pivovaru Ježek, Jihlava; existující venue `00177` znovu použita.
- Oficiální pořadatel potvrzuje datum a vstupné 150 Kč předprodej / 200 Kč na místě. Následný příspěvek z 31. 7. 2024 děkuje návštěvníkům a potvrzuje, že akce proběhla.
- Archiv kapely uvádí XIII. století jako účinkující; jeho individuální odehrání zůstává announced, protože chybí přímý post-event důkaz. Programový plakát je zveřejněn jako obrázek, jeho text se nepodařilo získat, proto nejsou doplňováni další účinkující ani časy.
- Zdroje: https://www.pivo-jezek.cz/program-dne-jezka-2024/; https://www.pivo-jezek.cz/category/dny-jezka/; https://www.darkzin.cz/shlednute-kapely/xiii-stoleti/.
- Čítače: band 898, venue 184, event 280, tour 5. Produkční import neproveden.
- Další krok: Festival malých pivovarů Jihlavska 2024, 20. 7. 2024.


## XIII. století – Festival malých pivovarů Jihlavska 2024 (20. 7. 2024)

- Založen event `00281`: **Festival malých pivovarů Jihlavska 2024**, 20. 7. 2024 od 14:00, areál za zdravotním střediskem v Lukách nad Jihlavou; existující venue `00176` znovu použita.
- Oficiální kalendář městyse Luka nad Jihlavou uvádí vstupné 100 Kč a pět kapel: Jurič Pařil, Withface, Hairy Groupies, ExPáni a XIII. století. Časy jednotlivých setů nejsou uvedeny.
- Založeny event-only profily `00899` Jurič Pařil, `00900` Withface a `00901` ExPáni. Existující profily XIII. století `00810` a Hairy Groupies `00853` byly znovu použity a doplněny o zdroj.
- Všech pět účastí zůstává announced; individuální post-event důkaz nebyl nalezen. Zdroje: https://luka22.cz/akce.php?akid=327; https://www.darkzin.cz/mista-cesko/areal-za-zdravotnim-strediskem/; https://www.darkzin.cz/festivaly-cesko/festival-malych-pivovaru-jihlavska/.
- Čítače: band 901, venue 184, event 281, tour 5. Produkční import neproveden.
- Další krok: audit dalších archivních koncertů XIII. století v druhé polovině 2024.


## Oprava identity Projekt XIII (2. 12. 2026)

- Profil `00897` byl původně vytvořen jako event-only položka „Projekt XIII (videomapping)“. Ověření oficiálním DKO, Bandzone a rozhovorem s frontmanem Matějem Lipským potvrdilo, že **Projekt XIII je samostatná gothic-rocková kapela** a videomapping je součástí její koncertní show.
- Profil `00897` byl rozšířen na skutečnou kapelu; ID a key byly zachovány. V eventu `00279` Tloskov Fest 2024 byla role změněna z visual_show na performer. Není totožná s XIII. století (`00810`).
- Zdroje: https://www.dko.cz/program/31-gothic-iglau-2024-xiii-stoleti-jerusalem-projekt-xiii; https://bandzone.cz/problemxpil; https://www.rockpalace.cz/rozhovory/projekt-xiii-predstavi-dark-energy-v-jeskyni; https://www.fobiazine.net/article/13523/projekt-xiii-dark-energy.

## XIII. století – GOTHIC IGLAU 2024 (19. 10. 2024)

- Založen event `00282`: **GOTHIC IGLAU 2024**, DKO Jihlava (venue `00170`), 19. 10. 2024 od 20:00. Program uvádí XIII. století, Jerusalem a Projekt XIII; vstupné 590 Kč předprodej / 690 Kč na místě.
- Následný report Chaoticon potvrzuje proběhnutí festivalu a fotogalerie obsahuje fotografie XIII. století na GOTHIC IGLAU 2. Účast XIII. století je confirmed_performed; Jerusalem a Projekt XIII zůstávají announced bez individuálního post-event důkazu.
- Založen event-only profil Jerusalem `00902`; Projekt XIII používá opravený existující profil `00897`.
- Filmová premiéra Světec z pekla II v 17:00 je zaznamenána jako předprogram, nikoli jako kapela/event v tomto line-upu.
- Zdroje: https://www.dko.cz/program/31-gothic-iglau-2024-xiii-stoleti-jerusalem-projekt-xiii; https://chaoticon.cz/2025/05/14/premiera-svetce-z-pekla-2-plny-sal-slzy-smich-a-standing-ovation/; https://chaoticon.cz/uvod/galerie/.
- Čítače: band 902, venue 184, event 282, tour 5. Produkční import neproveden.


## XIII. století – koncerty druhé poloviny roku 2024 (25. 10.–21. 12. 2024)

- Event `00283`: Liberec, Bunkr club, 25. 10. 2024 od 19:00, vstupné 450 Kč (1. vlna). Zachována existující venue `00016`. Detail akce uvádí adresu nám. Tržní 876/11, zatímco profil venue uvádí Tržní náměstí 1385/8; rozpor je otevřený, nová venue nebyla založena.
- Event `00284`: XIII. STOLETÍ – Brno, Metro Music Bar, původní termín 2. 11. 2024 od 20:30, vstupné 300/400 Kč. Oficiální program klubu výslovně uvádí **přeloženo pro nemoc na 19. 4. 2025**. Event je označen postponed, nikoli odehraný.
- Event `00285`: Ostrava, Klub Barrák, 7. 11. 2024 od 20:00, vstupné 450 Kč. Zachována existující venue `00098`.
- Event `00286`: **Winter Solstice Eve 2024**, Majestic Music Club, Bratislava, 21. 12. 2024. Oficiální stránka klubu uvádí začátek 19:00 a hlavní trojici XIII. století, Orkrist, Galadriel. Detailní harmonogram Hapsy doplňuje Talebringer a sety: 18:30–18:55 Talebringer, 19:20–20:00 Galadriel, 20:25–21:20 Orkrist, 21:40–23:10 XIII. století. Všechny účasti zůstávají announced bez individuálního post-event potvrzení.
- Založeny plné profily slovenských kapel Orkrist `00903` (vznik 2000, comeback 2018, diskografie 2002/2003/2020/2023) a Talebringer `00904` (vznik 2021, Bratislava, melodic/folk/power metal). Existující Galadriel `00258` znovu použita.
- Zdroje: https://buyer-api.darkzin.cz/archiv-probehlych-akci/xiii-stoleti-liberec-2024/; https://www.metromusic.cz/program/?mesic=11&rok=2024&zobrazeni=dlazdice; https://buyer-api.darkzin.cz/archiv-probehlych-akci/xiii-stoleti-ostrava-2024/; https://majestic.sk/event-detail/65acf90ba2ec3d032c9aa958/?lang=sk_SK; https://hapsy.co/e/winter-solstice-eve; profily Orkrist: https://www.ever-metal.com/2024/09/25/emqs-with-orkrist/, https://www.angelusfest.com/rozhovory/46-rozhovor-s-cromom-z-kapely-orkrist; Talebringer: https://www.bandsintown.com/e/108799112-talebringer-at-randal-club, https://www.metal-archives.com/bands/Talebringer/3540579609.
- Čítače: band 904, venue 184, event 286, tour 5. Produkční import neproveden.
- Další krok: dokončit audit koncertního archivu XIII. století za rok 2024 a prověřit případné další termíny; poté navázat rokem 2025, nejprve náhradním termínem Brno 19. 4. 2025.


## XIII. století – Gregory Fest 2024, Brno-Řečkovice (14. 6. 2024)

- Doplněn chybějící event `00287`: **Gregory Fest 2024**, 14. 6. 2024, Amfiteátr Starý pivovar Řečkovice; nové venue `00185` (Palackého náměstí 2050/9a, GPS 49.2518004, 16.5810805).
- Oficiální pořadatel zveřejnil kompletní šestipoložkový program: Mutanti hledaj východisko 18:00, Mucha 19:00, Gaia Mesiah 20:10, Waltari 21:30, XIII. století 22:50, Redzed 24:00. Areál se otevíral v 17:00. Redzedův čas 24:00 je veden jako 15. 6. 00:00.
- Založeny profily `00905` Waltari (FI), `00906` Redzed (CZ), `00907` Mucha (CZ) a `00908` Mutanti hledaj východisko (CZ). Existující Gaia Mesiah `00788` a XIII. století `00810` znovu použity a doplněny o zdroj.
- Všech šest účastí zůstává announced; individuální post-event potvrzení nebylo nalezeno. Zdroje: https://gregorymanagement.cz/project/gregoryfest-2024/; https://buyer-api.darkzin.cz/archiv-probehlych-akci/gregory-fest-2024/; https://www.mestohudby.cz/zpravodajstvi/gregoryfest-2024-monkey-business-j-a-r-a-dalsi.
- Čítače: band 908, venue 185, event 287, tour 5. Produkční import neproveden.


## XIII. století – náhradní koncert Brno (19. 4. 2025)

- Založen event `00288`: **XIII. Století – Brno 2025**, 19. 4. 2025 od 20:30, Metro Music Bar (existující venue `00017`). Vstupné 300 Kč stání / 350 Kč / 400 Kč sezení.
- Jde o náhradní termín původního koncertu 2. 11. 2024, který Metro Music Bar výslovně přesunul pro nemoc. Event `00284` zůstává samostatně evidován jako postponed; nový termín je samostatný event `00288`.
- Oficiální stránka klubu, GoOut/ČT a archivní detail Darkzin potvrzují datum, místo a začátek 20:30. Individuální post-event důkaz odehrání nebyl nalezen; účast XIII. století zůstává announced.
- Zdroje: https://www.metromusic.cz/program/xiii-stoleti-6/; https://www.mestohudby.cz/calendar/metro-music-bar/event-26760; https://buyer-api.darkzin.cz/archiv-probehlych-akci/xiii-stoleti-brno-2025/.
- Čítače: band 908, venue 185, event 288, tour 5. Produkční import neproveden.
- Další krok: kompletní průchod koncertním archivem XIII. století za rok 2025.


## XIII. století – koncerty únor/březen 2025 (22. 2.–15. 3. 2025)

- Event `00289`: **XIII. Století – České Budějovice 2025**, 22. 2. 2025 od 19:30, MC Fabrika (venue `00015`), vstupné 490 Kč předprodej. Účast zůstává announced.
- Event `00290`: **XIII. Století – Ostrava 2025**, 13. 3. 2025 od 20:00, Klub Barrák (venue `00098`), vstupné 450 Kč předprodej. Účast zůstává announced.
- Event `00291`: **Gothic rock koncert 2025**, 15. 3. 2025, klub OKO (venue `00182`), line-up Výsměch?, XIII. století a Stoker. Pořadatelský článek uvádí večer od 19:00 a sety 20:00–20:40, 21:00–22:30 a 23:00–23:40; archivní detail uvádí začátek 20:00. Rozpor mezi otevřením/začátkem večera a prvním setem je zachován.
- Založen profil Stoker `00909`: brněnská gothic-rocková kapela, vznik 2009, diskografie Stoker Demo (2011), Haunted (2017), The Hunger (2021). Existující profily Výsměch? `00811` a XIII. století `00810` znovu použity.
- Všech pět účastí v těchto třech akcích zůstává announced; individuální post-event důkaz nebyl nalezen. Zdroje: https://buyer-api.darkzin.cz/archiv-probehlych-akci/xiii-stoleti-ceske-budejovice-2025/; https://buyer-api.darkzin.cz/archiv-probehlych-akci/xiii-stoleti-ostrava-2025/; https://buyer-api.darkzin.cz/archiv-probehlych-akci/gothic-rock-koncert-2025/; https://kluboofkatv.cz/havlickobrodske-oko-se-15-brezna-prenese-do-xiii-stoleti/; https://stoker.cz/; https://bandzone.cz/stoker?at=info.
- Čítače: band 909, venue 185, event 291, tour 5. Produkční import neproveden.
- Další krok: pokračovat dalšími archivními akcemi XIII. století v roce 2025 od Kamenité Čas rock festu 30.–31. 5. a koncertu na Špilberku 5. 6.


## XIII. století – koncert Pačess & Bára Basiková na Špilberku (5. 6. 2025)

- Založen event `00293`: **XIII. století + Pačess & Bára Basiková – Brno 2025**, 5. 6. 2025 od 18:00, Letní kino Špilberk; nové venue `00186` (Špilberk 210/1, Brno; GPS 49.1948461, 16.5993414). Jde o terasu/letní kino, nikoli hlavní nádvoří hradu Špilberk `00160`.
- Předprodej uvádí vstupné 550 Kč a tři vystupující: XIII. století, Pačess a Bára Basiková. Text výslovně popisuje Báru jako zpěvačku a členku Pačess.
- Založeny samostatné profily `00910` Pačess (projekt od 2004, alba 2011–2026) a `00911` Bára Basiková (samostatná zpěvačka s vazbami na Precedens, Stromboli a Pačess). Jejich identity nejsou sloučeny.
- Všechny tři účasti zůstávají announced; individuální post-event důkaz nebyl nalezen. Zdroje: https://www.smsticket.cz/vstupenky/52188-xiii-stoleti-pacess-bara-basikova-letni-kino-spilberk-brno; https://buyer-api.darkzin.cz/archiv-probehlych-akci/xiii-stoleti-pacess-bara-basikova-brno-2025/; https://www.narodni-divadlo.cz/cs/profil/bara-basikova-1604213; https://www.czechdeathfest.cz/en/bands/pacess-27-en.
- Čítače: band 911, venue 186, event 293, tour 5. Produkční import neproveden.
- Další krok: Kamenité Čas rock fest 2025 (30.–31. 5.) s úplným rozpisem obou dnů.


## XIII. století – Kamenité Čas rock fest 2025 (30.–31. 5. 2025)

- Založen event `00292`: **Kamenité Čas rock fest 2025**, 30.–31. 5. 2025, Kulturní areál Kamenité ve Vyšních Lhotách; nové venue `00187`, Vyšní Lhoty 159, GPS 49.645172, 18.4813359.
- Ticketstream zveřejňuje kompletní rozpis 15 kapel ve dvou dnech. Pátek 30. 5.: O.S.G. 15:00–15:40, YBCA 16:00–16:40, Penzistor 17:00–18:00, Metal Factory 18:30–19:30, Protheus 20:00–21:00, Komunál 21:30–22:00, Krucipüsk 23:00–00:00. Sobota 31. 5.: Fishing Strip 13:30–14:10, Luxusní Garáž 14:30–15:10, Witch Hammer 15:30–16:30, XIII. století 17:00–18:00, Abraxas 18:30–19:30, Metalinda 20:00–21:00, Lautr 21:30–22:30, De Bill Heads 23:00–00:00.
- Založeny profily `00912` Krucipüsk, `00913` Abraxas, `00914` Komunál, `00915` Metalinda, `00916` Penzistor, `00917` De Bill Heads, `00918` Metal Factory, `00919` Witch Hammer a event-only `00920` YBCA, `00921` Luxusní Garáž, `00922` O.S.G. Existující profily XIII. století `00810`, Protheus `00607`, Fishing Strip `00131` a Lautr `00817` byly znovu použity.
- Všech 15 účastí zůstává announced; individuální post-event potvrzení nebylo nalezeno. U Luxusní Garáž Ticketstream používá v harmonogramu variantu „Luxusní Garážen“; archiv festivalu a seznam potvrzených kapel uvádí „Luxusní Garáž“.
- Zdroje: https://www.ticketstream.cz/akce/kamenite-cas-rock-fest-2025-181242; https://www.nasekultura.cz/kamenite-cas-rock-fest-2025/; profily kapel: https://krucipusk.cz/bio/, https://abraxas.cz/biografie/, https://www.badysfest.cz/kapely/komunal, https://www.metalinda.sk/, https://www.rockpalace.cz/rozhovory/penzistor, https://www.debillheads.cz/diskografie/, https://www.metal-factory.cz/, https://www.witchhammer.cz/historie.php.
- Čítače: band 922, venue 187, event max ID 00293, tour 5. Produkční import neproveden.
- Další krok: Biker’s Fest 2025, 13.–14. 6. 2025, louka pod Dubíkem, Český Krumlov.


## XIII. století – Biker’s Fest 2025 (13.–15. 6. 2025)

- Založen event `00294`: **Biker’s Fest 2025 (vol. 3)**, louka pod Dubíkem, Český Krumlov; venue `00188`, GPS 48.8049302, 14.3027894.
- Archivní profil uvádí 13.–14. 6. 2025, vstupné 800 Kč (předprodej, 2 dny) / 1000 Kč (na místě, 2 dny) / 600 Kč (1 den) a osm konkrétně jmenovaných účinkujících: Blamage, Siax A.D., XIII. století, Fata Morgana, Krypton, Judas Priest revival, Metallica Czech Tribute Band, Iron Maiden revival a další. Jihočeský turistický portál a Motorkáři.cz uvádějí rozsah festivalu 13.–15. 6.; rozdíl je zachován.
- Založeny profily `00923` Blamage, `00924` Siax A.D. (event-only), `00925` Fata Morgana, `00926` Krypton z Protivína (odlišit od Kryptoru), `00927` Judas Priest revival (event-only), `00928` Metallica Czech Tribute Band (event-only), `00929` Iron Maiden revival (event-only). Existující XIII. století `00810` znovu použito.
- Denní přiřazení a časy setů nejsou doloženy; všechny účasti zůstávají announced bez individuálního post-event potvrzení. Archivní seznam končí „a další“, proto nejsou doplňováni nejmenovaní účinkující.
- Zdroje: https://buyer-api.darkzin.cz/archiv-probehlych-akci/biker%E2%80%99s-fest-2025-vol-3-/; https://www.jiznicechy.cz/kalendar/12362-biker-s-fest-3-rocnik-rockoveho-festivalu; https://bikersfest.cz/o-festivalu/; https://www.blamage.cz/; https://www.kapelakrypton.cz/biografie/; https://www.fata-morgana.cz/.
- Čítače: band 929, venue 188, event max ID 00294, tour 5. Produkční import neproveden.
- Další krok: Zatrest fest 2025, 21. 6. 2025.


## XIII. století – Zatrest Fest 2025, Chomoutov u Olomouce (21. 6. 2025)

- Založen event `00295`: **Zatrest Fest 2025 (vol. 4)**, 21. 6. 2025 od 13:00, fotbalové hřiště TJ Sokol Chomoutov; nové venue `00189`, Dalimilova 45/81, Olomouc-Chomoutov, GPS 49.639899, 17.226934.
- GoOut a Darkzin uvádějí devět kapel; Olomoucký deník a Bandzone doplňují Zatrest jako desátou. Line-up: XIII. století, The Fialky, Vision Days, Tragedis, Muerti, Našrot, Gummy Pig, 111. pivní peruť, Nemístné návrhy a Zatrest.
- The Fialky uvádějí XIII. století v 19:15; oficiální archiv Našrot uvádí změnu setu na cca 16:30. Ostatní sety nemají ověřené časy.
- Založeny profily `00930` Gummy Pig (historická HC/punk kapela z roku 1989, demo Yuppie! 1991, pozdější reunion) a `00931` Nemístné Návrhy (Kladno, surf/dance music). Existující profily XIII. století `00810`, The Fialky `00002`, Vision Days `00011`, Tragedis `00013`, Muerti `00589`, Našrot `00781`, 111. pivní peruť `00078` a Zatrest `00216` znovu použity.
- Opravená lokalizace: „Chomutov-Olomouc“ v archivním záznamu je chybný/nejednoznačný zápis; GoOut a Bandzone potvrzují Chomoutov u Olomouce, adresu Dalimilova 45/81.
- Všech deset účastí zůstává announced bez individuálního post-event potvrzení. Zdroje: https://buyer-api.darkzin.cz/archiv-probehlych-akci/zatrest-fest-2025-vol-4-/; https://goout.net/cs/zatrest-fest-2025/szuswnx/; https://www.olomoucky.denik.cz/zpravy_region/zatrest-fest-olomouc-chomoutov-festival-punk-rock.html; https://www.thefialky.cz/odehrane-koncerty/; https://www.nasrot.cz/akce/koncerty/s35.aspx.
- Čítače: band 931, venue 189, event max ID 00295, tour 5. Produkční import neproveden.
- Další krok: KilianGang Kemp 2025, 10.–12. 7. 2025, rybník Olšovec, Jedovnice.


## XIII. století – Altros Rockfest 2025, Lovosice (18.–19. 7. 2025)

- Založen event `00297`: **Altros Rockfest 2025 (vol. 25)**, 18.–19. 7. 2025, Lesopark Osmička, Lovosice; nové venue `00191`, GPS 50.5181355, 14.050702.
- Podrobná fotogalerie s rozpisem po dnech uvádí pátek 18. 7.: NeuRoll, Syncopation, Ravachol, Elvenpath (DE), Nežfaleš, XIII. století, Punk Floid, Fatal Punishment a Unsolved Case. Sobota 19. 7.: Barbar Mamut, Tom77, The Excited, Louty, Šavlozubý ponožky, Totální nasazení, Youlie, Tydle Vidle, Mňága a Žďorp, Volant, Barbar Punk a Roztrhlej dedáč. Přesné časy setů nejsou zveřejněny.
- Oficiální pořadatel 6. 8. 2025 potvrdil, že se ročník uskutečnil 18.–19. 7., a jmenoval XIII. století mezi hlavními taháky. Proto je jeho účast confirmed_performed; ostatní účasti zůstávají announced bez individuálního post-event důkazu.
- Předběžný městský kalendář uváděl také Vráťu Hoška a Habilis, ale podrobný rozpis obou dnů je neobsahuje. Zůstávají otevřenými kandidáty, nejsou vloženi do line-upu.
- Založeny profily `00943` NeuRoll (event-only), `00944` Syncopation (event-only), `00945` Ravachol (event-only, identita nevyřešena), `00946` Elvenpath (DE), `00947` Unsolved Case, `00948` Barbar Mamut, `00949` Tom77 (event-only), `00950` The Excited, `00951` Šavlozubý ponožky, `00952` Youlie a `00953` Tydle Vidle. Existující profily dalších 11 účinkujících byly znovu použity.
- Zdroje: https://www.cklovos.cz/aktuality/altros-rockfest-oslavil-%C4%8Dtvrt-stolet%C3%AD-obrovskou-%C3%BA%C4%8Dast%C3%AD; https://www.jiripetrak.cz/cs/altros-rockfest-2025-25-rocnik-1979/; https://www.darkzin.cz/archiv-probehlych-akci/altros-rockfest-2025-vol-25-/; https://dnesek.lovosice.com/wp-content/archiv/2025/2507.pdf#page=13.
- Čítače: band 953, venue 191, event 297, tour 5. Produkční import neproveden.
- Další krok: Festival malých pivovarů Jihlavska 2025 (19. 7. 2025), poté Holba Rock na grilu, Brutal Assault, Rockové sady a GOTHIC IGLAU.


## XIII. století – Altros Rockfest 2025 (18.–19. 7. 2025)

- Event `00297`: **Altros Rockfest 2025 (vol. 25)**, 18.–19. 7. 2025, Lesopark Osmička, Lovosice; venue `00191`, GPS 50.5181355, 14.050702, adresa Zámecká.
- Denní rozpis uvádí pátek 18. 7.: NeuRoll, Syncopation, Ravachol, Elvenpath, Nežfaleš, XIII. století, Punk Floid, Fatal Punishment, Unsolved Case. Sobota 19. 7.: Barbar Mamut, Tom77, The Excited, Louty, Šavlozubý ponožky, Totální nasazení, Youlie, Tydle Vidle, Mňága a Žďorp, Volant, Barbar Punk a Roztrhlej Dedáč. Přesné časy setů nejsou uvedeny.
- Oficiální pořadatel CK Lovoš dne 6. 8. 2025 potvrzuje konání ročníku a jmenuje XIII. století mezi hlavními taháky; jeho účast je proto `confirmed_performed`. U ostatních kapel zůstává stav `announced` bez individuálního post-event důkazu.
- Založeny profily `00943–00953`: NeuRoll, Syncopation, Ravachol, Elvenpath (DE), Unsolved Case, Barbar Mamut, Tom77, The Excited, Šavlozubý ponožky, Youlie a Tydle Vidle. Existující profily XIII. století `00810`, Nežfaleš `00004`, Punk Floid `00018`, Fatal Punishment `00790`, Louty `00117`, Totální nasazení `00003`, Mňága a Žďorp `00282`, Volant `00058`, Barbar Punk `00649` a Roztrhlej Dedáč `00556` znovu použity.
- Předběžný městský seznam uvádí navíc Vráťu Hoška a Habilis, ale podrobný denní rozpis je neobsahuje; zůstávají otevřenými kandidáty bez vazby do eventu.
- Zdroje: https://www.jiripetrak.cz/cs/altros-rockfest-2025-25-rocnik-1979/; https://www.cklovos.cz/aktuality/altros-rockfest-oslavil-%C4%8Dtvrt-stolet%C3%AD-obrovskou-%C3%BA%C4%8Dast%C3%AD; https://www.darkzin.cz/archiv-probehlych-akci/altros-rockfest-2025-vol-25-/; https://neuroll.cz/gigs/?played=1; https://dnesek.lovosice.com/wp-content/archiv/2025/2507.pdf#page=13.
- Čítače: band 953, venue 191, event 297, tour 5. Produkční import neproveden.
- Další krok: Festival malých pivovarů Jihlavska 19. 7. 2025.


## XIII. století – Festival malých pivovarů Jihlavska 2025 (19. 7. 2025)

- Založen event `00298`: **Festival malých pivovarů Jihlavska 2025**, 19. 7. 2025 od 14:00, areál za zdravotním střediskem v Lukách nad Jihlavou; znovu použita venue `00176` a její GPS 49.37259601922739, 15.701608270262989.
- Předakční program Třebíčského deníku uvádí pět kapel: KISS Czech Company, Morava, Pefr Jam, Vigo a XIII. století. XIII. století mělo vystoupit od 20:00; vstupné 150 Kč. Kalendář DoJihlavy potvrzuje začátek ve 14:00 a místo.
- Následný video-report Třebíčského deníku výslovně uvádí „Na Festivalu minipivovarů v Lukách zahrálo XIII. století“ a potvrzuje jeho vystoupení. XIII. století je confirmed_performed; ostatní čtyři účasti zůstávají announced.
- Založeny profily `00954` KISS Czech Company (Vysočina, vznik 2000, název od 2004) a `00955` Pefr Jam (Třebíč, vznik 2012). Existující profily `00850` Vigo (Jihlava, vznik 1998) a `00851` Morava (Třebíč, vznik 1987) znovu použity a propojeny s akcí; XIII. století `00810` znovu použito.
- Zdroje: https://trebicsky.denik.cz/volny-cas/tipy-na-vikend-letni-kino-traktromanie-vlaky-pout-nohejbal-20250717.html; https://www.dojihlavy.cz/akce/festival-malych-pivovaru-jihlavska-2025; https://www.jihlavska.drbna.cz/kultura/28827-tipy-na-vikend-v-jihlave-bude-jelen-v-lukach-minipivovary-a-v-simanove-veterani.html; https://www.vlukach.cz/akce.php?akid=416&coid=&den=7&kdeid=&kdoid=&mes=5&rok=2025&vps=2.
- Čítače: band 955, venue 191, event 298, tour 5. Produkční import neproveden.
- Další krok: Holba Rock na grilu 2025 (25.–26. 7.), následně Brutal Assault, Rockové sady a GOTHIC IGLAU.


## XIII. století – Festival malých pivovarů Jihlavska 2025 (19. 7. 2025)

- Event `00298`: **Festival malých pivovarů Jihlavska 2025**, 19. 7. 2025 od 14:00, areál za zdravotním střediskem, Luka nad Jihlavou; existující venue `00176` (náměstí 9. května 675, GPS 49.37259601922739, 15.701608270262989). Vstupné 150 Kč.
- Třebíčský deník uvádí pět účinkujících: KISS Czech Company, Morava, Pefr Jam, Vigo a XIII. století. XIII. století vystoupilo od 20:00; následující video-report „Na Festivalu minipivovarů v Lukách zahrálo XIII. století“ potvrzuje skutečné odehrání. Ostatní čtyři účasti zůstávají announced bez individuálního post-event důkazu.
- Znovu použity profily XIII. století `00810`, Vigo `00850` a Morava `00851`; založeny plné profily KISS Czech Company `00954` a Pefr Jam `00955`. Profil Vigo zůstává pod existujícím ID/key; nebyl přejmenován ani odstraněn.
- Zdroje: https://trebicsky.denik.cz/volny-cas/tipy-na-vikend-letni-kino-traktromanie-vlaky-pout-nohejbal-20250717.html; https://www.dojihlavy.cz/akce/festival-malych-pivovaru-jihlavska-2025; https://www.darkzin.cz/archiv-probehlych-akci/festival-malych-pivovaru-jihlavska/; https://jihlavska.drbna.cz/kultura/28827-tipy-na-vikend-v-jihlave-bude-jelen-v-lukach-minipivovary-a-v-simanove-veterani.html.
- Čítače: band 955, venue 191, event 298, tour 5. Produkční import neproveden.
- Další krok: Holba Rock na grilu 2025, 25.–26. 7., letiště Opava–Kylešovice.


## Baby Secondhand – Plzeň, Divadlo pod lampou (16. 4. 2016)

- Založen event `00304`: **Baby Secondhand, S.V.Z. a The Jokers – Plzeň 2016**, 16. 4. 2016 od 21:00, Divadlo pod lampou (existující venue `00013`). Vstupné 100 Kč předprodej / 120 Kč na místě.
- Plzeňská hudba uvádí akci v archivu „Odehrané koncerty“ a jmenuje kompletní program: Baby Secondhand, S.V.Z. a The Jokers. Stejný záznam je uveden také v archivu místa Divadlo pod lampou. Všechny tři účasti jsou confirmed_performed.
- Založeny profily `00956` S.V.Z. (Klatovy, punk; vznik a diskografie zatím neověřeny) a `00957` The Jokers (Plzeň, punk rock; vznik a diskografie zatím neověřeny). Baby Secondhand `00606` a Divadlo pod lampou `00013` znovu použity.
- Zdroje: https://ww.plzenskahudba.cz/kapely.php?detail=6181; https://plzenskahudba.cz/mista.php?detail=15; https://plzenskahudba.cz/kapely.php?detail=326; https://plzenskahudba.cz/kapely.php?detail=225; https://bandzone.cz/svz; https://bandzone.cz/thejokers.
- Čítače: band 957, venue 194, event 304, tour 5. Produkční import neproveden.
- Další krok: pokračovat dvěma koncerty Baby Secondhand v roce 2017 (22. 4. a 28. 10.) v Divadle pod lampou; ověřit úplné line-upy, případné další zdroje a deduplikovat proti event indexu 2017.


## Fest Pod Parou 2022 – další kontrola neověřených účastí (2. 12. 2026)

- Zkontrolováno dalších pět dosud oznámených účastí: Censorshit (29. 7., 20:30, Stage B), Záviš (29. 7., 11:55, Stage A), Call the Cops (28. 7., 15:55, Stage A), Prawda (28. 7., 18:40, Stage A) a Stále Nič (29. 7., 11:30, Stage B).
- Oficiální pořadatel potvrzuje zařazení Censorshit, Call the Cops a Záviše do programu; u Stále Nič zveřejnil profil kapely. Bandzone uvádí všech pět jmen v seznamu účinkujících a Záviše výslovně v pátečním programu. Tyto zdroje dokládají oznámený program, nikoli skutečné odehrání.
- Prověřeny kapelní profily/archivy Bandzone, Darkzin, Festivaly.eu, Concert Archives a dostupné další výsledky. U žádné z pěti kapel nebyl nalezen individuální post-event důkaz přímo potvrzující vystoupení na tomto ročníku. U Censorshit je k dispozici kapelní Bandzone profil s diskografií a kontakty, ale bez přístupného archivu odehraných koncertů pro rok 2022. U Stále Nič byly dohledány jiné odehrané akce roku 2022, nikoli tento festival. U Prawdy se dostupná koncertní databáze zaměřuje na jiné roky; u Call the Cops nalezené koncertní archivy neprokazují účast v Trutnově 2022.
- Do eventu 00198 a source profilu source_fest-pod-parou-2022.json přidán Bandzone event listing jako sekundární zdroj programu. Výslovně je označen jako nedostatečný pro potvrzení skutečného odehrání. Žádný status účasti nebyl změněn.
- Kontrolní součet eventu zůstává **40 confirmed_performed, 1 not_performed, 24 announced z 65 setů**. Žádný event, kapela ani místo nebyly smazány nebo sloučeny; produkční import neproveden.
- Další krok: pokračovat stejnou metodou u dalších neověřených účinkujících, prioritně Veselí Koníci, Roztrhlej Dedáč, Out Of Control, Svoloč a Hannibal Lecter. Rok 2021 nezačínat, dokud nebude uzavřen celý ročník 2022.


## Baby Secondhand – koncerty Plzeň, Divadlo pod lampou (2017)

- Event `00305`: **Baby Secondhand, Nežfaleš a The Jokers – Plzeň 2017**, 22. 4. 2017 od 20:00, Divadlo pod lampou. Vstupné 120 Kč předprodej / 150 Kč na místě.
- Event `00306`: **Baby Secondhand, Cheers! a Tragedis – Plzeň 2017**, 28. 10. 2017 od 20:00, Divadlo pod lampou. Vstupné 100 Kč.
- Obě akce jsou uvedeny v archivu „Odehrané koncerty“ profilu Baby Secondhand na Plzeňské hudbě a současně v archivu místa Divadlo pod lampou. Všechny účasti jsou confirmed_performed.
- Znovu použity profily Baby Secondhand `00606`, Nežfaleš `00004`, The Jokers `00957`, Cheers! `00499`, Tragedis `00013` a venue Divadlo pod lampou `00013`. Nové profily nebyly potřeba.
- Zdroje: https://ww.plzenskahudba.cz/kapely.php?detail=6181; https://plzenskahudba.cz/mista.php?detail=15; profily Cheers!: https://plzenskahudba.cz/kapely.php?detail=2343; Tragedis: https://plzenskahudba.cz/kapely.php?detail=6075.
- Čítače: band 957, venue 194, event 306, tour 5. Produkční import neproveden.
- Další krok: pokračovat koncerty Baby Secondhand v roce 2019 podle Plzeňské hudby: 30. 3. Falcon Club Klatovy; 27. 6. Za Koule Punk Fest, Modrá Vopice Praha; 13. 9. Music Club Drago, Kopřivnice; 6. 12. Divadlo pod lampou Plzeň; 7. 12. Storm Club Praha; 14. 12. Favál Brno. Deduplikovat a doplnit kompletní line-upy a místa.


## XIII. století – Holba Rock na grilu 2025 (25.–26. 7. 2025)

- Event `00307`: **Holba Rock na grilu 2025 (vol. 13)**, 25.–26. 7. 2025, Stříbrné jezero, Opava; nová venue `00195` (GPS 49.9552537, 17.8948503). Festival se pro rok 2025 přestěhoval z letiště Opava–Kylešovice ke Stříbrnému jezeru. Zastaralý archivní listing Darkzin nadále uvádí původní letiště; místo je proto převzato z aktuálnějších zpráv pořadatele a města.
- Bandzone uvádí páteční sestavu 25. 7. od 14:00: Olympic, Trautenberk, Brutus, Tublatanka, Bohemian Metal Rhapsody, Adobre, Hovädá.sk, Imodium, Gate Crasher, Kapriola, Komunál, Premier, Porta Inferi, TH!S, Viktor Dyk & WAW a XIII. století. Oficiální aftermovie Radio Čas Rock doplňuje Syndrom a uvádí všech 17 interpretů mezi kapelami, které na festivalu skutečně hrály. XIII. století je confirmed_performed; přesné časy setů nejsou uvedeny. Syndrom nemá potvrzený konkrétní festivalový den.
- Založeny profily `00958–00971`: Brutus, Tublatanka, Bohemian Metal Rhapsody, Olympic, Trautenberk, Adobre, Hovädá.sk, Gate Crasher, Kapriola, Premier, Porta Inferi, TH!S, Viktor Dyk & WAW a event-only Syndrom. Znovu použity Imodium `00197`, Komunál `00914` a XIII. století `00810`.
- Předběžný archiv Darkzin uvádí také Kurtizány z 25. Avenue, ale kapela není v podrobném Bandzone seznamu ani v oficiálním aftermovie; zůstává kandidátem bez eventové vazby.
- ID byla po zjištění souběžně založených záznamů globálně sjednocena: venue `00195`, event `00307`, kapely `00958–00971`. Původní pracovní soubory s kolidujícími ID `00195`, `00299`, `00956` a `00957` nebyly smazány; byly označeny `superseded_duplicate` a nejsou v indexech.
- Zdroje: https://bandzone.cz/koncert/554519-opava-stribrne-jezero-holba-rock-na-grilu-2025; https://www.youtube.com/watch?v=iawNG7VfNtE; https://www.regionopavsko.cz/prilohy/item/holba-rock-na-grilu-se-stehuje; https://www.opava-city.cz/cz/nabidka-temat/doprava/aktuality/sobotni-festivaly-fotbal-si-vyzadaji-uzaverky-posileni-dopravy.html; https://kdesizahrat.cz/cs/prirodni-koupani/opava/detail/stribrne-jezero/.
- Produkční import neproveden. Aktivní další větev podle checkpointu zůstává Baby Secondhand – dokončit koncerty 22. 4. a 28. 10. 2017 v Divadle pod lampou.


## Fest Pod Parou 2022 – další pětice profilů a kontrola účastí (2. 12. 2026)

- Prověřeny Veselí Koníci (`00668`), Roztrhlej Dedáč (`00556`), Out Of Control (`00673`), Svoloč (`00674`) a Hannibal Lecter (`00838`). Jejich sloty v oficiálním harmonogramu: 28. 7. Veselí Koníci 15:00 Stage A; 29. 7. Roztrhlej Dedáč 10:30 Stage B, Out Of Control 12:30 Stage B, Svoloč 13:30 Stage B, Hannibal Lecter 15:35 Stage A.
- U žádné z pěti kapel nebyl nalezen individuální post-event důkaz potvrzující konkrétní odehraný set. Všechny účasti zůstávají `announced`; programové oznámení, plakát a Bandzone seznam účinkujících se nepovažují za důkaz odehrání.
- Doplněny profily Veselých Koníků: vznik 1999, alba Na Koně (2002) a Punková pohádka (2004); Svoloče: vznik 2003, alba Běda Vám...! (2005), Denní tisk (2009), Je mi tě líto Republiko (2011); Roztrhlého Dedáče: vznik na konci 2014, Roztrhlej demáč (2016), Do Roztrhání (2024). Doplněny zdroje pořadatele a Bandzone.
- Identita Out Of Control byla rozlišena: festivalový katalog uvádí pražskou kapelu v kategorii violence/alternative. Nesmí se sloučit se stejnojmennou hardcore-punkovou skupinou z Hradce Králové (`outofcontrolpunx`). Stávající eventový profil `00673` byl doplněn, key a ID zůstaly zachovány.
- Hannibal Lecter (`00838`) byl rozšířen z event-only profilu na obsahově plný profil: vznik 1997, Kojetín (podpořeno dobovou recenzí z roku 1998), nu-metal/hardcore, demo Departure from Normal (1998), alba Hannibal Lecter (2006), In The Same Rings (2009), Avenue to Emptiness (2013), historické personální změny, oficiální web a veřejné kontakty. Údaj „Hell“ v lokaci Bandzone je nekonzistentní s dobovou kojetínskou recenzí a kontaktními údaji; v profilu je vysvětleno, proč se používá Kojetín.
- Event `00198` dostal doplňující zdroje a kontrolní poznámku; source profil `source_fest-pod-parou-2022.json` rozšířen o sedm konkrétních zdrojových záznamů. Statusy účastí nebyly měněny. Počet zůstává 40 `confirmed_performed`, 1 `not_performed`, 24 `announced` z 65 setů.
- Žádné entity nebyly smazány ani sloučeny; žádné nové ID nebylo rezervováno. Produkční import neproveden.
- Další krok: pokračovat zbývajícími oznámenými účinkujícími ročníku 2022 a dohledávat přímé post-event důkazy. Ročník 2021 nezačínat, dokud nebude uzavřen celý ročník 2022.
- Zdroje: https://podparou.cz/novinky/detail/id/2369; https://podparou.cz/novinky/detail/id/2375; https://podparou.cz/novinky/detail/id/2376; https://podparou.cz/novinky/detail/id/2368; https://bandzone.cz/veselikonici?at=info; https://bandzone.cz/svoloc?at=info; https://bandzone.cz/dedac; https://bandzone.cz/outofcontrol; https://bandzone.cz/hanniballecter?at=info; https://metalbreath.cz/PDF/MB42.pdf#page=7; https://bandzone.cz/koncert/526601-trutnov-na-bojisti-fest-pod-parou.


## Fest Pod Parou 2022 – další kontrola a potvrzení Inkoustu Pana Boučka (2. 12. 2026)

- V dalším průchodu byla kontrolována pětice Riot Chaos (`00552`), Zkrat (`00682`), Flashback (`00683`), Biblbroxx (`00684`) a Inkoust Pana Boučka (`00598`).
- **Inkoust Pana Boučka je nově confirmed_performed**: vlastní archiv odehraných koncertů kapely Bandzone uvádí Fest Pod Parou v Trutnově 30. 7. 2022; oficiální harmonogram určuje 16:30 na Stage B. Profil doplněn: Mladá Boleslav, vznik 1984, punk rock, návrat po přestávce a album Historie (2019). Zdroje: https://bandzone.cz/inkoustpanaboucka?at=gig&gy=2022; https://bandzone.cz/inkoustpanaboucka?at=info; https://podparou.cz/novinky/detail/id/2369.
- Riot Chaos: profil Bandzone potvrzuje punk / Peruc a oficiální pořadatel popisuje anarchopunkovou kapelu, ale nalezený materiál zatím neprokazuje odehrání festivalového setu.
- Flashback: profil Bandzone potvrzuje hardcore kapelu z Hradce Králové, vznik projektu 2015 a název Flashback od 2016/2017; album First Class Ticket To Resurrection (2019). Pro tento festival nebyl nalezen individuální post-event doklad.
- Biblbroxx: oficiální pořadatel uvádí vznik v Brně v roce 1995, old-school punk a diskografii; kapelní web má archiv odehraných akcí, ale zatím nalezený výpis nepokrývá ročník 2022. Účast proto zůstává announced.
- Zkrat: zatím nebyl nalezen dostatečně spolehlivý kapelní archiv, který by doložil skutečné odehrání; status zůstává announced.
- U těchto čtyř neověřených kapel se status nemění. Festivalové oznámení, plakát a obecný lineup nejsou důkazem odehrání.
- Kontrolní součet eventu `00198`: **41 confirmed_performed, 1 not_performed, 23 announced z 65 setů**. Žádné entity nebyly smazány ani sloučeny; žádné nové ID nebylo rezervováno. Produkční import neproveden.
- Další krok: pokračovat zbývajícími oznámenými účinkujícími ročníku 2022 a hledat přímé post-event důkazy; ročník 2021 nezačínat před uzavřením roku 2022.
- Další zdroje: https://podparou.cz/novinky/detail/id/2374; https://bandzone.cz/riotchaos; https://bandzone.cz/flashbackhkhc?at=gig&gy=2022; https://bandzone.cz/biblbroxx; https://biblbroxx.webnode.cz/odehrane-akce/.


## Fest Pod Parou 2022 – další profily a otevřená identita Zkratu (2. 12. 2026)

- Doplněny profily Riot Chaos (`00552`), Zkrat (`00682`), Flashback (`00683`) a Biblbroxx (`00684`).
- Riot Chaos: punk/anarchopunk z Peruce; pořadatel v roce 2022 uvádí přibližně tříletou historii, proto přesný rok vzniku zůstává nevyplněn. Bandzone uvádí skladby Anarchie, Squaty a Barikády.
- Zkrat: plzeňská progressive-punková/rocková kapela, vznik 14. 5. 2006, první koncert 29. 9. 2007 v Dolanech u Klatov, demo Z hovna byč (2008), singl Hymna DHC Plzeň (2010). Profil má zprávu „ZKRAT končí“ z prosince 2010. Totožnost účinkujícího Zkratu v programu FPP 2022 je proto otevřená; kapelu nelze bez dalšího důkazu považovat za obnovenou ani ji sloučit s jinou identitou.
- Flashback: hradecký old-school hardcore projekt vznikl 2015 jako Up Standard, v roce 2016 přijal název Flashback; první koncert pod novým názvem koncem 2017; album First Class Ticket To Resurrection vydáno 22. 2. 2019.
- Biblbroxx: Brno, vznik 1995; doplněna historie a nahrávky Super príma muzika (živá kazeta cca 1999), Mějte se fajn... (2006) a Ještě se točí (2010).
- Ga-Ga Zielone Żabki zůstává zahraniční účinkující; její historii nerozvíjím do samostatné koncertní větve. Oficiální pořadatel potvrzuje původ v Jaworu a rok založení 1987.
- U Riot Chaos, Zkrat, Flashback a Biblbroxx nebyl nalezen individuální post-event důkaz pro konkrétní set na FPP 2022; účasti zůstávají announced. Jedinou novou změnou stavu z tohoto průchodu je předchozí potvrzení Inkoustu Pana Boučka.
- Kontrolní součet eventu `00198`: **41 confirmed_performed, 1 not_performed, 23 announced z 65 setů**. Žádné entity nebyly smazány ani sloučeny; žádné nové ID nebylo rezervováno. Produkční import neproveden.
- Další krok: pokračovat zbývajícími oznámenými účinkujícími ročníku 2022, prioritně Záviš, Call the Cops, Censorshit, The Locos, Stará Puška a Zkrat (ověřit identitu); ročník 2021 nezačínat před uzavřením roku 2022.
- Zdroje: https://podparou.cz/novinky/detail/id/2374; https://bandzone.cz/riotchaos; https://bandzone.cz/zkrat?at=info; https://bandzone.cz/flashbackhkhc/album/92889-first-class-ticket-to-resurrection.html; https://bandzone.cz/biblbroxx?at=info&cd=1; https://www.supraphonline.cz/album/544168-mejte-se-fajn; https://www.fajtfest.com/news/559-flashback-hkhc; https://archiwum.mors.ug.edu.pl/media/aktualnosci/50793/analogs_ga-ga_zielone_zabki_farben_lehre_w_uchu_28_listopada.


## Fest Pod Parou 2022 – další ověřovací průchod účastí (2. 12. 2026)

- **Perkele (00678)**: změněno z `announced` na `confirmed_performed`. Retrospektivní koncertní archiv Festivaly.eu, sekce „Verwirklichte Konzerte“, uvádí Fest Pod Parou 2022 v Trutnově 28.–30. 7. 2022 mezi odehranými koncerty kapely. Zdroj: https://festivaly.eu/de/interpreten/perkele/3576/gespielt-events. Jde o nezávislý sekundární gigography zdroj, nikoli pouze předfestivalový program.
- Znovu prověřeny dostupné Bandzone archivy Veselí Koníci, N.V.Ú., Riot Chaos, Zkrat, Svoloč, Hannibal Lecter, Censorshit, Biblbroxx a Flashback; v načtených archivech nebyl nalezen záznam Fest Pod Parou 2022. Jejich stav zůstává `announced`.
- U Call the Cops prověřen Concert Archives; dostupný záznam uvádí až vystoupení Pod Parou 29. 7. 2023, nikoli 2022. Pro ročník 2022 tedy nejde o důkaz.
- Doplňkově dohledáno oficiální video Konfliktu z Trutnova 1. 8. 2022 (`https://www.youtube.com/watch?v=DvERzWZ8jBo`), které potvrzuje jejich účast; Konflikt už byl veden jako `confirmed_performed`, proto se stav nemění. Video Do řady! z 21. 8. 2022 bylo rovněž už zohledněno.
- Stav eventu `00198`: **42 confirmed_performed, 1 not_performed, 22 announced**. Ročník 2021 zůstává uzavřený, dokud nebude 2022 dokončen.


## Fest Pod Parou 2022 – další ověřovací průchod účastí (2. 12. 2026, pokračování)

- **Čertůf Punk (00681)**: změněno z `announced` na `confirmed_performed`. Video „Čertůf Punk – Zkurvenej den“, zveřejněné 7. 8. 2022, výslovně popisuje záznam jako vystoupení na Festu Pod Parou XIX v Trutnově 30. 7. 2022. Zdroj: https://www.youtube.com/watch?v=muejIiUZz-0.
- Další cílené hledání videí a archivů pro Prawda, Stále Nič, Záviš, The Locos, Veselí Koníci, Roztrhlej Dedáč, Izerbejdżan, Adam Bomb a Ga-Ga Zielone Żabki nepřineslo přímý post-event důkaz. Jejich stav zůstává `announced`.
- **Adam Bomb**: oficiální současný web uvádí aktuální tour dates 2026, nikoli historický archiv roku 2022; bez důkazu pro Trutnov.
- **Deez Nuts**: Concert Archives a Ents24 uvádějí v červenci 2022 jiné koncerty (Košice 6. 7., 2000Trees 6.–9. 7.) a březnové evropské turné bylo odloženo na 2023; žádný z těchto zdrojů nepotvrzuje Trutnov 28.–30. 7. 2022.
- **Izerbejdżan**: oficiální polský vězeňský článek potvrzuje koncert kapely 12. 11. 2022 v Zarębě, nikoli Fest Pod Parou. Není to důkaz účasti na festivalu.
- **Čertůf Punk** je nyní 43. potvrzeným účinkujícím; stav eventu `00198`: **43 confirmed_performed, 1 not_performed, 21 announced**. Ročník 2021 zůstává uzavřený.


## Fest Pod Parou 2022 – další ověřovací průchod účastí (2. 12. 2026, třetí část)

- **The Locos (00840)**: změněno z `announced` na `confirmed_performed`. Individuální gigografie Songkick uvádí Fest Pod Parou 2022 jako minulý koncert kapely 28.–30. 7. 2022 v Na Bojišti, Trutnov. Zdroj: https://www.songkick.com/artists/199854-locos/gigography.
- Jde o sekundární koncertní archiv konkrétní kapely; nepoužívá se pouze předfestivalový lineup. Tímto důkazem je stav The Locos potvrzen.
- Stav eventu `00198`: **44 confirmed_performed, 1 not_performed, 20 announced**. Ročník 2021 zůstává uzavřený.


## Fest Pod Parou 2022 – další archivní kontrola (2. 12. 2026)

- Prohledány individuální Bandzone archivy 2022 pro Veselí Koníci, Hannibal Lecter, Flashback a N.V.Ú.; žádný z těchto profilů v načteném archivu neobsahuje záznam Fest Pod Parou 2022. Samotná absence záznamu není důkazem neúčasti, proto zůstávají `announced`.
- U Záviše prověřen profil Kultura.cz; uvádí životopis a diskografii, ale sekce archivu akcí hlásí 0 akcí. Bez potvrzení festivalu.
- U Ga-Ga Zielone Żabki prověřen Concert Archives; v roce 2022 uvádí koncerty 30. 4. v Kołobrzegu a 24. 9. v Rotterdamu, nikoli Trutnov. Jde o neúplný sekundární archiv, proto se neoznačuje `not_performed`.
- U Izerbejdżanu nalezen oficiální článek polské vězeňské služby o koncertu 12. 11. 2022 v Zarębě; nepotvrzuje ani nevyvrací festival 28.–30. 7.
- U Stará Puška prohlédnut oficiální web; uvádí sólového interpreta a současný seznam koncertů, nikoli archiv roku 2022. Bez důkazu.
- U The Locos byl naopak nalezen individuální gigový archiv Songkick, který potvrzuje Fest Pod Parou 2022; tento záznam je již zohledněn jako `confirmed_performed`.
- Žádný další stav se nemění. Event `00198` zůstává na **44 confirmed_performed, 1 not_performed, 20 announced**. Nepřítomnost v neúplném koncertním archivu není automaticky považována za zrušení vystoupení.


## Baby Secondhand → Prasákův Gauč – další potvrzený koncert (2. 12. 2026)

- Doplněn event `00339`: **Punkový minifestival k poctě Františka Sahuly**, U Vodvárků, Kolín, 30. 3. 2018.
- Zpětná fotoreportáž Svoboda.info publikovaná 31. 3. 2018 výslovně potvrzuje konání akce a všech šest vystupujících: Prasákův Gauč, Jednota Kolín, Driák, Inseminační stanice, Synové výčepu a Blikající miminko. Komentář pod článkem upozorňuje na původně neúplný soupis a výslovně doplňuje Driák.
- Prasákův Gauč je v eventu `00339` veden jako `confirmed_performed`; event má `event_status: occurred`, venue je existující U Vodvárků (`00202`). Nové profily kapel ani venue nebyly potřeba.
- Přidán zdroj `source-prasakuv-gauc-frantisek-sahula-2018.json`, doplněn profil kapely `00981`, index roku 2018 a čítač eventů.
- GarageFest 2015 (`00334`) a Garagefest 2016 (`00335`) zůstávají bez změny: koncertní archivy potvrzují jejich uvedení v line-upu, nikoli nezávisle konkrétní odehrání setu Prasákova Gauče. Mikulášský večírek 2. 12. 2017 (`00338`) zůstává `announced/listed`.
- Po zápisu: **981 kapel, 210 míst, 5 tour, 339 eventů**. Produkční import neproveden; žádné entity nebyly mazány.
- Zdroje: https://www.svoboda.info/galerie/party/foto_pamatku-frantiska-sahuly-uctili-punkovym-minifestivalem/; https://bandzone.cz/driak?at=gig&gy=2018.


## Plexis – koncertní větev 2022, první dvě doložené akce (2. 12. 2026)

- Výchozí profil: Plexis `00408`; samostatný projekt Plexisovjanka `00588` zůstává odlišnou identitou.
- Zapsán event `00340`: Plexis na Melodce!, Brno, 12. 5. 2022, 19:30, 200 Kč; line-up Plexis, Pořád stejně (`00982`) a T-Bone (`00983`). Použita existující venue Melodka `00127`; doplněna historická adresa Kounicova 20/22. Odehrání setů zatím není nezávisle potvrzeno, status účastí zůstává announced.
- Zapsán event `00341`: Plexis, ADHD Helmut a Zkrat, Slash bar, Karlovy Vary, 21. 5. 2022 od 20:00; nová venue `00211`. ADHD Helmut dostal plný profil `00984`; Zkrat je veden jako event-only `00985`, protože nelze bezpečně sloučit s plzeňským Zkratem `00682`, který ukončil činnost v roce 2010.
- T-Bone `00983` je samostatný event-only profil; neslučovat se stávajícím T-Bone `00046` ze Žďáru nad Sázavou bez důkazu totožnosti.
- Nový source profil: `source_plexis_concert_branch_2022.json`; aktualizovány profily Plexis, Melodka, indexy kapel/míst/akcí a čítače.
- Čítače po zápisu: band 985, venue 211, event 341, tour 5. Produkční import neproveden; žádné entity nebyly mazány.
- Další krok: pokračovat dalšími archivními akcemi Plexis z roku 2022 v pořadí podle data; u každé doplnit kompletní line-up, místo, status odehrání a vazby do hloubky nejvýše 3 hran. Zvlášť prověřit 14. 4. Bohuslavice nad Metují, 23. 4. Stříbrná Skalice, 12.–13. 8. Chodrockfest a další termíny z archivu Plexis.


## Plexis – koncertní větev 2022, další tři akce (2. 12. 2026)

- Event `00342`: Plexis v Baladě, Praha, 19. 3. 2022 od 19:00; venue Balada Bar `00212`. Archivní detail uvádí „Plexis, a další“, další jména nejsou dostupná. Line-up zůstává výslovně neúplný a žádní účinkující nebyli domyšleni.
- Event `00343`: P×L×H, Plexis a Barkas, 14. 4. 2022, NOISE Bar, Bohuslavice nad Metují; venue `00213`, event-only profil P×L×H `00986`, Barkas `00091`, Plexis `00408`.
- Event `00344`: Plexis P.M. Na Marjánce, Stříbrná Skalice, 23. 4. 2022 od 20:00; venue Restaurace Na Marjánce `00214`. Název Plexis P.M. je připojen k profilu Plexis `00408`, nikoli k nové identitě.
- U všech tří akcí jsou účasti zatím announced; zdroje jsou archivní listingy, nikoli nezávislé post-event důkazy.
- Přidán source profil `source_plexis_concert_branch_2022_part2.json`; aktualizovány profil Plexis, indexy a čítače.
- Čítače: band 986, venue 214, event 344, tour 5. Produkční import neproveden; žádné entity nebyly mazány.
- Další krok: pokračovat chronologicky koncertem Plexis v Humpolci 14. 5. 2022; prověřit celý line-up Drunk Nun, T-Bone a Hakmak a deduplikovat T-Bone proti event-only profilu `00983`.


## Plexis – koncert v Humpolci, 14. 5. 2022 (2. 12. 2026)

- Zapsán event `00345`: Plexis – Humpolec 2022, Party house Tenesse `00215`, line-up Plexis `00408`, Drunk Nun `00987`, T-Bone `00046`, Hakmak `00988`.
- Hakmak dostal plný profil: Rohozná, vznik 2008, hardcore-punk/metal/punk, první vystoupení 1. Čeřínekfest, první demo 2008, LP 2011 a EP Čtyři v jednom (2014); přesné názvy prvních dvou vydání zůstávají nedoloženy.
- Drunk Nun: Humpolec, punk/garage, singl Skate (2022); rok vzniku kapely není odvozován z data registrace Bandzone.
- Oprava identity T-Bone: program Melodky i Humpolce odkazuje na Bandzone profil T-Bone (metal-rock / Žďár nad Sázavou), proto je event `00340` opraven na existující kapelu `00046`. Původní event-only záznam `00983` zůstává pouze jako auditní stopa se stavem `superseded_duplicate` a byl vyřazen z indexu.
- Čítače: band 988, venue 215, event 345, tour 5. Produkční import neproveden; žádné entity nebyly mazány.
- Další krok: pokračovat dalšími archivními akcemi Plexis z roku 2022 po 14. 5.; zvlášť prověřit koncert 21. 5. v Karlových Varech, 18.–19. 11. v Jablunkově a Frýdku-Místku a letní festivalové záznamy.


## Plexis – léto 2022: Český Krumlov a Fabrika Punk Fest (2. 12. 2026)

- Event `00347`: Plexis – Český Krumlov 2022, Club Museum Czech underground `00216`, 2. 7. 2022 od 20:00. Samostatný koncertní listing, line-up obsahuje pouze Plexis.
- Event `00346`: Fabrika Punk Fest Open Air 2022, MC Fabrika `00015`, České Budějovice, 3. 9. 2022. Line-up Plexis `00408`, Exni!To `00989`, Klauni `00991`, No More Hiroshima `00990`. Ticketing uvádí 18:00, Darkzin 17:30; rozdíl je zachován v poznámce, čas setu Plexis není znám.
- Exni!To má plný profil: založení 23. 11. 1999, první koncert konec dubna 2000 v Mladošovicích, doložená diskografie 2003–2014.
- No More Hiroshima: Strakonice, aktivní od 2017, chaos punk/hardcore, Demo 2017 a Near The End (2025).
- Klauni: České Budějovice, rock'n'roll/hardcore rock'n'roll; rok vzniku a diskografie zatím nedoloženy.
- Přidán source profil `source_plexis_concert_branch_2022_part4.json`; aktualizovány indexy, profil Plexis a čítače.
- Čítače: band 991, venue 216, event 347, tour 5. Produkční import neproveden; žádné entity nebyly mazány.
- Další krok: pokračovat dalšími archivními akcemi Plexis 2022; prověřit zejména KřikLoun FEST (18. 6.), JamRock (9.–11. 6.), Chodrockfest (12.–13. 8.), Starák Fest (12.–13. 8.) a Kravín fest (5.–6. 8.).


## Plexis – KřikLoun FEST 2022 (18. 6. 2022)

- Zapsán event `00348`: KřikLoun FEST 2022 (vol. 5), Restaurace Stromovka `00217`, Louny, 18. 6. 2022 od 12:00, vstupné 300 Kč.
- Line-up: Stamp Out System `00532`, Rumble Ansamble `00995`, Roztrhlej Dedáč `00556`, Nízká úroveň `00080`, Průser `00994`, Svoloč `00674`, Reckless `00993`, Do řady! `00106`, Vision Days `00011`, Plexis `00408`, S.A.S. `00992`.
- Pro S.A.S., Reckless, Průser a Rumble Ansamble jsou vytvořeny oddělené event-only profily; žádný z nich nebyl sloučen se stejně pojmenovaným profilem bez přímého důkazu. Konkrétně Průser 00994 není automaticky připojen k Bohušovicím 00759 ani Litvínovu 00798; Rumble Ansamble 00995 není sloučen s 00766.
- Přidán source profil `source_plexis_concert_branch_2022_part5.json`; aktualizovány indexy, profil Plexis a čítače.
- Čítače: band 995, venue 217, event 348, tour 5. Účasti zůstávají announced/unknown; produkční import neproveden.
- Další krok: pokračovat chronologicky koncertními a festivalovými vazbami Plexis 2022, zejména JamRock, Basinfirefest, Chodrockfest, Starák Fest a Kravín fest.


## Plexis – Starák Fest 2022 (12.–13. 8. 2022)

- Zapsán event `00349`: Starák Fest 2022 (vol. 18), Staré koupaliště – Radošovice `00218`, Říčany, 12.–13. 8. 2022, vstupné 299 Kč.
- Jmenované účinkující: Vypsaná fiXa `00646`, Prago Union `00997`, Plexis `00408`, Zputnik `00128`, Move Breakers `00998`, Acid Row `00996`. Archivní listing uvádí také další nejmenované kapely; nebyly domýšleny.
- Prago Union, Move Breakers a Acid Row mají samostatné event-only profily; bez důkazu se neslučují s jinými profily ani se nerozšiřují mimo rozsah této punkové větve.
- Přidán source profil `source_plexis_concert_branch_2022_part6.json`; aktualizovány indexy, profil Plexis a čítače.
- Čítače: band 998, venue 218, event 349, tour 5. Konkrétní den setu Plexis a odehrání zůstávají neověřené.
- Další krok: Kravín fest 2022 (5.–6. 8.) a Chodrockfest 2022 (12.–13. 8.); následně JamRock a Basinfirefest.


## Plexis – Kravín fest 2022 (5.–6. 8. 2022)

- Zapsán event `00350`: Kravín fest 2022 (vol. 6), Kravín Chválkov `00219`, 5.–6. 8. 2022, začátek 16:00, vstupné 600 Kč v předprodeji / 800 Kč na místě.
- Line-up: Čich feny `00999`, E!E `00074`, Indiánská rezervace `00428`, Konflikt `00059`, Malomocnost Prázdnoty `00053`, Nežfaleš `00004`, Nízká úroveň `00080`, Plán to kill `01000`, Plexis `00408`, Psychohlína `00079`, The Fialky `00002`, The Revolt `01001`, Totální nasazení `00003`, Vision Days `00011`, !V.V.Ú. `00014`, Zputnik `00128`, Nukleární hovada `00794`, S.A.S. `01002`, Ejakulující kokos `01003`.
- Nové event-only profily: Čich feny, Plán to kill, The Revolt, S.A.S. a Ejakulující kokos; žádný není sloučen s homonymem bez důkazu.
- Přidán source profil `source_plexis_concert_branch_2022_part7.json`; aktualizovány indexy, profil Plexis a čítače.
- Čítače: band 1003, venue 219, event 350, tour 5. Účasti a den vystoupení Plexis zůstávají announced/unknown.
- Další krok: Chodrockfest 2022 (12.–13. 8.), poté JamRock a Basinfirefest.


## Plexis – Chodrockfest 2022 (12.–13. 8. 2022)

- Zapsán event `00351`: Chodrockfest 2022, areál TJ Start `00220`, Domažlice, 12.–13. 8. 2022, cenové edice 550–850 Kč.
- Jmenovaní účinkující: Harlej `00877`, Škwor `01004`, Dymytry `01005`, Traktor `00424`, Wohnout `00590`, Jelen `01006`, Pokáč `01007`, Jakub Děkan `01008`, Xindl X `01009`, Alkehol `00941`, Fast Food Orchestra `00593`, Komunál `00914`, Prague Conspiracy `01010`, Záviš `00026`, Lety Mimo `01011`, Sticx `01012`, Plexis `00408`.
- Devět nových event-only profilů pro účinkující bez bezpečně ověřeného profilu; mimo punkovou větev se dále nerozvíjejí.
- Přidán source profil `source_plexis_concert_branch_2022_part8.json`; aktualizovány indexy, profil Plexis a čítače.
- Čítače: band 1012, venue 220, event 351, tour 5. Konkrétní den setu Plexis ani post-event potvrzení nejsou zatím doloženy.
- Další krok: JamRock 2022 a Basinfirefest 2022; pokračovat i dalšími archivními koncerty Plexis z druhé poloviny roku.


## Plexis – JamRock 2021+2022 (9.–11. 6. 2022)

- Zapsán event `00352`: JamRock 2021+2022 (vol. 14), Přírodní areál u letiště Žamberk `00221`, 9.–11. 6. 2022, start 12:00, vstupné 849–1 150 Kč.
- Punkové a související kapely v záznamu: Totální nasazení `00003`, Vypsaná fiXa `00646`, Zakázaný ovoce `00129`, Alkehol `00941`, Komunál `00914`, Traktor `00424`, Trautenberk `00962`, Hakmak `00988`, E!E `00074`, Plexis `00408`, Lety Mimo `01013`, SPS `00024`, Kohout plaší smrt `00482`.
- Lety Mimo má nový event-only profil `01013`, oddělený od záznamu `01011` z Chodrockfestu; bez ověření se neslučují.
- Přidán source profil `source_plexis_concert_branch_2022_part9.json`; aktualizovány indexy, profil Plexis a čítače.
- Čítače: band 1013, venue 221, event 352, tour 5. Konkrétní den setu Plexis a post-event potvrzení zůstávají nedoloženy.
- Další krok: Basinfirefest 2022 (23.–26. 6.) a následně další archivní koncerty Plexis.


## Plexis – Basinfirefest 2022 (23.–26. 6. 2022)

- Zapsán event `00353`: Basinfirefest 2020 + 2021 + 2022, hřiště Spálené Poříčí `00222`, Spálené Poříčí 510, 23.–26. 6. 2022, začátek 12:00.
- Oficiální rozpis jednodenních vstupenek z 25. 5. 2022 rozděluje 52 kapel po dnech: čtvrtek Belphegor, Blind Guardian, Bohemyst, Booters, Cocotte Minute, Debustrol, Epica, Ferat, Frog Leap, S.A.S., Suicide Silence, Symphony X; pátek Annisokay, Asmodeus, E!E, Ektomorf, Exorcizphobia, Gaia Mesiah, Grave Digger, Hentai Corporation, Hypnos, Rotting Christ, Satisfucktion, Saxon, Stellaris, XIII. Století; sobota Acid Row, Čad, Death To All, Gutalax, Infected Rain, Locomotive, Malignant Tumour, Nahum, Rolo Tomassi, Silent Generation, Steve 'n' Seagulls, Tublatanka, Van Canto, Vltimas; neděle Dog Eat Dog, Et Moriemur, Heilung, InnerSphere, Jinjer, Moonspell, Obscura, Sodom, SPS, Silent Stream of Godless Elegy, Welicoruss, Záviš.
- Historický archiv Darkzin a individuální gigografie Plexis uvádějí také Plexis, avšak oficiální denní rozpis pořadatele je neuvádí. Plexis je proto připojeno bez dne jako `announced`, nikoli confirmed_performed.
- Celkem 53 vazeb Band–Event; u 52 kapel jsou přiřazeny dny podle oficiálního rozpisu, ale odehrání jednotlivých setů není tímto rozpisem potvrzeno.
- Přidáno místo `00222`, event `00353`, 36 nových profilů účinkujících `01014–01050` (ID `01037` je vynecháno, protože Dog Eat Dog již existuje jako `00696`), source `source_plexis_concert_branch_2022_part10.json`; Acid Row `00996` doplněno z event-only na profil s ověřeným původem, rokem vzniku a žánrem.
- Čítače: band 1050, venue 222, event 353, tour 5. Produkční import neproveden.
- Další krok: dohledat post-event potvrzení Plexis a prověřit další koncerty Plexis v roce 2022; hloubka větve max. 3 hrany.


## Plexis – Barrák Music Hrad a Footfest 2022 (2.–16. 7. 2022)

- Event `00354`: PUNK!!! - Barrák Music Hrad 2022, Slezskoostravský hrad `00223`, Ostrava, 2.–3. 7. 2022, oficiální začátek 13:00, vstupné 900 Kč / 990 Kč online.
- Oficiální pořadatel uvádí Plexis v line-upu a odkazuje přímo na Bandzone Plexis. GoOut u stejného festivalu uvádí Plexisovjanka. Rozpor je zachován; do akce je podle primárního zdroje připojeno Plexis `00408`, nikoli samostatný profil Plexisovjanka `00588`.
- Line-up Barrák: The Exploited, GBH, Discharge, Stage Bottles, Podwórkowi Chuligani, Plexis, V.V.Ú., Bezlad, The Fialky, Do řady!, Bulbulators, Just Wär, The Neunikneš, Backfliping dog, The Bodybag, Copycats, Chráněná dílna.
- Event `00355`: Footfest 2020 + 2021 + 2022 (vol. 16), fotbalové hřiště Želeč u Tábora `00224`, 15.–16. 7. 2022, start 15:00, 850 Kč (2 dny) / 550 Kč (1 den).
- Line-up Footfestu je sjednocením dvou zdrojů: archiv Darkzin uvádí 24 jmen, Festivaly.eu dalších šest položek včetně Plexis. Zapsáno 30 unikátních účinkujících; zdrojový rozdíl zůstává v popisu.
- Individuální gigografie Festivaly.eu řadí Footfest 2022 mezi minulé koncerty Plexis; účast `00408` je proto `confirmed_performed`, ale konkrétní den setu není znám. Ostatní účasti zůstávají announced.
- Přidáno 14 profilů `01051–01064`, dvě místa `00223–00224`, dva eventy `00354–00355` a source `source_plexis_concert_branch_2022_part11.json`.
- Upřesněno: Fest Pod Parou 2022 již obsahuje potvrzený set Plexis 28. 7. 2022 ve 23:20 na Stage A; Basinfirefest zůstává pouze announced kvůli rozporu v line-upu.
- Čítače: band 1064, venue 224, event 355, tour 5. Produkční import neproveden.
- Další krok: pokračovat říjnovými a listopadovými koncerty Plexis 2022 (Havlíčkův Brod, Teplice, Děčín, Kladno, Jablonec, Sadov, Vrhaveč, Jablunkov a Frýdek-Místek).


## Plexis – září až listopad 2022

- Fabrika Punk Fest Open Air 2022 (3. 9., MC Fabrika, České Budějovice) již existoval jako event `00346`; ověřeno, že obsahuje Plexis, Exni!To, Klauni a No More Hiroshima. Čas zahájení má rozpor 17:30 vs. 18:00; zachován v eventu.
- Nově zapsány eventy:
  - `00356` – 1. 10., PLEXIS - Havlíčkův Brod 2022, klub OKO, 20:00, 250 Kč; line-up Plexis, Baron a Veselí Bratři, Hakmak, Čich feny, Zrůdný Allen.
  - `00357` – 22. 10., PLEXIS - Teplice 2022, HVJEZDA, 20:00; Plexis, The Peacemakers.
  - `00358` – 27. 10., PLEXIS - Děčín 2022, Le Garage Noir, 22:00, 250 Kč; Plexis, Nízká úroveň, Brajgl.
  - `00359` – 28. 10., PUNKROCK LIVE, Auto Da Fé Kladno, 20:00, 180 Kč; Plexis, Nízká úroveň, Ruined Floor.
  - `00360` – 29. 10., Halloweenské Mozkobraní, Woko klub Jablonec nad Nisou, 18:00, 250 Kč; Lorelai, Heel Turn, Beyond the Styx, Krang, Plexis.
  - `00361` – 5. 11., Plexis / Plesnivý Fazole / Nízká úroveň, Klub Sadov, 20:00.
  - `00362` – 11. 11., Plexis / Biolit / Nízká úroveň, Restaurace U Hošků Vrhaveč, 20:00.
  - `00363` – 18. 11., PLEXIS - Jablunkov 2022, Southock Rock Café, 20:00; archivní detail uvádí Plexis a „a další“, další kapely nejsou domýšleny.
  - `00364` – 19. 11., Plexis + Proti Směru, Zkušebna Art Club Frýdek-Místek, 20:00, 200 Kč.
- Nové event-only profily: Baron a Veselí Bratři `01065`, Zrůdný Allen `01066`, Brajgl `01067`, Ruined Floor `01068`, Lorelai `01069`, Heel Turn `01070`, Beyond the Styx `01071`, Biolit `01072`.
- Nová místa: Le Garage Noir `00225`, Auto Da Fé `00226`, Woko klub `00227`, Klub Sadov `00228`, Restaurace U Hošků `00229`, Southock Rock Café `00230`. Ostatní místa již existovala.
- Všechny nové koncertní účasti zůstávají announced; nebyl doplněn žádný nepodložený post-event status.
- Čítače: band 1072, venue 230, event 364, tour 5. Produkční import neproveden.


## Plexis – Tři sestry 37 let Open Air 2022 (20.–21. 5. 2022)

- Zapsán event `00365`: Tři sestry 37 let - Open Air 2022, fotbalové hřiště u Erpetu `00231`, Erpet Smíchov, Praha, 20.–21. 5. 2022.
- Oficiální archiv pořadatele a Ticketstream uvádějí Plexis v programu. Konkrétní den ani čas setu Plexis není doložen; účast zůstává announced.
- Line-up zahrnuje Tři sestry `00419`, E!E `00074`, SPS `00024`, Doctor P.P. `00592`, The Varukers `00679`, Plexis `00408`, MZH `00644`, Apple Juice `00067`, Pirates Of The Pubs `00643`, Iné Kafe `00522`, Ešus `00793` a Zputnik `00128`.
- Oficiální pořadatel 21. 5. oznámil zdravotní indispozici frontmana Pirates Of The Pubs a jejich náhradu Zputnikem; Pirates jsou v eventu `not_performed` pro 21. 5., Zputnik `announced`. Ešus zahájil sobotní program v 13:10.
- Místo `00231` bylo ověřeno jako fotbalové hřiště u Erpetu / fotbalové hřiště SK Smíchov, Strakonická 510/6; GPS 50.0643164, 14.4109658.
- Přidán source `source_plexis_concert_branch_2022_part13.json`. Čítače: band 1072, venue 231, event 365. Produkční import neproveden.


## Doplnění Basinfirefest 2022 – zrušená vystoupení

- Ověřen samostatný historický přehled Basinfirefestu: vedle line-upu 2021+2022 uvádí 15 zrušených vystoupení.
- Do eventu `00353` doplněno 14 zrušených kapel jako `not_performed`: P.O.D. `01073`, Steel Panther `01074`, Haken `01075`, Unleash the Archers `01076`, Riverside `01077`, Pipes and Pints `00744`, Krucipüsk `00912`, Walda Gang `00940`, Doga `00876`, Kurtizány z 25. Avenue `01078`, Steel Engraved `01079`, Bohemian Metal Rhapsody `00960`, N.V.Ú. `00127`, Frozen Poppyhead `01080`.
- Ferat `01018` je rozporuplný: historie jej řadí mezi zrušené, oficiální jednodenní program z 25. 5. 2022 jej uvádí ve čtvrtečním programu. Stav ponechán `announced`, rozpor zaznamenán.
- Plexis zůstává `announced`: historický line-up jej uvádí, oficiální denní rozpis nikoli. Není nalezen nezávislý doklad skutečného vystoupení.
- Přidáno 8 event-only profilů `01073–01080` a source `source-basinfirefest-2022-cancelled-lineup`. Čítač kapel zvýšen na 1080. Produkční import neproveden.


## Třetí hrana – Nízká úroveň (2022)

- Z profilu Nízké úrovně `00080` byly dohledány čtyři další akce mimo již propojené koncerty s Plexis:
  - `00366` – Punk Loves The Holiday 2022 (vol. XV), letní scéna pod Chebským mostem, Karlovy Vary, 20. 8. 2022, 16:30, 150 Kč; Vision Days, Plesnivý Fazole, Nízká úroveň, Vypitý Lahváče, Zaseklý stroje.
  - `00367` – Kozy Fest 2022 (vol. 12), fotbalové hřiště Kozárovice, 6. 8. 2022, zdarma; Totální nasazení, SPS, Deliwery, Nízká úroveň, Brouci na zádech.
  - `00368` – Cidre punk fest 2022, Moštárna Újezd u Chanovic, 16. 7. 2022, 15:00; Volant, Aqva Silentia, Nízká úroveň, Problems!, Ty Zmrde!, Piknik.
  - `00369` – River Fest 2022 (vol. 9), Tábořiště u Karla, Český Šternberk, 8. 7. 2022, 17:00; Merlin, Bastard, Vintage Wine, Nízká úroveň, OnlyToo.
- Nové event-only profily: Vypitý Lahváče `01081`, Deliwery `01082`, Brouci na zádech `01083`, Problems! `01084`, Ty Zmrde! `01085`, Piknik `01086`, Merlin `01087`, Vintage Wine `01088`, OnlyToo `01089`.
- Nová místa: Letní scéna pod Chebským mostem `00232`, fotbalové hřiště Kozárovice `00233`, Moštárna Újezd u Chanovic `00234`, Tábořiště u Karla `00235`.
- Bastard `00856` byl doplněn z event-only na profil české kapely z Havířova (vznik 1993, heavy metal/hard rock) podle Darkzin; ID zachováno.
- Čítače: band 1089, venue 235, event 369. Produkční import neproveden.


## Plexis – třetí hrana přes SPS: Brno 29. 10. 2022

- Z individuálního koncertního archivu SPS a detailu akce byla ověřena zastávka `00370` – SPS – 30 let jsme v hajzlu tour, Melodka Brno, 29. 10. 2022.
- Line-up a časy: Tragedis 20:00–21:00, SPS 21:20–22:20, Nežfaleš 22:40–23:40, Supertesla 23:55–00:50. Vstupné 300 Kč předprodej / 350 Kč na místě.
- Použito existující venue Melodka `00127`; nebyl založen duplicitní záznam místa.
- Přidán source `source_plexis_concert_branch_2022_part15.json`; čítač event zvýšen na 370. Účasti zůstávají announced, produkční import neproveden.
- Další dohledávání v rámci SPS větve: zbývá projít další archivní koncerty SPS 2022, především detailní programy a případné další prioritní společné kapely.


## SPS – „30 let jsme v hajzlu“ tour 2022 (2. 12. 2026)

- Zapsáno celé turné jako `00006` se 14 samostatnými zastávkami: `00371` Liberec (7. 10.), `00372` Ostrava (8. 10.), `00373` Plzeň (14. 10.), `00374` Praha (21. 10.), `00375` Aš (22. 10.), `00376` Bratislava (28. 10.), `00370` Brno (29. 10.), `00377` Litoměřice (18. 11.), `00378` České Budějovice (19. 11.), `00379` Klatovy (25. 11.), `00380` Jindřichův Hradec (26. 11.), `00381` Pec pod Sněžkou (3. 12.), `00382` Karlovy Vary (9. 12.) a `00383` Teplice (16. 12.).
- Oficiální web SPS zveřejnil všech 14 plánovaných termínů v říjnovém a listopadovo-prosincovém rozpisu a 15. 12. 2022 potvrdil, že kapela odehrála 14 koncertů. Archiv koncertů SPS uvádí stejné zastávky jako proběhlé; všechny eventy jsou proto `occurred` a SPS má `confirmed_performed`.
- U plzeňské zastávky `00373` je potvrzen také S.N.A.D. `00032`. Zpětná reportáž potvrzuje koncert 14. 10. 2022 v Bílej Medvěd. Darkzin listing uvádí Klub Watt; rozpor je zaznamenán, použito místo potvrzené oficiálním rozpisem a reportáží.
- U teplické zastávky `00383` je zachována změna termínu: oficiální oznámení z 31. 10. uvádělo 10. 12., archiv proběhlých akcí eviduje skutečný termín 16. 12. 2022. Založen je pouze jeden event.
- Nová místa `00236–00241`: Bílej Medvěd, Rock Café, Cihellna, Baronka, KlonDike music club a KNAK. U nových míst nebyly bez spolehlivého zdroje doplňovány adresy ani GPS.
- Přidán source `source_sps_30-let-jsme-v-hajzlu-tour-2022.json`; rozšířen profil SPS `00024`; event `00370` doplněn o `tour_id: 00006`; aktualizovány `_tour.json`, `_index_event_2022.json`, `_index_venue.json` a `_counters.json`.
- Čítače: band 1089, venue 241, event 383, tour 6. Produkční import neproveden.
- Další krok: pokračovat samostatnou koncertní větví SPS; prověřit Ska Punk Night 2022 (2.–3. 9., Pivnice Kufr, Vrchlabí) a další koncertní vazby, neopakovat již zapsané zastávky turné.
