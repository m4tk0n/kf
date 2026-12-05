# K&F – pracovní deník posledních pěti kroků

Tento soubor je krátká auditní stopa pro dohledání chyb v postupu. Obsahuje nejvýše pět posledních jednotlivých kroků; trvalé opravy a rozhodnutí se zapisují také do `REPAIR-LOG.md`. Časová zóna: Europe/Prague.

## Krok 15 – zápis a validace Rockfestu 1988
- Datum/čas: 2026-12-05 21:15–21:35 Europe/Prague
- Záměr: doplnit profily kapel, zpřesnit event 000006 a opravit auditní stav kroku 13.
- Provedeno: vytvořeny profily F.P.B. 000019, Majklův strýček 000020, Radegast 000021, Už jsme doma 000022, Visací zámek 000023 a Modrý tanky 000024. Event 000006 přejmenován a zpřesněn na 1. 4. 1988; rozlišeny potvrzené a pouze plánované účasti. Aktualizovány indexy f/m/r/u/v a indexe_cz_1988; starý soubor s datem pouze rok odstraněn. V checkpointu doplněna nová větev a další přesné kroky. V kroku 13 opraven zastaralý stav čekající na status.
- Ověření: čerstvé načtení všech šesti profilů, eventu, šesti indexů a counters.json. Všechny entity mají typ, ID a inline sources; pořadí sedmi položek odpovídá plakátu; performed jsou pouze HNF a Radegast; venue_id 000002; nový index ukazuje na nový soubor; stará cesta vrací 404; čítače band 24 / venue 7 / event 12 / tour 0.
- Stav: status.json aktualizován, všechny entity, indexy a dokumentace znovu načteny a validovány; journal uzavřen jako committed.


## Krok 16 – profil Tři sestry a otevřená vazba na Rockfest 1988
- Datum/čas: 2026-12-05 21:40 Europe/Prague (čas přípravy journalu)
- Záměr: prověřit další účastníky scény Tvrdé jádro, kteří nejsou uvedeni na reprodukovaném plakátu.
- Provedeno: ČT Bigbít, oficiální web Tří sester, oficiální diskografie a další historické profily porovnány s programovým plakátem ÚSTR.
- Zjištění: ČT Bigbít výslovně potvrzuje vystoupení Tří sester na Rockfestu 1988 v rámci scény Tvrdé jádro v dubnu; přesný den však neuvádí. Plakát pro 1. 4. Tři sestry neobsahuje. Přímá vazba na jednodenní event 000006 proto zůstává otevřená.
- Změněné soubory/ID: nový profil Tři sestry 000025; rozšířen indexb_cz_t.json; aktualizován checkpoint a counters/status.
- Ověření: profil obsahuje historii od roku 1985, doložené rané sestavy, diskografii a šest zdrojů. Tři sestry zatím nejsou připojeny k eventu, aby nedošlo k nepodloženému zpřesnění data.
- Stav: status.json aktualizován, profil, index a dokumentace znovu načteny a validovány; journal uzavřen jako committed.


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
