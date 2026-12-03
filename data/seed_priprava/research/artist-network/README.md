# K&F – artist network research archive

Archiv detailní rešerše koncertní sítě. Nejde o produkční data ani o samostatný autoritativní checkpoint. Aktuální stav aktivní větve a další krok jsou vedeny v `data/seed-priprava/status.json` v autoritativním pracovním seedu.

Aktualizováno: 2026-12-03

## Aktivní výzkumná větev

**RozpoR (Bratislava, SK)** – nově aktivní samostatná větev koncertní historie slovenské oi!/hardcore-punkové kapely a navazující sítě českých a slovenských kapel, akcí a míst. Maximální hloubka této větve: 5 hran (na výslovný pokyn uživatele od 3. 12. 2026). Předchozí větev Baby Secondhand zůstává archivována níže.

## Rozsah a pravidla

- Výzkum se vede rekurzivně: kapela → akce → místo a další účinkující → koncertní historie prioritních CZ/SK kapel.
- Zahraniční kapely se evidují jako účinkující na relevantních akcích, jejich vlastní koncertní historie se v této větvi nerozvíjí.
- Plánované, odehrané, zrušené a neověřené akce zůstávají rozlišené.
- Neověřené údaje se nedoplňují odhadem.
- Záznamy se deduplikují podle stabilních klíčů a vazeb; již existující entity se znovu nezakládají.
- Produkční import je zakázán.

## Provedené výzkumné kroky

### Kořenová kapela

- **Baby Secondhand**, ID `000013`, Opava, punk rock/kabaret punk, vznik 2012.
- Profil obsahuje historii sestavy, diskografii (*Střepy*, *V Zrcadlech* a singly), zdroje a koncertní souvislosti.
- Koncertní premiéra uvedená pořadatelem: 14. 2. 2014, Barrák, Ostrava, společně se Zónou A. Záznam rozlišuje pořadatelem označenou „exkluzivní premiéru“ od neprokázaného úplně prvního neveřejného vystoupení.

### Kapely objevené přes line-upy

- `000014` Degradace (CZ)
- `000015` Bulbulators (PL) – pouze účinkující
- `000016` The Adicts (GB) – pouze účinkující
- `000017` Zóna A (SK)
- `000018` S.V.Z. (CZ)
- `000019` The Jokers (CZ)
- `000020` Cheers! (CZ)
- `000021` L.D.G.C. (CZ)
- `000022` Bonnie (CZ)
- `000023` Rambanbám (CZ)
- `000024` The Fialky (CZ)
- `000025` Upside Down!cz (CZ)
- `000026` Houba (CZ)
- `000027` Garage Rattlesnakes (CZ)
- `000028` The Desperate Mind (CZ)

U prioritních českých a slovenských kapel je třeba pokračovat koncertní historií do hloubky 5 hran. Zahraniční kapely se evidují jako účinkující, ale jejich vlastní koncertní historie se nerekurzuje. Zahraniční účinkující se nerekurzují.

### Místa

- `000015` historický Barrák – Havlíčkovo nábřeží, Ostrava; samostatná fyzická lokace, neslučovat se současným Barrákem.
- `000016` Divadlo pod lampou, Plzeň.
- `000017` Klub Art, Opava.
- `000018` MusicBar Drago, Kopřivnice – Smetanova 1121/2, GPS 49.5897574, 18.1413903; adresa ověřena ve Firmy.cz a TicketLIVE, GPS v katalogu Darkzin.

### Zpracované akce Baby Secondhand

| Datum | Akce | Místo | Stav / poznámka |
|---|---|---|---|
| 14. 2. 2014 | Zóna A + Baby Secondhand | Barrák, Ostrava | Pořadatelem označená koncertní premiéra; samotné odehrání není samostatně potvrzeno |
| 12. 4. 2014 | The Adicts + Bulbulators + Degradace + Baby Secondhand | historický Barrák, Ostrava | Oficiální archiv programu; stav odehrání ponechán neověřený |
| 6. 6. 2015 | Baby Secondhand + Upside Down!cz | Jeseník, venue nezjištěno | Výslovně zrušeno |
| 16. 4. 2016 | Baby Secondhand + S.V.Z. + The Jokers | Divadlo pod lampou, Plzeň | Archiv odehraných koncertů |
| 4. 3. 2017 | Baby Secondhand + S.V.Z. + L.D.G.C. | Klub Art, Opava | Program doložen, odehrání nepotvrzeno |
| 22. 4. 2017 | Baby Secondhand + Nežfaleš + The Jokers | Divadlo pod lampou, Plzeň | Archiv odehraných koncertů |
| 28. 10. 2017 | Baby Secondhand + Cheers! + Tragedis | Divadlo pod lampou, Plzeň | Archiv odehraných koncertů |
| 18. 11. 2017 | Baby Secondhand + Cheers! | Klub Art, Opava | Program doložen, odehrání nepotvrzeno |
| 30. 3. 2019 | Baby Secondhand + Nežfaleš | Falcon Club, Klatovy | Archiv odehraných koncertů |
| 6. 12. 2019 | Baby Secondhand + Nežfaleš + The Fialky | Divadlo pod lampou, Plzeň | Archiv odehraných koncertů |
| 29. 10. 2021 | Rock In Brünn Halloween – Baby Secondhand + Garage Rattlesnakes + The Desperate Mind + Supertesla | Melodka, Brno | Zatím pouze předkoncertní pozvánka; účasti announced |
| 3. 11. 2022 | Nežfaleš + special guests: Baby Secondhand + Houba | Rock Café, Praha | Archiv minulých akcí uvádí jako proběhlé |
| 3. 3. 2023 | Baby Secondhand + Degradace + Upside Down!cz | Klub Art, Opava | Archiv minulých akcí a městský kalendář |
| 20. 5. 2023 | Tragedis + Rambanbám + Bonnie | Divadlo pod lampou, Plzeň | Skutečný line-up; Baby Secondhand byli původně ohlášeni, ale kvůli Bartovu zranění nevystoupili a nahradili je Bonnie |

### Ověřené opravy

1. Koncert 12. 4. 2014 v Barráku byl z archivního pořadí programu správně datován na sobotu 12. dubna, nikoli na pátek 11. dubna.
2. Záznam 6. 6. 2015 v Jeseníku je zrušený. Nesmí být označen jako odehraný a nelze domýšlet venue.
3. Dne 20. 5. 2023 Baby Secondhand nevystoupili; skutečnou náhradní kapelou byli Bonnie. Původní oznámený program se zachovává v poznámce a zdrojích.
4. Rock In Brünn Halloween 29. 10. 2021 je zatím jen oznámený. Předkoncertní pozvánka sama neprokazuje konání.
5. Historický Barrák na Havlíčkově nábřeží je odlišné fyzické místo od pozdějšího Barráku na Fügnerově.
6. **13. 9. 2019 – The Fialky + Baby Secondhand:** archiv The Fialky na Bandzone uvádí Kopřivnici, MusicBar Drago a začátek v 19:00. Rozpor Kopřivnice/Nový Jičín je tím vyřešen ve prospěch Kopřivnice; přesnou adresu prostoru je ještě nutné ověřit.
7. **27. 6. 2019 – Za Koule Punk Fest:** archivy The Fialky, Houby a S.P.S. shodně uvádějí Modrou Vopici v Praze a line-up The Fialky, S.P.S., Punk Floid, Houba, Volant, Baby Secondhand a Nevhodné loutky. Bandzone vede akci v archivech minulých koncertů těchto kapel; samostatný post-event report zatím dohledán nebyl.
8. **23.–25. 7. 2021 – Bez Šance Fest VII:** Bandzone archiv The Fialky a Bez Šance uvádí festival od 23. 7. 17:00 do 25. 7. 2:00. Festivaly.eu uvádí Baby Secondhand v line-upu, ale Bandzone výpis jiného účinkujícího obsahuje jen část programu a neuvádí Baby Secondhand výslovně; účast proto zůstává k ověření. Line-upy zdrojů se liší rozsahem.
9. **6. 8. 2021 – Keltská Noc:** Bandzone archiv The Fialky a dalších účinkujících zachycuje festivalový záznam začínající v pátek 6. 8. ve 14:00 a zahrnuje Baby Secondhand. Oficiální regionální přehled potvrzuje termín 5.–7. 8. a areál s GPS 50.7692831, 15.4276989. Čas 14:00 je začátek festivalového záznamu, nikoli potvrzený čas setu Baby Secondhand.

## Otevřené úkoly – přímá větev Baby Secondhand

1. **26. 11. 2021:** Baby Secondhand + Garage Rattlesnakes, Divadlo pod lampou. Festivaly.eu zobrazuje zvláštní status „Aufgelöst“; zjistit význam a ověřit konání.
3. **23.–25. 7. 2021:** Bez Šance Fest VII, Hospůdka U Pavla, Žděřina, Police nad Metují. Festivalové datum a místo jsou potvrzeny; Festivaly.eu uvádí Baby Secondhand, ale zdroje se liší v rozsahu line-upu. Ověřit jejich účast a sjednotit kompletní program.
4. **5.–7. 8. 2021:** Keltská Noc, Harrachov. Baby Secondhand jsou potvrzeni v line-upu a festivalový záznam účinkujících ukazuje pátek 6. 8. jako začátek záznamu; přesný čas setu Baby Secondhand zůstává neznámý. Doplnit úplný program. V této výzkumné větvi nezakládat profil Horkýže Slíže.
5. **29. 10. 2021:** Rock In Brünn Halloween. Dohledat post-event potvrzení.
6. **13. 9. 2019:** město Kopřivnice, čas 19:00 a vstupné 200 Kč jsou ověřeny; venue je zapsáno jako ID `000018` a event jako ID `000029`, propojen s profily The Fialky a Baby Secondhand. Zdroj: archiv odehraných koncertů The Fialky.
7. **27. 6. 2019:** Za Koule Punk Fest, Modrá Vopice, Praha. Line-up šesti kapel je potvrzen shodou archivů The Fialky, Houby a S.P.S.; dohledat samostatný post-event report a založit event až po doplnění profilů chybějících účinkujících a venue.
8. **7. 12. 2019:** Kids and Heroes Punkrock X-Mas, Storm Club Praha. Ověřit, zda Baby Secondhand skutečně vystoupili.
9. **28. 10. 2023:** Blackout Vol. 3, KC Jitka, Jindřichův Hradec. Ověřit úplný line-up a účast Baby Secondhand.
10. **21. 6. 2024:** SOS Fest IX, areál WooX/Moravolen, Jeseník. Ověřit celý program a přesné festivalové místo.
10. Dokončit deduplikovaný průchod všech 56 koncertních záznamů Baby Secondhand na Bandzone proti Festivaly.eu, Plzeňské hudbě a archivům pořadatelů.

## Následná rekurze – hrana 3

Po dokončení přímých koncertů Baby Secondhand rozvíjet koncertní historii nových prioritních CZ/SK kapel objevených na hraně 2: S.V.Z., The Jokers, Cheers!, L.D.G.C., Bonnie, Rambanbám, The Fialky, Upside Down!cz, Houba, Garage Rattlesnakes a The Desperate Mind. U sdílených kapel, míst a eventů používat již existující stabilní klíče a ID.

## Technický stav pracovního seedu

- Aktuální katalogové záznamy a indexy jsou v `data/seed-priprava/json/`.
- Centrální stav je v `data/seed-priprava/status.json`; čítače v `data/seed-priprava/counters.json`.
- Aktuální kontrolovaný stav: 28 kapel, 19 míst, 29 akcí, 1 turné; další ID podle čítačů jsou band `000029`, venue `000020`, event `000030`, tour `000002`.
- Turné se indexují pouze v `json/index/indext.json`; samostatný `json/tour/_tour.json` se nepoužívá.
- Tento archiv není katalogovým indexem, není zdrojovým důkazním záznamem a nevyvolává žádný produkční import.

## Pravidlo pro kapely z plakátu, které nakonec nevystoupily

Původní plakátový line-up se zachovává. Pokud některá uvedená kapela nakonec nevystoupila, popis příslušné události musí obsahovat odkaz na její profil, doložený důvod neúčasti a odkaz na profil náhradní kapely, pokud skutečně nastoupila. Pokud důvod nebo náhrada nejsou ověřené, výslovně se označí jako nezjištěné; nesmějí se domýšlet. Oznámená účast původní kapely se nesmí zaměnit za potvrzené odehrání. Metodika je závazně doplněna také v `install/seed_research/README.md`.


### Rozšíření větve na 5 hran – 3. 12. 2026

Na pokyn uživatele byla aktivní větev rozšířena z 3 na **5 hran**. Výchozí kapelou zůstává Baby Secondhand; u každé nově zařazené české/slovenské prioritní kapely se její vlastní koncertní historie počítá samostatně od jejího profilu.

#### Nové profily kapel

- `000029` **Bez Šance** – Police nad Metují, punk rock, vznik 2014.
- `000030` **Blank Out** – Kolín, punk rock, vznik 2011.
- `000031` **Švindl** – Litoměřice, melodický punk rock, od 2008.
- `000032` **Aldo Raine** – Praha, indie punk. Ověřeno jako pražská kapela podle programu Cross Clubu; neslučovat se stejnojmenným německým projektem.

#### Nově zapsaná akce

- **12. 6. 2021 – Křest alba RA-DOST a 7 let Bez Šance**, Hospůdka U Pavla, Žděřina, Police nad Metují; event ID `000030`.
- Začátek 18:00, vstupné 220 Kč.
- Line-up: Houba, Baby Secondhand, Blank Out, Švindl a Aldo Raine.
- Archivy Houby, Bez Šance a Švindlu se shodují na line-upu, datu, místě a čase. Oficiální historie Bez Šance potvrzuje, že křest proběhl a šlo o první koncert kapely v roce 2021. Přesné časy jednotlivých setů nejsou doloženy.

#### Další postup

Dokončit přímé koncertní kandidáty Baby Secondhand z let 2019–2024 a poté rozvíjet koncertní archivy nových prioritních kapel do 5 hran. Nové kapely, akce a místa se zapisují jen při doložené vazbě; zahraniční účinkující se nerekurzují.


### Rekurze přes Bez Šance – zastávka turné v Brně

Po rozšíření na 5 hran byla otevřena samostatná hlubší větev přes kapelu Bez Šance.

- `000033` **Tom77** – folk-punkový sólový projekt Tomáše Hřebíka; album *Přišel čas* (2012). Při nahrávání alba spolupracovali členové Houby.
- `000034` **Beach Bum** – brněnsko-znojemská kapela založená v roce 2020, punk rock/alternativní rock; alba *T-Rex Goes on Holiday* (2022) a *Utopia* (2025).
- `000020` **Bajkazyl Brno** – Dornych 2a, GPS 49.1910384, 16.6142138. Klub ukončil provoz 1. 6. 2022.
- **11. 3. 2022 – Tak na co čekáš? Tour 2022 – Brno**, event ID `000031`, Bajkazyl. Archiv Švindl uvádí Bez Šance, Blank Out, Tom77 a Beach Bum; protože jde o archiv na profilu Švindl, je Švindl pátým účinkujícím. Oficiální historie Bez Šance potvrzuje společné turné s Blank Out a Švindl.

Další ověřené zastávky turné čekají na zápis: 18. 3. Litoměřice (Baronka), 19. 3. Mělník (Stará mydlárna), 26. 3. Náchod (Basswood Republic) a 1. 4. Havlíčkův Brod (Klub Oko). Mimo hlavní trasu se prověřuje PUNK ROCK SHOW v Kolíně 25. 3. 2022.

### Aktuální počty po rozšíření

- Kapely: 34
- Místa: 20
- Události: 31
- Turné: 1
- Zdrojové záznamy: 100
- Další ID: band `000035`, venue `000021`, event `000032`, tour `000002`.


### Rekurze přes turné Tak na co čekáš? – Litoměřice

- **Bratislavské Dievčatá**, ID `000035`: slovenská punkrocková kapela z Bratislavy, založená 8. 3. 2016. Členové Lump-Čupe, Roman K. a Mikko; tři eponymní alba (2017, 2020, 2023).
- **18. 3. 2022 – Tak na co čekáš? Tour 2022 – Litoměřice**, event ID `000032`, klub Baronka (venue `000008`).
- Line-up: Bratislavské Dievčatá, Bez Šance, Blank Out a Švindl. Archiv na profilu Švindl uvádí ostatní tři kapely; Švindl je proto zahrnut jako čtvrtý účinkující.
- Čas začátku a vstupné nebyly v archivním výpisu uvedeny.

Aktuální počty: 35 kapel, 20 míst, 32 akcí, 1 turné, 102 zdrojových záznamů. Další ID: band `000036`, venue `000021`, event `000033`, tour `000002`.


### Rekurze přes turné Tak na co čekáš? – Litvínov

- **19. 3. 2022 – Tak na co čekáš? Tour 2022 – Litvínov**, event ID `000033`, Hudební klub Ponorka (venue `000021`).
- Line-up: Bez Šance, Blank Out a Švindl. Detailní stránka akce Darkzin uvádí datum, místo i všechny tři kapely; archivy Bez Šance a Blank Out nezávisle potvrzují Litvínov.
- Venue: Podkrušnohorská 1720, GPS 50.609219, 13.62665.

**Otevřený rozpor:** archiv Švindl na Bandzone uvádí pro 19. 3. 2022 Mělník / Starou mydlárnu, zatímco detailní stránka akce a archivy Bez Šance a Blank Out uvádějí Litvínov / Ponorku. Zapsán je pouze Litvínov; Mělník není považován za druhou potvrzenou akci, dokud nebude rozpor vyřešen.

Aktuální počty: 35 kapel, 21 míst, 33 akcí, 1 turné, 104 zdrojových záznamů. Další ID: band `000036`, venue `000022`, event `000034`, tour `000002`.


### Rekurze přes turné Tak na co čekáš? – Náchod

- **Out of Control**, ID `000036`: hardcore-punková kapela z Hradce Králové, vznik 2015. Doložena dema *Why?* a *Violence* (2021), EP *Violence* (2022) a split LP *War Control / Out of Prison* s Prisoners of War (2023).
- **Basswood Republic**, venue ID `000022`: historický klub na Kladské 101 v Náchodě, GPS 50.4221302, 16.1831465. Odlišit od pozdějšího El Passo na stejné adrese.
- **26. 3. 2022 – Tak na co čekáš? Tour 2022 – Náchod**, event ID `000034`.
- Line-up: Bez Šance, Blank Out, Švindl, Out of Control a Nasty Pack (DE). Dva nezávislé archivy (Out of Control a Švindl) se vzájemně doplňují; Nasty Pack je uveden pouze jako zahraniční účinkující bez rekurzivního profilu.

Aktuální počty: 36 kapel, 22 míst, 34 akcí, 1 turné, 107 zdrojových záznamů. Další ID: band `000037`, venue `000023`, event `000035`, tour `000002`.


### Rekurze přes turné Tak na co čekáš? – Havlíčkův Brod

- **Píchlá duše**, ID `000037`: punková kapela z Českých Budějovic. Doložená vydání: *Restart* (2019), *Možnost volby* (EP 2021) a *LIVE 2022* (EP 2023).
- **Klub Oko**, venue ID `000023`: Smetanovo náměstí 30, Havlíčkův Brod, GPS 49.6082825, 15.5775752.
- **1. 4. 2022 – Tak na co čekáš? Tour 2022 – Havlíčkův Brod**, event ID `000035`.
- Line-up: Bez Šance, Blank Out, Švindl a Píchlá duše. Městský měsíčník Havlíčkův Brod pro duben 2022 potvrzuje datum, místo i všechny čtyři kapely; archiv Švindl potvrzuje stejnou zastávku.

Hlavní zastávky turné jsou nyní zapsány pro Brno 11. 3., Litoměřice 18. 3., Litvínov 19. 3., Náchod 26. 3. a Havlíčkův Brod 1. 4. 2022. Mělník 19. 3. zůstává otevřenou kolizí a není evidován jako samostatná akce.

Aktuální počty: 37 kapel, 23 míst, 35 akcí, 1 turné, 110 zdrojových záznamů. Další ID: band `000038`, venue `000024`, event `000036`, tour `000002`.


### Konsolidace turné do jediného indexu

- V `data/seed-priprava/json/index/indext.json` bylo založeno turné **Tak na co čekáš? Tour 2022**, ID `000002`.
- Zastávky: eventy `000031` (Brno 11. 3.), `000032` (Litoměřice 18. 3.), `000033` (Litvínov 19. 3.), `000034` (Náchod 26. 3.) a `000035` (Havlíčkův Brod 1. 4.).
- Všech pět eventů má `tour_id: "000002"`.
- Samostatný soubor `/tour/_tour.json` nebyl vytvořen; turné jsou vedena pouze v `indext.json`.

Aktuální počty: 37 kapel, 23 míst, 35 akcí, 2 turné, 110 zdrojových záznamů. Další ID: band `000038`, venue `000024`, event `000036`, tour `000003`.


### Rekurze přes PUNK ROCK SHOW a Moral Hangover – 3. 12. 2026

#### Kolín – PUNK ROCK SHOW, 25. 3. 2022

- **Event `000036`** – BAR Pod Hodinama, Legerova 68, Kolín; 19:00, vstupné 150 Kč.
- Line-up: Nasty Pack (DE), Blank Out (`000030`), No More Hiroshima (`000006`), Moral Hangover (`000038`), Švindl (`000031`), Bez Šance (`000029`) a Tom77 (`000033`).
- Archiv proběhlých akcí a archiv Švindl potvrzují datum, místo, čas, vstupné i program. Švindl není vypsán mezi ostatními kapelami v jeho vlastním Bandzone archivu, ale je implicitním účinkujícím jako vlastník archivu; úplný seznam potvrzuje Darkzin.
- Původní termín 22. 1. 2022 byl kvůli epidemii přesunut na 25. 3. 2022.
- **BAR Pod Hodinama**, venue `000024`: Legerova 68, 280 02 Kolín III, GPS 50.026382, 15.2002948.

#### Nové profily kapel

- `000038` **Moral Hangover** – Brno, hardcore punk. Bandzone profil je veden od března 2015; přesný rok založení zůstává neověřený. Doložena vydání *Co přijde dál* (demo 2015), *Split LP / Dis-k47* (2019), *4 way split* (rok zatím neověřen) a *Mizérie* (EP 2024).
- `000039` **Tvoi! Postoi!** – Košice, SK, oi/punk, vznik 2018; album *Za všetkým si stoi!*.
- `000040` **Altercation** – Praha, hardcore/chaos punk, aktivní od 2021; *Demo 2023*.
- `000041` **Interpunkce** – Praha, hardcore punk; počátky kolem 2010, oficiální začátky a první koncert v roce 2015; ověřené nahrávky a splity z let 2016–2021.

#### Další koncerty Moral Hangover

- **16. 9. 2022 – Moral Hangover / Tvoi Postoi / Altercation**, Vegalité, Brno; event `000037`, začátek 19:00. Potvrzeno oficiální stránkou Vegalité a archivem Darkzin.
- **5. 4. 2024 – Moral Hangover (křest EP Mizérie) + Interpunkce + Altercation + Industry (DE)**, Vegalité, Brno; event `000038`, začátek 20:00. Potvrzeno archivem proběhlých akcí Darkzin.
- **Vegalité**, venue `000025`: Slovákova 10, 602 00 Brno, GPS 49.2004122, 16.6025456.

Aktuální počty: 41 kapel, 25 míst, 38 akcí, 2 turné, 119 zdrojových záznamů. Další ID: band `000042`, venue `000026`, event `000039`, tour `000003`.


### Rekurze přes Moral Hangover – Sonic Riot, Praha, 18. 7. 2023

- **Event `000039` – Sonic Riot**, 18. 7. 2023 od 19:00, kulturní centrum Stalin Letná, Letenské sady, Praha 7.
- Oficiální program: Prime Regime (CO), Eastern Syndrome (DE), Moral Hangover (Brno), Slavery (Praha) a afterparty Ravedigger (Cirkus Alien).
- **Slavery**, profil `000042`: pražská crust-punková kapela. Rok vzniku není doložen. Bandcamp uvádí splitová vydání a debutové album; Šváb Records uvádí kazetu *Slavery s/t* (2022).
- **Stalin Letná**, venue `000026`: venkovní kulturní centrum pod kyvadlem v Letenských sadech. Prague City Tourism potvrzuje adresu a umístění; GPS nebylo doplněno, protože použité autoritativní zdroje poskytují pouze adresní lokalizaci. Stálý provoz skončil v roce 2026.
- Prime Regime a Eastern Syndrome jsou zahraniční účinkující bez další rekurze; Ravedigger je evidován pouze jako afterparty.

Aktuální počty: 42 kapel, 26 míst, 39 akcí, 2 turné, 122 zdrojových záznamů. Další ID: band `000043`, venue `000027`, event `000040`, tour `000003`.


### Rekurze přes Moral Hangover – Vegalité, 15. 8. 2025

- **Event `000040` – SCALP // PIAVA // PESTVO // MORAL HANGOVER**, 15. 8. 2025, Vegalité, Brno.
- Oficiální archiv Vegalité uvádí všechny čtyři účinkující. Bandcamp Moral Hangover nezávisle uvádí 15. 8. 2025 jako zastávku Brno–Vegalité.
- **SCALP**, profil `000043`: severočeská hardcore-punková kapela z Liberecka, vznik 2007, první koncert 16. 11. 2007 ve Smržovce.
- **Piava**, profil `000044`: mělnická hardcore-punková/emo kapela, vznik 2021, album *s/t* (12" LP, 2024).
- **Pestvo**, profil `000045`: improvizační noise-jazz-rockové trio z Brna, evidováno jako `unclassified`; Bandcamp uvádí nahrávky *Live in Vegalité* a *Demo – zkušebna, květen 2024*.
- V profilu Moral Hangover bylo doplněno přesné datum vydání *4 way split* – říjen 2016 podle kapelního Bandcampu.

Aktuální počty: 45 kapel, 26 míst, 40 akcí, 2 turné, 126 zdrojových záznamů. Další ID: band `000046`, venue `000027`, event `000041`, tour `000003`.


### Rekurze přes Moral Hangover – MEZISEKEC 2025, Blansko, 8. 11. 2025

- **Event `000041` – MEZISEKEC 2025 (VOL.1)**, Suterén Blansko, Smetanova 2359/6, Blansko; začátek 20:00, vstupné 250 Kč.
- Line-up: Dissected Flesh, Žampach, Leptospirosy a Moral Hangover. Archiv proběhlých akcí uvádí všechny čtyři kapely; Bandcamp Moral Hangover potvrzuje Blansko 8. 11. 2025.
- **Dissected Flesh**, profil `000046`: Brno, death metal/grindcore, vznik 2023; album *deliverance in suffering* (2025).
- **Žampach**, profil `000047`: Boskovice, death metal/hardcore; EP *Popel smyl pláč* (2021). Rok vzniku není doložen, Bandzone uvádí obnovení sestavy v dubnu 2024.
- **Leptospirosy**, profil `000048`: Přísnotice, grindcore/crust, aktivní od 2018; doložen Bandcamp a koncertní historie.
- **Suterén Blansko**, venue `000027`: Smetanova 2359/6, GPS 49.3602947, 16.6448851.

Aktuální počty: 48 kapel, 27 míst, 41 akcí, 2 turné, 131 zdrojových záznamů. Další ID: band `000049`, venue `000028`, event `000042`, tour `000003`.


### Rekurze přes FFUD Fest vol. XV – Sereď, 8.–9. 8. 2025

- **Event `000042` – FFUD Fest vol. XV**, Camping Sereď, Starý most 3091/13, 926 01 Sereď, Slovensko; GPS 48.2921401, 17.7561003.
- Oficiální festivalový web uvádí hlavní stage a dva stanové programy. Post-event report pořadatele potvrzuje skutečná vystoupení a konkrétní dny u řady kapel.
- **22 nových profilů**: Lycanthrophy (`000049`), Needful Things (`000050`), Humanity Is Fun (`000051`), Antisocial Skills (`000052`), Adacta (`000053`), Jakubysko (`000054`), Radiation (`000055`), Rana (`000056`), My o vlkoch (`000057`), Pivnica (`000058`), Circular Saw (`000059`), RÅKVÄ (`000060`), Hors de Combat (`000061`), Hyacinth (`000062`), Decultivate (`000063`), Terminator X (`000064`), Sangre de Idiotas (`000065`), Mekenzy x Petrolej (`000066`), Hever (`000067`), Edúv Syn (`000068`), Buchty / Nouze (`000069`) a Controlled Existence (`000070`).
- **Změna programu:** Controlled Existence byla původně ohlášena, ale odpadla; důvod není doložen. Nahradila ji rakouská kapela Six Score. V eventu je Controlled Existence zachována jako `cancelled`, Six Score jako skutečně vystupující náhrada. Profil Controlled Existence je propojen v popisu události.
- **Neuzavřené účasti:** Moral Hangover a Tvoi! Postoi! jsou v oficiálním programu a Moral Hangover uvádí festival ve svém koncertním seznamu, ale report jejich set výslovně nepotvrzuje; obě účasti zůstávají `announced`. Stejně jsou zatím vedeny některé další kapely, které post-event report nezmiňuje.
- Původní a finální program jsou zachovány odděleně: finální skutečné sety vycházejí z reportu, nikoli pouze z plakátu.

Aktuální počty: 70 kapel, 28 míst, 42 akcí, 2 turné, 155 zdrojových záznamů. Další ID: band `000071`, venue `000029`, event `000043`, tour `000003`.


## Nová aktivní větev – RozpoR (SK), zahájení 3. 12. 2026

### Kořenová kapela

- **RozpoR**, ID `000071`, key `band-rozpor-sk`, Bratislava, Slovensko; vznik v máji 1999.
- Stylizace názvu: RozpoR, Rozpor a ЯozpoR.
- Žánry: oi!, hardcore punk, punk rock. Klasifikace: `priority_cz_sk_punk`.
- Oficiální web: https://rozpor.sk/
- Facebook: https://www.facebook.com/Rozpor/?locale=sk_SK
- Instagram: https://www.instagram.com/rozpor161/
- Kontakt: rozpor@rozpor.sk, +421 903 129 822.
- Profil a zdrojový záznam byly založeny v `data/seed-priprava/json/band/r/000071_sk_rozpor.json` a `data/seed-priprava/json/source/band/source-band-rozpor.json`.
- První koncert: 2. 10. 1999 v garážovém komplexu na Pionierskej ulici v Bratislavě; zapsán jako event `000044`. První koncert v profilu je `1999-10-02`. Prostor měl zkušebnu kapely St.Oi!, ale St.Oi! není vedena jako účinkující, protože to zdroj nepotvrzuje. Přesná identita prvního garážového prostoru není dostatečně doložena pro samostatný venue profil. Další koncert následoval 26. 11. 1999 v DK Dúbravka.
- Historická sestava: zakládající Walter a Filip, dále Lupes a Datra. V červnu 2001 se přidal Rumun (Roman), který po odchodu Waltera zůstal zpěvákem. Po odchodu Lupese se v roce 2012 stal plnohodnotným členem Jazzy. GoOut uvádí sestavu Rumun, Filip, Datra a Jazzy; údaj je převzat z profilu třetí strany.
- Oficiální diskografie uvádí osm nahrávek: *Nezabudneme!* (2000), *Ilegálna spravodlivosť* (2002), *Organizovaný punk* (2004), *RozpoR...su uchilny zido bolsevycky fetaci!!!* (2009), *V lete oi, v zime crust...* (2011), *Soundtrack out of the Box* (2014), *Radikálna ľudskosť* (2016) a *Hrubá sila* (2022).

### První dohledané koncertní vazby – kandidáti k zápisu

Následující akce jsou dohledané v archivech Darkzin, Festivaly.eu a na oficiálních stránkách kapely. Nejsou zatím zapsány jako eventy; před zápisem se provede deduplikace proti event indexům, ověření celého line-upu a stavu odehrání.

| Datum | Akce / místo | Další doložení účinkující |
|---|---|---|
| 13. 2. 2026 | Rozpor & Adacta, Kabinet múz, Brno | Adacta, Mental Tension, Wargame |
| 14. 3. 2026 | Zputnik & Rozpor, loď Kamina, Praha | Zputnik |
| 14. 2. 2025 | NOISE Bar, Bohuslavice nad Metují | Leptospirosy, Aso-Naga, Rozruch |
| 15. 2. 2025 | Hudební klub Ponorka, Litvínov | Just wär, Aculeos, The Peacemakers |
| 7. 5. 2025 | Pink Whale, Bratislava | Adacta, Beton, Kanál |
| 11. 1. 2025 | Futurum Music Bar, Praha | Winter Oi! Is Coming – další kapely nutno potvrdit |
| 2024 | Devět zastávek Make Moravia Great Again Tour | MÄRNØ, Distax |
| 2023–2022 | Festivaly a klubové koncerty v ČR/SR | Kompletní line-upy se budou ověřovat po jednotlivých akcích |

### Ověřené zdroje kořenové kapely

- https://rozpor.sk/biografia/ – oficiální vznik, historie, první koncerty, členové a personální změny.
- https://rozpor.sk/diskografia/ – oficiální seznam diskografie.
- https://rozpor.sk/kontakt – e-mail a telefon.
- https://www.darkzin.cz/shlednute-kapely/rozpor/ – nezávislý profil a koncertní archiv.
- https://www.pohodafestival.sk/index.php/sk/artist/rozpor-2026 – profil Pohody 2026 a potvrzení původu/aktivity.
- https://festivaly.eu/en/artists/rozpor/228447/gigography – souhrnný koncertní archiv.
- https://goout.net/cs/rozpor/pzxynpf/ – profil kapely a zveřejněná sestava.
- https://rozpor.sk/blog/clanok/make-moravia-great-again-tour-2024 – oficiální oznámení devíti zastávek turné a účinkujících MÄRNØ a Distax.

### Další krok

Deduplikovat a zpracovat nejprve koncerty 2026 a 2025. U každé akce zapsat kompletní line-up, místo a zdroje; u již existujících kapel použít jejich stabilní ID. Nové české a slovenské prioritní kapely z line-upů zařadit do rekurze do hloubky 5 hran.


### První dokončená koncertní vazba – Kabinet Múz, Brno, 13. 2. 2026

- **Event `000043` – Rozpor & Adacta – Brno 2026**, Kabinet Múz, Sukova 49/4, Brno; začátek akce 20:00, vstupné 300 Kč, návštěvnost přibližně 140 lidí.
- Line-up: Wargame (`000072`), Mental Tension (`000073`), Adacta (`000053`) a RozpoR (`000071`). Všechny čtyři kapely podle post-event reportu vystoupily; žádná nebyla nahrazena.
- Programové časy: Wargame 20:15, Mental Tension 21:15, Adacta 22:15, RozpoR 23:15. Report potvrzuje skutečný start Wargame až ve 20:30 a konec před 20:45; Mental Tension začali přesně v 21:15. Skutečné časy nástupu Adacta a RozpoR nejsou doloženy a zůstávají prázdné.
- **Wargame**, ID `000072`: Bratislava, SK, d-beat crust; přesný rok vzniku nezjištěn, koncertní aktivita doložena nejpozději od 2020, první album *Wargame* (2021).
- **Mental Tension**, ID `000073`: Trenčín, SK, hardcore punk/power violence, vznik 2016; *DEMO* (2016), *SPLIT W/ MEDICATION TIME* (2018), *SLON* (2018). Členové mají doloženou minulost v Beton, Boiling Point, Fyasko a Downstream.
- **Kabinet Múz**, venue `000029`: Sukova 49/4, 602 00 Brno, GPS 49.1956153, 16.6125552.
- Uloženy samostatné source záznamy pro Wargame, Mental Tension, Kabinet Múz a event. Aktualizovány indexy kapel SK/M a SK/W, míst CZ a akcí CZ/2026.
- První koncert RozpoR 2. 10. 1999 je samostatný event `000044` v indexu SK/1999. Přesné místo není převedeno na venue, protože zdroj uvádí pouze garážový komplex na Pionierskej bez jednoznačné identifikace.
- Aktuální čítače: 81 kapel, 31 míst, 46 akcí, 2 turné. Další ID: band `000082`, venue `000032`, event `000047`.

#### Další postup

Pokračovat rokem 2026 od nejnovějších koncertů RozpoR: HLUK #4 (4.9.), 17 let Azylu (29.8.), NIGHTMARE OR REALITY 18 (25.7.), Pohoda Festival (9.–11.7.), HLUK #3 (8.5.) a Zputnik & Rozpor (14.3.). Poté zpracovat rok 2025 a pokračovat rekurzí do hloubky 5 hran.


#### První koncert RozpoR – Bratislava, 2. 10. 1999

- **Event `000044` – První koncert RozpoR**, garážový komplex na Pionierskej ulici, Bratislava.
- Oficiální biografie uvádí datum, lokalitu a že šlo o první koncert kapely. Zařazen je pouze RozpoR; St.Oi! měla ve stejném komplexu zkušebnu, ale zdroj nepotvrzuje její vystoupení.
- Přesný název a adresa garážového prostoru nejsou doloženy. Venue ID proto nebylo vytvořeno a event má `venue_id: null`.
- Profil RozpoR má nyní `first_concert: "1999-10-02"`; event je propojen s kapelou ID `000071`.
- Zdroj: https://rozpor.sk/biografia/
- Aktuální čítače: 77 kapel, 30 míst, 45 akcí, 2 turné. Další ID: band `000078`, venue `000031`, event `000046`.


### Druhá koncertní vazba – HLUK #4, Bratislava, 4. 9. 2026

- **Event `000045` – HLUK #4 2026**, Garáže Bratislava, Pod Prístavným mostom / Prístavná 9; začátek 18:00, vstupné 10 €.
- **Venue `000030` – Garáže Bratislava**, GPS 48.141918, 17.1452567. DIY prostor pro punk/hardcore koncerty; Citylife uvádí koncertní tradici od poloviny 90. let.
- Nové profily: **Nekultúra** (`000074`, Hlohovec, SK; dřívější název Masová Onania), **Municia** (`000075`, Bratislava, SK), **Right to Kill** (`000076`, Bratislava, SK; navazuje na Scared to Death) a **Zloba** (`000077`, Bratislava, SK; vznik jaro 2026, členové z Plesně).
- Zásadní rozpor v line-upu: původní oznámení Ajdnes uvádí RozpoR, Nekultúru, Zlobu a Right to Kill. Pozdější záznamy Citylife, Capeet a Hapsy uvádějí místo Nekultúry Muníciu. Hapsy má v titulku Muníciu, ale v popisu zůstává původní text o Nekultúře.
- Event je v archivech veden jako minulý, ale nebyl nalezen post-event report. Všech pět doložených vazeb (RozpoR, Nekultúra, Municia, Zloba, Right to Kill) je proto zatím uloženo jako `announced`; skutečné vystoupení jednotlivých kapel, důvod změny ani náhrada nejsou potvrzeny. Obě varianty line-upu zůstávají zachovány, žádná kapela nebyla odstraněna.
- Zdroje: https://www.ajdnes.sk/hluk-4--rozpor---nekultura---zloba---right-to-kill/bratislava/159257 ; https://www.citylife.sk/koncert/hluk-koncerty-na-garazach ; https://www.capeet.com/gigs_list_SK_2026.html ; https://hapsy.co/o/rozpor-247 ; https://collaborate.darkzin.cz/mista-slovensko/garaze-bratislava/
- Aktuální čítače: 77 kapel, 30 míst, 45 akcí, 2 turné. Další ID: band `000078`, venue `000031`, event `000046`.

#### Další postup

Pokračovat nejprve akcí 17 let Azylu v Liberci 29. 8. 2026, poté dalšími koncerty a festivaly RozpoR z léta 2026. U každé akce ověřit celý program, skutečné odehrání a případné změny sestavy; nové české a slovenské prioritní kapely ihned profilovat a rekurzivně rozvíjet do hloubky 5 hran.


### Třetí koncertní vazba – 17 let Azylu, Liberec, 29. 8. 2026

- **Event `000046` – 17 let Azylu aneb Mejdan roku v Azyláku**, Azyl Pivní Bar, Široká 302/31, Liberec. Akce začala v 15:00; první koncertní tóny zazněly v 18:00. Vstupné bylo označeno jako symbolické.
- **Venue `000031` – Azyl Pivní Bar**, GPS 50.769465, 15.0504092.
- Nové profily: **Léthé** (`000078`, emo crust, Praha/Liberec), **Kibera** (`000079`, crust punk, Beroun), **ZVLN** (`000080`, alternative rap, Děčín, unclassified) a **Nummer Zwei** (`000081`, punk, Děčín). **Interpunkce** je již evidována pod ID `000041`.
- Post-event report potvrzuje sety Léthé, Kibera, RozpoR a Interpunkce; popisuje Léthé bez baskytaristky kvůli kolizi s dalšími projekty. ZVLN označuje jako poslední kapelu, jejíž set autor již osobně neviděl; provozovatel následně poděkoval pěti kapelám, které hrály. Z těchto dvou zdrojů je ZVLN vedena jako odehraná.
- Původní program Vikendo uváděl šest kapel včetně Nummer Zwei. Post-event report Nummer Zwei nejmenuje a pořadatel děkuje pěti kapelám. Její neúčast je pravděpodobná, ale není výslovně potvrzena; důvod ani náhrada nejsou doloženy. Vazba Nummer Zwei proto zůstává `announced`, nikoli zrušená či nahrazená.
- Pozor na shodu názvu Léthé: tento profil je emo-crustový projekt z Prahy/Liberec, nikoli starší rock-reggae kapela Léthé z roku 2007.
- Zdroje: https://vikendo.cz/events/17-let-azylu-aneb-mejdan-roku-v-azylaku ; https://crum-pit.blogspot.com/2026/09/17-let-pivniho-baru-azyl.html?m=1 ; https://www.restaurants10.com/CZ/Liberec/579654755528867/Azyl-Pivni-Bar ; https://www.darkzin.cz/mista-cesko/azyl-pivni-bar/
- Aktuální čítače: 81 kapel, 31 míst, 46 akcí, 2 turné. Další ID: band `000082`, venue `000032`, event `000047`.

#### Další postup

Pokračovat 25. 7. 2026 akcí NIGHTMARE OR REALITY 18 v Bratislavě, poté Pohodou 2026, HLUK #3, DIY Festem a dalšími koncerty RozpoR z jara 2026. U každé akce ověřit celý program, skutečné odehrání a případné změny sestavy; nové české a slovenské prioritní kapely ihned profilovat a rekurzivně rozvíjet do hloubky 5 hran.


### Čtvrtá koncertní vazba – NIGHTMARE OR REALITY 18, Bratislava, 25. 7. 2026

- **Event `000047` – NIGHTMARE OR REALITY 18 (2026)**, Garáže Bratislava, Pod Prístavným mostom / Prístavná 9; začátek 18:30.
- Kompletní oznámený line-up: **Crow Noise** (`000082`, Malajsie), **Right to Kill** (`000076`, Slovensko), **Wargame** (`000072`, Slovensko) a **Fatface** (`000083`, Řecko).
- Archiv Darkzin potvrzuje datum, místo, čas a všechny čtyři účinkující; archiv Garáží a Hapsy akci vedou jako minulou. Post-event report nebyl nalezen, proto jsou všechny kapely zatím `announced`, nikoli potvrzeně odehrané.
- Crow Noise a Fatface jsou zahraniční účinkující: vytvořeny pouze evidenční profily, další rekurze do nich se neprovádí.
- Zdroj: https://collaborate.darkzin.cz/archiv-probehlych-akci/nightmare-or-reality-18-2026-/
- Aktuální čítače: 83 kapel, 31 míst, 47 akcí, 2 turné. Další ID: band `000084`, venue `000032`, event `000048`.


### Oprava historické identity – Masová Onania → Nekultúra

- Bandzone biografie uvádí, že kapela vznikla v roce 2001 pod názvem Masová Onania a následně se přejmenovala na Nekultúra.
- Podle metodiky se veřejně používaná historická etapa neeviduje pouze jako alias: založen samostatný profil **Masová Onania** (`000084`), který sdílí `identity_id: 000074` s profilem **Nekultúra** (`000074`).
- Split *Masová onania / Problém* (2000) je přesunut do diskografie historického profilu. Chronologický rozpor mezi vznikem 2001 a vydáním 2000 zůstává otevřený; nic se nedopočítává.
- U kapely Kibera byl odstraněn neověřený rok vzniku 2016; demo z roku 2016 dokládá aktivitu nejpozději od tohoto data, nikoli nutně založení kapely.
- Aktuální čítače: 84 kapel, 31 míst, 47 akcí, 2 turné. Další ID: band `000085`, venue `000032`, event `000048`.


### Pohoda Festival 2026 – první část zpracována

- **Event `000048` – Pohoda Festival 2026**, 8.–11. 7. 2026, Letisko Trenčín, venue `000032`.
- Oficiální festivalový profil potvrzuje RozpoR v pátek 10. 7. od **02:30 do 03:30 na EUrópa Stage**. Oficiální časové osy dále potvrzují účinkování:
  - FVCK_KVLT – 8. 7., 20:15–21:00, ESET Stage
  - Besna – 9. 7., 16:15–17:15, Aréna Slovenskej sporiteľne
  - Slobodná Európa – 9. 7., 17:30–18:30, Zlatý Bažant Stage
  - Hex – 10. 7., 15:15–16:15, Orange Stage
  - Vydrapená Bužírka Punk System – 10. 7., 01:15–02:15, Café Kušnierik
  - Dušan Vlk – 10. 7., 20:15–21:15, Aréna Slovenskej sporiteľne
  - P/\\ST – 11. 7., 15:15–16:15, Aréna Slovenskej sporiteľne
  - Edúv Syn – 11. 7., 01:15, Café Kušnierik
- Nové profily: Slobodná Európa `000085`, Besna `000086`, Hex `000087`, P/\\ST `000088`, Dušan Vlk `000089`, Vydrapená Bužírka Punk System `000090`, FVCK_KVLT `000091`. Existující Edúv Syn `000068` a RozpoR `000071` byly propojeny.
- Festival jako celek je potvrzen jako uskutečněný oficiálním aftermovie z 8. 9. 2026 a nezávislou reportáží z 13. 7. 2026. **Jednotlivé sety kapel zatím zůstávají announced**, dokud nebude dohledán post-event důkaz konkrétního vystoupení.
- Kandidátní video RozpoR: https://www.youtube.com/watch?v=egBFcjFij-c – název uvádí celý koncert z Pohody 2026, ale původ a obsah je třeba nezávisle ověřit.
- Event zatím obsahuje pouze vybrané CZ/SK kapely relevantní pro punk/rock/metalovou síť; **celý hudební line-up všech dnů a pódií je otevřený úkol**.
- Zdroje: https://www.pohodafestival.sk/index.php/sk/artist/rozpor-2026 ; https://www.pohodafestival.sk/en/timeline/wednesday ; https://www.pohodafestival.sk/en/timeline/thursday ; https://www.pohodafestival.sk/en/timeline/friday ; https://www.pohodafestival.sk/en/timeline/saturday ; https://www.pohodafestival.sk/en/news/pohoda-festival-2026-official-aftermovie ; https://www.protisedi.cz/reportaz-pohoda-2026/
- Aktuální čítače v tomto checkpointu: 129 kapel, 32 míst, 48 akcí, 2 turné. Další ID: band `000130`, venue `000033`, event `000049`.


### Další objev přes Pohodu – The Wilderness

- **The Wilderness** (`000092`) je samostatná trnavská DIY HC/punková kapela, aktivní od roku 2011. Profil Pohody potvrzuje její účast na festivalu v sobotu 12. 7. 2026 od 02:30 do 03:30 na EUrópa Stage.
- Denis Bango působí v The Wilderness a současně v projektu FVCK_KVLT (`000091`), ale jde o dvě samostatné hudební entity. Nejsou sloučeny ani nesdílejí `identity_id`.
- Založen profil a zdroj, aktualizován slovenský index kapel `indexb_sk_t.json` a propojen event `000048`.
- Koncertní historie The Wilderness bude rozvíjena v rámci aktivní větve RozpoR do maximální hloubky 5 hran po dokončení celého programu Pohody.


### Pohoda 2026 – pokračování úplného line-upu

- Oficiální páteční časová osa potvrzuje český elektronický projekt **Ventolin** (David Doubek) dne 10. 7. 2026 od 17:45 do 18:45 v Aréně Slovenskej sporiteľne. Založen profil `000093`, samostatný source záznam a aktualizován `indexb_cz_v.json` + event `000048`. Diskografie ověřena na oficiálním webu: *Mžitky* (2009), *Totem* (2012), *Playbour* (2015), *Supersonik / MC Supersonik Extended* (2015), *The Game YS ROTTYN* (2016), *Vitajte* (2017), *Dneska se vyčasilo* (2021), *MHD* (2023), *Všechno nejlepší* (2025). Účast zůstává announced.
- Oficiální program dále odhaluje **Wychitawacs** – DJský projekt Mária Michny, nikoli kapelu. Byl zpracován jako samostatný profil interpreta `000094` a propojen s eventem.
- **Flitre v rytme** je podle oficiálního profilu stand-up/dance comedy workshop Petry Polnišové a Laca Cmoreje, nikoli hudební vystoupení; nebude proto chybně zakládáno jako kapela.
- Zatím zůstává k doplnění celý program dalších českých a slovenských hudebních účinkujících, zejména další sobotní a čtvrteční/páteční interpreti z oficiálních časových os. U každého se nejprve ověří, zda již má profil a zda jde o kapelu, sólový projekt nebo DJ.
- Zdroje: https://www.pohodafestival.sk/en/timeline/friday ; https://www.pohodafestival.sk/en/timeline/saturday ; https://www.pohodafestival.sk/en/artist/wychitawacs ; https://www.pohodafestival.sk/index.php/sk/artist/flitre-v-rytme-2026 ; https://www.ventolin.cz/music.html ; https://www.soundczech.cz/cs/umelci/54-ventolin ; https://bumbumsatori.org/artists/ventolin/
- Aktivní větev RozpoR má maximální hloubku 5 hran. Produkční import nebyl proveden.

### Pohoda 2026 – sobotní rozšíření a oprava identity Garage

- Event `000048` nyní eviduje **21 interpretů** s konkrétními daty, časy a pódii podle oficiálních časových os.
- Nově založené profily a vazby:
  - `000098` David Koller (CZ; sólový interpret) – 11. 7., 16:30–17:30, Zlatý Bažant Stage.
  - `000099` Medial Banana (SK) – 11. 7., 12:45–13:45, Orange Stage.
  - `000100` Para (SK) – 11. 7., 20:00–21:15, Orange Stage.
  - `000101` Longital (SK) – 11. 7., 19:00–20:00, EUrópa Stage.
  - `000102` Chór vážskych muzikantov / CHVM (SK) – 11. 7., 22:45–23:45, Café Kušnierik.
  - `000103` Gleb (SK; sólový rapper) – 11. 7., 20:15–21:15, Aréna Slovenskej sporiteľne.
- U všech šesti interpretů byly vytvořeny profily, source záznamy a indexové vazby. Jejich účast zůstává `announced`, dokud není nalezen individuální post-event důkaz.
- **Oprava Garage & Tony Ducháček (`000097`):** původní profil chybně tvrdil, že jde o samostatnou kapelu vzniklou v roce 1993 po rozdělení Garáže. Primární profil Pohody uvádí vznik skupiny na přelomu 70. a 80. let kolem Iva Pospíšila a příchod Tonyho Ducháčka v roce 1982. Profil, diskografie, source záznam i popis eventu byly opraveny; hypotéza o rozdělení v roce 1993 byla odstraněna.
- Další sobotní položky k ověření a doplnění: Jana Kirschner & Robert Balzar Trio, Life Goes On: OLIVER TREEbute by B-Complex, Stroon, Vesnu, Akustika, Christina Mantis, MonoPlastic, Blue Mental, Krtko Bain, Duplex Komplex a další slovenské hudební projekty. U každé položky je nutné ověřit, zda jde o kapelu, sólový projekt, DJ nebo nehudební pořad.
- Zdroje: https://www.pohodafestival.sk/en/timeline/saturday ; https://www.pohodafestival.sk/en/artist/david-koller ; https://www.pohodafestival.sk/en/artist/medial-banana ; https://www.pohodafestival.sk/en/artist/para-2026 ; https://www.pohodafestival.sk/en/artist/longital ; https://www.pohodafestival.sk/en/artist/chor-vazskych-muzikantov ; https://www.pohodafestival.sk/en/artist/gleb-2026 ; https://www.davidkoller.cz/ ; https://medialbanana.com/music/ ; https://www.para.sk/ ; https://longital.com/ ; https://www.chvm.sk/ ; https://www.hudbas.sk/gleb
- Aktuální stav: 129 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000130`, venue `000033`, event `000049`. Produkční import nebyl proveden.

### Pohoda 2026 – další sobotní interpreti

- Event `000048` byl rozšířen na **27 evidovaných interpretů**.
- Nové profily a eventové vazby:
  - `000104` Akustika (SK, Prešov; reggae) – 11. 7., 15:15–16:15, Café Kušnierik.
  - `000105` Blue Mental (SK; sludge metal; projekt Kristie Kardio rozšířený na kapelu) – 12. 7., 01:20–02:00, Garáž.
  - `000106` MonoPlastic (SK; electro-rock/post-punkové duo) – 11. 7., 20:15–21:15, Café Kušnierik.
  - `000107` Stroon (SK; experimentální elektronický sólový projekt Dalibora Kociana) – 11. 7., 19:00–20:00, ESET Science Aréna.
  - `000108` Vesnu (SK; DJ a promotér, nikoli kapela) – 12. 7., 03:00–04:45, ESET Science Aréna.
  - `000109` Jana Kirschner & Robert Balzar Trio (SK/CZ; společný koncertní projekt) – 11. 7., 22:45–23:45, Orange Stage.
- Pro všechny entity byly vytvořeny profily, source záznamy, indexové položky a eventové vazby. Účasti zůstávají `announced` do individuálního post-event potvrzení.
- Zdroje: https://www.pohodafestival.sk/en/timeline/saturday ; https://www.pohodafestival.sk/en/artist/akustika ; https://www.pohodafestival.sk/en/artist/blue-mental ; https://www.pohodafestival.sk/en/artist/monoplastic ; https://www.pohodafestival.sk/en/artist/stroon ; https://www.pohodafestival.sk/en/artist/vesnu ; https://www.pohodafestival.sk/en/artist/jana-kirschner-robert-balzar-trio
- Další krok: doplnit zbývající slovenské hudební projekty sobotního programu, poté dokončit ostatní dny Pohody 2026 a následně rozvíjet koncertní historii prioritních kapel do pěti hran.
- Aktuální stav: 129 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000130`, venue `000033`, event `000049`. Produkční import nebyl proveden.

### Pohoda 2026 – doplnění celé scény Garáž a dalších sobotních účinkujících

- Event `000048` nyní eviduje **34 účinkujících**.
- Nové profily, source záznamy, indexy a eventové vazby:
  - `000110` Christina Mantis (SK, Košice; rock’n’roll/soul/punk; eponymní EP 2025) – 11. 7., 17:45–18:45, Café Kušnierik.
  - `000111` Krtko Bain (SK; alternativní/noise rock) – 12. 7., 02:40–03:20, Garáž.
  - `000112` Duplex Komplex (SK, Bratislava; elektronika/trip-hop/post-punk; EP pseudodiy) – 12. 7., 04:00–04:40, Garáž.
  - `000113` LOW KUNST CREW (SK; rap/punkový projekt Adama Karáseka, Lukáše Brutovského a DJ Anny Andrisové) – 10. 7., 01:20–02:00, Garáž.
  - `000114` Marhule (SK, Nitra; antipunk; Dno dien a Odvrátená strana chleba) – 10. 7., 02:40–03:20, Garáž.
  - `000115` satur99999 (SK, východní Slovensko; punk/post-club/rap) – 10. 7., 04:00–04:50, Garáž.
  - `000116` B-Complex (SK, Bratislava; drum’n’bass DJka a producentka Matia Lenická) – speciální set Life Goes On: OLIVER TREEbute by B-Complex, 11. 7., 21:30–22:20, Zlatý Bažant Stage.
- **Garáž je kompletní:** všech šest oficiálně uvedených projektů je propojeno – Blue Mental (`000105`), LOW KUNST CREW (`000113`), Marhule (`000114`), satur99999 (`000115`), Krtko Bain (`000111`) a Duplex Komplex (`000112`).
- U LOW KUNST CREW je zaznamenán původ spojením Nízka Kultúra a Nižšie Rozlíšenie; tyto předchozí projekty nebyly bez důkazu samostatných koncertních identit importovány jako další kapely.
- U B-Complex používá profil aktuální jméno **Matia Lenická** podle novějších zdrojů; starší prameny uvádějí dřívější jméno Matúš Lenický. Není převzato jako aktuální jméno.
- U Marhule je zachován rozpor v dataci debutu *Dno dien*: Denník N uvádí 2019, zatímco Bandcamp eviduje digitální vydání 23. 11. 2021.
- Zdroje: https://www.pohodafestival.sk/en/timeline/friday ; https://www.pohodafestival.sk/en/timeline/saturday ; https://www.pohodafestival.sk/en/artist/christina-mantis ; https://www.pohodafestival.sk/en/artist/krtko-bain ; https://www.pohodafestival.sk/en/artist/duplex-komplex ; https://www.pohodafestival.sk/en/artist/low-kunst-crew ; https://www.pohodafestival.sk/en/artist/marhule ; https://www.pohodafestival.sk/en/artist/satur99999 ; https://www.pohodafestival.sk/en/artist/life-goes-on-oliver-treebute-by-b-complex ; https://www.radiokosice.sk/christina-mantis-vydava-debutove-ep-plne-emocii-a-drzosti ; https://dennikn.sk/5317813/kapela-marhule-pocuvaju-nas-mentalni-dobrodruhovia-ktori-maju-zvlastny-problem/ ; https://marhule.bandcamp.com/album/dno-dien ; https://goout.net/sk/b-complex/pzkqumc/ ; https://sharpe.sk/matia-lenicka/
- Další úkol: projít sobotní hudební program ostatních scén, zejména slovenské DJ/projekty Gabanna B2B Galagha w MC Fava, Ke3n B2B Subtension, DJ Pupišta & Nuts, Chichi-Chuchu, Spectakuläre Paula, #zlomenyskejter, DJ Džbán, Sancta, Beyuz, Dalyb, Ultrazvuk a RudeBoys Radio. Následně obdobně doplnit další dny; diskuse, workshopy a divadlo nejsou kapely.
- Aktuální stav: 129 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000130`, venue `000033`, event `000049`. Produkční import nebyl proveden.

### Pohoda 2026 – další sobotní hudební a DJ program

- Event `000048` nyní eviduje **47 účinkujících**.
- Nové profily a eventové vazby:
  - `000117` Sancta (SK; DJ/producentka, trance/hardgroove/techno; album *daisy* 2026) – 11. 7., 10:15–11:15, Curious City 18+.
  - `000118` Dalyb (SK; rapper/producent/DJ, člen HAHA Crew) – 11. 7., 17:45–18:45, Curious City 18+.
  - `000119` Ultrazvuk (SK; projekt Vec & Tono S. s hosty Zuzka Mikulcová, Kriss Krimm a Škrupo) – 11. 7., 20:15–21:15, Curious City 18+.
  - `000120` RudeBoys Radio (SK; DJ trio iamspnxnkey, Romski a Otec Mirec) – 12. 7., 01:15–03:00, Curious City 18+.
  - `000121` Gabanna B2B Galagha (SK; společný drum’n’bass set s hostem MC Fava) – 12. 7., 03:30–04:10, Aréna Slovenskej sporiteľne.
  - `000122` Ke3n B2B Subtension (SK; společný drum’n’bass set) – 12. 7., 04:10–04:50, Aréna Slovenskej sporiteľne.
  - `000123` Kesaj Tchave (SK, Kežmarok; rómský hudebně-taneční soubor, vznik 2000) – 11. 7., 15:15–16:15, Albatros Family Park.
  - `000124` Beyuz (SK, Bratislava; producent/DJ, world music a hip-hop) – 11. 7., 12:45–13:45, Curious City 18+.
  - `000125` Chichi-Chuchu (SK; DJský set Moniky, dříve Chick&Tin, Snowdrop a 6 Divas) – 11. 7., 16:30–17:30, Ayvens Roller Disco.
  - `000126` Spectakuläre Paula (SK; DJ alter ego Triplpí) – 11. 7., 19:00–20:00, Ayvens Roller Disco.
  - `000127` #zlomenyskejter (SK, Bratislava; DJ Grešško, alias #brokenskater) – 11. 7., 21:30–22:30, Ayvens Roller Disco.
  - `000128` DJ Džbán (SK; world music DJ set) – 12. 7., 00:00–01:00, Ayvens Roller Disco.
  - `000129` DJ Pupišta & Nuts (SK; jednorázový set k 30. výročí Pohody) – 11. 7., 14:00–15:00, Ayvens Roller Disco.
- Profily jsou vedeny jako samostatné hudební projekty, soubory nebo DJ sety podle skutečné povahy vystoupení; nevytvářel jsem z jednorázových DJ setů fiktivní kapely.
- Zdroje: https://www.pohodafestival.sk/en/timeline/saturday ; https://www.pohodafestival.sk/en/artist/sancta ; https://www.pohodafestival.sk/en/artist/dalyb ; https://www.pohodafestival.sk/en/artist/ultrazvuk ; https://www.pohodafestival.sk/en/artist/rudeboys-radio ; https://www.pohodafestival.sk/en/artist/pohoda-drumatique30-gabanna-b2b-galagha ; https://www.pohodafestival.sk/en/artist/pohoda-drumatique30-ke3n-b2b-subtension ; https://www.pohodafestival.sk/en/artist/kesaj-tchave ; https://www.lfo.sk/beyuz ; https://www.pohodafestival.sk/en/artist/pohoda-teasm-djs-chichi-chuchu-eclectic-dj-set ; https://www.pohodafestival.sk/en/artist/pohoda-teasm-djs-spectakulaere-paula ; https://www.pohodafestival.sk/en/artist/21-30-22-30-pohoda-teasm-djs-zlomenyskejter ; https://www.pohodafestival.sk/sk/artist/dj-dzban ; https://www.pohodafestival.sk/en/artist/pohoda-teasm-djs-dj-pupista-nuts
- Další úkol: dokončit zbylé sobotní hudební účinkující a vyjasnit ZUŠ Karola Pádivého: Trenčín dolinečka, Tepláreň kabaret, Komorný orchester mesta Trenčín, Funny Fellows, dále zahraniční účinkující. Poté projít pátek, čtvrtek a středeční Extra Day.
- Aktuální stav: 129 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000130`, venue `000033`, event `000049`. Produkční import nebyl proveden.


### Pohoda 2026 – další rozšíření úplného programu

- Event `000048` byl rozšířen z 47 na **55 evidovaných účinkujících**.
- Nově založené profily a vazby podle oficiálních profilů a časových os:
  - `000130` Komorný orchester mesta Trenčín – pátek 10. 7., 14:00–15:00, Zlatý Bažant Stage. Orchestr působí přibližně od roku 1990; oficiální profil popisuje 36letou historii a amatérské hudebníky z Trenčína a okolí.
  - `000131` Lúčnica – pátek 10. 7., 22:45–23:45, Orange Stage. Samostatný slovenský umělecký soubor založený roku 1948; na Pohodě vystoupil s tanečním souborem, orchestrem a pěveckou skupinou.
  - `000132` Meowlau – pátek 10. 7., 15:15–16:15, Aréna Slovenskej sporiteľne. Sólový projekt Laury Jaškovej; debutové album `Kvety` vyšlo v únoru 2026.
  - `000133` Kristie Kardio – pátek 10. 7., 03:00–04:45, ESET Science Aréna. Bratislavská techno DJka a producentka aktivní od roku 2017. Její techno identita je oddělena od projektu Blue Mental (`000105`).
  - `000134` Štefan Štec – pátek 10. 7., 17:45–18:45, Café Kušnierik. Slovenský zpěvák současné rusínské hudby, spolupracující s kapelou Fajta.
  - `000135` HUMAN WAVE – čtvrtek 9. 7., 00:15–01:15, Garáž (kalendářní datum 10. 7.). Site-specific hudební formace konceptuálního projektu; profil uvádí mimo jiné Kristie Kardio, Dominika Proka, Tomo Michalčáka a Petera Radkoffa.
  - `000136` KILL YOUR RAP IDOLS – čtvrtek 9. 7., 21:15–22:15, Aréna Slovenskej sporiteľne. Projektová spolupráce založená roku 2024; oficiální sestavu tvoří Berlin Manson, Temný Rudo, FVCK_KVLT, Edúv Syn a Dušan Vlk. Vede se jako samostatný koncertní projekt.
  - `000137` Jimmy Pé – afterparty po koncertu The Cure Extra Day, 9. 7., 00:00–02:00, Curious City 18+.
- Založeny source záznamy, aktualizovány slovenské indexy H/J/K/L/M/S, event a čítače. Všechny nové účasti zůstávají `announced` bez individuálního post-event potvrzení.
- Zdroje: https://www.pohodafestival.sk/en/artist/komorny-orchester-mesta-trencin ; https://www.pohodafestival.sk/sk/artist/lucnica ; https://www.pohodafestival.sk/en/artist/meowlau ; https://www.pohodafestival.sk/en/artist/kristie-kardio ; https://www.pohodafestival.sk/en/artist/stefan-stec ; https://www.pohodafestival.sk/index.php/en/artist/human-wave-site-specific-na-garazi ; https://www.pohodafestival.sk/en/artist/kill-your-rap-idols ; https://www.pohodafestival.sk/sk/artist/jimmy-pe ; https://www.pohodafestival.sk/en/timeline/wednesday ; https://www.pohodafestival.sk/en/timeline/thursday ; https://www.pohodafestival.sk/en/timeline/friday
- Aktuální čítače: 137 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000138`, venue `000033`, event `000049`. Produkční import nebyl proveden.


### Pohoda 2026 – čtvrtek/pátek, další projekty a DJ program

- Event `000048` byl rozšířen z 55 na **62 evidovaných účinkujících**.
- Nové profily a vazby podle oficiálních profilů a časových os:
  - `000138` DJ GÄP – čtvrtek 9. 7., 21:15–22:15, Curious City 18+; bratislavský producent, jehož EP `Burning Brakes` vyšlo v roce 2022.
  - `000139` Regis B2B Loktibrada – pátek 10. 7., 01:10–02:10, Aréna Slovenskej sporiteľne.
  - `000140` James Ruskin B2B TOKY – pátek 10. 7., 02:10–03:10, Aréna Slovenskej sporiteľne.
  - `000141` Takaaki Itoh B2B The Outsiders – pátek 10. 7., 03:10–04:00, Aréna Slovenskej sporiteľne; The Outsiders je projekt bratislavského producenta Petera Strakoše (DJ HU).
  - `000142` DJ Boss B2B Peal – pátek 10. 7., 04:00–04:50, Aréna Slovenskej sporiteľne.
  - `000143` Júlia Kozáková – Manuša II – čtvrtek 9. 7., 16:15–17:15, Orange Stage; profil projektu eviduje alba `Manuša` (2022) a `Manuša II` (2025).
  - `000144` DFS Radosť – pátek 10. 7., 17:45–18:45, Albatros Family Park; dětský folklorní soubor z Trenčína, založený roku 1974.
- Čtyři B2B sety Palicavonzvreca x Pohoda jsou vedeny jako samostatné programové projekty; jednotliví účinkující nejsou sloučeni do společné identity. Všechny účasti zůstávají `announced`.
- Zdroje: https://www.pohodafestival.sk/en/artist/dj-gap ; https://www.pohodafestival.sk/en/artist/palicavonzvreca-pohoda-regis-b2b-loktibrada ; https://www.pohodafestival.sk/en/artist/palicavonzvreca-pohoda-james-ruskin-b2b-toky ; https://www.pohodafestival.sk/en/artist/palicavonzvreca-pohoda-takaaki-itoh-b2b-the-outsiders ; https://www.pohodafestival.sk/en/artist/palicavonzvreca-pohoda-djboss-b2b-peal ; https://www.pohodafestival.sk/en/artist/julia-kozakova ; https://www.pohodafestival.sk/sk/artist/dfs-radost ; https://www.pohodafestival.sk/en/timeline/thursday ; https://www.pohodafestival.sk/en/timeline/friday
- Aktuální čítače: 144 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000145`. Produkční import nebyl proveden.


### Pohoda 2026 – doplnění kapel, DJ setů a doprovodných hudebních projektů

- Event `000048` nyní obsahuje **88 účastí / programových slotů**; opakovaná vystoupení jedné kapely jsou vedena opakovaně pod stejným ID, nikoli jako duplicitní profily.
- Nové profily `000145–000160`:
  - `000145` Bazzookas (NL) – devět samostatných autobusových setů od středečního Extra Day do soboty, včetně zvláštního vystoupení.
  - `000146` Funny Fellows (SK) – roamingová vystoupení ve veteránu Barkas; oficiální profil neuvádí pevný rozpis, proto nejsou domýšleny konkrétní časy.
  - `000147` Mimóza DJ set – Jana Kovalčíková a Lenka Libjaková; pátek 10:15–11:15 a 12:45–13:45, Curious City 18+.
  - `000148` Lixx – slovenský drum’n’bass DJ; pátek 22:45–23:45, Curious City 18+.
  - `000149` C:rcle – slovenská DnB DJka a producentka; sobota 01:15–03:00, Curious City 18+.
  - `000150` SJU – slovenská alternativní popová performerka; pátek 17:45–18:45, Curious City 18+.
  - `000151` ADONXS – slovenský popový zpěvák; pátek 20:15–21:15, Curious City 18+.
  - `000152` Tepláreň kabaret – bratislavský queer kabaretní projekt; pátek 24:00–01:00, ESET Science Aréna.
  - `000153` Eva Šušková a hostia: Nesieme pokoj k vám – participativní hudební koncert s AZZP Trenčín a dětmi Superar; pátek 12:45–13:45, Albatros Family Park.
  - `000154` Spojené spevácke zbory ZUŠ Karola Pádivého (OSMINKY a VOICEANA) – dvě programové varianty `Cez hory a doly` a `Trenčín dolinečka` pod jednou identitou. První program nemá v dostupném oficiálním rozpisu doložený čas; druhý je v sobotu 12:45–13:45 v Albatros Family Parku.
  - `000155` DJ Mahatma – pátek 14:00–15:00, Ayvens Roller Disco.
  - `000156` Dabako – pátek 16:30–17:30, Ayvens Roller Disco; pseudonym ponechán bez odhadu civilní identity.
  - `000157` DJ Vondra – pátek 19:00–20:00, Ayvens Roller Disco.
  - `000158` Ján ¡Vamos! Komenský – pátek 21:30–22:30, Ayvens Roller Disco; bez dalších biografických údajů, které oficiální harmonogram neuvádí.
  - `000159` Gabstronomy Selection Limited Edition XXL – Gabriel „Gabstro“ Sebő; sobota 00:00–01:00, Ayvens Roller Disco.
  - `000160` Laci Strike: COUNTDOWN Video DJ set – čtvrtek 00:15–02:15, Curious City 18+ (kalendářní datum 10. 7.).
- Založeny samostatné zdrojové záznamy, aktualizovány indexy SK A/C/D/E/F/G/J/L/M/S/T a NL B. Všechny účasti zůstávají `announced`.
- Zdroje: https://www.pohodafestival.sk/en/artist/bazzookas ; https://www.pohodafestival.sk/index.php/en/artist/funny-fellows ; https://www.pohodafestival.sk/sk/artist/mimoza-dj-set ; https://www.pohodafestival.sk/index.php/en/artist/lixx ; https://www.pohodafestival.sk/en/artist/circle ; https://www.pohodafestival.sk/en/artist/sju ; https://www.pohodafestival.sk/sk/artist/adonxs ; https://www.pohodafestival.sk/sk/artist/teplaren-kabaret ; https://www.pohodafestival.sk/sk/artist/eva-suskova-a-hostia-nesieme-pokoj-k-vam ; https://www.pohodafestival.sk/en/artist/cez-hory-a-doly-so-zus-karola-padiveho ; https://www.pohodafestival.sk/sk/artist/trencin-dolinecka ; https://www.pohodafestival.sk/en/artist/pohoda-teasm-djs-dj-mahatma ; https://www.pohodafestival.sk/en/artist/pohoda-teasm-djs-dabako-svet-je-krajsi-ked-sa-blysti ; https://www.pohodafestival.sk/sk/artist/pohoda-team-djs-dj-vondra ; https://www.pohodafestival.sk/index.php/en/artist/pohoda-teasm-djs-gabstronomy-selection-limited-edition-xxl ; https://www.pohodafestival.sk/index.php/en/artist/countdown-by-laci-strike
- Aktuální čítače: 160 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000161`. Produkční import nebyl proveden.


### Pohoda 2026 – zahraniční účinkující, část 1

- Event `000048` rozšířen o 14 zahraničních účinkujících; jejich profily jsou evidenční, bez rekurzivního výzkumu zahraničních koncertních sítí.
  - `000161` The Cure (GB) – 8. 7., 21:30–23:45, ESET Stage.
  - `000162` The Twilight Sad (GB) – 8. 7., 19:00–19:45, ESET Stage.
  - `000163` Just Mustard (IE) – 8. 7., 18:00–18:30, ESET Stage.
  - `000164` IDLES (GB) – 9. 7., 19:45–21:00, Zlatý Bažant Stage; britský punk/post-punk z Bristolu.
  - `000165` Gorillaz (GB) – 9. 7., 22:30–00:00, Zlatý Bažant Stage.
  - `000166` Maruja (GB) – 9. 7., 18:45–19:45, Aréna Slovenskej sporiteľne.
  - `000167` KOIKOI (RS) – 10. 7., 22:45–23:45, Café Kušnierik.
  - `000168` Tramhaus (NL) – 10. 7., 20:15–21:15, Café Kušnierik; post-hardcore/punk z Rotterdamu.
  - `000169` Turtle Island (JP) – 11. 7., 15:15–16:15, Orange Stage; japonský tribal punk orchestra.
  - `000170` Kae Tempest (GB) – 11. 7., 17:45–18:45, Orange Stage.
  - `000171` Boko Yout (SE) – 11. 7., 17:45–18:45, Aréna Slovenskej sporiteľne; Afro-Grunge/punk-funk.
  - `000172` Yuki Chiba (JP) – 11. 7., 22:45–23:45, Aréna Slovenskej sporiteľne.
  - `000173` LTJ Bukem (GB) – 12. 7., 01:15–02:30, Aréna Slovenskej sporiteľne.
  - `000174` Luisa Almaguer (MX) – 11. 7., 16:30–17:30, EUrópa Stage.
- Založeny source záznamy a indexy pro země GB, IE, RS, NL, JP, SE a MX. Zahraniční účinkující jsou pouze evidováni jako účastníci Pohody; rekurze se na ně nevztahuje. Všechny účasti zůstávají `announced`.
- Zdroje: https://www.pohodafestival.sk/en/artist/the-cure ; https://www.pohodafestival.sk/en/artist/the-twilight-sad ; https://www.pohodafestival.sk/index.php/en/artist/just-mustard-2026 ; https://www.pohodafestival.sk/en/artist/idles ; https://www.pohodafestival.sk/en/artist/gorillaz ; https://www.pohodafestival.sk/en/artist/maruja ; https://www.pohodafestival.sk/sk/artist/koikoi ; https://www.pohodafestival.sk/sk/artist/tramhaus ; https://www.pohodafestival.sk/index.php/en/artist/turtle-island ; https://www.pohodafestival.sk/en/artist/kae-tempest ; https://www.pohodafestival.sk/en/artist/boko-yout ; https://www.pohodafestival.sk/en/artist/yuki-chiba ; https://www.pohodafestival.sk/en/artist/ltj-bukem ; https://www.pohodafestival.sk/index.php/en/artist/luisa-almaguer
- Aktuální čítače: 174 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000175`. Produkční import nebyl proveden.


### Pohoda 2026 – zahraniční účinkující, část 2

- Event `000048` rozšířen o dalších 10 zahraničních účinkujících:
  - `000175` Fat Dog (GB) – pátek 10. 7., 16:30–17:30, Zlatý Bažant Stage.
  - `000176` Baxter Dury (GB) – pátek 10. 7., 19:00–20:00, Zlatý Bažant Stage.
  - `000177` Lykke Li (SE) – pátek 10. 7., 21:30–22:30, Zlatý Bažant Stage.
  - `000178` Denzel Curry (US) – sobota 11. 7., 00:00–01:00, Zlatý Bažant Stage.
  - `000179` Fanfare Ciocărlia (RO) – pátek 10. 7., 12:45–13:45, Orange Stage.
  - `000180` Annie & The Caldwells (US) – pátek 10. 7., 17:45–18:45, Orange Stage.
  - `000181` Adrian Quesada’s Trio Asesino (US) – pátek 10. 7., 20:15–21:15, Orange Stage.
  - `000182` Tautumeitas (LV) – pátek 10. 7., 15:15–16:15, Café Kušnierik.
  - `000183` The Sophs (US) – pátek 10. 7., 19:00–20:00, ESET Science Aréna.
  - `000184` Pistamashina (BG) – pátek 10. 7., 21:30–22:30, ESET Science Aréna.
- Založeny source záznamy a indexy pro GB, SE, US, RO, LV a BG. Zahraniční profily slouží pouze k evidenci účasti; rekurzivní výzkum jejich koncertních sítí se neprovádí. Všechny účasti zůstávají `announced`.
- Zdroje: https://www.pohodafestival.sk/en/timeline/friday ; https://www.pohodafestival.sk/en/artist/lykke-li-2026 ; https://www.pohodafestival.sk/sk/artist/denzel-curry ; https://www.pohodafestival.sk/en/artist/fanfare-ciocarlia ; https://www.pohodafestival.sk/sk/artist/annie-and-the-caldwells ; https://www.pohodafestival.sk/index.php/en/artist/adrian-quesadas-trio-asesino ; https://www.pohodafestival.sk/en/artist/tautumeitas ; https://www.pohodafestival.sk/index.php/en/artist/the-sophs ; https://www.pohodafestival.sk/en/artist/pistamashina
- Aktuální čítače: 184 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000185`. Produkční import nebyl proveden.


### Pohoda 2026 – zahraniční účinkující, část 3 a opravy harmonogramu

- Event `000048` rozšířen o 23 profilů `000185–000207`:
  - `000185` The Prodigy (GB) – 12. 7., 00:00–01:20, Zlatý Bažant Stage.
  - `000186` EN:VY B2B Molecular (AT/PT) – 12. 7., 02:30–03:30, Aréna Slovenskej sporiteľne.
  - `000187` Native James (GB) – 11. 7., 19:00–20:00, ESET Science Aréna.
  - `000188` MUOVIPUSSI (FI) – 11. 7., 21:30–22:30, ESET Science Aréna.
  - `000189` SHERELLE A/V Show (GB) – 12. 7., 00:00–01:00, ESET Science Aréna.
  - `000190` Panjabi Hit Squad (GB) – 11. 7., 22:45–23:45, Curious City 18+.
  - `000191` INSO-Lviv Orchestra (UA) – 11. 7., 14:00–15:00, Zlatý Bažant Stage.
  - `000192` Emilíana Torrini (IS) – 11. 7., 19:00–20:00, Zlatý Bažant Stage.
  - `000193` Kalush Orchestra (UA) – 9. 7., 15:00–16:00, Zlatý Bažant Stage.
  - `000194` Alina Pash (UA) – 9. 7., 18:45–19:45, Orange Stage.
  - `000195` Aldous Harding (NZ) – 9. 7., 21:15–22:15, Orange Stage.
  - `000196` Sofia Kourtesis (PE) – 10. 7., 00:15–02:00, Orange Stage.
  - `000197` Daria Kolosova (UA) – původně oznámený slot 10. 7., 00:15–02:00, Aréna; **zrušeno ze zdravotních důvodů**.
  - `000198` sim0ne (GB) – aktualizovaný slot 10. 7., 00:15–02:00, Aréna; převzala původní čas Darii Kolosové.
  - `000199` Miklei (UA) – 10. 7., 02:00–04:00, Aréna; doplněna do aktualizovaného programu po zrušení Darii Kolosové.
  - `000200` Stereo Tourist (UA) – 10. 7., 00:15–02:15, ESET Science Aréna.
  - `000201` Hiroko Yamamura (US) – 9. 7., 00:00–02:00, Aréna.
  - `000202` Iglooghost (GB) – 11. 7., 01:30–03:00, ESET Science Aréna.
  - `000203` Penguin Cafe (GB) – 11. 7., 00:00–01:00, EUrópa Stage.
  - `000204` Hildur Guðnadóttir (IS) – 10. 7., 21:30–22:30, EUrópa Stage.
  - `000205` Apashe & Brass Orchestra (BE-CA) – 10. 7., 22:45–23:45, Aréna.
  - `000206` YUKO (UA) – 11. 7., 21:30–22:30, EUrópa Stage.
  - `000207` Hyphen Dash (UA) – 10. 7., 16:30–17:30, EUrópa Stage.
- Důležitá oprava: oficiální aktualizace z 9. 7. 2026 uvádí, že Daria Kolosova nevystoupí ze zdravotních důvodů. Její původní čas 00:15–02:00 převzala sim0ne; Miklei byla přidána na 02:00–04:00. Daria je v eventu vedena jako `cancelled`, nikoli jako odehraná. Oznámení: https://www.pohodafestival.sk/en/news/miklei-joins-the-late-night-programme-at-the-slovenska-sporitelna-arena
- Opraveny také časy podle aktuální oficiální sobotní osy: Stroon `000107` na 16:30–17:30 a Vesnu `000108` na 01:30–03:00. Native James, MUOVIPUSSI a SHERELLE byly zapsány do skutečných slotů 19:00, 21:30 a 00:00.
- Zdroje: https://www.pohodafestival.sk/en/artist/the-prodigy-2026 ; https://www.pohodafestival.sk/en/artist/drumatique-envy-molecular ; https://www.pohodafestival.sk/sk/artist/native-james ; https://www.pohodafestival.sk/index.php/en/artist/muovipussi ; https://www.pohodafestival.sk/en/artist/sherelle-av-show ; https://www.pohodafestival.sk/en/artist/panjabi-hit-squad ; https://www.pohodafestival.sk/en/artist/inso-lviv-orchestra ; https://www.pohodafestival.sk/en/artist/emiliana-torrini ; https://www.pohodafestival.sk/index.php/en/artist/kalush-orchestra ; https://www.pohodafestival.sk/en/artist/alina-pash ; https://www.pohodafestival.sk/en/artist/aldous-harding ; https://www.pohodafestival.sk/sk/artist/sofia-kourtesis ; https://www.pohodafestival.sk/en/news/techno-queen-daria-kolosova-heads-to-pohoda-2026 ; https://www.pohodafestival.sk/en/artist/sim0ne ; https://www.pohodafestival.sk/en/artist/miklei-2026 ; https://www.pohodafestival.sk/en/timeline/thursday ; https://www.pohodafestival.sk/en/artist/hiroko-yamamura ; https://www.pohodafestival.sk/index.php/en/artist/iglooghost ; https://www.pohodafestival.sk/en/news/the-unique-penguin-cafe-as-a-tribute-to-penguin-cafe-orchestra-at-pohoda-2026 ; https://www.pohodafestival.sk/sk/artist/hildur-gudjnadottir ; https://www.pohodafestival.sk/en/artist/apashe-brass-orchestra ; https://www.pohodafestival.sk/en/artist/yuko ; https://www.pohodafestival.sk/en/artist/hyphen-dash
- Aktuální čítače: 207 kapel/interpretů, 32 míst, 48 akcí, 2 turné; další ID band `000208`. Produkční import nebyl proveden.


### Pohoda 2026 – poslední zjištěné položky z oficiálního seznamu

- `000208` MC FAVA (DE) – samostatný profil německého drum’n’bass MC; v programu je hostitelem noci Drumatique 30, zejména během Gabanna B2B Galagha. Event eviduje hostující účast 12. 7., 03:30–04:10, Aréna Slovenskej sporiteľne.
- `000209` Ještě jsme se nedohodli (CZ, Brno) – alternativní kapela založená roku 1980. Na Pohodě 10. 7., 17:45–18:45, Literárny stan Martinus odehrála koncert věnovaný Lence Zogatové.
- `000210` Denis Bango hrá Fvck_Kvlt (SK, Trnava) – samostatný klavírní koncert 8. 7., 20:15–21:00, ESET Stage. Původní obecný záznam `FVCK_KvLT` byl nahrazen přesným oficiálním názvem sólového vystoupení; repertoár zahrnoval tvorbu Fvck_Kvlt, The Wilderness a nevydané klavírní skladby.
- `000211` Emma-Jean Thackray (GB) – multiinstrumentalistka a producentka propojující jazz, grunge, funk a pop; pátek 10. 7., 19:00–20:00, EUrópa Stage. Alba `Yellow` (2021) a `Weirdo` (2025).
- Založeny source záznamy, aktualizován index SK D a vytvořeny indexy DE M, CZ J a GB E. Počet profilů 211, zdrojů 306. Všechny účasti zůstávají `announced`.
- Zdroje: https://www.pohodafestival.sk/en/artist/pohoda-drumatique30-mc-fava ; https://www.pohodafestival.sk/en/artist/jeste-jsme-se-nedohodli-koncert-pre-zogatku ; https://www.pohodafestival.sk/en/artist/fvck-kvlt-2026 ; https://www.pohodafestival.sk/en/artist/emma-jean-thackray


### Oprava struktury profilů po rozšíření Pohody 2026

- Zjištěno, že nové profily `000145–000211` byly omylem uloženy do složek podle země místo do existující struktury `json/band/<počáteční-písmeno>/`.
- Všech `71` chybných umístění bylo opraveno přesunem blobů bez změny obsahu profilů; staré kopie v zemských složkách byly odstraněny.
- Znovu sestaveno `89` indexů kapel ze skutečných souborů. Indexy nyní ukazují na relativní cesty `band/<letter>/<id>_<country>_<slug>.json`.
- ID, počty kapel, zdrojů, akcí a míst se nemění. Žádný import do produkce.


### RozpoR – 5. 12. 2026, Klub Lúč: zrušený benefit a nová akce

- Založeno místo `000033` Klub Lúč, Trenčín. Aktuální klubový profil k 9. 11. 2026 potvrzuje adresu `Kniežaťa Pribinu 197, Trenčín` a GPS `48.8942529, 18.0366809`. Jiný obchodní katalog uvádí alternativní adresu Mierové námestie 17; jako aktuální je zatím použita novější karta místa Darkzin.
- Event `000049` – `Mikulášsky benefit pre ultras Ľvov 2026`, 5. 12. 2026 od 19:00, Klub Lúč. Archiv Darkzin (stav k 29. 10. 2026) jej označuje `ZRUŠENO`. Původní lineup: RozpoR, Adacta, Crossczech, Munícia, Remdik, Kompromitacja. Všech šest účastí je `cancelled`. Důvod zrušení archiv neuvádí.
- Event `000050` – `Mikulášsky benefit pre kamarátov z Ľvova 2026`, 5. 12. 2026 od 19:00, stejné místo. Nový lineup: Non Serviam (PL), Skacowani (PL), Kompromitacja (PL), Rumaska (SK), Saprophyte (SK), Minimálna Trvanlivosť (SK), Prinz von Sternberk (SK). K 3. 12. 2026 jde o budoucí akci, účasti jsou `announced`.
- Klub Lúč uvádí původní zrušenou a novou plánovanou akci vedle sebe ve stejný den a na stejném místě. Přímé prohlášení pořadatele, že nová akce formálně nahradila původní, nebylo nalezeno; v datech je proto vedena opatrná návaznost, nikoli jistá náhrada. Kompromitacija je společná oběma line-upům.
- Nové profily: `000212` Crossczech (CZ), `000213` Remdik (SK), `000214` Kompromitacija (PL), `000215` Non Serviam (PL), `000216` Skacowani (PL), `000217` Rumaska (SK), `000218` Saprophyte (SK), `000219` Minimálna Trvanlivosť (SK), `000220` Prinz von Sternberk (SK). Profily jsou konzervativní: kde archivní zdroj neuvádí biografii, není doplňována domněnka.
- Zdroje: https://buyer-api.darkzin.cz/seznam-novych-akci/mikulassky-benefit-pre-ultras-lvov-2026/ ; https://buyer-api.darkzin.cz/seznam-novych-akci/mikulassky-benefit-pre-kamaratov-z-lvova-2026/ ; https://buyer-api.darkzin.cz/kluby-slovensko/klub-luc/ ; https://www.facebook.com/events/2053251932127108/ ; https://www.facebook.com/events/2115471775708277/ ; https://klubluc.sk/
- Čítače: 220 kapel/interpretů, 33 míst, 50 akcí, 318 zdrojů; další ID band `000221`, venue `000034`, event `000051`. Produkční import nebyl proveden.


### RozpoR – rekurzivní větev, hloubka 3–4

- Z přímé větve RozpoR byly rozšířeny další koncerty jeho lokálních spoluúčinkujících. Přidány eventy `000051–000056`:
  - `000051` Adacta + Remdik + Tvoi Postoi – 4. 12. 2026, 19:00, Collosseum Košice. Budoucí koncert, účasti announced.
  - `000052` Vydrapená Bužírka Punk System + Saprophyte – 3. 12. 2026, 20:00, Stromoradie Prešov. **Zrušeno** kvůli dalšímu úrazu nohy nejmenovaného člena VBPS. Nejbližší tři termíny VBPS se přesouvají na rok 2027; Saprophyte nebude součástí náhradního termínu a připravuje vlastní jarní koncert 2027. Žádná náhradní kapela za Saprophyte nebyla oznámena.
  - `000053` Remdik + Pakosteň + Rozruch + Denim + 29. August – 7. 5. 2026, Kabinet Múz Brno. Full Moon report z 9. 5. potvrzuje skutečná vystoupení všech pěti kapel.
  - `000054` Fotbal proti rasismu 2026 (vol. 18) – 15.–16. 5. 2026, areál Na Kuši, Rohozná. Zapsán kompletní line-up a rozpis. Lakka odpadla bez uvedeného důvodu; Zlobivý holky se objevují ve finálním programu, přímá náhrada není výslovně potvrzena. Drużyna je uvedena u fotbalového hřiště, nikoli na hudební scéně, proto je vedena jako participant.
  - `000055` Rumaska + The Plan C – 10. 10. 2026, 20:30, Furmanka Námestovo. Záznam pozvánky; bez post-event potvrzení zůstávají kapely announced.
  - `000056` Punk Night Rebels – 21. 2. 2026, 18:00, Piváreň Nové Korzo Ružomberok. Line-up Punkreas, Munícia, Rozruch, RRor a Zločin podle oficiálního městského programu; bez post-event reportu jsou účasti announced.
- Nové profily `000221–000244`: Pakosteň (SK), Rozruch (CZ), Denim (AT), 29. August (SK), Bumbrle (CZ), Skiplife (CZ), Faüst (CZ), Plastika (HR), PΞB (DE), Drużyna (PL), Přemysl Soráč (CZ), Pivoňka (CZ), Temný Rudo (SK), HrrHrrrrHrr (CZ), Zaffer 9 (CZ), Beritan (DE), Brvdboi (CZ), Zlobivý holky (CZ), Lakka (XX – identita a původ neověřeny), The Plan C (SK), Punkreas (SK), RRor (SK), Zločin (SK), RaveBoy (XX – identita a původ neověřeny).
- Nová místa `000034–000038`: Collosseum Košice (GPS 48.720165, 21.25385), Stromoradie Prešov, Furmanka Námestovo, Piváreň Nové Korzo Ružomberok (GPS 49.08133, 19.30562) a areál Na Kuši Rohozná.
- Aktuální dosažená hloubka: 4 hrany od RozpoR. Pátá hrana zůstává otevřená; další krok je dohledat další koncerty a spoluúčinkující nových českých/slovenských kapel. Zahraniční kapely se nerekurzují.
- Zdroje: https://collaborate.darkzin.cz/seznam-novych-akci/adacta-remdik-tvoi-postoi-kosice-2026/ ; https://www.ticketlive.sk/sk/event/vydrapena-buzirka-punk-system-presov-03-12-2026 ; https://vstopnice.subart.si/sk/ ; https://www.fullmoonzine.cz/remdik-pakosten-rozruch-denim-29-august-7-5-2026-kabinet-muz-brno/ ; https://www.darkzin.cz/archiv-probehlych-akci/fotbal-proti-rasismu-2026-vol-18-/ ; https://post.darkzin.cz/festivaly/fotbal-proti-rasismu-2026-vol-18-report/ ; https://happeningnext.com/event/rumaska-the-plan-c-10okt%C3%B3ber-2026-eid3a0e5vmdnx ; https://www.ruzomberok.sk/podujatia/punk-night-rebels/
- Čítače: 244 kapel/interpretů, 38 míst, 56 akcí, 353 zdrojů; další ID band `000245`, venue `000039`, event `000057`. Produkční import nebyl proveden.


### RozpoR – dosažena hloubka 5 hran

- Pátá hrana byla ověřena na pěti navazujících větvích:
  - RozpoR → zrušený benefit 000049 → Remdik → koncert 000053 → Pakosteň → koncert 000057 (Subzero, Praha).
  - RozpoR → zrušený benefit 000049 → Remdik → koncert 000053 → Rozruch → koncert 000058 (NOISE Bar, Bohuslavice nad Metují).
  - RozpoR → zrušený benefit 000049 → Munícia → Punk Night Rebels 000056 → Zlobivý holky → Bajkazyl sabat 000059 (Kabinet Múz, Brno).
  - RozpoR → nový benefit 000050 → Rumaska → koncert 000055 → The Plan C → koncert 000060 (KC Kláštor, Rožňava).
  - RozpoR → nový benefit 000050 → Rumaska → koncert 000055 → The Plan C → koncert 000061 (Fläk Klubový pľac, Liptovský Mikuláš).
- Event `000057`: Otras, Chevallier Skrog, Bahratal a Pakosteň – křest splitu Tschechen Schweine / Spevy Smutných Lotrov, Subzero Praha, 25. 9. 2026. Metalopolis fotogalerie potvrzuje odehrání všech čtyř kapel.
- Event `000058`: The Vile, Zeměžluč, Out of Control a Rozruch – NOISE Bar, Bohuslavice nad Metují, 28. 8. 2026. Pozvánka uvádí všechny čtyři; pozdější archiv místa jen The Vile a Zeměžluč. Bez dokladu o zrušení zůstávají Out of Control a Rozruch announced.
- Event `000059`: Bajkazyl sabat – Zaffer 9, Strachkvas, Zlobivý holky, Kabinet Múz Brno, 4. 9. 2026, začátek 19:00.
- Event `000060`: The Plan C / Causa Motiva / DℲ, KC Kláštor Rožňava, 18. 7. 2026. Capeet uvádí všechny tři; oficiální web místa potvrzuje The Plan C. Ostatní dvě účasti zůstávají announced.
- Event `000061`: NIE A, NIE B... – The Plan C, Odtál Potál 161, The Blots, Fläk Klubový pľac Liptovský Mikuláš, 21. 11. 2026, 20:00–23:59.
- Nové profily `000245–000254`: Otras (SK), Chevallier Skrog (CZ), Bahratal (CZ), The Vile (GB), Zeměžluč (CZ), Strachkvas (CZ), Causa Motiva (SK), DℲ (XX – původ neověřen), Odtál Potál 161 (SK), The Blots (SK).
- Oprava profilu `000221` Pakosteň: Radio Wave potvrzuje, že jde o pražskou českou kapelu založenou kolem roku 2020; její texty jsou často slovensky. Profil, soubor a index byly převedeny z SK na CZ, doplněna alba `Živý bič` (2021), `Tschechen Schweine` (split, 2026) a `Spevy smutných lotrov` (2026); opraveny eventové vazby.
- Nová místa `000039–000042`: Subzero Praha (Nádražní 349/3), NOISE Bar Bohuslavice nad Metují (GPS 50.3143228, 16.0882193), KC Kláštor Rožňava (Betliarska 74/2) a Fläk Klubový pľac Liptovský Mikuláš (1. mája 709).
- Dosažena hloubka 5; další výzkum může pokračovat po jiných větvích RozpoR, ale nesmí překročit 5 hran.
- Zdroje: https://hapsy.co/es/e/otras-chevallier ; https://www.metalopolis.net/Gallery/269/PAKOSTEN-BAHRATAL-OTRAS-CHEVALLIER-SKROG-Praha-Subzero-25-zari-2026/ ; https://www.fobiazine.net/article/14869/tschechen-schweine-otras-chevallier-skrog-bahratal-pakosten ; https://vikendo.cz/events/the-vile-hc-punk-uk-s-cleny-varukers-broken-bones-discharge-a-dalsi-zemezluc-out-of-control-rozruch ; https://www.kabinetmuz.cz/program/2026-09-04-bajkazyl-slavi-narozky ; https://www.capeet.com/gigs_list_SK_2026.html ; https://www.mikulas.sk/kalendar-podujati/pl/sk/en/en/?event=17516 ; https://wave.rozhlas.cz/moje-zima-nikdy-nekonci-vzduchem-zasvihal-zivy-bic-kapely-pakosten-8756278
- Čítače: 254 kapel/interpretů, 42 míst, 61 akcí, 354 zdrojových souborů; další ID band `000255`, venue `000043`, event `000062`. Produkční import nebyl proveden.


### RozpoR – další přímé koncerty 2026

- `000062` Zputnik & RozpoR – 14. 3. 2026, Kamina boat, Praha. Darkzin uvádí začátek 19:00; Festivaly.eu uvádí projekci Zputnik reels 20:15, Zputnik 21:00 a RozpoR 22:15.
- `000063` Pivnica & RozpoR & Nä – 10. 4. 2026, 20:00, BarBar Zvolen. PUNKGEN potvrzuje všechny tři slovenské kapely.
- `000064` Rozpor – Trnava – 11. 4. 2026, 10BAR Trnava. Archiv uvádí „a další...“, ale další jména ani přesný čas nejsou doloženy; nejsou domýšleny.
- `000065` DIY FEST 2026 – 2.–3. 5. 2026, CESTA – Ctiborův mlýn, Tábor. Kompletní hudební line-up a časy: RozpoR, Včera bylo pozdě, 0100, Ježíšovi pivo nelej, Pakosteň, Andrew McCubbin + Henry Hugo, Repelent SS a Adolpho Tramp. Divadelní program není veden jako kapela. Repelent SS byl předem označen jako zdravotně nejistý; konečný stav nebyl ověřen. Adolpho Tramp má plánovaný slot po půlnoci 3. 5.
- Nové profily `000255–000262`: Zputnik (CZ), Nä (SK), Včera bylo pozdě (CZ), 0100 (CZ), Ježíšovi pivo nelej (CZ/SK, původ nejednoznačný), Andrew McCubbin + Henry Hugo (AU), Repelent SS (CZ), Adolpho Tramp (CZ). Pivnica je propojena s již existujícím profilem `000058`.
- Nová místa `000043–000046`: Kamina boat Praha (GPS 50.0934658, 14.4264247), BarBar Zvolen (GPS 48.577687, 19.1269247), 10BAR Trnava (GPS 48.381887, 17.582521) a CESTA – Ctiborův mlýn Tábor.
- Čítače: 262 kapel/interpretů, 46 míst, 65 akcí, 370 zdrojových souborů; další ID band `000263`, venue `000047`, event `000066`. Produkční import nebyl proveden.


### RozpoR – přímé koncerty 2025, další festivalové vazby

- `000066` Winter Oi! Is Coming – 11. 1. 2025, 20:00, Futurum Music Bar Praha. Line-up: The Skinflicks (SK), The Analogs (PL), Berliner Weisse (DE), Začiatok konca (SK), RozpoR (SK).
- `000067` RozpoR + Rozruch + ASO-NAGA + Leptospirosy – 14. 2. 2025, 19:30–23:30, NOISE Bar, Bohuslavice nad Metují.
- `000068` Trenchtown gangsters párty vol. 5 – 15. 3. 2025, 19:00, Klub Lúč Trenčín. Line-up: Ginnungagap (CZ), V.V.Ú. (CZ), RozpoR (SK), Načo názov (SK), Skampararas (PL).
- `000069` Solidrones Fundraiser – 7. 5. 2025, Pink Whale Bratislava. Line-up: RozpoR, Adacta, Beton, Kanál; Citylife označuje akci jako punk/hardcore a Betonův poslední koncert na Slovensku.
- `000070` Alerta Alerta VII – 15.–16. 8. 2025, Wczasowa 49, Krzeczów, Polsko. Zapsán kompletní dvoudenní line-up a hodinový rozpis: Angstträger, Profesor Ulicy, Prorva, Lazy Class, Fate, Garbate Aniołki, Gestas, Bunkier, Rauss, Amunicja, RozpoR, Funeral Damage, Zerum, Schrottersburg, Deviated Instinct, Adacta a Autonoma Sound System (afterparty). Hapsy uvádí start 17:00, detailní rozpis začíná 16:00; zachovány jsou oba údaje.
- Nové profily `000263–000288`: The Skinflicks, The Analogs, Berliner Weisse, Začiatok konca, ASO-NAGA, Ginnungagap, V.V.Ú., Načo názov, Skampararas, Beton, Kanál, Angstträger, Profesor Ulicy, Prorva, Lazy Class, Fate, Garbate Aniołki, Gestas, Bunkier, Rauss, Amunicja, Funeral Damage, Zerum, Schrottersburg, Deviated Instinct a Autonoma Sound System. U nejednoznačných zahraničních jmen je země vedena jako XX, bez domýšlení a bez rekurze.
- Nová místa `000047–000049`: Futurum Music Bar Praha, Pink Whale Bratislava a Wczasowa 49 – Alerta Alerta, Krzeczów.
- Čítače: 288 kapel/interpretů, 49 míst, 70 akcí, 404 zdrojových souborů; další ID band `000289`, venue `000050`, event `000071`. Produkční import nebyl proveden.


### RozpoR – další podzimní vazby 2025

- `000071` Mecheche v.9 – 24. 10. 2025, 19:00, Bosorka, Banská Bystrica. Line-up RozpoR, Lutra, Sistem Erorr, Fajront. Varianta „Sistem Error“ se v některých zdrojích objevuje s jedním „r“; profil zachovává podobu Erorr z programu a uvádí alias.
- `000072` Klobucké Punkování II – 25. 10. 2025, KD Klobučan, Valašské Klobouky. Line-up Volant, Zputnik, RozpoR, Čertůf Punk, Uhol Dopadu. Oficiální město uvádí začátek 19:00, některé sekundární kalendáře 20:00.
- `000073` Benefit pre Vlka – 21. 11. 2025, 19:30, Mariatchi Nitra. Line-up RozpoR, Remdik, 29. August. Hapsy uvádí 18:00; PUNKGEN 19:30, rozdíl je zachován.
- `000074` Radikálne Ľudské Turné vol. 3 – 11.–14. 9. 2025, RozpoR + Paci Pac. Uloženo jako jediný event typu tour bez venue; oznámení popisuje osady na Spiši a Šariši, ale neuvádí úplný seznam zastávek. Samostatný `/tour/` soubor nevzniká.
- Nové profily `000289–000295`: Lutra (XX – původ neověřen), Sistem Erorr (SK), Fajront (SK), Volant (CZ), Čertůf Punk (CZ), Uhol Dopadu (SK), Paci Pac (SK).
- Nová místa `000050–000052`: Bosorka Banská Bystrica (Horná 4), KD Klobučan Valašské Klobouky (Masarykovo nám. 942) a Mariatchi Nitra (Mostná 35; GPS 48.3147246, 18.0859803).
- Vianočný punk 2025 zatím nepřidán: Hapsy uvádí 12. 12. 2025 v 18:30, profil RozpoR 13. 12. 2025 v 19:00 a místo není spolehlivě potvrzeno. Nezakládám duplicitní ani domnělou akci.
- Čítače: 295 kapel/interpretů, 52 míst, 74 akcí, 418 zdrojových souborů; další ID band `000296`, venue `000053`, event `000075`. Produkční import nebyl proveden.


### RozpoR – pátá hrana dalších místních kapel

- `000075` Punkáreň: Uhol Dopadu + Fire Your Boss + Echomaniac – 9. 10. 2026, 19:00, KC Hoffmann Žilina. Uhol Dopadu (Trenčín), Fire Your Boss (Bratislava), Echomaniac (Bratislava; slovensko-ukrajinský melodic hardcore).
- `000076` Letná Punkáreň – 8. 8. 2026, 18:00, Bike Kitchen – Cyklo Kuchyňa, Bratislava. Nekultura + Uhol Dopadu + Fire Your Boss + Echomaniac.
- `000077` Začiatok konca + Driák + Štamgasti + RROR – 12. 4. 2025, 20:00, 10BAR Trnava.
- `000078` !V.V.Ú. + Jednota Kolín + Synové výčepu – 11. 10. 2025, 20:00, Divadlo pod lampou Plzeň.
- `000079` !V.V.Ú. + Diazepam + Výblitek – 13. 2. 2026, 20:00, Falcon Club Klatovy.
- Nové profily `000296–000304`: Fire Your Boss (SK), Echomaniac (SK), Nekultura (SK), Driák (CZ), Štamgasti (CZ), Jednota Kolín (CZ), Synové výčepu (CZ), Diazepam (CZ), Výblitek (CZ). Profily Uhol Dopadu, Začiatok konca a !V.V.Ú. byly zároveň doplněny o ověřené údaje a diskografii.
- Nová místa `000053–000056`: KC Hoffmann Žilina (Národná 18), Bike Kitchen – Cyklo Kuchyňa Bratislava (Tyršovo nábrežie), Divadlo pod lampou Plzeň (Havířská 11) a Falcon Club Klatovy (Kpt. Jaroše 118).
- Čítače: 304 kapel/interpretů, 56 míst, 79 akcí, 436 zdrojových souborů; další ID band `000305`, venue `000057`, event `000080`. Produkční import nebyl proveden.


### RozpoR – pátá hrana přes Synové výčepu, Diazepam a Driák

- `000080` Synové výčepu – 27. 2. 2026, 20:00, Music Pub Club Všechromy, Všechromy 40, Strančice.
- `000081` Punk & Film Turné 2025: SPS + Driák – 6. 12. 2025, 20:00, Music Club Klondike, Pec pod Sněžkou 139.
- `000082` Diazepam + Scoff + Výblitek – 9. 5. 2025, 18:00, Rock Pub Bumerang, Plzeň, vstup 50 Kč.
- `000083` Diazepam + KT Bandits + Výblitek – 17. 5. 2025, 20:00, Bar u Kylla, Plzeň.
- Nové profily `000305–000307`: SPS (CZ), Scoff (CZ), KT Bandits (CZ). Profil Synové výčepu byl doplněn o historii a diskografii; profil Diazepam opraven na grunge/alternative rock podle regionálního profilu.
- Nová místa `000057–000060`: Music Pub Club Všechromy, Music Club Klondike Pec pod Sněžkou, Rock Pub Bumerang Plzeň a Bar u Kylla Plzeň.
- Čítače: 307 kapel/interpretů, 60 míst, 83 akcí, 447 zdrojových souborů; další ID band `000308`, venue `000061`, event `000084`. Produkční import nebyl proveden.
