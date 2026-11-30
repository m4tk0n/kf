# Propojený seed K&F

Všechny katalogové návrhy akcí, kapel, míst a turné jsou ve stavu `pending`; nejsou publikované. U zdrojů pole `status` vyjadřuje ověření zdroje.

## Soubory

- `events.json` – akce, jejich vystoupení, vazby na místa, kapely a turné
- `bands.json` – kapely včetně zpětných vazeb na akce a turné
- `venues.json` – místa včetně zpětných vazeb na akce
- `tours.json` – turné a vazby na zastávky a kapely
- `sources.json` – zdroje, na které odkazují ostatní záznamy
- `status.json` – rozsah sběru, počty a výsledek kontroly integrity

## SQL seed do databázové fronty

Při čisté instalaci se připravené záznamy vloží do tabulky `pending` soubory v `install/sql/seed/`. Textové hodnoty a celý původní JSON payload jsou v SQL zakódované Base64 a převáděné pomocí MySQL `FROM_BASE64()` do UTF-8. Plný původní záznam se ukládá do `pending.payload`; návrhy se nevkládají do katalogových tabulek. SQL soubory se spouštějí pouze při instalaci / opětovném spuštění instalátoru, nikoli běžným FTP deployem.

## Propojení

Vazby používají stabilní textová ID: akce → místa, vystoupení → kapely, akce → turné, turné → zastávky a kapely. Neznámé vazby zůstávají prázdné nebo `null`; nevytvářejí se odhadem.

## Stav kontroly k 30. 11. 2026



## Turné

- PUNKROCK ON THE ROAD – TOUR 2026: 12 zastávek, 14. 2.–17. 4., čtyři kapely.
- Ať je na co vzpomínat tour 2026: sedm zastávek VISION DAYS, 27. 11.–19. 12.
- Punkrock X-MAS 2026: dvě zastávky, 11.–12. 12.
- Další doložená turné zůstávají samostatnými nadřazenými záznamy.

## Cena, plakát a logo

- **Akce:** volitelné pole `price` obsahuje ověřené cenové hladiny s měnou; pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.


## Rozšíření katalogu kapel a míst – 30. 11. 2026

- Podle koncertního archivu Punkgen 2026 bylo přidáno 140 nových kapel s výslovně uvedeným státem původu.
- Přidáno 34 nových klubů a míst s doloženým názvem a městem.
- U nových kapel zatím nejsou doplňovány žánry ani domovská města bez dalšího ověření.
- U nových míst zůstává přesná adresa a GPS prázdná, dokud nebudou ověřeny.
- Vazby na konkrétní akce a vystoupení se doplní v další fázi po dokončení katalogu.

- Po rozšíření katalogu bylo doplněno 18 jednoznačných vazeb akcí na místa a 5 vazeb vystoupení na kapely.

## Další rozšíření katalogu – Punkgen 2024 a 2025

- Přidáno 108 dalších kapel s výslovně uvedeným státem původu.
- Přidáno 22 dalších míst s doloženým názvem a městem.
- Přesné adresy, domovská města kapel a žánry zůstávají prázdné, dokud nejsou ověřeny samostatným zdrojem.


## Ověřené doplnění katalogu – 30. 11. 2026

- **SEKTOR 20,0** – slovenská punk/hardcore/metal kapela ze Žiliny, aktivní od srpna 2012; profil Bandzone potvrzuje původ, žánrové vlivy a sestavu.
- **MEKENZY** – slovenská punk/powerviolence kapela z Trnavy; profil GoOut, Bandcamp a koncertní záznam potvrzují žánr, oficiální odkaz a město.
- **Hospoda Santov** – Malá Bystřice 148, 756 27; oficiální web potvrzuje adresu, telefon a web, Darkzin doplňuje GPS a koncertní historii.
- Všechny tři záznamy jsou `pending`; nebyly měněny existující katalogové záznamy ani produkční data. Instalační SQL seed je nutné znovu vygenerovat z aktuálních JSON.


## Doplnění profilů kapel – 30. 11. 2026

- **HORY** – doplněno město Olomouc, žánry post-punk/punk/hardcore punk a oficiální Bandcamp s demem 2026.
- **NIČITEĽ** – doplněno město Spišská Nová Ves, žánry crust/sludge/hardcore/blackened a oficiální Bandcamp; údaje o vzniku a sestavě ověřeny profilem Hradby Samoty a rozhovorem Radio Wave.
- Všechny změny doplňují dosud prázdná pole; oba záznamy zůstávají `pending`.


## Kompletní sestavy Brněnecfestu a Festu Pod Parou – 30. 11. 2026

- Porovnány archivní sestavy Brněnecfestu 2022, 2023, 2024, 2025 a 2026 a Festu Pod Parou 2023, 2024 a 2025 s existujícím katalogem kapel.
- Doplněno 57 nových kapelních profilů; 2 již existujících profilů získalo další vazby na festivalové zdroje.
- U kapel, kde archiv uvádí stát původu, byl zapsán ISO2 kód. U ostatních zůstává země, město, žánry a URL nevyplněné do samostatného ověření.
- Zrušená kapela Wisdom in Chains (Pod Parou 2024) nebyla přidána jako vystupující, protože byla před festivalem nahrazena Visacím zámkem.
- Všechny nové záznamy zůstávají pending. Akce ani jejich vystoupení nebyly touto katalogovou vlnou automaticky zakládány; propojení na konkrétní ročníky bude ověřeno v navazujícím kroku.
- Zdroje sestav: Darkzin archivy Brněnecfestu 2022–2026 a Pod Parou 2023–2024; oficiální program Pod Parou 2025.

## Koncertní průzkum – Klub 007 Strahov a koncertní archiv Jakofakt? – 30. 11. 2026

- Prošel jsem oficiální program Klubu 007 Strahov od listopadu 2026 do ledna 2027 a archiv koncertů Jakofakt? za roky 2022–2026.
- Zapsáno 52 nových koncertních záznamů: 24 koncertů Klubu 007 Strahov a 28 koncertů z archivu Jakofakt?. Záznamy obsahují doložené datum, město, místo, sestavu a vazby na známé kapely.
- Doplněno 67 nových kapelních záznamů z koncertních sestav. U zahraničních kapel je záznam přidán jen tehdy, když zdroj dokládá společný koncert s českou nebo slovenskou kapelou.
- Doplněno 15 nových míst. U šesti míst byly následně ověřeny adresy: Pohoda Club Sedlčany, Rockle České Budějovice, Hostinec U Králů Mirotice, U Vodníka Třeboň, Vildův mlýn Jistebnice a Hostinec U Štálichů Čížová.
- U dalších míst zůstává adresa prázdná, pokud ji zdroje nepotvrdily. Historické a současné provozovny se vedou odděleně.
- Všechny nové akce, kapely a místa zůstávají `pending`; produkční katalog nebyl měněn.
- Po této vlně: **2 050 akcí, 538 kapel, 592 míst a 603 zdrojů**. SQL seed 70–74 je nutné znovu vygenerovat z aktuálních JSON.
- Hlavní zdroje: oficiální program [Klubu 007 Strahov](https://klub007strahov.cz/program/), [koncertní archiv Jakofakt?](https://www.jakofaktkapela.cz/koncerty/), profily kapel a ověřené kontaktní stránky míst.


## Rekurzivní koncertní síť – 30. 11. 2026

- Rozšířeny pracovní archivy kapel STOPIF, DAVOVÁ PSYCHÓZA, SLOBODNÁ EURÓPA, INSEMINAČNÍ STANICE a ZUBY NEHTY; podrobnosti a odkazy na soubory jsou v `research/artist-network/README.md`.
- Přidáno 91 řádků koncertních záznamů v samostatných kapelních archivech, 90 unikátních ID akcí. Sdílený záznam Subzero je záměrně veden v archivech Davové Psychózy a Zuby nehty.
- Každá akce má `band_ids` a `venue_id` tam, kde je místo známo. Kontrola: 192 vazeb na kapely, 90 vazeb na místa, žádná chybějící cílová ID.
- Centrální katalog po doplnění: 592 kapel, 635 míst a 692 zdrojů. Přibylo 21 kapel, 38 míst a 19 zdrojů.
- Všechny nové záznamy zůstávají `pending`. Samostatné kapelní archivy zatím nejsou sloučeny do centrálního `events.json`; před generováním instalačního SQL je nutné provést deduplikaci a sloučení.

## Rozšíření přes Fajront – 30. 11. 2026

- Z Davové Psychózy přes společný koncert 1. 11. 2025 na Záhradě CNK pokračuje další větev k FAJRONTu (Banská Bystrica).
- Přidán samostatný profil FAJRONT a 13 koncertů z let 2025–2026 z jeho Bandzone archivu; zapsáno 50 vazeb na kapely a 12 vazeb na místa.
- Doplněny další kapely nalezené v line-upech; u kandidátů bez samostatného potvrzení původu zůstává `country_code: null` a `status: pending`.
- Aktuální centrální katalog: 606 kapel, 639 míst a 693 zdrojů. Produkční katalog nebyl měněn.

- Další rozšíření Fajrontu: doplněno dalších 34 koncertů z let 2020–2024; samostatný archiv Fajrontu nyní obsahuje 47 záznamů za roky 2020–2026.
- Nově objevené kapely a místa byly doplněny do centrálních katalogů; vazby na existující ID jsou ověřené.

- Další větev z Fajrontu: Dáša Fon Fľaša (Žilina) – 14 vybraných akcí z koncertního archivu 2020; archiv uvádí 42 akcí za tento rok, zbývající záznamy a roky 2021–2023 čekají na vytěžení.
- Pivnica (Banská Bystrica) – doplněn profil, diskografie a doložená společná akce s Fajrontem a Sicherhatesystem 18. 9. 2026 v Noise baru.


## Koncertní síť 2026 – sloučení do centrálního seedu (30. 11. 2026)
- Do centrálního `events.json` bylo doplněno 54 nových akcí z výzkumné sítě. Šest dalších záznamů už existovalo a bylo obohaceno bez vytváření duplicit.
- U Zimního Jakofakt mini FESTu byl opraven název Benjaming's Clan a doplněn časový program všech šesti kapel. U St. Patrick's Party v Písku bylo sjednoceno stabilní ID a doplněn další zdroj.
- Aktuální centrální počty: **2 104 akcí (363 v roce 2026), 792 kapel, 685 míst, 843 zdrojů a 20 turné**. Všechny záznamy zůstávají `pending`.
- Instalační SQL seed 70–74 nebyl regenerován a je označen jako zastaralý. Produkční katalog ani databáze nebyly změněny.


## Další koncertní větev PUNKGEN 2026 (30. 11. 2026)
- Doplněno 11 nových koncertů: Ružomberok, Bardejov, Poprad, Bratislava, Košice, Prešov, Banská Bystrica a Olomouc. Zahrnuty jsou koncerty PUNKREAS, DF, ZLOČIN, MY O VLKOCH, DIMENZIA X a jejich spoluúčinkujících.
- Záznam My o Vlkoch / Interpunkce / Komplex viny / Rozruch / Kurare v Brně 18. 4. byl rozpoznán jako již existující akce `punkgen-2026-brno-04-18`; duplicitní ID bylo sjednoceno.
- Centrální katalog nyní obsahuje **2 115 akcí (374 v roce 2026), 792 kapel, 685 míst a 844 zdrojů**. Vše pending; SQL seed nebyl regenerován a produkce nebyla změněna.


## Další koncerty a festivaly 2026 – čtvrtá aktualizace (30. 11. 2026)
- Doplněno pět nových centrálních akcí: Zatrest Fest, Sitňan na Werandě, Sitňan v Mariatchi, Punkreas / Odpad / Sistem Error a Cestujúci Punk Island vol. 2. U tří dříve evidovaných akcí (Hřebejkárna, Bučovice, MACHI 50) byly doplněny další zdroje a časy.
- Přidán profil PANKHART (SK, punk rock, Šurany) s ověřením z rozhovoru Angelusfest.
- Aktuální centrální počty: **2 120 akcí (379 v roce 2026), 801 kapel, 693 míst, 880 zdrojů a 22 turné**. Vše pending; SQL seed nebyl regenerován a produkce nebyla změněna.


## Rekurzivní doplnění přes The Fialky – 30. 11. 2026

- Z oficiálního archivu The Fialky a souvisejících profilových zdrojů byly rozpracovány dva již evidované koncertní uzly: Summer Punk Party ve Volyni (15. 8. 2026) a Starák Fest v Říčanech u Prahy (14. 8. 2026).
- Doplněno 14 nových profilů: H2O, Rat Boy, Krav Boca, Mad Rabbits, Hopes, ravebombs, Skyline, Skarface, Elektrïck Mann, United Flavour, MoveBreakers, Discoballs, Krang a The Shifty Grifts.
- U osmi již existujících profilů (The Drowns, Rabies, Bez Šance, Znouzectnost, Fail Together, Zputnik, !V.V.Ú. a Kohout Plaší Smrt) byly doplněny zpětné vazby na odpovídající akci.
- Zahraniční účinkující jsou evidováni pouze jako účastníci českých akcí; jejich samostatná koncertní historie se nerozšiřuje. U českých prioritních kapel bude následovat další rekurze.
- Katalogy po zápisu: 2120 akcí, 882 kapel, 710 míst, 948 zdrojů a 22 turné. Vše pending; produkční databáze, centrální event katalog i instalační SQL nebyly touto dávkou změněny.


- Doplněna zpětná vazba místa Koupaliště Volyně na akci Summer Punk Party a nové pracovní místo Staré koupaliště v Říčanech u Prahy (bez adresy, protože nebyla ověřena). Aktuální katalogy: 2 120 akcí, 882 kapel, 710 míst, 948 zdrojů a 22 turné.


## Rekurzivní větev Hopes – koncerty 2026 (30. 11. 2026)

- Do pracovního archivu events-2026-known-bands.json přidány tři doložené koncerty: 24. 1. Plzeň (Boost, Curselife, Hopes, Thotal), 27. 2. České Budějovice (Hopes, Krang, YI, Last Encounter) a 28. 2. Brno (Hopes, Krang, Hyacinth, Incriminate, Kölmo, YI).
- Do bands.json doplněno 7 profilů: Boost, Curselife, Thotal, Hyacinth, Kölmo, YI a Last Encounter. Existující profil Incriminate doplněn o město Lučenec.
- Nové koncerty zůstávají v pracovním výzkumném archivu; centrální events.json nebyl měněn. Místa jsou již v katalogu, doplněny pouze zdrojové vazby.
- Aktuální centrální počty: 2 120 akcí, 889 kapel, 710 míst, 961 zdrojů a 22 turné. Produkční data ani SQL seed nebyly změněny.


## Rekurzivní větev Hyacinth – archiv 2021–2026 (30. 11. 2026)

- Z archivu Plzeňské hudby bylo převzato 13 koncertních a festivalových uzlů v letech 2021–2026, včetně kompletních sestav u pěti festivalů.
- Doplněno 43 nových profilů účinkujících. U jmen bez samostatně ověřeného profilu zůstávají původ, město a žánry prázdné; záznamy jsou pending.
- Doplněno 8 míst: Zkušebna Roudná, New MōōVEMENT, Družba, Černý kafe, Dům Exodus, Chatová osada Luh, Muzeum Českého lesa a Soutok řek Radbuzy a Mže. Přesná adresa je vyplněna pouze u Zkušebny Roudná.
- Aktuální centrální počty: 2 120 akcí, 932 kapel, 718 míst, 970 zdrojů a 22 turné. Těchto 13 akcí zůstává v pracovním archivu; centrální events.json nebyl měněn.


## Rekurzivní větev Eat Me Fresh / The Dropp – 2024–2026 (30. 11. 2026)

- Z archivu Eat Me Fresh byly doplněny čtyři nové koncertní uzly (12. 8. 2024, 5. 9. 2025, 25. 10. 2025 a 30. 4. 2026). Sdílené akce z archivu Hyacinth nebyly opakovány.
- Z archivu The Dropp bylo doplněno pět koncertů v roce 2026 (17. 1., 19. 6., 13. 9., 31. 10. a 5. 11.). U všech jsou zapsány kompletní zveřejněné sestavy a časy začátků.
- Doplněno 16 nových profilů: Layback, Silica, The Dropp, Thursday Therapy, Repressed, Wrecked Culture, Libido Challenge, Object, Something Like, Looks Like Hell, Don Gatto, Infarkt, Zvýšený riziko, Bellatrix, Inner Perception a Post omnes. River House byl doplněn o profilový zdroj, Liberec a žánr grunge.
- Přidána 3 místa: Kurty (Tachov), Sportovní hala (Tachov) a Hospoda Tachovská (Plzeň). Přesné adresy nebyly zdroji doloženy.
- Aktuální centrální počty: 2 120 akcí, 948 kapel, 721 míst, 977 zdrojů a 22 turné. Devět akcí zůstává v pracovních archivech; centrální events.json nebyl měněn.


## Rekurzivní větev Infarkt – 2025–2026 (30. 11. 2026)

- Z archivu Infarkt byly doplněny tři nové koncerty: 21. 11. 2025 Parlament Club, 23. 5. 2026 Hospoda Tachovská a 6. 6. 2026 Letní scéna v Hlohové. Koncert 31. 10. 2026 nebyl opakován, protože už je v archivu The Dropp.
- Ověřeno deset profilů: Libido Challenge, Object, Something Like, Looks Like Hell, Don Gatto, Infarkt, Zvýšený riziko, Bellatrix, Inner Perception a Post omnes. Doplněny města, země, žánry a profilové zdroje.
- Doplněny dva nové profily účinkujících: Diverze a Bohužel. Přidáno místo Letní scéna (Hlohová).
- Aktuální centrální počty: 950 kapel, 722 míst, 987 zdrojů; centrálních akcí zůstává 2 120. Tři akce zůstávají v pracovním archivu.
