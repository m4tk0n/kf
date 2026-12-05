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


## Krok 40 – Oddělení druhé svatby v Obědném a předběžný line-up
- Datum: 2026-12-05
- Zdroje: Klikotoč Records „Dnes v Obědné je svatba“, Paměť národa – Antonín Mikšík, Spodní proudy a ČT Bigbít.
- Potvrzena samostatná svatba Romana Moravce v Kulturním domě Obědná dne 8. 11. 1986; Antonín Mikšík ji výslovně označuje jako druhou událost po Jankově svatbě a potvrzuje policejní zásah.
- Klikotoč uvádí sedm účinkujících: Řeřicha, Krokodýl, Zlínská dlažba, Stará dobrá ruční práce, Absolutní bezedno, Elektrická svině a Duševní otřes. Event 000023 ani nové profily zatím nevytvořeny; identity je třeba prověřit.
- ČT Bigbít potvrzuje také policejně rozehnaný koncert Hally Belly v Obědném, ale bez data; Hally Belly nejsou v line-upu Klikotoče, účast na svatbě Romana Moravce není potvrzena.
- ABS AKR 36, jednotka 1539, uvádí pro Obědné v roce 1986 odlišný seznam kapel bez data a názvu akce. Není sloučen ani s Jankovou svatbou, ani se svatbou Romana Moravce.
- Krokodýl není automaticky propojen s Brix Bar Bandem 000039; Řeřicha a vztah názvů Duševní otřes / Duševní deprese – Otřes / Otřes zůstávají nevyřešeny.
- Aktivní katalog se nemění: 47 kapel, 10 míst, 22 akcí, 0 turné. Žádné nové ID. Produkční import neproveden.

## Krok 41 – Ověření line-upu svatby Romana Moravce a oprava předběžného závěru
- Datum a čas: 2026-12-05 14:11 CET
- Povinný audit před pokračováním: poslední Git commit 82936731d3be9a07a62f544684ee9324b647c92e; WRITE-STATE committed; counters/status 47/10/22/0. Aktivní Git tree: 47 band, 10 venue, 22 event; ID v aktivních názvech souborů jedinečná. Band indexy obsahují 47 položek bez duplicit uvnitř typu; roční event indexy 22 položek; venue indexy 10. Kontrola všech 22 event souborů potvrdila unikátní event ID. Žádné nové katalogové ID zatím rezervováno.
- Zásadní oprava: kniha *Komunistická strana versus mládež, léta osmdesátá* (výňatek „Kniha v barvě krve“, s. 364–365, PDF str. 1) reprodukuje přípis Antonína Mikšíka z 21. 5. 2020. Mikšík jmenuje na svatbě Romana Moravce: Romana Řeřichu, uničovský Kilashica Band, Starou dobrou ruční práci, Elektrickou svini, Zlínskou dlažbu, Duševní otřes z Rožnova, Absolutní bezedno a pražské Hally Belly; při zásahu právě hráli Hally Belly. Hally Belly tedy **jsou potvrzenými účinkujícími**, nikoli jen nedatovanou stopou jiné akce. Předchozí checkpointový závěr o nepotvrzené účasti se tímto ruší.
- Roman Řeřicha je v prameni osoba/hudebník, nikoli kapela; nebude pro něj vytvářen band profil. Kilashica Band je alias Brix Bar Bandu 000039 podle ČT Bigbít; „Krokodýl“ v katalogu Klikotoč je přezdívka Zdeňka Dudky, nikoli další kapela.
- Line-up: sedm kapel + Roman Řeřicha jako nekapelní účinkující. Nové kapelní identity: Stará dobrá ruční práce, Absolutní bezedno, Elektrická svině, Zlínská dlažba, Otřes (Rožnov pod Radhoštěm) a Hally Belly. Duševní deprese – Otřes z inventáře ABS zůstává samostatným nevyřešeným názvem; neslučovat s Otřesem z Rožnova.
- Datum: Klikotoč Records a VONS/Paměť národa uvádějí 8. 11. 1986; kniha uvádí 9. 11. 1986. Mikšík popisuje zásah kolem půlnoci. Pro event se zachová 8. 11. podle katalogu nahrávky a dobového bulletinu; rozdíl na 9. 11. bude výslovně uveden v poznámce.
- Individuální veřejné dotazy na eBadatelna/ABS pro šest kapel (Stará dobrá, Absolutní bezedno, Elektrická svině, Zlínská dlažba, Otřes, Hally Belly) nevrátily další jednoznačné jmenné záznamy. ABS AKR 36, inv. jednotka 1539, obsahuje „Hali Beli“, Starou dobrou ruční práci a Otřes z Rožnova, ale bez data/názvu akce; nepoužívá se jako samostatný důkaz účasti na svatbě. Přímý fulltext eBadatelny a studium kartonu 208 zůstávají otevřené.
- Legacy source dossier ID 000876 a band IDs 000229, 000892, 000912–000915 jsou z předchozího katalogu; zůstávají jen archivními odkazy, nikoli aktivními ID. Aktivní katalog se zatím nemění. Produkční import neproveden.
