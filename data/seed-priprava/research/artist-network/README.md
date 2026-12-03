# Výzkumná větev: S.P.S. – Jsme v hajzlu Tour 2022

## Aktuální stav
- Stav větve: `active`
- Kořen: S.P.S. (`band/000001`)
- Limit: nejvýše 3 hrany od kořene
- Produkční import: neproveden
- Celkový stav: 10 kapel, 21 míst, 26 koncertů/festivalů, 1 turné
- ID čítače: band 10, venue 21, event 26, tour 1
- Všechny nové entity jsou uloženy v `data/seed-priprava/`; nic nebylo importováno do produkce.

## Hrana 0 – kořenová kapela
S.P.S. (`band/000001`) – doplněn profil, historie, personální vývoj a rozšířená diskografie. Rozpory v datování starších titulů `Odplata` (1989/1990) a `Jsme v hajzlu` (1991/1992) jsou zachovány jako rozpory; přednost má oficiální chronologie. Do profilu je doplněn také koncert S.P.S. + Driák + VHS dne 5. 2. 2022 v Peci pod Sněžkou.

## Hrana 1 – Jsme v hajzlu Tour 2022
Turné `000001` obsahuje 14 zastávek a všechny jsou propojené s odpovídajícím místem a kapelou S.P.S.

| ID | Datum | Město | Venue | Line-up z ověřených zdrojů |
|---|---|---|---|---|
| 000001 | 7. 10. 2022 | Liberec | Bunkr | S.P.S. |
| 000002 | 8. 10. 2022 | Ostrava | Barrák Music Club | S.P.S. + host (jméno nezjištěno) |
| 000003 | 14. 10. 2022 | Plzeň | Bílej Medvěd | S.N.A.D., S.P.S. |
| 000004 | 21. 10. 2022 | Praha | Rock Café | S.P.S. |
| 000005 | 22. 10. 2022 | Aš | Cihellna | S.P.S., Eternal Fire |
| 000006 | 28. 10. 2022 | Bratislava | Randal Club | S.P.S. |
| 000007 | 29. 10. 2022 | Brno | Melodka | Tragedis, S.P.S., Nežfaleš, Supertesla |
| 000008 | 18. 11. 2022 | Litoměřice | Baronka | S.P.S. |
| 000009 | 19. 11. 2022 | České Budějovice | MC Fabrika | S.P.S., Zaseklý stroje |
| 000010 | 25. 11. 2022 | Klatovy | Falcon Club | No More Hiroshima, S.P.S. |
| 000011 | 26. 11. 2022 | Jindřichův Hradec | Lucky Pery Club | S.P.S., No More Hiroshima |
| 000012 | 3. 12. 2022 | Pec pod Sněžkou | Klub Klondike | Driák, S.P.S., VHS |
| 000013 | 9. 12. 2022 | Karlovy Vary | Slash Bar | S.P.S. |
| 000014 | 10. 12. 2022 | Teplice | KNAK | S.P.S. (čas neověřen) |

Oficiální archiv S.P.S. potvrzuje 14 zastávek. U Liberec, Praha, Bratislava, Litoměřice, Karlovy Vary a Teplice dostupné zdroje uvádějí pouze S.P.S.; úplnost těchto line-upů není potvrzena. U Ostravy oficiální historie Barráku uvádí hosta bez jména.

### Teplice – nevyřešený rozpor
- Oficiální seznam S.P.S. zveřejněný 31. 10. 2022 uvádí 10. 12. 2022.
- Archivní detail KNAK byl vytvořen 1. 9. 2022 a uvádí 16. 12. 2022, čas 20:00 a pouze S.P.S.
- Event zůstává jediný, vedený podle pozdějšího oficiálního seznamu na 10. 12. 2022. Čas 20:00 není přenesen na toto datum a druhý event se nezakládá, dokud nebude ověřeno, zda šlo o přesun nebo chybu v jednom zdroji.

## Hrana 2 – kapely z line-upů turné
Založené profily:
- S.N.A.D. (`000002`)
- No More Hiroshima (`000003`)
- Eternal Fire (`000004`)
- Tragedis (`000005`)
- Nežfaleš (`000006`)
- Supertesla (`000007`)
- Driák (`000008`)
- VHS (`000009`)
- Zaseklý stroje (`000010`)

Profily byly průběžně doplněny o dostupné údaje a zdrojové odkazy. Neověřené roky vzniku, sestavy a diskografické položky se nedoplňují odhadem.

## Hrana 3 – nově dohledané koncerty a festivaly

| ID | Datum | Město / místo | Kapely / program | Větev |
|---|---|---|---|---|
| 000015 | 3. 11. 2022 | Praha – Rock Café | Houba, Baby Secondhand, Nežfaleš, The Fialky, Tragedis, Supertesla, Paragraf 219 | Nežfaleš |
| 000016 | 28. 12. 2022 | Plzeň – Divadlo pod lampou | Budulínek, No More Hiroshima, Stav beztíže | No More Hiroshima |
| 000017 | 20. 10. 2023 | Plzeň – Bílej Medvěd | S.P.S., Zaseklý stroje | Zaseklý stroje |
| 000018 | 25. 1. 2014 | Klatovy – Music club U Košile | Bijolit, Driák, NHT, Normals?!, S.V.Z., The Jokers | Driák |
| 000019 | 28. 2. 2015 | Rokycany – U Pardála | Dracu Juicy, Driák, Cheers!, Provokace bez legrace, Sex Deviants | Driák |
| 000020 | 19. 12. 2015 | Rokycany – U Pardála | Budulínek, Curlies, Provokace bez legrace, Topičův Křivák, Tragedis | Tragedis |
| 000021 | 11. 11. 2022 | Kladno – Auto Da Fé | Supertesla, Tragedis, Nežfaleš | Supertesla / Tragedis / Nežfaleš |
| 000022 | 12. 11. 2022 | Olomouc – 15 minut music club | Supertesla, Tragedis, Nežfaleš | Supertesla / Tragedis / Nežfaleš |
| 000023 | 5. 11. 2022 | Ústí nad Labem – Restaurace Na Kopečku | Supertesla, Nežfaleš, Tragedis, Brajgl, Tryskáči, Zkrat | Supertesla / Nežfaleš / Tragedis |
| 000024 | 23. 9. 2022 | Jihlava – D club | PuNk'S Not Dead Fest 28: Pozor Mamut, Supertesla, Nežfaleš, Rozpor, VPV | Supertesla / Nežfaleš |
| 000025 | 30. 10. 2015 | Rokycany – U Pardála | Indiánská rezervace, S.N.A.D., Bezstarost | S.N.A.D. |
| 000026 | 5. 2. 2022 | Pec pod Sněžkou – Klub Klondike | S.P.S., Driák, VHS | Driák / VHS |

Poznámky:
- U eventu 000024 Tragedis původně odpadl a byl nahrazen VPV; zapsán je skutečně odehraný program a časový rozpis.
- U eventu 000015 jsou jména kapel doložena, ale profily kapel bez přímé vazby na kořen (čtvrtá hrana) se v této větvi nezakládají; jejich `band_id` zůstává `null`.
- Stejné pravidlo platí pro další jména v line-upech eventů 000016 a 000018–000026: jména a vystoupení jsou zachována, ale kapely mimo limit tří hran se nerekurzují.
- Koncert No More Hiroshima 20. 5. 2023 v Horažďovicích je uveden v jeho koncertním archivu, ale samostatný event zatím nebyl vytvořen; čeká na další ověření venue a programu.

## Venue – celkem 21 míst
Původních 14 míst:
Bunkr, Barrák Music Club, Bílej Medvěd, Rock Café, Cihellna, Randal Club, Melodka, Baronka, MC Fabrika, Falcon Club, Klub Klondike, Slash Bar, KNAK a Lucky Pery Club.

Nově doplněná místa:
- Divadlo pod lampou – Havířská 11, Plzeň.
- Music club U Košile – Plzeňská 39, Klatovy; některé katalogy uvádějí zkráceně Klatovy 39.
- U Pardála – U Spilky 90, Rokycany.
- Auto Da Fé – Ocelárenská 1793, Kladno.
- 15 minut music club – Komenského 914/31, Olomouc.
- Restaurace Na Kopečku – Kočkovská 2579, Ústí nad Labem.
- D club Jihlava – Žižkova 15, Jihlava.

Adresy nových míst jsou doloženy archivními záznamy koncertů; kontakty, weby a GPS se ponechávají `null`, pokud nebyly ověřeny.

## Otevřené rozpory a neúplnosti
1. Line-upy šesti zastávek turné, kde dostupné zdroje uvádějí pouze S.P.S.: Liberec, Praha, Bratislava, Litoměřice, Karlovy Vary a Teplice.
2. Ostrava: jméno hostující kapely není uvedeno v oficiální historii Barráku.
3. Teplice: 10. 12. vs. 16. 12. 2022; pravděpodobná změna termínu, ale bez nezávislého potvrzení.
4. Melodka: současná adresa Pisárecká 525/7a, historická Kounicova 20/22; detail akce S.P.S. z 29. 10. 2022 uvádí Pisáreckou 270/9.
5. Bunkr: současná adresa Tržní náměstí 1385/8 se liší od adresy v detailu koncertu z roku 2022.
6. Bílej Medvěd: katalog uvádí Prokopovu 336, další městský záznam prostoru podobného názvu Prokopovu 30.
7. Music club U Košile: adresní zápis Plzeňská 39 vs. Klatovy 39.
8. GPS souřadnice zůstávají u většiny míst nevyplněné.
9. Koncertní historie Eternal Fire a úplnější historie S.N.A.D., VHS a dalších kapel z hrany 2 čeká na další průchod.

## Další konkrétní kroky
1. Dohledat další koncertní historii Eternal Fire, S.N.A.D., VHS a dalších kapel z hrany 2, stále v limitu 3 hran.
2. U šesti neúplných line-upů turné dohledat plakáty, dobové reportáže a pořadatelské archivy.
3. Ověřit teplické datum a historické adresy Melodky, Bunkru a Bílej Medvěd.
4. Doplňovat profily a zdroje průběžně; nové eventy propojit s existujícími band/venue ID a zapsat indexy a čítače.
5. Produkční import neprovádět.

## Zdroje
- Oficiální historie a novinky S.P.S.: https://sps.litvinoff.cz/_kapela.html a https://sps.litvinoff.cz/_novinky.html
- Nežfaleš – oficiální koncertní archiv: https://www.nezfales.cz/odehrane-koncerty/
- No More Hiroshima – regionální koncertní archiv: https://plzenskahudba.cz/kapely.php?detail=8910
- Driák – regionální koncertní archiv: https://plzenskahudba.cz/kapely.php?detail=4317
- Tragedis – regionální koncertní archiv: https://plzenskahudba.cz/kapely.php?detail=6075
- S.N.A.D. – report z U Pardála: https://www.plzenskekapely.cz/report-indianska-rezervace-s-n-a-d-a-bezstarost-v-rokycanech
- Supertesla – archiv koncertů: https://www.darkzin.cz/shlednute-kapely/supertesla/
- VHS – archiv odehraných koncertů: https://festivaly.eu/interpreti/vhs/2123/uskutecnene-akce
- Další eventové a venue zdroje jsou zapsané v příslušných souborech `json/source/`.

## Struktura a kontrola
- Band profily: `json/band/`
- Venue profily: `json/venue/`
- Event profily: `json/event/`
- Turné: `json/index/indext.json`
- Indexy: `json/index/`
- Zdroje: `json/source/`
- Čítače: `counters.json`
- Stav: `status.json`
- Kontrolní součty počtů souborů odpovídají čítačům: 10 band, 21 venue, 26 event, 1 tour.
- Indexy: 2014 (1), 2015 (3), 2022 CZ (20), 2022 SK (1), 2023 CZ (1), venue CZ (20), venue SK (1).
- Produkční import: `false`.
