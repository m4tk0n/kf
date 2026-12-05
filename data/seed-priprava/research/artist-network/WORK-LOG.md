# K&F – pracovní deník posledních pěti kroků

Tento soubor je krátká auditní stopa pro dohledání chyb v postupu. Obsahuje nejvýše pět posledních jednotlivých kroků; trvalé opravy a rozhodnutí se zapisují také do `REPAIR-LOG.md`. Časová zóna: Europe/Prague.

## Krok 17 – ověření skutečných účastníků Rockfestu 1988
- Datum/čas: 2026-12-05 12:19 Europe/Prague
- Záměr: zkontrolovat poslední změny a oddělit plánovaný program Rockfestu 1988 od doložených vystoupení.
- Provedeno: znovu načten WRITE-STATE, status, čítače, checkpoint a poslední profily; oficiální koncertní archiv Zóny A porovnán s plakátem ÚSTR a ČT Bigbít.
- Zjištění: archiv Zóny A uvádí 1. 4. 1988 Rockfest v Paláci kultury a jako spoluúčinkující Visací zámek, Tři sestry a HNF. Jde o vlastní koncertní archiv Zóny A, proto potvrzuje také její vystoupení.
- Změněné soubory/ID: event 000006; profily Zóna A 000004, Visací zámek 000023 a Tři sestry 000025; status.json, research/artist-network/README.md, REPAIR-LOG.md a WORK-LOG.md.
- Vazby: event 000006 nyní eviduje jako performed Radegast 000021, HNF 000001, Zónu A 000004, Visací zámek 000023 a Tři sestry 000025. Tři sestry mají billing null, protože pořadí není doloženo. F.P.B. 000019, Majklův strýček 000020 a Už jsme doma 000022 zůstávají scheduled. Modrý tanky 000024 nejsou připojeny k 1. 4.; přesný den jejich dvou dubnových vystoupení není znám.
- Zdroje: https://www.zonaa.sk/koncerty.html ; https://www.ustrcr.cz/wp-content/uploads/2017/10/Kazdodenni-zivot_pdf.pdf#page=176 ; https://www.ceskatelevize.cz/specialy/bigbit/kapely/2664-tri-sestry/ ; https://files.scriptum.cz/scriptum/lidove-noviny/lidove-noviny_1988_05_ocr.pdf#page=19 .
- Ověření: čerstvě načten event, tři upravené profily, band indexy Z/V/T, event index 1988, status a counters. JSON, ID, zdroje, účasti a vazby prošly; counters zůstávají band 25 / venue 7 / event 12 / tour 0. Produkční import neproveden.
- Stav: entity a checkpoint aktualizovány; finální journal commit následuje po read-back kontroly.


## Krok 18 – Zóna A a hosté na Mladé Gardě 1988
- Datum/čas: 2026-12-05 12:20 Europe/Prague
- Záměr: pokračovat od koncertního archivu Zóny A a doplnit další přesně datovanou vazbu mezi existujícími kapelami.
- Provedeno: ověřen záznam 23. 4. 1988 v oficiálním koncertním archivu Zóny A; znovu načteny profily kapel a místo Internát Mladá Garda.
- Zjištění: Zóna A uvádí Bratislava, Mladá Garda a spoluúčinkující Tři sestry, Visací zámek a Masomlejn. Jde o primární archiv pořadatelské/účinkující kapely; všichni čtyři jsou propojeni jako performed.
- Změněné soubory/ID: nový event 000013; aktualizovány profily Zóna A 000004, Tři sestry 000025, Visací zámek 000023 a Masomlejn 000002; vytvořen indexe_sk_1988.json; aktualizovány counters, status, checkpoint, WORK-LOG a REPAIR-LOG.
- Vazby: event 000013 → venue 000005; lineup 000004, 000025, 000023, 000002. Pořadí vystoupení není uvedeno, billing=null. Neznámé další skupiny za výpustkou nebyly doplněny.
- Zdroj: https://www.zonaa.sk/koncerty.html ; doplňující profil Masomlejnu: https://www.ceskatelevize.cz/specialy/bigbit/kapely/2638-masomlejn .
- Ověření: čerstvý read-back eventu, čtyř profilů, venue 000005, event indexu SK 1988, counters a status. Event counter 000013; celkové počty band 25 / venue 7 / event 13 / tour 0. Produkční import neproveden.
- Stav: entity a dokumentace zapsány; finální journal commit následuje po read-back kontroly.


## Krok 19 – Zóna A v DK Vajnorská 1988
- Datum/čas: 2026-12-05 12:20 Europe/Prague
- Záměr: pokračovat v ověřování koncertní chronologie Zóny A a vytvořit bezpečnou vazbu na existující scénu.
- Provedeno: záznam 9. 4. 1988 v oficiálním koncertním archivu Zóny A; adresa DK Vajnorská ověřena v majetkové evidenci Bratislavy a porovnána se současným Střediskem kultúry na Vajnorské 21.
- Zjištění: Zóna A uvádí 9. 4. 1988, Bratislava, DK Vajnorská [+ Mandragora]. Adresa DK Vajnorská 21 je potvrzena městskou evidencí. Mandragora není bezpečně identifikována a nesmí být zaměněna s kapelou založenou v roce 1992.
- Změněné soubory/ID: nové venue 000008, nový event 000014, aktualizován profil Zóny A 000004; indexv_sk.json, indexe_sk_1988.json, counters, status, checkpoint, WORK-LOG a REPAIR-LOG.
- Vazby: event 000014 → venue 000008; lineup obsahuje Zónu A 000004 jako performed. Mandragora zůstává pouze textovou poznámkou bez band_id.
- Zdroje: https://www.zonaa.sk/koncerty.html ; https://zastupitelstvo.bratislava.sk/data/att/40129.pdf#page=42 ; https://www.skvajnorska.sk/kontakt2/ .
- Ověření: čerstvý read-back eventu, venue, profilu Zóny A, obou indexů, counters a status. Čítače band 25 / venue 8 / event 14 / tour 0. Produkční import neproveden.
- Stav: entity a dokumentace zapsány; finální journal commit následuje po read-back kontroly.


## Krok 20 – Audit Rockového kolotoče 1987 a doplnění historií kapel
- Datum/čas: 2026-12-05
- Záměr: ověřit předchozí zápis, vyloučit duplicitní akci a uzavřít nedokončenou transakci.
- Provedeno: znovu načten event 000010, jeho místo, tři profily kapel, index SK 1987, counters a status. Potvrzeny vazby: Mladá Garda 000005; Zóna A 000004, HNF 000001, Masomlejn 000002; všechny účasti performed.
- Doplněny historie a zdrojové poznámky u všech tří kapel. HNF má vedle primárního archivu také dochovaný záznam Rockového kolotoče. U Zóny A opravena nepodložená formulace o pořádání akce na „vystoupila“.
- Kolize: duplicitní event nenalezen; event index obsahuje právě platnou cestu pro 000010; žádné nové ID nebylo přiděleno. Čítače a status zůstávají 25/8/14/0.
- Změněné soubory: profily HNF 000001, Zóna A 000004, Masomlejn 000002; status, README checkpoint, WORK-LOG, REPAIR-LOG a WRITE-STATE.
- Produkční import neproveden.
- Stav: entity a dokumentace zapsány; po read-back bude transakce uzavřena.


## Krok 21 – Oprava názvu souboru eventu 000002
- Při úplné kontrole aktivního JSON stromu nalezen jediný problém formátu názvu: event 000002 měl chybějící `_` mezi ID a slugem.
- Soubor přejmenován na `1988-xx-xx_000002_chromekuv-koncert-na-parniku.json`; index `indexe_cz_1988.json` aktualizován a starý soubor odstraněn.
- Obsah, ID, datum a vazby eventu se neměnily. Nejde o kolizi ID; jde o opravu konvence názvů souborů.
- Produkční import neproveden.

## Krok 22 – Povinný audit a uzavření nedokončené transakce
- Datum: 2026-12-05
- Záměr: před pokračováním ověřit poslední zápisy, ID, duplicity, vazby, indexy, čítače a stav transakce.
- Provedeno: načten aktuální HEAD `cf03ffc987f1b2db426c80292844c8a2fd69d7df`; zkontrolován kompletní aktivní strom katalogu. Počty: 25 band / 8 venue / 14 event / 0 tour. ID v rámci každého typu jsou jedinečná a souvislá od 000001; chybějící ID ani duplicitní aktivní soubory nenalezeny.
- Indexy: všechny event indexy CZ 1985–1988 a SK 1987–1988 dohromady odkazují na 14 aktivních eventů; indexy míst CZ/SK odkazují na všech 8 aktivních venue. Opravený název eventu 000002 odpovídá indexu.
- Detailní vazby poslední transakce: event 000010 → venue 000005; účinkující Zóna A 000004, HNF 000001 a Masomlejn 000002, všichni `performed`. Čerstvý read-back eventu, místa a všech tří profilů potvrzen.
- Nález: `WRITE-STATE.json` zůstával `prepared` a checklist byl celý false, ačkoli entity, profily, index a dokumentace již byly uloženy. Counters a status odpovídají 25/8/14/0.
- Oprava: auditní dokumentace doplněna; WRITE-STATE uzavřen na `committed` až po následném read-backu. Produkční import neproveden.
- Omezení: kontrola potvrzuje integritu aktivních ID a indexů a vazby poslední transakce; neprohlašuje úplnou věcnou revizi všech historických zdrojů a všech 14 event lineupů.

## Krok 23 – Rockfest 1988: festivalová účast bez přesného dne
- Datum: 2026-12-05
- Záměr: ověřit, které dosud plánované kapely se skutečně objevily na Rockfestu 1988, a nezaměňovat festivalovou účast s konkrétním dnem/scénou.
- Zjištění: iDNES/Pop Museum publikuje fotografii Majklova strýčka na Rockfestu 1988; ČT Bigbít u Už jsme doma uvádí dochované videozáběry z Rockfestu 1988; ČT Bigbít u Modrých tanků popisuje dvě vystoupení v dubnu 1988 na scéně Tvrdé jádro, první zkrácené poruchou aparatury a druhé úspěšnější.
- Omezení: žádný z těchto tří pramenů v dostupném popisu neurčuje konkrétní den. Proto Majklův strýček 000020 a Už jsme doma 000022 zůstávají v eventu 000006 (1. 4.) jako scheduled; Modrý tanky 000024 nejsou k jednodennímu eventu připojeny. F.P.B. 000019 zůstává scheduled; jeho skutečné vystoupení 1988 nebylo doloženo.
- Změněné soubory: profily band 000020 a 000022 (doplněn přesný rozsah nových důkazů a zdroje); vytvořen `rockfest-1988-tvrde-jadro.md`; aktualizován checkpoint, WORK-LOG, REPAIR-LOG a status. Žádné nové ID, žádná změna event lineup/index/counter.
- Další krok: přímé získání a čtení Melodie 6/1988, s. 10–11, a Profilů Rockfestu 88; pak rekonstrukce programu 2.–3. 4. 1988.

## Krok 24 – Přepis sobotního programu Rockfestu 1988 a dohledání zpravodaje
- Datum: 2026-12-05
- Záměr: pokračovat rekonstrukcí programu Rockfestu 1988 a ověřit dobové tiskoviny.
- Provedeno: zobrazen plakát na s. 175 publikace ÚSTR (PDF s. 176). Přepsán celý program soboty 2. 4. 1988 ve čtyřech sálech; festival začínal v 17:00. Plakát uvádí i pátek 1. 4., ale na zobrazené straně neobsahuje nedělní program 3. 4.
- Zjištění: nalezena fotografie titulní strany Zpravodaje Rockfestu ’88; záhlaví potvrzuje termín 1.–3. 4. 1988 a prostory Palác kultury a Lucerna. Studie Lucie Markové (MEMO 2019/2) cituje konkrétní strany dobového zpravodaje: s. 1 Milan Teplý, s. 2 Krásné nové stroje, s. 4 VZ, s. 6 Tři sestry a Garuda, s. 10 Petr Dvořák.
- Změněné soubory: `rockfest-1988-tvrde-jadro.md`, checkpoint README a WORK-LOG. Žádné entity, ID, event lineupy, indexy ani counters se neměnily.
- Další krok: získat celý Zpravodaj a ověřit nedělní program 3. 4.; poté vytřídit sobotní kapely relevantní pro punkovou/alternativní síť.

## Krok 25 – Další archivní stopy k Rockfestu 1988
- Datum: 2026-12-05
- Záměr: dohledat úplný Zpravodaj Rockfestu ’88 a dostupnost Melodie 6/1988.
- Zjištění: Punk.cz publikuje stránku s 12 obrazovými položkami označenými Rockfest 88, poskytnutými uživatelem Benym; textové načtení však nezpřístupnilo obsah jednotlivých snímků. Popmuseum u Melodie výslovně uvádí, že nemá online kompletní skeny čísel, pouze obálky a obsahy ročníků; fyzické výtisky jsou v badatelně.
- Závěr: máme konkrétní archivní stopu k dalším stránkám Zpravodaje, ale nelze tvrdit, že byly přečteny. Melodie 6/1988, s. 10–11, vyžaduje fyzické studium nebo jiný dostupný scan.
- Změněné soubory: `rockfest-1988-tvrde-jadro.md`, checkpoint README a WORK-LOG. Žádné entity, ID, event lineupy, indexy ani counters se neměnily.

## Krok 26 – F.P.B. a plakát Rockfestu 1988
- Datum: 2026-12-05
- Záměr: prověřit, zda F.P.B. mohli skutečně vystoupit na Rockfestu 1988, přestože plakát uvádí kapelu v programu 1. 4.
- Zjištění: ČT Bigbít vymezuje činnost kapely do roku 1987. Musicbase uvádí Rockfest 1986 pro původní sestavu, Rockfest 1987 pro nové F.P.B. a následný neúspěšný pokus Milana Nového kapelu obnovit.
- Závěr: rozpor s plakátem je silný, ale jednorázové vystoupení v roce 1988 nelze bez přímého pramene definitivně vyloučit. Event 000006 ponechán beze změny, F.P.B. zůstává scheduled.
- Změněné soubory: profil band 000019, `rockfest-1988-tvrde-jadro.md`, checkpoint README a WORK-LOG. Žádné nové ID, event lineup, index nebo counter se neměnil.

## Krok 27 – Přímé ověření recenze Rockfestu 1988 v Lidových novinách
- Datum: 2026-12-05
- Přímo přečtena strana 19 Lidových novin, květen 1988, č. 5, recenze Jana Samsona „Rockfest ’88“.
- Recenze potvrzuje, že HNF na Rockfestu vystoupili: celý sál zpíval píseň „Svět se posral“. Popisuje samostatné punkové pódium a zásahy VB vůči návštěvníkům punkové scény.
- Zdroj neuvádí denní program ani přesný den setů. Potvrzuje stávající performed u HNF v eventu 000006; F.P.B., Majklův strýček a Už jsme doma zůstávají scheduled. Rubrika „Píseň měsíce“ věnovaná Staré dobré ruční práci není důkazem festivalové účasti.
- Změněné soubory: `rockfest-1988-tvrde-jadro.md`, checkpoint README a WORK-LOG. Žádné entity, ID, eventové vazby, indexy ani counters se neměnily.

## Krok 28 – Modrý tanky: první Rockfestový set datován na pátek 1. 4. 1988
- Datum: 2026-12-05
- Nový zdroj: Fobiazine, recenze reedice Modrých tanků z 21. 11. 2023. Výslovně rozlišuje první vystoupení v pátek, přerušené z technických důvodů, a druhé vystoupení v neděli v bloku „Jen pro ten dnešní den“.
- Páteční set odpovídá programu Tvrdého jádra na plakátu pro 1. 4. 1988. Modrý tanky 000024 proto byly přidány do existujícího eventu 000006 jako performed, billing=null.
- Nedělní set zůstává otevřený: Fobiazine uvádí neděli 3. 4., ale plakát umísťuje stejnojmenný blok do soboty 2. 4. Bez dalšího potvrzení nebyl založen event 3. 4. ani přidána druhá eventová vazba.
- Změněné soubory: event 000006, profil band 000024, `rockfest-1988-tvrde-jadro.md`, checkpoint README a WORK-LOG. Indexy a counters beze změny; žádné nové ID.

## Krok 29 – Neověřená fotografie Modrých tanků označená Rockfest 1987
- Datum: 2026-12-05
- Nález: diskuse Punk.cz z 14. 1. 2008 obsahuje fotografii živého vystoupení, kterou uživatel Kilčo označil „Modrý Tanky Rock fest Praha 1987“.
- Rozpor: ČT Bigbít, Fobiazine a Pork Pie uvádějí první koncert kapely v Noutonicích v březnu 1988. Punk.cz popisek může být chybný, ale pokud je správný, posouvá koncertní začátek do roku 1987. Původ fotografie ani datum zatím nebyly nezávisle ověřeny.
- Závěr: záznam přidán do profilu band 000024 a do výzkumného dokumentu jako neověřená stopa. Nebyl založen event 1987, nebylo změněno datum koncertní premiéry ani existující eventové vazby.
- Změněné soubory: profil band 000024, `rockfest-1988-tvrde-jadro.md`, checkpoint README a WORK-LOG. Žádné nové ID, indexy ani counters.

## Krok 30 – Koncertní premiéra Modrých tanků v Noutonicích
- Datum zápisu: 2026-12-05
- Primární pramen: Voknoviny č. 5, s. 3, reportáž „Bigbít — Kačer Mimóza“. Popisuje sobotní koncert v malé vesnici nedaleko Prahy; první hrály Modrý tanky („křest“), druhé Tři sestry, třetí Demoliční četa. Po příchodu „bengálů“ byla produkce ukončena.
- ČT Bigbít identifikuje koncertní premiéru Modrých tanků jako březen 1988 v Noutonicích a uvádí stejné spoluúčinkující. Založen event 000015 s datem 1988-03-xx; přesná sobota ani název hospody nejsou doloženy, proto venue_id=null.
- Lineup: Modrý tanky 000024 a Tři sestry 000025 jako performed, billing 1 a 2. Demoliční četa je doložena jako třetí vystupující, ale identita není ověřena vůči SGT – Demoliční četa z nahrávky Eden 1987; zůstává bez band_id v lineup_note.
- Změněné soubory: nový event 000015, profily band 000024 a 000025, indexe_cz_1988, counters.json, status.json, výzkumný dokument, checkpoint a WORK-LOG. Event counter 14→15. Žádné nové band/venue ID.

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
