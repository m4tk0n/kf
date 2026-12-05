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


## Krok 50 – Mrtvý miminka: Slunečná, Kladno a Stará Lysá (1984–1985)
- Datum a čas: 2026-12-05 14:46 CET
- Před zahájením načteny metodika, checkpoint, status, counters a WRITE-STATE. Předchozí MCH transakce byla committed a zpětně ověřena. Následný audit odhalil souběžné změny ve větvi Orchestr Bissext a venue 000015 Baráčnická rychta; původní čítače/status proto nebyly aktuální.
- Rešerše: ČT Bigbít (profily Mrtvý miminka, Plexis, Zastávka Mileč, A 64), Punk.cz (retrospektivy Plexis a plzeňského punku, A 64), CzechMusic (Plexis/A 64), Paměť národa (Petr Škabrada), Fobiazine (Stará Lysá 1985), Out of Step/Dokořán (s. 68, pozn. 16) a archiv koncertů Plexis.
- Profil Mrtvých miminek: Praha, 1984–1985; Jan Peterka, Dan Materna, Jiří Mužák a Petr Tůma. Varianty MM, M M a Mrtvá miminka sloučeny jako aliasy jednoho profilu. Dochovaný záznam Záznam ze zkušebny (1984).
- Profilově doplněny také potvrzené návazné kapely: Plexis 000058 (raně Plexis P.M.), Zastávka Mileč 000059 (alias M.P. provoz) a A 64 000060 (rané označení Plastelína). Historie, sestavy a doložená diskografie jsou v description/discography; žádné pole members nebylo přidáno.
- Event 000032: Slunečná, září 1984 – Mrtvý miminka, Plexis, Zastávka Mileč. ČT potvrzuje premiéru MM a derniéru Zastávky; Punk.cz uvádí M M/Plexis/Zastávku. Pronajatý sál není přesně identifikován.
- Event 000033: Kladno, říjen 1984 – A 64, Plexis, Mrtvý miminka. ČT potvrzuje MM na posledním koncertě A 64 v Kladně; přesný den není doložen. Divadelní klub zůstává pouze venue_name, bez venue_id.
- Event 000034: Stará Lysá, rok 1985 – Mrtvý miminka, Plexis, Radegast. Datumové zdroje se rozcházejí (léto; 6. 9.; 7. 9.; 4. 10.), proto zapsán pouze rok. F.P.B. vynecháno z potvrzeného line-upu kvůli rozporu Fobiazine vs. Punk.cz; Test Department byl pouze plánován a nehrál.
- Kolize ID: event 000029–000031 byly souběžně použity v jiné větvi. Dočasné soubory této transakce s těmito ID byly odstraněny; finální eventy mají 000032–000034. ID 000029–000031 jsou výslovně retired v WRITE-STATE. Opraveny indexy CZ 1984/1985. Souběžně existující venue 000015 zahrnuta do čítače.
- Změněné soubory: 4 band profily 000057–000060, 3 eventy 000032–000034, indexy A/M/P/Z a CZ 1984/1985, counters.json, checkpoint README, tento WORK-LOG, REPAIR-LOG, research note mrtvy-miminka-1984-1985.md a následně status.json/WRITE-STATE.
- Read-back: všech 7 nových entit parsuje; soubory odpovídají ID, zdroje jsou vyplněny, band_id vazby vedou na aktivní profily, indexy obsahují každou novou položku právě jednou. Git tree: 60 band, 15 venue, 31 event, 0 tour; bez duplicitních ID. Counters 60/15/34/0 (poslední přidělená ID), status byl po aktualizaci checkpointu zapsán s počty 60/15/31/0.
- Produkční import neproveden. Další větev: IQ:60; poté Igelit & Contingent, Visací zámek a Bon Pari.

## Krok 50 – Orchestr Bissext: první koncert, Javornice a poslední vystoupení
- Datum: 2026-12-05
- Po uzavření recovery transakce Mrtvý miminka byly eventy Orchestru Bissext znovu založeny s novými ID 000035–000037; retired ID 000029–000031 nebyla znovu použita.
- Event 000035: první vystoupení É Ucho Debil Accord Band ve Velichově u Žatce před Vánocemi 1980; přesný den a objekt neznámé.
- Event 000036: koncert v Javornici u Rychnova v lednu 1984; přesný den a sál neznámé.
- Event 000037: poslední koncert Orchestru Bissext dne 13. 6. 1990 v Baráčnické rychtě 000015 v Lounech.
- Všechny tři eventy propojeny s kontinuální identitou Orchestr Bissext / É Ucho Debil Accord Band 000054. Indexy CZ 1980, 1984 a 1990 aktualizovány a read-back ověřen.
- Parník Vokna 1988 zůstává pouze možnou souvislostí s eventem 000002; bez důkazu totožnosti nebyl Orchestr Bissext přidán do line-upu.
- Aktivní katalog: 60 band / 15 venue / 34 event / 0 tour; counters high-water 60/15/37/0. ID 000029–000031 retired. Produkční import neproveden.
