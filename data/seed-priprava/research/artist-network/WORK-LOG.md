# K&F – pracovní deník posledních pěti kroků

Tento soubor je krátká auditní stopa pro dohledání chyb v postupu. Obsahuje nejvýše pět posledních jednotlivých kroků; trvalé opravy a rozhodnutí se zapisují také do `REPAIR-LOG.md`. Časová zóna: Europe/Prague.

## Krok 9 – vytvoření koncertní sítě HNF
- Datum/čas: 2026-12-05, transakce připravena v 12:15 Europe/Prague
- Záměr: převést nově ověřené koncertní stopy HNF do aktivního staging katalogu a vytvořit skutečné vazby na místa a další kapely.
- Provedeno: vytvořeny profily Masomlejn 000002 a Buřinky II 000003; místa Palác kultury 000002, Palác Lucerna – Velký sál 000003 a Klub Žalák 000004; sedm eventů 000003–000009.
- Koncerty: Zborná 1985; 10 let punku 4. 10. 1986; Rockfest 1987; Rockfest 1988 – Tvrdé jádro; Rock Bilance 88 v Lucerně 3. 12. 1988; poslední koncert HNF v Žaláku 11. 12. 1988; Live Brno-Musilka 1988.
- Vazby: všech sedm eventů propojeno s HNF 000001; poslední koncert navíc s Masomlejnem 000002 a Buřinkami II 000003. Rockfesty propojeny s Palácem kultury, Rock Bilance s Lucernou a poslední koncert se Žalákem. Musilka zůstává bez venue_id, dokud nebude prostor přesně identifikován.
- Zdroje: ČT Bigbít, Paměť národa, dobový fanzin Za 2 piva, Punk.cz, Fobiazine, Patriot magazín a oficiální informace o místech. Každý zdroj je uložen přímo u příslušné entity.
- Ověření: profily, místa, eventy a indexy byly znovu načteny z GitHubu; ID, typy, source pole, line-up vazby a čítače odpovídají. Čítače: band 3, venue 4, event 9, tour 0.
- Stav: katalogové soubory, indexy, checkpoint, pracovní deník i status.json byly zpětně ověřeny; journal byl následně uzavřen jako committed.


## Krok 10 – Rockový kolotoč, Bratislava 1987
- Datum/čas: 2026-12-05 19:10–19:25 Europe/Prague
- Záměr: navázat na HNF koncertní síť a ověřit konkrétní slovenskou koncertní stopu z roku 1987.
- Provedeno: znovu prověřen oficiální koncertní archiv Zóny A, její historie a diskografie; porovnáno se setlist.fm, dochovaným záznamem koncertu a registrem architektury Mladé Gardy.
- Zjištění: Rockový kolotoč se konal 11. 4. 1987 na Mladé Gardě v Bratislavě. Potvrzeni Zóna A, HNF a Masomlejn. Přesný sál a případní další účinkující nejsou doloženi.
- Změněné soubory/ID: band 000004 (Zóna A), venue 000005 (Internát Mladá Garda), event 000010; indexy indexb_sk_z.json, indexv_sk.json a indexe_sk_1987.json; counters.json; checkpoint README.
- Zdroje: https://www.zonaa.sk/koncerty.html ; https://www.zonaa.sk/historia.html ; https://www.zonaa.sk/diskografia.html ; https://www.setlist.fm/setlist/hrdinove-nove-fronty/1987/unknown-venue-bratislava-slovakia-33d1a0d5.html ; https://www.youtube.com/watch?v=uVoCQH2BbeI ; https://register-architektury.sk/objekt/259-internat-mlada-garda ; https://garda.sk/faq/ .
- Ověření: čerstvé načtení všech tří entit a tří indexů z GitHubu; JSON parsování, typy, ID, datum, tři lineup vazby, venue vazba, inline zdroje a čítače prošly. Produkční import neproveden.
- Stav: status.json aktualizován, všechny soubory znovu načteny a validovány; journal uzavřen jako committed.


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
- Stav: katalogové zápisy a indexy ověřeny; čeká se na aktualizaci statusu a závěrečné uzavření journalu.
