# K&F – pracovní deník posledních pěti kroků

Tento soubor je krátká auditní stopa pro dohledání chyb v postupu. Obsahuje nejvýše pět posledních jednotlivých kroků; trvalé opravy a rozhodnutí se zapisují také do `REPAIR-LOG.md`. Časová zóna: Europe/Prague.

## Krok 11 – Čertovo kolo, Pasienky 1987
- Datum/čas: 2026-12-05 19:35–20:00 Europe/Prague
- Záměr: ověřit úplný line-up festivalu Čertovo kolo a propojit všechny doložené kapely, akci a místo.
- Provedeno: dobová reportáž Západočeskej průser (Scriptum OCR, str. 23) porovnána s oficiálním archivem Zóny A, svědectvím organizátora Ladislava Snopka v Paměti národa a městským seznamem pamětihodností.
- Zjištění: přesné datum 26. 10. 1987, sportovní hala Na Pasienkoch; dobová reportáž uvádí 11 kapel v pořadí Krokoband, HNF, Zóna A, Bez ladu a skladu, Krásné nové stroje, Ciment, Tublatanka, PVO/Psí vojáci, Z kopce, Dunaj a Laura a její tygři. Pozdější zmínka o Vidieku není dobovým pramenem potvrzena a do line-upu nebyla převzata.
- Změněné soubory/ID: band 000005–000013 (devět nových profilů), venue 000006, event 000011; devět nových band indexů; aktualizovány indexv_sk.json a indexe_sk_1987.json; counters.json a checkpoint README.
- Ověření: čerstvé načtení všech devíti profilů, místa, eventu, 11 indexů a čítačů. Všechna ID, typy, source pole, pořadí line-upu, unikátnost kapel a venue vazba prošly. Krokoband zůstává záměrně částečně zdokumentován, protože dobový pramen další údaje neobsahuje.
- Stav: status.json aktualizován, všechny entity, indexy a dokumentace znovu načteny a validovány; journal uzavřen jako committed.


## Krok 12 – Drahovce, Zóna A + HNF 1987
- Datum/čas: 2026-12-05 20:10–20:25 Europe/Prague
- Záměr: prověřit další HNF koncertní stopu v oficiálním archivu Zóny A a zachovat přesnost neúplného data.
- Provedeno: znovu načten oficiální koncertní archiv Zóny A; ověřena položka ??.11.1987 – Drahovce, Dom kultúry [+ HNF]. Současný obecní web použit pouze k ověření, že v obci funguje kulturní dům; historická adresa nebyla nalezena.
- Zjištění: Zóna A a HNF vystoupili v Drahovcích v listopadu 1987. Přesný den, adresa a další účinkující nejsou doloženi.
- Změněné soubory/ID: venue 000007, event 000012 (1987-11-xx); aktualizovány indexv_sk.json, indexe_sk_1987.json, counters.json a checkpoint README.
- Ověření: čerstvé načtení venue, eventu, obou indexů a čítačů. ID, typy, měsíc, line-up Zóna A 000004 + HNF 000001, venue vazba a inline zdroje prošly. U venue zůstává adresa null.
- Stav: status.json aktualizován, entity a indexy zpětně ověřeny; journal uzavřen jako committed.


## Krok 13 – Rockfest 1987, doplnění účastníků
- Datum/čas: 2026-12-05 20:35–21:00 Europe/Prague
- Záměr: zpřesnit existující HNF event Rockfest 1987 a doplnit další doložené kapely.
- Provedeno: městská publikace SOAPRAHA porovnána s retrospektivou ČT Art o Rockfestech, svědectvím Pavla Štěpána v Paměti národa a fotografickou galerií Punk.cz. Pro nové účastníky zpracovány samostatné biografie a diskografie.
- Zjištění: pražské finále Rockfestu 1987 proběhlo 24.–26. 4. 1987. HNF potvrzuje Pavel Štěpán; ČT Art uvádí sedm laureátů: Z kopce, Buty, Laura a její tygři, Titanic, Betula Pendula, Hudba Praha a Precedens. Konkrétní den ani scéna jednotlivých skupin nejsou známy.
- Změněné soubory/ID: nové band profily 000014–000018; event 000005 převeden z data pouze rok na rozsah 24.–26. 4. 1987 a přejmenován na datumový soubor; aktualizovány band indexy b/h/p/t a event index 1987; counters.json a checkpoint README.
- Ověření: čerstvé načtení pěti profilů, eventu, čtyř band indexů, event indexu a čítačů. Všechna ID, zdroje, datumový rozsah, osm účastnických vazeb a venue_id 000002 prošly; starý event soubor byl odstraněn.
- Stav: status.json byl aktualizován a journal byl uzavřen jako committed.


## Krok 14 – audit pramenů Rockfestu 1988
- Datum/čas: 2026-12-05 21:15 Europe/Prague (čas přípravy journalu)
- Záměr: prověřit poslední nedokončenou větev checkpointu a oddělit oznámený program od doložených vystoupení.
- Provedeno: porovnán dobový plakát Rockfestu '88 reprodukovaný v publikaci ÚSTR (PDF str. 176), reportáž Lidových novin z května 1988 (Scriptum OCR, s. 19), profily ČT Bigbít a další biografické prameny.
- Zjištění: plakát uvádí 1. 4. 1988 v Malém sále Paláce kultury scénu Tvrdé jádro se sedmi kapelami. Lidové noviny potvrzují HNF jako skutečně vystupující; ČT Bigbít potvrzuje Radegast jako první kapelu. Ostatní plakátem uvedené kapely zůstávají plánované. Modrý tanky hrály na Tvrdém jádru dvakrát, ale zdroj neurčuje přesný den.
- Ověření identity: VZ = Visací zámek; F.P.B. je v ČT Bigbít vedeno jako kapela působící 1980–1987, proto jeho účast v programu 1988 není bez dalšího pramene považována za odehranou.
- Stav: rešeršní interpretace připravena pro zápis; produkční data nedotčena.


## Krok 15 – zápis a validace Rockfestu 1988
- Datum/čas: 2026-12-05 21:15–21:35 Europe/Prague
- Záměr: doplnit profily kapel, zpřesnit event 000006 a opravit auditní stav kroku 13.
- Provedeno: vytvořeny profily F.P.B. 000019, Majklův strýček 000020, Radegast 000021, Už jsme doma 000022, Visací zámek 000023 a Modrý tanky 000024. Event 000006 přejmenován a zpřesněn na 1. 4. 1988; rozlišeny potvrzené a pouze plánované účasti. Aktualizovány indexy f/m/r/u/v a indexe_cz_1988; starý soubor s datem pouze rok odstraněn. V checkpointu doplněna nová větev a další přesné kroky. V kroku 13 opraven zastaralý stav čekající na status.
- Ověření: čerstvé načtení všech šesti profilů, eventu, šesti indexů a counters.json. Všechny entity mají typ, ID a inline sources; pořadí sedmi položek odpovídá plakátu; performed jsou pouze HNF a Radegast; venue_id 000002; nový index ukazuje na nový soubor; stará cesta vrací 404; čítače band 24 / venue 7 / event 12 / tour 0.
- Stav: status.json aktualizován, všechny entity, indexy a dokumentace znovu načteny a validovány; journal uzavřen jako committed.
