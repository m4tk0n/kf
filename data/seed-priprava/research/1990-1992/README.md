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


## Samostatná rešeršní větev – Extip / Ex-Tip: koncerty, kapely a místa

Výchozí profil kapely: `b000044E`, `data/band/SK/E/b000044E_extip.json`. Při rešerši se zachovávají varianty názvu Extip, Ex-Tip a Ex Tip; jejich výskyt se nesmí automaticky považovat za jinou kapelu. Současně je nutné oddělovat potvrzené koncerty od pouhých diskografických a historických zmínek.

### Zásadní ověřené historické a publikační stopy
- Projekt Punk / Encyklopedie československé alternativní scény uvádí Extip v Bratislavě, období 1981–1985 a od 1988 dále, a eviduje dochované nahrávky Demo (1983), Praha Live (1989), Punk's Not Dead (1990), album Extip (1991) a Demo (1992). Zdroj: https://www.projektpunk.cz/online/Extip
- Musicbase popisuje sestavu a personální změny: v roce 1982 Miki Mikuška, Sveťo Korbeľ, Horňák a Peter „Ozi“ Hurtig; Korbeľ a Hurtig odešli do Zóny A v dubnu 1984; obnovení Extipu v únoru 1988. Dále potvrzuje kazetu Praha Live z koncertu Na Chmelnici 28. 10. 1989. Zdroj: https://musicbase.net/extip
- Rozhovor se Sveťom Korbeľem v Denníku N potvrzuje, že v roce 1991 zažil koncert The Exploited v bratislavském PKO. Neuvádí však Extip jako účinkujícího; potvrzuje pouze jeho osobní vzpomínku na koncert. Zdroj: https://dennikn.sk/947016/sveto-korbel-keby-som-dnes-nemal-spievat-o-vsetkom-cim-uz-nezijem-nespievam-takmer-nic/
- Fanzin In Flagranti č. 15 (březen 1991) obsahoval rodokmen Extipu; digitalizovaný archiv čísel 11 a 15: https://muzika-komunika.blogspot.com/2010/09/
- Fobia Zine potvrzuje historii kapely a sestavu spojenou s debutem: Miki Mikuška, Sveťo Korbeľ a Tibor Čech; debut vyšel původně v roce 1991. Zdroj: https://www.fobiazine.net/article/10520/extip-extip
- Akademická studie o punku v Československu výslovně zmiňuje účast Extipu na bratislavské akci Vianoce bez násilia 21. 12. 1989 a cituje jeho vystoupení. Zdroj: https://www.academia.edu/122621159/Punk_and_Oi_Rebellion_Music_and_commodification_of_the_youth_subcultures_in_Czechoslovakia_at_the_turn_of_the_1980_90s
- Rozhovor v týdeníku .týždeň popisuje bratislavské koncertní podmínky a ranou punkovou scénu; je podpůrným kontextovým pramenem, nikoli seznamem konkrétních akcí Extipu. Zdroj: https://www.tyzden.sk/casopis/4439/trvame-na-buducnosti/

### Ověřené a již existující eventy s Extipem v katalogu
Následující eventy byly nalezeny vyhledáním vazby `b000044E`; před založením nových akcí se musí vždy kontrolovat, zda už v katalogu existují:

- `e000183T` – 7. 6. 1991, Bratislava, The Exploited + Extip, PKO. Profil The Exploited je `b000027T`, venue PKO `v000029P`. Dobový/retrospektivní rozhovor se Sveťom Korbeľem potvrzuje, že na koncertě The Exploited v PKO byl; ShowSpace a Concert Archives nezávisle katalogizují The Exploited v PKO dne 7. 6. 1991. Zdroje: https://dennikn.sk/947016/sveto-korbel-keby-som-dnes-nemal-spievat-o-vsetkom-cim-uz-nezijem-nespievam-takmer-nic/ ; https://www.showspace.org/venue/park-kultury-a-oddychu ; https://cdn-2.concertarchives.org/venues/park-kultury-a-oddychu . Úplný line-up The Exploited + Extip je veden v existujícím eventu, ale dostupné nezávislé databáze potvrzují přímo pouze The Exploited.
- `e000104K` – 6. 7. 1991, Martin, Amfiteáter; Zóna A, Extip a Hasiaci prístroj. Oficiální archiv Zóny A uvádí datum, město, amfiteátr i oba hosty. Venue profil `v000043A` a band profily `b000022Z`, `b000044E`, `b000164H` již existují. Zdroj: https://www.zonaa.sk/koncerty.html
- `e000072K` – 18. 9. 1992, Děčín, Amfiteáter; Zóna A, Slobodná Európa, Extip a Money Factor. Zdroj: https://www.zonaa.sk/koncerty.html
- `e000074K` – 1. 5. 1992, Bratislava, A-klub; Zóna A, Extip, Garden a Sides. Zdroj: https://www.zonaa.sk/koncerty.html
- `e000110K` a `e000109K` (Zvolen a Bratislava, září 1990) nejsou ve stávajících line-upech Extipu; nepřidávat bez důkazu. Podobně samotné dočasné personální propojení členů Extipu se Zónou A v únoru 1990 neznamená automaticky, že Extip na těchto koncertech vystoupil.
- V katalogu jsou další starší a novější eventy s ID `b000044E`, včetně akcí Zóny A z let 1989–1990, koncertů Paradoxu z let 1983–1984 a akcí z let 2007, 2008 a 2011. U těchto záznamů je třeba individuálně ověřit, zda jde o skutečnou koncertní účast Extipu, historickou sestavu, nebo chybné propojení ID. Zejména vazby Extipu na eventy Paradoxu z roku 1983 vyžadují kontrolu podle dobových pramenů a sestav; nesmějí být bez dalšího považovány za potvrzené.

### Prověření místa PKO, Bratislava
- ShowSpace eviduje Park kultúry a oddychu v Bratislavě, adresu Nábrežie arm. gen. L. Svobodu 3 a koncert The Exploited 7. 6. 1991: https://www.showspace.org/venue/park-kultury-a-oddychu
- Concert Archives uvádí stejný koncert The Exploited v PKO 7. 6. 1991: https://cdn-2.concertarchives.org/venues/park-kultury-a-oddychu
- Slovenský Register modernej architektúry uvádí PKO na adrese Nábrežie L. Svobodu 3 a popisuje komplex bývalých pavilonů Dunajských veletrhů: https://register-architektury.sk/index.php/sk/objekt/112-pko-byv-dunajske-velrhy
- Odborná studie Geographia Slovaca popisuje PKO jako kulturní areál u Dunaje, užívaný pro kulturní akce do roku 2010: https://www.sav.sk/journals/uploads/03081307Suska_Geographia_Slovaca.pdf
- Závěr: venue `v000029P` je možné dále zpřesnit plným názvem Park kultúry a oddychu a adresou; samotný koncert The Exploited v areálu 7. 6. 1991 je potvrzen více prameny. Je však nutné zachovat rozdíl mezi potvrzením The Exploited a úplným line-upem eventu včetně Extipu.

### Zásada pro další dohledávání Extipu
U každé akce s neurčitým místem se musí souběžně prověřit:
1. všechny účinkující kapely – jejich vlastní koncertní archivy, diskografie (pozor na záměnu živých a studiových stop), profily, rozhovory a další akce ve stejném městě/období;
2. místo konání – varianty názvu, dobové názvy budov, adresy, historie objektu, lokální kroniky a kulturní instituce;
3. publikace a dobové prameny – fanziny, regionální tisk, plakáty, knihy, akademické studie, rozhovory a koncertní databáze.

Každou stopu ukládat s přesným rozlišením, co skutečně potvrzuje. Není-li venue pro konkrétní event doloženo, ponechat `venue_id: null` nebo neověřenou vazbu; nikdy nepřenášet venue z jiného koncertu jen proto, že kapela hrála ve stejném městě. U každé nalezené akce prověřit a aktualizovat profily všech účinkujících a venue, nikoli pouze Extip.



### Extip – rozšíření koncertní stopy 2010–2013 (doplnění 14. 12. 2026)

#### Nové koncertní záznamy a doplnění profilů

- 26. 11. 2010 – Prievidza, Diwadlo (e000702E): PUNKGEN uvádí Extip v Diwadle. Záznam je v katalogu zapsán jako archivní koncertní položka; samostatný report z uskutečněné akce nebyl nalezen. Venue v000287D.
- 27. 11. 2010 – Hlohovec, Brooklyn (e000703E): PUNKGEN uvádí Extip v Brooklynu. Samostatný post-event report nebyl nalezen. Venue v000288B.
- 4. 12. 2010 – Malacky, Bašta Pub (e000704E): PUNKGEN uvádí Extip v Bašta Pubu. Samostatný post-event report nebyl nalezen. Venue v000289B.
- 10. 12. 2010 – Bratislava, Randal Club (e000705E): PUNKGEN uvádí Extip, Raptor 04 a The Pelikanos. Raptor 04 má profil b001313R; The Pelikanos b000301P. Záznam není označen jako zrušený, ale samostatný post-event report zatím nebyl nalezen. Venue v000089R.
- 30. 4. 2011 – Levice, Rakwa (e000709K): PUNKGEN uvádí koncert/křest split CD Už nás nič nedelí v 18:00 a line-up Šoková Terapia (b001316S), Flaška visočini (b001317F), Extip (b000044E), Na Smiech (b001318N) a Uhol Dopadu (b000543U). Oznámení Fobiazine a Punk.cz z 2. 5. 2011 potvrzují vydání splitu, nikoli samostatně uskutečnění koncertu. PUNKGEN je zdrojem data, místa a line-upu. Rakwa zatím nemá venue ID: dohledané fotografie a další archivní zmínky potvrzují užívání názvu Rakwa v Levicích, ale nepodařilo se určit přesnou adresu ani spolehlivě spojit dobový prostor s jiným pozdějším podnikem stejného či podobného názvu. Proto venue_id zůstává null.
- 4. 6. 2011 – Púchov, Queens pub (e000288K): existující event Extip + Načo Názov (b000069N) podle PUNKGEN. Nepřidávat duplicitní event.
- 2. 7. 2011 – Praha, Vagon (e000707E): Extip + The Unholy Preachers (b001315T) podle Bandzone a předkoncertní pozvánky Punk.cz. Vagon v000153V, adresa Národní 961/25. Pozvánka sama o sobě nedokládá, že akce skutečně proběhla; katalogový záznam zachovává typ pramene.
- 28. 10. 2011 – Bratislava, Randal Club (e000708E): PUNKGEN uvádí oslavu 30 let Extipu. Záznam není označen jako zrušený, samostatný report nebyl nalezen.
- 15./16. 2. 2013 – Pardubice, Ponorka (e000710R): archiv Existence Nové Doby uvádí Rocknerolovou Parbu – Extip tour, Extip + Princovia + Existence Nové Doby dne 15. 2. 2013 od 20:00. Regionální archiv Ponorky uvádí 16. 2. 2013 Rock'n'rollový večer by Demo. Datum zůstává rozporné; v eventu jsou zachována obě tvrzení a datum v hlavních polích zůstává na přesnosti měsíce. Venue v000291P, adresa Jiráskova 29, Pardubice.

#### Kapely a publikace z levického křtu 30. 4. 2011

- Šoková Terapia: Bandzone uvádí vznik v roce 2005 pod názvem Eternity, přejmenování na Šokovou Terapiu v roce 2007, původ v Levicích a ukončení činnosti v roce 2012. Split Už nás nič nedelí potvrzuje Fobiazine (2. 5. 2011). Profil b001316S.
- Flaška visočini: Bandzone a Bandcamp uvádějí Temelín; Bandzone uvádí vznik na přelomu let 2007/2008 a sestavu Klobouk, Luigi a Finč. Split s Šokovou terapií potvrzuje Fobiazine. Profil b001317F.
- Na Smiech: Bandzone uvádí Revúcu a vznik v roce 2003. Rozhovor PUNKGEN z 14. 1. 2013 uvádí vznik kolem června 2003, Wrba a Vajca a bubeníka Faluse; Bandzone uvádí bubeníka Joža. Rozpor v osobním jménu bubeníka se nesjednocuje. Profil b001318N.
- Uhol Dopadu: existující profil b000543U, původ Dubnica nad Váhom; GREGI.NET v březnu 2012 popisuje sestavu a vznik na jaře 2008. U levického koncertu je aktualizován zdroj PUNKGEN.
- Extip: profil b000044E doplněn o levický koncert a další stopy z let 2010–2013.

#### Polička 22. 12. 2012 – neuzavřený rozpor, nevytvářet zatím Extip event

Oficiální koncertní archiv Existence Nové Doby uvádí 22. 12. 2012 v 19:00 v Divadelním klubu v Poličce akci Rock and Rollovy vecer by Demo – Extip tour s Extipem, Princovia, Vyčurat a spát, Mletý standard, Sour Bitch a Existence Nové Doby. Naproti tomu městský kulturní kalendář Poličky (Jitřenka, prosinec 2012) uvádí na stejný den a čas Číratý Vánoce v Divadelním klubu s line-upem Spots, Vision Days, Zatrest, E.N.D., Echo Echo a Inseminační stanice. Bandzone archivy Zatrest a Vision Days potvrzují tento druhý line-up. Zdroje tedy popisují dvě různé akce na stejném místě a ve stejný den/čas; nelze bezpečně sloučit lineupy ani automaticky přidat Extip do eventu Číratý Vánoce. Dokud nebude nalezen plakát, další dobový tisk, klubový záznam nebo vysvětlení pořadatele, Extip event pro Poličku nezakládat.

Divadelní klub je veden pod existujícím profilem v000267D, adresa Vrchlického 53, Polička; nově dohledaná historie a rozpor koncertního programu 22. 12. 2012 byly sloučeny do tohoto záznamu. Oficiální web Divadelního klubu uvádí zahájení stavebních prací v lednu 2003, kolaudaci 12. 2. 2004 a slavnostní otevření o týden později; městský kalendář potvrzuje program Číraté Vánoce 22. 12. 2012, nikoli Extip tour.

#### Zdroje k novým stopám

- PUNKGEN – koncerty 2010: https://punkgen.sk/koncerty.php?year=2010
- PUNKGEN – koncerty 2011: https://punkgen.sk/koncerty.php?year=2011
- Bandzone – Šoková Terapia: https://bandzone.cz/sokovaterapia
- Bandzone – Flaška visočini: https://bandzone.cz/flaskavisocini
- Bandcamp – Flaška Visočini: https://flaskavisocini.bandcamp.com/
- Bandzone – Na Smiech: https://bandzone.cz/nasmiech
- PUNKGEN – rozhovor Na Smiech: https://punkgen.sk/interview.php?with=nasmiech
- Fobiazine – split Flaška visočini / Šoková Terapia: https://www.fobiazine.net/news_detail/5087/flaska-visocini-a-sokova-terapia-vydali-split-cd
- Punk.cz – Už nás nič nedelí: https://www.punk.cz/index.asp?menu=623record&pgf0=1260&tot0=1909
- GREGI.NET – Uhol Dopadu: https://www.gregi.net/clanky/profil-tyzdna-uhol-dopadu/
- Bandzone – Extip + The Unholy Preachers: https://bandzone.cz/koncert/19275-praha-vagon-extip-a-the-unholy-preachers
- Punk.cz – pozvánka Extip / Vagon: https://www.punk.cz/index.asp?menu=3&record=13592
- Existence Nové Doby – koncertní archiv: https://www.existencenovedoby.com/index.php?page=koncerty
- Ponorka – oficiální web: https://rcponorka.cz/
- Divadelní klub Polička – historie a kontakt: https://www.divadelniklub.cz/o-klubu/ ; https://www.divadelniklub.cz/kontakt/
- Město Polička – Jitřenka, prosinec 2012: https://policka.org/jitrenka/Jitrenka-2012-12.pdf#page=9
- Východní-Čechy.info – Divadelní klub Polička: https://www.vychodni-cechy.info/policka/9_1202_divadelni-klub/




### Extip – Pekný, škaredý deň Tour 2017 a TOHC Fest 2018 (doplnění 14. 12. 2026)

#### Pekný, škaredý deň Tour 2017 – deset zastávek

Tisková zpráva zveřejněná Punk.cz 20. 9. 2017 a článek Hudba.sk z 19. 9. 2017 (informace od manažera Extipu Romana Fecka) uvádějí deset plánovaných koncertů turné. Turné má ID t000004P v indexu indext_2017.json a všech deset eventů na něj odkazuje v poli tour_id. Jednotlivé eventy jsou založeny v katalogu s ID a line-upy hostů:

1. 22. 9. 2017 – Žilina, Klub Kolečko: Extip, Disident, PPL – Priatelia Padajúceho Lístia. Event e000709E; venue v000292K; PPL b001316P; Disident b000359D. PUNKGEN archiv potvrzuje datum, místo a všechny tři kapely.
2. 23. 9. 2017 – Trnava, City Club: Extip, Bratislavské Dievčatá. Event e000713E; venue v000294C; kapela b000527B.
3. 30. 9. 2017 – Trenčín, Klub Lúč: Extip, Bratia Hrčkovci. Event e000714E; venue v000097K; projekt Bratia Hrčkovci b001328B. Klub Lúč má doplněnou adresu Kniežaťa Pribinu 3.
4. 7. 10. 2017 – Bratislava, Randal Club: Extip, Lord Alex. Event e000715E; venue v000089R; Lord Alex b000045L.
5. 10. 11. 2017 – Poprad, Rock Fabric: Extip, Bratislavské Dievčatá. Event e000716E; venue v000295R. Místní noviny Poprad z 8. 11. 2017 koncert předem oznamují a potvrzují hostující kapelu.
6. 11. 11. 2017 – Nitra, Nová Pekáreň: Extip, Bratislavské Dievčatá. Event e000717E; venue v000296N, Rázusova 2.
7. 1. 12. 2017 – Praha, Klub 007 Strahov: Extip, Bratislavské Dievčatá. Event e000718E; venue v000006K, Chaloupeckého 1903/6. Fobia Zine zveřejnil předkoncertní oznámení z 28. 11. 2017; nejde o post-event report, takže uskutečnění koncertu zatím není nezávisle potvrzeno.
8. 2. 12. 2017 – Brno, Eleven Club: Extip, Bratislavské Dievčatá. Event e000719E; venue v000188E, Dominikánská 347/11. Klub ukončil provoz v únoru 2022.
9. 15. 12. 2017 – Banská Bystrica, Klub 77: Extip, JB, Chudáci. Event e000720E; venue v000297K, Horná 54; Chudáci b001329C, JB b001330J. Místní článek BBonline z 14. 12. 2017 výslovně uvádí všechny tři kapely. JB je vedeno jako samostatný pracovní profil podle dobového názvu; případná totožnost s pozdějším označením JB – Kings of Dirty Rock'n'roll není potvrzena a není sloučena.
10. 16. 12. 2017 – Košice, Collosseum Club: Extip, Cliftons. Event e000721E; venue v000105C, hlavní vchod Dominikánske námestie 35; Cliftons b000312C. Report ZPH Music z 20. 12. 2017 potvrzuje, že se závěrečný koncert uskutečnil.

**Rozlišení síly pramenů:** Punk.cz a Hudba.sk jsou předkoncertní oznámení turné, nikoli důkaz uskutečnění každé jednotlivé zastávky. U Popradu je navíc lokální předkoncertní zpráva, u Banské Bystrice lokální program a u Košic následný report. U ostatních zastávek se nadále hledají nezávislé post-event reporty, fotografie, plakáty a archivní záznamy. V katalogu jsou proto zachovány typy pramenů a nelze z pouhého oznámení vyvozovat, že koncert určitě proběhl.

#### Profily a místa doplněné v souvislosti s turné 2017

- PPL – Priatelia padajúceho Lístia: existující profil b001316P doplněn o koncertní zdroje pro zastávku Extip tour v Žilině.
- Bratia Hrčkovci: nový profil b001328B, samostatný akustický projekt bratrů Jána a Jakuba Hrčkových. Nesmí se zaměnit s pozdějším Parketovým Levem, který vznikl na jeho základech.
- Chudáci: nový profil b001329C, Banská Bystrica, působení s přestávkami od roku 2010 podle Bandcampu.
- JB: nový pracovní profil b001330J pro doložený název JB z Banské Bystrice. Zdroje z let 2015 a 2018 užívají plnější označení JB – Kings of Dirty Rock'n'roll, ale spojení s JB z roku 2017 není zatím prokázáno.
- Klub Kolečko byl sloučen do již existujícího profilu v000292K; nové venue profily: City Club Trnava v000294C, Rock Fabric v000295R, Nová Pekáreň v000296N a Klub 77 v000297K.
- Aktualizované existující venue profily: Klub Lúč v000097K (adresa Kniežaťa Pribinu 3), Eleven Club v000188E (Dominikánská 347/11), Collosseum v000105C (hlavní vchod Dominikánske námestie 35) a Randal Club v000089R.
- ROCK Fabric v000295R: dvě katalogové stránky uvádějí Podtatranská 149/7, zatímco ticketingový katalog uvádí Podtatranská 147/11. Rozpor je uložen v samostatném zdroji S4; profil ponechává variantu 149/7 podpořenou dvěma zdroji.
- Extip profil b000044E doplněn o přehled desetizastávkového turné a následný report z Košic. Lord Alex b000045L a Cliftons b000312C mají doplněny příslušné zdroje.

#### TOHC Fest Music 2018 – Duchonka, malá pláž

Event e000711T byl založen pro TOHC Fest Music v areálu Duchonka, malá pláž, Prašice. Bandzone uvádí termín 6.–8. 7. 2018; PUNKGEN v kalendáři uvádí 6.–7. 7. 2018. Obě tvrzení jsou zachována v date_claims. Venue je existující v000189D, jeho profil byl doplněn o zdroj Bandzone a festivalovou stopu.

Bandzone uvádí 16 pojmenovaných kapel: Extip, True Reason, Beautiful Bastards, Ilegality, Začiatok Konca, Head2Down, TPS CREW, Coldblooded, Marked As An Enemy, Flashback, Meresiew, Happy Cocks, Editor, Barricade, Mr.Dynaboom a From Our Hands. Samostatný archiv odehraných koncertů Kazostroje uvádí TOHC Fest Music 6. 7. 2018, čímž potvrzuje ještě sedmnáctou kapelu Kazostroj. PUNKGEN uvádí deset jmen a elipsu; Bandzone uvádí šest dalších nejmenovaných účinkujících. Do eventu je zapsáno 17 identifikovaných kapel a pět dalších jmen zůstává neznámých; root pole band_ids je proto označeno jako neúplné.

Nové profily vytvořené pro identifikované kapely:
- TPS CREW b001319T – Topoľčany; datum 20. 5. 2017 u videa „Vznik“ není považováno za prokázaný rok založení kapely.
- Coldblooded b001320C – Bánovce nad Bebravou; Bandzone uvádí vznik na konci roku 2007 a debut Noise in Your Head (2015).
- Marked As An Enemy b001321M – profil Bandzone lokalizuje do Prahy.
- Flashback b001322F – Hradec Králové; profil uvádí vznik v roce 2015.
- Meresiew b001323M – Tábor; Bandzone uvádí vznik v roce 2007.
- Happy Cocks b001324H – Nitra; Bandzone uvádí vznik v srpnu 1999.
- Mr.Dynaboom b001325M – Žabčice; Bandzone uvádí vznik kolem roku 2000.
- From Our Hands b001326F – Bratislava; Bandzone uvádí vznik v lednu 2007.
- Kazostroj b000757K – Bánovce nad Bebravou; Bandzone uvádí vznik v létě 2017 a v archivu odehraných koncertů potvrzuje účast na TOHC Fest Music 6. 7. 2018.

Další zdroje:
- Punk.cz – turné Extipu: https://www.punk.cz/index.asp?menu=3&record=20343
- Hudba.sk – turné Extipu: https://hudba.zoznam.sk/spravy/19-09-2017-kapela-extip-na-turne-oprasi-svoj-kultovy-album-pekny-skaredy-den/
- PUNKGEN – koncerty 2017: https://punkgen.sk/koncerty.php?year=2017
- ZPH Music – report Košice 16. 12. 2017: https://zphmusic.sk/articles/reports/pekny-skaredy-extip
- TOHC Fest Music 2018 – Bandzone: https://bandzone.cz/koncert/454245-2018-07-06-truereason-duchonka-mala-plaz
- Kazostroj – archiv odehraných koncertů: https://bandzone.cz/kazostroj?at=info
- PUNKGEN – koncerty 2018: https://punkgen.sk/koncerty.php?year=2018
- Emefka – festivalový přehled 2018: https://emefka.sk/chronologicky-zoznam-vacsich-aj-mensich-hudobnych-festivalov-na-slovensku/
