# Rešerše: koncerty, kapely a místa kolem roku 1990

Aktualizováno: 2026-12-14

## Rozsah
Pracovní okno: 1988–1992. Základní síť koncertů Zóny A v Československu slouží jako vstupní rozcestník; jednotlivé akce se ověřují proti katalogu a následně se dohledávají úplné sestavy, venue a další koncertní vazby.

## Ověřené zdroje a síť akcí

### Zóna A – oficiální koncertní archiv
Oficiální archiv Zóny A uvádí pro rok 1990 mimo jiné:
- 14. 1. 1990 – Praha, Lucerna, Excentrici z poschodí 0; hosté Plexis a Svatý Vincent.
- 20. 2. 1990 – Brno-Tuřany; Pydžama Porno, Zeměžluč a Ex Tip.
- 22. 2. 1990 – Žďár nad Sázavou; Pydžama Porno a Ex Tip.
- 23. 2. 1990 – Trnava, Kopánka; Pydžama Porno, Slobodná Európa a Ex Tip.
- 24. 2. 1990 – Bratislava, DK Vajnorská, Víkend plný Punku; Pydžama Porno, Slobodná Európa a Ex Tip.
- 23. 3. 1990 – Bratislava, PKO, Punk's Not Dead; Tři sestry, Slobodná Európa a Plexis.
- 24. 3. 1990 – Bratislava, DK Ovsište; The Premiere.
- 19. 4. 1990 – Praha, Lucerna, Akce Punk; Tři sestry, Šanov, Plexis a Slobodná Európa.
- 23. 6. 1990 – Vídeň, Flohmarkt.
- 24.–25. 9. 1990 – Zvolen, Dom kultúry a Bratislava, PKO; Anhrefn a Šanov.
- 22. 9. 1990 – Vídeň, Flex; Šanov.
- 6.–12. 5. 1990 – italské zastávky v Turíně, Bologni a Miláně; na některých jsou uvedeni další účinkující.

Většina výše uvedených československých koncertů už v katalogu K&F existuje jako samostatný event. Při kontrole proto nebyly zakládány duplicitní eventy. Je nutné pokračovat kontrolou úplnosti všech band_ids a ověřit, zda každý host uvedený v archivu má správné samostatné ID.

Zdroj: https://www.zonaa.sk/koncerty.html

### Další ověřené historické souvislosti
- Studie o československém punku uvádí, že první oficiální punkový koncert v Praze se konal v Paláci kultury v lednu 1990; v dubnu 1990 vyšla kompilace Rebelie se sedmi kapelami.
- Česká televize – Bigbít popisuje hlavní koncertní místa pozdních 80. let: Junior klub Na Chmelnici, Opatov, Jahodnice a Klub 007 v Praze; mimo Prahu brněnskou Křenovou a ostravský Žalák. Tyto kluby a lokality jsou prioritní pro hledání pokračujících akcí v letech 1989–1992.
- Kompilace Punk's Not Dead (Punc, 1990) obsahuje Davovou psychózu, E!E, Ex Tip, Slobodnou Európu, Telex, Visací zámek, Znouzectnost a Zónu A. Jde o důležitý seznam kapel a nahrávací/labelovou stopu, nikoli sama o sobě o doklad společného koncertu.

Zdroje:
- https://www.thomasconner.info/uploads/1/2/8/3/12837634/czechoslovakia.pdf
- https://www.ceskatelevize.cz/specialy/bigbit/ceskoslovensko/punk-hardcore/clanky/195-rozdeleni-tuzemske-punkove-sceny-druha-polovina-80-let/
- https://www.czechmusic.net/record.php?id=8219-Punk-s-Not-Dead&lang=CZ
- https://old.visaci.cz/cs/album/punk-s-not-dead

## Venue: Trnava – Kopánka
Nově založen profil:
- `v000285K` – Kultúrny dom Kopánka, Trnava.
- Město Trnava potvrzuje, že objekt stojí na Ľudovej ulici od 70. let; historické názvy zahrnují Kultúrny dom Augustína Kubána (KDAK), Kubáň a Argentína.
- Oficiální městský kulturní zdroj doplňuje využití objektu a jeho historii.
- Archiv Zóny A uvádí 23. 2. 1990 „Trnava, Kopánka“. Zatím však neprokazuje, že koncert proběhl přímo v tomto kulturním domě. Event `e000116K` proto zůstává bez venue_id; jeho pole venue_id bylo opraveno na neověřené. Venue profil není s eventem automaticky propojen.

Zdroje:
- https://www.trnava.sk/aktualita/13153/kulturny-dom-kopanka-oziva-v-novom-sate
- https://kultura.trnava.sk/novinky/ziskajte-do-prenajmu-vynovenu-salu-v-kulturnom-dome-kopanka
- https://www.zonaa.sk/koncerty.html

## Prioritní další kroky
1. Ověřit, zda „Trnava, Kopánka“ 23. 2. 1990 označuje přímo Kultúrny dom Kopánka/KD Augustína Kubána, nebo pouze městskou část.
2. Projít úplné line-upy existujících eventů Zóny A z let 1989–1992 a porovnat je s profily všech hostujících kapel.
3. Rozšířit rešerši mimo Zónu A: Šanov 1, Slobodná Európa, Ex Tip, Zeměžluč, Radegast, E!E, Telex, Visací zámek, Znouzectnost, Davová psychóza, The Premiere a regionální kapely.
4. Vytěžit dobové fanziny Mašurkovské podzemné, Sračka, Attack, Punk Revue, Oslí uši a Voknoviny; u každé akce zaznamenat přesnost data, kompletní sestavu a identifikaci místa.
5. U každé nově nalezené akce bez odkladu zkontrolovat existenci eventu, všech band profilů a venue; aktualizovat katalogové JSON a příslušné indexy podle pravidel K&F.

## Stav katalogových zápisů v tomto běhu
- Vytvořen venue profil `v000285K` a doplněn do `index/indexv_SK_K.json`.
- Opraveno ověření `/venue_id` u eventu `e000116K`: konkrétní budova není zatím doložena.
- Již existující eventy nebyly duplikovány.
