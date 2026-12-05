## Krok 41 – Ověření line-upu svatby Romana Moravce a oprava předběžného závěru
- Datum a čas: 2026-12-05 14:11 CET
- Povinný audit před pokračováním: poslední Git commit 82936731d3be9a07a62f544684ee9324b647c92e; WRITE-STATE committed; counters/status 47/10/22/0. Aktivní Git tree: 47 band, 10 venue, 22 event; ID v aktivních názvech souborů jedinečná. Band indexy obsahují 47 položek bez duplicit uvnitř typu; roční event indexy 22 položek; venue indexy 10. Kontrola všech 22 event souborů potvrdila unikátní event ID. Žádné nové katalogové ID zatím rezervováno.
- Zásadní oprava: kniha *Komunistická strana versus mládež, léta osmdesátá* (výňatek „Kniha v barvě krve“, s. 364–365, PDF str. 1) reprodukuje přípis Antonína Mikšíka z 21. 5. 2020. Mikšík jmenuje na svatbě Romana Moravce: Romana Řeřichu, uničovský Kilashica Band, Starou dobrou ruční práci, Elektrickou svini, Zlínskou dlažbu, Duševní otřes z Rožnova, Absolutní bezedno a pražské Hally Belly; při zásahu právě hráli Hally Belly. Hally Belly tedy **jsou potvrzenými účinkujícími**, nikoli jen nedatovanou stopou jiné akce. Předchozí checkpointový závěr o nepotvrzené účasti se tímto ruší.
- Roman Řeřicha je v prameni osoba/hudebník, nikoli kapela; nebude pro něj vytvářen band profil. Kilashica Band je alias Brix Bar Bandu 000039 podle ČT Bigbít; „Krokodýl“ v katalogu Klikotoč je přezdívka Zdeňka Dudky, nikoli další kapela.
- Line-up: sedm kapel + Roman Řeřicha jako nekapelní účinkující. Nové kapelní identity: Stará dobrá ruční práce, Absolutní bezedno, Elektrická svině, Zlínská dlažba, Otřes (Rožnov pod Radhoštěm) a Hally Belly. Duševní deprese – Otřes z inventáře ABS zůstává samostatným nevyřešeným názvem; neslučovat s Otřesem z Rožnova.
- Datum: Klikotoč Records a VONS/Paměť národa uvádějí 8. 11. 1986; kniha uvádí 9. 11. 1986. Mikšík popisuje zásah kolem půlnoci. Pro event se zachová 8. 11. podle katalogu nahrávky a dobového bulletinu; rozdíl na 9. 11. bude výslovně uveden v poznámce.
- Individuální veřejné dotazy na eBadatelna/ABS pro šest kapel (Stará dobrá, Absolutní bezedno, Elektrická svině, Zlínská dlažba, Otřes, Hally Belly) nevrátily další jednoznačné jmenné záznamy. ABS AKR 36, inv. jednotka 1539, obsahuje „Hali Beli“, Starou dobrou ruční práci a Otřes z Rožnova, ale bez data/názvu akce; nepoužívá se jako samostatný důkaz účasti na svatbě. Přímý fulltext eBadatelny a studium kartonu 208 zůstávají otevřené.
- Legacy source dossier ID 000876 a band IDs 000229, 000892, 000912–000915 jsou z předchozího katalogu; zůstávají jen archivními odkazy, nikoli aktivními ID. Aktivní katalog se zatím nemění. Produkční import neproveden.




## Krok 42 – Aktivní staging zápis svatby Romana Moravce
- Datum a čas: 2026-12-05 14:11 CET
- Založeny aktivní profily: Stará dobrá ruční práce 000048, Absolutní bezedno 000049, Elektrická svině 000050, Zlínská dlažba 000051, Otřes (Rožnov pod Radhoštěm) 000052 a Hally Belly 000053. U Zlínské dlažby a Otřesu zůstávají neznámé údaje null; žádné město ani sestava nebyly odvozeny z názvu. Roman Řeřicha nemá profil kapely, protože jde o osobu.
- Založen event 000023 – Svatba Romana Moravce, 8. 11. 1986, Kulturní dům Obědná 000010. Line-up má sedm kapel a Romana Řeřichu jako osobu. Brix Bar Band 000039 je propojen pod aliasem Kilashica Band; Krokodýl je přezdívka Zdeňka Dudky. Hally Belly 000053 jsou přidáni na základě Mikšíkova přípisu, protože při zásahu právě hráli.
- Datum 8. 11. (Klikotoč/VONS/Paměť národa) vs. 9. 11. (kniha) je zachováno v lineup_note; přesný čas zásahu není doplněn.
- Aktualizován profil Brix Bar Band 000039; vytvořeny/aktualizovány band indexy A/E/H/O/S/Z a event index CZ 1986. Venue 000010 zůstává beze změny.
- Counters rezervovány na 53/10/23/0; status.json zůstává 47/10/22/0 a čeká na poslední zápis po dokumentaci.
- Read-back všech šesti profilů, eventu, Brix profilu a sedmi dotčených indexů prošel. Aktivní Git tree 53 band / 10 venue / 23 event / 0 tour; žádné duplicitní ID v rámci typů. Všechny nové entity mají zdroje, bez pole members; event má osm položek line-upu a sedm unikátních band_id. Produkční import neproveden.



## Krok 43 – Závěrečný read-back a uzavření transakce
- Datum a čas: 2026-12-05 14:11 CET
- Po dokončení dokumentace byl jako poslední datový soubor zapsán status.json. Zpětné načtení potvrzuje completed 53/10/23/0 a shodu s counters.json 53/10/23/0.
- Závěrečný aktivní Git tree: 53 band, 10 venue, 23 event, 0 tour; žádné duplicitní ID v rámci typů. Indexy pokrývají 53 kapel, 23 akcí a 10 míst; nové indexové položky A/E/H/O/S/Z a CZ 1986 jsou právě jednou.
- Znovu ověřeny profily 000048–000053, event 000023, Brix Bar Band 000039, venue 000010, dotčené indexy, counters a status. Event má 8 účinkujících: 7 band_id a Roman Řeřicha bez band_id; žádné duplicitní vazby. Všechny nové entity mají zdroje, žádný profil nemá pole members.
- WRITE-STATE bude uzavřen jako committed po zápisu tohoto kroku a závěrečném ověření journalu. Produkční import neproveden.


## Krok 44 – Pětihopové rozšíření přes Kamenec a Antirockfest 86
- Datum a čas: 2026-12-05 14:26 CET
- Povinný audit před novou transakcí: poslední commit uzavřel transakci Roman Moravec; WRITE-STATE committed; counters/status 53/10/23/0. Aktivní Git tree 53 band / 10 venue / 23 event; nové cílové ID 000054/000055, venue 000011 a event 000024 jsou v aktivním katalogu volná. M index, O index, venue CZ index a event CZ 1986 index bez kolizí.
- Kamenec u Rožnova 1986: ČT Bigbít – Hally Belly výslovně spojuje Hally Belly, Starou dobrou ruční práci, Posádkovou hudbu Marného Slávy, Orchestr Bissext a Hudební hluch s akcí v Kamenci u Rožnova v roce 1986. VONS/INFOCH 17/1987 již dokládá Hudební hluch v Rožnově v roce 1986; USTR článek uvádí video Orchestru Bissext z Kamence 1986. Vzhledem ke shodě místa/roku a Hudebního hluchu je to pravděpodobně event 000021, proto se rozšiřuje existující záznam, nevytváří se duplicitní event. Den a konkrétní venue zůstávají neznámé.
- Antirockfest 86, statek Janka Soldána: svědectví Jana Soldána v Paměti národa potvrzuje Antirockfest 1986 v Oskavě; uvádí MCH Band (pro daný den vystoupil pod názvem Extempore), program Gorleben, Posádkovou hudbu Marného Slávy, Orchestr Bissext, Hally Belly a Otakara Veverku (v přepisu také „Vlasta Veverka“). Nasrot navíc uvádí Křečové žíly. MCH Band archiv eviduje soukromý koncert na statku 21. 6. 1986; profil Jana Soldána uvádí 24. 6.; ČT Bigbít u debutu Orchestru Bissext uvádí červenec. Proto bude datum eventu pouze 1986-xx-xx, dokud nebude rozpor vyřešen.
- „Gorleben“ je program/nahrávka MCH Bandu, nikoli samostatná kapela. „Extempore“ je v tomto svědectví název, pod kterým MCH Band pro dané vystoupení oznámili; nebude vytvářen duplicitní profil. Otakar/Ota Veverka je osoba, nikoli kapela; Vlasta Marek v programu přednesl přednášku a nebude veden jako účinkující kapela.
- Nové kapelní identity pro Antirockfest: Orchestr Bissext (dřívější É Ucho Debil Accord Band, jedna identita) a MCH Band. Založit venue Statek Janka Soldána v Oskavě u Uničova; varianta „Oskava-Libina“ zůstane v popisu.
- Individuální veřejné webové indexové dotazy site:ebadatelna.cz na MCH Band/Mikoláše Chadimu a Orchestr Bissext/É Ucho Debil Accord Band nepřinesly jednoznačný indexovaný záznam. Nejde o negativní výsledek ABS; přímé rozhraní eBadatelny a fulltext zůstávají otevřené.
- Produkční import neproveden; zatím nebyly vytvořeny žádné entity ani upraveny counters.

## Krok 45 – Aktivní zápis Kamenec 1986 a Antirockfest 86
- Datum a čas: 2026-12-05 14:26 CET
- Založeny profily Orchestr Bissext 000054 (dřívější É Ucho Debil Accord Band, jedna identita) a MCH Band 000055. Založeno místo Statek Janka Soldána 000011 a event 000024 Antirockfest 86, rok 1986 bez měsíce a dne kvůli rozporu zdrojů.
- Event 000024 má pět kapelních vazeb: MCH Band 000055 (na akci oznámený jako Extempore; program Gorleben), Posádková hudba Marného Slávy 000043, Orchestr Bissext 000054, Hally Belly 000053 a Křečový žíly 000036; Otakar/Ota Veverka je osoba bez band_id. Vlasta Marek měl přednášku; Gorleben je program/nahrávka, nikoli kapela.
- Event 000021 rozšířen o pět potvrzených kapel z Kamence u Rožnova: Hudební hluch 000031, Hally Belly 000053, Stará dobrá ruční práce 000048, Posádková 000043 a Orchestr Bissext 000054. VONS, ČT Bigbít a USTR podporují, že jde o tentýž event; nový duplicitní event nebyl vytvořen.
- Aktualizovány profily 000031, 000036, 000043, 000048 a 000053. Indexy M/O, CZ venues a CZ 1986 events aktualizovány. Counters rezervovány na 55/11/24/0.
- Read-back nových profilů, venue, eventu 000024, eventu 000021, upravených profilů a indexů prošel. Aktivní Git tree 55 band / 11 venue / 24 event / 0 tour; bez duplicitních ID v rámci typů. Status.json zůstává 53/10/23/0 a čeká na poslední zápis. Produkční import neproveden.
