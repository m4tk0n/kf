## Krok 35 – Pětihopová rešerše sítě Hrádek 05/1988
- Datum: 2026-12-05
- Záměr: rozšířit event 000020 přes pět a více ověřených vazeb a připravit úplné profily všech identifikovaných účinkujících.
- Provedeno: ověřena primární historie Našrotu a nezávislé profily ČT Bigbít pro Našrot, Gumovej Knedlík, Kmitací Adaptér/N.V.Ú., Záři, Hudební hluch a Naše žití visí na vlásku; doplněna akademická práce UHK, Česká hudební databáze N.V.Ú., Memory of Nations (EN) a obecní web Hrádku.
- Potvrzené vazby: event 000020 → Nátěrová hmota 000029; event → Našrot (první koncert); event → Gumovej Knedlík (zkušební set s Jouzou); event → Kmitací Adaptér/N.V.Ú. (jedna identita v přejmenování); event → Záře (Hrádek č. 3, květen). Primární archiv dále uvádí Hudební hluch a Naše žití visí na vlásku.
- Negativní/nejisté nálezy: Křečový žíly byly očekávány, ale nedorazily; nesmějí být vedeny jako performed. Naše žití má poslední koncert v Hrádku u Nechanic při Robertově svatbě, ale ČT neuvádí měsíc; květnové zařazení stojí na primárním seznamu Našrotu. Našrot uvádí Hrádek u Hořic, ČT Hrádek u Nechanic; přesný objekt není znám.
- ABS: veřejné vyhledávání s omezením na ebadatelna.cz nevrátilo konkrétní záznamy, ale přímé fulltextové dotazy, rejstříky a sousední inventární jednotky nebyly prohledány. Není to negativní archivní výsledek; individuální rešerše šesti kapel zůstává povinným dalším krokem.
- Zahraniční rešerše: anglický Memory of Nations potvrzuje jinou – prosincovou 1988 – akci Našrotu v Hrádku; polské a německé přesné dotazy nepřinesly nezávislý relevantní pramen.
- Změněné soubory: nový `naterova-hmota-hradek-1988-network.md`, checkpoint README a WORK-LOG. Žádné nové entity, ID, indexy, čítače ani produkční změny.
- Ověření: WRITE-STATE zůstává `committed` pro event 000020; active counters/status 29/9/20/0. Šest dalších kapel zůstává v lineup_note bez band_id do dokončení ABS a identity kontroly.


## Krok 36 – ABS: rozlišení možného homonyma Pavla Doležala
- Datum: 2026-12-05
- Záměr: prověřit osoby spojené s novými kapelami v oficiálních evidencích ABS a nepřipsat archivní záznam nesprávnému člověku.
- Provedeno: vyhledávání na oficiální doméně ABS a kontrola přepisu PDF `APOPCB_2.pdf`, str. 114, „Evidenční kniha archivovaných svazků“. Záznam obsahuje Pavla Doležala, datum narození 16. 10. 1966, krycí jméno KAMIL a organizační údaj S1, III/3. Další veřejné PDF výsledky ukázaly i jiné osoby stejného jména.
- Rozhodnutí: nelze potvrdit, že jde o kytaristu Pavla „Pafku“ Doležala z Kmitacího Adaptéru/N.V.Ú.; hudební zdroje neuvádějí datum narození. Záznam ani krycí jméno KAMIL se proto s hudebníkem nespojují. Samotný archivní záznam není důkazem spolupráce ani viny.
- Neúspěšné/otevřené hledání: dotazy na Petra Hrabalika, Jiřího Dvořáka, Josefa Bártu, Štěpána Málka a Pavla Bivoje Leiera nepřinesly jednoznačnou identifikaci. Přímý fulltext eBadatelny, rejstříky a sousední inventární jednotky nebyly prohledány; nejde o negativní výsledek ABS.
- Změněné soubory: `naterova-hmota-hradek-1988-network.md`, checkpoint README a WORK-LOG. Žádné entity, ID, indexy, counters ani produkční data nebyly změněny.
- Ověření: nález je popsán s přesným typem pramene a URL; identita hudebníka zůstává otevřená, žádná archivní vazba nebyla přidána do profilu kapely.


## Krok 37 – Strukturovaný line-up Hrádku a síť Hudebního hluchu
- Datum: 2026-12-05
- Záměr: dokončit ověřený line-up Hrádku v květnu 1988, doplnit profily účinkujících a rozšířit síť o doloženou produkci Hudebního hluchu v Rožnově 1986.
- Vytvořeny profily: Gumovej Knedlík 000030, Hudební hluch 000031, Kmitací Adapter/N.V.Ú. 000032, Našrot 000033, Naše žití visí na vlásku 000034, Záře 000035, Křečový žíly 000036 a Maama 000037. Každý profil obsahuje dostupnou historii, sestavy v popisu, diskografii a inline zdroje. Kmitací Adapter a N.V.Ú. jsou jedna identita; Křečový žíly se do line-upu Hrádku nepřidávají.
- Event 000020 rozšířen na sedm potvrzených účinkujících (Nátěrová hmota 000029 a nových šest profilů 000030–000035). Pořadí zůstává null. Přesná lokalizace byla normalizována na Hrádek u Nechanic podle více profilů ČT Bigbít; původní varianta Našrotu „Hrádek u Hořic“ je zachována v poznámce a source. Soubor přejmenován na 1988-05-xx_000020_undergroundova-akce.json; index CZ 1988 aktualizován, stará cesta odstraněna.
- Založen event 000021 – koncert Hudebního hluchu v Rožnově pod Radhoštěm, rok 1986, datum 1986-xx-xx, venue_id=null. Primární zdroj InfoCh 17/1987 uvádí rožnovskou produkci a následné výstrahy/předvolání; trestní stíhání zahájeno nebylo.
- Historické propojení: Našrot vznikl z personálního okruhu Křečových žil; Gumovej Knedlík sdílí Jouzu s KŽ a Našrotem; Maama je předchozí komunitní centrum/personální zdroj KŽ. Tyto vazby jsou popsány v profilech, nikoli chybně modelovány jako event attendance.
- ABS: Jiří Rakaš (9. 3. 1962, LEDŮ I.) a Pavel Doležal (16. 10. 1966, KAMIL) jsou pouze neověření kandidáti z veřejných registrů. Žádná archivní identita nebyla přiřazena hudebníkovi; záznamy nejsou důkazem spolupráce s StB. Přímý fulltext eBadatelny zůstává otevřen.
- Ověření: aktivní strom má 37 band, 9 venue a 21 event; žádné duplicitní ID. Nové indexy G/H/K/M/N/Z a event indexy 1986/1988 obsahují příslušné záznamy; stará cesta eventu 000020 neexistuje a nová existuje. Counters/status 37/9/21/0; status.json byl aktualizován jako poslední datový soubor po read-backu.
- Změněné soubory: osm band JSON, dva event JSON (jeden nový, jeden přejmenovaný/rozšířený), šest band indexů, dva event indexy, counters, checkpoint, WORK-LOG a REPAIR-LOG. Žádné nové venue ID. Produkční import neproveden.


## Krok 38 – Finální read-back, zdrojové URL a opravy profilu
- Datum: 2026-12-05
- Provedeno: znovu načteno všech osm nových band profilů, event 000020 a 000021, indexy G/H/K/M/N/Z a event indexy 1986/1988, counters, status a dokumentace. Všechny entity parsují jako JSON, identity_id odpovídá ID, line-up eventu 000020 odkazuje na existující profily a event 000021 na Hudební hluch 000031.
- Opraveny URL ČT Bigbít pro Hudební hluch, Naše žití a Maamu na kanonické cesty s /ceskoslovensko/. Profil Maamy doplněn o skutečnost, že nikdy veřejně nekoncertovala a její „koncerty“ byly zvukové happeningy. Profil Našrotu zpřesněn: kapelu založili Hraboš a Martha v březnu 1988, Jouza se připojil zhruba o měsíc později; doplněna diskografie do roku 2000. Profil Záře doplněn o Hrádek č. 1 (1985) a č. 2 (1986).
- Kontrola katalogu: aktivní strom 37 band / 9 venue / 21 event; žádné duplicitní aktivní ID. Event 000020 má sedm potvrzených účinkujících, Hrádek u Nechanic; stará cesta s variantou Hrádek u Hořic odstraněna. Event 000021 je pouze roční záznam z Rožnova, bez vymyšleného dne či venue.
- Counters a status se shodují: band=37, venue=9, event=21, tour=0. Status.json byl zapsán až po validaci ostatních souborů. WRITE-STATE byl po závěrečném read-backu uzavřen jako committed. Produkční import neproveden.

## Krok 39 – Jankova svatba v aktivním staging katalogu
- Datum: 2026-12-05
- Audit před zápisem: poslední commit před novou transakcí byl 81f7dc14ce42097f4687ec20f0ec79f0b4d0ca0e; předchozí WRITE-STATE byl committed; counters/status 37/9/21/0; cílová ID 000038–000047, venue 000010 a event 000022 nebyla obsazena. Legacy zdrojové ID 000859 a 000901–000906 nebyla použita.
- Založeno deset profilů 000038–000047, místo 000010 Kulturní dům Obědná a event 000022 Jankova svatba, 25. 1. 1986. Devět potvrzených účinkujících podle Paměti národa; pořadí není billing. Krokodýlova skupina je alias Brix Bar Bandu. Adolf Morgenstern zůstává v line-upu bez band_id kvůli neověřené identitě s dolnokounickou skupinou.
- Františkův odpočinek 000040 a Hudba pod psa 000041 jsou částečné profily z katalogu INFOCH 4/1987; nejsou přidány do potvrzeného line-upu. Varianty Hudební sluch a Přísidents nejsou zakládány jako duplicitní kapely.
- ABS AKR 36, jednotka 1539, přímo ověřena v PDF: regest uvádí jiný seznam kapel z Obědného v roce 1986 bez data a názvu akce. Není sloučena s Jankovou svatbou. Individuální veřejné dotazy na ABS provedeny; přímé fulltextové prohledání eBadatelny zůstává otevřené. Z inventáře se nevyvozuje spolupráce s StB.
- Zdroje: Paměť národa, Spodní proudy SPL 038-2, INFOCH 4/1987, ČT Bigbít, Našrot a ABS AKR 36. Aktualizován také profil Hudebního hluchu o dobový přepis „Hudební sluch“.
- Změněné soubory: 10 band JSON, 1 venue JSON, 1 event JSON, 8 band indexů (včetně nového A), venue index CZ, event index CZ 1986, counters, profil Hudebního hluchu, výzkumný dossier, checkpoint, WORK-LOG a REPAIR-LOG. Status.json bude zapsán jako poslední datový soubor po read-backu.
- Nový stav po zápisu: counters 47/10/22/0. Produkční import neproveden.
- Další větev: samostatná svatba Romana Moravce v Obědném 8. 11. 1986 a možné další koncerty v Obědném; porovnat s ABS jednotkou 1539 bez předčasného sloučení.
