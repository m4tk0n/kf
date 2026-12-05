## Krok 31 – Suchdolský hardcore, 10. 3. 1988
- Datum zápisu: 2026-12-05
- Primární pramen: Voknoviny č. 5, s. 3, „Suchdolský hardcore aneb Přehlídka chlivu“. Uvádí čtvrtek 10. 3. a koncert na kolejích v Suchdole.
- Lineup a pořadí: Kritická situace (s dočasnou výpomocí zpěváka a bubeníka z P.S.), Suicidal Commando, P.S. Dobový text popisuje rychlou výměnu bubeníků před setem P.S.
- Založen event 000016 (1988-03-10) a band profily 000026 Kritická situace, 000027 Suicidal Commando, 000028 P.S. Profily obsahují historii, sestavy v popisu, diskografii, aliasy a zdroje.
- Místo je uvedeno jen jako koleje v Suchdole; konkrétní kolej není doložena, proto venue_id=null a nebylo přiděleno venue ID.
- Změněné soubory: tři band profily, event 000016, indexy K/P/S a event CZ 1988, counters, status, `suchdol-hardcore-1988.md`, checkpoint README a WORK-LOG. Counters band 25→28, event 15→16.

## Krok 32 – Koncertní premiéra Suicidal Commando v Jahodnici
- Datum zápisu: 2026-12-05
- Historie na Disorderbrain cituje dobový fanzin Attack č. 2 a uvádí první koncert Suicidal Commando 31. 7. 1987 v Jahodnici; před vystoupením kapela zkoušela pouze dvakrát.
- Založen event 000017 (1987-07-31), city Praha, venue_id=null, venue_name „Jahodnice (konkrétní prostor nezjištěn)“. Propojeno pouze Suicidal Commando 000027; další lineup není doložen.
- Aktualizovány index CZ 1987, counters.event 16→17, status.completed.events 16→17, výzkumný dokument, checkpoint a WORK-LOG. Scan Attack č. 2 zůstává k dohledání.

## Krok 33 – Nátěrová hmota, Domeček 1986 a Jaroměř 1985: audit a uzavření
- Datum zápisu: 2026-12-05
- Proveden read-back profilu Nátěrová hmota 000029, venue Domeček 000009, eventů 000018 a 000019 a indexů N, CZ venue, CZ 1985 a CZ 1986.
- Ověřeno pět vazeb: event 000018→Nátěrová hmota 000029; event 000019→F.P.B. 000019, P.S. 000028, Nátěrová hmota 000029 a Domeček 000009. P.S. odehráli dva songy mezi hlavními kapelami; billing hlavních kapel zůstává null.
- Audit zjistil, že po prvním zápisu byly některé indexy ještě neúplné; následné indexační commity doplnily Domeček 000009 a eventy 000018/000019. Fresh read-back na HEAD c42b15d7 potvrdil správné položky ve všech čtyřech indexech.
- Legacy ID 000213 (Nátěrová hmota), 000259 (starý event) a 000088 (Domeček) zůstávají pouze v historických source dossiers; aktivní záznamy používají 000029, 000018/000019 a 000009. Archivy nebyly přepsány.
- Rozpor prvního koncertu Nátěrové hmoty zůstává otevřený: PNBO uvádí konec prosince 1985 v Jaroměři, pisnicky-akordy.cz prosinec 1984 v Dobrušce. Event 000018 zachycuje doložené vystoupení, nikoli definitivní debut.
- Counters/status po read-backu: 29 kapel, 9 míst, 19 akcí, 0 turné. Produkční import neproveden.

## Krok 34 – Nátěrová hmota na undergroundové akci v Hrádku u Hořic (05/1988)
- Datum zápisu: 2026-12-05
- Oficiální historie Našrotu uvádí undergroundovou akci v Hrádku u Hořic v květnu 1988 a výslovně jmenuje Nátěrovou hmotu mezi kapelami, které se představily.
- Založen event 000020 s datem 1988-05-xx, city Hrádek u Hořic, venue_id=null. Nátěrová hmota 000029 propojena jako performed.
- Další uvedené kapely: Našrot, Kmitací Adaptér, Záře, Hudební Hluch, Naše Žití Visí na Vlásku a zkušebně Gumovej Knedlík; Křečové žíly se měly objevit, ale nepřijely. Protože jejich aktivní profily nejsou zatím ověřeny, jsou zaznamenány v lineup_note bez band_id.
- Aktualizovány profil Nátěrové hmoty, event 000020, index CZ 1988, counters.event 19→20, status.completed.events 19→20 a výzkumný dokument, checkpoint a WORK-LOG. Přesný den a venue zůstávají neznámé.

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

