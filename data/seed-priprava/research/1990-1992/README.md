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


## Nový nález – Brno-Tuřany, květen 1989: Velký problém

Dobová reportáž Punk.cz „Report: Brno – Tuřany – květen 1989“ uvádí šest kapel: Nicota, Velký Problém, Vzor 60, S.R.K., Zóna A a Zeměžluč. Text výslovně popisuje Nicotu jako první a Velký problém jako závěrečnou kapelu večera. Česká televize – Bigbít nezávisle uvádí, že na znojemské scéně konce 80. let působily dva soubory: Velký problém a Nicota; profil Nicoty navíc říká, že vznikla na troskách Velkého problému.

### Změny v katalogu
- Založen samostatný profil Velký problém: `b001311V`, cesta `data/band/CZ/V/b001311V_velky-problem.json`.
- Doplněn `index/indexb_CZ_V.json`.
- Aktualizován event `e000135K` – Brno-Tuřany, 19. 5. 1989; doplněn účinkující `b001311V` a druhý zdroj.
- Datum zůstává doloženo přesným dnem archivem Zóny A; reportáž Punk.cz uvádí pouze květen 1989. Shoda místa, měsíce a ostatních účinkujících podporuje identifikaci stejné akce, ale datum reportáže samo o sobě přesný den nepotvrzuje.
- Venue zůstává `null`: reportáž říká, že akci pořádal klub Křenová, nikoli že se konala v prostorách Křenové. Nepřevádět pořadatele automaticky na místo konání.

Zdroje:
- https://www.punk.cz/index.asp?menu=3&record=10960
- https://www.ceskatelevize.cz/specialy/bigbit/ceskoslovensko/80-leta/clanky/224-ceskomoravska-vysocina-moravska-cast/
- https://www.ceskatelevize.cz/specialy/bigbit/ceskoslovensko/kapely/2681-nicota/
- https://www.zonaa.sk/koncerty.html

## Kontrola dalších eventů Zóny A z roku 1991
Při kontrole již existujících eventů 17.–21. 4. 1991 byly nalezeny tři samostatné koncerty:
- `e000107K` – 17. 4. 1991, České Budějovice; archiv Zóny A uvádí pouze Zónu A.
- `e000106K` – 18. 4. 1991, Třebíč; archiv Zóny A uvádí pouze Zónu A.
- `e000105K` – 21. 4. 1991, Brno; archiv Zóny A uvádí pouze Zónu A.

Všechny tři záznamy mají přesné datum a město, ale `venue_id: null`. Cílené hledání dalších veřejných dokladů zatím nepřineslo spolehlivou identifikaci konkrétních prostorů ani dalších účinkujících. Venue ani spoluúčinkující proto nebyli domýšleni. Pokračovat přes lokální dobový tisk, plakáty, fanziny a klubové archivy.

## Otevřená venue stopa – Ostrava 1989
Event `e000133K` uvádí místo „Želák“, Ostrava; profil `v000058Z` zatím zachovává přesně tuto podobu podle archivu Zóny A. Česká televize ve svém historickém přehledu zmiňuje ostravský punkový klub „Žalák“. Možná jde o stejný název s odlišným zápisem, ale bez přímého důkazu není normalizace provedena. Je nutné ověřit, zda „Želák“ a „Žalák“ označují stejné místo.

Zdroj k historickému klubu:
https://www.ceskatelevize.cz/specialy/bigbit/ceskoslovensko/punk-hardcore/clanky/195-rozdeleni-tuzemske-punkove-sceny-druha-polovina-80-let/

## Další úkoly
1. Ověřit identitu ostravského „Želák“ / „Žalák“ a případně doplnit alternativní název, nikoli přepisovat zdrojovou podobu.
2. Dohledat konkrétní venue pro tři dubnové koncerty Zóny A 1991.
3. Prověřit úplné koncertní sestavy Zóny A v roce 1990 a 1991, zvláště tam, kde archiv uvádí pouze hlavní kapelu.
4. Pokračovat ve vyhledávání koncertů dalších českých a slovenských kapel 1988–1992 mimo archiv Zóny A.


## Zpřesnění ostravského venue – Želák / Žalák

Další prověření ukázalo, že ostravský punkový klub se správně nazýval **Žalák** a nacházel se v Mariánských Horách na rohu ulic Přemyslovců a Hudební, dům č. p. 503. Historický článek Magazínu PATRIOT potvrzuje jeho rockovou a punkovou koncertní historii; Česká televize jej uvádí mezi hlavními ostravskými punkovými místy druhé poloviny 80. let.

- Aktualizován profil `v000058Z`: kanonický název Žalák, adresa Přemyslovců 503 a nové historické zdroje.
- Event `e000133K` z 10. 6. 1989 nadále zachovává v názvu a původním zdroji doslovný zápis „Želák“.
- Vazba eventu na kanonický klub Žalák zůstává v katalogu jako pracovní identifikace, ale `field_verification /venue_id` je záměrně `false`: zatím nebyl nalezen nezávislý pramen, který by přímo spojil právě koncert Zóny A z 10. 6. 1989 s adresou Přemyslovců 503.

Zdroje:
- https://www.patriotmagazin.cz/zalak-kdysi-knajpa-ockeru-dnes-ji-drzi-marianskohorsti-patrioti-a-stamgasti
- https://www.ceskatelevize.cz/specialy/bigbit/ceskoslovensko/punk-hardcore/clanky/195-rozdeleni-tuzemske-punkove-sceny-druha-polovina-80-let/
- https://www.zonaa.sk/koncerty.html


## Zásadní oprava identity – Pidżama Porno (Polsko), turné 1990

Při prověřování účinkujících únorových koncertů Zóny A bylo zjištěno, že katalogový profil `b000126P` byl chybně veden jako česká kapela „Pydžama Porno“. Jde o polskou skupinu **Pidżama Porno** z Poznaně; zápis „Pydžama Porno“ v archivu Zóny A je pravopisná varianta / fonetický přepis, nikoli jiná kapela.

Oficiální web kapely potvrzuje vznik v prosinci 1987, první materiál z roku 1989, album Futurista nahrané v roce 1990 a turné po Československu. Cyfrowa Biblioteka Polskiej Piosenki potvrzuje punkrockový žánr a původ v Poznani. Hudební portál CGM uvádí, že československé turné v roce 1990 mělo 15 koncertů.

### Změny v katalogu
- Zachováno stabilní ID `b000126P`, ale profil přesunut do správné země a skupiny: `data/band/PL/P/b000126P_pidzama-porno.json`.
- Opraven název na „Pidżama Porno“, země na `PL`, město na Poznań, žánry na punk / punk rock a rok vzniku na 1987.
- Doplněny čtyři zdroje včetně oficiálního webu kapely, polské hudební encyklopedie a zprávy o patnáctikoncertním turné.
- Profil odstraněn z `index/indexb_CZ_P.json` a vložen do `index/indexb_PL_P.json`.
- Všechny eventy nadále používají stejné ID `b000126P`; vazby proto zůstávají stabilní. Původní zápis „Pydžama Porno“ je vysvětlen v popisu profilu.

### Zatím doložené československé zastávky z února 1990
- 20. 2. – Brno-Tuřany (`e000118K`).
- 22. 2. – Žďár nad Sázavou (`e000117K`).
- 23. 2. – Trnava, Kopánka (`e000116K`).
- 24. 2. – Bratislava, DK Vajnorská (`e000115K`).

Tyto čtyři zastávky jsou v archivu Zóny A uvedeny jako vystoupení Pydžama Porno. Dalších jedenáct koncertů z patnáctizastávkového československého turné zatím není identifikováno. Nebyly vytvářeny žádné odhadované eventy ani domýšlené trasy.

Zdroje:
- https://pidzamaporno.pl/press/
- https://bibliotekapiosenki.pl/zespoly/Pidzama_Porno
- https://cgm.pl/news/pidzama-porno-w-jarocinie/
- https://www.zonaa.sk/koncerty.html

## Další úkol – turné Pidżama Porno 1990
1. Vyhledat polské dobové koncertní recenze, plakáty a fanziny z československého turné.
2. Zjistit, zda existuje úplný itinerář všech 15 zastávek.
3. Pro každou doloženou zastávku ověřit přesné datum, město, venue a lokální předkapely.
4. Nepřidávat žádnou z dalších jedenácti zastávek bez samostatného eventového důkazu.


## Akce Punk – Lucerna, 19. 4. 1990: oprava interpretace sampleru

Při ověřování line-upu akce `e000068A` bylo dohledáno, že stejnojmenné LP obsahuje kromě živých záznamů také studiové nahrávky. Tracklist uvádí skladby Do řady! a Temelín, ale akademická studie výslovně upozorňuje, že tyto dvě kapely na koncertě nevystoupily; na LP byly zařazeny jejich studiové nahrávky. Samotný tracklist proto není kompletním ani spolehlivým seznamem živých účinkujících.

- V eventu `e000068A` zůstává živá sestava beze změny: Zóna A, Tři sestry, Šanov 1, Plexis a Slobodná Európa.
- Do řady! ani Temelín nebyly do `band_ids` doplněny.
- K eventu byly přidány akademická studie a databázový záznam LP s vysvětlením rozdílu mezi živými a studiovými stopami.

Zdroje:
- https://www.academia.edu/122621159/Punk_and_Oi_Rebellion_Music_and_commodification_of_the_youth_subcultures_in_Czechoslovakia_at_the_turn_of_the_1980_90s
- https://czechmusic.net/record.php?id=8080-Akce-punk
- https://www.zonaa.sk/koncerty.html


## Brno: Křenová jako pořadatel, Tuřany jako místo koncertu – nezaměňovat

Akademická studie o brněnské hardcore/punkové scéně potvrzuje, že mládežnické centrum na Křenové bylo hlavním lokálním centrem scény, koncerty se zde konaly od přibližně roku 1987 a klub byl uzavřen v roce 1990. Profil `v000060K` byl doplněn o tento kontext.

Dobová reportáž k akci v Brně-Tuřanech v květnu 1989 výslovně říká, že akci pořádal klub Křenová. To však není důkaz, že se koncert konal v klubu Křenová. Event `e000135K` proto zůstává bez potvrzeného `venue_id`.

Další dobové vzpomínky na koncerty v Tuřanech zmiňují kulturní dům Tuřany; historická encyklopedie Brna identifikuje tuřanskou sokolovnu na adrese Hanácká 38/448, dříve Kino Zora. Zatím ale chybí pramen, který by přímo spojil punkový koncert Zóny A z 19. 5. 1989 nebo koncert z 20. 2. 1990 právě s touto budovou. Sokolovna / Kino Zora je tedy pouze kandidátní stopa, nikoli potvrzené venue. Nebyl založen ani propojen nový profil místa.

Zdroje:
- https://is.muni.cz/el/fss/jaro2022/SOCb2023/um/nepovinna/13_Cisar_Koubek.pdf
- https://www.punk.cz/index.asp?menu=3&record=10960
- https://www.metal-line.cz/articles/koncert-argemy-v-brn-tuanech-zatkem-roku-1989-542
- https://encyklopedie.brna.cz/home-mmb/?acc=profil-domu&load=733


## Brno, Klub mládeže Křenová – doplnění line-upu 4. 4. 1989

Vzpomínková reportáž Punk.cz popisuje společný koncert v klubu Křenová na začátku dubna 1989 a uvádí pořadí Zóna A, Zeměžluč, S.R.K. a Vzor 60. Oficiální archiv Zóny A eviduje 4. 4. 1989 v klubu Křenová koncert Zóny A se Zeměžlučí a S.R.K. Shoda místa, období a prvních tří kapel silně ukazuje na stejnou akci.

- Do eventu `e000138K` doplněn `b000114V` – Vzor 60.
- Přidán druhý zdroj Punk.cz; reportáž neuvádí přesný den, proto přesné datum zůstává podloženo archivem Zóny A.
- Profil venue `v000060K` již obsahuje akademickou historii klubu a vysvětlení, že Křenová byla pořadatelem jiné akce v Tuřanech, nikoli nutně jejím místem.

Zdroj:
https://www.punk.cz/index.asp?menu=3&record=9896


## Deduplikace profilu Zeměžluč

Při aktualizaci dubnového koncertu Křenová byla zjištěna duplicitní identita kapely Zeměžluč:
- Kanonický profil `b000111Z` již pokrývá dlouhodobou historii, diskografii a většinu koncertních vazeb.
- Novější profil `b001251Z` měl stejný název, město Brno a žánry, ale používal jej pouze event Fest Pod Parou 2024.
- Zachováno kanonické ID `b000111Z`; do něj byly sloučeny zdroje České televize a CSMUSIC a doplněny prameny ke koncertům Křenová (duben 1989) a Tuřany (květen 1989).
- Event `e000665F` byl převeden z duplicitního ID na `b000111Z`.
- Duplicitní profil `b001251Z` byl odstraněn z indexu a repozitáře.

Tato deduplikace nemění identitu kapely ani její historické koncertní vazby; zachovává jedno kanonické ID napříč katalogem.

## Aktualizace všech profilů – Křenová 4. 4. 1989
Po doplnění Vzoru 60 do eventu `e000138K` byly aktualizovány profily všech čtyř doložených účinkujících:
- Zóna A – `b000022Z`
- Zeměžluč – `b000111Z`
- S.R.K. – `b000112S`
- Vzor 60 – `b000114V`

U každého profilu je doplněna koncertní stopa nebo zdroj, který dokládá společný koncert v klubu Křenová na začátku dubna 1989. Přesný den 4. 4. zůstává doložen oficiálním archivem Zóny A; reportáž Punk.cz uvádí pouze začátek dubna.


## Anhrefn – doložení živých nahrávek ze Zvolena a Bratislavy (září 1990)

LP `Live! Rhedeg I Bohemia` od Anhrefn uvádí, že nahrávky byly pořízeny 24. 9. 1990 ve Zvolenu a 25. 9. 1990 v Bratislavě. Tím se nezávisle potvrzují obě zářijové zastávky Zóny A s Anhrefn a Šanovem 1:
- `e000110K` – 24. 9. 1990, Zvolen, Dom kultúry.
- `e000109K` – 25. 9. 1990, Bratislava, PKO.

Do obou eventů a profilu Anhrefn `b000644A` byl přidán zdroj k živému albu. Nahrávka potvrzuje datum, město a účast Anhrefn; neidentifikuje sama o sobě přesné venue ani úplný line-up. Místa a další účinkující proto nadále dokládá oficiální archiv Zóny A.

Zdroj:
https://www.musik-sammler.de/release/anhrefn-live-rhedeg-i-bohemia-lp-1308573/
