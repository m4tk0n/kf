## Krok 45 – Aktivní zápis Kamenec 1986 a Antirockfest 86
- Datum a čas: 2026-12-05 14:26 CET
- Založeny profily Orchestr Bissext 000054 (dřívější É Ucho Debil Accord Band, jedna identita) a MCH Band 000055. Založeno místo Statek Janka Soldána 000011 a event 000024 Antirockfest 86, rok 1986 bez měsíce a dne kvůli rozporu zdrojů.
- Event 000024 má pět kapelních vazeb: MCH Band 000055 (na akci oznámený jako Extempore; program Gorleben), Posádková hudba Marného Slávy 000043, Orchestr Bissext 000054, Hally Belly 000053 a Křečový žíly 000036; Otakar/Ota Veverka je osoba bez band_id. Vlasta Marek měl přednášku; Gorleben je program/nahrávka, nikoli kapela.
- Event 000021 rozšířen o pět potvrzených kapel z Kamence u Rožnova: Hudební hluch 000031, Hally Belly 000053, Stará dobrá ruční práce 000048, Posádková 000043 a Orchestr Bissext 000054. VONS, ČT Bigbít a USTR podporují, že jde o tentýž event; nový duplicitní event nebyl vytvořen.
- Aktualizovány profily 000031, 000036, 000043, 000048 a 000053. Indexy M/O, CZ venues a CZ 1986 events aktualizovány. Counters rezervovány na 55/11/24/0.
- Read-back nových profilů, venue, eventu 000024, eventu 000021, upravených profilů a indexů prošel. Aktivní Git tree 55 band / 11 venue / 24 event / 0 tour; bez duplicitních ID v rámci typů. Status.json zůstává 53/10/23/0 a čeká na poslední zápis. Produkční import neproveden.




## Krok 46 – Závěrečný read-back Antirockfestu a uzavření transakce
- Datum a čas: 2026-12-05 14:26 CET
- Status.json byl zapsán jako poslední datový soubor. Zpětné načtení potvrzuje completed 55/11/24/0 a shodu s counters.json 55/11/24/0.
- Finální aktivní Git tree: 55 band / 11 venue / 24 event / 0 tour; žádné duplicitní ID v rámci typů.
- Read-back potvrdil Orchestr Bissext 000054, MCH Band 000055, Statek Janka Soldána 000011, Antirockfest 000024, rozšířený event 000021, profily 000031/000036/000043/000048/000053 a indexy M/O, CZ venue a CZ 1986 events.
- Event 000021 má pět unikátních kapelních vazeb; event 000024 má pět unikátních band_id a osobu Otakara Veverku bez band_id. Datum Antirockfestu zůstává pouze rok 1986; žádný přesný den nebyl domyšlen.
- WRITE-STATE bude uzavřen jako committed po závěrečném ověření journalu. Produkční import neproveden.



## Krok 47 – MCH Band: Gorleben a zahraniční koncertní větev
- Datum a čas: 2026-12-05 14:31 CET
- Audit před pokračováním: poslední transakce antirockfest-86-kamenec-1986-20261205-27 je committed; counters/status 55/11/24/0; aktivní tree 55 band / 11 venue / 24 event; bez duplicitních ID. Volná aktivní ID: band 000056, venues 000012–000014, events 000025–000028. MCH Band 000055 je již aktivní, profil má 6 zdrojů.
- MCH Band archiv a fotografický archiv: premiéra programu Gorleben 13. 9. 1985 v Kulturním středisku Opatov (Praha); derniéra programu 6. 12. 1986 v Martině. Uni článek MCH Band 1985–1987 potvrzuje premiéru a programovou historii.
- Festival nezávislé české a slovenské kultury ve Wrocławi probíhal 3.–5. 11. 1989; MCH Band a Šanov 1 vystoupily 5. 11. v sále Vysoké školy uměleckoprůmyslové, s Adamem Michnikem. MCH archiv přímo uvádí oba soubory.
- Permutant ’89 – Festival for performance, experimental music and video: MCH Band poprvé na Západě, Den Grå Hal, Christiania, København, 2. 12. 1989.
- Šanov 1: aktivní profil v katalogu chybí; ČT Bigbít a CzechMusic potvrzují vznik v Teplicích v září 1987, zakládající sestavu a diskografii. Veřejný webový indexový dotaz site:ebadatelna.cz na „Šanov 1“ nepřinesl jednoznačný výsledek; přímé eBadatelna/fulltext zůstávají otevřené.
- Gorleben je program/nahrávka MCH Bandu, ne samostatná kapela. MCH Band vystupoval na Antirockfestu 86 jako Extempore; to není další kapela.
- Zatím žádné katalogové entity, indexy ani counters nebyly změněny. Produkční import neproveden.


## Krok 48 – Uzavření MCH Band / Gorleben / zahraniční síť
- Datum a čas: 2026-12-05 14:43 CET
- Před zápisem ověřen Git strom: 56 band, 14 venue, 28 event, 0 tour; žádné duplicitní aktivní ID v rámci typů. Counters 56/14/28/0; status byl dosud 55/11/24/0 a čekal na finální zápis po připravené transakci MCH.
- Dokončena transakce `mch-band-gorleben-and-international-1985-1989-20261205-28`: Šanov 1 000056; venues 000012 Kulturní středisko Opatov, 000013 Sál Vysoké školy uměleckoprůmyslové ve Wrocławi, 000014 Den Grå Hal; events 000025 premiéra Gorlebenu, 000026 derniéra Gorlebenu, 000027 Festival nezávislé české a slovenské kultury ve Wrocławi, 000028 Permutant ’89.
- Event 000025: MCH Band 000055, Praha, 13. 9. 1985, KS Opatov 000012. Event 000026: MCH Band 000055, Martin, 6. 12. 1986, venue neznámé. Event 000027: MCH Band 000055 + Šanov 1 000056, Wrocław, 5. 11. 1989, venue 000013; festival probíhal 3.–5. 11. Event 000028: MCH Band 000055, Den Grå Hal 000014, København, 2. 12. 1989.
- Indexy CZ/S kapel, CZ/PL/DK míst a CZ 1985, SK 1986, PL 1989 a DK 1989 akcí aktualizovány/vytvořeny. Read-back nových eventů a indexů prošel; každý nový index má unikátní ID.
- Gorleben zůstává program/nahrávka MCH Bandu, Extempore jednorázové označení téže kapely; žádný duplicitní band profil nevznikl. Zahraniční místa jsou evidována jen kvůli přímým vazbám na české kapely.
- Současný katalog: 56/14/28/0. Produkční import neproveden.
- Další větev: Orchestr Bissext 000054 / É Ucho Debil Accord Band; následně Hally Belly 000053, Stará dobrá ruční práce 000048, Posádková 000043 a Křečové žíly 000036.

## Krok 49 – Mrtvý miminka 1984–1985 a oprava kolize ID; rozšíření Orchestr Bissext
- Datum: 2026-12-05
- Před zápisem ověřen Git strom, poslední commit a stav journalu. Souběžná transakce Mrtvý miminka měla rezervována ID 000029–000031, zatímco paralelní větev Orchestr Bissext již tato čísla použila. Kolize byla odhalena před uzavřením transakce; žádný existující band ani venue nebyl přepsán.
- Nové profily: Mrtvý miminka 000057, Plexis 000058, Zastávka Mileč 000059, A 64 000060. Nové eventy byly přečíslovány na 000032 Slunečná, 000033 Kladno a 000034 Stará Lysá. Původní ID 000029–000031 jsou retired a nesmějí být znovu použita.
- Indexy kapel A/M/P/Z a eventů CZ 1984/1985 aktualizovány; indexy 1984 a 1985 obsahují eventy 000032–000034 bez duplicitních položek. Staré duplicitní event soubory 000029–000031 byly odstraněny.
- Paralelně rozšířen profil Orchestr Bissext 000054: první vystoupení ve Velichově před Vánocemi 1980, Javornice leden 1984, 7 koncertů od roku 1983 pod názvem É Ucho, 16 koncertů do listopadu 1989 pod názvem Orchestr Bissext a poslední koncert 13. 6. 1990 v Baráčnické rychtě v Lounech.
- Založeno venue 000015 Baráčnická rychta; adresa zůstává null. Eventy Orchestru Bissext původně rezervované jako 000029–000031 byly odstraněny kvůli kolizi; znovu budou založeny až po uzavření současné transakce s ID 000035–000037.
- Event 000002 (Chromkův pražský parník 1988) doplněn o USTR fotografický popisek Orchestru Bissext na parníku Vokna. Totožnost akce není potvrzena a line-up zůstává prázdný.
- Aktuální aktivní počty po dokončení recovery: 60 band / 15 venue / 31 event / 0 tour; counters high-water 60/15/34/0. Produkční import neproveden.
