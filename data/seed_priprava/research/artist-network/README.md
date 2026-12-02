# Artist Network – historický přehled propojené koncertní sítě

> **Stav výzkumu:** Tento soubor je pouze podpůrný archiv historických rešerší. Autoritativní aktuální stav a další krok jsou výhradně v `../../jsons/source/_research-progress.md`. Starší stavové hlavičky níže mohou být historické; při rozporu vždy platí JSON checkpoint.

> **Aktuální indexovací pravidla:** katalog používá výhradně oddělené typové indexy `_index_band.json`, `_index_event_YYYY.json` a `_index_venue.json` (číselná ID). Žádný společný `_index.json` se nepoužívá. Čítače jsou v `_counters.json`; zdrojové profily jsou vedené samostatně v `source/` a jejich vazby jsou uvedené přímo u entit. Nové číslované profily patří do `band/`, `event/` a `venue/`.

> **Aktuální výzkumná větev (2. 12. 2026):** ročníkový průchod 2022. Rok 2022 musí být kompletně dokončen a zkontrolován, teprve poté se přejde na 2021; stejný postup se opakuje pro každý další starší rok. Žádný rok se nesmí přeskočit. Hloubka výzkumu zůstává nejvýše 3 hrany.
>
> **Navazující pořadí:** dokončit všechny relevantní koncerty, festivaly, line-upy, kapely a místa roku 2022; následně 2021 a dále sestupně. Každý nový rok začíná až po uzavření předchozího.

> **Hloubka výzkumu:** Pro každý ročník platí limit nejvýše 3 doložené hrany. Historické profily kapel a míst zůstávají samostatné; žádné slučování bez důkazu.
>
> **Aktivní katalog:** typové indexy `_index_band.json`, `_index_event_YYYY.json` a `_index_venue.json` jsou samostatné autoritativní registry číselných ID pro svůj druh entity. `_counters.json` určuje další ID a `_status.json` aktivní výzkumnou větev a stav. Zdroje se dohledávají přímo v souborech `source/*.json`; vazby na ně jsou v `sources[]` příslušných entit. Žádný společný `_index.json` ani souhrnný registr všech typů se nevytváří.

## Bon Pari – doložené koncerty v Praze 1984 (1. 12. 2026)

- 23. 3. 1984, 19:30 – Bon Pari, Junior klub Na Chmelnici. Archivní program; odehrání zatím nepotvrzeno.
- 8. 4. 1984 – Garáž + Bon Pari + A 64, Junior klub Na Chmelnici. Program uvádí dvě uvedení (15:00 a 19:00); archiv A 64 potvrzuje první koncert A 64 a úspěšné odehrání.
- 23. 10. 1984 – Bon Pari, Gong. Dobový INFOCH uvádí datum a místo u živého záznamu „Live / Nic moc“; event zůstává kandidátem, protože není znám úplný program.
- Historická místa: Junior klub Na Chmelnici, Koněvova 219 (adresa platná 12/1980–12/1995); Obvodní kulturní dům Gong, Sokolovská 969/191.
- Přidány profily A 64 a Garáž. Garáž zůstává unclassified, protože zatím máme pouze důkaz účasti v programu.
- Další krok: přesný termín/místo finále Beat Salonu 1983, další pražské koncerty 1983–1986, identifikace živých nahrávek 1985/1986 a Bohuslavice 2001.

## Bon Pari – oficiální archiv Junior klubu 1984–1986 (1. 12. 2026)

- 23. 3. 1984, 19:30 – Bon Pari, Junior klub Na Chmelnici.
- 8. 4. 1984 – Garáž + Bon Pari + A 64, dvě uvedení 14:00 a 18:00 podle oficiálního archivu pořadatele. Sekundární akademický soupis uvádí odlišné časy 15:00 a 19:00; seed používá primární archiv a zachovává rozpor v poznámce.
- 27. 4. 1986 – Bon Pari, dvě uvedení 16:00 a 19:00.
- 23. 5. 1986, 19:30 – Bon Pari v rámci Květné hudební přehlídky.
- 27. 9. 1986 – Bon Pari, dvě uvedení 16:00 a 19:00.
- Všechny tři koncertní termíny 1986 jsou zapsány jako announced/unknown, protože archivní program sám nedokládá odehrání.
- Program 1985 byl prohledán; Bon Pari se v dostupném archivu nevyskytuje. To není důkaz absence koncertů mimo Junior klub.
- ProjektPunk eviduje Live 1985, dva záznamy Live 1986, další Live s neznámým rokem a Live Bohuslavice 2001. Bez data a místa nahrání se záznamy nepřevádějí na koncertní eventy.
- Beat Salon: účast ve finále a 3. místo doloženy; přesné datum a místo zatím ne.
- Katalog: 6 kapel, 6 akcí, 2 místa, 21 zdrojů. Produkční import zakázán.

## První výzkumný průchod – Bon Pari

- Bon Pari: Příbram, nová vlna/punk. Česká televize popisuje koncertní aktivitu v letech 1983–1984 v klubech Na Chmelnici a Gong i po republice a účast ve finále Beat Salonu 1983. Přesná data jednotlivých koncertů zatím nejsou ověřena.
- ProjektPunk eviduje dochované živé nahrávky 1985 a 1986 a další live záznamy, včetně Bohuslavic 2001. To je výzkumná stopa, nikoli automaticky přesný koncertní event.
- Fobiazine uvádí konkrétní koncert Bon Pari 27. 6. 2020 ve Volyni a zároveň rok založení 1981. Jde o kandidáta pro pozdější eventovou větev.
- Zdroje se rozcházejí v počátku kapely: 1980 (Hudební knihovna), 1981 (Punk.cz, CzechMusic, Fobiazine) a 1982 (ČT, ProjektPunk). Pole `formed` proto zůstává null, dokud nebude rozpor vyřešen.
- Další krok: dohledat konkrétní data a místa koncertů Bon Pari 1983–1986; zvlášť prověřit Na Chmelnici, Gong a Beat Salon 1983. Teprve poté zakládat eventy a venue.

## Další prioritní kořeny

- **HNF:** vznik 1985 v Jihlavě, původní období 1985–1988; existuje konkrétní koncertní stopa v Brně v únoru 1988 a Rockfest 1987. Návrat po roce 2020 ověřit odděleně.
- **Soukromey pozemek:** Příbram, vznik únor 1999; výzkum koncertní historie 1999–2026. Předchozí nalezené větve se znovu ověřují a nejsou automaticky považovány za potvrzené.


## Aktuální pokračování – Soukromey pozemek (1. 12. 2026)

- Výchozí kapela: **Soukromey pozemek**, Příbram; vznik únor 1999, punk/Oi!, Bandzone eviduje 251 koncertů.
- Diskografie: pole `discography` přímo v profilu kapely – Krvavá svoboda... (2004, CD), ...slepé vítězství (2005, CD), Rouhání (2010, CD).
- Zapsáno 21 akcí od prvního koncertu 15. 4. 1999 po Hrádeckej LETŇÁK 18. 7. 2026. Doplněno 16 kapelních profilů, 10 fyzických míst a 29 zdrojů.
- Zapsána dvě turné do tour.json: Soukromey pozemek & Zaseklý stroje Tour 2023 (5 zastávek) a Zaseklý stroje & Soukromey pozemek Tour 2024 (5 zastávek).
- **Hloubka 3:** Soukromey pozemek → Radyho narozeninovey vejplach 2023 → S.A.S. → Den horníků na Lazárce 2026; dále přes Pankový narožky 2022 → S.A.S. → Den horníků; přes turné 2023 a 25 let FEST 2024 → Stamp Out System → Běh žatecké 11° 2026.
- **Otevřeno:** zbytek archivu 2019–2026, benefiční koncert 18. 3. 2023, Vinyl-Punx a KrušnohorpunkOi! fest 2024, Zelesa fest 2025, další akce 2026, možná duplicita Habeš 18. 2. 2023 a potvrzení Hrádeckého Letňáku.
- Produkční import zakázán.

## Aktuální pokračování – Bella Fica (1. 12. 2026)

- Výchozí kapela: **Bella Fica**, Ústí nad Labem; vznik na začátku října 2005, punk, aktivita přibližně 2006–2010. Bandzone eviduje 97 koncertů, ale veřejný seznam koncertů se nepodařilo načíst.
- Diskografie: polem `discography` přímo v profilu kapely – Nešahej mi na štěstí (2007, CD). Čtyři jednotlivé nahrávky z profilu Bandzone nebyly chybně považovány za čtyři samostatná alba.
- Zapsáno 8 akcí: Punk’n’Clash fest NO.1 (26. 1. 2007), Božák Teplice (5. 5. 2007), Rumburk (15. 12. 2007), Mlejn Praha (8. 2. 2008), 5. Knyttlojc open air (10. 5. 2008), Divadlo pod lampou (22. 11. 2008), U Knyttlů na zahradě (8. 5. 2009) a benefiční festival Strašov (20. 6. 2009).
- Přidáno 10 profilů účinkujících, 4 samostatná fyzická místa a 18 zdrojů. U Punk’n’Clash se liší dva archivní line-upy; u Rumburku se liší název prostoru RC Sklep / Hudební klub Netopýr. Nejasná místa Žatec a Strašov zůstala bez venue.
- Hloubka 3: Bella Fica → Punk’n’Clash → Vision Days → další akce Vision Days; Bella Fica → Božák → Punk Floid → další akce Punk Floid; Bella Fica → Mlejn → Houba → další akce Houby; Bella Fica → benefiční festival Strašov → Dukla Vozovna → další akce Dukly Vozovny.
- Otevřeno: koncertní archiv Bella Fica do hloubky 4, rozpor line-upu Punk’n’Clash, místo koncertu v Rumburku, fyzická místa Knyttlojc a Strašov a post-event potvrzení Strašova.
- Produkční import zakázán.

## Aktuální pokračování – AQVA SILENTIA (1. 12. 2026)

- Výchozí kapela: **AQVA SILENTIA**, Ostrava / Frýdek-Místek, punk-rock; kořeny 1991, první oficiální zkouška 17. 11. 1995.
- Diskografie je již uložena v polem `discography` přímo v profilu kapely: pět ověřených vydání; neduplikována.
- Doplněno 9 koncertních eventů: první koncert ve Wagoonu (9. 2. 1996), dvě zastávky výročního turné 2010, derniéra v Chlívě (13. 11. 2010), 20. výročí v Barráku (14. 11. 2015), Rock Depo (18. 9. 2020), Cidre Punk Fest vol. 5 (16. 7. 2022), Rock Bike Fest (23. 7. 2022) a inzerovaný koncert v Rock Hillu (14. 11. 2026).
- **Hloubka 3:** AQVA SILENTIA → Cidre Punk Fest vol. 5 → Volant → Klobucké Punkování 2; dále AQVA SILENTIA → Rock Bike Fest → Degradace → derniéra v Chlívě. U Degradace v Chlívě a Volantu v Chlívě zůstávají účasti announced.
- Cidre Punk Fest i Rock Bike Fest potvrzují post-event reporty a celé line-upy; koncert v Barráku 2015 potvrzuje následná zpráva kapely. U koncertů doložených pouze pozvánkou zůstává stav unknown/announced.
- Přidáno 17 profilů účinkujících, 7 samostatných fyzických míst a 16 zdrojů. Tři dřívější zdroje diskografie byly doplněny do indexu.
- Otevřeno: ověřit, zda AQVA skutečně odehrála set na Punk Picnic 15; dohledat post-event potvrzení Rock Hillu 14. 11. 2026; pokračovat od hloubky 4.
- Produkční import zakázán.

## Archivní pracovní checkpoint

## Aktuální pokračování – Znouzectnost (1. 12. 2026)

- Výchozí kapela: Znouzectnost (ZNC), Plzeň, založena 1986; zakládající sestava Caine, Déma, Golda a Jožžin. Kořeny přes Kuličkové ložisko a Zastávku Mileč.
- Zpracován výběr koncertní chronologie 1986–1988: první veřejné vystoupení v klubu OKO (26.11.1986), I. Hodokvas (5.9.1987), Božkov (29.9.1987), Oko a Koterov (listopad 1987), Dasnice (únor 1988), Opatov (11.6.1988), Dýšina, Sokolka u Plas, Karlovy Vary, městské kolo Rockfestu 1988 a nahrávání Happy Xmas v Sboru Karla Farského.
- Hloubka 3: Znouzectnost → punkový koncert Opatov 11.6.1988 → Masomlejn → již evidovaný Rockový kolotoč, Mladá Garda, Bratislava 11.4.1987.
- Přidány minimální profily dalších doložených účinkujících a tři fyzická místa: VŠ klub OKO, KD Šeříkovka a Sbor Karla Farského. U neurčitých lokalit Božkov, Opatov, Dasnice a dalších nebylo vymyšleno konkrétní venue.
- Otevřené: úplný line-up Opatova a prvního Oka; další koncerty 1988; rozpor v datu posledního koncertu sestavy s Jožžinem (25. vs 29.9.1987). Produkční import zakázán.


## Aktuální pokračování – Zastávka Mileč (1. 12. 2026)

- Aktivní výchozí kapela: Zastávka Mileč (Plzeň, punk, 1983–1984). Základní sestavu tvořili Déma, Jožžin a Bowí.
- Doložená koncertní síť: společné vystoupení s Bon Pari, kde Zastávka hrála jako předkapela; derniéra na punkové svatbě ve Slunečné u České Lípy v září 1984.
- Přes Bon Pari je dosažena hloubka 3 přes Beat Salon 1983: Moped (1. místo), Společenství Bédy Foltýna (2. místo), Bon Pari (3. místo).
- Přesné datum a fyzické místo koncertu s Bon Pari, přesný den a sál punkové svatby i přesné datum a místo Beat Salonu zůstávají otevřené. Dvě doložená předskakování Bon Pari nebyla uměle rozdělena do dvou eventů, protože jejich identita není zatím rozlišena.
- Nové profily a akce jsou pending; nebylo založeno žádné neověřené venue. Produkční import zakázán.


Aktualizováno: 2026-12-01  
Větev: **Hrdinové nové fronty – nový katalogový začátek, diskografie a následně koncertní síť**  
Repozitář: `m4tk0n/kf`, větev `main`

## Aktuální pokračování – Hrdinové nové fronty (1. 12. 2026)

- Aktivní větev je HNF; Horkýže Slíže se dále nerozšiřuje.
- Po smazání předchozích JSON katalogů jsou dříve zpracované koncerty HNF z let 1985–1988 a návratu v roce 2022 zachovány pouze jako výzkumné poznámky v `docs/research-progress.md`. Nejsou zatím obnoveny jako katalogové entity a před zápisem se znovu ověří.
- Nově založen profil `band-hrdinove-nove-fronty` v `band_hrdinove-nove-fronty_cz.json`, včetně původní sestavy Petra Štěpána, Pavla Štěpána a Leoše Kosteleckého, comebackového baskytaristy Mirka Palečka a 20 položek diskografie přímo v profilu. Zapsán první koncert ve Zborné 2. 11. 1985, koncert 10 let punku 4. 10. 1986 a návratový PUNK PICNIC 15 dne 6. 8. 2022 včetně místa Kulturní areál Kamenité a šesti profilů účinkujících.
- Záznamy větve HNF byly vytvořeny ve starším klíčovém formátu v kořeni `jsons/` a jsou vedeny ve společném `_index.json`. Nejsou součástí číselných typových indexů. Při dalším výzkumu se nové entity zapisují podle současného číslovaného schématu do `band/`, `event/` a `venue/`; existující kořenové záznamy se bez samostatné migrační úlohy nepřesouvají ani nemažou.
- Další kroky: znovu zpracovat koncertní historii HNF 1985–1988; ověřit koncerty po návratu v roce 2021–2022; doplňovat kompletní line-upy, místa a další kapely; pokračovat rekurzivně do hloubky 10 hran.
- Žádný produkční import.


## Aktuální stav seedu

Počty entit se nezapisují ručně do checkpointu. Typové indexy kontrolují číselná ID a cesty; `_counters.json` určuje další ID a `_status.json` zaznamenává stav výzkumu. Zdroje se kontrolují přímo v souborech `source/*.json` a přes `sources[]` u entit. Společný `_index.json` se nepoužívá. Produkční import je zakázán.

## Poslední dávky – Volant 2026

- Oficiální koncertní archiv Volantu byl zpracován do 49 nových eventů; 4 dříve existující eventy byly propojeny bez duplicit.
- Přidáno 24 nových míst a profily Dukla Vozovna, Žádnej Stres a MIMO.
- Větev přes Duklu Vozovnu přidala dalších 5 eventů v říjnu a listopadu 2026, 4 místa a 6 minimálních profilů dalších účinkujících.
- Všechny eventy zůstávají pending / unknown, pokud není nezávisle doloženo skutečné odehrání.
- Přesné údaje a zdroje jsou uvedeny v `docs/research-progress.md`.

## Nedokončená větev a další kroky

1. Projít historické koncertní prameny HNF 1985–1988; prioritně Zborná 1985, Rockfest 1988, Rock bilance 88 a derniéru v Ostravě.
2. Projít další doložitelné koncerty HNF po návratu v roce 2022 a ověřit, zda následovala další vystoupení.
3. Ověřit Nekultúru a AQVA SILENTIA na Punk Picnic 15; do té doby ponechat účasti announced.
4. Ověřit oficiální adresu a GPS Kulturního areálu Kamenité.
5. Navázat přes členy HNF na XIII. století a jeho relevantní koncertní síť.
6. Pokračovat rekurzí až do hloubky 10 hran; každou novou akci rozpracovat na celý line-up a každou novou prioritní CZ/SK kapelu zařadit do fronty koncertní historie.

## Kontrolní pravidla

- Nedublovat existující eventy; stejné datum na různých místech zůstává samostatnou akcí.
- Ukládat jen doložené vazby; neznámé údaje ponechávat null.
- U vícedenních akcí zachovat rozlišení dnů a časů vystoupení.
- Nezaměňovat čas vystoupení kapely za začátek celé akce.
- Žádný import do produkce.

1. Projít koncertní archivy nově objevených kapel z větve Dukly Vozovny: Panthenol, Fast Food Orchestra, Počasí, Všechno Špatně, Nukleární hovada a Pořádně Cáklej Tým.
2. Pokračovat samostatnou koncertní historií Žádného Stresu a ověřit identitu MIMO.
3. Doplnit úplné line-upy a adresy nových míst, potvrdit skutečné odehrání, pokud existují reporty/fotografie.
4. Pokračovat rekurzí až do hloubky 10 hran; každou novou akci rozpracovat na celý line-up a každou prioritní CZ/SK kapelu zařadit do fronty.

## Kontrolní pravidla

- Nedublovat existující eventy; stejné datum na různých místech zůstává samostatnou akcí.
- Ukládat jen doložené vazby; neznámé údaje ponechávat null.
- U vícedenních akcí zachovat rozlišení dnů a časů vystoupení.
- Nezaměňovat čas vystoupení kapely za začátek celé akce.
- Žádný import do produkce.


## Poslední dávka – The Fialky 2026

- Z oficiálního archivu odehraných koncertů The Fialky za rok 2026 byly zpracovány všechny položky od ledna do listopadu; dny označené kapelou jako „nehrajeme“ nebyly převedeny na akce.
- V seedu je nyní 56 akcí propojených s `band-thefialky` napříč soubory. `event_2026_tf.json` obsahuje výhradně 25 eventů s klíči `event-thefialky-*`. Jedenáct zastávek PUNKROCK ON THE ROAD je vedeno v `event_2026_pu.json` a Starák Fest 2026 v `event_2026_st.json`. Další účasti The Fialky jsou vazby doplněné do již existujících eventů.
- Založeno turné **PUNKROCK ON THE ROAD – TOUR 2026** s 11 zastávkami a nadřazenou vazbou v `tour.json`.
- Zachováno všech 12 eventů turné **God Save The Punk II. 2026** a doplněna vazba na festivaly Starák Fest, Punkáči deťom, Brněnec Fest, Staré Pušky fest, Kravín Fest, Bez Šance Fest XII. a další koncerty/festivaly z archivu.
- U Starých Pušek fest a Kravín Fest byl rozsah dat upraven podle doloženého vícedenního průběhu; časy The Fialky jsou vedeny jako časy vystoupení, ne začátek celé akce.
- Nic nebylo importováno do produkce.

## Nedokončená větev – The Fialky 2026

1. Doplnit a ověřit přesná fyzická místa u eventů, kde zatím `venue_key` zůstává null; zejména 9 zastávek PUNKROCK ON THE ROAD a festivalové areály.
2. Rozšířit částečné line-upy na kompletní programy podle oficiálních rozpisů a zdrojů pořadatelů; střídající support PUNKROCK ON THE ROAD přiřazovat jen tam, kde je doložen pro konkrétní zastávku.
3. Z každého eventu projít ostatní účinkující, pořadatele, festivaly a místa; nové prioritní CZ/SK kapely zařazovat do fronty koncertní historie.
4. Pokračovat rekurzí až do hloubky 10 hran, deduplikovat každou novou akci a zaznamenávat konkrétní zdroje vazeb.
5. Poté projít aktuální koncertní kalendář The Fialky pro rok 2027 a další roky, odděleně od archivu odehraných koncertů.
6. Žádný import do produkce.


## Oprava rozdělení event souborů – 30. 11. 2026

- Opraveno chybné zařazení: `event_2026_tf.json` nyní obsahuje pouze 25 eventů s klíči začínajícími `event-thefialky-`.
- 11 eventů PUNKROCK ON THE ROAD bylo přesunuto do `event_2026_pu.json`; Starák Fest 2026 do `event_2026_st.json`.
- Ověřeno: všechny tři soubory mají správné cesty v `_index.json`; osm omylem vytvořených souborů `event_2018_tf.json` až `event_2025_tf.json` bylo odstraněno a jejich indexové záznamy vyčištěny.
- Odstraněn také nepoužitý zdroj `source-thefialky-concert-archive-2018-2025` a jeho vazba z profilu kapely. Archivní roky 2018–2025 nebyly do seedu zapsány.
- Produkční import nebyl proveden.


## Rekurzivní větev Bulač – 1. 12. 2026

- Přidán event Po nás potopa vol.3 (17. 4. 2026) v Rock Hill music clubu; celý line-up: Zákaz konzumace, Bulač a Štolwerk Děhylov.
- Založena venue Rock Hill music club s ověřenou adresou a nové profily účinkujících. Neověřená identita Štolwerk Děhylov zůstává unclassified.
- Další krok: pokračovat přes koncertní archiv Zákaz konzumace, Bulač a ostatní nové kapely; hloubka až 10 hran, bez produkčního importu.


## Aktuální checkpoint – 1. 12. 2026

- Katalog seed přípravy: **45 kapel, 18 akcí, 15 míst, 77 zdrojů**. Aktuální přesné počty a index jsou v `data/seed_priprava/jsons/_status.json` a ``data/seed_priprava/jsons/_index.json`.
- Rekurzivní hloubka: **10 hran**; pokračuje se od větví Vision Days, Inseminační stanice, Bulač, Drtimosaz a Stamp Out System a navazuje se přes nově nalezené kapely.
- Nově uložené akce: Po nás potopa vol.3 (17. 4., Rock Hill music club), STENLY FEST (13. 6., Plzeňská Formanka), HARDCORE PUNK FEST (15. 8., Rock Hill music club) a plánovaný PUNK FEST Mírovka (18. 12., Kulturní dům Mírovka).
- Nové profily z této dávky: Zákaz konzumace, Štolwerk Děhylov, Antivirus, Khatano, Odpad, P.V.A., Stará Pešatová, Atomová Mihule, Kudla v zádech, Mladej bordel, Amores Perros, Chuť, Ci5 Plzeň, Cerberos a Od nás zázrak nečekej.
- Nová místa: Rock Hill music club, Kulturní dům Mírovka a Plzeňská Formanka. U Kulturního domu Mírovka je ověření zatím pouze event_listing_only.
- Další krok: rozpracovat zbytek archivu Drtimosaz (Kravál v Tachovský, PUNKOVÝ ŽNĚ vol.3, Festival na ulici 2026 a Podzimní bouře), archiv Vision Days a koncertní historii Stamp Out System včetně Běhu Žatecké 11. Poté pokračovat přes koncertní archivy nových CZ/SK kapel do hloubky 10 hran.
- `data/seed_priprava/docs/research-progress.md` je aktuální živý checkpoint. Všechny změny zůstávají v seed přípravě; **produkční import je zakázán**.


### PUNK FEST Mírovka – zpřesnění profilů účinkujících (2026-12-01)

Přímý detail Bandzone potvrzuje: Odpad – Martin (SK), punk-rock; P.V.A. – Plzeň, punk-rock; Stará Pešatová – Tábor, punk-rock; Atomová Mihule – Žďár nad Sázavou, alternative-progressive; Kudla v zádech – Boskovice, punk. Opraven údaj Odpad: dříve uvažované město Žilina se nepoužívá, protože přímý detail akce uvádí Martin. Všechna tato pole jsou doložena zdrojem `source-punk-fest-mirovka-bandzone-event`; ostatní minimální údaje zůstávají null.


## Drtimosaz – další archivní akce 2026 (2026-12-01)

- **31. 1. 2026 – Kravál v Tachovský**, Hospoda Tachovská, Plzeň, 20:00–23:55. Archiv Drtimosaz jej řadí mezi odehrané koncerty; řádek akce uvádí Od nás zázrak nečekej. Detail akce nebyl nalezen, proto je line-up označen jako možná neúplný. Venue má adresu Tachovská 2189, 323 00 Plzeň; katalogy se rozcházejí v čísle popisném, proto je rozpor zaznamenán.
- **9. 5. 2026 – PUNKOVÝ ŽNĚ vol.3**, Letní parket, Žerovice. Bandzone detail uvádí devět účinkujících: Indiánská rezervace, Falešný Obvinění, Drtimosaz, Bijolit, P.V.A., Švagrův Punk, KT Bandits, D.B.H a Čtyrlístek. Report potvrzuje osm odehraných kapel, Bijolit nezmiňuje; Bijolit je proto pouze announced. Místo je ponecháno jako Letní parket s úrovní event_listing_only; report jej popisuje jako fotbalové hřiště/sportovní areál D.B.H., přesná adresa není doložena.
- **14. 11. 2026 – Podzimní bouře**, Hospoda Pod Kopcem, Plzeň, 19:00–23:55. Report potvrzuje uskutečnění a tři kapely: Vypitý Lahváče, Drtimosaz a Pod stolem. Bandzone program místa uvádí navíc Bijolit; jeho účast není nezávisle potvrzena a je označena announced.
- Doplněny profily Indiánská rezervace (Plzeň, punk, 2011), Falešný Obvinění (Kladno, punk-rock), Bijolit (Klatovy, punk), Švagrův Punk (Písek, punk-hardcore, 2020), KT Bandits (Klatovy, HC/punk, 2022), D.B.H (punk-rock), Čtyrlístek (Plzeň, big-beat), Vypitý Lahváče (Toužim, šanson-metal, 1995) a Pod stolem (Plzeň, punk-rock, 1992). P.V.A. byl doplněn o profil, město, žánr a rok vzniku 1994.
- Založena venue Letní parket Žerovice (event_listing_only) a Hospoda Tachovská, Plzeň. U Tachovské zůstává v poznámce rozpor adresních katalogů (Tachovská 2189 vs. 2341/10); použitá adresa je převzata ze Stagezone a plzeňských hudebních katalogů.
- **Festival na ulici 2026** (14.–22. 8.) nebyl zatím zapsán jako neúplný event. Jeho program zahrnuje osm scén a PlzeňskéKapely uvádějí 142 vystoupení; Drtimosaz i S.A.S. hráli na scéně U Ježíška 16. 8. Další krok je uložit celý program festivalu, všechny účinkující a odpovídající scény/místa.
- Další ověřovací úkoly: detailní line-up Kraválu v Tachovský a skutečná účast Bijolitu na Podzimní bouři.

Aktuální počty: 37 kapel, 15 akcí, 12 míst, 63 zdrojů.


## Vision Days – první část koncertního archivu 2026 (2026-12-01)

- **23. 1. 2026 – Houba, Vision Days a Nežfaleš…**, Dům kultury, Ústí nad Labem. Kompletní line-up: Houba, Vision Days, Nežfaleš, Blank Out a The Fialky. Bandzone uvádí adresu Velká hradební 19, 400 01 Ústí nad Labem.
- **14.–15. 3. 2026 – Punkáči na sněhu fest V.**, Dělnický dům, Jihlava. Otevření 17:00, začátek 18:00, konec 02:00. Kompletní line-up: Punk Floid, Houba, Vision Days, Driák, P.U.M a I.Z.S. Adresa místa: Žižkova 1696/15, 586 01 Jihlava.
- **18. 4. 2026 – ŠpuntQaně, Vision Days a Houba**, Kulturní dům Nová Role. Kompletní line-up: ŠpuntQaně, Vision Days a Houba. Oficiální městský zdroj potvrzuje adresu Chodovská 236/6, 362 25 Nová Role.
- Doplněny profily Houba (Ústí nad Labem, punk-rock, 1995), Nežfaleš (Praha, punk-rock'n'roll, 2002), Blank Out (Kolín, punk-rock), Driák (Lánov, punk-rock, 2003), P.U.M (Praha, metal-punk, 2010), I.Z.S. (Havlíčkův Brod, punk, vznik na přelomu 2024/2025), ŠpuntQaně (Andělská Hora, punk-rock, 2003) a The Fialky (Praha, punk-rock, 2000).
- Založena místa Dům kultury, Ústí nad Labem; Dělnický dům, Jihlava; Kulturní dům Nová Role. U Nové Role byla adresa a souřadnice převzata z oficiálního webu města.
- Profil Vision Days má rozpor v roce vzniku: Darkzin uvádí 1990, GoOut 1993; pole formed zůstává null.
- Další krok: zpracovat zbývajících 13 položek archivu Vision Days z roku 2026, vždy ověřit účast v detailu akce a uložit kompletní line-up.

Aktuální počty: 45 kapel, 18 akcí, 15 míst, 77 zdrojů.


## Pokračování – Vision Days (1. 12. 2026)

- Oficiální kalendář Vision Days byl znovu projit; jako další konkrétní akce byl ověřen festival Tři sestry 41 let Open Air (22.–23. 5. 2026).
- Potvrzen čas Vision Days 17:05–17:50 z oficiálního programu a skutečné odehrání oficiálním videem kapely.
- Čtyři zdroje byly uloženy a připojeny k profilu kapely. Další krok: vytvořit festivalový event včetně všech 13 účinkujících a místa; následně zpracovat Něco jako Punk do Police a další koncerty.
- Produkční import zůstává zakázán.


## Dokončený uzel – Tři sestry 41 let Open Air 2026 (1. 12. 2026)

- Přidán event 22.–23. 5. 2026 v A-parku Ledárny Braník, Praha; 13 účinkujících, program rozdělen podle dne a doložené časy vystoupení.
- Přidáno venue A-park Ledárny Braník (adresa pouze na úrovni ulice Ledařská; číslo a GPS neověřeny).
- Přidáno osm nových profilů CZ/SK kapel z line-upu. Jejich koncertní historie se stává novou frontou hloubky 3.
- Oficiální pořadatel potvrzuje konání festivalu; skutečné vystoupení Vision Days potvrzuje oficiální video.
- Rozpor u Bratislavské Dievčatá vs. pořadatelský program: jejich vlastní stránka uvádí navíc Zaseklý stroje, oficiální program nikoliv. Zaseklý stroje zatím nejsou přidány do potvrzeného line-upu.
- Produkční import neproveden.


## Další uzel – Něco jako Punk do Police 2026 (1. 12. 2026)

- Přidán event 5.–6. 6. 2026 v Zámku Police u Jemnice a místo Zámek Police.
- Konečný oficiální program pořadatele obsahuje 12 kapel. Vision Days jsou v předprodeji a předkoncertních archivech, ale nejsou na konečném webu pořadatele; účast zůstává sporná.
- Přidáno 11 nových účinkujících s klasifikací `unclassified`, protože jejich původ a žánr nebyly ověřeny.
- Event_status ponechán `unknown`, dokud nebude nalezen doklad skutečného konání. Produkční import neproveden.


## Další uzel – Rock for JK Manětín 2026 (1. 12. 2026)

- Přidán event 20. 6. 2026 s kompletním osmipoložkovým line-upem a časy vystoupení.
- Report QAP z 21. 6. potvrzuje skutečné odehrání a obsahuje fotogalerii.
- Přidáno venue Areál u Kulturního domu Manětín; adresa/GPS ponechány neznámé.
- Přidány čtyři nové kapely a otevřeny úlohy jejich další koncertní historie.
- Produkční import neproveden.


## Další uzel – Motákfest 2026 (1. 12. 2026)

- Přidán dvoudenní event 12.–13. 6. 2026 v oficiálně uvedeném sportovním areálu Třebětice u Dačic, 17 kapel, kompletní program a časy.
- Oficiální pořadatel potvrdil konání festivalu 16. 6. 2026; jednotlivá vystoupení zůstávají announced.
- Opraven zjevný překlep data u sobotního programu (na stránce pořadatele je uvedeno 12.6., správně 13.6.).
- Přidáno venue se souřadnicemi z oficiálního webu a 14 nových kapelních profilů; dvě prioritní punkové kapely dostaly vlastní úlohy dalšího výzkumu.
- Produkční import neproveden.


## Další uzel – Punk Fest Hnačov 2026 (1. 12. 2026)

- Přidán event 26. 6. 2026, skutečné konání i pět vystoupení potvrzuje fotografický report.
- Časové rozpisy Bandzone a SMS Ticket/Darkzin jsou v rozporu; bez ověření konkrétních časů zůstávají time_play null.
- Jako venue zapsána konkrétní Pergola U dvou přátel v areálu ATC Hnačov, odděleně od celého kempu.
- Přidán prioritní profil Znouzectnost a otevřena úloha další koncertní historie.
- Produkční import neproveden.


## Pokračování – Vision Days 2026 (1. 12. 2026)

- Přidán Világoš fest vol. 3 (15.–16. 8. 2026) v Zámeckém parku Bystřice nad Úhlavou; kompletní seznam sedmi kapel a jízdní řád jsou uloženy v `event_2026_vl.json`.
- Nově propojeny kapely Žádnej Stres, Fiasko a Bez Šance; jejich koncertní historie je zařazena do otevřených úloh.
- Zámecký park má ověřenou adresu a GPS z oficiálního webu zámku; přesné pódium v parku není doloženo.
- Skutečné odehrání není nezávisle potvrzeno; účasti zůstávají announced a stav eventu unknown.
- Další krok: pokračovat zbývajícími akcemi archivu Vision Days a novými prioritními kapelami. Produkční import zakázán.


## Další event – Totáči & Vision Days na Melodce (1. 12. 2026)

- Přidán open-air koncert 30. 7. 2026 na venkovní scéně Melodky na Střeláku; propojeny Totální nasazení a Vision Days, včetně časů setů.
- Aktuální adresa je ověřena oficiálním webem klubu; starší adresa z Darkzinu nebyla převzata.
- Skutečné odehrání zůstává neověřené. Produkční import zakázán.


## Vision Days 2026 – šest nových eventů (1. 12. 2026)

- Běh žatecké 11° (6. 6., Žatecký pivovar) – Stamp Out System, Falešný Hulič, RattenWut, Vision Days.
- Brněnecfest XXV (4. 7., areál hasičského hřiště za teplárnou) – kompletní line-up a rozpor dvou harmonogramů uložen; otevřen úkol k vyřešení.
- Bez Šance Fest XII (24.–25. 7., Hospůdka U Pavla, Zděřina) – 18 kapel a časy.
- Valník No. 27 (21.–22. 8., Letní kino Slaný) – 28 kapel a oficiální časy setů.
- Upside Down!cz Fest no.2 (17. 10., Music Club Kotelna) – 10 účinkujících; rozpor městského kalendáře a ticketingu ohledně Upside Down!cz zaznamenán.
- Krásný Volant fest 2026 (14. 11., ABC Klub Pardubice) – osm účinkujících.
- Všech šest eventů má `event_status: unknown`; bez post-event důkazů jsou účasti `announced`. Nové neověřené profily jsou `unclassified`. Produkční import zakázán.


## Punkáči deťom 2026 – další rekurzivní uzel (1. 12. 2026)

- Přidán kompletní festival Punkáči deťom 2026 (vol.15), 27.–29. 8., Kemping Rybníky Opatovce, Slovensko. Oficiální harmonogram obsahuje 40 kapelních setů na dvou scénách; pořadatel po festivalu potvrdil, že se ročník vydařil.
- Propojeny Vision Days, Proti Směru, Tragedis, !V.V.Ú., Upside Down!cz a další účinkující. Profily čtyř prioritních kapel byly doplněny z oficiálních zdrojů.
- Nová větev: `band-proti-smeru` → koncertní archiv 2026 (12 záznamů) → další koncerty a festivaly; navazující úloha hloubky 4.
- Individuální odehrání setů zůstává announced; status festivalu jako celku held. Produkční import zakázán.


## Proti Směru – sedm archivních akcí 2026 (1. 12. 2026)

- Dokončeno prvotní zpracování sedmi zbývajících koncertních záznamů Proti Směru: BOYS ARE BACK IN TOWN (9. 1., Lidový dům Opava), Punks and skins united vol.11 (24. 1., Brno), Trenchtown gangsters party vol.9 (8. 5., Klub Lúč), Všetci za jedného, jeden za všetkých (16. 5., Nové Korzo), Za Koule Punk Fest (18. 6., Modrá Vopice), SOS FEST XI (19. 6., Jeseník) a Soběpunk vol. I (8. 8., Plovárna Soběslav).
- Uloženo 27 kapelních vazeb, pět kapelních profilů a pět venue. U Punks and skins united a SOS Fest není konkrétní prostor doložen; venue_key zůstává null. U Trenchtown byla doplněna úplnější sestava z AJdnes oproti kratšímu Bandzone záznamu. U Nového Korza má městský kalendář pět kapel, Bandzone pouze dvě.
- Nové profily: Dimenzia X (Bratislava, punk, vznik 1991) a Godnoise (Topoľčany, hardcore, historie od konce 2004) jsou prioritní CZ/SK větve. Plesnivý Fazole je evidován jako unclassified (Bandzone uvádí punk-rock/Karlovy Vary); Skampararas a Ataraxia zůstávají unclassified do ověření identity.
- Klub Lúč je veden na současné adrese Mierové námestie 17 od října 2023. Plovárna Soběslav má městskou adresu Na Petříně; GPS je pouze orientační bod areálu.
- Všech sedm event_status zůstává unknown; účasti announced. Otevřené úlohy: ověřit konání a line-upy, dohledat venue pro Brno/Jeseník a pokračovat archivy Dimenzia X a Godnoise. Žádný produkční import.


## Dimenzia X / Godnoise – další koncertní síť 2026 (1. 12. 2026)

- Z archivu a dalších potvrzených programů Dimenzia X doplněny Stupavar Brewing Punk (20. 3.), Soya fest! (6. 6.), M.D.C./Barackca/Dimenzia X (14. 5.), Benefit pre Vlka v KC Kláštor (6. 11.) a Benefit pre VLKa v Collosseum (7. 11.). Punkáči deťom už v seedu byl, nebyl znovu založen.
- PUNKGEN fotogalerie z 7. 11. potvrzuje skutečné konání a fotografie všech tří kapel; ostatní nové event_status zůstávají unknown.
- Přes Godnoise přidán Metla fest 6 (15. 8., Dubňany). Aktualizovaný performer list SMS Ticket a RegionHodonínsko/Kultura365 uvádějí Slavenkust; pouze starší textový popis SMS Ticketu zmiňuje MÄRNØ. Adresa se rozchází mezi Hodonínskou 1680 a Sportovní 1766.
- Nově doplněny profily Slobodná Európa, Švablast, Barackca, M.D.C., VBPS, My o vlkoch, Causa Motiva, Catastrofy, Malignant Tumour, Anti Anti Anti, Disfigured Corpse, Glejt a Slavenkust. Nová místa: Nová Cvernovka, Collosseum Club, KC Kláštor, Přírodní areál Dubňany a SoyaHaus.
- Otevřeny další průchody pro Slobodná Európa, My o vlkoch, Glejt a VBPS; pokračovat v archivech Dimenzia X/Godnoise a ověřit Soya fest a Metla fest. Žádný produkční import.


## My o vlkoch – osm dalších koncertů 2026 (1. 12. 2026)

- Z PUNKGEN kalendáře doplněny koncerty 17. 4. (Garáže pod Prístavným mostom, Bratislava), 18. 4. (Sibiř, Brno), 1. 5. (Collosseum, Košice), 29. 5. (Klub 263, Prešov), 5. 6. (Bosorka, Banská Bystrica), 6. 6. (SF Mini, Olomouc), 11. 9. (Chata Hrešná, Košice-Kavečany) a 30. 10. (Fiesta bar, Snina). Benefit pre VLKa 7. 11. byl již v seedu.
- Přidáno 32 účinkujících vazeb, 20 kapelních záznamů a sedm míst. U nových kapel bez ověřených profilů zůstává classification unclassified; Pivnica je doložena jako SK hardcore-punk.
- Všech osm nových akcí má event_status unknown, protože kalendářní listing není potvrzením odehrání. Otevřen post-event ověřovací úkol; další větev vede na Pivnica.
- Žádný produkční import.


## Slobodná Európa – osm koncertů 2026 (1. 12. 2026)

- Přidány koncerty 17.7. Pink Whale Bratislava, 18.7. Smer Klub 77 Žilina, 14.8. Amfiteáter Banská Štiavnica, 21.8. Záhrada CNK Banská Bystrica, Slížovica 28.8. Agrokomplex Nitra, 16.10. Melodka Brno, 17.10. Barrák Ostrava a 23.10. Klub Mír Uherské Hradiště.
- U klubových koncertů s Chiki Liki Tu-a jsou propojeny obě kapely. Slížovica má line-up rozšířený o Dr. Zetor a Symfobia podle Hellmagazine; Marcel Ihnačák je kuchařský host a není uložen jako kapela.
- Přidáno 10 kapelních profilů, osm míst a 27 vazeb kapela–akce. Horkýže Slíže a Polemic jsou prioritní CZ/SK punk/ska větve.
- Všech osm nových akcí má event_status unknown. Další průchod Slobodná Európa pokračuje zbývajícími podzimními a vánočními koncerty. Žádný produkční import.


## Slobodná Európa – dokončení koncertního seznamu 2026 (1. 12. 2026)

- Přidáno 9 akcí: 22.8. Koľaj 22 Poprad, 30.10. Stromoradie Prešov, 31.10. RC Mlyn Vrútky, 12.11. Sakura Zvolen, 13.11. Majestic Bratislava, 14.11. Lucerna Praha, 24.12. Randal Bratislava, 26.12. Collosseum Košice a 27.12. Smer Klub 77 Žilina.
- Koľaj 22 je nová lokalita na Murgašově 19 po požáru a přesunu v roce 2026; stará lokalita u železnice je samostatný historický prostor.
- Propojen Garage & Tony Ducháček a přidán jeho profil. Vánoční koncerty 24.–27.12. jsou k 1.12. budoucí a mají event_status unknown.
- Všech 17 nalezených akcí Slobodné Európy je v seedu. Otevřen post-event ověřovací úkol. Žádný produkční import.


## Horkýže Slíže – Čarovné tour 2026 (1. 12. 2026)

- Z Darkzin archivu a tour listingu zpracováno 20 zastávek od 9.10. do 27.11.2026; pražské koncerty 3. a 4.11. jsou samostatné záznamy.
- Kolín 17.10. propojuje Horkýže Slíže s Cocotte Minute; přidán profil Cocotte Minute.
- Přidáno 18 nových venue. Adresy zatím nejsou ověřené, proto zůstávají null; jména a města jsou doložená archivem kapely a tour listingem.
- Otevřené větve: jarní a letní koncerty/festivaly Horkýže Slíže, archiv Cocotte Minute a post-event ověření Čarovného tour. Žádný produkční import.


## Horkýže Slíže – jarní koncerty 2026 (1. 12. 2026)

- Přidáno 12 koncertů 19.2.–28.3.2026: Pardubice, Šumperk, Olomouc, Písek, Tábor, Praha, Mariánské Lázně, Hořovice, Fryšták, Studénka, Teplice a Kadaň.
- Přidáno 11 míst s ověřenými adresami z jednotlivých karet Darkzin; Lucerna Music Bar již existoval. Všechny akce mají event_status unknown a účast announced.
- Profil Horkýže Slíže doplněn o vznik 1992, původ Nitra a žánr punk-rock.
- Otevřeno pokračování přes festivalové koncerty Horkýže Slíže 25.4.–19.9.2026. Žádný produkční import.


## Horkýže Slíže – festivalová větev 2026 (1. 12. 2026)

- Přidány čtyři majálesové akce 25.4., 1.5., 8.5. a 16.5.2026. U všech je uloženo 18 účinkujících podle oficiálního seznamu Majálesů a detailů Darkzin. Hradec Králové nemá doložené konkrétní místo; venue zůstává null. Praha = Letiště Letňany, Brno = BVV, Ostrava = Dolní oblast Vítkovice.
- Brněnský Majáles: BVV potvrzuje Horkýže Slíže ve 23:05 a zveřejňuje harmonogram tří scén.
- Lážo Plážo Fest 12.–13.6. má 12 účinkujících s časy a rozdělením na dny podle harmonogramu IN ZLIN. Ogar Fest 19.9. má pět účinkujících a časy podle oficiálního programu; Česká televize potvrzuje datum a místo.
- Šest nových eventů, pět nových venue a 25 nových minimálních profilů performerů; všichni noví účinkující bez samostatného ověření identity/žánru zůstávají unclassified. Všechny event_status unknown a účasti announced. Další průchod Horkýže Slíže má zpracovat zbývající festivaly a rozšířit Rock in sérii. Žádný produkční import.


## Horkýže Slíže – série Rock in 2026 (1. 12. 2026)

- Z archivu kapely a detailů Darkzin přidáno 14 festivalových akcí od 23.5. do 22.8.2026: České Budějovice, Jaroměř, Jihlava, Loket, Ostrava, Moravský Krumlov, Kačina, Pardubice, Protivín, Chomutov, Ústí nad Labem, Slavkov, Rohozec a Konopiště.
- Uloženy jen kapely jmenovitě uvedené na detailech; stránky výslovně doplňují „a další“, takže line-upy zůstávají neúplné. Přidáno 13 míst a profily Traktor, Dymytry a Koblížci! (unclassified).
- Všechny akce mají event_status unknown a účasti announced. Další krok: doplnit zbylé festivaly Horkýže Slíže 2026 mimo sérii Rock in a ověřit úplné line-upy a skutečné konání. Žádný produkční import.


## Horkýže Slíže – festivaly červenec až září 2026 (1. 12. 2026)

- Přidáno šest akcí: Frymburské kulturní léto, Prague Open Air, Brod 1995, 69. Žatecké slavnosti/Dočesná, Banícky jarmok a Rock in Olomouc. Uloženo 32 kapelních vazeb a pět nových míst; Banícky jarmok zůstává bez konkrétní venue.
- Programy, které uvádějí „a další“, jsou označeny jako neúplné. Nové profily performerů bez samostatného ověření zůstávají unclassified.
- Všechny nové event_status unknown a účasti announced. Další průchod Horkýže Slíže má prověřit BOLKA Fest, Benátskou, Hudbu na vinicích a Pálavské vinobraní a následně přejít na další otevřenou větev. Žádný produkční import.

## Výzkumné počty po dávce HNF (1. 12. 2026)

- 250 kapel, 129 akcí, 113 míst, 314 zdrojů podle aktualizovaného `_index.json`.
- Nové soubory: `band_hr.json`, `event_2022_pu.json`, `source_hr.json`; doplněno `venue_ku.json`.
- Podrobnosti, zdroje a přesné stavy účastí jsou v `docs/research-progress.md` a `_status.json`.

- Další rozšíření HNF: Rockfest ’88 – Tvrdé jádro (1. 4. 1988) přidal šest minimálních profilů účinkujících, 1 event, 1 historické venue a 3 zdroje. Účast HNF confirmed, ostatní kapely announced.
- Rock Bilance ’88 (4. 12. 1988) přidala 5 minimálních profilů, 1 event, 1 samostatné historické venue a 2 zdroje. Dobová recenze popisuje oznámení konce původní činnosti HNF; skutečně poslední vystoupení následovalo v Žaláku 11. 12. 1988.
- Poslední koncert HNF v Žaláku přidal 2 minimální profily účinkujících, 1 event, 1 historické venue a 3 zdroje. Založeno na reportu Magazínu Patriot a rozhovoru s Petrem Štěpánem.
- Po dávce Rock Bilance: 261 kapel, 131 akcí, 115 míst, 319 zdrojů podle `_index.json`.
- Po doplnění skutečně posledního koncertu HNF: 263 kapel, 132 akcí, 116 míst, 322 zdrojů.

- Návaznost HNF → XIII. století: doplněn existující profil následnické kapely, společné členství Petra a Pavla Štěpánových a pět zdrojů. Rok vzniku zůstává null kvůli rozporům 1989/1990/1991. Již existující Valník No. 27 zůstává bez duplicity.
- Aktuální počty po rozšíření profilu XIII. století: 263 kapel, 132 akcí, 116 míst, 327 zdrojů.


## HNF – historická větev rozšířena (2026-12-01)

- **2. 11. 1985 – Zborná u Jihlavy:** potvrzeno jako první oficiální vystoupení HNF na přehlídce punkových skupin. Datum a místo uvádí iDNES v rozhovoru s Petrem Štěpánem; ČT Bigbít eviduje zvukový záznam „Zborná 1985“ s HNF. Konkrétní sál a ostatní účinkující nejsou zatím známí. Zapsáno jako `event-hnf-premiere-zborna-1985-11-02-jihlava`.
- **4. 10. 1986 – 10 let punku:** kapelní historie Punk Schrott uvádí poslední uvedení programu Válka. Město, místo a další účinkující nejsou doloženi; ponecháno null. Zapsáno jako `event-hnf-10-let-punku-1986-10-04`.
- **24.–26. 4. 1987 – Rockfest ’87:** zapsán festival v Paláci kultury v Praze. HNF jsou doloženi koncertní nahrávkou „Punk a pogo / Live in Rockfest 87“; popis nahrávky uvádí set 24. 4., ale den není potvrzen primárním programem. Fotogalerie z akce zachycuje také FPB, Majklův strýček, Modré Tanky, Radegast a Zónu A; nejde o úplný line-up. Zapsáno jako `event-rockfest-87-1987-04-24-26-praha`.
- Přidán záznam celé budovy Paláce kultury, samostatně od již evidovaného Malého sálu. Přidán minimální profil Modrých Tanků; identita zůstává k ověření.
- U živého návratu na Punk Picnic 15 (6. 8. 2022) doplněn baskytarista Mirek Paleček. Návrat HNF v roce 2021 byl studiový, nikoli doložený koncertní comeback. Ve veřejně dohledaných zdrojích nebyl nalezen další živý koncert po Punk Picnic 15.
- Aktuální počty z `_index.json`: **264 kapel, 135 akcí, 117 míst, 335 zdrojů**. Všechny entity zůstávají pending. Produkční import zakázán.
- Otevřené úlohy: přesný sál a úplný program Zborné; lokalizace akce 10 let punku; koncertní šňůra a premiéra Obyčejných hrdinů 1987; Live Brno-Musilka 1988; ověření Modrých Tanků.


## HNF – koncertní síť Bratislava 1987 (2026-12-01)

- **11. 4. 1987 – Rockový kolotoč, Mladá Garda, Bratislava:** přidán koncert HNF, Zóny A a Masomlejn. Datum a místo potvrzuje koncertní archiv Zóny A, dochovaný videozáznam HNF uvádí stejný termín a areál; setlist.fm doplňuje sedm skladeb HNF. Přesný vnitřní sál Mladé Gardy není znám.
- **26. 10. 1987 – Čertovo kolo, Športová hala Pasienky, Bratislava:** dobová reportáž v Západočeském průseru uvádí přesné datum, halu, pořadí a 11 účinkujících: Krokoband, HNF, Zóna A, Bez ladu a skladu, Krásné nové stroje, Ciment, Tublatanka, PVO, Z kopce, Dunaj a Laura a její tygři. Archiv Zóny A nezávisle potvrzuje datum a část line-upu; časopis Fragment-K přináší další dobovou recenzi.
- PVO bylo ověřeno jako krycí název Psích vojáků („Psí vojáci osobně“), nikoli samostatná kapela; alias je doplněn do profilu `band-psi-vojaci`.
- Přidána dvě historická místa (Mladá Garda a Športová hala Pasienky), pět nových kapelních profilů a indexováno dříve existující neindexovaný profil Krokobandu.
- Po dávce: **270 kapel, 137 akcí, 119 míst, 344 zdrojů**. Všechny entity pending. Produkční import zakázán.
- Otevřené: koncertní šňůra HNF 1987 (zejména Drahovce v listopadu), premiéra Obyčejných hrdinů, Live Brno-Musilka 1988, přesný sál a line-up Zborné, místo 10 let punku a ověření Modrých Tanků.


## HNF – předchůdné vystoupení Vylízaných palic v Henčově (2026-12-01)

- Doplněn festival v Henčově u Jihlavy, na kterém trojice Petr a Pavel Štěpánovi a Leoš Kostelecký vystoupila jednorázově pod názvem **Vylízaný palice**. Pavel Štěpán v Paměti národa a projektu Příběhy našich sousedů klade akci do léta 1985; ČT Bigbít uvádí září 1985. Přesný den a fyzický sál nejsou známy, proto zůstávají datum a venue null.
- Reportáž Punk Maglajz popisuje program Sidol, Parta Brusiče Karhana, Franta Mast a závěrečné vystoupení Vylízaných palic, které odehrály dvě skladby. Přidány samostatné profily Sidol, Parta Brusiče Karhana a Franta Mast.
- HNF je propojeno s předchozími kapelami členů: Petr Štěpán působil v Admirálu Bob; Pavel Štěpán a Leoš Kostelecký v Sidolu. Přidán profil Admirál Bob. Vylízaný palice nejsou vedeny jako samostatná trvalá kapela ani běžný alias; jde o jednorázový předchůdný název stejného tria.
- Aktuální počty: **274 kapel, 138 akcí, 119 míst, 347 zdrojů**. Všechny entity pending. Produkční import zakázán.


## HNF – Drahovce, listopad 1987 (2026-12-01)

- Přidán částečně datovaný koncert Zóny A a HNF v Domě kultury v Drahovcích. Koncertní archiv Zóny A uvádí `??.11.1987`, Drahovce, Dom kultúry a HNF jako další účinkující.
- Přesný den zůstává null a venue_key je null; nebyl dosazen žádný odhadovaný den ani neověřená adresa. Název sálu je uložen pouze jako text převzatý z archivu.
- Otevřený úkol: ověřit přesný den a historickou identitu sálu.
- Po dávce: **274 kapel, 139 akcí, 119 míst, 348 zdrojů**. Všechny entity pending. Produkční import zakázán.


## HNF – Live Brno-Musilka (1988)

- Přidán event `event-hnf-live-brno-musilka-1988` na základě katalogu dochovaných nahrávek ČT Bigbít. Jde o koncert HNF v Brně v roce 1988; přesné datum není uvedeno, proto `date_from` a `date_to` zůstávají null.
- Přidán historický venue `venue-lidovy-dum-musilka-brno` na adrese Musilova 2, Brno-Husovice. Oficiální KS Omega rozlišuje Lidový dům Musilka na Musilova 2 od sídla organizace na Musilova 2a; seed používá adresu kulturního domu, nikoli kanceláře.
- Otevřený úkol: dohledat přesný den a případný další line-up nahrávky.
- Aktuální počty: **274 kapel, 140 akcí, 120 míst, 349 zdrojů**. Všechny entity pending. Produkční import zakázán.


## HNF – další historické uzly: Válka, Obyčejní hrdinové a Dněpropetrovsk (2026-12-01)

- **Duben 1986 – koncertní premiéra programu Válka:** ČT Bigbít výslovně uvádí, že HNF poprvé živě představili program Válka v dubnu 1986. Přidán samostatný event `event-hnf-valka-live-premiere-1986-04-unknown`; přesný den, město a venue zůstávají null.
- **Březen 1987 – premiéra programu Obyčejní hrdinové:** Punk Schrott a ČT Bigbít potvrzují premiéru v březnu 1987. Punk Schrott uvádí přibližně 250 posluchačů v sále s kapacitou 100. Přidán event `event-hnf-obycejni-hrdinove-premiere-1987-03-unknown`; přesný den, město a venue zůstávají null. Event je oddělen od pozdějšího vystoupení na Rockfestu ’87.
- **1988 – Бджола-88 / Vítr přeměn, Dněpropetrovsk:** Pavel Štěpán v novém svědectví pro Paměť národa uvádí, že HNF na festivalu Vítr přeměn vystoupili dvakrát a získali ocenění za energii. Organizátor Valerij Ljubčenko v retrospektivním článku ZN.ua potvrzuje, že jeho druhý mezinárodní festival Бджола-88 nesl také název Ветер перемен. Petr Štěpán v iDNES nezávisle potvrzuje koncert HNF v Dněpropetrovsku roku 1988 v zaplněné sportovní hale; její konkrétní název neznáme. Event `event-hnf-bdzola-88-dnepropetrovsk-unknown` proto obsahuje jen obecný textový údaj sportovní hala, bez venue_key a adresy.
- **Henčov 1985 – oprava line-upu:** ČT potvrzuje koncertní premiéru Závodničky 5 v Henčově a její další koncerty ve Zborné a Pístově. Založen profil `band-zavodnicka-5`. Podle Pavla Štěpána byl Sidol na Henčov původně pozván, ale Bedřich Musil nedorazil a Petr Štěpán jej pro tento večer zastoupil v sestavě Vylízaný palice; Sidol proto změněn z confirmed na announced. Doplněna původní sestava Sidolu: Pavel Štěpán, Leoš Kostelecký a Bedřich Musil.
- Nově otevřené větve: dohledat úplný program a místo festivalu Бджола-88; samostatné koncerty HNF v Pístově a Jíříně; přesné údaje k oběma premiérám programů.
- Aktuální počty: **275 kapel, 144 akcí, 120 míst, 355 zdrojů**. Všechny entity pending. Produkční import zakázán.


### Zborná – „Vzpomínání na Sida Viciouse“ (rok neznámý)

- Historický článek Punk.cz uvádí účast HNF na akci „Vzpomínání na Sida Viciouse“ dne 1. února ve Zborné u Jihlavy. Rok, fyzické místo a další line-up nejsou uvedeny. Původní článek je bibliograficky identifikován ve Voknu č. 11/1986 (podzim 1986, s. 37–41), takže rok 1986 je pravděpodobný, ale text jej výslovně neuvádí; datum zůstává null.
- Přidán samostatný event `event-hnf-sid-vicious-memorial-zborna-unknown-year`, oddělený od premiéry HNF 2. 11. 1985. `date_from` a `date_to` zůstávají null; rok nebude odhadován.
- Otevřena úloha `verify-hnf-sid-vicious-memorial-zborna-year` pro dohledání původního článku Vokno, roku, sálu a line-upu.
- Aktuální počty: **275 kapel, 144 akcí, 120 míst, 355 zdrojů**. Všechny entity pending. Produkční import zakázán.


## Bon Pari – vliv na E!E a první koncert (2026-12-01)

- ČT Bigbít, Punk.cz a regionální zpráva nezávisle potvrzují, že Bon Pari byly zásadní inspirací pro vznik příbramské punkové kapely E!E (1987). Existující profil E!E byl doplněn o původní sestavu a vazbu na Bon Pari.
- Přidán event koncertní premiéry E!E v hospodě U Podařilů v Příbrami. ČT Bigbít a Punk.cz uvádějí leden 1988, regionální článek z roku 2022 léto 1988; přesný den ani měsíc proto nejsou uzavřeny a datum zůstává null.
- Přidáno historické venue Hospoda U Podařilů na náměstí T. G. Masaryka. Městský zpravodaj potvrzuje historický objekt v západní frontě náměstí; číslo popisné nebylo ověřeno.
- Cesta do hloubky 3: Bon Pari → E!E (historický vliv) → koncertní premiéra E!E → Hospoda U Podařilů.
- Otevřeno: ověřit přesný termín premiéry E!E; pokračovat v koncertním archivu Bon Pari 1983–1986, zejména dvojkoncertech Na Chmelnici a v Gongu.
- Aktuální počty: **294 kapel, 160 akcí, 124 míst, 376 zdrojů**. Všechny nové a doplněné záznamy zůstávají pending. Produkční import zakázán.


## Radegast – havířovská hardcore-punková síť (2026-12-01)

- Doplněn existující profil **Radegast**: Havířov, 1981–1993, hardcore punk, základní sestavy a personální vazby. Hlavním pramenem je ČT Bigbít; sestavu a diskografii doplňuje CzechMusic.
- Založeny profily **Klec, IQ:60, Krach, Brachyblast a Hlavy 2000**. Jde o kapely přímo propojené členy nebo společnými koncerty; neúplné údaje zůstávají null.
- Přidán historický event společného koncertu **Klec – Radegast – IQ:60 – Brachyblast** v ostravské restauraci Družba. ČT Bigbít potvrzuje účinkující i pořadatele (Klec), ale datum a přesná adresa nejsou známy. Venue proto nebylo založeno.
- U již existujícího eventu **Rockfest ’88 – Tvrdé jádro (1. 4. 1988, Palác kultury – Malý sál)** změněna účast Radegastu z announced na confirmed podle ČT Bigbít, která potvrzuje skutečné vystoupení a jeho pořadí jako první kapely.
- Další doložená personální větev: Jiří Prokš a Dana Kalous z Radegastu přešli v roce 1986 do Masomlejnu. Jiří Pavlica (ex-Klec) nastoupil do Radegastu na podzim 1988.
- Otevřeno: datum a přesná restaurace Družba; ostravské krajské kolo Rockfestu v prosinci 1987; konkrétní data koncertů 1985–1989.
- Aktuální počty: **299 kapel, 161 akcí, 124 míst, 383 zdrojů**. Všechny entity pending. Produkční import zakázán.


## IQ:60 – koncertní síť a návrat (2026-12-01)

- Opraven existující profil **IQ:60** podle ČT Bigbít a rozhovoru s Jaroslavem „Semišem“ Sonnkem: vznik na přelomu 1981/82, první sestava, obnovení 1987–1988 a návrat v roce 2015. Doplněny doložené historické sestavy a současné personální změny; kapela zůstává pending.
- Z Bandzone archivu doplněn koncert **Inseminační stanice + IQ:60 + Mletý Standard** v Rock Hill music clubu v Ostravě 18.9.2021. Je evidován jako event_status unknown, protože archivní položka sama není post-event důkazem.
- Zpracován koncert **IQ:60 – 44 let** (3.10.2026, Rock Hill music club, Ostrava) s Mletým Standardem a polskými The Thinners. Datum a program potvrzují Bandzone a Bandsintown; skutečné odehrání zůstává unknown.
- Zpracován **Punkdistrofest Vol. II** (10.10.2026, Modrá Vopice, Praha) s kompletním programem 11 kapel. Dodatečné video IQ:60 – Amore Tullamore z 24.11.2026 potvrzuje skutečné vystoupení IQ:60; ostatní účasti zůstávají announced. Označení „IQ:60 (pre Radegast)“ nebylo chybně převedeno na účast Radegastu.
- Založeny minimální profily Mletý Standard, The Thinners (PL), Posilový autobus, Rumble Ansamble a Zvýšený riziko. Zahraniční The Thinners jsou evidováni pouze jako účinkující české akce, jejich samostatná historie se nerozšiřuje.
- Historické prameny dále potvrzují Létorocky v Žilině (prosinec 1982), pražskou Valnou hromadu (únor 1983) a říjnovou přehlídku v Třanovicích s Radegastem, PBK & Blues, IQ:60 a Brachyblastem. Přesná data a některé fyzické prostory nejsou známy; zůstaly otevřené úlohy, žádné datum ani venue nebyly domyšleny.
- Cesty rozšířeny do hloubky 2 přes Inseminační stanici, Mletý Standard, The Thinners a další účinkující Punkdistrofestu. Nové záznamy jsou pending; žádný produkční import.
- Aktuální počty: **304 kapel, 164 akcí, 124 míst, 396 zdrojů**.


- Do aktuálního seed katalogu znovu zapsán profil `band-iq-60-cz` včetně osmi doložených diskografických položek; vznik 1981/82 zůstává `formed:null`, protože zdroje uvádějí přelom dvou let. Rozpor u vydání `Punk'n'roll` (ČT 2001, Bandzone 2000, Czech Blade 2020) je výslovně zachován.
- Založeny historické eventy Létorocky v Žilině (prosinec 1982), Valná hromada v Praze (únor 1983), koncert v Ostravě-Radvanicích a undergroundová akce v Hnojníku (oba 1983) a přehlídka v Třanovicích s neznámým rokem.
- U Třanovic zachován celý doložený line-up v pořadí vystoupení: PbK I, Adolf Morgenstern, Radegast, PBK & Blues, IQ:60, Brachyblast a Druhá směna kovošrotu. Reportáž potvrzuje místní kulturní dům, ale ne rok ani přesný den.
- Založeny profily dalších účinkujících Krach, Třírychlostní Pepíček, Radegast, PBK & Blues, Brachyblast, PbK I, Adolf Morgenstern a Druhá směna kovošrotu. Žánr/původ zůstává unclassified tam, kde není doložen.
- Založena místa VŠD Žilina a Kulturní dům Třanovice pouze na úrovni `event_listing_only`; adresy ani konkrétní sály nebyly domýšleny.
- Další úkol: ověřit, zda třanovická přehlídka z Voknovin odpovídá koncertu IQ:60 v Třanovicích z roku 1983; dohledat přesná data a místa koncertů 1987–1988; doplnit archiv Bandzone 2015–2026 a potvrdit novodobé eventy post-event zdroji.
## Čertůf punk – svitavská punková síť (2026-12-01)

- Založen profil **Čertůf punk**: Svitavy, vznik 1988, punk. Historie a sestavy ověřeny především u vydavatelství Střílek Records a CzechMusic. Původní sestava: Fifi (zpěv), Čabas (basa), Blondýn (kytara), zpočátku půjčovaní bubeníci; v roce 1989 nastoupil Ludwig, později Samba. Po odchodu Fifi v listopadu 2005 nastoupil Kočka ze Sněžný Slepoty a kapela obnovila činnost v květnu 2006.
- Zpracován **Úmrtí Sida fest 2015** v Hospoda Pod Kopcem, Plzeň-Božkov (7.–8.2.2015). Plzeňská hudba uvádí deset účinkujících a přesné časy; Čertůf punk hrál 7.2. v 19:00.
- Zpracován **Úmrtí Sida fest 2018** (3.2.2018, Hospoda Pod Kopcem). Post-event report potvrzuje skutečné vystoupení deseti kapel; původně avizované Plexis a Apple Juice nevystoupily.
- Zpracován svitavský koncert **Jak to bylo… (aneb 21 let v chaosu)** (26.6.2009, Náměstí Míru) s Kentonem, Magnetikem a Čertůf punk. Scéna na náměstí není určena; venue nebylo založeno.
- Zpracován koncert v Zábřehu (11.4.2025, Klub Ve Zdi) s Našrot, Čertůf punk, Myši v savu, Punkce a Ztracenou generací. Přesná adresa klubu zůstává neověřena.
- Zpracován **Číro Fest 2025** (25.–26.4.2025, Modrá Vopice, Praha); Čertůf punk vystoupil 26.4. ve 22:00. Přidán celý dohledaný program festivalu.
- Zpracováno **Klobucké Punkování 2** (25.10.2025, KD Klobučan) s Volantem, Zputnikem, RozpoRem, Čertůf punk a Uhol Dopadu.
- Zpracovány festivaly roku 2026: **Detonator punk fest 12** (18.4., Zkušebna Art Club, Frýdek-Místek), **Punkplugged Acoustic Fest** (12.–13.6., Újezd u Přelouče), **Zatrest Fest vo.5** (20.6., Chomoutov), **Krasfest** (5.9., Sloup) a koncert ve Znojmě (3.10.) s T.D.O., Kudla v Zádech a Antikoncepcí.
- U tří venkovních akcí zůstává venue nevyplněno, protože zdroje uvádějí pouze obecný „letní parket“, „fotbalové hřiště“ a „koupaliště“. U znojemského koncertu je nejasné, zda „Jakub Tauber“ označuje místo nebo pořadatele. Žádné místo nebylo domyšleno.
- Založeny minimální profily dalších účinkujících, aby line-upy byly propojené; neověřené údaje zůstávají null a všechny nové entity pending.
- Aktuální počty: **344 kapel, 175 akcí, 125 míst, 414 zdrojů**. Produkční import neproveden.


## Čertůf punk – Buco slaví 50!!! (2026-12-01)

- Doplněn koncert **Buco slaví 50!!!** (1. 8. 2026, 19:00) v brněnském Unleaded Coffee. Detail Bandzone potvrzuje line-up Bloody Mary, Čertůf punk a Kudla v zádech; oficiální web klubu ověřuje Hybešovu ulici a profil místa Bandzone přesné číslo 437/46 a kapacitu 200 osob.
- Založen profil **Bloody Mary** (Brno, punk-rock'n'roll) podle Bandzone. Jde o novou prioritní českou punkovou větev k samostatnému průchodu koncertní historií.
- Nový event, venue a band jsou `pending`; event_status zůstává `unknown`, protože nebyl nalezen post-event důkaz. Přidány tři zdroje. Produkční import neproveden.
- Další otevřená větev Čertůf punk: detailně projít **Kunčický Kravál č. 23 (7. 8. 2026)**; ověřit úplný program, rozlišit duplicitní záznam festivalu v archivu Bandzone a navázat na další CZ/SK prioritní účinkující.


## Čertůf punk – Kunčický Kravál 2026 (2026-12-01)

- Přidán **Kunčický Kravál 2026 (vol. 23)**, 7. 8. 2026, 16:00–23:55, v areálu **Pod lipami, Letohrad-Kunčice**. Bandzone a Darkzin potvrzují úplný line-up 11 kapel. Oficiální archivy Iné Kafe a E!E potvrzují časy jejich vystoupení 21:00 a 23:00.
- Založen samostatný venue **Areál Pod lipami** se souřadnicemi z Darkzin a identifikací lokality přes regionální turistický portál. Je odlišen od Fotbalového hřiště TJ Sokol Kunčice pod Ondřejníkem.
- Doplněny minimální profily Ty Syčáci, Queens of Everything, frankie & the deadbeats, Stone Leek, Reflections of Karma a DiscoBalls. Queens of Everything je ověřena jako pražská punk-rock'n'rollová kapela a dostává vlastní prioritní větev; ostatní zůstávají unclassified, dokud nebude ověřena jejich identita/žánr.
- Skutečné odehrání festivalu ani jednotlivých setů není doloženo post-event zdrojem; event_status zůstává unknown a účasti announced. Všechny nové entity pending. Produkční import neproveden.
- Další větve: koncertní archiv Bloody Mary a Queens of Everything; otevřen úkol pro post-event potvrzení Kunčického Kraválu.


## Čertůf punk – další doložené koncertní stopy 2022 (otevřeno)

- V archivech byly nalezeny dva další kandidátní festivalové výskyty mimo dosud zpracované záznamy: **Punk Fest XV** (1.–2. 7. 2022, areál pod Chlístovskou skálou; zveřejněný program uvádí Čertůf punk 1. 7. ve 21:00) a **Fest Pod Parou 2022** (28.–30. 7. 2022, Na Bojišti, Trutnov; oficiální pořadatel potvrzuje zařazení Čertůf punk do line-upu).
- Tyto dva kandidáty zatím nepřidávám do event seedu: je třeba nejprve projít finální harmonogram, úplný program, konkrétní fyzická místa a ověřit, zda nejde o již existující eventy pod jiným názvem. Otevřen úkol `expand-certuf-punk-2022-festival-appearances`.


## Diskografie kapel – aktuální datový formát (2026-12-01)

- Diskografie se ukládá přímo do pole `discography` v JSON souboru příslušné kapely; samostatné soubory polem `discography` přímo v profilu kapely se nevytvářejí.
- Položka obsahuje pouze `year`, `title`, `format` a `reissue`; reedice je samostatné vydání s `reissue: true`.
- Zdroje diskografie se evidují obvyklým způsobem v registru zdrojů a u profilu kapely; do položek diskografie se další metadata nepřidávají.
- Předchozí pokus se samostatnými soubory diskografie je překonán. Staré záznamy diskografií AQVA SILENTIA a dalších kapel nebyly po vyčištění katalogu obnoveny; budou znovu zapsány do příslušných profilů při dalším výzkumu.
- Produkční import zůstává zakázán.


## Aqva Silentia – diskografie (2026-12-01)

- Doplněna diskografie již evidované kapely `band-aqva-silentia` do polem `discography` přímo v profilu kapely.
- Zapsáno pět doložených vydání: `Po nás potopa` (1997, MC), `Úděl Kassandry` (1998, MC), jeho CD vydání (1999, reedice), `Doba zrcadlová` (2003, CD) a `Otočte mapy` (2006, CD).
- Roky a nosiče prvních tří alb dokládá dobová recenze Metalopolis; rok a nosič posledního alba dobová recenze Fobia zine. Kapelní profil na Punk.cz výslovně uvádí u `Úděl Kassandry` MC v září 1998 a CD-ROM v následujícím roce.
- Reedice `Úděl Kassandry` je proto samostatná položka 1999 / CD / `reissue: true`. Remaster z roku 2003 není veden jako samostatná reedice, protože zdroj dokládá remastering, nikoli nové vydání na nosiči.
- Přidány tři zdroje, indexována diskografie. Produkční import neproveden.

## Změna rozsahu výzkumu – maximálně 2 hrany (2026-12-01)

- Na základě aktuálního pokynu je další výzkum omezen na **2 hrany od výchozí kapely**. Toto pravidlo nahrazuje starší instrukce v tomto checkpointu a starší texty požadující hloubku 10.
- Hrana 1: výchozí kapela → konkrétní akce.
- Hrana 2: akce → další doložení účinkující a fyzické místo konání.
- Nově nalezené kapely na druhé hraně se zapíší a propojí, ale jejich vlastní koncertní historie se v této větvi již neotevírá.
- Aktuální výchozí kapelou podle _status.json zůstává **Hrdinové nové fronty (HNF)**. PUNK PICNIC 15 (6. 8. 2022) je již propojen s HNF, dalšími pěti účinkujícími a Kulturním areálem Kamenité; čtyři účasti potvrzuje post-event report, dvě zůstávají pouze announced.
- Kontrola koncertu HNF ve Zborné (2. 11. 1985) nepřinesla spolehlivě identifikované další kapely ani konkrétní sál. Nic se proto nedoplňuje odhadem.
- Změna je pouze v pracovním rozsahu. Produkční import zůstává zakázán.


## HNF – Rockfest ’88 a Rocková bilance 88 (2026-12-01)

- Přidán samostatný event **Rockfest ’88 – Tvrdé jádro**, 1. 4. 1988 od 17:00, Malý sál Paláce kultury v Praze. Dobový plakát reprodukovaný v publikaci ÚSTR uvádí sedm účinkujících: Radegast, FPB, Majklův strýček, Visací zámek (na plakátu zkratka VZ), Zóna A, HNF a Už jsme doma. ČT Bigbít nezávisle potvrzuje vystoupení HNF na Rockfestu 1988. Účast HNF je confirmed; ostatní kapely zůstávají announced podle programu.
- Založeno historické místo **Palác kultury – Malý sál**. Adresa 5. května 1640/65 je ověřena u dnešního právního nástupce Paláce kultury; konkrétní sál je identifikován dobovým programem.
- Přidán event **Rocková bilance 88** (4. 12. 1988) v Paláci Lucerna. Pavel Štěpán v Paměti národa potvrzuje vystoupení HNF a identifikuje Lucernu; archiv Zóny A uvádí přesné datum a další účinkující Majklův strýček a Zónu A. Konkrétní sál Lucerny není doložen.
- Založeno historické venue **Palác Lucerna** na adrese Štěpánská 61, Praha 1. Přidány minimální profily účinkujících Radegast, FPB, Majklův strýček, Visací zámek, Zóna A a Už jsme doma; jejich další koncertní historie se v této dvouhranné větvi neotevírá.
- **Rockfest ’87:** nalezena nahrávka HNF označená Live in Rockfest 87; popis nahrávky uvádí Palác kultury a datum 24. 4. 1987, ale přesný den zatím není nezávisle potvrzen. Záznam proto zatím nevytvářím a nechávám jej jako otevřenou úlohu.
- Aktualizovány index, profily HNF, registr zdrojů a stav. Všechny nové entity zůstávají pending. Produkční import neproveden.
- Aktuální počty v seed katalogu: **12 kapel, 5 akcí, 3 místa, 0 turné, 35 zdrojů**.


## Změna rozsahu aktivní větve HNF – maximálně 5 hran (2026-12-01)

Toto pravidlo nahrazuje předchozí omezení HNF na 2 hrany a starší obecné pokyny pro 10 hran. Uživatel schválil maximální hloubku **5 hran**.

- Aktivní kořen zůstává **Hrdinové nové fronty (HNF)**.
- Hrana je jeden doložený vztah mezi dvěma entitami (např. kapela–akce, akce–místo, akce–další kapela, kapela–turné, turné–zastávka).
- Hrany 1–2 zůstávají prioritní a musí být důkladně ověřené; hrany 3–5 rozšiřují síť pouze přes konkrétně doložené vztahy.
- Každá nová relevantní akce se prověří na celý dostupný line-up a místo. Nové CZ/SK kapely se evidují a jejich koncertní síť lze dále rozvíjet, pokud se stále nachází do pěti hran od HNF.
- Zahraniční kapely lze zapsat jako účinkující doložené akce, ale jejich samostatnou koncertní historii nerozvíjet.
- Neopakovat existující entity; doplňovat stávající záznamy, zdroje a vazby. Neověřené účasti zůstávají označené jako announced/unknown.
- Po dosažení páté hrany se další větev nerozšiřuje. Nezakládat šestou hranu.
- Všechny výsledky zůstávají v `data/seed_priprava/jsons/`; produkční import je zakázán.

Aktuální stav při změně limitu: `current_depth=2`, `max_depth=5`. Dosavadní záznamy se nemění ani nemažou.


## HNF – derniéra v Žaláku a nová větev Masomlejn / Buřinky II (2026-12-01)

- Doplněna poslední koncertní událost HNF: **11. 12. 1988, Žalák, Ostrava–Mariánské Hory**.
- Kompletní doložený program večera: **Hrdinové nové fronty, Masomlejn, Buřinky II**. Magazín Patriot uvádí datum, místo i všechny tři kapely; oficiální historie Buřinek II potvrzuje jejich první koncert jako předskokanů Masomlejnu a HNF.
- Petr Štěpán v rozhovoru pro iDNES výslovně opravuje rozšířenou domněnku, že poslední koncert HNF proběhl v Lucerně: ostravský Žalák následoval přibližně o čtrnáct dní později. Rozhovor označuje záznam z 11. 12. 1988 za pravděpodobný; datum je samostatně výslovně uvedeno v Magazínu Patriot.
- Založeno historické venue **Žalák**, Přemyslovců 503, Ostrava–Mariánské Hory. Historický rockový sál je oddělen od jiných dnešních provozoven podobného názvu.
- Založen profil **Masomlejn** (Havířov, od 1986) podle ČT Bigbít a rozhovoru Ostravan.cz; doloženi zakladatel Martin Lukáš a původní spoluhráči.
- Založen profil **Buřinky II** (Ostrava, od 1987; původně Knedlík vzor 58) podle oficiální historie kapely. První koncert v Žaláku a přejmenování doloženy; sestava uvedena podle kapely.
- Hloubka sítě: hrana 1 HNF–derniéra; hrana 2 event–Masomlejn / Buřinky II / Žalák. Nové kapely jsou připravené pro rozpracování hran 3–5.
- Otevřeno: koncertní archivy Masomlejnu a Buřinek II, další akce v Žaláku a návazné CZ/SK kapely. Produkční import zakázán.

## Masomlejn a Buřinky II – historické profily a první koncerty (2026-12-01)

- Doplněn profil **Masomlejnu** o vznik v Havířově roku 1986, zakladatele Martina Lukáše, původní personální vývoj a popis crazy-punkového projevu. ČT Bigbít uvádí jak archivní video z „prvního koncertu“ v Brankách u Valašského Meziříčí (1986), tak koncertní premiéru na Mixuláši v olomouckém S-klubu na konci roku 1986. Protože jde o dvě nesnadno slučitelné informace, první koncert zatím není převeden na samostatný event a rozpor zůstává výslovně zaznamenán.
- Doplněn profil **Buřinek II** o vznik koncem roku 1987 pod názvem Knedlík vzor 58, původní sestavu, první koncert v Žaláku v prosinci 1988, přejmenování před vystoupením, druhý koncert v Dolní Lhotě na jaře 1989, další doložené etapy, přejmenování na Buřinky III a návrat názvu Buřinky II v roce 2025.
- První koncert Buřinek II je již propojen s existujícím eventem `event-hnf-derniere-zalak-1988-12-11`; nový event se nevytvářel.
- ProjektPunk potvrzuje dochované nahrávky Buřinek II: Live Ostrava (1988), Rockfest (1990), Mrtvot (1990), Live Vyšní Lhoty (1991), další Live Ostrava (bez roku) a Live Vilímkovice (1995). Samotné názvy nahrávek nejsou dostatečným důkazem přesného data, programu ani místa akce; záznamy se proto zatím nezakládají.
- Otevřeno: rozřešit rozpor u prvního koncertu Masomlejnu; dohledat přesné termíny, line-upy a prostory dalších koncertů obou kapel. Hloubka sítě zůstává 2; jejich další koncerty budou třetí hranou od HNF.
- Produkční import neproveden.


## Buřinky II – druhý koncert, Smejči forever a návrat v Barráku (2026-12-01)

- Rozšířena větev od Buřinek II do hloubky 4. ČT Bigbít potvrzuje jejich druhý koncert na jaře 1989 v Dolní Lhotě společně s MCH Bandem. Založen event s neznámým přesným datem a bez venue; založen minimální profil MCH Bandu podle ČT Bigbít.
- Zpracována vzpomínková akce **Smejči forever** (9. 11. 2019) v restauraci **U Pošty / U Pavlíka**, Ostrava-Třebovice. Oficiální historie Buřinek II potvrzuje datum a místo; dochované video potvrzuje vystoupení Buřinek III. Následný report potvrzuje také Čierne more a uvádí, že původně avizovaný Štolwerk nakonec nevystoupil. Založeno venue bez neověřené adresy a minimální profil Čierne more.
- Zpracován koncert **Buřinky II – znovuzrození v Barráku** (25. 1. 2025, 19:00), Barrák Music Club, Ostrava. Archiv klubu uvádí Buřinky II, IQ:60 a Marxovu tchýni; Bandzone archiv IQ:60 uvádí stejný koncert. Skutečné odehrání všech setů zůstává `unknown`, účasti `announced`, dokud nebude nalezen post-event důkaz. Založeno venue Barrák s oficiální adresou a profily IQ:60 a Marxovy tchýně.
- Aktuální počty: **18 kapel, 9 akcí, 6 míst, 0 turné, 50 zdrojů**. Aktivní hloubka je 4 z maximálních 5. Všechny záznamy zůstávají pending. Produkční import neproveden.
- Otevřeno: přesné datum a prostor koncertu v Dolní Lhotě 1989; adresa U Pošty; post-event potvrzení Barráku 2025; další koncertní síť IQ:60 a Marxovy tchýně v rámci zbývající hrany.


## Buřinky II + IQ:60 – Stolárna Havířov (2025-05-23)

- Doplněn koncert **Buřinky II + IQ:60**, 23. 5. 2025 od 19:00, **Stolárna Club Havířov**. Koncertní archiv IQ:60 a archiv Darkzin uvádějí stejný termín, místo a program.
- Založeno venue Stolárna s adresou Lašská 19, 736 01 Havířov – Město podle oficiálního webu. Obě účasti zůstávají `announced` a `event_status` `unknown`, protože nebyl nalezen samostatný post-event report.
- Aktuální počty: **18 kapel, 10 akcí, 7 míst, 0 turné, 52 zdrojů**. Aktivní hloubka zůstává 4 z maximálních 5; produkční import neproveden.


## Změna rozsahu rekurze – 5 hran od každé hledané kapely (2026-12-01)

- Uživatel upřesnil, že limit **5 hran platí samostatně od každé kapely, která je předmětem výzkumu**.
- Každá nově objevená CZ/SK prioritní kapela zařazená do fronty dostává vlastní výchozí bod a vlastní limit pěti hran. Hloubka se neodečítá od vzdálenosti původního kořene HNF.
- Tím se ruší dosavadní interpretace jediné globální hloubky sítě jako společného limitu. Hodnota `current_depth` u HNF nadále popisuje pouze větev od kořene HNF; nesmí blokovat samostatné větve s limitem pěti hran dalších kapel.
- U každé větve se sledují doložené vazby, celý line-up, místa, festivaly a související akce. Již existující záznamy se doplňují bez opakování a bez duplicit.
- Zahraniční kapely evidované jen jako účinkující nedostávají vlastní výzkumnou větev. Produkční import zůstává zakázán.


## Rekurzivní větev – Marxova tchýně / Festival mrtvých kapel (1. 12. 2026)

- Z oficiální historie Buřinek II doplněn **Festival mrtvých kapel**, 4. 7. 2003, Tenisák, Děhylov.
- Uvedený program: Buřinky II, Marxova tchýně, Úspěch, Hazard a Vabank. Založeny minimální profily účinkujících, u nichž nebyla bezpečně ověřena žánrová klasifikace nebo přesná identita.
- Profil kapely Hazard na Bandzone potvrzuje vzpomínkovou akci v roce 2003 a účast Buřinek II, Marxovy tchýně a Vabanku, ale nazývá ji „Noc mrtvých kapel“ a Úspěch nezmiňuje. V seedu je zachován název a úplný program z podrobnější oficiální historie Buřinek II; rozdíl je popsán v poznámce eventu.
- Založeno historické venue **Tenisák**, Děhylov, s adresou Ke Koupališti 161/14. Oficiální web TJ Sokol Děhylov potvrzuje, že hospůdka TENISÁK funguje v budově sportovního zázemí od roku 1995.
- IQ:60: doplněn historický údaj o jediném koncertu první sestavy ve sklepních prostorách klubu mladých v Havířově a premiéře obnovené sestavy na Létorockách na VŠD v Žilině v prosinci 1982. Přesná data a prostory nebyly domýšleny.
- Doplněna ověřená diskografie IQ:60: Nahrávky 1983 (demo), Punk’n’roll (CD, 2001), Pivo není voda (CD, 2022) a Strach (EP, 2024).
- Aktuální počty po zápisu: **21 kapel, 11 akcí, 8 míst, 0 turné, 56 zdrojů**. Produkční import neproveden.

### Otevřené navazující kroky
- Rozšířit koncertní historii Marxovy tchýně po návratu v roce 2003 a ověřit výroční koncert v Barráku.
- Prověřit Rock and Roll v srdci ve Stolárně 9. 2. 2019: městská kronika potvrzuje IQ:60, Vixlajvant, Sorefingers a Panthenol; před zápisem akce vyřešit identitu Panthenolu a pravopis kapely Vixlajvant/Vixlaivant.


## Rekurzivní větev – Marxova tchýně / otevření Rock Hillu (1. 12. 2026)

- Doplněn koncert **Otevření klubu Rock Hill**, 4. 10. 1991, Ostrava – Hulvácký kopec.
- Městská encyklopedie Ostravy uvádí účinkující Marxova tchýně, Marcel Woodman a Katka a její pistolníci; rozhovor Ostravanu nezávisle potvrzuje vystoupení Marxovy tchýně v původním Rock Hillu právě 4. října 1991.
- Založeno samostatné historické venue **Rock Hill (historický klub, Hulvácký kopec)** bez adresy, protože přesná adresa nebyla ověřena. Nesmí se sloučit s novodobým Rock Hill Music Clubem v jiné lokalitě.
- Účinkující „Marcel Woodman“ je veden pod dobovým označením ze zdroje a zatím není slučován s kapelou Rock & Roll Band Marcela Woodmana; identita vyžaduje další ověření.
- Aktuální počty: **23 kapel, 12 akcí, 9 míst, 0 turné, 58 zdrojů**. Produkční import neproveden.


## Rekurzivní větev – IQ:60 / Rock and Roll v srdci (1. 12. 2026)

- Zapsán benefiční koncert **Rock and Roll v srdci – benefiční koncert pro Dalibora**, 9. 2. 2019, 19:00, Stolárna Club Havířov.
- Kompletní line-up IQ:60, Vixlaivant, Sorefingers a Panthenol potvrzuje kronika města Havířova; shodný termín, místo a program uvádějí také koncertní archivy Bandzone IQ:60 a Panthenolu.
- Založeny profily Vixlaivant (Havířov, rock-punk), Sorefingers (Havířov, rock-grunge) a Panthenol (Tišnov, punk-rock). Pravopis Vixlaivant je sjednocen podle vlastního profilu kapely; varianta Vixlajvant v městské kronice je zachována jako pramenná odchylka.
- U Panthenolu doplněna diskografie: Můj svět (2015, CD), Mám pocit (2018, CD), Svobodu všem (2021, EP). Panthenol a Vixlaivant jsou novými prioritními CZ kapelami a dostávají vlastní samostatné desetih rané větve.
- U Sorefingers je podle kroniky města doložen vznik kolem roku 2010; kapela zůstává mimo punkovou prioritu a její profil se zatím dále nerozvíjí.
- Aktuální počty: **26 kapel, 13 akcí, 9 míst, 0 turné, 65 zdrojů**. Produkční import neproveden.


## Rekurzivní větev – Panthenol / návratový koncert (1. 12. 2026)

- Zapsán první koncert Panthenolu po obnovení činnosti: **12. 1. 2013, 19:00, Kavárna U Kina, Tišnov**. Šlo o soukromou akci „Sami sobě“ a oslavu 40. narozenin kytaristy Aleše Havránka.
- Post-event report Metal-Line potvrzuje program Panthenol + Pátá ruka; rozhovor s Alešem Havránkem nezávisle potvrzuje, že šlo o první koncert po téměř dvacetileté pauze.
- Založeno historické venue Kavárna U Kina na adrese Brněnská 152, Tišnov podle reportu a místního katalogu. Založen profil Páté ruky.
- Nový event je první hranou samostatné větve Panthenolu. Další krok: projít jeho koncertní archiv 2013–2026, rozšířit line-upy, místa a související kapely.
- Aktuální počty: **27 kapel, 14 akcí, 10 míst, 0 turné, 68 zdrojů**. Produkční import neproveden.


## Kontrola a oprava vazeb v seed katalogu (2026-12-01)

- Provedena kontrola všech 14 eventů, 27 indexovaných kapel, 10 míst, 68 zdrojů a mapování `_index.json`.
- Všechny existující `bands[].band_key`, `venue_key` a `sources[].source_key` v eventech míří na existující záznamy. Odkazy na zdroje v profilech kapel a míst jsou v registru zdrojů.
- Opraveny chybějící zpětné vazby `event_ids`: HNF → derniéra v Žaláku (11. 12. 1988); Šanov 1, Aqva Silentia, Davová Psychóza, Hasiaci prístroj a Nekultura → PUNK PICNIC 15 (6. 8. 2022). U Nekultury a Aqva Silentia zůstává účast `announced`; doplnění identifikátoru akce nemění stupeň potvrzení účasti.
- Všechny existující `event_ids` nyní odpovídají skutečným položkám `bands[]` v eventech; nebyla změněna žádná potvrzená/ohlášená účast ani stav akce.
- Zjištěn neindexovaný soubor `undefined` s pracovním profilem Houba. Soubor používal nekompatibilní `sources[].key` místo `source_key` a odkazoval na zdroje, které v registru nebyly. Kandidát nebyl automaticky připojen k eventu: archiv Houby uvádí 28. 10. 2006 „Neziskovky neziskovkám II“, zatímco archiv Punk Floid a Bandzone uvádějí „III“. Rozpor je ponechán jako otevřený výzkumný úkol, bez vymyšlené venue nebo vazby.
- Podklady k otevřenému kandidátu: https://archiv.houba.info/koncerty.php?odehrane=ano ; https://www.punkfloid.com/2006-archiv-koncertu ; https://bandzone.cz/punkfloid?at=gig&cd=1&gy=2006 .
- Neindexovaný soubor `undefined` byl odstraněn z katalogové složky; informace potřebné k jeho bezpečnému obnovení jsou zachovány v tomto checkpointu a v `_status.json`.
- Počty indexovaných entit zůstávají 27 kapel, 14 akcí, 10 míst, 0 turné a 68 zdrojů. `_index.json` zůstává beze změny, protože všechny katalogové entity jsou v něm již správně uvedeny. Produkční import nebyl proveden.

## Bon Pari – vazba na Znouzectnost a společný koncert 2014 (1. 12. 2026)

- ČT Bigbít výslovně uvádí, že Bon Pari ovlivnili vznik plzeňské Znouzectnosti a že se Znouzectnost k Bon Pari hlásí. Jde o historickou inspirační vazbu, nikoli o personální propojení.
- Založen samostatný profil Znouzectnosti jako prioritní české punkové kapely; její další koncertní historie je novou samostatnou větví.
- Plzeňská hudba uvádí společný koncert Bon Pari a Znouzectnosti dne 26. 12. 2014 v Divadle pod lampou, začátek 20:30. Založen event s oběma kapelami a venue. Bez post-event dokladu zůstávají účasti announced a event_status unknown.
- Založeno venue Divadlo pod lampou, Havířská 11, Plzeň; oficiální web potvrzuje adresu a vznik hudebního klubu v roce 1990.
- Beat Salon 1983: stále potvrzeno pouze pořadí Moped, Společenství Bédy Foltýna, Bon Pari; přesný termín a místo se nepodařilo doložit. Rozhovor s Karlem Šůchou nezávisle potvrzuje, že Společenství Bédy Foltýna skončilo druhé za Mopedem.
- Otevřeno: dohledat úplný archiv Beat Salonu, post-event potvrzení koncertu 2014, rozpracovat samostatnou koncertní historii Znouzectnosti a pokračovat přes vazby na další příbramské/plzeňské kapely.


## IQ:60 – koncertní návrat, dvojkoncert 2019

- Z archivu Bandzone byly doplněny dva samostatné eventy dne **12. 10. 2019**: odpolední vystoupení na oslavách 50. výročí Gymnázia Komenského v Havířově (16:15–17:00) a večerní **Sokolík Rockfest 2019** ve Frýdku-Místku (od 18:00).
- Následná reportáž na profilu kapely potvrzuje odehrání obou koncertů; u Sokolíku popisuje set IQ:60. Účasti jsou confirmed, eventy occurred.
- Založena místa Gymnázium Komenského Havířov (adresa z oficiálního webu) a Klub Sokolík (adresa z místního katalogu; historická adresa v roce 2019 zatím není nezávisle potvrzena).
- Line-up Sokolík Rockfestu zůstává částečný, protože použité zdroje neuvádějí úplný program. U školní oslavy není doložen další hudební program ani konkrétní sál.
- Katalog: **16 kapel, 14 akcí, 7 míst, 0 turné, 33 zdrojů**. Produkční import neproveden.


## IQ:60 – Třanovice 1982: samostatný festivalový ročník

- Paměť národa uvádí v popisku fotografie IQ60 jako účinkující na festivalu v Třanovicích v roce **1982**. Životopis Radomíra Kisse potvrzuje pořádání festivalů na statku jeho babičky v letech 1982 a 1983.
- Akademická práce Jakuba Doležala potvrzuje první ročník v roce 1982 na statku (cca 250 návštěvníků), další ročník 1983, třetí po roční pauze v kulturním domě a poslední ročník 1986.
- Založen samostatný event event-iq60-tranovice-festival-1982, s potvrzenou účastí IQ:60. Přesné datum a fyzické místo/usedlost nejsou známy, proto zůstává venue null.
- Tato akce není sloučena s pozdější přehlídkou popsanou ve Voknovinách 1988/04; její rok není bezpečně přiřazen k některému ročníku.
- Katalog: **16 kapel, 15 akcí, 7 míst, 0 turné, 35 zdrojů**. Produkční import neproveden.


## Oprava názvů event souborů IQ:60

- Akce s doloženým rokem 1982 jsou nyní v `event_1982_iq.json`; akce s doloženým rokem 1983 v `event_1983_iq.json`, i když přesný den není znám. Neznámé přesné datum se zapisuje jako `date_from:null` a `date_to:null`, doložený rok do pole `year`.
- `event_unknown_iq.json` zůstává pouze pro třanovickou přehlídku z Voknovin, u níž není doložen ani rok.
- Metodika kapitoly 10 byla upravena, aby se soubory třídily podle známého roku konání, nikoli podle úplnosti data.


## Radegast – historický profil a první koncertní síť (1. 12. 2026)

- **Radegast (Havířov)**: profil doplněn podle ČT Bigbít, CzechMusic, Bandzone, Christiania a dalších historických pramenů. Činnost 1981–1993; neformální počátek 1981, pevnější sestava kolem 1984, veřejné koncerty od 1985, přestávka 1986–1987. Akademická práce uvádí vznik kolem 1983, rozpor je ponechán v poznámce.
- Sestavy: Milan Jonšta, Jaroslav „Semiš“ Sonnek, Miroslav „Zrzek“ Staněk; později Jiří „Bobeš“ Prokš, Pavel „Eskimo“ Kaniok, Dana Kalousová, Josef Jano a Jiří „Ďábel“ Pavlica.
- Diskografie rozšířena o dema 1986/1989, živé nahrávky a kompilace, Otrávenou generaci (1992) a Demos 86/89 (2021). Neověřené formáty zůstávají null.
- Zapsané akce: Stará Lysá 1985 (rozpor data 7. 9. / 4. 10.), ostravské krajské kolo Rockfestu 1987, Rockfest ’88 – Tvrdé jádro 1. 4. 1988, Majáles VŠCHT Pardubice 1. 5. 1990 a Sokolovna Čechovice (1990, přesný den neznámý). Všechny záznamy zůstávají pending; plánované účasti 1990 jsou announced.
- Rockfest ’88 má line-up Radegast, FPB, Majklův strýček, VZ, Zóna A, HNF a Už jsme doma; pouze účast Radegastu je potvrzena i historickým profilem ČT.
- Květnový program Voknovin 1990 rozšířil síť o Gun Dreams, Bokomaru, Fleret, Bez ladu a skladu, Petra Lulku, Garáž, Visací zámek, Hudbu Praha, Zeměžluč, Czechcore S. R. K., Přesovves, A. D. M. a Elektrickou svini. Nové profily jsou zatím unclassified, dokud nebude ověřena jejich samostatná identita a žánr.
- Nové historické zdroje jsou v `source_radegast.json`; místa Palác kultury – Malý sál, prostor mezi bloky B/C kolejí VŠCHT a Sokolovna Čechovice jsou vedena pouze jako `event_listing_only`, bez neověřených adres.
- Otevřené: Valmez a Havířov 1985; Pardubice, Havířov a Brno 1987; přesné datum a line-up ostravského krajského kola Rockfestu; koncert KD Novodvorská v prosinci 1989 je zatím jen komentář na Bandzone; další koncerty 1989–1993. Ověřit, zda Stará Lysá 7. 9. a 4. 10. 1985 označují jednu nebo dvě akce.
- Aktuální katalog: **35 kapel, 20 akcí, 10 míst, 45 zdrojů, 0 turné**. Produkční import zakázán.


## Radegast – další koncertní vazba: Ostrava, restaurace Družba (2026-12-01)

- Česká televize v historickém profilu Klece uvádí společný koncert kapel **Klec, Radegast, IQ:60 a Brachyblast** v ostravské restauraci Družba. Organizátorem byl Vlastimil Dlabaja; po akci byl předvolán k výslechu StB.
- Založen nedatovaný event `event-radegast-ostrava-druzba-unknown-date`. Rok, přesný den a konkrétní fyzická identita restaurace zůstávají neznámé, venue proto není přiřazeno.
- Doplněn profil Klec jako unclassified a zpětné vazby účastníků.
- Stará Lysá: Plexis archiv uvádí 7. 9. 1985; Bandzone Radegastu potvrzuje živý záznam ze Staré Lysé 1985 s FPB a Plexis; Fobiazine uvádí 4. 10. 1985 a čtyři kapely. Konflikt dat zůstává otevřený.
- Aktuální katalog: **36 kapel, 21 akcí, 10 míst, 46 zdrojů, 0 turné**. Produkční import zakázán.


## Rekurzivní propojení Radegast → Masomlejn (2026-12-01)

- Jiří „Bobeš“ Prokš a Dana Kalous působili v Radegastu a následně v havířovském Masomlejnu; ČT uvádí založení Masomlejnu Martinem Lukášem v roce 1986 a žánrové zařazení crazy punk.
- Masomlejn byl přidán jako samostatný prioritní kořen `band-masomlejn-cz`.
- Zapsány akce Mixuláš 1986 (S-klub Olomouc), Branky u Valmezu 1986, Havířov duben 1987 a ostravské krajské kolo Rockfestu 1989. Přesná data a místa zůstávají null tam, kde je zdroje neuvádějí.
- Venue S-klub je samostatné místo; historická adresa pro rok 1986 není ověřena.
- Katalog: **37 kapel, 25 akcí, 11 míst, 49 zdrojů, 0 turné**. Produkční import zakázán.


## Radegast – koncertní síť 1985–1987 a M-klub ve Valmezu (2026-12-01)

- ČT Bigbít výslovně potvrzuje koncerty Radegastu v roce 1985 ve Valmezu, Havířově a Staré Lysé; pro první dvě města jsou založeny samostatné eventy bez domyšlených dnů a prostorů.
- Pro rok 1987 ČT uvádí úspěšné koncerty v Pardubicích, Havířově a Brně; založeny tři samostatné městské eventy s přesným rokem a neznámým dnem.
- Ostravské krajské kolo Rockfestu 1987 se konalo v prosinci; přesný den a úplný program zatím nejsou známy.
- ČT článek o Rytmické mládeži potvrzuje existenci M-klubu ve Valašském Meziříčí a jeho pravidelný týdenní hudební program. Založeno venue `venue-m-klub-valasske-mezirici`, ale není spojeno s konkrétním koncertem Radegastu, protože místo jeho vystoupení ve Valmezu nebylo doloženo.
- Přes personální vazbu Jiřího „Ďábla“ Pavlici (Klec → Radegast) a vydavatelství Rytmická mládež se otevírají další větve: Katafalk, Středně rychlé šípy, Piráti klidných vod, Kmochova paralýza, Slepé střevo, Třírychlostní Pepíček a valmezské kapely.
- Katalog: **37 kapel, 30 akcí, 12 míst, 50 zdrojů, 0 turné**. Produkční import zakázán.

## Radegast – Třanovice a otevřená stopa Rockfestu 1987 (2026-12-01)

- Znovu prověřena dobová reportáž „Severní Morava taky žije“ ve Voknovinách 1988/04. Popisuje začátek října v Třanovicích, koncert od 19:00 v místním kulturním domě a pořadí sedmi kapel: PbK I, Adolf Morgenstern, Radegast, PBK & Blues, IQ:60, Brachyblast a Druhá směna kovošrotu.
- Existující event `event-iq60-tranovice-showcase-unknown-year` byl doplněn o čas začátku 19:00 a celý doložený line-up; žádná duplicitní akce nevznikla. Rok zůstává null: bibliografický katalog řadí Voknoviny 4/1988 do ledna 1988, takže říjen 1987 je pravděpodobný, ale reportáž rok výslovně neuvádí. Přesný den také není doložen.
- Nově prověřena fotogalerie Punk.cz „Rockfest – Palác kultury – Praha – 1987“. Popisek řadí fotografii Radegastu mezi snímky z pražského Rockfestu 1987. ČT však popisuje ostravské krajské kolo v prosinci 1987 a postup do pražského finále v dubnu 1988. Rozpor není vyřešen; přidán zdroj `source-radegast-punkcz-rockfest-1987` pouze jako otevřená stopa, nový event nebyl založen.
- Přesné datum a úplný program ostravského krajského kola Rockfestu 1987 se nepodařilo dohledat. KD Novodvorská v prosinci 1989 zůstává jedinou neověřenou vzpomínkou návštěvníka Bandzone. Pro roky 1991–1993 nebyl nalezen další konkrétní koncertní termín; diskografie a existence kapely do roku 1993 samy o sobě konkrétní koncert nedokládají.
- Aktuální katalog po zápisu: **37 kapel, 30 akcí, 12 míst, 51 zdrojů, 0 turné**. Index zdrojů aktualizován; produkční import neproveden.
- Další krok: rozplést chronologii pražského Rockfestu 1987 versus ostravské krajské kolo; hledat dobové programy/ohlasy ostravského kola, ověřit KD Novodvorská a pokračovat po koncertních archivech 1988–1993. Poté rozvinout další havířovsko-valmezské kapely do hloubky 10 hran.

## Středně rychlé šípy – nová havířovská větev (2026-12-01)

- ČT Bigbít potvrzuje kapelu Středně rychlé šípy z Havířova, působící v letech 1985–1986. Sestava: Luboš „Hubert“ Niesner (zpěv), Oldřich „Medvídek“ Juran (baskytara; zároveň Klec), Kláda (kytara) a Pavel „Mladý Ďábel“ Pavlica (bicí).
- V září 1986 pořídil Jiří „Bobeš“ Prokš (Radegast a Masomlejn) jejich sedmipísňovou nahrávku. Doprovodné sbory nazpívali členové Radegastu a Klece. Po nahrávání se skupina rozešla.
- Založen profil `band-stredne-rychle-sipy-cz` v `band_stredne-rychle-sipy_cz.json`. Přidána doložená kompilace `Razie 86` (LP, 2021), na níž jsou skladby „Hrdina naší doby“ a „Hvězdy“; původní nahrávku nelze zaměňovat za rok vydání LP.
- Přidány zdroje ČT Bigbít a tracklist Punkdistro do `source_st.json`; článek Jiřího Prokše v magazínu Uni byl propojen jako třetí podpůrný zdroj bez duplikace zdrojového záznamu.
- Uni článek uvádí, že snad proběhl koncert v Dělnickém domě s kapelami včetně Středně rychlých šípů. Formulace je nejistá, proto nebyl vytvořen event ani venue a účast se nepovažuje za potvrzenou.
- Nová kapela byla přidána mezi samostatné prioritní kořeny s vlastním limitem 10 hran. Aktuální katalog: **38 kapel, 30 akcí, 12 míst, 53 zdrojů, 0 turné**. Indexové cesty, jedinečnost ID a zdrojové vazby ověřeny; produkční import neproveden.

## Havířovsko-valmezská síť – Třírychlostní Pepíček, Slepé střevo a Kmochova paralýza (2026-12-01)

- **Třírychlostní Pepíček:** znovu prověřen profil ČT Bigbít. Potvrzuje založení na jaře 1982, sestavu Petr „Karkula“ Randula, Jiří Dvořák a Jiří „Bobeš“ Prokš; první vystoupení v Havířově v srpnu 1982, Valnou Hromadu v Brně na podzim 1982 a dvě vystoupení v Praze v roce 1983. Založeny čtyři samostatné eventy s rokem a městem, bez domyšleného dne či venue. Dochovaný záznam z parníku Jazzové sekce (1983) nebyl bez jistoty přiřazen k jedné z pražských zastávek. Profil byl rozšířen a soubor opraven na metodicky správný název `band_triryrychlostni-pepicek_cz.json`; původní chybný soubor odstraněn a index aktualizován.
- **Slepé střevo:** ČT Bigbít a Paměť národa potvrzují vznik Petrem Fialou ve Valašském Meziříčí v roce 1983, první veřejné vystoupení na Beatové lize v létě/červnu 1983 a vazbu na Petra Randulu z Třírychlostního Pepíčka. Retrospektiva Všezvěst uvádí jediný koncert v Dolní Bečvě v roce 1984 a nahrání repertoáru v dubnu–květnu 1985. Založen profil a dva eventy; přesná data a venue zůstávají neznámé. Profil zahrnuje krycí názvy Fíkus a Rytmus 84 a kazetu Nečum a tleskej (1985).
- **Kmochova paralýza:** Ministerský profil Radomíra Kisse potvrzuje jeho působení jako saxofonisty od roku 1987, recesistickou undergroundovou dechovku, festival ve Věrovanech na jaře 1989 a rozehnaný koncert v hospodě v Mostech u Českého Těšína. ProjektPunk eviduje koncertní nahrávku Live Tovačov z dubna 1989. Založen profil a tři eventy; Mosty zůstávají bez roku, Věrovany bez přesného dne a areálu, Tovačov bez přesného dne a venue.
- **Katafalk a Piráti klidných vod:** ČT Bigbít je jmenuje v přehledu havířovské scény: Katafalk jako hardcoreovou kapelu, Piráty klidných vod jako punkovou kapelu závěru 80. let. Založeny minimální profily s neznámým rokem vzniku, sestavou, diskografií a koncerty. Samostatný výzkum obou kapel je otevřený.
- Přidány zdrojové soubory `source_tr.json`, `source_sl.json`, `source_km.json`; rozšířen `source_radegast.json`. Nové eventové soubory: `event_1982_tr.json`, `event_1983_tr.json`, `event_1983_sl.json`, `event_1984_sl.json`, `event_1989_km.json`, `event_unknown_km.json`.
- Nové aktivní kořeny: Třírychlostní Pepíček, Slepé střevo, Kmochova paralýza, Katafalk a Piráti klidných vod. Všechny mají hloubku výzkumu až 10 hran; zatímní profily nejsou označeny jako dokončené.
- Katalog po zápisu: **42 kapel, 39 akcí, 12 míst, 60 zdrojů, 0 turné**. Ověřeny všechny indexové cesty, jedinečnost nových klíčů, zdrojové vazby, event–band vazby a oprava názvu souboru Třírychlostního Pepíčka. Produkční import neproveden.
- Další krok: rozvinout Slepé střevo přes Happyend, Korozi, Mňágu & Žďorp, Valnou Hromadu a Valašský špalíček; dohledat konkrétní programy a nahrávky Třírychlostního Pepíčka; pokračovat v historii Katafalku, Pirátů klidných vod a Kmochovy paralýzy. Paralelně se vrátit k otevřeným koncertním stopám Radegastu 1987–1993.

## Valmez → Happyend, Koroze, Mňága & Žďorp; Antirockfest 1987 (2026-12-01)

- **Třírychlostní Pepíček – zpřesnění Prahy:** přímá vzpomínka Petra Randuly v magazínu Uni upřesňuje tři pražské koncertní produkce: 25. 2. 1983 v Čáslavské a dvojkoncert 26. 2. 1983 v Žižkovském divadle. Dva dosavadní obecné eventy byly doplněny přesnými daty a místy; dvojkoncert 26. 2. je veden jako jedna akce se dvěma produkcemi. Tím se vysvětluje rozdíl proti stručnějšímu údaji ČT, která uvádí dvě pražská vystoupení. Založeno historické venue Žižkovské divadlo, adresa Štítného 520/5, Praha 3; historický název se používal 1976–1989. Čáslavská zůstává bez identifikovaného venue.
- **Happyend:** ČT potvrzuje činnost 1985–1987, sestavu, první koncert zajištěný dramaturgem M-klubu, účast na Rockfestech 1986 a 1987, kazetu …Happyend! (1986) a video z koncertu v ostravském klubu Delta (1987). Založen profil a čtyři eventy: první koncert ve Valašském Meziříčí (rok a prostor neznámé), Rockfest 1986, Rockfest 1987 a Delta Ostrava 1987. První koncert nebyl přiřazen přímo M-klubu, protože zdroj uvádí pouze dramaturga klubu, nikoli výslovně místo konání. Oba Rockfesty jsou propojeny s již existujícím venue Palác kultury.
- **Koroze:** založen profil valmezské punkové kapely. ČT ji uvádí v první polovině 80. let a zmiňuje pozdější označení Knorrovo těleso. Přesný rok vzniku, sestava, diskografie a koncerty zůstávají otevřené.
- **Mňága a Žďorp:** založen profil navazující alternativně-rockové skupiny, vzniklé v květnu 1987 z okruhu bývalých členů Slepého střeva. Zapsána koncertní premiéra na Valašském špalíčku v červnu 1987. Kapela není klasifikována jako punk. ČT dále uvádí, že její členové byli na Antirockfestu 1987 v Oskavě kontrolováni StB; tato přítomnost není důkazem vystoupení, proto Mňága není v line-upu festivalu.
- **Smrt mladého sebevraha:** založen profil punkové kapely z Valašského Meziříčí, vzniklé v květnu 1987. Punk.cz uvádí první zkoušku 6. 6. 1987 a první koncert 27. 6. 1987 na Antirockfestu v Oskavě. Založen event Antirockfest 1987 a historické venue Statek Janka Soldána v Oskavě-Libině; přesná adresa statku zůstává neznámá. ČT a Paměť národa potvrzují, že se na statku konaly ročníky Antirockfestu 1986 a 1987.
- Přidány zdroje `source_he.json`, `source_va.json`, `source_mn.json`, `source_ro.json`, `source_an.json`, `source_sm.json`; rozšířeny `source_tr.json` a `source_sl.json`. Přidány profily Happyend, Koroze, Mňága a Žďorp a Smrt mladého sebevraha; nová venue Žižkovské divadlo a Statek Janka Soldána.
- Katalog po zápisu: **46 kapel, 45 akcí, 14 míst, 69 zdrojů, 0 turné**. Všechny nové entity a vazby jsou zařazeny do indexu. Produkční import neproveden.
- Další krok: rozvinout Smrt mladého sebevraha přes demo Veselý hřbitov a další koncerty; dohledat konkrétní programy Antirockfestu 1986–1987; prověřit Korozi/Knorrovo těleso, Happyend a další valmezské projekty (Velký Plytkoš, Minimální orchestr, Betula Pendula, Ciment). Poté pokračovat koncertní historií Mňágy a Žďorp a vrátit se k otevřeným stopám Radegastu.


## Smrt mladého sebevraha – diskografie a koncerty 1987–1989 (2026-12-01)

- Bandzone upřesňuje mezisestavu po odchodu Jiřího Fialy a Jindřicha Spilky: krátce zpíval Toncek a baskytaru hrál Borek Fridrich. V této sestavě proběhl jeden koncert na místním Rockovém pódiu ve Valašském Meziříčí; přesný rok, datum ani fyzické místo nejsou uvedeny. Založen samostatný nedatovaný event bez venue.
- Na jaře 1988 se vrátil Jindřich Spilka a vznikla sedmnáctiskladbová kazeta, jejíž druhá část byla dotočena v červnu. Samostatně doložené sedmiskladbové demo **Veselý hřbitov** není totéž co sedmnáctiskladbová kazeta. „Veselý hřbitov“ je zároveň přezdívka Valašského Meziříčí, nikoli alternativní název kapely.
- Diskografie doplněna o demo Veselý hřbitov (rok neznámý), kazetu Smrt mladého sebevraha (nahrávka 1988), kazetovou reedici Black Point (1991) a 17skladbové LP vydání z 10. 4. 2020. Neznámý rok prvního dema zůstává null.
- Bandzone i Punk.cz potvrzují další koncert SMS v červnu 1989 v hostinci Na Pile v Olomouci; u mikrofonu byl hostující Ivoš Kachtík. Založen samostatný event s rokem 1989 a měsícem uvedeným v popisu, bez vymyšleného dne, a historické venue Hostinec Na Pile bez neověřené adresy.
- Přidány tři zdroje (Bandzone, Crumpit, Supraphonline), rozšířen profil SMS a aktualizovány eventové vazby. Indexové vazby kapela–event, event–venue a entity–zdroj ověřeny. Produkční import neproveden.
- Další krok: rozpracovat Antirockfest 1986 jako samostatný ročník podle svědectví Jana Soldána, archivu Našrot a Paměti národa; následně dohledat úplný line-up ročníku 1987 a koncertní vazby Koroze/Knorrovo těleso, Happyendu, Velkého Plytkoše a dalších valmezských projektů.


## Koroze / Knorovo těleso – první doložené koncertní vazby (2026-12-01)

- Retrospektiva Oblíbený.cz doplňuje dosud prázdnou koncertní historii Koroze: v roce 1983 vystoupila na neoficiální přehlídce v Praze-Lysolajích společně se Slepým střevem (pod krycím názvem Fíkus) a brněnskými skupinami Ještě jsme se nedohodli, Nukleus a Pro pocit jistoty. Založen event bez domyšleného dne a fyzického venue; celý doložený line-up byl rozveden do samostatných profilů.
- Stejná retrospektiva uvádí vystoupení Koroze na festivalu v Ostrově nad Ohří na podzim 1984, po němž kapela změnila název na Knorovo těleso a následně se rozpadla. Založen druhý event s rokem 1984, bez vymyšleného data, názvu festivalu nebo venue.
- ČT Bigbít používá variantu názvu **Knorrovo těleso**, retrospektiva Oblíbený.cz variantu **Knorovo těleso**. Obě podoby jsou zachovány jako aliasy jedné kapely; nebyl založen duplicitní profil.
- Doplněn také údaj, že Martin Knor v roce 1995 nahrál skladbu Ostří hoši na kompilaci Veselý hřbitov. Není to vydání původní kapely ani důkaz jejího obnovení.
- Rozšířeny profily Koroze a Slepého střeva, založeny tři nové unclassified profily brněnských účinkujících a přidán retrospektivní zdroj. Indexové vazby kapela–event a event–line-up ověřeny. Produkční import neproveden.
- Paralelní kontrola Antirockfestu 1986: svědectví Jana Soldána, archiv Našrot a profily ČT potvrzují ročník na statku Janka Soldána a účast MCH Bandu, Orchestru Bissext, Hally Belly, Posádkové hudby Marného Slávy a Křečových žil; zdroje se rozcházejí v měsíci (červen vs. červenec). Tento ročník zatím nebyl přidán do hlavního event seedu, protože v doloženém programu nebyla potvrzena česká/slovenská prioritní punková kapela podle aktuální metodiky. Zůstává výzkumným kandidátem, nevyřazenou stopou.
- Další krok: pokračovat přes Koroze/Knorrovo těleso a jejich vazby na Martina Knora, Slepé střevo a Happyend; dohledat konkrétní prostor přehlídky v Lysolajích a festivalu v Ostrově nad Ohří. Poté rozvinout další valmezské projekty a samostatně vyhodnotit program Antirockfestu 1986–1987.


## Ostrov nad Ohří – dvě oddělené koncertní stopy z roku 1984 (2026-12-01)

- Oficiální archiv MCH Bandu uvádí **6. 10. 1984**, přehlídku rockových skupin a místo **Kulturní dům, Ostrov nad Ohří**. MCH Band zde uvedl novou sestavu a pořad „1980rwell“ pod krycím jménem Alfred Startka.
- Punk.cz uvádí, že Oi Oi Hubert Macháně hráli na tomto festivalu mezi Babaletem a MCH Bandem. Reggae.cz nezávisle potvrzuje účast Babaletu 6. 10. 1984. Založen event s částečným line-upem Babalet, Oi Oi Hubert Macháně a MCH Band; úplný program není znám.
- **Oprava předchozího propojení:** vystoupení Koroze na podzimním festivalu v Ostrově 1984 není zatím výslovně přiřazeno k přehlídce 6. 10. 1984. Koroze proto zůstává v samostatném eventu s rokem 1984, bez dne a venue. Obě akce se neslučují bez přímého důkazu.
- Založeno historické venue Kulturní dům Ostrov nad Ohří bez neověřené adresy a podpůrný profil Babalet. Krycí název Alfred Startka není veden jako samostatná kapela.
- ProjektPunk eviduje nahrávku Podchodem vchod – Live Ostrov nad Ohří (1984); její přiřazení k přehlídce 6. 10. zatím není potvrzeno, proto nebyla přidána do line-upu.
- Další krok: ověřit účast Podchodem vchod, další účinkující a přesnou identitu kulturního domu; rozvinout desetih ranou větev Oi Oi Hubert Macháně a ostrovské přehlídky 1983–1985.


## Oi Oi Hubert Macháně – liberecké koncerty 1985–1986 (2026-12-01)

- Punk.cz potvrzuje na jaře 1985 neoficiální vystoupení Oi Oi Hubert Macháně jako předkapely Mopedu v libereckém klubu SSM Plamen. Založen event s rokem 1985, bez vymyšleného dne, a historické venue Klub mládeže SSM Plamen.
- TUL bakalářská práce „Bigbeat na Liberecku od 70. let 20. století“ dokládá klub Plamen jako významné liberecké klubové zařízení, pravidelný program od roku 1976 a konec provozu v červnu 1990. Přesná adresa nebyla nalezena a zůstává null.
- ČT Bigbít potvrzuje derniéru Oi Oi Hubert Macháně na libereckých kolejích na podzim 1986. Založen samostatný event bez konkrétní budovy a dne. Punk.cz uvádí rozpad sestavy již v létě 1986; časový rozpor je ponechán v poznámce.
- Punk.cz dále uvádí dvě další vystoupení v Liberci a jedno v Přelouči v létě 1985 po příchodu baskytaristy Martina Týmy. Bez konkrétních dat, názvů akcí a venue nebyly vytvářeny fiktivní samostatné eventy. Koncert na Na Chmelnici byl na poslední chvíli zrušen a není veden jako uskutečněná akce.
- Doplněna diskografie Oi Oi Hubert Macháně: živé nahrávky Ostrov nad Ohří 84, Live in Reichenberg a Oi! Oi! Hubert Macháně – A 64 – FPB (1985) a LP Zazdili nám WC (1991). Přidán podpůrný profil Moped a jeho vazba na koncert v Plamenu.
- Další krok: dohledat konkrétní data a místa dvou libereckých a jednoho přeloučského koncertu v létě 1985; ověřit, zda živá nahrávka Oi! Oi! Hubert Macháně – A 64 – FPB představuje samostatnou akci s A 64 a FPB; pokračovat přes Oi Oi Hooligans a obnovenou sestavu Hubert Macháně 1989–1992.


## Hubert Macháně – obnovení 1990 a poslední koncert 1992 (2026-12-01)

- Punk.cz potvrzuje společný koncert obnoveného Huberta Macháně s emigrantskou skupinou Krysa v menze vysoké školy v Liberci na jaře 1990. Založen event bez fyzického venue, protože konkrétní univerzita ani sál nejsou určeny.
- První koncert obnovené sestavy proběhl v zimě 1990 v pivovarské restauraci ve Vratislavicích; předkapelou byly Tři sestry. Založen event a samostatné historické venue Pivovarská restaurace Vratislavice. Místopisný zdroj potvrzuje historický podnik, přesná adresa však není doložena.
- Poslední koncert Hubert Macháně proběhl v červnu 1992 v liberecké hospodě Růžový palouček. Založen event i samostatné historické venue bez neověřené adresy.
- Založeny profily Tři sestry (prioritní CZ punk), Krysa (západoněmecká emigrantská skupina, podpůrný profil) a krátkodobých Oi Oi Hooligans, které po rozpadu první sestavy založil Tomáš Hájíček s kytaristou Pavlem Zadražilem. U Hooligans nejsou zatím doloženy samostatné koncerty.
- Přidány tři eventy, dvě venue a tři zdroje. Přesné dny, konkrétní univerzita a adresy hospod zůstávají neznámé; žádné nebyly domýšleny. Produkční import neproveden.
- Další krok: prohloubit větev Oi Oi Hooligans a Tři sestry, ověřit koncerty a sestavy 1989–1992, identifikovat Růžový palouček a historickou Pivovarskou restauraci. Následně prověřit koncertní záznamy Krysy a její vazby na německý underground.


## Oi Oi Hooligans → Krucipüsk – personální návaznost (2026-12-01)

- Punk.cz potvrzuje, že Tomáš Hájíček po rozpadu první sestavy Huberta Macháně založil krátkodobé Oi Oi Hooligans, v nichž hrál na kytaru Pavel Zadražil. Projekt skončil kvůli nástupu členů na vojenskou službu.
- Oficiální historie Krucipüsku a CzechMusic potvrzují vznik liberecké kapely na přelomu 1990/1991 vstupem Tomáše Hájíčka do thrashmetalové skupiny Veteš. V původní sestavě Krucipüsku byl také Pavel Zadražil, který předtím hrál v Oi Oi Hooligans.
- Založeny profily Krucipüsk (prioritní hardcore/crossover) a podpůrné Veteš (thrash metal, unclassified). Doplněny personální vazby Krucipüsku na Huberta Macháně a Oi Oi Hooligans. Nejsou domýšleny žádné koncerty Krucipüsku ani Veteše; zatím jsou doloženy pouze jejich vznik a sestava.
- Další krok: prozkoumat první koncerty Krucipüsku v letech 1991–1993, vazby na Veteš a další liberecké kapely; ověřit, zda Oi Oi Hooligans odehráli alespoň jeden doložitelný koncert před zánikem.


## Krucipüsk / Veteš – společný koncert v Klubu Ládví (1992) (2026-12-01)

- Rozhovor s Petrem Slavíkem v bakalářské práci TUL potvrzuje společný koncert v Ládví s pořadím Hubert Macháně, Tři sestry a Krucipüsk. Retrospektiva Příběh heavy metalu jej datuje do roku 1992 a identifikuje místo jako Klub Ládví v Praze 8. Založen event s rokem 1992, bez vymyšleného dne, a historické venue Klub Ládví bez neověřené adresy.
- Stejný rozhovor doplňuje Veteš: aktivní od roku 1990, sestava Pavel Zadražil, Petr Slavík, Jan Zrůst a Michal Bubák; dvě dema natočená v rozhlase v Ústí nad Labem; předskakování libereckému Neru a vystoupení na festivalu ve Starém Kolíně. Přesná data a místa těchto dvou typů akcí nejsou doložena, proto nebyly vytvořeny samostatné eventy.
- Doplněny vazby Krucipüsk–Hubert Macháně–Tři sestry a aktualizován profil Veteše. Záznamy koncertů v Ládví mají dva nezávislé retrospektivní podklady (rozhovor a historii kapely); line-up je potvrzen, přesný den zůstává neznámý.
- Další krok: dohledat konkrétní datum koncertu v Ládví a další rané koncerty Krucipüsku 1991–1993; rozpracovat turné s Debustrolem a Kabátem z roku 1993, ověřit účast Veteše na festivalu ve Starém Kolíně a další liberecké vazby.


## Krucipüsk – turné s Kreatorem, první část 1993 (2026-12-01)

- Dobový plakát v časopisu **Metal Breath 2/93** uvádí „KREATOR – Special Guest Star KRUCIPÜSK“ a společný program **1st part of the 1993 Tour**. Založen nadřazený záznam turné `tour-kreator-krucipusk-1993-part-1` a 22 samostatných eventů od 19. 5. do 16. 8. 1993 v Česku a na Slovensku.
- Zastávky mají samostatné datum, město, čas z plakátu a lineup Kreator + Krucipüsk. Plakát v tabulce uvádí pouze města, nikoli konkrétní kluby nebo sály; venue proto zůstává null a bude se dohledávat. Čas je převzat z kolonky „Time“, nikoli ověřen z druhého zdroje.
- Dva další řádky plakátu nebyly importovány: 24. 6. 1993 „Fr. Králové“ (nejednoznačné město) a 19. 8. 1993 nečitelný název místa „Hofepn??“. Nejsou domýšleny.
- Založen podpůrný profil německého Kreatoru a přidán dobový zdroj plakátu. Všechny eventy jsou označeny jako oznámené/plánované, nikoli jako nezávisle potvrzené odehrané koncerty. Turné je propojeno pouze přes pole `stops` v `tour.json`; eventy nemají zpětný odkaz na turné.
- Oficiální historie Krucipüsku navíc uvádí samostatné turné s Debustrolem a Kabátem v roce 1993. Jde o další, oddělenou tour stopu bez doloženého společného názvu a zastávek; zatím není založen nadřazený záznam ani eventy.
- Další krok: dohledat fyzická venue a potvrzení uskutečnění 22 zastávek, vyřešit dva vynechané řádky plakátu a samostatně prozkoumat turné s Debustrolem a Kabátem.


## Hubert Macháně – návraty na koncertní pódia 2001–2004 (2026-12-01)

- Doplněn koncert **Summer Jam 2001 Live** v RC Golet v Liberci; diskografický zdroj potvrzuje záznam z roku 2001 a konkrétní klub, přesný den není doložen.
- Zapsán **Antifest 2002** ve Svojšicích dne 2. 8. 2002. Hubert Macháně hráli po britských kapelách Vibrators a Angelic Upstarts; založeny jejich podpůrné profily a historické festivalové venue.
- Zapsány **Průšovy kavárenské Vánoce 2003** v Paláci Akropolis, kde Hubert Macháně vystoupili s Třemi sestrami. Přesný den není doložen.
- Zapsán dvoudenní **Antifest 2004** ve Svojšicích (6.–7. 8.) s úplným normalizovaným line-upem **44 účinkujících**. Fotogalerie rozlišuje 18 kapel v pátek a 17 v sobotu; u 9 dalších je den ponechán neznámý. Časy ani pořadí vystoupení nejsou doloženy.
- Pro Antifest 2004 bylo založeno 41 nových podpůrných profilů kapel z ČR i zahraničí; již existující profily Huberta Macháně, GBH a Znouzectnosti byly propojeny s festivalem. Doplněna venue RC Golet, Antifest – areál Svojšice a Palác Akropolis a diskografie Summer Jam 2001 Live.
- Záznamy jsou v seed přípravě, nikoli v produkci. Další krok: ověřit konkrétní místa a časy, obohatit minimální profily účinkujících Antifestu 2004 a pokračovat dalšími koncerty Huberta Macháně v letech 2000–2005.


## Hubert Macháně – Antifest No. VIII 2002 a ověření RC Golet (2026-12-01)

- Opraven záznam **Antifestu 2002**: dobový přehled Free'd'land uvádí festival ve Svojšicích 2.–4. 8. 2002 a zveřejňuje páteční a sobotní program po 20 kapelách. Event nyní pokrývá celý doložený festivalový rozsah; nedělní line-up nebyl v použitém přehledu zveřejněn.
- Line-up rozšířen ze 3 na **40 účinkujících**. Založeno 25 nových podpůrných profilů, ostatní kapely propojeny s již existujícími profily. U kapel mimo doložené dny zůstávají denní údaje nevyplněné.
- Fotogalerie FTWPRAHA potvrzuje účast Bradavic, Nátěrové hmoty a Huberta Macháně a uvádí fotografický rozsah 2.–3. 8. 2002. Oficiální archiv Zóny A potvrzuje její účast 3. 8., ale Free'd'land ji řadí do pátečního programu 2. 8.; rozpor je zaznamenán a den Zóny A zůstává null.
- **RC Golet:** obecní zdroj potvrzuje, že současný Bunkr Rock Club sídlí v prostorách někdejšího Casta a Goletu. Profil Bandzone uvádí adresu nám. Tržní 876/11, 460 01 Liberec a popisuje Bunkr jako bývalý RC Golet. Adresa byla doplněna k historickému venue; přesné období provozu pod názvem RC Golet zůstává neznámé.
- Přidány zdroje `source-antifest-2002-freedland`, `source-antifest-2002-rajce`, `source-antifest-2002-zona-a`, `source-rc-golet-history-novaves` a `source-rc-golet-address-bandzone`. Ověřeno, že všech 40 vazeb line-upu míří na existující profily.
- Katalog po zápisu: **128 kapel, 82 akcí, 23 míst, 1 turné a 99 zdrojů**. Produkční import neproveden.
- Další krok: založit a rozpracovat doložené vystoupení Huberta Macháně na **Barvy léta / Tři sestry XX let Open Air, Praha-Džbán, 21. 5. 2005**; ověřit úplný program obou dnů, místo konání a vazby na Tři sestry a další účinkující. Poté pokračovat koncertní historií Huberta Macháně 2005–2010.

## Hubert Macháně – Barvy léta / Tři sestry XX let Open Air 2005 (2026-12-01)

- Založen event **Tři sestry XX let Open Air / Barvy léta 2005 – Džbán**, 20.–21. 5. 2005, na koupališti Džbán v Praze. iREPORT uvádí denní program a výslovně řadí Huberta Macháně do soboty 21. 5.; Radio Prague nezávisle potvrzuje vystoupení Huberta Macháně a další sobotní účinkující.
- Line-up obsahuje **23 účinkujících**: 9 pátečních a 14 sobotních. Propojeny existující profily NVÚ, Totální nasazení, Visací zámek, Hubert Macháně, E!E a Tři sestry; založeno 17 nových podpůrných profilů.
- Fotogalerie Musicphoto potvrzuje oba festivalové dny a doplňuje sobotní **Zvlášňý školu**, která není uvedena v textových programech iREPORT a Radio Prague. Tento rozdíl je zaznamenán; profil Zvlášňý školy je založen jako účinkující doložený fotogalerií.
- Založeno venue **Koupaliště Džbán – festivalový areál**. Historické zdroje potvrzují místo konání; současná kontaktní adresa areálu je Nad Lávkou 847, 160 00 Praha 6. Přesná poloha tehdejšího pódia není doložena a nebyla domýšlena.
- Přidány zdroje source-barvy-leta-2005-ireport, source-barvy-leta-2005-radio-prague, source-barvy-leta-2005-musicphoto a source-dzban-address-dinolive. Všech 23 vazeb line-upu a vazba event–venue jsou ověřeny proti indexu.
- Katalog po zápisu: **145 kapel, 83 akcí, 24 míst, 1 turné a 103 zdrojů**. Produkční import neproveden.
- Další krok: pokračovat koncertní historií Huberta Macháně v letech **2006–2010**, hledat dobové programy, fotogalerie a archivy pořadatelů; paralelně rozvinout nové prioritní české a slovenské kapely z line-upů Antifestu 2002 a Barvy léta 2005.

## Hubert Macháně – Večer legend s Ex-Tipem, Olomouc 2010 (2026-12-01)

- Založen koncert **Večer legend – Hubert Macháně + Ex-Tip**, 18. 9. 2010, 20:00, 15 Minut Music Club, Olomouc. Pozvánka Punk.cz z 13. 9. uvádí Hubert Macháně, Ex-Tip a předkapelu The Frustrators; report Svornost z 20. 9. potvrzuje uskutečnění koncertu.
- Post-event report dokládá pořadí **The Frustrators → Hubert Macháně → Extip** a popisuje průběh vystoupení Huberta Macháně. Event je proto označen jako occurred, nikoli pouze announced.
- Založeno venue **15 Minut Music Club**, Komenského 31, Olomouc. SoundCzech uvádí vznik klubu v roce 2006 v suterénu Tereziánské zbrojnice a přestěhování na Komenského 31 v roce 2009; report z roku 2010 potvrzuje, že klub byl již přestěhován.
- Založen profil **Ex-Tip** jako prioritní slovenská punkrocková kapela z Bratislavy, s kořeny v projektu Tip roku 1979. Zdroje se rozcházejí, zda se název Ex-Tip ustálil v roce 1981 nebo 1982; rozpor je ponechán v poznámce. Založen podpůrný profil The Frustrators (Olomouc, surf rock'n'roll).
- Přidány zdroje source-hubert-machane-2010-punkcz, source-hubert-machane-2010-report-svornost, source-ex-tip-punkcz-profile, source-15-minut-history-soundczech a source-frustrators-bandzone. Všechny tři kapely jsou propojeny s eventem a venue.
- Katalog po zápisu: **147 kapel, 84 akcí, 25 míst, 1 turné a 108 zdrojů**. Produkční import neproveden.
- Další krok: dohledat koncerty Huberta Macháně 2006–2009; následně rozvinout Ex-Tip jako samostatný prioritní slovenský punkový kořen do hloubky 10 a propojit jej s ranou bratislavskou scénou a Zónou A.


## Telex / Novodur / Armavir – první koncertní síť (2026-12-01)

- Existující účinkující profil Telexu z Antifestu 2004 byl rozšířen na prioritní strakonickou punk/hardcore kapelu. Zachována jediná entita s aliasy **Novodur**, **Armavir** a **TELEX 2019**; samostatné duplicitní profily nebyly založeny.
- Rozpor v chronologii názvů je zachován: rozhovor Karla Boušy klade vznik Novoduru přibližně do roku 1984 a zákaz do roku 1985; CzechMusic uvádí přejmenování na Telex v roce 1986; Punk.cz a OEF popisují Armavir v roce 1988 a následný vznik Telexu. Rok 1984 se vztahuje ke kořenovému projektu Novodur.
- Založena zrušená akce Novoduru ve Volenicích 15. 3. 1986; Veřejná bezpečnost ji zakázala přibližně 2,5 hodiny před začátkem. Nejde o odehraný koncert.
- Retrospektiva Fobiazine zmiňuje soutěž v Praze v říjnu 1989, kde Telex vyhrál divácké hlasování; přesný den a venue nejsou známy. Založen kandidátní event bez domyšleného data a místa.
- Dobová reportáž Metal Breath potvrzuje koncert Telexu/Novoduru 31. 8. 1996 v KD Katovice u Strakonic. Založeno samostatné historické venue bez neověřené adresy.
- Potvrzen koncert Telex, Muerti a Exni!to 6. 7. 2012 v 20:00 v Letním kině Strakonice; městský zpravodaj dokládá program a následná reportáž potvrzuje vystoupení Telexu.
- Pozvánka na 15. 9. 2012 uvádí Telex, Dezinfekci, Z ničeho nic a Na Hadry v DK Slavie v Českých Budějovicích od 21:00; bez post-event potvrzení zůstává akce announced.
- Pro 1. Rockový fest 3. 9. 2016 na II. hradním nádvoří ve Strakonicích byl zapsán úplný program osmi účinkujících. Městský zpravodaj uvádí začátek 16:30, předfestivalový článek 17:30; rozpor je zachován a odehrání zatím není post-event zdrojem potvrzeno.
- Pro Obscene Extreme / Punk As Fuck Fest 3. 7. 2019 v Trutnově byl zapsán program dne včetně Telexu 2019. Oficiální video potvrzuje vystoupení Telexu; účast ostatních kapel zůstává doložena programem.
- Založeno 18 podpůrných profilů účinkujících z line-upů 2012, 2016 a 2019, 7 eventů, 5 venue a 13 zdrojů. Všechna data zůstávají pending; neověřené adresy, dny a časy nejsou domýšleny.
- **Další krok:** projít koncertní historii Novoduru/Armaviru/Telexu 1984–1995, identifikovat místa živých nahrávek České Budějovice a Praha 1989, dohledat další koncerty 1996–2005 a personální větev L.D. Totenkopf. Pokračovat nejvýše do hloubky 2 hran od Telexu; dále již nerozvíjet třetí a další úroveň.
- Produkční import neproveden.


## Aktuální pokračování – Do řady! (1. 12. 2026)

- Aktivní výchozí kapela: **Do řady!**, česká punková skupina založená v roce 1987, historicky Bílina–Praha; profil `band_do-rady_unknown.json` byl identifikován a doplněn namísto založení duplicity. Zůstává stabilní klíč `band-do-rady-unknown` kvůli existující vazbě na festival Barvy léta 2005.
- Doplněny ověřené údaje o původu, žánru, oficiálním webu, Bandzone, Facebooku a diskografii 1991–2026; přidáno pět zdrojů v `source_do.json`.
- Existující akce Barvy léta / Tři sestry XX let Open Air (20.–21. 5. 2005, koupaliště Džbán) již obsahuje Do řady! v line-upu prvního dne; profil již neplete tuto kapelu s Hubertem Macháněm z druhého dne. Akce nebyla duplikována.
- ČT Bigbít a rozhovor Vladimíra Volmana dále dokládají historické koncertní stopy: první vystoupení v Národním domě v Praze (listopad 1987), Frühlingfest v Berlíně (jaro 1988), Jarocin 1988, Punkeden na Žofíně (říjen 1989) a turné Stage Diving 89 s The Crime Gang Bang. U těchto stop zatím chybí přesná data nebo samostatně ověřené eventové detaily.
- **Hloubka 1:** Do řady! → Barvy léta 2005. **Hloubka 2:** venue koupaliště Džbán a ostatní účinkující festivalu jsou již v existujícím eventu; další koncertní historii těchto kapel nerozvíjet.
- Nově nalezený kandidát Punkeden má rozpor v datu: dobová recenze Melodie reprodukovaná archivem Našrot uvádí 6. 10. 1989, retrospektivní článek iREPORT uvádí 5. 10. 1989. Do ověření primárního programu zůstává datum otevřené. Line-up se mezi prameny mírně liší; nepřepisovat bez doložení.
- Další krok: dokončit nejvýše 2 hrany od Do řady! přes Punkeden, případně další doložené eventy; u každého projít pouze venue a celý line-up. Nepokračovat do koncertní historie nově objevených kapel.
- Produkční import zakázán.


### Punkeden – 6. 10. 1989, Palác Žofín (dokončeno 1. 12. 2026)

- Event `event-punkeden-zofin-1989-10-06` v `event_1989_pu.json`; venue `venue-palac-zofin-praha` v `venue_zo.json`.
- Datum 6. 10. 1989 potvrzuje archivovaný přepis dobové recenze Melodie 1/1990 („Praha – Žofín 6.10.1989“) a nezávisle odborná studie Národního muzea Ondřeje Štěpánka (2020). iREPORT (2011) uvádí 5. 10. 1989; rozpor je zachován v event notes a zdroji, pro datum zvoleno 6. 10.
- Line-up se mezi prameny liší. Našrot historie uvádí 12 kapel (Našrot, Michael’s Uncle, Plexis, Tři sestry, Kritická situace, Šanov 1, Telex, Do řady!, Modré tanky, Zóna A, Lord Alex, Mladé rozlety). Melodie popisuje SPS, Kritickou situaci, Do řady, Našrot, Majklův strýček, Tři sestry, Plexis, Telex, Šanov, Modré tanky, Spray, Lord Alex a Zónu A. iREPORT uvádí Plexis, Kritickou situaci, Zónu A, Lord Alex, Majklův strýček, Tři sestry, SPS, Do řady!, Telex, Šanov I, Modré tanky, Mladé rozlety a Našrot. Zapsán sjednocený soubor všech jmen, která některý zdroj uvádí; přesné rozdíly jsou v jednotlivých zdrojích `source_pu.json` a v event poznámce.
- Přesný sál není doložen. Venue je evidováno jako Palác Žofín na Slovanském ostrově; oficiální současná adresa Slovanský ostrov 226, Praha 1 není vydávána za ověřenou adresu z roku 1989.
- Aktualizovány vazby existujících kapel; sedm chybějících účinkujících má nově minimální profily, bez rozvíjení biografií a koncertní historie.
- Hrana 1: Do řady! → Punkeden. Hrana 2: Punkeden → Palác Žofín + line-up. Limit dvou hran dodržen; další koncertní historie kapel z line-upu se nezkoumá.
- Produkční import zakázán.


### Další koncertní stopa Do řady! – 1987–1988 (dokončeno 1. 12. 2026)

- **První koncert – Národní dům Praha, listopad 1987:** event `event-do-rady-first-concert-prague-1987-11` v `event_1987_na.json`. ČT Bigbít uvádí první koncert v listopadu 1987 a přibližně šest skladeb plus cover Siouxsie & The Banshees. Přesný den a konkrétní pražský Národní dům nejsou identifikovány (existuje více objektů); venue záměrně nepřiřazeno.
- **AlösA-Frühlingsfest – Erlöserkirche Berlin, 22.–23. 4. 1988:** event `event-do-rady-fruehlingsfest-berlin-1988-04-22-23` v `event_1988_fr.json`; venue `venue-erloeserkirche-berlin` v `venue_er.json`. Rozmezí 22.–23. 4. pochází z archivního katalogu kazety „Frühlingsfest Alösa 22.04–23.04.1988“; pamětnický rozhovor Geralfa Pochopa potvrzuje AlösA-Frühlingsfest v Erlöserkirche v dubnu 1988 a účast Do řady!, O.P.M. a Šanova. Archivní popis kazety uvádí také Aurora, Total im Arsch, Horschix Änkel, Reaktion, Spermacombo, Wartburgs für Walter, Reasors Exzess a Fanatische Frisöre. Přesný den setu Do řady! neznámý. Ověřená adresa kostela: Nöldnerstraße 43, 10317 Berlin.
- **Festiwal Muzyków Rockowych Jarocin ’88 – 3.–6. 8. 1988:** event `event-do-rady-jarocin-1988-08-03-06` v `event_1988_ja.json`. Dobový polský článek potvrzuje termín festivalu 3.–6. 8. 1988; Vladimír Volman v Paměti národa potvrzuje vystoupení Do řady!, záskok bubeníka z Detonator BM a 25. místo z 90 skupin. Přesný den vystoupení ani scéna nejsou doloženy; venue záměrně nepřiřazeno. Detonator BM není zapsán jako samostatný účinkující.
- Pro Berlín doplněno 8 minimálních profilů účinkujících a propojeny existující Aurora a Šanov 1. Biografie a koncertní historie těchto kapel se dále nerozvíjí.
- Hrana 1: Do řady! → jednotlivé eventy. Hrana 2: event → doložené venue a/nebo účinkující. U první pražské akce a Jarocinu zůstává místo nevyřešeno; nedoplňovat odhadem.
- Stage Diving 89 je potvrzené krátké české turné Do řady! s italskými The Crime Gang Bang, ale zatím nebyly nalezeny spolehlivě ověřené zastávky, data ani místa. Nezakládat domyšlené zastávky.
- Produkční import zakázán.


### Junior klub Na Chmelnici – Do řady! / Stage Diving 89 (dokončeno 1. 12. 2026)

- Oficiální archiv programu Paláce Akropolis dokládá dvě koncertní položky **Majklův strýček + Do řady!** dne 3. 11. 1989 v 17:30 a 20:30 a dvě položky **Do řady! + The Crime Gang Bang** dne 1. 12. 1989 v 17:30 a 20:30. Zapsáno jako čtyři samostatné programové události v `event_1989_dr.json`, protože archiv uvádí dva samostatné časy.
- Všechny čtyři události jsou propojeny s již existujícím historickým venue `venue-junior-klub-na-chmelnici-praha` (Koněvova 219, Praha 3). Nebyla založena nová kopie místa.
- The Crime Gang Bang má nový minimální profil `band_the-crime-gang-bang_it.json`; italský původ uvádí ČT Bigbít. Ostatní koncertní historie této kapely se nezkoumá.
- Koncert 1. 12. 1989 s The Crime Gang Bang je konkrétní doložená zastávka po Punkedenu v rámci krátkého turné **Stage Diving 89**. ČT Bigbít potvrzuje název turné a společné účinkování; archiv Junior klubu dokládá datum, časy, místo a oba účinkující. Další zastávky turné zatím nebyly spolehlivě nalezeny.
- Archivní program sám o sobě neprokazuje, že se vystoupení skutečně uskutečnila; eventy proto mají `event_status: scheduled` a účastníci `attendance_status: scheduled`.
- Hrana 1: Do řady! → koncertní událost. Hrana 2: koncertní událost → venue + další účinkující. Limit 2 hran zachován.
- Produkční import zakázán.


## Novodur – samostatný historický profil (1. 12. 2026)

- Založen samostatný profil **Novodur** (`band-novodur-cz`), nikoli pouze alias Telexu. Kapela ze Strakonic působila přibližně **1984–1986**.
- Původní sestava podle rozhovoru s Karlem Boušou: Karel Bouša (zpěv), Martin Horský (baskytara), Miloš Vondráček (bicí), Jiří Král (kytara) a Pavel Ouředník (kytara).
- Následná posloupnost názvů: **Novodur → Armavir → Telex**. Novodur má v profilu strojově vedenou vazbu na nástupnický profil `band-telex-cz`; profil Telexu má reciproční odkaz na Novodur.
- Časová osa není zcela jednotná: Bouša uvádí zákaz Novoduru v roce 1985; diplomová práce Radka Rákose popisuje zásah při vystoupení Novoduru ve Volenicích roku 1986 a následný zákaz, návrat jako Armavir přibližně v roce 1987; Obscene Extreme klade Armavir již do roku 1986 a Telex o několik měsíců později; CzechMusic uvádí přejmenování na Telex v roce 1986. Profil proto používá přibližné období 1984–1986 a rozpor výslovně zachovává.
- Již existující zrušená akce ve Volenicích 15. 3. 1986 byla opravena: účinkující je nyní Novodur, nikoli pozdější Telex. Akce zůstává označena jako zrušená; nevznikla nová duplicitní událost.
- Zdroje: rozhovor Karla Bouši na Punk.cz; CzechMusic Database; diplomová práce UJEP (2017), s. 55–56; historický profil Obscene Extreme. Produkční import zakázán.


## Armavir – samostatný profil historické etapy (1. 12. 2026)

- Založen samostatný profil **Armavir** (`band-armavir-cz`), protože skupina pod tímto názvem prokazatelně veřejně vystoupila. Armavir již není pouze alias Telexu.
- Řetězec samostatných profilů je nyní **Novodur → Armavir → Telex**. Vazby jsou obousměrné: Novodur odkazuje na Armavir, Armavir na oba sousední názvy a Telex odkazuje zpět na Armavir; Novodur zůstává uveden jako dřívější historický název Telexu.
- Armavir se vrátil na scénu po zákazu Novoduru. Diplomová práce Radka Rákose uvádí první vystoupení v Jindřichově Hradci a zákaz po tomto vystoupení; Punk.cz uvádí rok 1988; Obscene Extreme rok 1986; diplomová práce časově naznačuje přibližně rok 1987. Přesné datum proto zůstává neznámé.
- Založena nedatovaná událost `event-armavir-first-show-jindrichuv-hradec-unknown`, město Jindřichův Hradec, bez domyšleného venue. Vystoupení je označeno jako uskutečněné, protože akademický zdroj výslovně píše o prvním vystoupení; přesné datum a místo zůstávají null.
- Sestava Armaviru zatím není vyplněna: prameny se liší v personálních změnách (Punk.cz uvádí změnu bubeníka, rozhovor Karla Bouši změny kytaristů). Jména se nepřebírají odhadem.
- Odstraněn alias Armavir z profilu Telexu. Aktualizovány profily Novoduru a Telexu, index, zdroje a metodika výzkumu. Produkční import zakázán.


### První koncert Do řady! – doplnění data a místa (1. 12. 2026)

- Nový zdroj Strilek Records uvádí přesné datum **14. 11. 1987** a místo **Lidový dům na Žižkově**. Tím je doplněno datum dříve evidované pouze jako listopad 1987.
- Založen profil venue `venue-lidovy-dum-zizkov`, adresa Roháčova 132/15, Praha. Atlas české architektury potvrzuje identitu budovy a historický název Lidový dům od roku 1924.
- Rozpor s ČT Bigbít zůstává: ČT pro první koncert uvádí „Národní dům v Praze“. Na Žižkově existují dva odlišné objekty – Lidový dům v Roháčově 132/15 a Národní dům v Bořivojově 1216/53. Event je prozatím propojen s konkrétněji uvedeným Lidovým domem podle Strilek Records, ale má střední jistotu a poznámka zachovává rozpor. Přesný prostor je otevřen k dalšímu ověření.
- Event byl opraven z typu festival na koncert a dostal datum 14. 11. 1987. Hrana 1: Do řady! → první koncert. Hrana 2: koncert → Lidový dům Žižkov.
- Produkční import zakázán.


### Stage Diving 89 – kontrola dalších zastávek (1. 12. 2026)

- Prohledány varianty názvu turné `Stage Diving 89`, `Stage Diving '89`, kombinace `Do řady!` + `The Crime Gang Bang`, české i anglické dotazy na koncerty a Junior klub.
- Ve veřejně dohledatelných zdrojích nebyla nalezena další konkrétní zastávka s datem a místem. Jedinou konkrétně doloženou položkou zůstává Junior klub Na Chmelnici 1. 12. 1989 (program 17:30 a 20:30). Další zastávky se nezakládají odhadem.
- Strilek Records potvrzuje existenci oficiálního turné, ale další termíny ani místa neuvádí. Program Junior klubu je nadále veden jako scheduled, protože zatím nebyl nalezen nezávislý primární doklad skutečného odehrání.
- Další výzkum větve Do řady!: pokračovat v hledání samostatných koncertů mimo Stage Diving 89, zejména období 1990–2005; nepřekračovat 2 hrany od výchozí kapely.


### Do řady! – koncertní historie 1990–1998 (1. 12. 2026)

- **25. 8. 1990 – Czech'n'Roll!, amfiteátr Kyselka, Bílina, 15:00.** Dobové Voknoviny č. 25 (7. 8. 1990) uvádějí Do řady!, Zeměžluč, SPS a Mental Service. Jde o předběžný program, event má stav `announced`, nikoli potvrzené odehrání.
- **1. 8. 1992 – RC Tukan, Ústí nad Labem.** Reprodukce dobového plakátu v diplomové práci UJEP uvádí Keatons (Wales), Šanov 1 a Do řady!; čas není uveden. Event má stav `announced`.
- **30. 1. 1993 – RC Tukan, Ústí nad Labem.** Přehled programu klubu uvádí Do řady!; obecný začátek klubových koncertů 21:00–21:30 nelze bezpečně přiřadit konkrétní kapele. Event má stav `announced`.
- **6. 6. 1998 – V+V bar, Most; 26. 6. 1998 – RC Moskva, Bílina; 4. 9. 1998 – RC Cirgus, Chomutov; 10. 10. 1998 – Čajovna, Vtelno u Mostu.** Všechny čtyři koncerty jsou uvedeny v archivu odehraných koncertů kapely Houba. Houba je proto propojena jako spoluúčinkující; 26. 6. je navíc uvedena N.V.Ú. Tyto čtyři eventy mají stav `occurred`.
- Založeny minimální profily Keatons (Wales), Mental Service, Houba a N.V.Ú. a nové venue profily. Neznámé adresy ani sestavy nebyly domýšleny. RC Tukan je lokalizován do prostor bývalého Divadla hudby v areálu Spolchemie, Klíšská ulice; číslo popisné klubu není potvrzeno.
- Čajovna ve Vtelně není automaticky sloučena s později uváděnou Čajovnou Óm; historická identita a přesná adresa zůstávají otevřené.
- Hrana 1: Do řady! → jednotlivé eventy. Hrana 2: event → venue + doložený celý line-up. Koncertní historie nově objevených spoluúčinkujících se dále nerozvíjí.
- Produkční import zakázán.


### Do řady! – koncerty 1999 (1. 12. 2026)

- **11. 6. 1999 – Hrob, Praha:** archiv odehraných koncertů Totálního nasazení uvádí Do řady! a Peshatu jako další účinkující. Zapsán celý line-up Totální nasazení + Do řady! + Peshata, event `event-do-rady-totalni-nasazeni-praha-hrob-1999-06-11`, venue `venue-hrob-praha`.
- **1. 10. 1999 – Industry, Praha:** tentýž archiv uvádí Do řady! a No Feeling. Zapsán line-up Totální nasazení + Do řady! + No Feeling, event `event-do-rady-totalni-nasazeni-praha-industry-1999-10-01`, venue `venue-industry-praha`.
- Obě položky jsou v sekci odehraných koncertů, proto mají `event_status: occurred`. Založeny minimální profily Peshata a No Feeling; jejich další koncertní historie se nerozšiřuje.
- U Hrobu ani Industry nebyla bezpečně ověřena přesná adresa pro rok 1999, proto zůstává prázdná. Pozdější adresa Industry55 Vinohradská 40 není bez dalšího důkazu přenesena do záznamu z roku 1999.
- Hrana 1: Do řady! → koncert. Hrana 2: koncert → venue a celý line-up. Produkční import zakázán.


### Doplnění starších položek z archivu Totálního nasazení (1. 12. 2026)

- **10. 1. 1997 – Plzeň, Klub C:** archiv odehraných koncertů uvádí Do řady! a Jaksi Taksi. Zapsán celý line-up Totální nasazení + Do řady! + Jaksi Taksi. Plzeňský dobový tisk z května 1998 identifikuje rockový klub C jako „Céčko“; adresa není doložena.
- **12. 9. 1998 – Lom u Litvínova:** archiv uvádí open-air festival na fotbalovém hřišti s Do řady! a No Feeling. Zapsán line-up Totální nasazení + Do řady! + No Feeling. Konkrétní hřiště není identifikováno, proto event nemá venue_key.
- Obě položky pocházejí ze sekce odehraných koncertů Totálního nasazení a mají `event_status: occurred`.


### První průchod koncertní historií 2000–2005 (1. 12. 2026)

- Provedeno cílené vyhledávání přímých zmínek o koncertech Do řady! po jednotlivých letech 2000, 2001, 2002, 2003, 2004 a 2005, včetně dotazů na Bandzone a doménu dorady.cz.
- V tomto průchodu nebyla nalezena další konkrétní akce s ověřitelným datem, místem a line-upem. Nejde o důkaz, že kapela v daném období nekoncertovala; jde pouze o výsledek prohledaných veřejných zdrojů.
- Další krok: dohledat primární programy, plakáty, fotografie a rozhovory pro roky 2000–2005; poté doplnit dosud neprozkoumaná období 1993–1996 a 2006–2007. Zachovat limit dvou hran.


### Do řady! – koncerty a festivaly 2006–2012 (doplněno 1. 12. 2026)

- **11. 8. 2006 – Koncert Punk, Letní amfiteátr Kyselka, Bílina, 18:00.** Bílinský zpravodaj z 3. 8. 2006 uvádí Do řady!, Apple Juice, Zero-Zero, Totální nasazení a Hudr Banden. Založen event `event-do-rady-punk-koncert-bilina-kyselka-2006-08-11`, plný line-up a vazba na již existující venue. Jde o oznámený program bez post-event potvrzení; event i účasti zůstávají `scheduled`.
- **1. 9. 2007 – 20 let Do řady!, Bílina, 13:00.** Zapsán kompletní osmnáctičlenný line-up podle dobového příspěvku Punk.cz; Novinky a archiv Plexis nezávisle potvrzují datum, Bílina/amfiteátr a část účinkujících. Pozdější článek Punk.cz z roku 2011 potvrzuje, že výroční koncert proběhl a navštívilo jej téměř tisíc lidí. Event je `occurred`, účasti jednotlivých kapel zůstávají `scheduled`, pokud nejsou doloženy samostatně.
- **15. 4. 2011 – Do řady! + Znouzectnost + Zputnik, KD Fontána, Bílina.** Dvě nezávislé archivní položky Bandzone (Zputnik a Znouzectnost) uvádějí stejnou akci. Založen event `event-do-rady-zputnik-znc-bilina-kd-fontana-2011-04-15` a samostatné venue `venue-kd-fontana-bilina`; přesná adresa zůstává neznámá.
- **3.–4. 9. 2011 – Do řady! Open Air, Letní amfiteátr Na Kyselce, Bílina, od 12:00.** Založen festival `event-do-rady-open-air-bilina-kyselka-2011-09-03` s finálním osmnáctičlenným line-upem podle Punk.cz. Zahraniční hosté GBH a Del Moe; zrušené Sham 69, Anti-Nowhere League a Slobodná Európa nejsou v line-upu. Archiv Našrotu a návštěvnický komentář z 4. 9. potvrzují uskutečnění; individuální účast je `confirmed` jen u GBH, Už jsme doma a Našrot, u ostatních zůstává `scheduled`. Archivy Zputniku, Zatrestu a Znouzectnosti poskytují nezávislé, ale neúplné varianty programu.
- **22. 10. 2011 – Punks Not Dead, KD Žihle, 20:00–01:00.** Archivy Zputniku a Plexis potvrzují Do řady!, Plexis a Zputnik. Založen event `event-do-rady-plexis-zihle-kd-2011-10-22` a samostatné venue `venue-kulturni-dum-zihle`; přesná adresa není doložena.
- **12.–13. 5. 2012 – 25 let Do řady! Open Air Fest, Letní amfiteátr Na Kyselce, Bílina.** Založen event `event-do-rady-25-let-open-air-bilina-kyselka-2012-05-12`. Příspěvek na Bandzone zveřejněný 10. 5. uvádí jedenáct kapel s hracími časy od 13:00 do 00:55; další koncertní archivy uvádějí také Remember The Heroes bez doloženého slotu. Event i účasti zůstávají `scheduled`, protože nebyl nalezen spolehlivý post-event report.
- Opraveny osiřelé vazby z předchozí dávky: profily Do řady!, Zero-Zero a účinkujících 2006–2007 mají nyní reciproční `event_ids[]`; nové eventy, venues, kapely a zdroje jsou zapsány do `_index.json`. Každý event má zdroje pro datum, místo a line-up. Žádné produkční záznamy nebyly měněny.
- Hloubka této větve je držena na 2 hranách: Do řady! → event → venue + celý line-up. Historie nově nalezených spoluúčinkujících se bez samostatného prioritního zadání nerozvíjí.
- Další krok: dohledat úplný line-up a potvrzené odehrání festivalu Track Brack 2013, případně navazující ročníky Do řady! Open Air 2014+; následně se vrátit k dosud slabě pokrytým koncertním letům 2000–2005 a 1993–1996. Produkční import zůstává zakázán.


### Track Brack Open Air Bílina 2013 (doplněno 1. 12. 2026)

- Založen event event-track-brack-open-air-bilina-2013-06-15 dne **15. 6. 2013** v již existujícím venue venue-amfiteatr-kyselka-bilina. Festivaly.eu označuje akci za proběhlou; dobové oznámení e-region z 29. 4. 2013 potvrzuje datum, místo, dvě scény a dobrovolné vstupné.
- Doplněn úplný **21členný line-up** podle Festivaly.eu a AtlasČeska: Koonda Holaa, Los Placebos, Frantic Flintstones, OVO, Anger Inside, Do řady!, Chantal Morte, Radical Satan, Dilated, Sapiens, Headwar, John Makay, La Singe Blanc, Petula Clarck, Duflan Duflan, Faces Are Fiction, F.A.King, Austin Towsend, Solar Skeleton, Don Vito a Fuzz Orchestra.
- Založeno 20 minimálních profilů pro účinkující, kteří dosud nebyli v indexu; profily slouží pouze k propojení line-upu a nerozvíjejí samostatnou historii zahraničních kapel ani dalších podpůrných účinkujících. Do řady! má reciproční event_ids[]; existující venue Kyselka má doplněnou vazbu na ročník 2013.
- Rozpor v datu: archiv Dilated uvádí 8. 6. 2013, ale dobové oznámení, Festivaly.eu, AtlasČeska a koncertní archiv F.A.King uvádějí 15. 6. 2013. Event proto používá 15. 6. a rozpor je zaznamenán v poznámce. Časy jednotlivých vystoupení nejsou doloženy; všechny účasti zůstávají scheduled.
- Index, zdroje, event a všechny profily jsou propojeny. Produkční import neproveden.
- Další krok: pokračovat dalšími ročníky Track Brack / Bořeň Mysteria a dohledat případné koncerty Do řady! na festivalech 2014–2016; poté se vrátit k otevřeným rokům 2000–2005 a 1993–1996. Hloubka větve Do řady! zůstává omezena na 2 hrany.


### Do řady! – koncerty 2014–2015 (doplněno 1. 12. 2026)

- **4. 10. 2014 – Ponorka, Litvínov, 20:00.** Archiv klubu Ponorka uvádí Do řady!, Zero Zero a Legalizaci. Založen event event-do-rady-ponorka-litvinov-2014-10-04 a venue venue-ponorka-litvinov.
- **10. 4. 2015 – RockPUBlica, Slaný.** Archiv proběhlých koncertů Legalizace uvádí akci s Do řady!, Legalizací, Propan-Butan a dalšími; v seznamu účinkujících jsou Do řady!, Propan-Butan a Bezstarost. Založen event event-do-rady-legalizace-propan-butan-rockpubblica-slany-2015-04-10 a venue venue-rockpubblica-slany. Protože Legalizace je uvedena v názvu, ale chybí ve výslovném seznamu účinkujících, její attendance_status zůstává scheduled; úplnost programu není potvrzena.
- **31. 10. 2015 – Klub Hvjezda, Teplice.** Dobový článek Žít Teplice z 26. 10. oznamuje Do řady! + Zero Zero + překvapení; archiv Legalizace potvrzuje minulou koncertní položku a dva známé účinkující. Založen event event-do-rady-zero-zero-hvjezda-teplice-2015-10-31 a venue venue-hvjezda-teplice. Neidentifikované překvapení není domýšleno ani zapisováno jako kapela.
- Doplněny minimální profily Propan-Butan a Bezstarost a reciproční event_ids u Do řady!, Zero Zero a Legalizace. Všechny tři akce mají zdroje, venue a vazby v indexu. Produkční import neproveden.
- Další krok: prohledat koncertní archivy Do řady! a spoluúčinkujících 2016–2020; poté se vrátit k otevřeným rokům 2000–2005 a 1993–1996. Hloubka větve zůstává 2 hrany.


### Do řady! – koncerty a festivaly 2016–2019 (doplněno 1. 12. 2026)

- **22. 1. 2016 – Mucha do řady!, Cargo Gallery, Praha, 20:30.** Bandzone koncertní stránka potvrzuje Do řady! a Muchu. Založen event event-do-rady-mucha-cargo-gallery-praha-2016-01-22 a venue venue-cargo-gallery-praha.
- **27. 2. 2016 – Karlovy Vary, Hudební klub Irská & Restaurace Racek, 20:00–02:00.** Archiv Radiator uvádí samostatný koncert Do řady!; založen event event-do-rady-karlovy-vary-irska-2016-02-27 a venue venue-irska-racek-karlovy-vary.
- **12. 3. 2016 – Music Sklep, Spálené Poříčí, 20:35–02:00.** Archiv Radiator uvádí Do řady! a Stars Are So Far. Založen event event-do-rady-stars-are-so-far-music-sklep-2016-03-12 a venue venue-music-sklep-spalene-porici.
- **10. 9. 2016 – Pankrác u Nýřan, 19:00.** Archiv S.A.S. uvádí Absolutní všechno, Do řady!, Pirates of the Pubs, S.A.S. a T.B.N. Zdroj uvádí jen obecný hostinec, proto event nemá venue_key.
- **7. 10. 2016 – Do Řady tour, V+V Rock bar, Most, 19:00–00:00.** Archiv Legalizace uvádí samostatný koncert Do řady!; založen event a venue.
- **5. 10. 2017 – Punk Night, Cross Club, Praha.** Výroční zpráva Cross Clubu a říjnový program AtlasČeska potvrzují koncert k 30 letům Do řady! s kompletním line-upem Do řady!, Urgent Fury, Až Naprší a Uschne a Flaška Visočini. Založen event a venue Cross Club.
- **17. 3. 2018 – Benefiční Vyvrhells párty pro Kubíka, U Malátů, Týnec u Klatov, 17:00.** Archiv S.A.S. uvádí šest kapel: Bijolit, Do řady!, Košutka Hills, NHT, S.A.S. a Zputnik.
- **15. 9. 2018 – Pankrác u Nýřan, 20:00.** Archiv S.A.S. uvádí Do řady!, Hakmak, S.A.S., Speichelbroiss a VPV. Venue není samostatně identifikováno.
- **21. 9. 2018 – MC Božák, Teplice, 20:00–02:00.** Archiv proběhlých koncertů Legalizace uvádí Do řady!, Zputnik, Legalizaci a The Peacemakers; založen event a venue.
- **2.–3. 2. 2019 – Úmrtí Sida Fest, Bílej Medvěd, Plzeň, od 16:00.** Archiv S.A.S. uvádí devět účinkujících: 999, Presumpce neviny, Bradavice, VPV, Falešný Obvinění, Znouzectnost, Do řady!, Stamp Out System a Trest Smrti. Plzeňská hudba potvrzuje proběhlý festival a místo.
- **14. 12. 2019 – Pankrác u Nýřan, 20:00.** Archiv S.A.S. uvádí Do řady!, N.V.Ú., P.V.A., S.A.S. a T.B.N. Venue zůstává nepropojeno, protože zdroj uvádí pouze obecné označení hostinec.
- Doplněno 18 minimálních profilů spoluúčinkujících, 8 historických venues a reciproční vazby event–band; existující profily Do řady!, S.A.S., Zputniku, Legalizace, N.V.Ú. a dalších byly doplněny o event_ids. Indexové cesty pro roky 2016–2019 byly ověřeny a opraveny. Produkční import neproveden.
- Další krok: pokračovat koncertními archivy Do řady! v letech 2020–2026 a následně se vrátit k otevřeným rokům 2000–2005 a 1993–1996. Hloubka větve zůstává 2 hrany.


### Do řady! – koncerty a festivaly 2020–2024 + otevřené stopy 2022–2026 (doplněno 1. 12. 2026)

- **4. 3. 2020 – The Vibrators + Do řady!, Klub 007 Strahov, Praha, 19:30.** Archiv označuje koncert za proběhlý; založen event se dvěma účinkujícími a venue Klub 007 Strahov.
- **25. 11. 2022 – A bude hůř + Do řady!, Klub 007 Strahov, Praha, 19:00.** GoOut uvádí oba účinkující a přesné místo; založen event.
- **21. 1. 2023 – Do řady! + Legalizace + Smötli Crüe, Hvjezda, Teplice.** Archiv Legalizace potvrzuje tři kapely.
- **4. 3. 2023 – První Otovický punk, La Sahula, Otovice, 20:00.** Dobové oznámení potvrzuje kompletní line-up !V.V.Ú., Do řady! a Leniwiec.
- **25. 3. 2023 – Legalizace + Do řady! + Chyba 404, Klub Máčko, Karlovy Vary, 19:00–00:00.** Archiv Legalizace potvrzuje line-up a čas.
- **17. 6. 2023 – Miki Rock Fest, Horní Jiřetín, 13:00–23:55.** Festivaly.eu uvádí Motorband, Do řady!, Deathonar, Doupov, Legalizaci, Libido Challenge, PLÁN TO KILL, Player a Poppy Seed Grinder. Archiv Legalizace uvádí místo Player kapely Extaze a Fatal Punishment. V seed je zachována sjednocená množina 11 jmen a všem účastem zůstává scheduled; rozpor není rozhodnut domněnkou.
- **13. 7. 2024 – Driák + Do řady! + Legalizace, Poniklá.** Archiv Legalizace potvrzuje tři kapely; konkrétní prostor není uveden, proto venue_key zůstává null.
- **30. 11. 2024 – O 5 Do Řady na Hvjezdě, Teplice, 19:00–07:00.** Archiv Legalizace uvádí samostatný koncert Do řady! v již existujícím klubu Hvjezda.
- **13. 12. 2024 – Vánoční punk, Huháč, Chomutov, 20:00–23:55.** Line-up Do řady!, Niobe a Ztráta Času.
- **28. 12. 2024 – Berlin Blackouts + Do řady!, Baronka, Litoměřice.** Archiv Legalizace a klubový archiv potvrzují datum, místo a oba účinkující.
- **28. 9. 2024 – Erstausgabe + Do řady! + MZH, Klub 007 Strahov, Praha.** Založen také zrušený event; stav je cancelled a účasti jsou cancelled, nikoli odehrané.
- Doplněno 17 minimálních profilů spoluúčinkujících, 6 venues, reciproční vazby event–band a zdrojové vazby. Index cest pro roky 2020, 2022, 2023 a 2024 byl ověřen. Produkční import neproveden.
- **Otevřené stopy bez založení eventu:** Do řady! má video z Fest Pod Parou 2022 (29. 7. 2022), ale katalog uvádí 48 kapel a kompletní line-up nebyl přepsán; video z Izerbejdzan Punk Eko Festu v Pobiedně (25. 8. 2023) potvrzuje vystoupení, ale chybí kompletní line-up a přesné místo. Obě stopy jsou uloženy jako zdroje, nikoli jako neúplné eventy.
- **Konflikt pro 12. 12. 2026:** jeden listing uvádí Punková třicítka v Hospoda Tachovská v Plzni od 16:00 se sedmi kapelami; druhý uvádí Punk & Oi! Advent v Bartholomeus v Teplicích od 17:00 s devíti kapelami. Do řady! figuruje v obou, což je časově i geograficky rozporné. Oba zdroje jsou uložené jako pending; event zatím nebyl založen.
- Další krok: vyřešit 2026 termín, dohledat úplný line-up pro Fest Pod Parou 2022 a Izerbejdzan 2023, poté pokračovat 2025–2026 a vrátit se k otevřeným rokům 2000–2005 a 1993–1996. Hloubka větve zůstává 2 hrany.


### Do řady! – budoucí koncert 11. 12. 2026 (doplněno 1. 12. 2026)

- **11. 12. 2026 – Tradiční punkrock koncert v Huháči, Chomutov.** Vikendo uvádí kompletní line-up Do řady!, Legalizace a Station Beggars a adresu Huháč, 28. října 1068/13. Založen event event-do-rady-huhac-chomutov-2026-12-11 se stavem scheduled; přesný čas začátku není uveden. Doplněna ověřená adresa již existujícího venue Huháč a minimální profil Station Beggars.
- Dvě rozporné nabídky na 12. 12. 2026 (Plzeň vs. Teplice) zůstávají pending bez eventu. Nebyla provedena domnělá deduplikace ani vybrána jedna varianta bez potvrzení pořadatele.


### Kontrola konzistence větve Do řady! – 1. 12. 2026

- Zkontrolováno 33 event záznamů v letech 2006–2026: všechny event klíče ukazují na správný soubor v _index.json, všechny band_key mají indexovaný profil, všechny source_key existují v source_do.json i indexu a všechny nenulové venue_key mají indexované místo.
- V těchto eventech je 172 vazeb event–kapela. U oznámených, ale individuálně nepotvrzených vystoupení zůstává attendance_status scheduled; zrušená akce 28. 9. 2024 je cancelled; budoucí koncert 11. 12. 2026 je scheduled.
- Větev má 171 zdrojových záznamů včetně otevřených stop a rozporných budoucích listingů. Produkční import nebyl proveden.


### Houba – doplnění hran, lineupů a míst (1. 12. 2026)

- **21. 11. 2026 – Houba + Jet8, Prostor I4I5, Strakonice:** oficiální web Houby oznámil v den konání přesun koncertu na 20. 3. 2027. Původní event `event-houba-jet8-strakonice-prostor-i4i5-2026-11-21` je nyní `postponed`; obě původní účasti mají `cancelled`. Založen samostatný event `event-houba-jet8-strakonice-prostor-i4i5-2027-03-20` se stavem `scheduled`, se dvěma účinkujícími a stejným místem. Nový termín potvrzuje také oficiální koncertní stránka Houby.
- Založeno venue `venue-prostor-i4i5-strakonice` jako samostatný sál v objektu Ostrov 1415, adresa Na Ostrově 1415, Strakonice 386 01. Oficiální web rozlišuje sál Prostor I4I5 od celého objektu Ostrov 1415 a uvádí provozovatele Ostrov 1415 z.s.; historický provoz od roku 2018 a změna provozovatele v roce 2026 jsou uvedeny v popisu.
- **5. 12. 2026 – S čerty nejsou žerty, Biograffs, Děčín:** založen budoucí event `event-houba-hot-pants-dcradio-decin-biograffs-2026-12-05` se třemi doloženými kapelami HOT PANTS, DCRadio a Houba. Propojeno venue `venue-biograffs-decin`, adresa Teplická 348/44, a tři zdroje (oficiální archiv Houby, Bandzone a oznámení pořadatele). Oznámení uvádí dvě scény; doložen je pouze hlavní line-up, program akustické místnosti zůstává otevřený. Dveře od 18:00; Bandzone uvádí začátek v 19:00.
- **10. 12. 2005 – Roxor, Havlíčkův Brod:** doplněno venue `venue-roxor-havlickuv-brod` v úrovni `event_listing_only`, bez adresy. Dobová recenze potvrzuje pořadí No Sympathy, Brajgl, nepojmenovaná kapela, Punk Floid, Aurora a Houba. Neznámá kapela zůstává bez profilu; její slot je zachován mezerou v `sort_order`. Současná katalogová adresa Music clubu ROXOR nebyla přenesena do roku 2005, protože kontinuita adresy není doložena.
- Opraven `_index.json`: dříve přidané záznamy kapel, eventů a zdrojů, které byly chybně na kořenové úrovni, byly přesunuty do příslušných map `bands`, `events` a `sources`. Nové venue a eventy mají správné cesty.
- Kontrola: profil Houby nyní obsahuje **92 event_ids**; všechny tyto klíče jsou v indexu. Zkontrolované eventy 2005/2026 mají platné odkazy na kapely, zdroje a místa. Produkční import neproveden.
- **Otevřené položky další dávky:** doplnit nepojmenovanou kapelu 15. 12. 2006 ve Skrýchově; dohledat účinkující 24. 2. 2006 v Trenčíně; ověřit pořadí závěrečných kapel 18. 3. 2006 v Říčanech; doplnit program 12. 11. 2005 v Opavě; rozšířit line-upy 2026, kde zdroje používají pouze „support“ nebo „další“. U koncertu 5. 12. 2026 v Biograffsu dohledat druhou akustickou scénu.
- Pro aktuální Houba dávku se u každé akce doplňují nejméně tři doložené typy hran: kapela–akce, akce–místo a zdroj–entita/vazba. Každý dostupný další účinkující se přidává do line-upu; neidentifikované kapely zůstávají výslovně nepojmenované. Produkční import zakázán.


### RozpoR (Slovensko) – profil, diskografia, koncerty a graf väzieb (1. 12. 2026)

- Založen kompletný seed profil `band-rozpor-sk`: Bratislava, Slovensko, vznik máj 1999, štýly Oi!/hardcore punk/punk rock, aliasy Rozpor / RozpoR / ЯozpoR, oficiálny web, Bandzone, Facebook, Instagram a verejný kontakt. Profil obsahuje historickú a súčasnú zostavu vrátane nástrojov a období pôsobenia; súčasnú štvoricu Fabko, Datra, Zooroo a Bedla potvrdzuje oficiálne video z albumu Hrubá sila. Zaznamenané aj predchádzajúce mená Walter, Filip, Lupes, Rumun, Jazzy a Žlna.
- Doplnená diskografia ôsmich titulov z rokov 2000, 2002, 2004, 2009, 2011, 2014, 2016 a 2022. Pri prvom deme sú samostatne uvedené CD a MC; split Soundtrack out of the Box je evidovaný ako LP. Ku každému albumu je pripojený samostatný oficiálny zdroj.
- Založených **26 eventov** s **93 hranami event–kapela**: prvý koncert 2. 10. 1999 na Pionierskej ulici; koncert s Postoi, Úkryt, Menzes a P.P. pod Prístavným mostom 30. 6. 2001; všetkých deväť zastávok MAKE MORAVIA GREAT AGAIN Tour 2024 (RozpoR, Distax, MÄRNØ); šesť koncertov v roku 2025; deväť záznamov v roku 2026 vrátane zrušeného benefitu 5. 12. a koncertov pre VLKa 27. 11. v Lučenci a 28. 11. vo Svidníku.
- Novembrové koncerty pre VLKa: oficiálny koncertný program RozpoRu uvádza Slimák Pub v Lučenci a Klub Holičstvo vo Svidníku; nezávislý kalendár Capeet dopĺňa line-upy RozpoR / Veľkosklad / Prievan a RozpoR / Sistem Error / Nazi Tampons. Staršia cache domovskej stránky uvádzala pre 28. 11. Collosseum Košice, ale aktuálna koncertná stránka aj Capeet uvádzajú Svidník; starý údaj sa považuje za zastaraný. Adresa Slimák Pub je doplnená podľa GoOut ako Begova 23/15 (niektoré katalógy skracujú na Begova 15). Pri Holičstve zostáva adresa null, pretože verejné katalógy uvádzajú viac podobne pomenovaných miest na rôznych adresách a presnú identitu nie je bezpečné zlúčiť.
- Vytvorených **38 minimálnych profilov** spoluúčinkujúcich, **20 profilov venues** a **42 zdrojových záznamov**. Existujúce profily Zputnik, Volant, Čertůf Punk, V.V.Ú., Načo názov, Just Wär, The Peacemakers, Vysoké Napětí a Sistem Error dostali recipročné event_ids a zdrojové väzby. Každý event odkazuje na všetky doložené kapely, venue a zdroje; source records majú spätné hrany na event, kapely a miesto.
- Kontrola konzistencie: 26/26 eventov má správny súbor v `_index.json`; všetky kapely, venues a zdroje v eventoch majú indexované záznamy; profil RozpoRu obsahuje presne 26 event_ids. Pri poslednej kontrole boli zistené a opravené dve chýbajúce indexové položky pre novembrové koncerty. Produkčný import neprebehol.
- **Otvorené pokračovanie vetvy RozpoR:** doplniť úplné line-upy a eventy z archívov 2020–2023; doplniť ďalšie samostatné akcie 2024 mimo turné; overiť festivalové stopy Pohoda 2026, DIY Fest 2026 a Trnava 2026, kde sú line-upy neúplné alebo je uvedené „a ďalší“; doplniť koncerty medzi rokmi 2002–2023, ktoré oficiálna biografia spomína bez úplných dátumov a lineupov; následne rozširovať väzby spoluúčinkujúcich a miest podľa všeobecnej metodiky do hĺbky až 10 hrán. Neúplné festivalové záznamy neboli vytvorené ako hotové eventy. Produkčný import zakázaný.


## Samostatná úloha – kompletace všech profilů kapel (1. 12. 2026)

Rozsah této úlohy je výhradně **všech 141 profilů uvedených v data/seed_priprava/jsons/_index_band.json**. Nejde o rozšiřování koncertní sítě. Každý profil se musí samostatně prověřit proti veřejným zdrojům: identita, původ, město, žánry, období činnosti, biografický popis a sestava v textu, diskografie, oficiální web, sociální sítě, streaming, kontakty, logo a zdroje. Neověřené údaje zůstávají prázdné; shodné názvy se nesmějí slučovat bez ověření identity. Již dříve upravený profil se nepovažuje za zkontrolovaný, dokud neprojde úplným auditem.

- Celkový rozsah: **141 profilů** podle _index_band.json.
- V tomto průchodu prověřeno: **7 profilů** (ID 00100–00106).
- Aktualizováno: **6 profilů** – Acidez (00100), Banda (00101), Malomocnost prázdnoty (00102), Falešný obvinění (00103), Svoloč (00104), Průser (00106).
- Zputnik (00105): dohledány dvě veřejné stopy ke stejnojmenným českým punkovým kapelám s rozdílným obdobím a žánrovým popisem. Identita zatím není bezpečně rozlišena, proto nebyly přeneseny kontakty ani biografie a profil zůstává otevřený.
- Zbývá prověřit **134 profilů**. Dříve upravené profily (např. Houba, HNF, Inseminační stanice, Driák, Nežfaleš, P.U.M., E!E a Totální nasazení) se započítají až po novém úplném auditu.
- Poslední dokončená položka: **Průser (00106)**. Pokračovat od **Zputnik (00105)** – nejprve vyřešit identitu, poté navázat ID 00107.
- Změny jsou ukládány přímo do existujících souborů v data/seed_priprava/jsons/band/; produkční import je zakázán.


### Pokračování kompletního auditu profilů kapel (1. 12. 2026)

Tento stav nahrazuje předchozí průběžný součet z téhož dne:
- Index obsahuje 141 profilů.
- Veřejnými zdroji bylo v tomto pokračování samostatně prověřeno a aktualizováno **28 profilů: ID 00100–00107 a 00112–00131**.
- Profily ID **00108–00111** byly načteny a předběžně posouzeny, ale zatím neprošly stejným úplným veřejným auditem; nejsou započteny mezi dokončené.
- Zbývá tedy **113 profilů k úplnému auditu**, plus dokončit hloubkovou kontrolu ID 00108–00111.
- ID 00100–00131 byly zkontrolovány souvisle, nikoli jen podle původních zdrojů; u nejasných identit a nedoložených údajů zůstaly mezery. Aktualizované profily byly po zápisu znovu načteny a ověřeny.
- Poslední dokončený profil: **Sektor 20,0 (00131)**. Další pokračování od **ID 00132**.
- Změny zůstávají výhradně v data/seed_priprava/jsons/band/. Produkční import neproběhl.


### Pokračování auditu – dokončení ID 00132–00141 (1. 12. 2026)

- Doplněny a po zápisu ověřeny profily ID 00132–00141: Cliftons, Chaos v Rytme, Barikády z popelnic, Zero Tolerance, Unity, Pankhart, Zločin, Stres tanec, S.A.S. a Proti Směru.
- Rozšířena diskografie, historie, sestavy, veřejné kontakty a zdroje podle dostupnosti. U Stres tanec zůstává připravovaný split s Retroprotestem mimo diskografii, protože zdroj z 19. 8. 2025 potvrzoval pouze přípravu vydání.
- Celkem je nyní dokončeno **38 profilů**: ID 00100–00107 a 00112–00141. ID 00108–00111 jsou stále jen předběžně načteny a čekají na úplný audit.
- Zbývá úplně prověřit **103 profilů** (ID 00001–00099 a 00108–00111).
- Poslední dokončený profil: **Proti Směru (00141)**. Další krok: úplně prověřit ID 00108–00111, poté pokračovat od ID 00001.
- Produkční import neproveden.


### Průběžný audit všech profilů – aktualizace 1. 12. 2026

- Dokončena kontrola a doplnění profilů ID **00001–00025**. U profilů s dohledanými kontakty byly doplněny veřejné bookingové e-maily a telefony; u diskografií byly opraveny nebo doplněny doložené tituly. Plexisovjanka je vedena jako samostatný vzpomínkový projekt, nikoli jako pokračování původních Plexis.
- Spolu s dříve dokončenými ID **00100–00141** je nyní úplně prověřeno **67 z 141 profilů**.
- Zbývá prověřit **74 profilů: ID 00026–00099**.
- Další pokračování od **ID 00026**. Všechny zápisy jsou v `data/seed_priprava/jsons/band/`; produkční import neproběhl.


### Průběžný audit všech profilů – aktualizace 1. 12. 2026

- Dokončeny a po zápisu ověřeny profily ID **00026–00060**. Rozšířeny diskografie, biografie, sestavy a veřejné kontakty podle ověřitelných zdrojů.
- V indexu byla nalezena chybějící fyzická položka `band/band_prazsky_vyber_00058.json`; profil Pražského výběru byl vytvořen z doložených historických zdrojů a následně znovu načten.
- Celkem je nyní dokončeno **102 z 141 profilů**: ID 00001–00060 a 00100–00141.
- Zbývá prověřit **39 profilů: ID 00061–00099**.
- Další pokračování od **ID 00061**. Změny jsou pouze v seed přípravě, produkční import neproběhl.


## Dokončení kompletního auditu všech profilů kapel (1. 12. 2026)

- Dokončen audit **141/141 profilů** uvedených v `data/seed_priprava/jsons/_index_band.json`.
- Každý profil byl samostatně zkontrolován proti veřejným zdrojům. Podle dostupnosti byly doplněny a opraveny biografie, původ a lokalita, žánry, období činnosti, sestavy v textu, diskografie, oficiální weby, sociální a streamovací profily, veřejné kontakty a zdroje.
- Neověřené údaje nebyly doplňovány odhadem. U kapel, u nichž nebyla veřejná diskografie, kontakt, aktuální sestava nebo přesné město dohledatelné, zůstávají tyto položky prázdné nebo je omezení vysvětleno v popisu.
- Opraveny chybějící profilové soubory v indexu pro Pražský výběr (00058), Altın Gün (00081), Vrbovskí víťazi (00086), Drť (00089), Veľká Potreba (00092) a Zohra – Afghan Women's Orchestra (00094). Odstraněny duplicitní neindexované varianty názvů souborů.
- Závěrečná kontrola GitHub stromu: **141 položek v indexu, 141 souborů kapel, 0 chybějících indexových souborů a 0 neindexovaných souborů**.
- Všechny změny zůstávají v `data/seed_priprava/`. Produkční import ani nasazení do produkce nebylo provedeno.


### Stará puška a Staré pušky – samostatné profily (2. 12. 2026)

- Aktualizován existující profil **Stará puška (00025)**: veřejný oficiální web potvrzuje samostatný sólový projekt, debutové album *Maminko, vzbuďte mě, až bude vidět moře* (2020), LP *Děkuji, jsem syt!* (2024), sólové recitály a vystupování s multiinstrumentalistou Šponym. Původ, konkrétní město a přesný žánrový štítek zůstávají neuzavřené; profil proto zůstává `unclassified`. Shoda názvu u festivalových listingů sama o sobě nedokládá totožnost interpreta.
- Založen nový profil **Staré pušky (00049)**: česká severomoravská punkrocková skupina. Oficiální web datuje historii na konec roku 2010; Bandzone uvádí starší neformální počátky kolem roku 2005 a tvorbu/nahrávání na přelomu 2009/2010. Rozpor je zachován v popisu, nikoli svévolně sloučen do jediného data vzniku. Ověřena sestava Petr „Sydney“ Matěj, Martin „Bart“ Hájek, Stanislav Hanák a Zdeněk „Špony“ Šponar; domovské město zůstává prázdné, protože členové pocházeli z více měst.
- Doplněna ověřená diskografie Starých pušek: *Sladkých 11* (2010), *Stálo to za to* (2014) a *Zlatá kolekce 2010–2021* (3×LP). U sólového projektu Stará puška evidována alba z let 2020 a 2024.
- Použité zdroje: oficiální profily `starepusky.cz/starepusky/` a `starepusky.cz/starapuska/`, Bandzone, Mighty Sounds, CS Music a rozhovor Jakuba Malovaného. Samostatné koncertní vazby nebyly vytvářeny bez kontroly konkrétní identity a doložení účasti.
- Profily a index byly zapsány do `data/seed_priprava/jsons/band/` a `_index_band.json`. **Produkční import ani nasazení neproběhly.**


## Profily historických a současných punkových kapel (2. 12. 2026)

- Rozšířen index z 49 na **58 profilů**. Nově založeny: Inseminační stanice (00050), Slobodná Európa (00051), Zastávka Mileč (00052), Malomocnost prázdnoty (00053), Aqva Silentia (00054), Zeměžluč (00055), Mladé rozlety (00056), Modrý tanky (00057) a Volant (00058).
- Ověřeny a využity existující profily Znouzectnost (00009) a Driák (00020); Znouzectnost doplněna o aliasy ZNC/Znouze a historický zdroj k návaznosti na Zastávku Mileč. Driák již obsahoval ověřený profil s historií, sestavou a diskografií, proto nebyl duplicitně zakládán.
- Zvláštní rozlišení identit a období: Zastávka Mileč a Znouzectnost jsou dvě samostatně evidované historické etapy jedné kapely; profily mají vlastní `id`, ale sdílejí `identity_id` 00009. Zastávka Mileč není alias; Mladé rozlety měly původní období 1987–1990 a obnovení 2001–2015, přičemž po personální změně v roce 1988 vystupovaly jako Schizofrénia; Malomocnost prázdnoty se po rozpadu v roce 1998 ještě vrátila na turné a pozdější jednotlivá vystoupení.
- U Modrých tanků zachován doložený tvar názvu **Modrý tanky**. U kapel bez spolehlivě ověřeného města, aktuální sestavy nebo úplné diskografie nebyly údaje domýšleny.
- Profily využívají oficiální weby, Bandzone, Českou televizi – Bigbít, Projekt Punk, Databázi punku, CS Music a další katalogové či rozhovorové zdroje. Vazby mezi Zastávkou Mileč a Znouzectností, stejně jako koncertní předskokanství Aqva Silentia před Znouzectností, jsou popsány ve zdrojích; nebyly vytvářeny neověřené samostatné koncertní záznamy.
- Změny jsou uloženy výhradně v `data/seed_priprava/jsons/band/`, v `_index_band.json` a v tomto výzkumném README. **Produkční import ani nasazení neproběhly.**


## Požadované profily a nové vazby (2. 12. 2026)

- Přidány profily 00059–00071: Konflikt, Nekultúra, P.V.A., Šanov 1, Davová psychóza, nabosoposkle, Ztráta Času, Vráťa Hošek, Apple Juice, Takhle Vole, Rozruch!, Emergency Brake a Lepší Stavy.
- Sex Deviants (00016) již existoval a nebyl duplikován.
- Doložené vazby: Konflikt – Totální nasazení (společné výroční turné 2010); Davová psychóza – Zeměžluč (split EP 2001); Číro Fest 2025 propojuje Vráťu Hoška, Apple Juice, Lepší Stavy, Takhle Vole a Emergency Brake. Rozruch! se objevil na společné akci s Total Chaos a Nervou 24. 5. 2024 v Kabinetu MÚZ.
- U Ztráty Času byla rozlišena chomutovská punk-ska kapela od stejnojmenné pražské metalové formace. Vráťa Hošek je veden odděleně od Vadného Hrošíka. Lepší Stavy mají otevřenou návaznost na pozdější název Stav ztráty.
- Zdrojové profily jsou v jsons/source/source_requested_bands_2026.json; index kapel obsahuje 71 položek a čítač band byl synchronizován na 71. Produkční import nebyl proveden.


## I.Z.S. → Čmoudfest X. (2. 12. 2026)

- Zapsán event 00024: Čmoudfest X., 11. 7. 2026, Areál pohostinství Sopřeč; venue 00024.
- Oficiální plakát obce potvrzuje devět kapel: Punk Floid, !V.V.Ú., Houba, E!E, Nežfaleš, Žádnej Stres, V.P.R., Bez Šance a I.Z.S. CS MUSIC uvádí pouze sedm; rozpor je zaznamenán a rozhoduje primární plakát.
- Nové profily: V.P.R. (00072), VHS (00073) a E!E (00074). VHS není v oficiálním line-upu a její koncertní činnost byla po úmrtí zpěváka Adama Vitáska v dubnu 2026 ukončena.
- Zdrojový soubor `source_izs_cmoudfest_2026.json` obsahuje 8 zdrojů. Post-event potvrzení skutečného odehrání jednotlivých setů nebylo nalezeno; účasti jsou podle oficiálně zveřejněného programu.
- Nové počty katalogu: 74 kapel, 24 venues, 24 eventů 2026, 2 turné. Hloubka I.Z.S. → event → účinkující = 2 hrany. Produkční import neproveden.


## I.Z.S. → Kravín Fest 2026 – 10. ročník (2. 12. 2026)

- Zapsán event 00025 (31. 7.–1. 8. 2026) a venue 00025: Kravín Chválkov – areál Kravín Fest. Oficiální web potvrzuje zemědělský areál na okraji Chválkova; adresa Chválkov 41, 394 93 Mnich je pouze sekundárně doložená, GPS zůstává null.
- Oficiální pořadatel zveřejňuje kompletní 22kapelový line-up a přesné časy setů. Pátek: Born2Drill, J.Z.L.F., Bratislavské Dievčatá, E!E, The Fialky, The Cloverhearts, Zeměžluč, Jet8, 111. Pivní Peruť. Sobota: Psychohlína, Nízká Úroveň, Punk Floid, Nežfaleš, Volant, Driák, Tragedis, !V.V.Ú., Vision Days, Rumkicks, Total Chaos, The Mistakes, I.Z.S.
- Předběžná verze line-upu obsahovala Totální nasazení, ale pořadatelé jej 3. 6. 2026 nahradili !V.V.Ú.; aktuální line-up byl přepsán podle oficiálního programu.
- Nové profily 00075–00085: Born2Drill, Jablko znetvořené lidským faktorem, Jet8, 111. Pivní peruť, Psychohlína, Nízká Úroveň, The Cloverhearts, Rumkicks, Total Chaos, The Mistakes a Funus Band. Funus Band je historická etapa stejné identity jako JZLF (00076), ale má samostatný profil.
- Zdrojový profil `source_izs_kravin_fest_2026.json` obsahuje osm zdrojů. Nové počty: 85 kapel, 25 míst, 25 eventů 2026, 2 turné. Hloubka I.Z.S. → festival → JZLF → Funus Band = 3. Produkční import neproveden.


## Funkce šroubu – nový profil a historické vazby (2. 12. 2026)

- Založen profil **Funkce šroubu (00086)**: česká hardcore-punková/punkrocková kapela z Blatné, vznik na jaře 1997. Profil obsahuje historii, ověřený první koncert 19. 9. 1997 ve staré škole v Buzicích, rané a pozdější personální změny a doloženou diskografii.
- Zdroje potvrzují, že kapela vznikla pod názvem **Incident** a na jaře 1998 se přejmenovala na Funkci Šroubu. Incident zatím není veden jako samostatný profil: dostupné podklady popisují raný název, ale je třeba samostatně ověřit, zda pod ním proběhlo veřejné vystoupení, než se případně založí historická entita.
- Historické personální vazby: kytarista Bafalo přišel z kapely **Kašel**; Ymrich alias Strachy byl spojen s **Kroužek kolečko**. Na prvním koncertě 19. 9. 1997 v Buzicích hrály také **Kašel** a **Fléglův Syndrom**. Tyto názvy jsou evidovány jako otevřené uzly k ověření a propojení; nebyly vytvářeny neověřené profily ani koncertní eventy.
- Diskografie doplněna o demo *Dobrý den* (1999), šestipísňový singl (2002), alba *Nepřipadá vám někdy?* (2003), *Divim se divim...* (2005), *Čert ho vem* (2009), *Řev* (2017), kompilaci *Den přeslavný* (2009) a vinylovou reedici *Nepřipadá vám někdy?* (2023).
- Bandzone a Darkzin dokládají další koncertní výskyty, například Hejbni Kostrou! Fest 2024 (Třebíč), Punkáči v Exilu 2023 (Ústí nad Labem), Riot over River 2023 (Praha) a akce v letech 2025–2027. Tyto položky zůstávají kandidáty pro samostatné ověření eventu, místa a kompletního line-upu; do event seedu zatím nebyly zapsány.
- Zdroje jsou uloženy v `jsons/source/source_funkce_sroubu_2026.json`. Nový profil je 00086; index a čítač kapel synchronizovány na 86. Další krok větve: ověřit koncertní historii Funkce šroubu, zejména koncerty s Kašlem a Fléglovým Syndromem, a prověřit samostatný profil historického názvu Incident. Produkční import neproveden.


## Funkce šroubu – koncertní síť 2026 (2. 12. 2026)

- Potvrzeno a zapsáno propojení Funkce šroubu ↔ Galanti přes koncert 14. 2. 2026 v Klubu 007 Strahov, Praha (19:00–22:00, 300 Kč). Založen profil Galanti band-galanti-cz (ID 00087), místo venue-klub-007-strahov-cz (ID 00026) a event event-funkce-sroubu-galanti-2026-02-14 (ID 00026).
- Oficiální kontakt klubu ověřuje adresu Koleje ČVUT, Blok 7, Chaloupeckého 1903/6, Praha 6. Galanti je vedena jako pražská shoegaze-violence kapela; vznik a sestava zůstávají neznámé.
- Další větev k průzkumu: 10. 4. 2026 Loud Undrground (Hospoda U Datla, KAKKTUS, Commodore 64), 16. 5. 2026 Eger Fest (Bohušovice nad Ohří) a 13. 6. 2026 God Save the Chaos (Střelské Hoštice).


## Funkce šroubu – Loud Undrground (10. 4. 2026)

- Zapsána vazba Funkce šroubu – KAKKTUS – Commodore 64 na koncertě Loud Undrground 10. 4. 2026 v Hospůdce U Datla, Blatná (20:50). Adresa Nádražní 633 je doložena detailem koncertu Bandzone.
- Založeny profily KAKKTUS (00088) a Commodore 64 (00089), venue Hospoda U Datla (00027) a event Loud Undrground (00027). Commodore 64: Strakonice, hardcore punk, vznik 2013. KAKKTUS: Šternberk, punk-rock'n'roll.


## I.Z.S. → Lesní Punk 2026 (2. 12. 2026)

- Lesní Punk 2026: 22.–23. 8. 2026, Pecova usedlost, Vrbětice 17, 350 Kč. Bandzone uvádí devět účinkujících: The Rawers Garage Raw, Barkas, I.Z.S., Nechápadla, Vigor, PPB – Prášek proti Blbosti, P.L.H., Sicherhatesystem a Cyrax (IT). Oficiální archiv pořadatele dokládá areál i GPS.
- Profily: The Rawers 00090, Barkas 00091, Nechápadla 00092, Vigor 00093, PPB 00094, P.L.H. 00095, Sicherhatesystem 00096 a Cyrax 00097; I.Z.S. 00017. Vigor má nevyřešenou identitu vůči historické ostravské kapele, Cyrax je zahraniční progressive metal.
- Venue Pecova usedlost 00028 a event Lesní Punk 00028. Při opravě byly odstraněny duplicitní ID 00086–00093, která kolidovala se staršími profily; indexy a čítače jsou nyní synchronizované. Stav: 97 kapel, 28 míst, 28 akcí 2026, 2 turné. Produkční import neproveden.


## I.Z.S. → Lesní Punk → Nechápadla → Nechápadla fest (2. 12. 2026)

- Třetí hrana ověřena přes Nechápadla fest 2026, 11.–12. 4. 2026, Sokolovna Chotěboř. Bandzone uvádí deset kapel a vstupné 500 Kč v předprodeji / 600 Kč na místě.
- Zapsáno sedm nových profilů 00098–00104: Banda, Agtergat, Kanárci, Pivo Zdarma!, Pozor Mamut, Fousatej Had a Hellraisers (acoustic covers) HK. Stávající profily Psychohlína, Bermudskej Kvádr a Nechápadla byly znovu použity. Rozpor Fousatej Had/Hat zachován.
- Sokolovna Chotěboř 00029, event Nechápadla fest 2026 00029. Zdrojový profil `source_nechapadla_fest_2026.json`. Celkový stav: 104 kapel, 29 míst, 29 akcí 2026, 2 turné. Produkční import neproveden.


## Stará Puška – sólový projekt a koncertní vazby 2026 (2. 12. 2026)

- Existující profil Stará puška 00025 představuje sólový projekt Petra „Sydneyho“ Matěje. Staré pušky 00049 jsou samostatná kapela založená na konci roku 2010. Český rozhlas uvádí Starou pušku jako komornější podobu kapely; identity se neslučují a koncerty se přidělují podle konkrétního programu.
- Zapsány tři eventy: GOD SAVE THE CHAOS fest volume 12 (13.–14. 6. 2026, U potoka za kempem, Střelské Hoštice, event/venue 00030), Střepy a střípky – Akustický Žižkov podruhé (13. 11. 2026, Hospůdka Nad Viktorkou, event/venue 00032) a Punk Rock Xmas vol. 19 (12. 12. 2026, Futurum Music Bar, event/venue 00031).
- GOD SAVE aftermovie potvrzuje skutečně odehrané vystoupení Staré Pušky a dalších kapel. Rozpor Modrý Pondělí vs. Pondělníci je otevřený; čas 19:00 nebyl přiřazen konkrétnímu profilu. Střepy a střípky má čas začátku nejednotný 19:00/20:00, proto zůstává null. Punk Rock Xmas má oficiální set Stará Puška 20:00–21:00.
- Nové profily 00105–00111: Modrý Pondělí, Do řady!, TOSH!, Crow to Crow, Krwawý Koleno, Garage Rattlesnakes a Death in Your Yard (Izrael; pouze minimální účastnický záznam). Aktualizovány také existující profily Staré Pušky, Funkce šroubu, PPB, The Fialky, Nežfaleš a Štamgasti.
- Zdrojový soubor `source_stara_puska_2026.json`. Celkový stav seedu: 111 kapel, 32 míst, 32 akcí 2026, 2 turné. Produkční import neproveden.


## Staré pušky – skupina, festival a koncertní vazby (2. 12. 2026)

- Skupina **Staré pušky 00049** je oddělena od sólového projektu **Stará Puška 00025**. Personální/historické vazby: Sydney → Degradace; Bart → Proti směru; Standa má podle oficiální historie Starých pušek dřívější hostování v Degradaci; Bandzone a Mighty Sounds uvádějí také Naarden jako součást hudebních kořenů.
- Zapsán **Staré pušky festival 2026 (vol. 3)**, 10.–11. 7. 2026, Hlučínská štěrkovna (event 00033, venue 00033). Propojené kapely: The Fialky, Staré pušky, !V.V.Ú., Houba, Driák, Volant, Springless, Bratislavské Dievčatá, Švindl, Jednota Kolín, Dafy and the Rafters, Prinz von Sternberg, Jiří Drtil, Jarek Murin a samostatná Stará Puška.
- Programové seznamy se rozcházejí: městský archiv, Darkzin a pozdější archiv The Fialky uvádějí odlišná jména (např. Dafy and the Rafters / The Rafters, Jirka Drtil / Pavel Kejba Matěj a další). Varianty zůstávají oddělené, dokud nebude ověřena jejich totožnost.
- Třetí hrana: Dafy and the Rafters → **Springless + Louty + Dafy and the Rafters**, 30. 10. 2026, Klub 007 Strahov (event 00034, existující venue 00026). Nové profily Springless 00112, Dafy and the Rafters 00113, Prinz von Sternberg 00114, Jiří Drtil 00115, Jarek Murin 00116 a Louty 00117.
- Zdrojový profil: `source_stare_pusky_network_2026.json`. Čítače: 119 kapel, 33 míst, 34 akcí 2026, 2 turné. Produkční import neproveden.


## Historické kořeny Starých pušek – doplnění (2. 12. 2026)

- Založeny profily Naarden 00118 (Jeseník, alternative punk, dobový doklad 2006) a Degradace 00119 (Ostrava, od 1999). Degradace je spojena se Starými puškami přes odchod Sydneyho v roce 2010; Proti směru přes člena Barta. Naarden je potvrzen jako hudební kořen, ale přímá personální vazba zatím není ověřena.
- Zdroje dokazují historické vazby, nikoli společnou identitu; žádné profily nebyly sloučeny. Počet kapel 119.


## Punk Island – obnovená klubová řada 2026 (2. 12. 2026)

- Zapsány akce **Cestujúci Punk Island Fe(a)st – Košice**, 24. 1. 2026 (event 00035, Collosseum Club 00034) a **Cestujúci Punk Island vol. 2 – Bratislava**, 18. 12. 2026 (event 00036, Randal Club 00035).
- Košice: Hrubý Domáci Produkt 00120, Punkreas 00121, Auróra 00122, Konflikt 00059. Bratislava: The Trousers 00123, P.U.M 00021, Hrubý Domáci Produkt 00120, Punkreas 00121, Konflikt 00059, !V.V.Ú. 00014, Lecsa-Punk 00124.
- Založeny nové profily všech pěti nových kapel a doplněny festivalové odkazy v profilech stávajících účinkujících. Zdroje v `source_punk_island_2026.json`.
- Návratový festival navazuje na původní Punk Island, který se konal v Dobrohošti; historické ročníky 2004–2008 a neúplně doložený rok 2003 jsou zařazeny do další fáze výzkumu. První obnovená klubová zastávka se konala 19. 12. 2025 v MMC Bratislava.
- Čítače: 124 kapel, 35 míst, 36 akcí 2026, 2 turné. Produkční import neproveden.


### Třetí zastávka Cestujícího Punk Islandu 2026 – Banská Bystrica

- Doplněna akce **Cestujúci Punk Island Stred**, 14. 3. 2026, Urban Spot 00036, event 00037. Line-up: Veľkosklad 00125, Hrubý Domáci Produkt 00120, Hasiaci Prístroj 00126, N.V.Ú. 00127, Konflikt 00059, The Trousers 00123 a Punkreas 00121.
- Profily N.V.Ú. a !V.V.Ú. zůstávají oddělené; !V.V.Ú. vznikla po odchodu Štěpána Málka z N.V.Ú. v roce 2019.
- Čítače po doplnění: 127 kapel, 36 míst, 37 akcí 2026. Zdrojové doklady v `source_punk_island_2026.json`.


### Cestujúci Punk Island F(w)est – Bratislava 2025

- Zapsán event **00038**, 19. 12. 2025, Majestic Music Club (venue 00005). Program: Zputnik 00128, Hrubý Domáci Produkt 00120, zakázanÝovoce 00129, Auróra 00122, Konflikt 00059, Načo Názov 00130, Fishing Strip 00131.
- Nové profily 00128–00131; u všech doplněna biografie a dostupná diskografie, u každého také zdrojový doklad účasti. Zdroj `source_punk_island_2025.json`.
- Celkový počet kapel 131; akcí celkem 38 (37 v roce 2026 a 1 v roce 2025). Produkční import neproveden.


## Původní Punk Island – ročník 2008

- Zapsán event **Punk Island 2008**, 18.–19. 7. 2008, Dobrohošť (event 00039, venue 00037). Punkgen uvádí 38 účinkujících a vstupné 500 / 590 SKK.
- Nové profily 00132–00159; stávající profily účinkujících byly doplněny o vazbu. Zahraniční interpreti jsou vedeni v minimálním rozsahu; u BSC a Clockwork Rebels zůstává identita otevřená.
- Aktuální čítače: 159 kapel, 37 míst, 39 akcí celkem. Další na řadě: 2007, 2006, 2005, 2004 a 2003.


## Původní Punk Island – vol. 6 (2007)

- Zapsán event **Punk Island vol. 6**, 20.–21. 7. 2007, Dobrohošť (event 00040, venue 00037). Ticketportal potvrzuje šestý ročník, ceny a 182 kapel z 15 zemí v dosavadní historii. Dobový program uvádí 38 kapel a časy.
- Nové profily 00160–00184; existující profily účinkujících byly doplněny. Extip je veden jako jedna identita s historickým aliasem Ex-Tip.
- Čítače: 184 kapel, 37 míst, 40 akcí celkem. Další na řadě: 2006, 2005, 2004 a 2003.


## Původní Punk Island – vol. 5 (2006)

- Zapsán event **Punk Island vol. 5**, 21.–22. 7. 2006, Dobrohošť (event 00041, venue 00037). Line-up obsahuje 36 kapel rozdělených na pátek a sobotu, ceny 350/500/590 SKK.
- Nové profily 00185–00206; existující profily účinkujících rozšířeny o festivalovou vazbu. Zahraniční kapely zůstávají v minimálním rozsahu.
- Čítače: 206 kapel, 37 míst, 41 akcí celkem. Další na řadě: 2005, 2004 a 2003.


## Původní Punk Island – vol. 4 (2005)

- Zapsán event **Punk Island vol. 4**, 22.–23. 7. 2005, Dobrohošť (event 00042, venue 00037). Line-up obsahuje 40 kapel ve dvou dnech.
- Nové profily 00207–00230; existující profily doplněny o koncertní vazbu. Baunkrupt je ověřena jako chybný přepis Bankrupt (HU).
- Čítače: 230 kapel, 37 míst, 42 akcí celkem. Další na řadě: 2004 a 2003.


## Původní Punk Island – vol. 3 (2004)

- Zapsán event **Punk Island vol. 3**, 16.–17. 7. 2004, Dobrohošť (event 00043, venue 00037). Předfestivalové oznámení potvrzuje 40 kapel; dostupný report a další zdroje dokládají 28 jmen.
- Nové profily 00231–00244; stávající profily účinkujících doplněny o vazbu. Zahraniční interpreti jsou vedeni v minimálním rozsahu.
- Čítače: 244 kapel, 37 míst, 43 akcí celkem. Další na řadě: 2003; u 2004 zůstává otevřených 12 jmen.


## Původní Punk Island – vol. 2 (2003)

- Zapsán event **Punk Island vol. 2**, 18.–19. 7. 2003, Dobrohošť (event 00044, venue 00037). Zóna A potvrzuje 18. 7., Totální nasazení 19. 7. a Setlist.fm oba dny.
- Doloženo 14 účinkujících z koncertních archivů; nově profily 00245–00252. Předfestivalový článek Vasárnap (4. 7. 2003) navíc uvádí Cool Head Clan, Argies, Scrapy, Skeptic Eleptic a Ex-Tip; připojeno dalších pět účinkujících, tři nové zahraniční profily 00255–00257, Extip a Scrapy využívají existující profily. Nyní je doloženo 19 jmen z avizovaných 38 kapel. Produkční import neproveden.
- Čítače: 252 kapel, 37 míst, 44 akcí celkem. Další na řadě: první ročník 2002.


## Původní Punk Island – vol. 1 (2002)

- Zapsán event **Punk Island vol. 1**, 19.–20. 7. 2002, Dobrohošť (event 00045, venue 00037). Dobový report Új Szó potvrzuje fotbalové hřiště v Doborgazu, přibližně 1 200 návštěvníků a 27 kapel; jmenovitě dokládá Zónu A, Auróru, N.V.Ú., Speichelbroiss, Konflikt, Rómeó Vérzik, Sodn Dan a Frustkiller. Připojeno osm doložených kapel, založen profil Sodn Dan (00254); citace zpěváka Prosectury nebyla považována za důkaz jejího vystoupení.
- Čítače po následném doplnění Sodn Dan: 254 kapel, 37 míst, 45 akcí celkem. Produkční import neproveden.


### Doplnění Punk Island 2004 – Le Lindows

- Předfestivalové oznámení Vasárnap jmenuje navíc polskou kapelu Le Lindows; profil 00253 a vazba na event 00043 byly doplněny. Ročník 2004 má nyní 29 doložených kapel z avizovaných 40.
- Celkový počet kapel v seedu: 253.


### Otevřené historické nesrovnalosti – Punk Island

- **2003:** Zóna A, Totální nasazení a Setlist.fm potvrzují 18.–19. 7.; Punkgen fotogalerie má popisek 25. 7. 2003. Hlavní event zůstává 18.–19. 7., neshoda je zaznamenána v eventu 00044 a zdroji.
- **2006:** koncertní archiv Punkgen a dobové oznámení potvrzují 21.–22. 7.; Punkgen fotogalerie uvádí 14.–15. 7. Event 00041 používá 21.–22. 7. podle koncertního programu a oznámení, alternativní datum je zachováno jako rozpor.
- **2007:** Ticketportal uvádí hlavní program 20.–21. 7., ale otevření festivalových bran již 19. 7. ve 12:00. Event 00040 má období 19.–21. 7. a hlavní koncertní datum 20.–21. 7.
- **2008:** Punkgen fotogalerie uvádí 17.–18. 7.; Punkgen koncertní archiv, Punk Portal a archiv The Fialky potvrzují program 18.–19. 7. Event 00039 zachycuje širší rozpětí 17.–19. 7. a uvádí hlavní program 18.–19. 7. Čas The Fialky je rovněž rozporný: jejich archiv uvádí 12:00, festivalový program 12:55–13:30.
- Neúplné line-upy: 2002 má potvrzených 8 jmen z celkových 27 kapel; 2003 má 19 doložených jmen; 2004 má 29 doložených jmen z avizovaných 40. Další výzkum má přednostně hledat kompletní dobový program prvního ročníku 2002 a zbývajících 11 jmen ročníku 2004; u 2003 pokračovat hledáním úplného programu 38 kapel.


## Punk Island 2002 – doplnění dobového reportu (2. 12. 2026)

- Új Szó publikovalo 26. 7. 2002 report z prvního ročníku: dvoudenní festival 19.–20. 7. na fotbalovém hřišti v Doborgazu, přibližně 1 200 návštěvníků a celkem 27 účinkujících.
- Jmenovitě jsou potvrzeni Zóna A, Auróra, N.V.Ú., Speichelbroiss, Konflikt, Rómeó Vérzik, Sodn Dan a Frustkiller. Osm kapel bylo propojeno s eventem 00045; sedm profilů již existovalo, nově založen Sodn Dan 00254 (Slovinsko, Železniki; grindcore/hardcore punk, profil zahraničního účinkujícího).
- Zpěvák Prosectury poskytl v reportu citaci; to není dostatečný důkaz, že kapela na festivalu vystoupila, proto nebyla připojena k line-upu.
- Venue 00037 bylo rozšířeno na období 2002–2008: dobový článek potvrzuje fotbalové hřiště v Doborgazu již v roce 2002. Přesná adresa a GPS zůstávají null.
- Zdroj `source_punk_island_2002.json` doplněn o Új Szó a vazby na event i osm jmenovaných kapel. Celkový počet kapel 254. Kompletní line-up 27 kapel zůstává otevřený; zbývá dohledat 19 nejmenovaných účinkujících.
- Další krok: hledat dobový plakát nebo archivní program 2002; poté doplnit chybějících 11 jmen ročníku 2004. Produkční import neproveden.


## Punk Island vol. 2 – doplnění předfestivalového článku (2. 12. 2026)

- Vasárnap zveřejnil 4. 7. 2003 článek „Doborgazi underground“ k festivalu 18.–19. 7. 2003. Potvrzuje opakování akce v Doborgazu a výslovně jmenuje Auróru, N.V.Ú., Konflikt, Rómeó Vérzik, Cool Head Clan, Davovou Psychózu, Ex-Tip, Argies, Scrapy, Speichelbroiss a Skeptic Eleptic. Autor upozorňuje, že jde pouze o výběr účinkujících, nikoli kompletní seznam.
- Event 00044 doplněn o pět nových vazeb: Cool Head Clan (00256), Argies (00255), Scrapy (00208 – existující profil), Skeptic Eleptic (00257) a Ex-Tip (alias existujícího profilu Extip 00168). Žádné duplicity identity nebyly založeny.
- Nové zahraniční profily v minimálním rozsahu: Argies (Argentina, Rosario, od 1984), Cool Head Clan (Maďarsko, od 1999) a Skeptic Eleptic (Rakousko, St. Pölten, 1999–2010). Ověření identity Skeptic Eleptic podporuje také profil FM4; varianta Sceptic Eleptic z roku 2002 zůstává aliasem.
- Pro ročník 2003 je nyní propojeno 19 jmen z historického odhadu 38 kapel. Setlist.fm, oficiální archivy Zóny A a Totálního nasazení a předfestivalový článek Vasárnap se vzájemně doplňují; přesný úplný line-up není k dispozici.
- Zdroj `source_punk_island_2003.json` rozšířen o samostatný záznam Vasárnap a vazby na event, venue i jmenované kapely. Profily Extip 00168 a Scrapy 00208 doplněny o důkazní odkaz.
- Čítač kapel zvýšen na 257; eventů 45, míst 37, turné 2. Produkční import neproveden.
- Další krok: hledat úplný archivní program 2003 (38 kapel); paralelně pokračovat v hledání plakátu prvního ročníku 2002 a 11 dosud nedoložených jmen Punk Island vol. 3 (2004).


## Punk Island 2004 – personální hrana Konflikt ↔ Galadriel (2. 12. 2026)

- V dobovém reportu Metalopolis z Punk Islandu vol. 3 (16.–17. 7. 2004) je u vystoupení Konfliktu uveden nový kytarista Tomáš, označený jako kmenový člen doommetalové Galadriel. Zpráva Šamorínčan z 12. 10. 2020 identifikuje hudebníka jako Tomáše „Tomax“ Gábriše a potvrzuje jeho působení v Konfliktu v letech 2004–2005 i návrat do kapely v roce 2020.
- Založen profil související, nikoli punkové kapely Galadriel (00258): Bratislava, Slovensko, vznik 1995, gothic/doom metal. Doplněna základní diskografie a zdroje k historii. Galadriel není přidána do line-upu Punk Islandu; jde výhradně o personální vazbu přes Tomaxe Gábriše.
- Profil Konflikt 00059, event Punk Island vol. 3 00043 a zdrojový profil source_punk_island_2004.json byly doplněny o tuto hranu. V souladu se schématem nebylo vytvořeno přímé pole Band–Band; společná osoba je popsána v obou profilech a propojena přes důkazní source links[].
- Čítače: 258 kapel, 37 míst, 45 akcí celkem, 2 turné. Line-up ročníku 2004 zůstává 29/40; tato rešerše nepřidává dalšího účinkujícího. Produkční import neproveden.
- Další krok: pokračovat v hledání úplného programu Punk Islandu 2003 (19/38), neznámých účinkujících ročníku 2002 (8/27) a zbývajících 11 jmen ročníku 2004.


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


## Punk Island 2003 – kontrola maďarského archivu a oprava souhrnu (2. 12. 2026)

- Skutečný event 00044 obsahuje **20 propojených účinkujících**. Starší archivní odstavec uvádějící 19/38 je historický stav před doplněním Cenzúry; aktuální počet je 20/38.
- Punk Portál eviduje v seznamu článků report „2003. VII. 18-19. – Doborgaz – Punk Island“, avšak indexová stránka neotevírá obsah reportu. Žádné nové kapely z tohoto odkazu nebylo možné bezpečně potvrdit, proto se nezapisuje nová vazba.
- Popis eventu 00044 byl synchronizován s 20 existujícími účinkujícími a uvádí 18 zatím neidentifikovaných jmen z historického odhadu 38. Čítače beze změny: 258 kapel, 37 míst, 45 akcí, 2 turné. Produkční import neproveden.
- Další krok: najít obsah původního reportu nebo archivní festivalový program; poté pokračovat neúplnými ročníky 2002 a 2004.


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


## Punk Island 2003 – prostorový popis areálu z reportu Pap Dávida (2. 12. 2026)

- Úplný report z 18.–19. 7. 2003 popisuje areál na okraji Dobrohoště za hrází, v záplavovém území jednoho z dunajských ramen. Přístup vedl částečně asfaltovou a částečně nezpevněnou cestou. U fotbalového hřiště stálo pódium; podél cesty byly vstupní kontrola, parkoviště, sociální zázemí, stánky a občerstvení; stanová plocha ležela za hřištěm.
- Tento historický popis byl doplněn do existujícího venue 00037 a eventu 00044. Přesná adresa ani GPS z reportu nevyplývají, proto zůstávají nevyplněné. První kapela v pátek začala kolem poledne, ale její název reportér neznal; line-up zůstává 24/38.


## Punk Island II. 2003 – line-up doplněný podle komunitně sdíleného plakátu (2. 12. 2026)

- OCR přepis dochovaného plakátu z komunitní skupiny Databáza slovenského punku rozšířil event `00044` z 24 na 31 propojených kapel.
- Připojeny existující profily B.S.C. `00147`, Punkreas `00121`, Tri groše `00139` a S.P.S. `00024`; založeny profily Naša Vec `00260`, Happy Cocks `00261` a Druhá L!ga `00262` (alias Dedo Jozef podle Databázy slovenského punku).
- Nejednoznačné OCR zápisy zůstávají nevyřešenými kandidáty; nebyly automaticky slučovány s podobně pojmenovanými kapelami. Facebookový příspěvek nebylo možné přímo načíst, proto se zdrojová poznámka výslovně odkazuje na uživatelem dodaný přepis.
- Sedm z historického odhadu 38 účinkujících zůstává neidentifikovaných. Nově přidaným kapelám nebyl přiřazen den, protože jej přepis plakátu neuvádí.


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


## Punk Island vol. 1 (2002) – úplný plakátový program (2. 12. 2026)

Uživatel doplnil přepis plakátu s 28 položkami, 14 v pátek 19. 7. a 14 v sobotu 20. 7. Event `00045` byl aktualizován včetně denních polí a vstupného 250 SKK/den nebo 400 SKK/oba dny; pivo stálo 15 SKK. Dobový report Új Szó uvádí 27 kapel, takže rozdíl 27 versus 28 je zachován. Připojeno všech 28 účinkujících: sedm nových profilů `00269`–`00275` (Pandana, Bez Identity, Disident, Plus Mínus, Wärters Schlechte, Toy Pištoľs, VERDIKT-P) a 21 již existujících profilů. Prosectura je zařazena podle plakátového přepisu. Zdrojový profil `source_punk_island_2002.json` obsahuje samostatný záznam uživatelského přepisu a vazby na event i všechna jména. Čítače: 275 kapel, 37 míst, 45 akcí, 2 turné. Produkční import neproveden. Další krok: zpracovat kompletní program Pohody 2002 a založit její samostatné historické venue.


## Deduplikace Mladé rozlety (2. 12. 2026)

Profily `00056` a `00233` byly potvrzeny jako duplicitní záznamy jedné bratislavské kapely. Zachován kanonický profil `00056`, do něj sloučeny zdroje, první koncert a diskografické položky z profilu `00233`; event Punk Island vol. 3 (`00043`) byl přepojen na `00056`, duplicitní soubor i indexová položka `00233` odstraněny. Čítač zůstává monotónní `275`.


## Bažant Pohoda 2002 – dokončení více-scénového programu (2. 12. 2026)

Založen event `00046` **Bažant Pohoda 2002** a historické venue `00038` **Areál Pod Sokolicami + Výstavisko TMM**. Kompletní oficiální hudební program má 122 účinkujících na šesti scénách: Main 17, Blaupunkt 27, Durex 19, Kofola 23, Smint 18 a Kenvelo 18. Denní rozdělení ani časy nejsou v oficiálním archivu uvedeny, proto zůstávají nevyplněné. „ČS.S.R. párty“ je kontext programu, nikoli samostatná kapela; evidováni jsou Vrťo&Ivo. Vytvořeno 119 nových profilů (`00276`–`00394`), znovu použity existující Polemic `00132`, Slobodná Európa `00051` a Zóna A `00185`. Historický areál je oddělen od letiště používaného od roku 2004. Source profil `source_pohoda_2002.json` obsahuje 25 záznamů a 124 oficiálních vazeb (122 účinkujících + event + venue). Čítače: 394 kapel, 38 míst, 46 akcí, 2 turné. Produkční import neproveden. Další krok: pokračovat koncertními archivy Zóny A a Slobodné Európy do hloubky 3.


## Zóna A + Slobodná Európa – koncert v Plzni (26. 11. 2004)

Oficiální archiv Zóny A uvádí koncert 26. 11. 2004 v Divadle Pod lampou v Plzni se Slobodnou Európou a Bradavicemi. Vytvořen event `00047`, využito existující venue `00013`; nový profil Bradavice `00395` (Plzeň, punk, počátky doložené od roku 1978). Aktualizovány profily Zóny A, Slobodné Európy a Divadla Pod lampou, vytvořen source profil `source_zonaa_slobodna-europa_2004.json`. Jde o jednu z deseti společných zastávek, které historie Zóny A uvádí pro říjen–listopad 2004; zbývá dalších devět. Bez doloženého názvu turné se turné entita nevytváří. Čítače: 395 kapel, 38 míst, 47 akcí, 2 turné. Produkční import neproveden.


## Zóna A + Slobodná Európa – společné koncerty 2004 a větev Princovia

Zpracováno všech deset společných koncertů Zóny A a Slobodné Európy z října–listopadu 2004 (`00047`–`00056`), včetně osmi nových historických venue `00039`–`00046`; Šaľa zůstává bez konkrétního místa. Založeny profily R.A.F. `00396`, KSS `00397`, V.P.N. `00398` a Šibenica `00399`. Samostatný název turné není doložen.

Dále založen event `00057` – oslava 20. výročí Zóny A v Babylonu Bratislava s účastí Slobodné Európy, Extipu, Brickfield a Princovia; nové venue Babylon `00047` a profily Brickfield `00400`, Princovia `00401`. Větev Princovia pokračuje eventem `00058` – první koncert nové sestavy 19. 2. 2004 v pražském Vagonu (venue `00048`) a dvěma koncerty Princovia + Davová Psychóza 4.–5. 3. 2004 (`00059`–`00060`) v návaznosti na Punkgen report. U čtvrtečního koncertu je město a venue záměrně ponecháno null kvůli rozporu nadpisu a těla reportu; páteční opakování je jednoznačně ve Svidníku, Holíčstvo (venue `00049`). Čítače: 401 kapel, 49 míst, 60 akcí, 2 turné. Produkční import neproveden.


## Větev HNF – zahájení (2. 12. 2026)

Kořen: Hrdinové nové fronty (HNF), seed profil `00402`. Ověřená identita: Jihlava, vznik 1985, původní trio Petr „Biafra“ Štěpán, Pavel „Naci“ Štěpán a Leoš „Kosťa“ Kostelecký; hlavní období 1985–1988. Předpremiérové vystoupení pod názvem Vylízaný palice (září 1985) není zaměněno za první koncerty pod názvem HNF (listopad 1985).

První koncertní uzel tvoří Rockfest 1987 v Paláci kultury v Praze. Archivní galerie Punk.cz zachycuje HNF a současně popisuje fotografie F.P.B., Majklova strýčka, Modrých Tanků, Radegastu a Zóny A. Jde o potvrzené účastníky fotografického archivu, nikoli o úplný program; přesný den vystoupení HNF zatím není znám. Živý záznam vyšel jako `Punk a pogo. Live in Rockfest 87` (PHR Records, LP 2023).

Navazující cesta vede přes společného účinkujícího F.P.B. k akci Punkový parník 6. 7. 1985 v Praze. Paměť národa uvádí F.P.B., Plexis a Už jsme doma, dále Jogurt BB; Hluchý telefon byl na pozvánce, ale kvůli zásahu StB nedorazil. HNF na parníku nevystupovali. Graf: `HNF → Rockfest 1987 → F.P.B. → Punkový parník 1985` (max. 3 hrany).

Založeny jsou profily HNF `00402` a F.P.B. `00403` včetně samostatných zdrojových profilů. Eventy Rockfest 1987 a Punkový parník budou založeny po ověření úplného dochovaného programu, přesnější identifikaci míst a kontrole duplicit. Neznámé datum Rockfestu zůstává neznámé; produkční import neproveden.


Doplňující fronta koncertních uzlů HNF: `Zborná 1985` (víceskupinový záznam), Rockfest 1988 – „Tvrdé jádro“ dne 1. 4. 1988 v Malém sále Paláce kultury, Rocková bilance 88 v Lucerně (prosinec 1988), poslední koncert v ostravském klubu Žalák (bez přesného dne) a `Live Brno-Musilka` (1988). Záznam `Reálný punk kontra reálný hnůj – Live in Pakul '87` zůstává samostatnou nevyřešenou položkou; neslučovat jej automaticky s Rockfestem 1987. Tyto uzly čekají na eventové profily a kontrolu duplicit.


## HNF – aktualizace katalogové sítě (2. 12. 2026)

Byly založeny eventy `00061`–`00067`: první koncert HNF ve Zborné 2. 11. 1985; Punkový parník 6. 7. 1985; Rockfest 87 (24.–26. 4. 1987); Rockfest 88 – Tvrdé jádro (1. 4. 1988); Rocková bilance 88 (4. 12. 1988); poslední koncert HNF v Žaláku (11. 12. 1988); a koncertní záznam Live Brno-Musilka (1988, přesný den neznámý). U Punkového parníku a Zborné zůstává venue null, protože přesné fyzické místo nelze potvrdit. Rockfest 87 má pouze částečný fotograficky doložený line-up; Rockfest 88 je zapsán jako konkrétní program scény Tvrdé jádro, nikoli celý třídenní festival.

Nové profily kapel `00404`–`00411`: Radegast, Majklův strýček, Visací zámek, Už jsme doma, Plexis, Jogurt BB, Masomlejn a Buřinky II. Nová místa `00050`–`00053`: Palác kultury, Lucerna – Velký sál, Klub Žalák (vedlejší sál hostince) a Palác kultury – Malý sál. Source profily `source_hnf_concert_events.json` a `source_hnf_related_band_profiles.json` evidují konkrétní důkazní vazby. `Reálný punk kontra reálný hnůj – Live in Pakul '87` zůstává samostatným nevyřešeným záznamem a neslučuje se automaticky s Rockfestem 87.

Aktuální počty indexovaných záznamů: 420 kapel (poslední ID 00422), 57 míst (poslední ID 00057), 78 akcí (poslední ID 00078), 2 turné. Produkční import neproveden.


## HNF – třetí hrana přes Masomlejn a Buřinky (2. 12. 2026)

Masomlejn 00410 byl rozšířen podle profilu ČT BIGBÍT o vznik v Havířově v roce 1986, členy, styl, diskografii a koncertní vazby. Eventy: 00068 video koncertu v Brankách u Valmezu (1986, bez přesného dne), 00069 Mixuláš 86 v S-klubu Olomouc (konec 1986, bez přesného dne) a 00070 Live 89 (25. 4. 1989, místo neznámé). ČT označuje Mixuláš za koncertní premiéru, ale současně uvádí video z „1. koncertu“ v Brankách; oba záznamy jsou ponechány oddělené bez domýšlení pořadí.

Buřinky II 00411 byly identifikovány jako ostravská kapela vzniklá koncem roku 1987 pod názvem Knedlík vzor 58. Před premiérou v Žaláku 11. 12. 1988 se přejmenovala na Buřinky II; druhý koncert proběhl na jaře 1989 v Dolní Lhotě (00071, přesné datum a venue neznámé). Historický název Buřinky III má samostatný profil 00412 se sdíleným identity_id=00411, protože kapela pod tímto názvem vystupovala přibližně v letech 2006–2025. Nové venue 00054 je S-klub Olomouc; adresa je současná, historická adresa z roku 1986 nebyla samostatně ověřena.

Třetí hrana je doložena cestami HNF → Žalák 1988 → Masomlejn → Live 89 a HNF → Žalák 1988 → Buřinky II → Dolní Lhota 1989. Čítače: 410 kapel, 54 míst, 71 akcí, 2 turné. Produkční import neproveden.


## HNF – další třetí hrany (2. 12. 2026)

Přes Rockfest 88 – Tvrdé jádro byly rozšířeny vazby na Radegast, Visací zámek, Už jsme doma a Majklův strýček. Nové eventy: `00072` krajské kolo Rockfestu v Ostravě (Radegast, prosinec 1987; přesný den a venue neznámé); `00073` první ostravský koncert Visacího zámku v Žaláku před Mikulášem 1988; `00074` Koncert straněných skupin v Teplicích po Punkovém parníku 1985 (Už jsme doma je doloženo jako pořadatel, nikoli jako účinkující); `00075` Michael's Uncle – Live Brno 1988 v klubu Rubín (březen 1988, vydání LP 24. 4. 2022); `00076` Majklův strýček v klubu U Zlatého melouna 26. 3. 1988; `00077` Michael's Uncle na letní scéně PKOJF 24. 6. 1988; `00078` plánovaný koncert ve smíchovském Futuru 23. 11. 1988, jehož uskutečnění není ověřeno.

Nová místa `00055`–`00057`: Rubín Brno, Zlatý meloun – klub (Michalská) a letní scéna PKOJF. U Rubínu a PKOJF není doložena přesná adresa; u Zlatého melouna je známa pouze Michalská ulice. Počty indexovaných záznamů: 419 kapel (poslední ID 00421), 57 míst (poslední ID 00057), 78 akcí (poslední ID 00078), 2 turné. Produkční import neproveden.


## Rockfest 87 – laureáti a Rockfest 88 – festivalový celek (2. 12. 2026)

Event `00063` Rockfest 87 byl rozšířen o laureáty z televizní reportáže ČT24 z 26. 4. 1987: Buty `00338`, Z kopce `00413`, Laura a její tygři `00414`, Titanic `00415`, Betula Pendula `00416`, Hudba Praha `00417` a Precedens `00418`. Přesný den a čas jejich setů nejsou doloženy; fotografický archiv dále potvrzuje HNF, F.P.B., Majklův strýček, Modré Tanky, Radegast a Zónu A.

Nové profily: Z kopce `00413`, Laura a její tygři `00414`, Titanic `00415`, Betula Pendula `00416`, Hudba Praha `00417`, Precedens `00418`, Tři sestry `00419`, Jasná Páka `00420` a Minimální orchestr `00421`. Hudba Praha a Jasná Páka sdílejí identity_id `00417`, protože jde o dvě veřejné názvové etapy navazující skupiny. Minimální orchestr je třetí hranou přes Betula Pendula; další koncertní větvení za tento limit se neprovádí.

Event `00064` byl upraven z pouhého programu Tvrdé jádro na festivalový celek Rockfest 88 (1.–3. 4. 1988, Palác kultury a Lucerna). V poli `stage_programs` zůstává samostatně zachován program Tvrdé jádro v Malém sále Paláce kultury dne 1. 4. od 17:00. Tři sestry a Masomlejn jsou potvrzeni jako účastníci festivalu, jejich konkrétní scéna není známa. F.P.B., Majklův strýček a Už jsme doma zůstávají pouze listed_as_planned, dokud nebude nalezen doklad odehrání.

Počty indexovaných záznamů: 420 kapel, 57 míst, 78 akcí, 2 turné. Čítače posledních ID: band `00421`, venue `00057`, event `00078`. Produkční import neproveden.


Třetí hrana přes záznam: Z kopce `00413` → split album *Ještě pořád tady je naděje II* (1992) → Ošklid `00422`. Ošklid je zatím doložen pouze jako spoluinterpret alba; jeho město, období činnosti a další samostatná tvorba zůstávají otevřené.


### Aktuální stav po větvi HNF

420 indexovaných kapel (poslední ID `00422`), 60 míst (poslední ID `00060`), 86 akcí (poslední ID `00086`) a 2 turné. Všechny nové a doplněné záznamy zůstávají pending. Produkční import neproveden.


## První koncerty laureátů Rockfestu 87 – třetí hrana (2. 12. 2026)

- Laura a její tygři `00414`: první koncert 15. 1. 1986 v Mostě (`00079`). Konkrétní venue není potvrzena; Neprakta klub je doložen jako místo založení kapely, nikoli automaticky jako místo prvního koncertu.
- Hudba Praha `00417`: první vystoupení v Junior klubu Na Chmelnici v květnu 1984 (`00080`). Založeno historické místo `00058`, adresa Koněvova 219, Praha 3, doložená oficiálním archivem Paláce Akropolis.
- Precedens `00418`: první koncert v dubnu 1982 (`00081`); město ani venue nejsou doloženy.
- Založeno místo `00059` Neprakta klub (historický), Most; přesná historická adresa není ověřena. Současný profil klubu na Zdeňka Fibicha 2832/46 není automaticky připsán historickému místu z roku 1985.

Aktuální počty indexovaných záznamů: 420 kapel (poslední ID 00422), 59 míst (poslední ID 00059), 81 akcí (poslední ID 00081), 2 turné. Produkční import neproveden.


Precedens `00418` má vedle prvního koncertu v dubnu 1982 také doložený brněnský koncert v prosinci 1982 (`00082`). Z něj se zachovaly nejstarší písně, které byly součástí kompletního CD vydání Co nám zbejvá z roku 2013.


## Tři sestry – první oficiální koncert a předchozí projekty (2. 12. 2026)

Tři sestry `00419` odehrály první oficiální koncert na jaře 1986 v Klubu 001 na Strahově (`00083`). Soukromé vystoupení Hollywood I v létě 1985 není vedeno jako veřejný koncert. Založena historická venue Klub 001 Strahov `00060`, adresa Vaníčkova 7, blok 01; jde o jinou lokalitu než Klub 007. Na třetí hraně jsou doplněny předchozí projekty Spálená Tlumivka `00423` a Traktor `00424`; jejich samostatné koncerty zůstávají otevřené.

Aktuální počty indexovaných záznamů: 422 kapel (poslední ID 00424), 60 míst (poslední ID 00060), 83 akcí (poslední ID 00083), 2 turné. Produkční import neproveden.


Radegast `00404` má doplněny tři koncerty z roku 1985: Valašské Meziříčí (`00084`), Havířov (`00085`) a Stará Lysá (`00086`). ČT BIGBÍT potvrzuje města, přesné dny a venue neuvádí.

Aktuální počty indexovaných záznamů: 422 kapel (poslední ID 00424), 60 míst (poslední ID 00060), 86 akcí (poslední ID 00086), 2 turné. Produkční import neproveden.


## P.V.A. – první koncertní vazby 2026 (2. 12. 2026)

- P.V.A. `00061` → PUNKOVÝ ŽNĚ vol.3, 9. 5. 2026, Žerovice (`00087`) → osm dalších hudebních účinkujících `00425`–`00432`.
- P.V.A. `00061` → Něcobraní 2026, 20. 6. 2026, Hostinec Pod Kopcem, Plzeň-Božkov (`00088`) → pět dalších hudebních účinkujících `00433`–`00437`.
- Nová místa: Letní parket Žerovice `00061`; Hostinec Pod Kopcem `00062`.
- Profil P.V.A. doplněn o sestavu Majkl, Kochy, Přemek a vydání 2016, 2020 a 2021 podle Bandzone.
- Další krok: zpracovat zbytek koncertního archivu Plzeňské hudby (2010–2026), deduplikovat festivaly a koncerty a dohledat celé line-upy a venues.


### Třetí hrana – Drtimosaz

P.V.A. `00061` → PUNKOVÝ ŽNĚ vol.3 `00087` → Drtimosaz `00427` → Festival na ulici 2026 – Drtimosaz `00089`, 16. 8. 2026, 19:00–20:00, Náplavka U Ježíška `00063`, Plzeň. Profil Drtimosaz doplněn o historii a diskografii 2004–2024.


### P.V.A. – koncertní archiv 2025

Doplněno sedm koncertů z archivu Plzeňské hudby (eventy `00090`–`00096`) s doloženými line-upy a začátky; založeno 12 profilů účinkujících `00438`–`00449` a 7 míst `00064`–`00070`. Další krok: detailní programy festivalů Raven Fest 2025, Měcholupské dunění 2025 a Setkání pod rokycanskou věží 2025.


### P.V.A. – koncerty a festivaly 2025

Z archivu Plzeňské hudby bylo doplněno sedm koncertů `00090`–`00096` a tři festivaly `00097`–`00099`: Raven Fest 2025 (P.V.A. 26. 7. v 15:30), Měcholupské dunění (16. 8.) a Setkání pod rokycanskou věží (P.V.A. 20. 9. v 19:10). Doplněno 22 profilů účinkujících `00438`–`00471` a místa `00064`–`00073`. Další krok: starší koncerty P.V.A. 2010–2024.


### P.V.A. – koncertní archiv 2010–2011

Zapsáno osm koncertů `00100`–`00107`, osm profilů účinkujících `00472`–`00479` a pět míst `00074`–`00078`. Adolpho `00462` doplněn o doložený původ a žánr. Žádnej strach je samostatný profil `00479`, odlišný od Žádnej stres `00028`. Další krok: koncerty 2012–2013.


### P.V.A. – koncertní archiv 2012–2013

Zapsáno pět koncertů `00108`–`00112`, pět profilů účinkujících `00480`–`00484` a historické místo Vinárna pod věží `00079`. Další krok: koncerty P.V.A. 2016–2024 a festivalový archiv 2010–2024.


### P.V.A. – koncertní archiv 2016–2017

Zapsáno pět koncertů `00113`–`00117`, sedm profilů účinkujících `00485`–`00491` a tři místa `00080`–`00082`. Rozšířeny profily Budulínek `00468` a Sisus Ralsis `00463`. Další krok: koncerty 2018–2024.


### P.V.A. – koncertní archiv 2018–2019

Zapsáno osm koncertů `00118`–`00125`, deset profilů účinkujících `00492`–`00501` a sedm míst `00083`–`00089`. Další krok: koncerty P.V.A. 2020–2024.


### P.V.A. – koncertní archiv 2020–2024 (2. 12. 2026)

Zpracována další část archivu Plzeňské hudby: 11 odehraných koncertů P.V.A. z let 2020–2024, eventy 00126–00136. Všechny mají zapsané datum, line-up, místo a začátek; tam, kde archiv údaj neuvádí, zůstává null. Propojena existující místa i profily kapel, nové profily vznikly jen pro dosud neevidované účinkující. Source profil source_pva_archive_concerts_2020_2024.json eviduje archivní URL a jednotlivé vazby na všech 11 akcí.

- 2020: 11. 1. Divadlo pod lampou (25 let P.V.A., 20:00); 14. 8. Depo 2015 (Důležitá in Formace + P.V.A., 19:00).
- 2021: 25. 6. Hostinec Pod Kopcem (P.V.A. + Taras Bullba, 19:30); 21. 8. U Pardála (Kullt Sklla, Nízká úroveň, P.V.A., Zputnik, 17:00); 27. 8. Zelenohorská pošta (Life Inside Out, P.V.A., Sex Deviants, 18:00); 15. 9. Truhlářská ulice (P.V.A. + Znouzectnost, 19:00).
- 2022: 26. 3. Mashtal pub (P.V.A., Prášek proti blbosti, Taktika kyselejch hroznů, 19:00); 22. 4. Divadlo pod lampou (Kohout plaší smrt, P.V.A., Sex Deviants, 19:00).
- 2023: 6. 1. Divadlo pod lampou (Flaška visočini, P.V.A., Rough Religion, 20:00); 29. 9. Divadlo pod lampou (Kohout plaší smrt, P.V.A., Sex Deviants, 19:00).
- 2024: 21. 6. Hostinec Pod Kopcem (Cheers!, P.V.A., Purple Mango, 20:00).

Ověřeno proti profilu P.V.A. v Plzeňské hudbě: https://www.plzenskahudba.cz/kapely.php?detail=962. Doplňková kontrola archivů účinkujících ukazuje další rozšiřitelné větve v hloubce 3: Důležitá in Formace (https://www.plzenskahudba.cz/kapely.php?detail=6265) a Nízká úroveň (https://www.plzenskahudba.cz/kapely.php?detail=4413). Zatím z těchto archivů nejsou do seed eventů přidávány další koncerty; je třeba projít konkrétní vazby a deduplikovat je proti existujícím eventům.

Aktuální čítače v _counters.json: 506 kapel, 92 míst, 136 akcí, 2 turné. Všechny záznamy zůstávají pending. Produkční import neproveden.

Další krok: projít koncertní archivy účinkujících z eventů 00126–00136 v limitu tří hran, přednostně Důležitá in Formace a Nízká úroveň; potom samostatně zpracovat festivalové záznamy P.V.A. z let 2010–2024 a ověřit, které festivaly už mají eventové profily.

### P.V.A. – třetí hrana přes Důležitou in Formaci (2. 12. 2026)

Z eventu 00127 (P.V.A. + Důležitá in Formace, Depo 2015, 14. 8. 2020) pokračuje třetí hrana přes archiv Důležité in Formace. Zapsán event 00137: 15. 2. 2020, Podbrdská hospoda, Těně, Do Konce?, Důležitá in Formace a Nízká úroveň, začátek 20:00. Line-up, datum, místo a čas jsou křížově potvrzeny archivem Do Konce?, archivem Důležité in Formace a archivem samotného místa.

Nový profil Do Konce? 00507 (Rokycany, punk rock) a místo Podbrdská hospoda 00093; přesná adresa zůstává neznámá. Důležitá in Formace 00498 a Nízká úroveň 00080 jsou znovu použity. Source profil source_pva_branch_dulezita-in-formace_2020.json obsahuje tři archivní důkazy a konkrétní vazby.

Indexované počty: 505 kapelních profilů, 93 míst, 126 akcí, 2 turné. Nejvyšší přidělená ID: band 00507, venue 00093, event 00137. Produkční import neproveden. Všechny nové záznamy zůstávají pending. Produkční import neproveden.

Další krok: pokračovat třetí hranou přes Nízkou úroveň 00080 z eventu 00129 (21. 8. 2021, U Pardála), prohledat její archivy koncertů 2020–2024 a deduplikovat proti existujícím eventům.
### P.V.A. – třetí hrana přes Nízkou úroveň (2. 12. 2026)

Z eventu 00129 (P.V.A., Nízká úroveň, Kullt Sklla a Zputnik; 21. 8. 2021, U Pardála) pokračuje třetí hrana přes profil Nízké úrovně. Zapsán event 00138: 28. 10. 2023, U Pardála, Rokycany; Důležitá in Formace, Nízká úroveň, Plesnivý fazole a Wosa; začátek 18:30, vstupné 150 Kč. Akci nezávisle potvrzují archivy Nízké úrovně, Důležité in Formace a U Pardála.

Všechny čtyři kapely i místo U Pardála 00073 již měly profily, proto nebyla založena žádná nová kapela ani venue. Source profil source_pva_branch_nizka-uroven_2023.json propojuje tři archivní důkazy. Event 00138 zůstává pending.

Indexované počty: 505 kapelních profilů, 93 míst, 127 akcí, 2 turné. Nejvyšší přidělená ID: band 00507, venue 00093, event 00138. Produkční import neproveden.

Další krok: pokračovat archivem Nízké úrovně v hloubce 3, zpracovat další doložené koncerty 2020–2024 a deduplikovat je proti existujícím eventům.

## P.V.A. → Nízká úroveň – koncertní archiv 2020, pokračování (2. 12. 2026)

V hloubce 3 byly z archivu Nízké úrovně zapsány čtyři další odehrané koncerty:
- Event 00139 – 20. 6. 2020, Myslivna, Hradec u Stoda, 19:00: Nízká úroveň, S.A.S., T.B.N. Potvrzeno archivy Nízké úrovně, S.A.S. a místa Myslivna.
- Event 00140 – 31. 7. 2020, Košutka, házenkářské hřiště, Plzeň, 19:00, vstup zdarma: Nízká úroveň. Potvrzeno archivem kapely a archivem místa.
- Event 00141 – 21. 8. 2020, Sportkemp, Kralovice, 20:00: Chuť, Nízká úroveň. Potvrzeno archivy obou kapel a místa.
- Event 00142 – 20. 9. 2020, Kavárna U Ježíška, Plzeň, 18:00, vstup zdarma: Nízká úroveň. Potvrzeno archivem kapely a archivem místa.

Nová místa: Myslivna 00094, Košutka – házenkářské hřiště 00095, Sportkemp 00096 a Kavárna U Ježíška 00097. Přesné adresy nebyly v použitých zdrojích doloženy a zůstávají null. Všechny kapely měly existující profily; doplněny jejich zdrojové vazby. Source profil: `jsons/source/source_pva_branch_nizka-uroven_2020.json`. Aktualizovány indexy eventů 2020 a míst, čítače a aktivní checkpoint. Indexované počty: 505 kapel, 97 míst, 131 akcí, 2 turné; poslední ID eventu 00142, venue 00097. Produkční import neproveden; záznamy pending.

Otevřené: archiv Nízké úrovně dále uvádí koncerty 7. 3., 3. 7., 24. 7. a 25. 7. 2020. Termín 14. 8. 2020 je nejednoznačný: archiv Nízké úrovně uvádí Easy Riders + Nízká úroveň v Hospůdce U Jána od 18:00, zatímco event 00127 eviduje P.V.A. + Důležitou in Formaci v Depu 2015 od 19:00. Zatím se nevytváří druhý event ani nemění event 00127; nejprve je nutné ověřit, zda šlo o dvě samostatná vystoupení.


## Buřinky II – koncertní větev 2025 (2. 12. 2026)

Výchozí kapela: Buřinky II `00411`. Při ověření oficiální historie byly nalezeny další koncertní body: Marcel Club (1998), Festival mrtvých kapel (4. 7. 2003, Děhylov), návrat názvu Buřinky II a koncert 25. 1. 2025 v Barráku. Z této dávky byly zatím do seed zapsány dva přesně datované koncerty z roku 2025:

- Event `00143` – 25. 1. 2025, 19:00, Barrák Music Club, Ostrava. Line-up: Buřinky II `00411`, IQ:60 `00508`, Marxova tchýně `00509`. Datum, čas, místo a program potvrzuje oficiální archiv Barráku; oficiální historie Buřinek II navíc potvrzuje návrat na scénu a stejný line-up. Archiv IQ:60 doplňuje vstupné 250 Kč.
- Event `00144` – 20. 12. 2025, 20:00, Barrák Music Club, Ostrava. Line-up: Buřinky II `00411`, Malignant Tumour `00510`. Program je doložen oficiálním archivem Barráku a oznámením na profilu Buřinek II. Samostatný doklad skutečného odehrání zatím nebyl nalezen; event je proto uložen s `event_status: unknown` a účastníci mají stav `announced`.

Při kontrole indexu byly zachovány již existující profily F.O.S.GEN. `00514` a Krang `00519`; nové profily proto dostaly ID `00520`–`00524`, aby nevznikly kolize.

Nové profily kapel:
- IQ:60 `00508` – punk/punk'n'roll, Havířov; doložen Bandzone profilem a koncertním archivem.
- Marxova tchýně `00509` – ostravský punk/psychopunk; historie ověřena rozhovorem s Ondřejem Trčálkem a Českým rozhlasem.
- Malignant Tumour `00510` – ostravská kapela vzniklá na podzim 1991; žánrový vývoj od noisecore/grindcore ke crust'n'rollu doložen oficiální biografií.

Nové místo: Barrák Music Club `00098`, Fügnerova 595/1, 702 00 Ostrava. Aktualizovány profily, typové indexy, čítače a source profil `source_burinky-ii_concert-branch_2025.json`. Profil Buřinky II byl současně opraven: odstraněna duplicitní věta o přejmenování, doplněna historie koncertů 1998 a 2003, oficiální web a demo Mrtvot (1990). Projektpunk eviduje další živé nahrávky, ale bez ověřeného nosiče nebyly vloženy do diskografie.

Hloubka: Buřinky II → koncert → další účinkující (maximálně 3 hrany). Další koncertní historie nově založených účinkujících se v této větvi nerozšiřuje.

Otevřené pokračování:
- Festival mrtvých kapel, 4. 7. 2003, Tenisák, Děhylov – ověřit fyzickou identitu místa, celý line-up (Marxova tchýně, Úspěch, Hazard, Vabank) a duplicity.
- Marcel Club / Hospoda Na hřišti, Ostrava-Třebovice – koncert Buřinek II v roce 1998; přesné datum a adresa nejsou doloženy.
- Dohledat konkrétní data a akce v klubech Rockhill, C5 a Žalák (Pogo), které oficiální historie zmiňuje bez dat.
- Ověřit, zda se koncert 20. 12. 2025 v Barráku skutečně uskutečnil.

Aktuální indexované počty po této dávce: 508 kapel, 98 míst, 133 akcí, 2 turné. Nejvyšší ID: band `00510`, venue `00098`, event `00144`. Produkční import neproveden.


## Buřinky II → Festival/Noc mrtvých kapel 2003 (2. 12. 2026)

Zpracována akce `00145` – 4. 7. 2003, Tenisák – areál TJ Sokol Děhylov, Děhylov. Oficiální historie Buřinek II používá název **Festival mrtvých kapel** a uvádí line-up Buřinky II `00411`, Marxova tchýně `00509`, Úspěch `00511`, Hazard `00512` a Vabank `00513`. Profil pořadatelské kapely Hazard používá název **Noc mrtvých kapel** a potvrzuje účast Buřinek II, Marxovy tchýně a Vabanku. Jde o jedinou akci, názvové varianty jsou zachovány v jednom eventu.

Archiv PUNKWORLD zveřejněný 8. 7. 2013 obsahuje samostatné živé záznamy Buřinek II, Marxovy tchýně, Úspěchu a Hazardu označené 4. 7. 2003 Děhylov. Tím je doloženo skutečné odehrání nejméně těchto čtyř kapel. Vabank je doložen dvěma retrospektivními profily, samostatný živý záznam v tomto archivu nalezen nebyl.

Nové profily:
- Úspěch `00511` – ostravská death folk punk rocková kapela s frontmanem Rosťou Petříkem; propojení Petříka s Buřinkami II potvrzuje rozhovor Ostravan.
- Hazard `00512` – rocková kapela z Hlučína, vznik 1988, ukončení činnosti 1998; profil kapely potvrzuje její pořadatelskou roli při Noci mrtvých kapel v roce 2003.
- Vabank `00513` – účastník akce doložený oběma kapelními profily. Přesná identita zůstává otevřená; profil je záměrně bez města a žánru, aby nedošlo ke sloučení s jinými kapelami stejného jména. Česká televize zmiňuje historický kytarový Vabank na severomoravské scéně 80. let, ale totožnost s účastníkem akce není prokázána.

Nové místo: Tenisák – areál TJ Sokol Děhylov `00099`, Ke Koupališti 161/14, 747 94 Děhylov. Oficiální web TJ Sokol potvrzuje tenisové kurty z roku 1985, budovu zázemí z roku 1989 a provoz hospůdky TENISÁK od roku 1995. Přesná část areálu využitá pro festival není doložena, proto se eviduje celý areál.

Source profil: `source_burinky-ii_festival-mrtvych-2003.json` (7 zdrojů). Aktualizovány profily, indexy kapel, míst a eventů a čítače. Hloubka větve: Buřinky II → event 00145 → další účinkující (3 hrany); dále se jejich historie v této větvi nerozvíjí. Produkční import neproveden.

Další krok: dohledat koncert Buřinek II v Marcel Clubu / Hospodě Na hřišti v Ostravě-Třebovicích z roku 1998. Následně prověřit koncertní body v klubech Rockhill, C5 a Žalák (Pogo), pro které oficiální historie zatím neuvádí přesná data.


## Buřinky II → Marcel Club / Hospoda Na hřišti 1998 (2. 12. 2026)

Zapsán event `00146` – koncert Buřinek II v Marcel Clubu, též Hospodě Na hřišti, Ostrava-Třebovice, rok 1998. Jediným přímým pramenem koncertu je oficiální historie Buřinek II. Přesné datum není uvedeno, proto `date`, `date_from` a `date_to` zůstávají null a rok je uložen v `description.period`.

Nové historické místo: Marcel Club / Hospoda Na hřišti `00100`. Současný web SK Slavie Třebovice potvrzuje Hospůdku Na hřišti v areálu klubu na Kochově 5539/6, ale není nezávisle doloženo, že jde o přesně stejné provozní prostory jako Marcel Club v roce 1998. Historická adresa proto zůstává null; současná adresa je uvedena pouze jako kandidát v poznámce a zdroji, nikoli jako ověřená adresa historického místa.

Source profil: `source_burinky-ii_marcel-club-1998.json` (2 zdroje). Aktualizován profil Buřinek II, index míst, nový index eventů 1998 a čítače. Event je doložený, ale s neznámým přesným datem. Produkční import neproveden.

Další krok: prověřit identitu a historické adresy klubů Rockhill a C5 a dohledat konkrétní akci „Pogo“ v Žaláku, které oficiální historie Buřinek II zmiňuje bez dat.


## Buřinky II → původní Rock Hill, C5 a Žalák/Pogo (2. 12. 2026)

Česká televize v historii Buřinek II potvrzuje vystupování v klubech Rockhill a C5 a návrat do Žaláku na akci „Pogo“, ale neuvádí konkrétní data. Původní Rock Hill se podařilo identifikovat: podle Encyklopedie Ostravy fungoval na Hulváckém kopci od 4. 10. 1991 do 8. 6. 1992. Městský obvod Mariánské Hory uvádí, že sídlil v historickém hostinci č. p. 211 na ulici 28. října; budova později vyhořela. Současný Rock Hill Music Club je obnovený podnik v jiné budově o několik metrů dál a nesmí se s původním místem sloučit.

Nové místo: Rock Hill (historický klub) `00101`. Přesná dnešní adresa a GPS zůstávají null; historické č. p. 211 je zaznamenáno pouze v popisu. Přestože Buřinky II v původním Rockhillu hrály, přesné datum ani počet koncertů nejsou doloženy, proto nebyl vytvořen konkrétní event.

C5 se nepodařilo jednoznačně identifikovat a „Pogo“ zůstává názvem akce v Žaláku, nikoli novým místem. Bez data nevzniká další event. Source profil: `source_burinky-ii_rockhill-c5-pogo.json` (4 zdroje). Aktualizován profil Buřinek II, index míst a čítač. Produkční import neproveden.

Další krok: dohledat identitu C5 a případné plakáty či vzpomínky na akci Pogo v Žaláku; ověřit, zda existují datované koncerty Buřinek II v původním Rockhillu v období 1991–1992.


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


## Staré pušky – koncertní historie 2025: Barrák Music Club (2. 12. 2026)

- 15. 2. 2025, 19:00 – Staré pušky, Krang a Dafy and the Rafters, Barrák Music Club, Ostrava (`00152`).
- Oficiální archiv klubu uvádí kompletní line-up a začátek 19:00. Použita existující venue `00098`.
- Nový profil Krang `00519` doplněn z profilu SoundCzech a Mighty Sounds, včetně původu z Valašska, sestavy a čtyř alb.
- Hloubka 3: Staré pušky → event `00152` → Krang / Dafy and the Rafters.
- Produkční import neproveden. Další krok: projít ověřitelné zastávky STARÝ NEŽ tour 2025 a festival Staré pušky 2025.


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


## F.O.S.GEN. – koncertní průchod 2025–2026 (2. 12. 2026)

- Tvrdá časová hranice pro profil současné pražské kapely `00514`: vznik na přelomu 2022/2023; žádný koncert před tímto obdobím se k ní nesmí přiřadit.
- Historické identity jsou oddělené: SOS Fosgen / Der Sos Fosgen z Otwocku (Polsko, 1984), neidentifikovaný pražský jmenovec zmíněný v dobovém tisku roku 1987 a současná kapela 00514. Bez důkazu kontinuity žádné slučování.
- Nově dohledané koncertní kandidáty: 7. 11. 2025 Žlutý pes Pardubice; 15. 11. 2025 Hospoda Brouk Praha; 21. 2. 2026 Bajkazyl Hradec Králové; 23. 5. 2026 JelenFest Mimoň; 5. 6. 2026 Narozeninoví Marvini Motol; 14.–15. 8. 2026 Vzdor Fest XII Hostašovice; 6. 11. 2026 Last Fuck Off System Generator Party Ostrava.
- U kandidátů zatím převládají programové listingy a oznámení; skutečné odehrání setu F.O.S.GEN. není samostatně potvrzeno post-event reportem. Zatím proto nebyly vytvořeny eventy ani venue; kandidáti jsou podrobně uloženi v `jsons/source/_research-progress.md`.
- Punkgen archiv 2024 byl prohledán, F.O.S.GEN. se v dostupném obsahu nevyskytuje. To nevylučuje koncerty mimo tento archiv.
- Další krok: najít post-event potvrzení u kandidátů, první koncert 2023, další koncerty 2024 a úplné podklady k The Punkavec č. 2 a č. 10.
- Hloubka větve: 2 hrany. Produkční import neproveden.


### Zápis pozvaných koncertů F.O.S.GEN. (2. 12. 2026)

Na základě pravidla potvrzeného uživatelem se akce ukládají už na základě pozvání / zveřejněného programu. Není nutné čekat na potvrzení, že kapela skutečně nastoupila. Eventy 00163–00169 jsou proto založené a F.O.S.GEN. je v jejich vazbě veden jako `announced`; nikoli jako `confirmed_performed`. Pokud se později ověří, že kapela nenastoupila, doplní se to do popisu konkrétního eventu. Záznamy míst 00111–00117 jsou také vytvořené. Podrobné zdroje a popisy jsou v `jsons/source/_research-progress.md` a v jednotlivých eventech.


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

Aktuální indexované počty: 527 kapel, 118 míst, 164 akcí a 2 turné. Čítače: band 00533, venue 00118, event 00170, tour 00002. Produkční import neproveden.


### Punk Night v Cross Clubu (2. 12. 2026)

- Event 00172, 7. 5. 2026, Punk Night 18:00 & DNB DBear Night, Cross Club, Praha; začátek 18:00, konec programu 05:00.
- Venue Cross Club 00120, Plynární 1096/23, Praha 7.
- Oficiální program uvádí Scheiss Böhmen 00536, Sharp 00537 (neidentifikovaný), Haters 00538, 111. Pivní Peruť 00078, Cripplekorps 00539, Fosgen 00514 a DJ Hrubián. DJ není veden jako kapela.
- Účast F.O.S.GEN. je announced; odehrání setu nebylo potvrzeno post-event zdrojem.
- Hloubka větve 3 hrany; produkční import neproveden.

### Navazující větev Haters (2. 12. 2026)

- Haters `00538` nalezené v line-upu Cross Clubu je novým CZ/SK punkovým kořenem pro navazující výzkum.
- Event `00173`: Nesvatý Valentýn v Bajkazylu, 14. 2. 2026, byl výslovně zrušen; zachován jako cancelled event s Haters, Crushing Caspars `00540` a Johnny Stalk `00541` v oznámeném programu.
- Bajkazyl je existující venue `00113`; neduplikováno.
- Další kandidátní koncerty Haters z 14. 3., 25. 4. a 20. 11. 2026 jsou zaznamenány v hlavním research progressu a čekají na kompletní zpracování lineupů a míst.
- Hloubka výzkumu zůstává maximálně 3 hrany. Produkční import neproveden.

### Haters – další koncertní vazby (2. 12. 2026)

- Event `00174`: Punk & hardcore v klubu Ve Zdi, Zábřeh, 14. 3. 2026; Haters, Ztracená generace, Punkce, Existence nové doby. Venue `00121`.
- Event `00175`: Klobouk GRIND/PUNK Birthday Party, Klub Rockle, České Budějovice, 25. 4. 2026; Haters, Alien fucker, Carnal Diafragma, Legalizace music, Flaška visočini. Venue `00122`.
- Event `00176`: 20 let v Kriminále…, Na Střelnici, Uničov, 20. 11. 2026; Haters, Kriminalität, Šrouby, Ravage of Age. Venue `00123`.
- Nové profily účinkujících `00542–00549`; neověřené údaje zůstávají null/unclassified.
- Eventy 00174 a 00176 zůstávají announced bez potvrzení konání; 00175 je occurred podle výslovného údaje Kdykde. Vazby účinkujících zůstávají announced do post-event ověření.
- Indexy a čítače ověřeny bez duplicit; produkční import neproveden.

### The Punkavec – digitální výtisk s profilem Pudinka (2. 12. 2026)

- Nalezen digitální výtisk The Punkavec: https://cdnc.heyzine.com/files/uploaded/v3/6fa1c1dc27004943feece0f7bd059d29ddb241f4.pdf.
- Strana 22 uvádí Pudinka jako zpěváka F.O.S.GEN. a popisuje jeho a Blindinu dobrovolnickou práci na ochraně mořských želv, mangrovů a korálových útesů v Indonésii. Strana 39 uvádí redakční kredit The Punkavec.
- Číslo vydání není v dostupném textovém výstupu jednoznačně určeno; nepřiřazovat automaticky k číslu 10 bez ověření obálky/tiráže. Veřejná kopie čísla 2 a sekce Mládí vřed zatím nenalezena.

### Vzdor Fest XII – doplnění kompletního line-upu (2. 12. 2026)

- Event `00168` nyní obsahuje všech 19 kapel včetně rozdělení podle dnů: pátek 8 účinkujících, sobota 11 účinkujících včetně F.O.S.GEN.
- Nové profily `00562–00578`; existující Rozruch `00069` a Fosgen `00514` propojeny bez duplikace.
- Všechny účasti jsou `announced`; Fobiazine a další programové listingy potvrzují program, nikoli odehrání každého setu.
- Hloubka větve 3 hrany. Produkční import neproveden.

### Post-event potvrzení Vzdor Fest XII a další propojení (2. 12. 2026)

- Event `00168` je potvrzen jako uskutečněný. Oficiální web See You In Hell 31. 8. 2026 děkuje pořadateli a publiku; jejich set `00564` je `confirmed_performed`.
- F.O.S.GEN. `00514` zůstává `announced`; individuální potvrzení jeho vystoupení nebylo nalezeno.
- Starší Fobiazine info uvádí navíc Mental Tension `00579` a The Bastard `00580`, novější denní rozpis je vynechává. Obě vazby zachovány jako dříve oznámené bez dne.
- Event `00163` propojen s Davovou psychózou `00250`; starší duplicitní profil `00063` zůstává nesloučen.
- Aktuální stav podle checkpointu: 574 kapel, 123 míst, 176 akcí, 2 turné. Hloubka 3 hrany; produkční import neproveden.

### SOS Fosgen / Der Sos Fosgen – samostatná historická identita (2. 12. 2026)

- Založen profil polské kapely SOS Fosgen z Otwocku: band `00581`, vznik 1984, alias Der Sos Fosgen.
- Vznik a vazbu na Otwock potvrzuje PMDK Otwock; archiv nahrávek eviduje demo z roku 1986 určené pro Jarocin. Dobová reportáž Mašurkovské podzemné 1/87 uvádí Der Sos Fosgen a jeho pražského jmenovce.
- Identita `00581` je zcela oddělena od současné pražské F.O.S.GEN. `00514`; pražský jmenovec z roku 1987 zůstává neidentifikovaný. Žádné sloučení ani koncertní vazby nebyly vytvořeny.
- Profil slouží k rozlišení jmen. Polská koncertní historie se dále nerozšiřuje, protože leží mimo základní rozsah CZ/SK výzkumu. Produkční import neproveden.


### Pražský jmenovec Fosgen – rešerše dobového dokladu (2. 12. 2026)

- Mašurkovské podzemné 1/87 (reportáž z Jarocinu 5. 8. 1987) zmiňuje polský DER SOS FOSGEN a dodává „ani nevím jak se líbila pražskému jmenovci“. Zmínka dokládá pražského jmenovce, ale neurčuje, zda šlo o kapelu nebo osobu, a neuvádí žádné další identifikátory.
- Nebyl nalezen druhý nezávislý dobový zdroj pro pražský Fosgen. Samostatná vzpomínka na Jindřicha Svobodu přezdívaného Fosgen v historii Našrotu není dostatečná k identifikaci s pražským jmenovcem.
- Nevytvářen profil ani koncertní záznam. Záměrně se nepřiřazuje k polskému SOS Fosgen `00581` ani současné pražské F.O.S.GEN. `00514`.


### Pražský jmenovec Fosgen – rozšíření rešerše fanzinových archivů (2. 12. 2026)

- Katalog Scriptum potvrzuje, že Mašurkovské podzemné vycházelo v letech 1987–1989 a obsahovalo koncertní/festivalové reportáže, recenze a zprávy o kapelách. Veřejný archiv Guerilla uvádí obsahy MP 2–5; v jejich zveřejněných obsahových soupisech se Fosgen neobjevuje. Nejde ale o úplnou textovou kontrolu všech stran, takže to není důkaz nepřítomnosti jména v samotných číslech.
- Oslí uši byl samostatný punkový fanzin z Lipníku nad Bečvou (1989–1990, tři čísla); Scriptum zatím zpřístupňuje jen retrospektivu, ne kompletní čísla. Stránka Šotu nepřinesla konkrétní stopu k Fosgenu.
- Přehledy ČT Bigbít a Český punk 2. poloviny 80. let uvádějí řadu dobových kapel, ale Fosgen mezi vyjmenovanými jmény není; jde o výběrové přehledy, nikoli úplné seznamy.
- Rozlišeny další homonymní výskyty mimo hledanou pražskou identitu: jednočlenný industrial/mechanicore projekt Fosgen z Gliwic (od 1988) a polský hc/punk fanzin FOSGEN z Konina (1989). Nezakládat do CZ/SK seed větve a nespojovat s pražským jmenovcem.
- Pražský jmenovec zůstává neidentifikovaný; profil ani koncertní vazba nevznikly. SOS Fosgen 00581 a současný F.O.S.GEN. 00514 zůstávají oddělené.
- Další krok: získat úplné skeny MP 2–5 a čísla Oslích uší, poté prověřit dobové pražské koncertní letáky 1986–1989. Produkční import neproveden.


### Pražský jmenovec Fosgen – další kontrola archivu MP (2. 12. 2026)

- Veřejný archiv Mašurkovského podzemného na Guerilla.cz obsahuje navigaci pro čísla MP 0–25. Zkontrolovány dostupné obsahové stránky MP 7–12: obsahují hudební/festivalové reportáže z let 1989–1991, ale ve zveřejněných seznamech není Fosgen uveden. Jde pouze o kontrolu obsahů, nikoli kompletních skenů.
- Stránky MP 6 a MP 13–15 nebyly přes webový nástroj dostupné; čísla 16–25 zůstávají k prověření. Kontakt redakce uvedený v archivu: masurky@seznam.cz. Zdroj: https://www.guerilla.cz/masurky/archiv-news.htm.
- Historie Našrotu identifikuje Fosgen jako Jindřicha Svobodu, který je uveden mezi účastníky undergroundové „50 Party“ v Chrudimi roku 2013 a který od cca 1984 navštěvoval havlíčkobrodské undergroundové koncerty. Je to doložená osoba s přezdívkou Fosgen, nikoli však doložený pražský jmenovec z MP 1/87. Neztotožňovat je.
- Pražský jmenovec zůstává neidentifikovaný. Bez profilu, eventu a venue; SOS Fosgen 00581 a současný F.O.S.GEN. 00514 zůstávají oddělené. Další krok: získat úplné skeny MP 1–6 a 13–25 a dobové pražské koncertní letáky. Produkční import neproveden.


### Mašurkovské podzemné – kontrola obsahů MP 16–25 (2. 12. 2026)

- Z dostupných obsahových stránek zkontrolována čísla MP 16, 19, 21, 22, 23, 24 a 25. Obsahy uvádějí mimo jiné pražské kapely Terra Ignota a Pod Černý vrch, Bratry Karamazovy, punkové a undergroundové materiály, ale jméno Fosgen v seznamech není. Jde pouze o obsahové soupisy, nikoli kompletní textovou kontrolu čísel.
- MP 17, 18 a 20 nebyly dostupné; stejně tak MP 6 a MP 13–15. Plné skeny všech čísel zůstávají k získání.
- Dostupné obsahy MP 2–5, 7–12, 16, 19 a 21–25 zatím neuvádějí pražský Fosgen. Identita jmenovce z MP 1/87 zůstává nevyřešená; žádný profil ani koncertní záznam nevznikl. Produkční import neproveden.


### Pražský jmenovec Fosgen – punkové samizdaty a pražské archivní fondy (2. 12. 2026)

- **Attack:** pražský punkový fanzin 1988–1989, dvě čísla, s koncertními zprávami a profily skupin. Scriptum uvádí OCR obou čísel; kopie od vydavatele Václava Žufana jsou odkazovány přes Archive.org. Plné skeny se nepodařilo v tomto průchodu otevřít, výskyt Fosgenu uvnitř čísel proto zůstává neověřen. Zdroje: https://scriptum.cz/cs/periodika/attack ; https://archive.org/details/attack-1-1988 ; https://archive.org/details/attack-1-1988_punk-zine.
- **Sračka:** OCR záznamy punkového fanzinu 1988–1990; popis uvádí koncertní a festivalové reportáže. Přímé OCR soubory se nepodařilo načíst a indexované vyhledávání zatím neukázalo Fosgen. Zdroj: https://scriptum.cz/cs/periodika/sracka.
- **Voknoviny:** OCR skeny od prvního čísla z října 1987; úvodník vyzývá čtenáře k zasílání zpráv o koncertech a nahrávkách. Bibliografie uvádí zprávy o rockových koncertech a aktivitách druhé kultury. Nový prioritní korpus pro další průchod, zatím bez konkrétní identifikace Fosgenu. Zdroje: https://files.scriptum.cz/scriptum/voknoviny/voknoviny_1987_01_ocr.pdf#page=1 ; https://files.scriptum.cz/scriptum/voknoviny/voknoviny_1988_07_ocr.pdf#page=1 ; https://files.scriptum.cz/scriptum/pomucky/posset_ceska-samizdatova-periodika-1968-89_ocr.pdf#page=160.
- Katalog Moravské zemské knihovny *Brněnský samizdat* a akademická práce UK potvrzují další dobové tituly (Punk Maglajz, Rock Scene, Šot, Oslí uši, Za dvě piva aj.), které mohou obsahovat zprávy o kapelách a koncertech. Zdroje: https://www.mzk.cz/sites/mzk.cz/files/souboryMZK/samizdat_katalog_online.pdf#page=21 ; https://dspace.cuni.cz/bitstream/handle/20.500.11956/200462/130417915.pdf?isAllowed=y&sequence=1#page=36.
- Archiv hlavního města Prahy eviduje Sbírku soudobé dokumentace do roku 1989, jejíž součástí jsou plakáty, letáky a další drobné tisky. Konkrétní jednotky s hudebními oznámeními zatím nebyly identifikovány. Zdroj: https://www.proark.cz/index.html?mid=158.
- Nové vyhledávání variant Fosgen / F.O.S.GEN nepřineslo další přímý identifikátor. Pražský jmenovec z MP 1/87 zůstává neidentifikovaný; nevzniká profil, event ani venue. Nesmí být sloučen s polským SOS Fosgen 00581, současnou pražskou kapelou 00514 ani Jindřichem Svobodou.
- Další krok: systematicky prohledat plné OCR Voknovin 1987–1989, následně oba skeny Attack a Sračku 1988–1990; poté zjistit archivní signatury pražských koncertních letáků v AHMP pro roky 1986–1989. Produkční import neproveden.

## Fosgen – benefiční koncert I Ježíšek má číro, Písek 6. 12. 2024

- Event `00177`: benefiční punkový koncert v Papíráku, Písek, začátek 18:45. Oficiální archiv Dětského domova Písek potvrzuje konání a výtěžek 17 010 Kč; pozvánka uvádí TOSH!, 3,14 JUICY, FOSGEN a Švagrův Punk.
- Nové venue `00124` Papírák, U Vodárny, Písek. Nový profil `00582` 3,14 JUICY zůstává `unclassified`; obecní listy 2023 uvádějí dvoučlennou kapelu a frontmana Mitina.
- Aktualizovány profily F.O.S.GEN. `00514`, TOSH! `00107` a Švagrův Punk `00429`. Švagrův Punk je nová prioritní větev.
- Konání akce je potvrzeno, účast jednotlivých kapel zůstává `announced`.
- Produkční import neproveden.


## Staré pušky – festivaly 2024/2025 a koncert 17. 1. 2025 (2. 12. 2026)

- `00186` Staré pušky festival 2024 (vol.1), 12.–13. 7. 2024, Hlučínská Štěrkovna; dohledaný program 14 kapel. Uskutečnění potvrzuje výroční zpráva SAK Hlučín, jednotlivé sety zůstávají announced.
- `00187` Staré pušky festival 2025 (vol.2), 11.–12. 7. 2025, Hlučínské jezero – Terasa / Hlučínská Štěrkovna; dohledaný program 12 kapel. Archiv města potvrzuje proběhnutí; Nežfaleš potvrzuje vlastní set 12. 7. 2025.
- `00188` Svět sám pro sebe ´25 / HOUBA 30 LET + HOSTÉ, 17. 1. 2025, Národní dům, Ústí nad Labem; Bandzone uvádí časy setů pěti kapel včetně Starých pušek. Bez post-event důkazu zůstává event_status unknown.
- Nové profily `00583` Ramones Bratislava, `00584` Copycats, `00585` Žádný Ostych, `00586` Frankie & The Deadbeats; nové místo `00132` Národní dům. Copycats a Žádný Ostych zůstávají unclassified kvůli nedostatku identifikačních údajů. Sólová Stará Puška `00025` je samostatná entita.
- Další krok: ověřit Brněnecfest 5. 7. 2025, Slánský Valník 22.–24. 8. 2025 a další koncerty Starých pušek v roce 2025; následně doplnit archiv 2024 mimo festival.

- **Kontrola zdrojové záměny:** `hlucin770.cz/probehle-akce/` s programem The Fialky, Houba a Driák patří k ročníku 2026, nikoli 2025; pro event `00187` byl zdroj odstraněn.


## Staré pušky – Brněnecfest XXIV 2025 (2. 12. 2026)

- `00189` Brněnecfest XXIV, 5.–6. 7. 2025, areál hasičského hřiště Vitka / Composite Components, Brněnec. Bandzone uvádí 19 kapel s přesnými časy; Staré pušky 12:35–13:35. Post-event archiv The Fialky potvrzuje festival a uvádí Staré pušky i vlastní set The Fialky.
- Darkzin má alternativní variantu programu: Muerti místo VHS; rozdíl je zachován a nevyhodnocuje se jako potvrzená změna.
- Nové profily `00587` Vysoké Napětí, `00588` Plexisovjanka a `00589` Muerti. Plexisovjanka je oddělená identita od Plexis `00408`.
- Další krok: Slánský Valník 22.–24. 8. 2025 a další koncerty Starých pušek v roce 2025; poté archiv 2024 mimo festival.


## Staré pušky – Slánský open air festival Valník No. 26 (2. 12. 2026)

- `00190` Valník No. 26, 22.–23. 8. 2025, Letní kino Slaný; oficiální plakát obsahuje 29 účinkujících včetně Starých Pušek. Bez doložených denních rozpisů a časů setů.
- Oficiální pořadatel potvrzuje proběhnutí festivalu a 1 907 návštěvníků. Archiv Nežfaleš potvrzuje jejich set 23. 8.; Staré Pušky zůstávají announced bez vlastního post-event důkazu.
- Nové místo `00133` Letní kino Slaný a minimální profily účinkujících `00590`–`00602`; další identifikace těchto unclassified záznamů zůstává otevřená.
- Další krok: koncerty Starých pušek v roce 2024 mimo festival, zejména Brněnecfest 22. 6. 2024.


## Staré pušky – Prasofest vol. 11 (2. 12. 2026)

- `00191` Prasofest vol. 11, 19.–20. 7. 2024, koncertní areál pod hradem Vlčtejn. iREPORT potvrzuje páteční vystoupení Starých pušek po Zvlášňý škole a před S.A.S.; program začínal v 21:00.
- Zapsáno 12 účinkujících z fotoreportáže; Staré pušky, Zvlášňý škola a S.A.S. jsou potvrzeni post-event reportáží.
- Nové minimální profily `00603`–`00607`: Zvlášňý škola, Poletíme?, Cocotte Minute, Baby Secondhand a Protheus.
- Další krok: Punkrock Xmas 7. 12. 2024 a Horkýže Slíže + Staré Pušky v Ostružné 15. 3. 2024.


## Staré pušky – další koncerty 2024 (2. 12. 2026)

- `00192` Punkrock X-MAS! 2024, 7. 12. 2024, Storm Club Prague. Post-event archiv The Fialky uvádí Staré Pušky, Nežfaleš, Muerti, Proti Směru, Štamgasty a vlastní set The Fialky v 21:50.
- `00193` Horkýže Slíže + Staré Pušky, 15. 3. 2024 od 19:30, Sál IPOS Jeseník; oficiální obecní kalendář a archiv odehraných koncertů potvrzují datum, místo i účast.
- Nová místa `00134` Storm Club Prague (uzavřen 2025) a `00135` Sál IPOS Jeseník.
- Brněnecfest 22. 6. 2024 byl prověřen, ale Staré Pušky v dostupném programu nejsou; event nebyl vytvořen.
- Další krok: další samostatné koncerty Starých pušek v roce 2024, poté 2023–2024.


## Staré pušky – Punkrock X-MAS 2025 (2. 12. 2026)

- `00194` Punkrock X-MAS 2025, 6. 12. 2025, Futurum Music Bar, Praha. Festivaly.eu uvádí The Fialky + Staré Pušky + další; archiv Nežfaleš potvrzuje uskutečnění a jejich vystoupení.
- Staré Pušky zůstávají announced bez individuálního post-event potvrzení; line-up je neúplný.
- Další krok: ověřit pět festivalových vystoupení Starých pušek v roce 2023.


## Staré pušky – Punkáči deťom 2023 (2. 12. 2026)

- `00195` Punkáči deťom 2023, 23.–26. 8. 2023, Kemping Rybníky Opatovce, Opatovce (SK), venue `00136`; dvanáctý ročník, dvě pódia, více než 60 účinkujících.
- Zapsáno 54 doložených jmen line-upu podle Darkzin a GoOut; seznam není úplný. The Baboon Show odpadli. Staré pušky potvrzeny v archivu odehraných koncertů Festivaly.eu; Nežfaleš potvrzena oficiálním archivem na 26. 8.; Degradace a Bratislavské Dievčatá v gigografiích Festivaly.eu. Ostatní účastníci zůstávají announced.
- Aftermovie používá skladbu sólového projektu Stará Puška `00025`, nikoli skupiny Staré pušky `00049`.
- Nové místo `00136`, profily `00608`–`00642`, zdrojový profil `source_stare-pusky_punkaci-detom-2023.json`. Produkční import neproveden.
- Další krok: ověřit přesný den/čas setu Starých pušek a další individuální post-event potvrzení.


## Staré pušky – Tři sestry 38 let Open Air 2023 (2. 12. 2026)

- `00196` Tři sestry 38 let Open Air 2023, 26.–27. 5. 2023, A-park Ledárny Braník, Praha, venue `00137`.
- Zapsáno 11 doložených účinkujících; post-event reporty potvrzují odehrání všech. Staré pušky hrály v pátek přibližně od 17:30.
- Nové plné profily `00643`–`00647` a venue `00137`; šest zdrojů. Produkční import neproveden.
- Další krok: Mighty Sounds 2023, Punkrock Beach Party 2023 a Fest Pod Parou 2023; hloubka nejvýše 3 hrany.


## Staré pušky – Fest Pod Parou 2023 (2. 12. 2026)

- Event `00197`: Fest Pod Parou 2023 (20. ročník), 27.–29. 7. 2023, areál na Bojišti, Trutnov; venue `00138`.
- Program AtlasČeska a archiv Darkzin dohromady uvádějí všech 37 účinkujících a rozpis časů po dnech. Všech 37 kapel/artistů má nyní samostatný profil a vazbu v `bands[]` eventu.
- Staré Pušky `00049`: 29. 7. 2023, 14:45–15:30. Festivaly.eu je uvádí v archivu odehraných koncertů, proto je jejich účast potvrzena. U ostatních 36 účinkujících zůstává stav announced, dokud nebude nalezen individuální post-event důkaz.
- Nové profily `00648`–`00667`: Démophobia, Barbar Punk, Paragraf 219, Censorshit, Streetmachine, Ostrov P, G.B.H., Defused, The Ruffianz, Public Serpents, Mad Sin, Non Servium, Colah Colah, N.T.Ä., Blatoidea, Pestpocken, The Carburetors, The Exploited, Dummy Toys a Call the Cops. Colah Colah je sólový reggae artist; Ostrov P a Public Serpents mají neúplně ověřenou identitu.
- Nové venue `00138` je samostatné místo na Bojišti v Trutnově; neslučovat s existujícím venue Pod parou v Malesicích `00105`.
- Aktualizovány typové indexy, čítače, status, checkpoint a zdrojový profil `source_fest-pod-parou-2023.json`. Katalog má 661 kapel/artistů, 138 míst a 197 akcí; nejvyšší ID jsou 00667, 00138 a 00197. Produkční import neproveden.
- Další větev: oficiální plakát XIX. ročníku FPP 28.–30. 7. 2022 na stejném Bojišti uvádí Censorshit a Streetmachine; navazující průzkum má propojit jejich další koncerty a program festivalu 2022.


## Fest Pod Parou 2022 – finální harmonogram (2. 12. 2026)

- Event `00198`, 28.–30. 7. 2022, Bojiště Trutnov (`00138`).
- Finální harmonogram pořadatele z 30. 6. 2022 obsahuje 52 setů na Stage A/B. Starší lineup listy uvádějí širší seznam; pořadatel 25. 6. oznámil odchod BillyBio a Thalidomide, proto se pro vazby používá finální harmonogram.
- Všech 52 účinkujících je propojeno. Nové profily `00668`–`00686`; u všech setů je zatím stav `announced` a čeká se na individuální post-event důkaz.
- Pódium je zachováno v rozšiřujícím poli `bands[].stage`; sety po půlnoci jsou přiřazeny ke skutečnému kalendářnímu dni. Časy konce setů zůstávají null, protože plakát uvádí pouze začátky.
- Otevřené identity: Out of Control, Prawda, Breakout a Izerbejdžan.
- Další krok: post-event potvrzení prioritních CZ/SK účinkujících a následně jejich koncertní síť do hloubky 3 hran.


## Staré pušky → Mighty Sounds 2023 (2. 12. 2026)

- Event `00199`: Mighty Sounds 2023 (17. ročník), 23.–25. 6. 2023, Letiště Čápův dvůr, Tábor; venue `00139`.
- Oficiální roční zpráva pořadatele obsahuje harmonogram po dnech a čtyřech scénách; oficiální archiv line-upu uvádí 66 kapel. Event je založen a zatím propojuje 13 již existujících profilů; zbývajících 53 účinkujících čeká na deduplikaci a doplnění.
- Staré pušky `00049`: 25. 6. 2023, 13:45–14:30, Mighty Stage. iREPORT post-event report výslovně popisuje jejich vystoupení – stav `confirmed_performed`.
- Další post-event potvrzení podle iREPORT: Houba `00019`, SPS `00024`, Nežfaleš `00004`, Fast Food Orchestra `00593`, Hentai Corporation `00595` a Paddy and the Rats `00610`. Ostatní aktuálně připojené profily zůstávají `announced`.
- Připojené profily: Staré pušky, Houba, SPS, Vision Days, Nežfaleš, Fast Food Orchestra, Hentai Corporation, V3SKA, Cheers!, Ignite, Paddy and the Rats, Frankie and the Deadbeats a The Rocket Dogz.
- Nová venue `00139`: Letiště Čápův dvůr. Oficiální Aeroklub uvádí Měšice 477, 391 56 Tábor a GPS 49.3960389, 14.7025822.
- Poznámka k dataci: oficiální roční zpráva uvádí provozní období do 26. 6. a warm-up 22. 6.; hlavní koncertní program a post-event reporty pokrývají 23.–25. 6. 2023. Warm-up není sloučen do hlavního festivalového eventu.
- Produkční import neproveden.
- Další krok: dokončit deduplikaci všech 66 kapel z oficiálního archivu, doplnit plné profily a propojení; poté Punkrock Beach Party 15. 7. 2023 a další koncertní síť Starých pušek do hloubky 3 hran.


## Staré pušky → Mighty Sounds 2023 – dokončení (2. 12. 2026)

- Event `00199`: 23.–26. 6. 2023, Letiště Čápův dvůr, Tábor (`00139`). Hlavní hudební program probíhal 23.–25. 6.; warm-up 22. 6. je oddělený.
- Oficiální archiv ročníku uvádí 66 kapel na třech stránkách. Všechny jsou deduplikovány a propojeny. Finální programový PDF navíc uvádí Polemic; event proto obsahuje 67 doložených kapelních vazeb (66 archivních + Polemic z finálního programu).
- Program a časy převzaty z finálního oficiálního PDF a kontrolovány proti oficiální roční zprávě. Časy po půlnoci jsou přiřazeny ke skutečnému kalendářnímu dni.
- Nové profily `00687`–`00738`: 52 kapel. U zahraničních účinkujících jsou založeny event-only profily bez nedoložené biografie.
- 28 vystoupení má individuální post-event potvrzení ze tří reportů iREPORT (23.–25. 6. 2023); ostatní zůstávají announced.
- Otevřené rozdíly: V3SKA je v archivním katalogu, ale bez času v rozpisu; Polemic je ve finálním PDF, ale ne v archivním katalogu 66; Houba má odlišně uvedený čas konce (plakát 14:10, roční zpráva 13:50).
- Produkční import neproveden.

- Další rozpor v programu: finální plakát řadí Straightline 24. 6. 15:10–16:00 a Swallow's Rose 25. 6. 00:10–01:00; pozdější roční zpráva uvádí Swallow's Rose 24. 6. 15:10–16:00 a Straightline vynechává. Seed používá finální plakát podle metodiky a rozdíl zachovává.


## Catastrofy – identita, biografia a diskografia (2. 12. 2026)

- Pokračovanie siete z Mighty Sounds 2023: Catastrofy `00716` je slovenská kapela z Bratislavy, aktívna od roku 2005, žáner thrash metal. Identitu potvrdzujú vlastná história na Bandzone a Encyclopaedia Metallum.
- Kapela vznikla v júni 2005 pod pracovným názvom Bastards a ešte v lete 2005 sa premenovala na Catastrofy. Keďže prvý koncert sa podľa kapely uskutočnil až koncom júna 2006, nie je doložená verejná koncertná etapa pod názvom Bastards; nezakladá sa samostatný profil ani alias.
- Prvý koncert je známy iba približne (koniec júna 2006), bez presného dňa a miesta; `first_concert` preto zostáva null.
- Doplnené mesto Bratislava, rok vzniku 2005, žáner thrash metal, oficiálne profily a história zostavy. Klasifikácia zostáva `unclassified`, pretože metodika zatiaľ nedefinuje samostatný kód prioritnej metalovej kapely; kapela však patrí do geografického a žánrového rozsahu výskumu.
- Doplnených 18 overených vydaní z rokov 2007–2026 vrátane dem, EP, singlov, splitu, štúdiových a živých albumov.
- Vytvorený zdrojový profil `source_catastrofy_network_2026.json` so 7 zdrojmi. Mighty Sounds 2023 zostáva v evente `00199` so stavom účasti announced, pretože zatiaľ chýba individuálny post-event dôkaz.
- Koncertný archív Festivaly.eu uvádza 33 uskutočnených podujatí; používa sa iba ako register kandidátov, nie ako jediný dôkaz. Darkzin a ďalšie zdroje poskytujú ďalšie české a slovenské koncertné stopy.
- Produkčný import neprebehol.
- Ďalší krok: spracovať doložené turné „20 rokov apokalypsy“ (9 zastávok, marec–máj 2025), overiť každú zastávku a jej účinkujúcich/post-event stav; potom pokračovať turné Catastrofy & ČAD 2024 a festivalovými/klubovými koncertmi z archívu do hĺbky najviac 3 hrán.

## Brněnecfest XXIII–XXV (2024–2026)

- 2024: Brněnecfest XXIII, 22.–23. 6. 2024, event 00200, venue 00001, 19 kapel. Kompletní rozpis z archivního programu; The Fialky mají post-event potvrzení vlastního setu v 18:55.
- 2025: Brněnecfest XXIV, 5.–6. 7. 2025, existující event 00189, venue 00001, 19 časovaných kapel + alternativní nečasovaný záznam Muerti. The Fialky potvrzují vlastní set 00:30 a Staré pušky jsou potvrzeny post-event archivem. VHS vs. Muerti zůstává nevyřešená varianta programu.
- 2026: Brněnecfest XXV, 4.–5. 7. 2026, existující event 00001, venue 00001. Opraveny chybné band ID vazby v původním eventu. Finální tisková zpráva pořadatele obsahuje 18 časovaných kapel; Houba je přidána bez času podle odlišné archivní varianty. The Fialky potvrzují vlastní set v 18:55. Rozpor Inseminační stanice/VHS a Volant/Houba je zachován.
- Doplněny profily Jaksi Taksi 00739 a event-only Banda 00740; Acidez 00670 je existující profil. Neidentifikovaná Banda není sloučena s jmenovcem z Chrudimi 00098. Nové duplicitní venue nevzniklo; všechny ročníky jsou propojeny na existující areál 00001.
- Zdroje: source_brnenecfest_2024_2026.json (8 záznamů). Aktualizovány eventy, kapelní profily, indexy, čítače a checkpoint.
- Katalog po zápisu: 734 kapelních profilů, 139 venue, 200 eventů, 3 tour. Produkční import neproběhl.
- Další krok: ověřit individuální odehrání dalších prioritních kapel a rozvinout jejich koncertní síť do maximální hloubky 3 hran; začít Jaksi Taksi, SPS, Nežfaleš, Vision Days, Driák, Inseminační stanice a E!E.


## Ročníkový průchod 2022 – zahájení (2. 12. 2026)

- Nové závazné pořadí: nejprve kompletní rok 2022, potom 2021 a stejným způsobem všechny starší ročníky. Dokud není 2022 uzavřen, nesmí se začít 2021.
- Při zahájení měl `_index_event_2022.json` čtyři eventy. Nyní obsahuje deset eventů: původní záznamy a nové položky `00216`, `00217`, `00218`, `00219`, `00220`, `00222`.
- Nově zapsáno: Houba + Kohout plaší smrt + Sex Deviants v Bunkru Liberec (15. 4.); Krásný Volant Fest v ABC Klubu Pardubice (19.–20. 11.); Punk Floid + Volant ve Vagonu Praha (11. 11.); Fest jak Pěst v Kulturním domě Zábřeh (5. 11.); Za koule punk fest v Modré Vopici (23. 6.); Happy Punk 8! v Klubu Za Rampami (14.–15. 5.).
- Nová místa: Kulturní dům Zábřeh `00142` a historický Klub Za Rampami `00143` (provoz 2012–leden 2024). Nová prioritní kapela BOX `00767`, Trenčín, SK.
- Oficiální archivy Punk Floid, Houba, E!E, Vision Days, Driák, P.U.M., The Fialky, Volant a další odhalují další nezpracované kandidáty. Další kandidáty z archivu Punk Floid: Fesťák pro Ukrajinu 22. 3., Lucky Pery 2. 4., Punkovej večírek 15. 10. a Melodka 27. 10. 2022.
- U nově založených akcí se rozlišuje oznámený program od skutečného odehrání. Happy Punk 8! má post-event potvrzení; u ostatních nových akcí se stav účastí drží announced, dokud není nalezen individuální důkaz.
- Zjištěna a opravena nekonzistence čítače: event `00221` již existoval v indexu 2026, přestože `_counters.json` ukazoval 220. Po přidání eventu `00222` je čítač opraven.
- Produkční import neproveden.
- Další krok: pokračovat výhradně rokem 2022, projít archivy prioritních CZ/SK kapel, porovnat každý kandidát s ročníkovým indexem a doplnit úplné programy, fyzická místa, post-event stavy a nové profily do hloubky nejvýše 3 hran. Rok 2021 nezačínat před uzavřením roku 2022.


## Brněnecfest XXI 2022 – post-event ověření (2. 12. 2026)

- Existující event `00202` obsahuje 19 setů z archivu Darkzin; Festivaly.eu uvádí 18 jmen. Rozpor v počtu účinkujících (zejména P.U.M.) zůstává otevřen.
- Oficiální dokument Vision Days z 28. 12. 2024 dokládá skutečné vystoupení pěti kapel: The Fialky, Volant, Inseminační stanice, Malomocnost Prázdnoty a Muerti. Jejich eventové vazby mají stav `confirmed_performed`; ostatních 14 zůstává `announced`.
- Identita Průser `00759` zůstává event-only a neověřená. Další krok: individuálně ověřit zbývající účasti a identitu Průser. Rok 2022 zůstává otevřený; 2021 nezačínat.
- Produkční import neproveden.


## Brněnecfest XXI 2022 – další post-event ověření (2. 12. 2026)

- Devět dalších účastí potvrzeno v samostatných archivních profilech minulých koncertů Darkzin: Tragedis, Driák, Totální nasazení, Vision Days, SPS, Acidez, E!E, Dukla Vozovna a Zputnik.
- S pěti vystoupeními doloženými dokumentem Vision Days (The Fialky, Volant, Inseminační stanice, Malomocnost Prázdnoty, Muerti) je potvrzeno 14/19 účastí.
- P.U.M., VHS, Punk Floid, Průser a Bez šance zůstávají announced. Festivaly.eu uvádí 18 kapel bez P.U.M., archiv Darkzin 19 včetně P.U.M. Rozpor zůstává otevřen.
- Další krok: dohledat individuální post-event důkazy zbývajících pěti a ověřit identitu Průser. Rok 2022 zůstává otevřen; 2021 nezačínat.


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


## Brněnecfest XXI 2022 – upřesnění stavu Průser (2. 12. 2026)

- Průser z Bohušovic nad Ohří (`00759`) byl oficiálně uveden v programu a na plakátech Brněnecfestu XXI (25. 6. 2022).
- Dostupné záznamy po konání festivalu nedokládají s jistotou, zda kapela skutečně vystoupila, nebo zda došlo ke změně na poslední chvíli. Samotné uvedení v programu ani na plakátu není důkazem odehraného setu.
- Identita účinkujícího je rozlišena od stejnojmenné starší kapely z Litvínova; to však nemění míru doložení účasti.
- Účast proto zůstává `announced`, nikoli `confirmed_performed`. Brněnecfest 2022 má stále 18/19 individuálně potvrzených vystoupení.
- Produkční import neproveden.


## Brněnecfest XXI 2022 – vyhodnocení post-event stop Průser (2. 12. 2026)

- Průser z Bohušovic nad Ohří (`00759`) byl uveden již na plakátech původního ročníku 2020, který byl následně přesunut na rok 2022. Samotný starý plakát tedy dokládá původní booking, nikoli konečnou účast v červnu 2022.
- Chronologický dokument Vision Days, festivalové reporty a souhrnný seznam skutečně odehraných kapel vystoupení Průseru nedokládají. Dokument z ročníku 2022 naopak zachycuje The Fialky, které na starších plakátech chyběly.
- Nejpravděpodobnější je, že Průser po odkladech na festivalu 25.–26. 6. 2022 nevystoupil; možnou náhradou mohly být The Fialky. Přímý doklad, že šlo právě o náhradu za Průser, ale chybí, a proto to není zapisováno jako jistý fakt.
- Vazba Průser (`00759`) – Brněnecfest XXI (`00202`) zůstává zachována se stavem `announced`, nikoli `confirmed_performed`. V popisu akce je nově uvedeno, že post-event důkazy jeho set nepodporují. Počet potvrzených vystoupení se bez doložení úplného a jednoznačného seznamu nemění.
- Identita bohušovického Průseru zůstává oddělena od stejnojmenné kapely z Litvínova. Produkční import neproveden.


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


## HNF – pravidlo covidového období a návaznost XIII. století (2. 12. 2026)

- Na výslovný pokyn se koncertní roky 2019–2022 vynechávají; nezakládat z nich koncertní eventy ani doplňovat účasti. Důvodem je covidové období a rušené/přesouvané koncerty.
- Pokračovat historickou sítí HNF 1985–1988 a následně samostatnou koncertní historií XIII. století od roku 2023.
- Doložena nástupnická/personální vazba HNF → XIII. století: nová skupina vznikla roku 1990 z HNF a pokračovali v ní bratři Petr a Pavel Štěpánovi. Kapely zůstávají samostatnými entitami.
- Založen profil XIII. století `00810`; vazba `successor_band` je uvedena v obou profilech. Hloubka výzkumu nejvýše 3 hrany, produkční import zakázán.
- Další krok: od roku 2023 prověřit koncertní archiv XIII. století, nejprve ročníky 2023–2025; z každé akce doplnit doložený line-up a místo, bez automatického přebírání neověřených účastí.


## XIII. století – první koncertní větev po covidové pauze (2. 12. 2026)

- Event `00258`: **XIII. století – 30 let Amuletu**, 29. 4. 2023, DKO Jihlava, Tolstého 1455/2.
- Rocksound uvádí časový program: 20:00–20:45 XIII. století v původní sestavě, 21:00–21:30 Výsměch?, 22:00–23:15 XIII. století v tehdejší sestavě. Film Světec z pekla se promítal 17:00–19:00 v divadelním sále.
- Skutečné odehrání potvrzuje následný report Sanctuary a živé vydání Amulet Live (Hudební knihovna). XIII. století je v `bands[]` uvedeno jednou; dva samostatné sety jsou popsány v detailu eventu.
- Založeno venue `00170` DKO Jihlava a event-only profil `00811` Výsměch?; bez doložení identity se Výsměch? dále nerozšiřuje.
- Další krok: dokončit archiv XIII. století za rok 2023, pak 2024 a 2025. Roky 2019–2022 se vynechávají. Produkční import zakázán.


## XIII. století – další koncerty roku 2023 (2. 12. 2026)

- Event `00259`: **XIII. století + The Nosferatu**, 4. 3. 2023, Palác Akropolis, Praha. GoOut a výroční zpráva Paláce Akropolis potvrzují program a termín; bez post-event dokladu zůstávají obě účasti `announced`.
- Event `00260`: **XIII. století – Brno 2023**, 8. 4. 2023, Metro Music Bar. Kalendář Music Friendly City uvádí koncert ve 20:30 a Darkzin jej vede v archivu; bez post-event dokladu zůstává účast `announced`.
- Event `00261`: **Ultima Thule Bohemiae 2023**, 27. 5. 2023, nádvoří hradu Kašperk. Oficiální web Panychidy uvádí celý line-up; výroční zpráva hradu potvrzuje 300 návštěvníků a vyprodání, Fobiazine popisuje sety všech čtyř kapel. Účasti XIII. století, Panychidy, Atlantean Kodex a Bohemyst jsou `confirmed_performed`.
- Založeny profily `00812` Panychida, `00813` Atlantean Kodex, `00814` Bohemyst a `00815` The Nosferatu; zahraniční The Nosferatu a Atlantean Kodex zůstávají pouze účinkujícími českých akcí. Založeno venue `00171` Hrad Kašperk – nádvoří a source profil `source-ultima-thule-bohemiae-2023-kasperk`.
- Při zápisu se rozlišuje oznámený program od doloženého odehrání; archivní listing sám o sobě nestačí ke stavu `confirmed_performed`. Další kandidáti roku 2023 zůstávají ve frontě k ověření.
- Hloubka nejvýše 3 hrany, roky 2019–2022 vynechat, produkční import neproveden.


## XIII. století – pokračování archivu 2023 (2. 12. 2026)

- Event `00262`: **XIII. století + Interitus**, 6. 10. 2023, KD Šeříková, Plzeň. Archiv Šeříkovky a místní kulturní přehled potvrzují datum, místo, účinkující a začátek ve 20:00; účasti zůstávají `announced` bez post-event dokladu.
- Event `00263`: **XIII. století + Výsměch?**, 13. 10. 2023, Alternativní klub Tyjátr, Svitavy. SMS Ticket potvrzuje program a čas 20:00. Identita Výsměch? byla ověřena jako kapela z Poličky (vznik 1996, gothic/post-punk/new wave); profil `00811` byl rozšířen a přejmenován v indexu.
- Event `00264`: **XIII. století + Lautr**, 21. 10. 2023, RnR Garage Martinov, Ostrava. Pořadatel Woodman Production uvádí XIII. století a Lautr jako předkapelu, začátek 20:00; účasti zůstávají `announced`.
- Event `00265`: **XIII. století – Amulet exclusive, special guest Munroe**, 17. 11. 2023, Futurum Music Bar, Praha. Oficiální archiv klubu potvrzuje datum a čas 20:00; účasti zůstávají `announced`.
- Event `00266`: **Prague Death Mass IV.**, 27.–28. 10. 2023, MeetFactory, Praha. Oficiální program obsahuje 21 kapel a kompletní časy. XIII. století vystoupilo 27. 10. 19:00–19:55, což potvrzuje report Echoes; Bohemyst je v programu 28. 10. 14:00–14:35, ale autor reportu jeho set neviděl. U Altars Ablaze, Mortuary Drape a The House rovněž zůstává stav `announced`; ostatní sety popisuje post-event report.
- Založeny profily `00816` Interitus, `00817` Lautr, `00818` Munroe a `00819`–`00837` pro další účinkující Prague Death Mass IV. Vytvořena venue `00172` KD Šeříková a `00173` RnR Garage Martinov. Založen source profil `source-prague-death-mass-iv-2023`.
- Oficiální kalendář MC Fabrika označuje koncert XIII. století z 2. 12. 2023 jako přesunutý na 3. 2. 2024. Pro rok 2023 proto nebyl založen event; únorový termín je úkolem pro průchod rokem 2024.
- Zůstávají otevřené kandidáty 20. 5. CK Wiatrak Zabrze, 9.–10. 6. Dny Ježka, 14.–15. 7. Vltavotýnské slavnosti, 15. 7. Festival malých pivovarů Jihlavska, 29. 7. Ostrava v plamenech, 4. 8. SudRock Fest, 19. 8. NB.foot fest a 16. 9. Tolenstein fest.
- Hloubka nejvýše 3 hrany; roky 2019–2022 vynechat; produkční import neproveden.


## Fest Pod Parou 2022 – další potvrzené účasti (2. 12. 2026)

- **Bermudskéj Kvádr** (`00036`): individuální archiv Darkzin „Reporty z událostí“ uvádí Fest Pod Parou 2022 mezi odehranými akcemi kapely. Potvrzený slot podle oficiálního harmonogramu: 29. 7. 2022, 23:30, Stage B.
- **Tass** (`00675`): gigografie Festivaly.eu v sekci uskutečněných koncertů uvádí Fest Pod Parou 2022, 28.–30. 7. 2022, Trutnov. Slot: 29. 7. 2022, 14:30, Stage B.
- **Zputnik** (`00128`): individuální archiv Darkzin „Shlédnuté kapely“ uvádí Fest Pod Parou 2022 mezi odehranými akcemi. Slot: 30. 7. 2022, 13:30, Stage B.
- Účasti byly změněny na `confirmed_performed`; důkazy byly doplněny do profilů kapel a eventu `00198`. Pro každou kapelu byl založen samostatný source profil.
- Kontrolní přepočet kompletního pole `bands[]`: **25 confirmed_performed, 1 not_performed, 26 announced** (celkem 52). Tento součet nahrazuje starší neaktuální dílčí součty v předchozích poznámkách.
- Staré pušky (`00049`) a Censorshit (`00651`) zůstávají `announced`; zatím nebyl nalezen individuální post-event důkaz. Chybějící položka v externí gigografii sama o sobě neprokazuje neúčast.
- Zdroje: https://ostravskymajales2023.darkzin.cz/shlednute-kapely/bermudskej-kvadr/; https://festivaly.eu/pl/artysci/tass/2112; https://collaborate.darkzin.cz/shlednute-kapely/zputnik/; https://podparou.cz/novinky/detail/id/2377.
- Další krok: pokračovat ověřováním zbývajících účastí `announced` v eventu `00198`, přednostně Staré pušky a Censorshit. Rok 2021 nezačínat; produkční import neproveden.


## Fest Pod Parou 2022 – oprava identity účinkujícího Stará Puška (2. 12. 2026)

- Oficiální oznámení pořadatele z 23. 6. 2022 popisuje „Starou Pušku“ jako akustické vystoupení se Šponym, členem skupiny Staré pušky, a s písněmi ze sólového alba *Maminko, vzbuďte mě, až bude vidět moře*.
- Event `00198` byl opraven: původní chybná vazba na skupinu **Staré pušky** (`00049`) byla nahrazena sólovým projektem **Stará puška** (`00025`).
- Set zůstává `announced`; oficiální oznámení dokládá plánovaný program, nikoli odehrání. Slot podle harmonogramu: 29. 7. 2022, 11:55, Stage A.
- Zdroj: https://www.podparou.cz/index.php/novinky/detail/id/2375; samostatný source profil `source_stara-puska_fest_pod_parou_2022.json`.
- Oprava nemění součty eventu: 25 confirmed_performed, 1 not_performed, 26 announced. Produkční import neproveden.


## Fest Pod Parou 2022 – úplný program a oprava dnů (2. 12. 2026)

- Při kontrole oficiálního finálního plakátu byla doplněna chybějící páteční Stage A (13 setů): Záviš, Bloody Mary, Barbar Punk, Našrot, Hannibal Lecter, The Twinkles, Totální nasazení, Los Fastidios, Davová psychóza, UK Subs, The Locos, BZFOs / Bloodsucking Zombies from Outer Space a Malomocnost Prázdnoty.
- Opraveny festivalové dny 12 sobotních Stage A setů (Stará Puška, Driák, Inseminační stanice, Do řady!, Muerti, Streetmachine, Zeměžluč, Ga-Ga Zielone Żabki, N.V.Ú., Deez Nuts, Perkele a The Varukers) a Dukla Vozovna na čtvrteční festivalový den. `bands[].day` nyní respektuje denní označení na plakátu.
- Barbar Punk (`00649`) a Totální nasazení (`00003`) mají post-event záznamy ve vlastních archivech Darkzin; jejich účasti byly změněny na `confirmed_performed`.
- Nové event-only profily: Hannibal Lecter (`00838`), The Twinkles (`00839`), The Locos (`00840`), Bloodsucking Zombies from Outer Space (`00841`). Založen source profil oficiálního harmonogramu `source_fest_pod_parou_2022_official_final_timetable.json` a dva samostatné source profily pro nově potvrzené kapely.
- Event `00198`: 65 setů; 27 `confirmed_performed`, 1 `not_performed` (Muerti), 37 `announced`. Index kapel a čítače aktualizovány; `band=841`. Kontrola: žádná duplicitní eventová ID, všechny reference na kapely existují v indexu, `order` 1–65.
- Davová psychóza je v eventu propojena s profilem `00063`; profil `00250` má shodný `key` a je veden jako otevřená duplicita bez automatického sloučení.
- Další krok: post-event ověřování 37 zbývajících oznámených účastí, prioritně Censorshit. Rok 2021 nezačínat; produkční import neproveden.
- Zdroje: https://podparou.cz/data/2022/foto_interpreti_2022/LINEUP_oprava.png; https://podparou.cz/novinky/detail/id/2377; https://collaborate.darkzin.cz/shlednute-kapely/barbar-punk/; https://www.darkzin.cz/shlednute-kapely/totalni-nasazeni/.


## Fest Pod Parou 2022 – další dvě potvrzené účasti (2. 12. 2026)

- Vlastní archivy proběhlých koncertů Bandzone za rok 2022 uvádějí Fest podparou 2022 v Trutnově u Bloody Mary (`00443`) a Malomocnosti Prázdnoty (`00053`). Obě účasti byly změněny na `confirmed_performed`.
- Sloty podle oficiálního plakátu: Bloody Mary 29. 7. 2022, 12:50, Stage A; Malomocnost Prázdnoty 29. 7. 2022, 00:40, Stage A (festivalový den pátek).
- Zdroje byly doplněny do profilů a eventu; založeny source profily `source_bloody-mary_fest_pod_parou_2022.json` a `source_malomocnost-prazdnoty_fest_pod_parou_2022.json`.
- Aktuální event `00198`: 65 setů; 29 `confirmed_performed`, 1 `not_performed` (Muerti), 35 `announced`. Produkční import neproveden.
- Další krok: post-event ověřování 35 zbývajících oznámených účastí, prioritně Censorshit, Záviš a Našrot. Rok 2021 nezačínat.
- Zdroje: https://bandzone.cz/bloodymary?at=gig&cd=1&gy=2022; https://bandzone.cz/malomocnostprazdnoty?at=gig&gy=2022.


## Fest Pod Parou 2022 – potvrzení Našrot (2. 12. 2026)

- Oficiální koncertní archiv Našrot výslovně uvádí 29. 7. 2022, Trutnov – Bojiště, Pod Parou, cca 14:40–15:35. Účast kapely `00781` byla změněna na `confirmed_performed`.
- Zdroj doplněn do profilu a eventu; založen source profil `source_nasrot_fest_pod_parou_2022.json`. Slot podle plakátu: 14:40, Stage A.
- Aktuální event `00198`: 65 setů; 30 `confirmed_performed`, 1 `not_performed` (Muerti), 34 `announced`. Produkční import neproveden.
- Další krok: post-event ověřování 34 zbývajících oznámených účastí, prioritně Censorshit a Záviš. Rok 2021 nezačínat.
- Zdroj: https://www.nasrot.cz/akce/koncerty/s35.aspx.


## Fest Pod Parou 2022 – další tři post-event potvrzení (2. 12. 2026)

- Davová psychóza (`00063`): Festivaly.eu v gigografii uskutečněných koncertů uvádí Fest Pod Parou 2022, Bojiště Trutnov, 28.–30. 7. 2022. Potvrzený slot podle oficiálního plakátu: 29. 7., 19:50, Stage A.
- Bloodsucking Zombies from Outer Space (`00841`): Festivaly.eu v gigografii uskutečněných koncertů uvádí Fest Pod Parou 2022, Bojiště Trutnov, 28.–30. 7. 2022. Slot: 29. 7., 23:40, Stage A.
- The Twinkles (`00839`): profil Festivaly.eu řadí Fest Pod Parou 2022 do sekce odehraných koncertů. Slot: 29. 7., 16:35, Stage A.
- Účasti byly změněny na `confirmed_performed`; zdroje doplněny do eventu a kapelních profilů, založeny tři samostatné source profily.
- Aktuální event `00198`: 65 setů; 33 `confirmed_performed`, 1 `not_performed` (Muerti), 31 `announced`. Davová psychóza je vedena přes profil `00063`; duplicitní profil `00250` nebyl sloučen.
- Další krok: post-event ověřování 31 zbývajících oznámených účastí, prioritně Censorshit, Záviš, Los Fastidios a UK Subs. Rok 2021 nezačínat; produkční import neproveden.
- Zdroje: https://festivaly.eu/sk/interpreti/davova-psychoza/2421/uskutocnene-akcie; https://festivaly.eu/interpreti/bloodsucking-zombies-from-outer-space/2918/uskutecnene-akce; https://festivaly.eu/es/artistas/the-twinkles/86956.


## Fest Pod Parou 2022 – potvrzení VHS živým videem (2. 12. 2026)

- Oficiální YouTube kanál VHS (`00073`) zveřejnil 2. 3. 2024 video „VHS Pod parou 2022“ s popisem „Záznam z festivalu Pod parou Trutnov 2022“; přímý post-event audiovizuální doklad.
- Účast VHS změněna na `confirmed_performed`; slot podle plakátu: 30. 7. 2022, 18:30, Stage B. Zdroj doplněn do profilu a eventu; založen `source_vhs_live_pod_parou_2022.json`.
- Aktuální event `00198`: 65 setů; 34 `confirmed_performed`, 1 `not_performed` (Muerti), 30 `announced`. Produkční import neproveden.
- Další krok: post-event ověřování 30 zbývajících oznámených účastí, prioritně Censorshit, Záviš, Los Fastidios a UK Subs. Rok 2021 nezačínat.
- Zdroj: https://www.youtube.com/watch?v=XECg2JvIcU8.


## Fest Pod Parou 2022 – potvrzení UK Subs a Los Fastidios (2. 12. 2026)

- **UK Subs** (`00608`): recenze iREPORTu „Top 15 koncertních zážitků roku 2022“ popisuje autorův osobní zážitek z vystoupení UK Subs na festivalu Pod parou v Trutnově 29. 7. 2022. Účast v eventu `00198` změněna na `confirmed_performed`; slot podle oficiálního plakátu 21:05, Stage A.
- **Los Fastidios** (`00613`): živé video „Los Fastidios - Fest Pod Parou 2022“, zveřejněné 21. 8. 2022 kanálem HavranNB, dokládá skutečné vystoupení. Účast v eventu `00198` změněna na `confirmed_performed`; slot podle oficiálního plakátu 29. 7. 2022 v 18:40, Stage A.
- Důkazy byly doplněny do obou kapelních profilů a eventu; založeny source profily `source_uk-subs_fest_pod_parou_2022.json` a `source_los-fastidios_fest_pod_parou_2022.json`.
- Aktuální kontrolní součet: 36 confirmed_performed, 1 not_performed (Muerti), 28 announced z 65 setů.
- Censorshit (`00651`) a Záviš (`00026`) zůstávají announced bez přímého post-event důkazu. Rok 2021 nezačínat; produkční import neproveden.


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


## Fest Pod Parou 2022 – fotografické potvrzení Acidez (2. 12. 2026)

- **Acidez** (`00670`) potvrzeno identifikovatelnou fotografií na webu zkoncertu.cz. Fotografie je zařazena do sekce „Fest Pod Parou 2022“ a na pódiovém snímku je čitelný nápis ACIDEZ na kopáku.
- Účast v eventu `00198` změněna na `confirmed_performed`; slot podle oficiálního harmonogramu 28. 7. 2022 v 19:40 na Stage A.
- Zdroj doplněn do profilu Acidez a eventu; založen source profil `source_acidez_fest_pod_parou_2022.json`.
- Kontrolní součet eventu `00198`: **40 confirmed_performed, 1 not_performed (Muerti), 24 announced z 65 setů**.
- Fotografie: https://zkoncertu.cz/wp-content/uploads/2023/07/295820659_3487425798162049_9141645112420383331_n.jpg; kontext galerie: https://zkoncertu.cz/; harmonogram: https://podparou.cz/data/2022/foto_interpreti_2022/LINEUP_oprava.png.
- Výzkum pokračuje v ročníku 2022; ročník 2021 zůstává covidově odloženou edicí. Produkční import neproveden.


## XIII. století – doplnění koncertní sítě 2023 (2. 12. 2026)

- CK Wiatrak, Zabrze: event `00267`, 20. 5. 2023, 20:00; datumový rozpor 19./20. 5. v archivech je zachován, účast XIII. století zůstává announced. Venue `00174`.
- Vltavotýnské slavnosti města: event `00268`, 14.–15. 7. 2023, náměstí Míru, Týn nad Vltavou; kompletní hlavní program osmi vystoupení, včetně časů, potvrzen následným městským reportem. Venue `00175`; sedm nových event-only profilů `00842`–`00848`.
- Dny Ježka 2023 zůstávají nevyřešeným kandidátem: sekundární katalogy uvádějí XIII. století, ale dostupný oficiální program pivovaru a Ticketstream kapelu nepotvrzují. Event nebyl založen.
- Aktuální autoritativní checkpoint: `jsons/source/_research-progress.md`; počty a stav v `jsons/_status.json`. Produkční import neproveden.


## XIII. století – Dny Ježka 2023 a oprava profilů (2. 12. 2026)

- Event `00270`: **Dny Ježka 2023**, 9.–10. 6. 2023, Pivovar Ježek, Jihlava. Programový plakát zveřejněný obcí Smrčná potvrzuje kompletní časový rozpis 17 vystoupení na Stage A a B. XIII. století: 10. 6. v 16:40, Stage A. Všech 17 účastí zůstává announced bez individuálního post-event důkazu.
- Venue `00177`: Pivovar Ježek – pivovarský areál, Vrchlického 2084/2, Jihlava; adresa potvrzena oficiálním kontaktem pivovaru.
- Vigo `00850`: ověřena identita jihlavské hardrockové kapely (vznik 1998); doplněna diskografie a oficiální zdroje. Původní ID/key zachovány.
- Morava `00851`: ověřena identita rockové skupiny založené 1987; doplněna historie, diskografie a koncertní archiv. Původní ID/key zachovány.
- Event `00269` Festival malých pivovarů Jihlavska a jeho pět vazeb zůstávají beze změny; profily Vigo a Morava byly pouze rozšířeny, nic nebylo smazáno.
- Aktuální čítače: band 865, venue 177, event 270, tour 5. Produkční import neproveden.


## XIII. století – Ostrava v plamenech 2023 (2. 12. 2026)

- Event `00271`: **Ostrava v plamenech 2023**, 29. 7. 2023, Dolní oblast Vítkovice, Ostrava. Oficiální pořadatel potvrzuje termín, místo a proběhnutí akce; GoOut uvádí 12 kapel a kompletní časy. XIII. století: 18:10. Sety po půlnoci (Godiva a Hot Sunday Blood) jsou datovány 30. 7.
- Venue `00178`: Dolní oblast Vítkovice, Ruská 2993, Ostrava; GoOut používá upřesnění Důl Hlubina – Dolní oblast Vítkovice.
- Založeno 10 event-only profilů `00866`–`00875`; existující XIII. století `00810` a Lautr `00817` zůstávají beze změny. Všech 12 účastí je announced; setlist.fm zachycuje jen část účinkujících a není důkazem odehrání všech setů.
- Dny Ježka 2023 (`00270`) a Festival malých pivovarů Jihlavska (`00269`) jsou již v indexech. Profily Vigo `00850` a Morava `00851` byly ověřeny a rozšířeny bez změny ID/key.
- Aktuální čítače: band 875, venue 178, event 271, tour 5. Produkční import neproveden.


## XIII. století – SudRock Fest 2023 (vol. 2) (2. 12. 2026)

- Event `00272`: **SudRock Fest 2023 (vol. 2)**, 4. 8. 2023 od 15:00, Dostihová dráha Slušovice. Festivaly.eu uvádí čtyři účinkující: Doga, Harlej, Morčata na útěku a XIII. století. Všechny účasti zůstávají announced bez individuálního post-event potvrzení.
- Venue `00179`: Dostihová dráha Slušovice, Dostihová 674, Slušovice. Rozlišena druhá edice 4. 8. od první edice 3. 6. 2023; nejde o stejný event.
- Založeny profily Doga `00876`, Harlej `00877` a Morčata na útěku `00878`; XIII. století používá profil `00810`.
- Aktuální čítače: band 878, venue 179, event 272, tour 5. Produkční import neproveden.


## XIII. století – NB.FOOT.FEST 2023 (2. 12. 2026)

- Event `00273`: **NB.FOOT.FEST 2023 (vol. 10)**, 19. 8. 2023, fotbalové hřiště Nová Bystřice, Na Zátiší 593. Festivaly.eu uvádí osm kapel včetně XIII. století; CS MUSIC uvádí sedm a Colectiv vynechává. Rozpor zůstává otevřený.
- Založeny event-only profily Deloraine `00879`, Povodí Ohře `00880`, Foggy Dude `00881` a Colectiv `00882`; stávající profily dalších čtyř účinkujících byly znovu použity.
- Všech osm účastí zůstává announced bez individuálního post-event potvrzení. Čas vstupu 14:00 (CS MUSIC) a začátek 15:00 (Festivaly.eu) nejsou zaměňovány.
- Aktuální čítače: band 882, venue 180, event 273, tour 5. Produkční import neproveden.


## XIII. století – Tolenstein fest 2023 (2. 12. 2026)

- Event `00274`: **Tolenstein fest 2023**, 16. 9. 2023, zřícenina hradu Dalečín. Následný report Rocksound potvrzuje všech pět vystoupení: Embrace the Darkness, Interitus, Surma, XIII. století a Rammstein revival. Všech pět účastí je confirmed_performed.
- Program: 17:30 Embrace the Darkness; 19:00 Interitus; 20:30 Surma; 22:00 XIII. století; 23:40 Rammstein revival (končí 00:40 dne 17. 9.).
- Venue `00181` je pojmenována **Zřícenina hradu Dalečín**; „Tolenstein“ zůstává alias, protože zdroje se rozcházejí v historické doloženosti tohoto označení.
- Založeny event-only profily Embrace the Darkness `00883`, Surma `00884` a Rammstein revival `00885`; existující profily Interitus `00816` a XIII. století `00810` byly rozšířeny o post-event zdroj.
- Aktuální čítače: band 885, venue 181, event 274, tour 5. Produkční import neproveden.


## Uzavření roku 2023 a pokračování 2024 (2. 12. 2026)

- Auditována existující vystoupení XIII. století `00263` Svitavy, `00264` Ostrava Garage, `00265` Futurum a `00266` Prague Death Mass. U prvních tří zůstává účast announced bez nového post-event důkazu; Prague Death Mass má částečné potvrzení v reportu.
- Event `00275`: XIII. Století – České Budějovice 2024, 3. 2. 2024, MC Fabrika, 20:00. Starší termín 2. 12. 2023 nebyl duplicitně založen; podle dřívějšího ověření byl přesunut na únor 2024. Účast zůstává announced.
- Čítače: band 885, venue 181, event 275, tour 5. Produkční import neproveden.


## XIII. století – klub OKO, Havlíčkův Brod (2. 12. 2026)

- Event `00276`: **XIII. Století – Havlíčkův Brod 2024**, 8. 3. 2024 ve 20:00, klub OKO, Smetanovo nám. 30. Program uvádí XIII. století, Výsměch? a Alvaréz Peréz; vstupné 350/400 Kč.
- Venue `00182`: klub OKO, Havlíčkův Brod, Smetanovo nám. 30.
- Alvaréz Peréz dostal event-only profil `00886`; existující profil Výsměch? `00811` byl znovu použit, bez duplicity. Všechny účasti zůstávají announced bez post-event reportu.
- Čítače: band 886, venue 182, event 276, tour 5. Produkční import neproveden.


## XIII. století + All My Thorns – Palác Akropolis (2. 12. 2026)

- Event `00277`: **XIII. STOLETÍ + All My Thorns**, 23. 3. 2024, Palác Akropolis, Praha. Oficiální pořadatel uvádí 19:00; Orbis Metallum 18:30 a Festivaly.eu 20:00. Rozpor zachován, použit oficiální čas.
- All My Thorns je britská gothic-rocková čtveřice, event-only profil `00887`; XIII. století používá existující profil `00810`.
- Obě účasti zůstávají announced bez post-event potvrzení. Čítače: band 887, venue 182, event 277, tour 5. Produkční import neproveden.


## XIII. století – Česká 1, Kutná Hora (2. 12. 2026)

- Event `00278`: **XIII. Století – Kutná Hora 2024**, 27. 4. 2024 od 20:30, Česká 1. Oficiální program PB Production uvádí vstupné 400 Kč; Kutnohorské listy koncert avizovaly 22. 4. 2024.
- Venue `00183`: Česká 1, Česká 983, Kutná Hora.
- Účast XIII. století zůstává announced bez post-event potvrzení. Čítače: band 887, venue 183, event 278, tour 5. Produkční import neproveden.


## Dny Ježka 2024 (15. 6. 2024)

- Event `00280`: **Dny Ježka 2024**, 15. 6. 2024, pivovarská zahrada Pivovaru Ježek, Jihlava; znovu použita venue `00177`.
- Oficiální program uvádí vstupné 150/200 Kč; pořadatel 31. 7. 2024 zveřejnil poděkování účastníkům, čímž potvrzuje konání akce. Archiv kapely uvádí XIII. století, ale individuální odehrání zůstává announced.
- Text programu je v obrázku, jeho obsah není dostupný v extrakci; neověřený line-up se nedoplňuje.
- Čítače: band 898, venue 184, event 280, tour 5. Produkční import neproveden.


## XIII. století – Festival malých pivovarů Jihlavska 2024 (2. 12. 2026)

- Event `00281`: **Festival malých pivovarů Jihlavska 2024**, 20. 7. 2024 od 14:00, areál za zdravotním střediskem, Luka nad Jihlavou. Oficiální kalendář městyse uvádí vstupné 100 Kč a pět kapel: Jurič Pařil, Withface, Hairy Groupies, ExPáni a XIII. století.
- Založeny event-only profily Jurič Pařil `00899`, Withface `00900` a ExPáni `00901`; znovu použity existující profily Hairy Groupies a XIII. století. Všech pět účastí zůstává announced bez post-event potvrzení.
- Čítače: band 901, venue 184, event 281, tour 5. Produkční import neproveden.


## Oprava identity Projekt XIII a GOTHIC IGLAU 2024 (2. 12. 2026)

- Projekt XIII `00897` není pouhá videomappingová show: jde o samostatnou českou gothic-rockovou kapelu kolem Matěje Lipského. Videomapping je součástí jejího koncertního vystoupení. Profil byl rozšířen bez změny ID/key a v Tloskov Festu 2024 je nyní správně veden jako performer. Není totožný s XIII. století `00810`.
- Event `00282`: **GOTHIC IGLAU 2024**, 19. 10. 2024, DKO Jihlava. Účinkující XIII. století, Jerusalem a Projekt XIII. Následný report a galerie potvrzují akci i vystoupení XIII. století; Jerusalem a Projekt XIII zůstávají announced.
- Filmová premiéra Světec z pekla II v 17:00 je předprogram, nikoli kapela. Koncertní program začíná ve 20:00.
- Čítače: band 902, venue 184, event 282, tour 5. Produkční import neproveden.


## XIII. století – koncerty druhé poloviny roku 2024 (2. 12. 2026)

- Event `00283`: Liberec, Bunkr club, 25. 10. 2024 od 19:00; vstupné 450 Kč. Zachována existující venue `00016`; rozpor adresy 876/11 vs. 1385/8 je otevřený.
- Event `00284`: Brno, Metro Music Bar, původní termín 2. 11. 2024 od 20:30; oficiální klub uvádí přesun pro nemoc na 19. 4. 2025. Event je postponed, nikoli odehraný.
- Event `00285`: Ostrava, Klub Barrák, 7. 11. 2024 od 20:00.
- Event `00286`: Winter Solstice Eve 2024, Bratislava, Majestic Music Club. Program: Talebringer 18:30–18:55, Galadriel 19:20–20:00, Orkrist 20:25–21:20, XIII. století 21:40–23:10. Oficiální klub uvádí začátek 19:00; harmonogram uvádí první set 18:30.
- Založeny profily Orkrist `00903` a Talebringer `00904`; Galadriel `00258` a XIII. století `00810` znovu použity. Individuální odehrání účastí v Bratislavě zatím nepotvrzeno.
- Čítače: band 904, venue 184, event 286, tour 5. Produkční import neproveden.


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


## Baby Secondhand – koncertní síť (2. 12. 2026)

- Aktivní kořen: Baby Secondhand, Opava, punk-rock / kabaret punk, profil `00606`, soubor `band/band_baby-secondhand_cz_00606.json`. Profil a identita zůstávají samostatné vůči Proti Směru a Starým Puškám; personální návaznost není důvod ke sloučení.
- Založeny čtyři eventy roku 2023: `00303` Baby Secondhand – 10 let, Klub Art Opava (3. 3., 20:00; potvrzeno městským kalendářem a Hláskou; skutečné odehrání zatím není doloženo post-event zdrojem); `00299` Tragedis + Baby Secondhand + Rambanbám, MC Fabrika České Budějovice (19. 5.; oficiální archiv klubu, 19:00 je otevření klubu, nikoli potvrzený začátek koncertu); `00300` Tragedis – 15 let, Divadlo pod lampou Plzeň (20. 5., 19:00; archiv Plzeňské hudby vede jako odehraný koncert a uvádí Baby Secondhand, Rambanbám a Tragedis); `00301` Blackout vol. 3, KC Jitka Jindřichův Hradec (28. 10.; oficiální stránka místa uvádí Tragedis, Punk Floid, Nežfaleš a Baby Secondhand; otevřeno od 19:00).
- Založen event `00302` SOS Fest vol. IX, Areál WooX (bývalý Moravolen), Jeseník, 21.–22. 6. 2024. Baby Secondhand jsou uvedeni na hlavní scéně 21. 6. Ostatní program všech tří scén je popsán v eventu, ale dosud není propojen s kapelními profily; post-event potvrzení odehrání Baby Secondhand zatím chybí.
- Nová fyzická místa: `00192` Klub Art Opava, `00193` Kulturní centrum Jitka, `00194` Areál WooX / Moravolen Jeseník. Již existující MC Fabrika `00015` a Divadlo pod lampou `00013` byly znovu použity.
- Ověřené další stopy v archivu Plzeňské hudby: 16. 4. 2016 Divadlo pod lampou; 22. 4. a 28. 10. 2017 Divadlo pod lampou; 30. 3. 2019 Falcon Club Klatovy; 6. 12. 2019 Divadlo pod lampou; další položky 2019 jsou ve frontě. Tyto akce zatím nejsou založeny, čekají na kontrolu line-upů a deduplikaci.
- Oprava ID: event `00298` již náleží Festivalu malých pivovarů Jihlavska 2025, proto byl koncert Baby Secondhand 3. 3. 2023 přečíslován na `00303`. Číselné indexy a čítače jsou aktualizovány; čítače nyní band 955, venue 194, event 303, tour 5.
- Další krok: dokončit archivní koncerty 2016–2019, pak rozpracovat ostatní účinkující SOS Festu 2024. Roky 2020–2022 vynechat podle zadání; žádný produkční import.
- Zdroje: https://www.opavskysvetkultury.cz/b-ezen-2023.html; https://www.opava-city.cz/files/cz/nabidka-temat/media/hlaska/2023/hlaska-3-2023/hlaska_03_2023.pdf#page=26; https://www.mcfabrika.cz/akce/tragedis-baby-secondhand-a-rambanbam; https://plzenskahudba.cz/kapely.php?detail=6181; https://kcjitka.cz/akce/blackout-vol-3/; https://www.mkzjes.cz/sos-fest-vol.-ix/; https://obecostruzna.cz/obec/p108-sos-fest-vol-ix.


## Baby Secondhand – Plzeň, Divadlo pod lampou (16. 4. 2016)

- Založen event `00304`: **Baby Secondhand, S.V.Z. a The Jokers – Plzeň 2016**, 16. 4. 2016 od 21:00, Divadlo pod lampou (existující venue `00013`). Vstupné 100 Kč předprodej / 120 Kč na místě.
- Plzeňská hudba uvádí akci v archivu „Odehrané koncerty“ a jmenuje kompletní program: Baby Secondhand, S.V.Z. a The Jokers. Stejný záznam je uveden také v archivu místa Divadlo pod lampou. Všechny tři účasti jsou confirmed_performed.
- Založeny profily `00956` S.V.Z. (Klatovy, punk; vznik a diskografie zatím neověřeny) a `00957` The Jokers (Plzeň, punk rock; vznik a diskografie zatím neověřeny). Baby Secondhand `00606` a Divadlo pod lampou `00013` znovu použity.
- Zdroje: https://ww.plzenskahudba.cz/kapely.php?detail=6181; https://plzenskahudba.cz/mista.php?detail=15; https://plzenskahudba.cz/kapely.php?detail=326; https://plzenskahudba.cz/kapely.php?detail=225; https://bandzone.cz/svz; https://bandzone.cz/thejokers.
- Čítače: band 957, venue 194, event 304, tour 5. Produkční import neproveden.
- Další krok: pokračovat dvěma koncerty Baby Secondhand v roce 2017 (22. 4. a 28. 10.) v Divadle pod lampou; ověřit úplné line-upy, případné další zdroje a deduplikovat proti event indexu 2017.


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


## Plexis – koncertní větev 2022 (2. 12. 2026)

- Potvrzeno, že původní Plexis `00408` a Plexisovjanka `00588` jsou samostatné identity.
- Event `00340`: Plexis na Melodce!, Brno, 12. 5. 2022; Plexis, Pořád stejně `00982`, T-Bone `00983`; venue Melodka `00127`, historická adresa Kounicova 20/22. Účasti zůstávají announced/unknown.
- Event `00341`: Plexis, ADHD Helmut `00984`, Zkrat `00985`; Slash bar, Karlovy Vary, 21. 5. 2022. Zkrat `00985` se neslučuje s plzeňským profilem `00682`; T-Bone `00983` se neslučuje s profilem `00046`.
- Přidáno nové místo `00211`, čtyři profily kapel `00982–00985` a source profil `source_plexis_concert_branch_2022.json`.
- Další krok: pokračovat chronologicky dalšími archivními koncerty Plexis 2022; hloubka nejvýše 3 hrany. Produkční import neproveden.


## Plexis – koncertní větev 2022, první polovina jara (2. 12. 2026)

- Event `00342`: Plexis v Baladě, Praha, 19. 3. 2022; Balada Bar `00212`. Archivní detail uvádí Plexis a neurčité „a další“, další kapely nebyly domýšleny.
- Event `00343`: P×L×H, Plexis a Barkas, 14. 4. 2022; NOISE Bar `00213`, Bohuslavice nad Metují; P×L×H má event-only profil `00986`.
- Event `00344`: Plexis P.M. Na Marjánce, 23. 4. 2022; Restaurace Na Marjánce `00214`, Stříbrná Skalice. Plexis P.M. je propojeno s původním profilem Plexis `00408`.
- Přidány tři eventy, tři místa, jeden event-only profil a source profil `source_plexis_concert_branch_2022_part2.json`.
- Všechny účasti zůstávají announced/unknown do nalezení post-event důkazu. Další krok: Humpolec 14. 5. 2022. Hloubka nejvýše 3 hrany; produkční import neproveden.


## Plexis – Humpolec 14. 5. 2022 (2. 12. 2026)

- Event `00345`: Plexis, Drunk Nun `00987`, T-Bone `00046`, Hakmak `00988`; Party house Tenesse `00215`, Humpolec, začátek 20:00.
- Hakmak má plný profil (Rohozná, 2008, hardcore-punk/metal/punk); Drunk Nun má profil s doloženým singlem Skate (2022).
- T-Bone je ověřeno jako existující kapela ze Žďáru nad Sázavou (Bandzone odkaz v programu); event `00340` opraven z chybného event-only záznamu `00983` na kapelu `00046`. Záznam `00983` je ponechán mimo index jako auditní stopa, nikoli smazán.
- Čítače: band 988, venue 215, event 345. Účasti zůstávají announced/unknown do post-event ověření; produkční import neproveden.


## Plexis – léto 2022: Český Krumlov a Fabrika Punk Fest

- Event `00347`: Plexis – Český Krumlov 2022, Club Museum Czech underground `00216`, 2. 7. 2022 od 20:00.
- Event `00346`: Fabrika Punk Fest Open Air 2022, MC Fabrika `00015`, 3. 9. 2022; Plexis, Exni!To `00989`, Klauni `00991`, No More Hiroshima `00990`.
- Exni!To má profil s historií a diskografií, No More Hiroshima profil s Demo 2017 a Near The End 2025, Klauni profil s doloženou lokalitou a žánrem.
- Čítače: band 991, venue 216, event 347. Časy Fabrika Punk Festu se mezi zdroji liší 17:30/18:00; konkrétní set Plexis není určen.
- Další: KřikLoun FEST, JamRock, Chodrockfest, Starák Fest a Kravín fest 2022. Produkční import neproveden.


## Plexis – KřikLoun FEST 2022 (18. 6. 2022)

- Event `00348`: KřikLoun FEST 2022 (vol. 5), Restaurace Stromovka `00217`, Louny, 18. 6. 2022, 12:00, 300 Kč.
- Line-up obsahuje Plexis, Stamp Out System, Rumble Ansamble, Roztrhlej Dedáč, Nízká úroveň, Průser, Svoloč, Reckless, Do řady!, Vision Days a S.A.S.
- Nové event-only profily: Rumble Ansamble `00995`, Průser `00994`, Reckless `00993`, S.A.S. `00992`; nepropojovat s homonymy bez důkazu.
- Čítače: band 995, venue 217, event 348. Další koncertní větve: JamRock, Basinfirefest, Chodrockfest, Starák Fest, Kravín fest. Produkční import neproveden.


## Plexis – Starák Fest 2022 (12.–13. 8. 2022)

- Event `00349`: Starák Fest 2022 (vol. 18), Staré koupaliště – Radošovice `00218`, Říčany, 12.–13. 8. 2022.
- Jmenované kapely včetně Plexis: Vypsaná fiXa, Prago Union, Zputnik, Move Breakers, Acid Row; další nejmenované kapely nejsou domýšleny.
- Nové event-only profily: Prago Union `00997`, Move Breakers `00998`, Acid Row `00996`.
- Čítače: band 998, venue 218, event 349. Další: Kravín fest, Chodrockfest, JamRock, Basinfirefest.


## Plexis – Kravín fest 2022 (5.–6. 8. 2022)

- Event `00350`: Kravín fest 2022 (vol. 6), Kravín Chválkov `00219`, 5.–6. 8. 2022, 19 jmenovaných kapel včetně Plexis.
- Nové event-only profily: Čich feny `00999`, Plán to kill `01000`, The Revolt `01001`, S.A.S. `01002`, Ejakulující kokos `01003`.
- Čítače: band 1003, venue 219, event 350. Další krok: Chodrockfest, JamRock, Basinfirefest. Produkční import neproveden.


## Plexis – Chodrockfest 2022 (12.–13. 8. 2022)

- Event `00351`: Chodrockfest 2022, areál TJ Start `00220`, Domažlice, 12.–13. 8. 2022; Plexis mezi 17 jmenovanými účinkujícími.
- Nové event-only profily: Škwor `01004`, Dymytry `01005`, Jelen `01006`, Pokáč `01007`, Jakub Děkan `01008`, Xindl X `01009`, Prague Conspiracy `01010`, Lety Mimo `01011`, Sticx `01012`.
- Čítače: band 1012, venue 220, event 351. Další: JamRock, Basinfirefest a koncertní archivy Plexis. Produkční import neproveden.


## Plexis – JamRock 2021+2022 (9.–11. 6. 2022)

- Event `00352`: JamRock 2021+2022 (vol. 14), Přírodní areál u letiště Žamberk `00221`, 9.–11. 6. 2022; Plexis a 12 punkových/souvisejících kapel.
- Nový event-only profil Lety Mimo `01013`, oddělený od záznamu `01011` z Chodrockfestu.
- Čítače: band 1013, venue 221, event 352. Další krok: Basinfirefest 2022.


## Plexis – Basinfirefest 2022 (23.–26. 6. 2022)

- Event `00353`: Basinfirefest 2020 + 2021 + 2022, hřiště Spálené Poříčí `00222`, 23.–26. 6. 2022.
- Oficiální rozpis pořadatele z 25. 5. 2022 uvádí 52 kapel po dnech; historický archiv Darkzin navíc uvádí Plexis, bez dne. Plexis proto zůstává `announced`, nikoli potvrzené odehrání.
- Zapsáno celkem 53 kapelních vazeb. U 52 kapel je den převzat z oficiálního rozpisu; samotný rozpis nedokládá skutečné odehrání setů.
- Přidáno venue `00222`, event `00353`, 36 nových kapelních profilů `01014–01050` s vynechaným ID `01037` (Dog Eat Dog je již evidováno jako `00696`), source profil `source_plexis_concert_branch_2022_part10.json`. Acid Row `00996` rozšířeno z event-only profilu na ověřený profil.
- Čítače: band 1050, venue 222, event 353. Produkční import neproveden.


## Plexis – Barrák Music Hrad a Footfest 2022

- Event `00354`: PUNK!!! - Barrák Music Hrad 2022, Slezskoostravský hrad `00223`, Ostrava, 2.–3. 7. 2022; oficiální pořadatel uvádí Plexis, GoOut uvádí Plexisovjanka. Rozpor ponechán, bez sloučení identit.
- Event `00355`: Footfest 2020 + 2021 + 2022 (vol. 16), fotbalové hřiště Želeč u Tábora `00224`, 15.–16. 7. 2022; 30 jmenovaných kapel sjednocených z archivu Darkzin a Festivaly.eu.
- Plexis na Footfestu změněno na confirmed_performed podle individuální gigografie Festivaly.eu; přesný den setu neznámý.
- Fest Pod Parou 2022: Plexis confirmed_performed 28. 7. 2022 ve 23:20, Stage A.
- Přidáno 14 profilů `01051–01064`, venue `00223–00224`, eventy `00354–00355` a source `source_plexis_concert_branch_2022_part11.json`.
- Čítače: band 1064, venue 224, event 355. Produkční import neproveden.


## Plexis – září až listopad 2022

- Fabrika Punk Fest Open Air 2022 (3. 9.) byl ověřen v existujícím eventu `00346`; Plexis již propojeno.
- Doplněny eventy `00356–00364`: Havlíčkův Brod (1. 10.), Teplice (22. 10.), Děčín (27. 10.), Kladno (28. 10.), Jablonec nad Nisou (29. 10.), Sadov (5. 11.), Vrhaveč (11. 11.), Jablunkov (18. 11.) a Frýdek-Místek (19. 11.).
- Nové event-only kapely `01065–01072`: Baron a Veselí Bratři, Zrůdný Allen, Brajgl, Ruined Floor, Lorelai, Heel Turn, Beyond the Styx, Biolit.
- Nová místa `00225–00230`: Le Garage Noir, Auto Da Fé, Woko klub, Klub Sadov, Restaurace U Hošků, Southock Rock Café.
- Všechny nové účasti zůstávají announced, bez nezávislého potvrzení odehraných setů.
- Čítače: band 1072, venue 230, event 364. Produkční import neproveden.


## Plexis – Tři sestry 37 let Open Air 2022

- Event `00365`: Tři sestry 37 let - Open Air 2022, fotbalové hřiště u Erpetu `00231`, Praha, 20.–21. 5. 2022.
- Oficiální pořadatel a Ticketstream uvádějí Plexis v programu; konkrétní den setu zůstává neznámý, účast announced.
- Pořadatel 21. 5. oznámil náhradu Pirates Of The Pubs kapelou Zputnik; Pirates not_performed, Zputnik announced. Ešus zahájil sobotní program v 13:10.
- Čítače: band 1072, venue 231, event 365. Produkční import neproveden.


## Basinfirefest 2022 – zrušené účasti

- Historie festivalu uvádí 15 zrušených vystoupení. Do eventu `00353` doplněno 14 zrušených kapel jako `not_performed`: P.O.D., Steel Panther, Haken, Unleash the Archers, Riverside, Pipes and Pints, Krucipüsk, Walda Gang, Doga, Kurtizány z 25. Avenue, Steel Engraved, Bohemian Metal Rhapsody, N.V.Ú. a Frozen Poppyhead.
- Ferat je v rozporu: historický přehled jej uvádí jako zrušeného, oficiální denní program 25. 5. 2022 jej uvádí ve čtvrtek. Stav ponechán announced.
- Plexis je v historickém line-upu, ale není v oficiálním denním rozpisu; zůstává announced, bez potvrzení odehraného setu.
- Přidáno 8 event-only profilů `01073–01080` a source profil pro seznam zrušených kapel. Čítač band 1080.


## Třetí hrana – Nízká úroveň (2022)

- Z profilu Nízké úrovně `00080` byly připojeny čtyři další eventy mimo koncerty s Plexis: River Fest `00369`, Cidre punk fest `00368`, Kozy Fest `00367`, Punk Loves The Holiday `00366`.
- Nové event-only profily `01081–01089`: Vypitý Lahváče, Deliwery, Brouci na zádech, Problems!, Ty Zmrde!, Piknik, Merlin, Vintage Wine, OnlyToo.
- Nová místa `00232–00235`; Bastard `00856` doplněn na ověřený profil Havířov 1993, heavy metal/hard rock.
- Čítače: band 1089, venue 235, event 369. Produkční import neproveden.


## Plexis – třetí hrana přes SPS: Brno 29. 10. 2022

- Event `00370`: SPS – 30 let jsme v hajzlu tour – Brno, Melodka `00127`, 29. 10. 2022, začátek 20:00.
- Archivní detail uvádí vstupné 300 Kč předprodej / 350 Kč na místě a celý harmonogram: Tragedis `00013` 20:00–21:00, SPS `00024` 21:20–22:20, Nežfaleš `00004` 22:40–23:40, Supertesla `00625` 23:55–00:50.
- Jde o třetí hranu Plexis → Tři sestry 37 let Open Air 2022 → SPS → tato zastávka. Účasti jsou announced; archivní listing s časy není nezávislým potvrzením odehrání.
- Přidán source `source_plexis_concert_branch_2022_part15.json`. Čítače: band 1089, venue 235, event 370. Produkční import neproveden.


## SPS – „30 let jsme v hajzlu“ tour 2022 (2. 12. 2026)

- Zapsáno celé turné jako `00006` se 14 samostatnými zastávkami: `00371` Liberec (7. 10.), `00372` Ostrava (8. 10.), `00373` Plzeň (14. 10.), `00374` Praha (21. 10.), `00375` Aš (22. 10.), `00376` Bratislava (28. 10.), `00370` Brno (29. 10.), `00377` Litoměřice (18. 11.), `00378` České Budějovice (19. 11.), `00379` Klatovy (25. 11.), `00380` Jindřichův Hradec (26. 11.), `00381` Pec pod Sněžkou (3. 12.), `00382` Karlovy Vary (9. 12.) a `00383` Teplice (16. 12.).
- Oficiální web SPS zveřejnil všech 14 plánovaných termínů v říjnovém a listopadovo-prosincovém rozpisu a 15. 12. 2022 potvrdil, že kapela odehrála 14 koncertů. Archiv koncertů SPS uvádí stejné zastávky jako proběhlé; všechny eventy jsou proto `occurred` a SPS má `confirmed_performed`.
- U plzeňské zastávky `00373` je potvrzen také S.N.A.D. `00032`. Zpětná reportáž potvrzuje koncert 14. 10. 2022 v Bílej Medvěd. Darkzin listing uvádí Klub Watt; rozpor je zaznamenán, použito místo potvrzené oficiálním rozpisem a reportáží.
- U teplické zastávky `00383` je zachována změna termínu: oficiální oznámení z 31. 10. uvádělo 10. 12., archiv proběhlých akcí eviduje skutečný termín 16. 12. 2022. Založen je pouze jeden event.
- Nová místa `00236–00241`: Bílej Medvěd, Rock Café, Cihellna, Baronka, KlonDike music club a KNAK. U nových míst nebyly bez spolehlivého zdroje doplňovány adresy ani GPS.
- Přidán source `source_sps_30-let-jsme-v-hajzlu-tour-2022.json`; rozšířen profil SPS `00024`; event `00370` doplněn o `tour_id: 00006`; aktualizovány `_tour.json`, `_index_event_2022.json`, `_index_venue.json` a `_counters.json`.
- Čítače: band 1089, venue 241, event 383, tour 6. Produkční import neproveden.
- Další krok: pokračovat samostatnou koncertní větví SPS; prověřit Ska Punk Night 2022 (2.–3. 9., Pivnice Kufr, Vrchlabí) a další koncertní vazby, neopakovat již zapsané zastávky turné.
