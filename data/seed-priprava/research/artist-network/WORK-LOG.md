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

## Krok 51 – Orchestr Bissext: první koncert, Javornice a poslední vystoupení
- Datum: 2026-12-05
- Po uzavření recovery transakce Mrtvý miminka byly eventy Orchestru Bissext znovu založeny s novými ID 000035–000037; retired ID 000029–000031 nebyla znovu použita.
- Event 000035: první vystoupení É Ucho Debil Accord Band ve Velichově u Žatce před Vánocemi 1980; přesný den a objekt neznámé.
- Event 000036: koncert v Javornici u Rychnova v lednu 1984; přesný den a sál neznámé.
- Event 000037: poslední koncert Orchestru Bissext dne 13. 6. 1990 v Baráčnické rychtě 000015 v Lounech.
- Všechny tři eventy propojeny s kontinuální identitou Orchestr Bissext / É Ucho Debil Accord Band 000054. Indexy CZ 1980, 1984 a 1990 aktualizovány a read-back ověřen.
- Parník Vokna 1988 zůstává pouze možnou souvislostí s eventem 000002; bez důkazu totožnosti nebyl Orchestr Bissext přidán do line-upu.
- Aktivní katalog: 60 band / 15 venue / 34 event / 0 tour; counters high-water 60/15/37/0. ID 000029–000031 retired. Produkční import neproveden.


## Krok 52 – Audit a rešerše IQ:60 / Třanovice / Létorocky
- Datum: 2026-12-05
- Před zahájením načteny metodika, checkpoint, status, counters, WRITE-STATE, poslední commit a REPAIR-LOG. Journal byl committed; Git tree obsahoval 60 band, 15 venue, 34 event a 0 tour; filename ID kolize nebyly nalezeny. Counters 60/15/37/0, status 60/15/34/0.
- Primární pramen Voknoviny 4/1988, s. 3, doložil sedm účinkujících v Třanovicích, pořadí a začátek října; rok 1987 je odvozen z ČT Bigbít a obnovení IQ:60. ČT Bigbít doložil Létorocky v Žilině v prosinci 1982 s IQ:60, Krachem a Třírychlostním Pepíčkem.
- Deduplikace: Adolf Morgenstern 000038 a Radegast 000021 jsou existující profily; PBK & blues normalizováno na PBK Blues; PbK I zůstává samostatná nejistá identita; Druhá směna kovošrotu není sloučena s Hudebním hluch.

## Krok 53 – Zápis a validace desetihopové sítě
- Datum: 2026-12-05
- Zapsány band profily 000061–000067, eventy 000038–000039 a indexy B/D/I/K/P/T, CZ 1987 a SK 1982. Přidán výzkumný dossier `iq60-tranovice-1982-1987-network.md`.
- Třanovice 1987 obsahují sedm doložených účinkujících; Létorocky 1982 tři. Přesná data zůstala v měsíční přesnosti, místa bez potvrzené identity mají venue_id null.
- Finální read-back: všech 9 nových JSON entit parsuje; profily mají zdroje; eventy 000038/000039 mají všech 10 účastnických vazeb na aktivní band profily. Dotčené indexy B/D/I/K/P/T, CZ 1987 a SK 1982 obsahují každou novou položku právě jednou a bez duplicit. Git tree: 67 band / 15 venue / 36 event / 0 tour; filename ID kolize žádné. Counters 67/15/39/0; status bude aktualizován jako poslední datový soubor. Produkční import neproveden.


## Krok 54 – Audit a rešerše Igelit / Igelit & Contingent
- Datum: 2026-12-05
- Před zahájením ověřena uzavřená transakce IQ:60, globální ID, indexy, counters a status. Staging před novou větví: 67 band / 15 venue / 36 event / 0 tour; high-water 67/15/39/0. Žádné duplicitní ID v rámci typů.
- Punk.cz a vlastní Bandzone historie Igelitu doložily vznik na přelomu 1982/1983, sestavy, demo nahrávky, neúspěšné pokusy o veřejné hraní a rozpad po výslechu na StB v roce 1985. Vytvořen žádný event z let 1983–1985, protože veřejné koncerty nejsou doloženy.
- ČT Bigbít doložil personální most Marek Vít (ex-Igelit) → Marlene a premiéru Marlene v Ostrově v říjnu 1985. Vlastní historie Igelitu doložila Parazit jako školní předchůdčí skupinu Martina Pazdery a Radka Šimůnka.
- Vlastní archiv České Disharmonie a Fobiazine doložily koncert 26. 10. 2013 v Klubu 007 s Igelit & Contingent; oficiální web 007 ověřil adresu.

## Krok 55 – Zápis desetihopové sítě Igelit
- Připravena transakce igelit-contingent-network-10-edges-20261205-71-42; ID 000068–000071, venue 000016 a eventy 000040–000042 byla rezervována v counters.
- Zapsány čtyři profily, jedno místo, tři eventy, osm indexových souborů a dossier igelit-contingent-1983-2014-network.md. Zapsány pouze doložené vazby; neznámá místa zůstala bez venue_id.
- Před uzavřením je nutné znovu načíst všechny entity, indexy, counters a status; potvrdit JSON, unikátnost ID, existenci každého line-up ID a přesnou shodu indexů.


## Krok 56 – Vsetínští a přerovští předchůdci (1979–1988)
- Datum: 2026-12-05
- Před zápisem ověřen journal (předchozí transakce committed), counters 71/16/42/0 a celý aktivní Git strom. Nejvyšší aktivní band ID bylo 000071; duplicity ID kapel nebyly nalezeny.
- Přidány tři samostatné historické profily: Berryoza Underschmidt Band 000072, Horolezecký oddíl TJ Vsetín 000073 a WSO / Working Saturdays And Overtimes 000074. Každý profil obsahuje přímé zdroje a přesně vymezenou míru jistoty.
- Doplněny indexy B, H a nově vytvořen index W. Personální hrany jsou popsány v profilech a v dossieru vsetin-prerov-predecessors-1979-1988.md: Berryoza → PHMS přes Ivana Ryla a Vlastislava Filgase; Horolezecký oddíl → PHMS přes Pavla Olšáka a Petra Žídka; WSO → SDRP přes Libora Stržínka.
- Nevytvořeny nové eventy ani venue: zdroje v této dávce nedokládají další samostatnou akci s dostatečně přesným datem a místem. Lennoniáda 1982 je evidována v rešerši jako existující historická stopa, ale nepřidává se duplicitní event.
- Read-back: tři profily parsují jako JSON, mají správné ID/identity_id a 2–4 přímé zdroje; každý nový index obsahuje příslušnou položku právě jednou; Git strom neobsahuje duplicitní band ID; counters.band = 74.
- Aktivní staging po dávce: 74 band / 16 venue / 39 event / 0 tour; high-water counters 74/16/42/0. Produkční import neproveden.
