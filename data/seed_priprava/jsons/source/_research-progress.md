# K&F – aktuální stav rekurzivního výzkumu

> **Jediný autoritativní checkpoint.** Při každém pokračování výzkumu nejprve načti tento soubor. Ostatní výzkumné dokumenty jsou podpůrný archiv, nikoli aktuální stav.

## Základní údaje

- **Aktualizováno:** 2. 12. 2026
- **Dokončená pracovní jednotka:** PUNKROCK ON THE ROAD – TOUR 2026 – první rozšíření hran do dalších akcí
- **Klíč turné:** `tour-punkrock-on-the-road-2026`
- **ID turné:** `00001`
- **Stav:** původní turné zůstává ověřeno; doplněna navazující síť pěti zastávek DERATIZAČNÍ ZOO TOUR 2026 a samostatná akce MACHI 50
- **Rozsah:** 11 samostatných zastávek od 14. 2. do 17. 4. 2026
- **Hlavní kapely:** The Fialky, Totální nasazení, Nežfaleš
- **Další doložení účinkující:** Deratizéři, Dilemma In Cinema, Beautiful Bastards; Peshata pouze na plzeňské zastávce
- **Produkční import:** zakázán; produkční data nebyla měněna

## Zapsaná data

### Turné a zastávky

- Soubor turné: `data/seed_priprava/jsons/_tour.json`
- Turné má ID `00001` a obsahuje chronologicky seřazené event ID `00002` až `00012`.
- Každý z 11 event profilů má jako první pole `tour_id: "00001"`; původní Brněnecfest `00001` má `tour_id: null`.
- Audit všech 11 nových event profilů potvrdil shodu ID, `tour_id`, `venue_id` a všech ID účinkujících.
- Typové indexy kapel, míst a akcí byly zkontrolovány: 8 / 12 / 12 jedinečných ID, bez duplicit.
- Každá zastávka je samostatný event; místo, sestava, pořadí a časy jsou pouze v event profilu.

| ID eventu | Datum | Město | Venue ID |
|---|---|---|---|
| 00002 | 2026-02-14 | Plzeň | 00002 |
| 00003 | 2026-02-27 | Volyně | 00003 |
| 00004 | 2026-03-13 | Teplice | 00004 |
| 00005 | 2026-03-14 | Bratislava | 00005 |
| 00006 | 2026-03-20 | České Budějovice | 00006 |
| 00007 | 2026-03-21 | Praha | 00007 |
| 00008 | 2026-03-27 | Zlín | 00008 |
| 00009 | 2026-03-28 | Brno | 00009 |
| 00010 | 2026-04-10 | Pardubice | 00010 |
| 00011 | 2026-04-11 | Liberec | 00011 |
| 00012 | 2026-04-17 | Karlovy Vary | 00012 |

### Nové profily kapel

- `band_00002` The Fialky
- `band_00003` Totální nasazení
- `band_00004` Nežfaleš
- `band_00005` Deratizéři
- `band_00006` Dilemma In Cinema
- `band_00007` Beautiful Bastards
- `band_00008` Peshata

Všechny profily kapel `00002–00008` byly následně doplněny do úplné struktury: stabilní `key`, `identity_id`, aliasy, město a země, rok vzniku, žánry a klasifikace, oficiální a další ověřené URL, logo (null, pokud nebylo ověřeno), historie, první koncert, informace o současných a bývalých členech pouze v `description.text`, úplná ověřená diskografie, kontakty a zdroje. Neznámé údaje zůstávají null nebo prázdné.

### Nová místa

- `venue_00002` Hala Depo 2015, Plzeň
- `venue_00003` Sál Na Nové, Volyně
- `venue_00004` Dům kultury Teplice
- `venue_00005` Majestic Music Club, Bratislava
- `venue_00006` KD Vltava, České Budějovice
- `venue_00007` MeetFactory, Praha
- `venue_00008` Masters of Rock Café, Zlín
- `venue_00009` První Patro, Brno
- `venue_00010` ABC klub, Pardubice
- `venue_00011` Dům kultury Liberec
- `venue_00012` Lidový Dům Stará Role, Karlovy Vary

### Zdroje

Nové samostatné source profily:
- `jsons/source/source_ba.json` – 11 detailních stránek zastávek na Bandzone
- `jsons/source/source_th.json` – oficiální oznámení a koncertní archiv The Fialky
- `jsons/source/source_ne.json` – oficiální zpráva Nežfaleš po turné
- `jsons/source/source_to.json` – oficiální novinky Totálního nasazení
- `jsons/source/source_sm.json` – skupina předprodejů SMS Ticket
- `jsons/source/source_band_profiles.json` – 23 samostatných důkazních záznamů k úplným profilům sedmi kapel

Každý nový event, band a venue má vlastní `sources[]` s URL a vysvětlením, co zdroj dokládá. Zdrojové profily mají vazby v poli `links[]`.

## Aktuální katalog a čítače

Po dokončení této jednotky:

- Kapely: 8 profilů, poslední ID `00008`
- Místa: 18 profilů, poslední ID `00018`
- Akce 2026: 18 profilů, poslední ID `00018`
- Turné: 2 položky, poslední ID `00002`

Autoritativní čítače v `jsons/_counters.json`:
```json
{
  "band": 8,
  "venue": 18,
  "tour": 2,
  "event": 18
}
```

Používají se pouze oddělené typové indexy:
- `jsons/_index_band.json`
- `jsons/_index_venue.json`
- `jsons/_index_event_YYYY.json`

**Společný `_index.json` se nevytváří ani nepoužívá.** Turné nemá samostatný typový index; všechna turné jsou v jediném `jsons/_tour.json`. Zdroje jsou v samostatných profilech a jejich důkazní vazby jsou v `sources[]` entit.

## Otevřené body po této jednotce

- U části venue je GPS ponecháno jako `null`; doplnit pouze po ověření konkrétního prostoru.
- U The Fialky existuje rozpor v oficiálních podkladech ohledně příchodu Toma (říjen 2001 vs. říjen 2002); obě varianty jsou zachovány.
- U Deratizérů Bandzone uvádí současná jména členů bez nástrojů; historická sestava z oficiálního archivu je oddělena a není vydávána za aktuální.
- Při budoucí změně turné znovu ověřit obousměrnou integritu `_tour.json` ↔ `event.tour_id` ↔ event index.
- Názvy a sestavy zastávek jsou doloženy jednotlivými stránkami Bandzone; hlavní trojice kapel je potvrzena oficiálními stránkami The Fialky, Totálního nasazení, Nežfaleš a SMS Ticket.

## Další konkrétní krok

Další konkrétní krok: z větve MACHI 50 → Nežfaleš → Upside Down!cz Fest no.2 (17. 10. 2026, Litomyšl, Music club Kotelna) ověřit kompletní line-up a profily všech českých/slovenských kapel; festival uvádí Znouzectnost, Vision Days, Proti Směru, Tragedis, V.V.Ú., Nežfaleš, Existence nové doby, Sex Deviants a I.Z.S. Poté navázat na doložené listopadové koncerty Nežfaleš s Houbou. Zdroje pro otevřenou rešerši: https://www.nezfales.cz/shows/upside-down-fest-2026/ a https://hajenka-budislav.litomysl.cz/kalendar_akci/2026_10_17_upside_down_cz_fest_no_2. Festivalový event zatím nebyl založen, protože je nutné nejprve ověřit a propojit celý line-up. DERATIZAČNÍ ZOO TOUR 2026 je zpracováno jako pět doložených zastávek; z těchto eventů se dále nepokračuje nad třetí hranou. Každá nově nalezená prioritní kapela případně dostane samostatnou výchozí větev s limitem tří hran.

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

## Další konkrétní krok
Pokračovat úplným auditem diskografií a profilů devíti nových prioritních kapel. Poté založit samostatné koncertní výzkumné větve podle limitu tří hran. Následně navázat na doložené koncerty Nežfaleš s Houbou: 3. 10. 2026 Liberec – Bunkr; 6. 11. 2026 Znojmo – Gogo; 7. 11. 2026 Praha – Rock Café. Před zápisem ověřit duplicity v indexech.


## Rekurzivní pokračování – audit diskografií a dvě nové koncertní větve (2. 12. 2026)

### Dokončený audit devíti kapel z Upside Down!cz Fest
- Znouzectnost: doplněny CD reedice Odrhovaček (1997) a Obludného Neználka (1999), živé demo Happy X-mas, kompilace Znouzectnost uvádí své hosty; předchůdčí demo Zastávka Mileč (1984) bylo vyňato z diskografie ZNC, protože předchází vzniku Znouzectnosti.
- Upside Down!cz: doplněno digitální re-vydání To je můj punk! (2022), původní CD z roku 2015 zachováno.
- Vision Days: opraven rok vydání Na háku na 2006 podle oficiálního seznamu CD; doplněna video vydání Brněnecfest 5–11 a DVD Živák z Brněnecfestu; upřesněny formáty live CD a split CD.
- Proti Směru: znovu ověřena tři doložená vydání, další katalog zůstává otevřený.
- Tragedis: doplněn vznik 4. 4. 2008 v Lodhéřově, první vystoupení v létě 2008 a doložené samostatné singly 2015–2021; skladby z alba Periferie nebyly duplicitně zapisovány jako singly.
- !V.V.Ú.: doplněno vydání debutu ve formátu CD i LP (2023).
- Existence nové doby: potvrzeno šest alb 2003–2018.
- Sex Deviants: opraven katalog na demo Nečum (1998) a šest studiových alb; odstraněna chybná položka Punkémon (2020) a nesprávná položka Známý interpret (2014), doplněno eponymní album Sex Deviants (2014).
- I.Z.S.: diskografie rozšířena na pět singlů (2025–2026), vznik ponechán jako přelom 2024/2025 bez falešně přesného roku; první koncert 14. 3. 2025 v klubu OKO v Havlíčkově Brodě.
- Přidán samostatný source profil `source_discography_upside_down_bands_2026.json`; profily mají zdroje přímo v `sources[]`. Otevřené katalogové rozpory a neověřené položky zůstávají výslovně označeny.

### Větev I.Z.S. → Punkáči na sněhu fest V.
- I.Z.S. jako výchozí kapela: doložený koncert 14. 3. 2026 v Jihlavě.
- Event ID `00020`: Punkáči na sněhu fest V., 14. 3. 2026, D-Club Jihlava; line-up I.Z.S., Punk Floid, Vision Days, Houba, Driák a P.U.M. Pořadí a časy setů 18:00–23:00 převzaty z detailu Bandzone; otevření 17:00, akce pokračovala do 02:00.
- Venue ID `00020`: D-Club Jihlava, Žižkova 1696/15; odlišen jako samostatný hudební klub uvnitř budovy Dělnického domu.
- Nové profily kapel: 00018 Punk Floid, 00019 Houba, 00020 Driák, 00021 P.U.M. Diskografie a profily doplněny z oficiálních katalogů a profilů kapel.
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

## Další konkrétní krok
Pokračovat v koncertní větvi I.Z.S. podle potvrzeného přehledu roku 2026: 25. 4. Praha – Čírofest; 23. 5. Sobíňov – Underground festival 3; 11. 7. Sopřeč – Čmoudfest; 1. 8. Chválkov – Kravínfest; 22. 8. Lesní punk; 10. 10. Praha – Distrofest II.; 23. 10. Havlíčkův Brod – Zimní underground festival. U každé akce ověřit úplný line-up, místo, pořadí a časy; před zápisem prověřit duplicity. Alternativní otevřené větve: koncertní archivy Punk Floid, Houba, Driák a P.U.M. Nové kapely z právě založených eventů dále nerozvíjet v původních větvích, pokud by to překročilo tři hrany.
