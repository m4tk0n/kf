# Kontrola a doplňování účinkujících – 12. 12. 2026

## Rozsah katalogu
- Rekurzivní strom repozitáře `m4tk0n/kf` obsahoval při zahájení kontroly **658 eventových JSON souborů**.
- Tento dokument zaznamenává průběžnou dávkovou kontrolu; není tvrzením, že všech 658 akcí už bylo prověřeno.
- Postup: kontrola event JSON a zdrojových poznámek, identifikace každého jména, hledání existujícího band ID, založení profilu pouze pro doložené jméno, aktualizace indexu a event `band_ids`, následná kontrola zápisu.

## Eventy, u kterých byly doplněny nebo opraveny lineupy

### Síť Spínacího špendlíku
- `e000626S` Jaksi Taksi – `b000588J`
- `e000627S` Deratizéři – `b000589D`
- `e000628S` Destroyself – `b000076D`; Hysterics zůstává identitně nevyřešeno.
- `e000629S` Tass `b000587T`, N.V.Ú. `b000134N`, Konflikt `b000209K`; dva duplicitní event JSON soubory sjednoceny.
- `e000630S` IN Public iLL `b000487I`
- `e000631S` Čertůf punk `b000191C`, Tass `b000587T`, Ilegality `b000208I`; duplicitní soubory sjednoceny.
- `e000632S` Deratizéři `b000589D`, V.T.Marvin `b000071V`, Žabí Majer `b000593Z`, IN Public iLL `b000487I`, Model 77 `b000594M`, Kohout plaší smrt `b000411K`, Funkce šroubu `b000596F`; duplicitní soubory sjednoceny.
- `e000635S` VHS `b000455V`, Kohout plaší smrt `b000411K`; duplicitní soubory sjednoceny.
- `e000636S` Zkorodované potrubí `b000590Z`, Družba `b000282D`, Punk Floid `b000371P`, Země na Kabel (Z.N.K.) `b000598Z`.
- `e000637S` Barb Wire Dolls `b000452B`; Nick Cash je sólový účinkující, ne kapelní profil.
- `e000638S` Karpina `b000361K`, Ilegality `b000208I`, Barbar Punk `b000516B`, Nekultura `b000212N`, Barb Wire Dolls `b000452B`, The Wilderness `b000575T`; Analical destroy zůstává neidentifikováno.
- `e000639S` Barruth `b000597B`; Legalizace zůstává bez ověřeného profilu.
- `e000640S` Nick Cash (999) – sólový účinkující, zachován v eventu jako host, ne jako kapela.

### Další historické akce z archivů
- `e000318E` We-me-no `b000622W`
- `e000320E` Model 77 `b000594M`, Šanov 1 `b000008S`
- `e000321E` Model 77 `b000594M`
- `e000325E` Znouzectnost `b000014Z`
- `e000327E` Ilegality `b000208I`, Vision Days `b000072V`, Aggressive Tyrants `b000623A`, Nuit `b000624N`, Primitiv Plebs `b000625P`, K.Z.O. `b000626K`, S.P.D. `b000627S`
- `e000326E` Public Scandall `b000616P`
- `e000332E` Deverova chyba `b000607D`, Human Puppet `b000608H`, Illinoise `b000609I`, Rattle Bucket `b000610R`, Social Party `b000611S`
- `e000334E` The Fialky `b000349T`, Ohlašovna `b000615O`
- `e000356E` Zatracená generace `b000618Z`, Parkinson `b000603P`, MadFalls `b000236M`
- `e000358E` Plexis `b000012P`
- `e000360E` The Lights Of Reims `b000599T`, Trochumoc `b000600T`, Rusty Fox `b000601R`, Bidon `b000602B`; Jakoby Nic není přidáno, protože zdroj výslovně říká, že bylo nahrazeno Mletým Standardem.
- `e000365E` Zatracená generace `b000618Z`, Spiritus `b000619S`, Cross of Darkness `b000620C`, Snowblind `b000621S`
- `e000367E` Parkinson `b000603P`, Cod Livers `b000604C`, Existenc `b000605E`, Líheň `b000606L`
- `e000368E` Nausea `b000617N`, Cod Livers `b000604C`, Existenc `b000605E`
- `e000370E` Zatracená generace `b000618Z`, Spiritus `b000619S`; Myšlenková Křeč a Crooked Beats čekají na identifikaci.
- `e000372E` Líheň `b000606L`
- `e000379E` Líheň `b000606L`, Stone Free `b000612S`, Behind the Door `b000613B`, Dolls in the Factory `b000614D`

## Nové profily a rejstříky
Nové profily byly založeny v `data/band` a doplněny do odpovídajících `data/index/indexb_*.json`. Profily založené pouze z koncertního programu mají neznámou zemi, město, žánr a diskografii ponechané jako null/prázdné; nejde o domyšlené údaje. Identita těchto záznamů vyžaduje další rešerši.

## Prohlédnuté, ale v této dávce nezměněné záznamy
- `e000319E`, `e000322E`, `e000323E`, `e000324E`, `e000471Z`, `e000213K`, `e000210K`, `e000205D`, `e000423D`, `e000350E`, `e000220F`.
- U některých je doložen pouze jeden účinkující nebo chybí kompletní line-up; u dalších je třeba získat primární program/plakát před rozšířením.

## Otevřené identity a další úkoly
- Hysterics, PTV, Demontáž, Analical destroy, Legalizace, Myšlenková Křeč, Crooked Beats a další nejasné názvy je třeba ověřit samostatně.
- Zkontrolovat všechny duplicity event ID a sjednotit `band_ids` ve všech souborech.
- Pokračovat v systematickém procházení zbývajících eventových JSON; prioritou jsou akce, kde zdrojová poznámka uvádí více kapel, než kolik jich je v `band_ids`.


## Další dávka – festivalové a historické line-upy

- `e000231U` Urpín Fest 2017: doplněny Total Chaos (`b000317T`), E!E (`b000067E`), Resistance 77 (`b000628R`), Acidez (`b000629A`) a Punk Floid (`b000371P`) k již propojeným Načo Názov, ŠHT a Konflikt.
- `e000331E` Punkový Rej č. 3: doplněna dohledaná katalogová ID N.V.Ú. (`b000134N`), Sex Deviants (`b000550S`), V.T. Marvin (`b000071V`), Aqva Silentia (`b000070A`), Houba (`b000254H`), Thalidomide (`b000442T`), Punk Floid (`b000371P`), Primitiv Plebs (`b000625P`) a Zóna A (`b000022Z`). Plus Mínus, Gauneři, Zpraku!, Sicherhatesystem, Rude Guerilla a Mimoritmus zůstávají bez bezpečně dohledaných profilů.
- `e000342E` Sweet-sen fest 008: doplněna dohledaná ID The Crooked Beats (`b000277C`), MadFalls (`b000236M`), Líheň (`b000606L`), Existenc (`b000605E`), Behind the Door (`b000613B`), Stone Free (`b000612S`), Mletý Standard (`b000334M`) a Aqva Silentia (`b000070A`). Ostatní jména v dobovém programu čekají na ověření/profil.
- `e000327E` Koncert U Pacienta: doplněny Ilegality (`b000208I`), Vision Days (`b000072V`), Aggressive Tyrants (`b000623A`), Nuit (`b000624N`), Primitiv Plebs (`b000625P`), K.Z.O. (`b000626K`) a S.P.D. (`b000627S`).
- `e000318E` Detonator Fest No. 4: doplněno We-me-no (`b000622W`).
- `e000321E` Rock Café Jablunkov: doplněn Model 77 (`b000594M`).
- `e000325E` Národní dům Frýdek-Místek: doplněna Znouzectnost (`b000014Z`).
- `e000372E` Narozeniny MT klubu: doplněna Líheň (`b000606L`).
- `e000320E` Tančírna: doplněny Model 77 (`b000594M`) a Šanov 1 (`b000008S`).

Při této kontrole byl odhalen duplicitní nově založený profil V.T. Marvin. Opraveno: eventy používají existující kanonické ID `b000071V`; duplicitní profil `b000595V` a jeho indexový záznam byly odstraněny.


## Navazující kontrola eventů od ID 1 – 12. 12. 2026

- `e000001V` – znovu prověřen event i profil `b000002V`. Potvrzený účinkující: Vylízaný palice (jednorázové trio Petra Štěpána, Pavla Štěpána a Leoše Kosteleckého). Zdroje FOBIAZINE, Paměť národa a Příběhy našich sousedů potvrzují vystoupení na festivalu v Henčově; žádný z dostupných pramenů však neuvádí kompletní festivalový program ani další účinkující. Datum zůstává rozporné v přesnosti: září 1985 podle FOBIAZINE versus léto 1985 podle Příběhů našich sousedů. V katalogu je správně ponechán neúplný den/měsíc a neověřená úplnost `band_ids`; event proto **není označen jako ok**. V rekurzivním stromu je pouze jeden soubor s ID `e000001V`, duplicita tohoto ID nenalezena.
- Další na řadě: `e000002P`.

- `e000002P` – prověřen event „Premiéra Hrdinů nové fronty – přehlídka punkových skupin ve Zborné“ (2. 11. 1985). HNF (`b000001H`) potvrzují iDNES a Česká televize; ČT u dochovaného audia „Zborná 1985“ výslovně uvádí koncert několika skupin, mj. HNF, ale další účinkující nejmenuje. Vyhledání dalších dobových a archivních pramenů zatím nepřineslo spolehlivý kompletní program. `band_ids` proto zůstává neúplné a event **není označen jako ok**. V rekurzivním stromu je pouze jeden soubor s ID `e000002P`, duplicita nenalezena.


## Pokračování opravy eventů v okolí ID 140 – 12. 12. 2026

- `e000140K` – opraven chybějící účinkující Šanov I (`b000008S`); původně byl v `band_ids` pouze headliner Zóna A. Doplněna vazba a ověřovací metadata podle oficiálního archivu Zóny A, který výslovně uvádí hosty Šanov I. V `event_oprava.json` označeno `ok`.
- `e000141K` – lineup Zóna A (`b000022Z`), Tři sestry (`b000013T`), Šanov 1 (`b000008S`), Aku-Aku (`b000109A`) a Rozmazané děti (`b000145R`) ověřen. Založen profil Sokolovna – Lázně Bohdaneč (`v000223S`), doložený popiskem fotografie Paměti národa, historickým popisem čp. 262 a oficiálním profilem Sokola; event propojen s venue a označen `ok`.
- `e000142K` – lineup Zóna A (`b000022Z`) a Progres 2 (`b000139P`) je již správně uložen podle oficiálního archivu Zóny A. V `event_oprava.json` označeno `ok`.


- `e000143K` – září 1989, DK Trnávka, Bratislava; archiv uvádí diskotéku a Zónu A (`b000022Z`), venue `v000064D` existuje a vazby jsou úplné; označeno `ok`.
- `e000144K` – Slovrock, Dom ROH, Bratislava (27. 11. 1988); ověřeni Zóna A (`b000022Z`), Bez ladu a skladu (`b000119B`), Vidiek (`b000121V`), Marián Varga (`b000646M`) a Chór vážskych muzikantov / CHVM (`b000120C`); všechny profily i venue `v000065D` existují; označeno `ok`.
- `e000145K` – DK Nivy, Bratislava (19. 9. 1988); lineup Zóna A (`b000022Z`) a Synkopy (`b000138S`) je doložen oficiálním archivem Zóny A, venue `v000066D` existuje; označeno `ok`.

- `e000146K` – Praha, Opatov (21. 6. 1988); dohledáno, že jde o Kulturní středisko Opatov (`v000224K`), potvrzeno Českou televizí, Městskou knihovnou v Praze a akademickou studií. Zóna A (`b000022Z`) je jediný účinkující uvedený v oficiálním archivu; venue propojeno a event označen `ok`.

- `e000148K` – Praha, Lidový dům (8. 6. 1988); oficiální archiv Zóny A uvádí pouze Zónu A (`b000022Z`), venue `v000067L` existuje; označeno `ok`.
- `e000149K` – Bratislava, DK Ovsište (6. 5. 1988); oficiální archiv Zóny A uvádí pouze Zónu A (`b000022Z`), venue `v000030D` existuje; označeno `ok`.
- `e000147K` – Bratislava, DK Ružinov (18. 6. 1988), obvodné kolo politickej piesne. Archiv potvrzuje Zónu A (`b000022Z`), ale vzhledem k charakteru soutěžní přehlídky není doložena úplnost účinkujících; ponecháno bez `ok` do dohledání programu.

- `e000150K` – Mladá Garda, Bratislava (23. 4. 1988); Zóna A, Visací zámek (`b000011V`), Tři sestry (`b000013T`) a Masomlejn (`b000123M`) odpovídají oficiálnímu archivu; označeno `ok`.
- `e000151K` – DK Vajnorská, Bratislava (9. 4. 1988); doplněna Mandragora (`b000648M`), profil založen podle biografických pramenů k Marcelu Palonderovi; označeno `ok`.
- `e000152K` – Drahovce, Dom kultúry (březen 1988); ověřeni Zóna A, Krach, Bez ladu a skladu, Slniečko, Karpatské chrbáty a Lord Alex; lineup už byl kompletní, označeno `ok`.
- `e000154K` – Amfiteáter Rača (srpen 1988); doplněn Progres 2 (`b000139P`); označeno `ok`.
- `e000155K` – Drahovce, Dom kultúry (listopad 1987); Zóna A a HNF (`b000001H`) jsou doloženi archivem; označeno `ok`.
- `e000157K` – DK Vajnorská, Bratislava (25. 6. 1987); doplněny Agenda (`b000154A`) a Dereš (`b000647D`); profil Dereš založen z oficiální historie; označeno `ok`.
- `e000158K` – Mladá Garda, Bratislava (11. 4. 1987); doplněn Masomlejn (`b000123M`); označeno `ok`.
- `e000156K` – Čertovo kolo, Pasienky (26. 10. 1987); úplný lineup ověřen z dobové reportáže: Krokoband (`b000651K`), HNF (`b000001H`), Zóna A (`b000022Z`), Bez ladu a skladu (`b000119B`), Krásné nové stroje (`b000634K`), Ciment (`b000650C`), Tublatanka (`b000649T`), P.V.O./Psí vojáci (`b000633P`), Z kopce (`b000653Z`), Dunaj (`b000153D`) a Laura a její tygři (`b000652L`). Založeny čtyři chybějící profily a doplněny rejstříky i čítač; event označen `ok`.
- `e000159K` – Šanca 86, Mladá Garda, Bratislava (říjen 1986); doplněni Bez ladu a skladu (`b000119B`); Bubu je v oficiálním archivu uvedeno, ale zatím není bezpečně identifikováno, proto bez `ok`.
- `e000147K` a `e000153K` – obvodní/městské kolo politické písně; ponecháno bez `ok`, protože archivní záznamy neuvádějí úplné seznamy účinkujících.

- `e000160K` – Dom ROH, Bratislava (září 1986); doplněn Kern (`b000654K`), profil založen z oficiální historie a hudebního slovníku; `ok`.
- `e000161K` – Na Rokosce, Praha (červen 1985); Zóna A a Problém 5 (`b000050P`) podle oficiálního archivu; `ok`.
- `e000162K` – Primaf, Bratislava (4. 5. 1985); doplněn CHVM (`b000120C`); `ok`.
- `e000163K` – Osvetová beseda Lamač (5. 2. 1985); Zóna A a Tlak (`b000049T`); `ok`.
- `e000164K` – Osvetová beseda Lamač (3. 2. 1985); potvrzen Tlak (`b000049T`) jako host; `ok`.
- `e000165K` – Dom ROH, Bratislava (21. 12. 1984); Zóna A a Abraxas (`b000162A`); `ok`.
- `e000167K` – Osvetová beseda Lamač (9. 10. 1984); Zóna A a Tlak (`b000049T`); `ok`.
- `e000169K` – Kamel Karlova Ves (24. 8. 1984); Zóna A a Problém 5 (`b000050P`); `ok`.
- `e000170K` – Osvetová beseda Lamač (21. 8. 1984); doplněn Problém 5 (`b000050P`); `ok`.
- `e000171K` – Osvetová beseda Lamač (17. 7. 1984); Zóna A a Problém 5 (`b000050P`); `ok`.
- `e000166K` a `e000168K` – soutěžní přehlídky politické písně; ponecháno bez `ok`, dokud nebude doložena úplnost všech účinkujících.

- `e000172P` – Kamel Karlova Ves (19. 3. 1983); Paradox, Genéza, Grafit a Dunaj; všechny profily existují, lineup potvrzuje chronologický archiv; `ok`.
- `e000173K` – Osvetová beseda Lamač (květen 1983); Paradox, Videobufet a Metrum; profily existují a archiv uvádí hosty; `ok`.
- `e000174K` – Partizánska lúka (10. 7. 1983); Paradox, ExTip a Brutus; potvrzeno chronologickým archivem; `ok`.
- `e000175K` – Amfiteáter Rača (srpen 1983); Paradox, ExTip, Halušky a Agenda; potvrzeno archivem; `ok`.
- `e000176K` – Partizánska lúka (21. 8. 1983); Paradox, Čenkovej deti a Q.T. Blues Band; potvrzeno archivem; `ok`.
- `e000177K` – PKO (6. 10. 1983); Paradox, ExTip, Tetra a Brutus; potvrzeno archivem; `ok`.
- `e000178K` – Muko klub Družba (6. 12. 1983); samostatné vystoupení Paradoxu; archiv neuvádí další účinkující; `ok`.
- `e000179K` – Osvetová beseda Lamač (20. 12. 1983); Paradox, Travex a Videobufet; potvrzeno archivem; `ok`.

- `e000181K` – Dom lodníkov, Bratislava (3. 4. 1984); poslední koncert Paradoxu, hosté Acylpirin a No a čo; úplný lineup; `ok`.
- `e000182K` – Osvetová beseda Vajnory (28. 9. 1983); Paradox, ExTip a Agenda; úplný lineup; `ok`.
- `e000183T` – PKO Bratislava (7. 6. 1991); The Exploited a ExTip; potvrzeno historickými a koncertními zdroji, samostatný koncert; `ok`.
- `e000184L` – VŠ klub Konventná (30. 8. 1988); Kosa z nosa, Mladé rozlety, Lord Alex a Pokrytci; pořadí doloženo dobovým reportem; `ok`.
- `e000185D` – Muko klub (léto 1988); první koncert Davové psychózy s Lord Alex a Mladými rozlety; tři nezávislé zdroje, `ok`.
- `e000186V` – Gottwaldovo náměstí, Bratislava (1989); vystoupení Mladých rozletů při výročí SNP; přesné datum není ve zdroji uvedeno; `ok`.
- `e000188M` – Mírový koncert Olofa Palmeho, Lochotín (15. 9. 1987); lineup a pořadí ověřeny z dobového samizdatu a dalších zdrojů; odlišeny skutečně vystupující kapely od avizovaných/odvolaných interpretů; `ok`.
- `e000189A` – první koncert A bude hůř (9. 5. 1992); založen profil Hostinec U Drobečka (`v000225H`), propojen s eventem; přesná adresa zůstává nedoložená, `ok`.
- `e000180K` – PKO, obvodná súťaž politickej piesne; archiv uvádí ExTip, Brutus, Acylpirin, Mona Líza a další neuvedené; event bez `ok` do dohledání úplného programu.
- `e000187H` – veřejná zkouška v Horském parku; skutečně vystoupili Barbus a Krach podle chronologie Zóny A, ale prameny se rozcházejí v datu a dalších plánovaných účinkujících; ponecháno bez `ok`.

- `e000190C` – první koncert Cela pro Klárku, Hospoda Na Podsrpu, Strakonice (3. 9. 1990); založen profil venue `v000226N`; `ok`.
- `e000192Z` – Zubrštok III, Hostinec U Králíčků, Zubrnice (4. 12. 1993); propojeno všech devět doložených kapelních profilů, zachován rozpor R.P.T.B./R.B.T.B.; založen venue `v000227U`; `ok`.
- `e000193P` – poslední koncert 4 Promile a Tei Purinui, Rockáč Karabach, Děčín (1. 1. 1994); založen venue `v000228K`; `ok`.
- `e000194A` – A bude hůř + Terra Ignota, RC Hrob (19. 6. 1998); založen profil Terra Ignota (`b000655T`) a venue `v000229R`; odstraněn souběžně vzniklý duplicitní profil `b000656T`; `ok`.
- `e000196C` – Cela pro Klárku, Divadlo Pod čarou, Písek (20. 2. 2015); založen a propojen venue `v000232P`; `ok`.
- `e000198Z` – Z ničeho nic + Bajadéra Joy, Ostrov 1415, Strakonice (16. 5. 2025); založen venue `v000230O` s adresou Na Ostrově 1415; `ok`.
- `e000199B` – E!E + Bajadéra Joy, Hard Rock Bar, Blatná (17. 2. 2012); založen venue `v000231H`; `ok`.
- `e000191P` – první koncert 4 Promile; doplněni Thonax a Kabát, místo konání není v dostupných zdrojích identifikováno; bez `ok`.
- `e000195C` – Cela pro Klárku + Plexis, Volenice; lineup potvrzen, ale zdroj neuvádí konkrétní venue; bez `ok`.
- `e000197C` – Cela pro Klárku, Volyně; lineup potvrzen, ale zdroj neuvádí konkrétní venue; bez `ok`.

- Kontrola konzistence trackeru: `e000147K`, `e000153K`, `e000166K` a `e000168K` jsou soutěžní přehlídky politické písně; dostupný archiv neprokazuje úplné programy (u `e000168K` navíc uvádí další neuvedené účinkující), proto byly chybně připojené značky `ok` odebrány.
- `e000159K` – potvrzen host Bubu a existuje minimální profil `b000655B`; event zůstává `ok` jako kompletní seznam archivem jmenovaných účinkujících, další biografická identifikace Bubu je samostatně neověřená.
- `e000191P`, `e000195C` a `e000197C` – značky `ok` odebrány, protože u těchto záznamů zatím není doložen konkrétní venue profil; lineups jsou ověřené, venue zůstává neidentifikované.

- `e000200S` – ŠAHUN ’93, Starý Šachov (18. 9. 1993); doplněna kontrola všech sedmi evidovaných kapel, ale kronika pokračuje formulací „a další“, takže seznam účinkujících není úplný; bez `ok`.
- `e000201H` – Minirockfest, Harold Club, Děčín (28. 10. 1993); ověřeno sedm účinkujících, založen venue `v000233H`; `ok`.
- `e000202K` – undergroundový koncert v Kolencích (říjen 1989); ověřeno pět jmenovaných kapel, kronika však uvádí i další neuvedené účinkující; bez `ok`.
- `e000203P` – první koncert Slniečka (23. 12. 1983); jeden účinkující a přesné datum potvrzuje městská kronika Piešťan; místo konání nebylo uvedeno, `ok`.
- `e000204R` – Ozvěny Rockfestu, Svitavy (březen 1989); doplněna Zóna A (`b000022Z`) k Aku-Aku, Oscar Band a Rozmazaným dětem; archiv používá výpustku pro další účinkující a venue není doloženo, bez `ok`.
- `e000205D` – Diturvit – Live Nitra (1985); doložen jediný účinkující Diturvit a rok koncertního záznamu; místo konání není doloženo, `ok`.
- `e000206P` – první koncert Spray (1985); založen profil B klub (`v000234B`) a propojen s eventem; `ok`.
- `e000207K` – Spray + Kóta 22, Lamač, Bratislava (1986); oba účinkující propojeni, konkrétní prostor není v prameni pojmenován; `ok`.
- `e000208P` – první veřejné vystoupení Containeru, Banská Bystrica (1989); propojeno pět doložených kapel: Container, Šanov, Hasiaci prístroj, Znouzectnost a Ostrov P; `ok`.
- `e000209P` – první oficiální koncert Containeru, Banská Bystrica (2. 2. 1990); propojeny Container, Šanov a Ostrov P; odlišen od veřejného vystoupení z roku 1989; `ok`.

- `e000210K` – Nitra, tělocvična ŠD PF (14. 5. 1992); všech pět kapel propojeno, založen venue `v000235T`; `ok`.
- `e000211P` – první koncert Horkýže Slíže (únor 1993); doplněn DK Ivánka pri Nitre (`v000236D`) a opraveno město na Ivanka pri Nitre; lineup Horkýže Slíže, 12 stupňov, Amnestia a New Kids on the Bollock; `ok`.
- `e000212K` – Domino, Nitra (6. 2. 1993); Dukát, Oáza, Love Boat, Znovu pod zemou a Chabý vlas; založen venue `v000237D`; `ok`.
- `e000213K` – Rock Club Vrštať, Nitra (26. 9. 1993); New Kids on the Bollock, B.B.C. a Black Hearts; založen venue `v000238R`; `ok`.
- `e000214K` – Klub Krt, Vranov nad Topľou (27. 9. 1993); Nonconformist, Black Hearts a B.B.C.; založen venue `v000239K`; `ok`.
- `e000215K` – Nováky (9. 5. 1992); Hoten Toten, Ostrov P. a 12 stupňov; venue není v prameni pojmenováno, `ok`.
- `e000216K` – XXX klub, Púchov (13. 5. 2006); Načo Názov, Ilegality a S.N.T.!; ověřen samostatný koncert, nikoli tour; `ok`.
- `e000217K` – XXX, Púchov (7. 7. 2006); Načo Názov, Picasso Blot, S.N.T.!, Recidiva a Fatal Error; `ok`.
- `e000218K` – XXX klub, Púchov (20. 10. 2006); Načo Názov, Zeměžluč, Picasso Blot, Bariéra, Scarto a Ilegality; zachován rozpor XXX/XXL mezi archivem a reportem; `ok`.
- `e000219F` – Fest Pod Parou 2007; potvrzena účast Načo Názov a festivalový interval 17.–18. 8. 2007, ale kompletní program ostatních kapel a den vystoupení Načo Názov zatím chybí; bez `ok`.

- `e000220F` – Fest Pod Parou 2009 (20.–22. 8. 2009); doplněn kompletní lineup 34 kapel z Festivaly.eu, účast Načo Názov 22. 8. ve 23:45 nezávisle potvrzena Novinkami.cz; doplněn a ověřen areál Na Liščí stezce (`v000082A`); `ok`.
- `e000219F` – Fest Pod Parou 2007 (17.–18. 8. 2007); doplněno všech 28 kapel uvedených Festivaly.eu a potvrzena účast Načo Názov 18. 8. archivem Volantu. Městská kronika ale uvádí přibližně 35 účinkujících; sedm dalších není zatím identifikováno, proto bez `ok`.

- `e000221K` – Kultúrny dom, Beluša (23. 1. 2010); lineup Načo Názov, Debustrol, Suburban Terrorist (USA), Flessless, Brainscan a Editor; oddělen profil americky označeného Suburban Terrorist (`b000657S`) od slovenské skupiny; `ok`.
- `e000222K` – Barbar, Topoľčany (13. 2. 2010); lineup propojen a venue `v000096B`; `ok`.
- `e000223K` – Smerr Pub, Žilina (27. 3. 2010); lineup propojen a venue `v000102S`; `ok`.
- `e000224P` – Punk Show, Kultúrny dom Moravany nad Váhom (30. 4. 2010); opraven chybně použitý venue ID z Beluše, založen správný profil `v000240K`; lineup Načo Názov, Začiatok Konca, Punkreas a Odpad; `ok`.
- `e000225K` – Klub Dreváreň, Považská Bystrica (22. 5. 2010); lineup Načo Názov, Ilegality a Fatal Error; venue `v000092K`; `ok`.
- `e000226K` – Bunker, Prešov (12. 6. 2010); lineup Načo Názov, A bude hůř a DPH; venue `v000093B`; `ok`.
- `e000227E` – Ekofest, Mestský amfiteáter Trnava (16. 7. 2010); ověřeno všech osm kapel včetně Načo Názov; `ok`.
- `e000228K` – Branišovice (24. 7. 2010); doplněno 14 účinkujících podle PUNKGEN, venue není v prameni pojmenováno; `ok`.
- `e000229K` – Kompas, Zlaté Moravce (27. 8. 2010); lineup Načo Názov, Punkreas, Vysoké napětí a Bez ladu a skladu; venue `v000103K`; `ok`.

- `e000230K` – Randal Club, Bratislava (22. 10. 2010); poslední koncert Načo Názov, doloženi Cisterna a Nekultúra; zachován rozdíl v zápisu Nekultúra/Nekultura; `ok`.
- `e000231U` – Urpín Fest 2017; rozšířen lineup na 17 ověřených kapel, další zdroj výslovně uvádí ještě osm neuvedených kapel; bez `ok`.
- `e000232P` – Punkáči deťom 2017; ověřen interval 31. 8.–2. 9. 2017 a areál Rybníky Opatovce, ale pořadatel uvádí téměř 50 kapel a kompletní program zatím není doplněn; bez `ok`.
- `e000233X` – XII. Punk Fest, Havlíčkův Brod (24.–25. 2. 2018); report z 24. 2. výslovně odmítá vypisovat kapely, lineup zůstává neúplný; bez `ok`.
- `e000234C` – Číro Fest 2018 (20.–22. 4. 2018); zatím doložena účast Načo Názov, kompletní program chybí; bez `ok`.
- `e000235P` – Punkáči deťom 2022 (24.–27. 8. 2022); ověřen festivalový interval a místo letiště Trenčín, program obsahuje přes 50 jmen, která je třeba postupně propojit s profily; bez `ok`.
- `e000236N` – Night Punk, Uherské Hradiště (3. 9. 2022); potvrzeni Hlavní Jistič, VPV a Načo Názov. Text „Braig Punk – Ostrožská Nová Ves“ na plakátu může označovat další kapelu, ale identita a role nejsou zatím potvrzeny; bez `ok`.
- `e000237P` – Punkáči deťom Winter Edition, Smer Klub 77, Žilina (18. 2. 2023); doplněno všech sedm kapel Hoten Toten, Muerti, Načo Názov, Vision Days, V.V.Ú., 29. august a Bombs from Heaven; zachován rozpor v čase začátku 17:00/20:00; `ok`.
- `e000238N` – Klub Lúč, Trenčín (25. 2. 2023); Načo Názov, Začiatok Konca a TPS Crew; `ok`.
- `e000239D` – Detonator Fest 2023, Frýdek-Místek (15. 4. 2023); kompletní sedmičlenný lineup Čertůf punk, Načo Názov, PVA, Rozpor, Spots, TASS a Zeměžluč; `ok`.

- `e000240P` – Punx Summer 2023 (12. 8. 2023); ověřeno všech šest kapel: Hadilov, Bermudskej kvádr, Načo Názov, Šanov 1, Dimenzia X a Sicherhatesystem; `ok`.
- `e000241P` – Punkáči deťom 2023 (23.–26. 8. 2023); potvrzen festivalový interval a areál Rybníky Opatovce, ale pořadatel uvádí přes 60 kapel a kompletní program zatím není doplněn; bez `ok`.
- `e000242N` – Načo Názov – 30 rokov, Piano Club Trenčín (20. 4. 2024); kompletní šestice Načo Názov, Loikaemie, TPS Crew, Čertůf punk, Picasso Blot a RROR; `ok`.
- `e000243B` – Bošianská metelica 2024 (24. 8. 2024); ověřeno všech osm kapel Načo Názov, Performed, Head2Down, Migrain, Coldblooded, Sunset Trail, Exorcizphobia a Korn SK Revival; `ok`.
- `e000244P` – Punkáči deťom 2024 (29.–31. 8. 2024); doplněno 19 ověřených profilů včetně Načo Názov, Znouzectnost, !V.V.Ú., Visací zámek, Tragedis, The Fialky, The Cloverhearts, Štamgasti, Slobodná Európa, Proti Směru, Nekultúra, Muerti, Municia, Marhule, Jaksi Taksi, Head2Down, Gutalax, Driák a Bratislavské Dievčatá. Darkzin výslovně uvádí „a další“, proto bez `ok`.
- `e000245K` – Klobucké punkování 2024 (12. 10. 2024); ověřeno šest kapel a datum; `ok`.
- `e000246P` – Punkáči deťom 2025 (28.–30. 8. 2025); ověřeno 45 účinkujících a celý festivalový interval; `ok`.
- `e000247N` – Načo Názov + Hrdzavý Nóž, Žalár Bratislava (13. 9. 2025); doplněni Nekultúra a Pentagramček, kompletní čtveřice účinkujících; `ok`.
- `e000248N` – Načo Názov (SK) – Praha 2025, Modrá Vopice (24. 10. 2025); doplněni Vysoké Napětí, Poslední Tažení a Výblitek; odstraněn duplicitní záznam zdroje S2; `ok`.
- `e000249C` – Cestujúci Punk Island (19. 12. 2025); ověřeno sedm účinkujících včetně Načo Názov, Zputnik, Hrubý Domácí Produkt, ZakázanÝovoce, Aurora, Konflikt a Fishing Strip; `ok`.

- `e000250P` – Punkáči deťom: Winter Edition 2026 (28. 2. 2026); potvrzeny Načo Názov, Nekultúra, Driák, Punk Floid, Rumaska a Štamgasti, ale GoOut a Darkzin uvádějí pět kapel bez Driáku, zatímco Festivaly.eu uvádí šest; ponecháno bez `ok` do vyřešení rozporu.
- `e000251K` – Napoleon, Zlaté Moravce (16. 7. 2005); Načo Názov a Stres; `ok`.
- `e000252K` – Collosseum, Košice (14. 9. 2005); Načo Názov a Los Fastidios; `ok`.
- `e000253K` – Tata pub, Dolný Kubín (8. 10. 2005); Načo Názov, Panta rei a Bačova fujara; `ok`.
- `e000254P` – Punkrock Night, Stoun, Frýdek-Místek (1. 5. 2009); Načo Názov, Madfalls, NSOS a Criminal Colecti-on podle městského programu; `ok`.
- `e000255K` – XXX club, Púchov (26. 12. 2009); Načo Názov, Ilegality, Odpad, Vysoké Napětí a Fight4life; `ok`.
- `e000256K` – RC Tartaros, Banská Bystrica (12. 2. 2005); Načo Názov, S.N.T.!, No a čo? a Minimálna trvanlivosť; `ok`.
- `e000257K` – Béčko, Trebišov (15. 4. 2005); Načo Názov a S.N.T.!; `ok`.
- `e000258K` – Collosseum, Košice (2. 5. 2009); Načo Názov a Rozpor; `ok`.
- `e000259K` – Kolotočovo, Liptovský Mikuláš (17. 2. 2007); Načo Názov, Antipatia, Dies irae, Ilúzia a Godnoise; `ok`.

- `e000260K` – RC Tartaros, Banská Bystrica (31. 3. 2007); Načo Názov, Oi!punk kapela a Štátna bezpečnosť; `ok`.
- `e000261K` – Mood Bar, Žilina (20. 4. 2007); Načo Názov, Stará škola a Zóna A; `ok`.
- `e000262K` – World Club, Nitra (21. 3. 2008); Načo Názov, Mladé rozlety, Štátna bezpečnosť, Pseudopunk a Tublatanka; `ok`.
- `e000263K` – Mír, Uherské Hradiště (19. 4. 2008); Načo Názov, Hlavní jistič, Vision Days, Tři sestry? a Bublifuk; všech pět profilů propojeno podle programu; `ok`.
- `e000264K` – XXX, Púchov (6. 12. 2008); Načo Názov, Loikaemie, Terrorgruppe a Driák; `ok`.
- `e000265K` – Nové Mesto nad Váhom (1. 11. 2007); Načo Názov a Konflikt; místo konání nebylo v prameni pojmenováno; `ok`.
- `e000266K` – Collosseum, Košice (2. 11. 2007); Načo Názov, Konflikt a Grincore; `ok`.
- `e000267K` – Holíčstvo (3. 11. 2007); Načo Názov a Konflikt; venue `v000114H`; `ok`.
- `e000268K` – Rock in Brno, Brno (30. 11. 2007); Načo Názov, Konflikt a Aneurysm; přesné venue není v dostupném záznamu pojmenováno; `ok`.
- `e000269K` – Honey Bunny, Trenčín (1. 12. 2007); Načo Názov, Mladé rozlety a Punkreas; `ok`.

- `e000270K` – XXX, Púchov (22. 12. 2007); Načo Názov, Ilegality, Odpad a Recidiva; `ok`.
- `e000271K` – Piano Club, Trenčín (23. 3. 2007); Načo Názov, Konflikt a Grobiani; `ok`.
- `e000272K` – Bunker, Prešov (24. 3. 2007); Broken Breed, Načo Názov a Deformácia. Saprophyte bylo avizováno jako křest CD, ale není potvrzeno jako skutečně vystupující, proto není v `band_ids`; `ok`.
- `e000273K` – Piano Club, Trenčín (28. 9. 2007); Načo Názov, Zóna A, Problém 5 a No puls; `ok`.
- `e000274K` – Bar Laguna, Vranov–Lomnica (29. 9. 2007); Načo Názov, Deformácia a Problém; zachován archivní zápis lokality; `ok`.
- `e000275K` – Klub Lúč, Trenčín (4. 10. 2008); Načo Názov, Náhodný wískit, Street Spirit, Peter Nať a Anonym kids; rozlišen běžný přepis „Náhodný výskyt“ od stylizovaného názvu Náhodný wískit; `ok`.
- `e000276K` – RC Naozzay, Nitra (11. 8. 2006); Načo Názov, S.N.T.! a NPK; `ok`.
- `e000277K` – U Aničky, Hurbanovo (9. 12. 2006); Načo Názov, Sitňan a Karneval; `ok`.
- `e000278K` – Smerr, Žilina (18. 4. 2009); Načo Názov, Rozpor a Proti srsti; `ok`.
- `e000279K` – Hasičáreň, Stará Turá (30. 5. 2009); Načo Názov, Rozpor, Stavebný materiál, Poďme do práce a Zotrwačnosť; `ok`.

- `e000280K` – Queens Pub, Púchov (10. 10. 2009); Načo Názov a Slobodná Európa; `ok`.
- `e000281K` – Depo klub, Turzovka (31. 10. 2009); Suffering Mind, Lycantrophy, Idiots Parade a Načo Názov; `ok`.
- `e000282K` – Klub 69, Martin (21. 11. 2009); Načo Názov, The Crooked Beats a Degradace; dvě přeškrtnuté položky v PUNKGEN nebyly přidány jako účinkující; `ok`.
- `e000283K` – Kocka Rock Café, Martin (1. 11. 2008); Degradace, Načo Názov, Street Spirit a Jelly Babies; potvrzeno dobovým reportem; `ok`.
- `e000284K` – Klub Beseda, Hodonín (1. 3. 2008); Načo Názov, Zdanie Klame, DPH, Bessare Ungas a Anonym kids; `ok`.
- `e000285K` – Tančírna, Ostrava (13. 6. 2008); NVÚ, Čertůf punk, Družba, Načo Názov, The Neunikneš, Backflipping Dog a ČSTV; `ok`.
- `e000286K` – Punkáči deťom, Brezová pod Bradlom (1.–2. 8. 2008); propojeno všech 17 kapel uvedených v archivním programu, přesný den vystoupení Načo Názov není určen; `ok`.
- `e000287K` – Trnavá hora (9. 8. 2008); propojeno všech 15 kapel z PUNKGEN, venue není pojmenováno; `ok`.
- `e000288K` – Queens Pub, Bratislava (4. 6. 2011); Načo Názov a ExTip; `ok`.
- `e000289N` – Kaktus, Bratislava (23. 3. 2013); Načo Názov, Proti srsti, Nad Vecou a Kaktus; `ok`.

- `e000290N` – Smerr, Žilina (28. 3. 2013); Načo Názov, the Pelikanos, Odpal, Pre Rum a Smerr; `ok`.
- `e000291N` – Randal, Bratislava (20. 4. 2013); Načo Názov, Odpal, Pre Rum a Randal; `ok`.
- `e000292N` – Bošorka, Banská Bystrica (22. 6. 2013); Ilúzia, the Pelikanos, Odpal, Pre Rum a Bošorka; `ok`.
- `e000293N` – Diwadlo, Prievidza (22. 3. 2013); Načo Názov, Jediná Možnosť, Barney Gumble a Proti srsti; Wynston Smyth byl v archivu přeškrtnut a nebyl zahrnut; `ok`.
- `e000294N` – Piváreň Šestka, Púchov (1. 6. 2013); Načo Názov, Odpal, Pre Rum, the Pelikanos, Kačakura a Šestka; `ok`.
- `e000295N` – Collosseum, Košice (12. 10. 2012); Načo Názov a the Pelikanos; `ok`.
- `e000296N` – Bar bar, Topoľčany (20. 10. 2012); Rozpor, Načo Názov a Macumba; `ok`.
- `e000297N` – Bombura, Brezno (16. 11. 2012); Načo Názov, Rhodesian, Saprohyte a Godnoise; benefiční účel pro útulek Tuláčik zaznamenán; `ok`.
- `e000298N` – Jazz rock café, Bardejov (7. 4. 2012); Načo Názov, Kamufláž a Cliftons; doložen začátek 19:30; `ok`.
- `e000299N` – Kocka Rock Pub, Martin (8. 12. 2012); Odpad, Falešný Obvinění, Tri Groše, Načo Názov, Werglův Pjos, 50% Panna a Punktum; doložen začátek 17:00; `ok`.


## Pokračování oprav a konsolidace kapel – 12. 12. 2026

### Nové a rozšířené lineupy
- `e000159K` – doplněn samostatný archivní profil Bubu (`b000655B`) a vazba do eventu; neověřená identita kapely zůstává výslovně oddělena od názvů podobných kapel.
- `e000194A` – lineup A bude hůř + Terra Ignota je navázán na kanonický profil `b000655T`; duplicitní nově vzniklý profil `b000656T` byl odstraněn.
- `e000200S` – znovu zkontrolováno sedm pojmenovaných kapel, ale kronika pokračuje formulací „a další“; značka `ok` byla odstraněna.
- `e000201H` – opraven název kapely z chybného „Hororrock“ na doložené „Horrock“.
- `e000219F` – lineup rozšířen z 28 na 29 pojmenovaných účinkujících: doplněn Oranžovej vykřičník (`b000681O`) podle oficiálního archivu Leniwiec. Městská kronika uvádí přibližně 33 kapel; čtyři další účinkující zatím nejsou identifikováni, bez `ok`.
- `e000220F` – doplněn 34členný lineup Fest Pod Parou 2009; „Promile“ bylo odděleno od starší skupiny „4 Promile“ a dostalo samostatný profil `b000680P`; event `ok`.
- `e000231U` – Urpín Fest 2017 rozšířen na 17 doložených kapel, včetně The Exploited, Vlastný názor, ABBa, Čad, Sitňan, Attack of Rage, Depresy, Editor a Abstract. Zdroj uvádí ještě osm dalších kapel, bez `ok`.
- `e000233X` – XII. Punk Fest rozšířen o sedm dalších doložených účinkujících: Do řady!, Čertůf punk, Rozpor, Zputnik, N.V.Ú., P.S. a Purgen; report výslovně neposkytuje úplný seznam, bez `ok`.
- `e000234C` – Číro Fest 2018 rozšířen na 15 pojmenovaných kapel podle koncertního archivu Nežfaleš; zdroj uvádí dalších deset, bez `ok`.
- `e000236N` – Night Punk doplněn na tři doložené kapely; na plakátu zůstává další nejasná stopa „Braig Punk – Ostrožská Nová Ves“, proto bez `ok`.
- `e000237P` – Punkáči deťom Winter Edition 2023 doplněn na sedm kapel, `ok`.
- `e000238N` – Klub Lúč 2023 doplněn na Načo Názov, Začiatok Konca a TPS Crew, `ok`.
- `e000239D` – Detonator Fest 2023 doplněn na sedm kapel včetně nových profilů PVA a Spots, `ok`.
- `e000240P` – Punx & Summer 2023 doplněn na šest kapel, `ok`.
- `e000241P` – Punkáči deťom 2023 rozšířen na 53 pojmenovaných interpretů; oba použité programové zdroje uvádějí ještě další účinkující, bez `ok`.
- `e000242N` – Načo Názov – 30 rokov doplněn na šest kapel včetně Loikaemie a RROR, `ok`.
- `e000243B` – Bošianská metelica 2024 doplněna na osm kapel včetně Performed, Head2Down, Migrain, Coldblooded, Sunset Trail, Exorcizphobia a Korn SK Revival, `ok`.
- `e000245K` – Klobucké punkování 2024 potvrzeno v šestici kapel, `ok`.
- `e000246P` – Punkáči deťom 2025 má 45 propojených účinkujících a kompletní archivní program, `ok`.
- `e000247N` – koncert v Žaláři rozšířen na čtyři kapely; založeny profily Hrdzavý nóž a Pentagramček, `ok`.
- `e000248N` – pražský koncert Načo Názov doplněn na čtyři kapely; založeny Poslední Tažení a Výblitek, `ok`.
- `e000249C` – Cestujúci Punk Island F(W)EST potvrzen v sedmi účinkujících, `ok`.
- `e000250P` – doplněno šest jmen, ale GoOut/Darkzin uvádějí pět a Festivaly.eu šest; Driák zůstává sporný, bez `ok`.

### Konsolidace duplicitních kapel
- Čertůf punk: `b000319C` sloučen do kanonického `b000191C`; zdroje byly zachovány, eventy `e000300N` a `e000302N` přesměrovány, index `indexb_CZ_C.json` opraven a duplicitní soubor odstraněn.
- Driák: `b000493D` sloučen do kanonického `b000456D`; zdroje byly zachovány, eventy `e000246P`, `e000607D`, `e000600D` a `e000620D` přesměrovány, index `indexb_XX_D.json` opraven a duplicitní soubor odstraněn.
- Apple Juice: `b000517A` sloučen do kanonického `b000444A`; zdroj Fest Pod Parou 2023 byl připojen ke kanonickému profilu, event `e000603D` přesměrován, index `indexb_XX_A.json` opraven a duplicitní soubor odstraněn.
- Terra Ignota: event `e000194A` používá kanonické `b000655T`; duplicitní `b000656T` odstraněn.
- Opraveny také indexy `data/index/indexb_*.json` pro nově založené profily; neznámé biografické údaje zůstávají prázdné a nejsou domýšleny.

### Stav neúplných záznamů
- Značky `ok` byly odstraněny u `e000147K`, `e000153K`, `e000166K`, `e000168K`, `e000191P`, `e000195C`, `e000197C` a `e000200S`, protože úplnost lineupů nebo venue není doložena.


## Následná kontrola historických přehlídek – 12. 12. 2026

Při navazující kontrole oficiálního koncertního archivu Zóny A (https://www.zonaa.sk/koncerty.html) byly znovu prověřeny soutěžní akce, u nichž archiv neuvádí úplný program. Záznamy byly porovnány s aktuálním `event_oprava.json`; u žádného z níže uvedených eventů se nyní nevyskytuje značka `ok`.

- `e000147K` – 18. 6. 1988, DK Ružinov, obvodné kolo politickej piesne. Archiv uvádí Zónu A a název přehlídky, nikoli ostatní účinkující. Bez změny lineupů a bez `ok`.
- `e000153K` – listopad 1988, PKO, mestské kolo politickej piesne. Archiv neuvádí den ani úplný seznam účinkujících. Zachována přesnost data na úrovni měsíce; bez `ok`.
- `e000166K` – 4. 11. 1984, PKO, mestské kolo politickej piesne. Archiv potvrzuje Zónu A, ale neuvádí úplný program. Bez `ok`.
- `e000168K` – 12. 9. 1984, PKO, obvodná súťaž politickej piesne. Archiv jmenuje Zónu A, Acylpirin a Rabat a pokračuje výpustkou; další účinkující nejsou identifikováni. Existující vazby zůstávají, bez `ok`.
- `e000180K` – 15. 3. 1984, PKO, obvodná súťaž amatérskych skupín. Archiv jmenuje Paradox, Ex Tip, Brutus, Acylpirin a Mona Líza a pokračuje výpustkou. Aktuální `band_ids` obsahují těchto pět doložených kapel; úplnost programu není prokázána, bez `ok`.

Kontrolní závěr: žádné další kapely nebyly přidány odhadem. Oficiální archiv je dostatečný pro potvrzení uvedených účastí, nikoli pro označení těchto přehlídek jako kompletně ověřených. Další postup vyžaduje samostatný dobový program, plakát nebo nezávislý pramen uvádějící úplný seznam.


### Uzavření eventu e000187H – Horský park, září 1987

- Znovu porovnány zdroje k veřejné zkoušce v Horském parku: oficiální chronologie Zóny A výslovně říká, že zahrát stihly pouze Barbus a Krach (https://www.zonaa.sk/historia.html). Retrospektivní rozhovor s členy Barbusu uvádí, že Barbus odehrál celý set a Krach dvě skladby; historie Krachu potvrzuje zásah během čtvrté skladby (https://www.databazapunku.sk/kapela/krach/). Dobový fanzin In Flagranti 6 a rozhovor s Koňýkem dokládají, že čtveřice Barbus, Krach, Tlak a Zóna A byla avizována/uváděna v souvislosti se zrušeným koncertem, nikoli že všechny čtyři skupiny vystoupily (https://muzika-komunika.blogspot.com/2010/08/in-flagranti-zin-c-6.html).
- Skutečný odehraný lineup tvoří Barbus (`b000052B`) a Krach (`b000051K`); Tlak a Zóna A se do `band_ids` nepřidávají. Oba existující profily odpovídají kapelám a kanonickým ID.
- Přesný den zůstává sporný: dobový report uvádí „v pátek 27. září“ bez roku, zatímco 27. 9. 1987 byla neděle. Datum proto zůstává na úrovni září 1987 (`1987-09-xx`). Rozsah skutečných vystoupení je doložen; event je označen `ok` v `event_oprava.json`.


### Revize eventu e000191P – první koncert 4 Promile

- Zdroj Punk.cz výslovně uvádí první koncert 4 Promile dne 6. 1. 1990 v Děčíně společně s Thonax a Kabátem (https://www.punk.cz/index.asp?menu=602&record=5541). Kontrola katalogu potvrdila kanonická ID: 4 Promile `b000065#`, Thonax `b000098T`, Kabát `b000099K`; všechna tři ID jsou již v eventu `band_ids`.
- Opraveny zastaralé poznámky v event JSON, které tvrdily, že profily spoluúčinkujících nejsou ověřeny a že je propojena pouze 4 Promile.
- Zdroj neuvádí konkrétní děčínské místo konání. `venue_id` proto zůstává `null` a event zůstává bez `ok`; nebudu domýšlet klub ani sál.


### Revize záznamu e000197C – Volyně, údaj 19. 5. 2015

- **NEZVEŘEJŇOVAT. NEJDE O KONCERT.** Datum 19. 5. 2015 je datum zveřejnění/nahrání fotogalerie, nikoli datum vystoupení.
- Galerie zachycuje jinou akci ve Volyni s hudebním doprovodem. Není doloženo, že Cela pro Klárku na této akci hrála jako koncertní účinkující.
- Záznam `e000197C` nesmí být publikován ani znovu vytvořen jako koncert. Tuto stopu lze uchovávat pouze interně jako poznámku k jiné akci; nepřevádět ji do veřejného koncertního katalogu.
- Původní interpretace galerie jako dokladu koncertu a datum 19. 5. 2015 jako datum koncertu jsou chybné a musí být považovány za neplatné.


### Revize eventu e000200S – ŠAHUN ’93, Starý Šachov

- Opětovné přímé přečtení kroniky Led Sezelim opravuje dřívější chybný závěr, že seznam pokračuje formulací „a další“. Text naopak jmenuje šest regionálních kapel: Lunch Beat, Starý dobrý cirkus, Tei Purinui, Fuck Off, Tupá parta a Velvet Canibals. Dále výslovně uvádí vystoupení Richny s Ješitným Jolanem; Led Sezelim byli sice na plakátech, ale kvůli nemoci kytaristy nevystoupili (https://ledsezelim.estranky.cz/clanky/den-po-dni---z-kroniky-kapely-/1993---1995/).
- Skutečný lineup tedy tvoří přesně sedm existujících kapel: Tei Purinui (`b000081T`), Ješitný Jolan (`b000083J`), Tupá parta (`b000084T`), Lunch Beat (`b000086L`), Starý dobrý cirkus (`b000087S`), Fuck Off (`b000088F`) a Velvet Canibals (`b000089V`). Všech sedm vazeb v eventu odpovídá kanonickým profilům. Led Sezelim se do lineup nepřidávají.
- Kronika potvrzuje konání v „místním kulturáku“ Starého Šachova, ale neuvádí jednoznačný oficiální název ani adresu budovy; `venue_id` zůstává `null`. Event proto zůstává bez `ok` do identifikace konkrétního venue profilu. Opraveny zavádějící poznámky v event JSON i předchozí auditní závěr o neúplném seznamu kapel.


## Další dávka – eventy 300–309 a vazby tour

- `e000300N` – koncert Total Chaos / Načo Názov / Začiatok Konca / N.V.Ú. / Do Řady! / Čertůf Punk / Just Wär / Angry Brigade; všech osm kapel doloženo dobovým plakátem PUNKGEN, `ok`. Duplicitní Čertůf punk byl nahrazen kanonickým `b000191C`.
- `e000301N` – Sloboda Fest 2016; všech deset kapel z dobového plakátu propojeno, `ok`.
- `e000302N` – XII. Punk Fest 2018; všech třináct kapel z dobového plakátu propojeno, `ok`. Čertůf punk používá kanonické `b000191C`.
- `e000303E` – Detonator 7; plakát dokládá dvoudenní program, ale další přepsaná jména zůstávají bez bezpečných profilů; bez `ok`.
- `e000304E` – Melodka, Brno (10. 4. 2010); doplněna Bumbala (`b000768B`) podle oficiálního Bandzone profilu a dobového oznámení; kompletní lineup Aqva Silentia, Zeměžluč, Vysoké Napětí a Bumbala, `ok`.
- `e000305E` – Sokolík, Frýdek-Místek (24. 4. 2010); doplněny Neznalost Neomlouvá (`b000711N`) a Criminal Mind (`b000712C`); kompletní šestice, `ok`.
- `e000306E` – Klub 007, Praha (17. 9. 2010); Aqva Silentia, Spínací špendlík a Družba, `ok`.
- `e000307E` – Stodola, Kladno (18. 9. 2010); Aqva Silentia, Spínací špendlík, Soukromey pozemek a Punkus Humbertos, `ok`.
- `e000308E` – poslední koncert Aqva Silentia, Chlív (13. 11. 2010); všech sedm kapel doloženo oznámením a vyjádřením kapely, `ok`.
- `e000309E` – Barrák Music Club, Ostrava (25. 9. 2020); Malomocnost prázdnoty, N.V.Ú. a Aqva Silentia podle oficiálního programu klubu, `ok`.
- Eventy `e000304E`, `e000305E`, `e000306E` a `e000307E` byly propojeny s existujícím turné `t000004A` „Aqva Silentia – 15 let proti zkáze tour 2010“; tour už tyto čtyři zastávky evidovala ve svém `event_ids`.

- `e000300N` – Oko, Praha (25. 4. 2015); Total Chaos a Načo Názov; `ok`.
- `e000301N` – Sloboda Fest, Urban Spot Bratislava (28. 5. 2016); šest kapel propojeno podle programu; `ok`.
- `e000302N` – XII. Punk Fest, Hala Bodus, Havlíčkův Brod (24. 2. 2018); doplněno šest účinkujících. Pravděpodobná duplicita s `e000233X` (festivalový záznam 24.–25. 2. 2018); ponecháno bez `ok` do rozhodnutí o sloučení záznamů.
- `e000303E` – Detonator 7, Frýdek-Místek (30. 6. 2006); propojeno 11 doložených kapel, ale další jména z plakátu nejsou bezpečně identifikována; bez `ok`.
- `e000304E`, `e000305E`, `e000306E`, `e000307E`, `e000316E`, `e000339E` – propojeno do výročního turné `t000004A` „Aqva Silentia – 15 let proti zkáze tour 2010“; vytvořen katalogový profil a pending seed `data/seed-priprava/tours.json`. Do `e000305E` doplněni Neznalost Neomlouvá (`b000711N`) a Criminal Mind (`b000712C`); do `e000307E` Punkus Humbertos (`b000713P`); do `e000339E` Volant (`b000360V`) a venue Music Bar Jam (`v000173M`). Všechny tyto zastávky označeny `ok`.
- `e000308E` – poslední koncert Aqva Silentia, Chlívek, Praha (13. 11. 2010); samostatný závěrečný koncert, nepropojován do výročního turné; `ok`.
- `e000309E` – Barrák, Ostrava (25. 9. 2020); Malomocnost prázdnoty, NVÚ, Aqva Silentia, Barrák a další doložení účinkující propojeni; `ok`.


### Kontrola navazujících záznamů e000204R–e000209P

- `e000204R` – oficiální archiv Zóny A potvrzuje březen 1989, Svitavy a čtyři aktuální vazby: Zóna A, Aku-Aku, Rozmazané děti a Oscar Band. Zápis pokračuje výpustkou („...“), další účinkující proto nejsou uzavřeni; měsíc zůstává jedinou doloženou časovou přesností a `ok` se nepřidává (https://www.zonaa.sk/koncerty.html).
- `e000205D` – Projekt Punk eviduje u Diturvitu dochovanou živou nahrávku „Live Nitra“ z roku 1985. Dokládá Diturvit a rok záznamu, nikoli přesný den ani konkrétní venue; tyto údaje se nedoplňují (https://www.projektpunk.cz/online/Diturvit).
- `e000206P` – biografie Spray potvrzuje koncertní debut v roce 1985 na festivalu v B klubu, Bratislava; venue profil `v000234B` a kapela `b000048S` jsou propojeny. Den ani oficiální název festivalu zdroj neuvádí (https://bandzone.cz/spray?at=info&np=1&vc=1).
- `e000207K` – biografie Spray potvrzuje koncert s Kótou 22 v Lamači v roce 1986. Obě kapely (`b000048S`, `b000168K`) jsou propojeny; přesný den ani konkrétní prostor nejsou uvedeny (https://bandzone.cz/spray?at=info&np=1&vc=1).
- `e000208P` – retrospektivní článek potvrzuje první veřejné vystoupení Containeru v Banské Bystrici v roce 1989 se Šanovem, Hasiacím prístrojom, Znouzectností a Ostrovem P. Pět současných vazeb odpovídá jmenovaným kapelám; den ani venue nejsou doloženy (https://www.nitrak.sk/clanky/3498/vo-veku-55-rokov-zomrel-lubos-punky-spendel-spevak-kapely-container-zo-zlatych-moraviec).
- `e000209P` – vlastní historie Containeru potvrzuje 2. 2. 1990 jako první oficiální koncert v Banské Bystrici a uvádí Šanov a Ostrov P. Tři vazby odpovídají Containeru, Šanovu a Ostrovu P. Odlišný záznam o veřejném vystoupení v roce 1989 zůstává samostatnou událostí; venue není uvedeno (https://bandzone.cz/container?at=postList&mainTabs-postList-pg=8).


### Revize profilu New Kids on the Bollocks a eventů e000210K/e000211P/e000213K

- Profil `b000169N` byl sjednocen na kanonický název **New Kids on the Bollocks**. Ten používá oficiální historie Horkýže Slíže, dobový scene report a archiv nahrávky; koncertní rejstřík Archívu DIY fanzinov zapisuje singulární variantu „Bollock“. Jde o pravopisnou variantu stejné nitrianské kapely, ne o druhý profil (https://hokryzeslize.webnode.sk/o-nas/; https://knihovna.skinhead.cz/real_enemy/re_3.pdf#page=14; https://muzika-komunika.blogspot.com/2013/04/new-kids-on-bollocks-demo-1994.html).
- Aktualizován také index `indexb_SK_N.json` a názvy eventů `e000210K` a `e000213K`, které obsahovaly starší singulární podobu. Kanonické ID zůstává `b000169N`.
- U `e000211P` byly odstraněny duplicitní záznamy zdroje s ID `S2`; zachován jeden oficiální zdroj Horkýže Slíže a jeden sekundární koncertní rejstřík. Oficiální historie potvrzuje únor 1993, DK Ivánka pri Nitre a všechny tři spoluúčinkující: 12 stupňov, Amnestia a New Kids on The Bollocks. Přesný den 1. 2. je podložen pouze sekundárním rejstříkem (https://hokryzeslize.webnode.sk/o-nas/; https://ziny-archiv.blogspot.com/2016/08/archiv_24.html).


### Revize eventu e000216K – Púchov, XXX klub, 13. 5. 2006

- Při kontrole rozporu mezi archivem Načo Názov a archivem Totálního nasazení bylo ověřeno, že se akce týkala čtyř kapel. Oficiální archiv Totálního nasazení uvádí Načo Názov, Ilegality a S.N.T.! jako další účinkující (https://totaci.cz/koncerty, záznam 13. 5. 2006); Punkgen samostatně potvrzuje Totální nasazení, SNT a Ilegality, ale Načo Názov ve svém výčtu vynechává (https://punkgen.sk/koncerty.php?year=2006).
- Opraven event `e000216K`: kanonický lineup je Totální nasazení (`b000080T`), Načo Názov (`b000069N`), Ilegality (`b000208I`) a S.N.T.! (`b000221S`). Předchozí event obsahoval pouze tři kapely; nyní doplněna chybějící vazba Načo Názov a upraven název eventu i měsíční index.
- Záznam koncertu v profilu Načo Názov je správný a zůstává; nejde o tour. Datum, klub a všechny čtyři účasti jsou doloženy; event zůstává `ok`.


### Revize eventů e000217K a e000218K – Púchov, 2006

- `e000217K` – sjednocen duplicitní záznam zdroje, protože oba záznamy odkazovaly na stejný koncertní archiv Punkgen. Archiv potvrzuje 7. 7. 2006, XXX klub v Púchově a kompletní pětici Načo Názov, Picasso Blot, S.N.T.!, Recidiva a Fatal Error. Opraven název eventu a jeho index tak, aby uváděly celý lineup; opraveny i příznaky ověření data a lineupů (https://punkgen.sk/koncerty.php?year=2006).
- `e000218K` – sjednoceny duplicitní záznamy reportu z Punkgenu; ponechán archiv koncertů a samostatný dobový report. Kompletní lineup je Načo Názov, Zeměžluč, Picasso Blot, Bariéra, Scarto a Ilegality. Archiv uvádí XXX klub; nadpis reportu uvádí XXL, ale text reportu XXX. Zachován XXX podle koncertního archivu a textu reportu. Opraven název eventu, index a zdrojové vazby pro jednotlivé kapely; přesné datum 20. 10. 2006 potvrzují oba prameny (https://punkgen.sk/koncerty.php?year=2006; https://www.punkgen.sk/reporty.php?id=66).


### Revize eventů e000221K–e000223K – leden až březen 2010

- `e000221K` – Punkgen uvádí 23. 1. 2010 v KD Beluša šest kapel: Debustrol, Načo Názov, Suburban Terrorist (USA), Flessless, Brainscan a Editor. Zachována samostatná minimální identita americky označeného Suburban Terrorist (`b000657S`), bez sloučení se slovenskou stejnojmennou kapelou. Odstraněny duplicitní kopie téhož zdroje, opraven název eventu a index, všechny vazby ověřeny (https://punkgen.sk/koncerty.php?year=2010).
- `e000222K` – Punkgen potvrzuje 13. 2. 2010, Barbar, Topoľčany a tři kapely: Načo Názov, Sixth Sense a Fight 4 Life. Odstraněna duplicitní kopie stejného zdroje, opraven název eventu a index i nepravdivé příznaky neověřeného data (https://punkgen.sk/koncerty.php?year=2010).
- `e000223K` – Punkgen potvrzuje 27. 3. 2010, Smerr Pub, Žilina a lineup Zeměžluč, Načo Názov a Potulný orchester. Odstraněna duplicitní kopie stejného zdroje, opraven název eventu a index i příznaky ověření data a lineupů (https://punkgen.sk/koncerty.php?year=2010).


## Další dávka – eventy 310–319

- `e000310E` – Cidre Punk Fest vol. 5, Újezd u Chanovic (16. 7. 2022); doplněny Piknik (`b000769P`), Ty Zmrde! (`b000770T`), Problems! (`b000771P`), Volant, Nízká úroveň (`b000772N`) a Aqva Silentia; úplný lineup potvrzuje report Hudební knihovny, `ok`.
- `e000311E` – Extreme MTB Race & Rock Festival, Hukvaldy (23. 7. 2022); doplněny Critical Acclaim (`b000773C`), Hell Paso (`b000774H`), Bikkinyshop (`b000775B`) a Nomura (`b000776N`) k Degradaci a Aqva Silentia; kompletní oficiální program KTK Studio, `ok`.
- `e000312E` – Punk Picnic 15, Kamenité, Vyšní Lhoty (6. 8. 2022); doplněni HNF (`b000001H`) k Davové psychóze, Šanovu 1, Hasiacímu prístroji, Nekultuře a Aqva Silentia; úplnou šestici potvrzují Darkzin i PUNKGEN, `ok`.
- `e000313E` – Trampled Boot Fest 2, Velká Bíteš (7. 5. 2005); doplněni Hoten Toten (`b000183H`), Mawataki (`b000777M`) a Karel Kryl revival (`b000778K`) k Aqva Silentia; čtyři účinkující potvrzují dva městské zpravodaje, `ok`.
- `e000314E` – Punk Picnic 45, Detonátor, Frýdlant nad Ostravicí (9. 8. 2008); zdroj Vysokého Napětí uvádí šest kapel a další dva účinkující, kteří zatím nejsou identifikováni; bez `ok`.
- `e000315E` – Punk Picnic 14, Lubina (9. 10. 2010); lineup je doložen pouze dobovým oznámením, uskutečnění akce zatím nepotvrzeno; bez `ok`.
- `e000316E` – U Tetoura, Zlín-Malenovice (15. 10. 2010); lineup Aqva Silentia, Spínací špendlík, Degradace, Vysoké Napětí a Anti-Covers; propojeno s turné `t000004A`, `ok`.
- `e000317E` – Sokolík, Frýdek-Místek (7. 3. 2009); doplněn The Perdition (`b000779T`) k Znouzectnosti a Aqva Silentia. Městský zpravodaj koncert pouze avizuje a existují rozpory v čase; bez `ok`.
- `e000318E` – Detonator Fest No. 4 (18. 5. 2001); zdroj uvádí Zeměžluč, We-me-no, Aqva Silentia a další; bez úplného programu, bez `ok`.
- `e000319E` – Millenium, Slaný (10. 11. 2001); archiv Totálního nasazení uvádí Aqva Silentia, ale úplnost samostatného koncertu zatím není potvrzena; bez `ok`.

- Turné `t000004A` „Aqva Silentia – 15 let proti zkáze tour 2010“: doplněno `tour_id` u zastávek `e000304E`, `e000305E`, `e000306E`, `e000307E` a `e000316E`. Tour record už všechny tyto eventy evidoval v `event_ids`.


### Revize eventů e000224P–e000226K – duben až červen 2010

- `e000224P` – ponechán jediný záznam dobové pozvánky SIGI agency; odstraněna duplicitní kopie téhož URL. Pozvánka potvrzuje 30. 4. 2010, velký sál kulturního domu v Moravanech nad Váhom a čtyři kapely Načo Názov, Začiatok Konca, Punkreas a Odpad. Čas 19:00 v textu pořadatele se liší od 21:00 v záhlaví Szene1.at; tento rozpor zůstává zaznamenán, datum je ověřeno (https://www.szene1.at/event/punk_show_kulturny_dom_moravany_nad_vahom_30-4-2010-eid252278).
- `e000225K` – Punkgen potvrzuje 22. 5. 2010, Klub Dreváreň, Považská Bystrica, a kompletní lineup Načo Názov, Ilegality a Fight4life. Odstraněna duplicitní kopie stejného zdroje, opraven název eventu a index, datum a všechny tři vazby ověřeny (https://punkgen.sk/koncerty.php?year=2010).
- `e000226K` – Punkgen potvrzuje 12. 6. 2010, Bunker, Prešov, a lineup Načo Názov, Alerta a Deformácia. Odstraněna duplicitní kopie stejného zdroje, opraven název eventu a index, datum a všechny tři vazby ověřeny (https://punkgen.sk/koncerty.php?year=2010).

- `e000310E` – Cidre Punk Fest vol. 5, Újezd u Chanovic (16. 7. 2022); doplněno všech šest kapel Piknik, Ty Zmrde!, Problems!, Volant, Nízká úroveň a Aqva Silentia; `ok`.
- `e000311E` – Extreme MTB Race & Rock Festival, Hukvaldy (23. 7. 2022); doplněno všech šest hudebních kapel Degradace, Aqva Silentia, Critical Acclaim, Hell Paso, Bikkinyshop a Nomura. Neklan je pouze host ke křtu knihy, ne kapela; `ok`.
- `e000312E` – Punk Picnic 15, Kulturní areál Kamenité (6. 8. 2022); doplněno HNF, takže lineup obsahuje všech šest kapel; `ok`.
- `e000313E` – Trampled Boot Fest 2, Velká Bíteš (7. 5. 2005); doplněni Hoten Toten, Virus punk, Mawataki a Karel Kryl revival k Aqva Silentia; `ok`.
- `e000314E` – Punk Picnic 45, Detonátor, Frýdlant nad Ostravicí (9. 8. 2008); potvrzeno pět kapel, ale archiv uvádí ještě dva nejmenované účinkující; bez `ok`.
- `e000315E` – Punk Picnic 14, Hospoda Lubina (9. 10. 2010); doplněno všech osm kapel z dobového oznámení. Jde o oznámený program bez následného reportu, ale lineup je kompletně propojen; `ok`.
- `e000316E` – Aqva Silentia – 15 let proti zkáze tour, U Tetoura (15. 10. 2010); propojeno do `t000004A`; `ok`.
- `e000317E` – Sokolík, Frýdek-Místek (7. 3. 2009); doplněn The Perdition (ex Rev Ulice). Program je doložen městským zpravodajem, skutečné odehrání není potvrzeno následným reportem; `ok` pro úplnost lineup.
- `e000318E` – Detonator Fest No. 4, Lesopark Ostrava (18. 5. 2001); potvrzeni Aqva Silentia, Zeměžluč a We-me-no, archiv uvádí i další neuvedené kapely; bez `ok`.
- `e000319E` – Klub Millenium, Slaný (10. 11. 2001); archiv Totálního nasazení uvádí pouze Aqva Silentia; lineup ověřen; `ok`.


### Opětovná kontrola navazujících eventů e000200S, e000202K a e000204R

- `e000200S` – znovu ověřena oficiální kronika Led Sezelim (https://ledsezelim.estranky.cz/clanky/den-po-dni---z-kroniky-kapely-/1993---1995/). Potvrzuje 18. 9. 1993, místní kulturák ve Starém Šachově a sedm skutečně vystupujících kapel: Lunch Beat, Starý dobrý cirkus, Tei Purinui, Fuck Off, Tupá parta, Velvet Canibals a Ješitný Jolan (vystoupení Richny s Ješitným Jolanem). Led Sezelim nevystoupili. Konkrétní název/adresa kulturáku z pramene určit nejde; `venue_id` zůstává `null`, event bez `ok`.
- `e000202K` – znovu ověřena oficiální historie Našrotu (https://www.nasrot.cz/page/historie-1988-1992/s43.aspx). Potvrzuje Našrot, Zpupný potomek, Veselé potápěče, Urnový háj a Atomovou mihuli, ale výslovně dodává „a další“. Pět evidovaných kapel je potvrzených, úplný lineup nikoli; nepřidávat domnělá jména a ponechat bez `ok`.
- `e000204R` – znovu ověřen oficiální archiv Zóny A (https://www.zonaa.sk/koncerty.html). Pro březen 1989 ve Svitavách uvádí Zónu A a za ní Aku-Aku, Rozmazané děti, Oscar Band a výpustku. Čtyři evidované vazby jsou potvrzené, ale výpustka značí další nejmenované účinkující. Datum ponechat pouze na úrovni měsíce, venue neidentifikováno, event bez `ok`.
- U těchto tří eventů nebyl nalezen spolehlivý pramen, který by doplnil chybějící identifikaci venue nebo úplný lineup. Neoznačovat je jako opravené jen na základě neúplných údajů.


### Opětovná kontrola eventu e000219F – Fest Pod Parou 2007

- Ověřen oficiální archiv Leniwiec (https://leniwiec.eu/koncerty_arch_e.html), oficiální archiv Volantu (https://www.volant.cz/konc_main.php?year=2007), festivalový archiv (https://festivaly.eu/fest-pod-parou-2007), městská kronika Moravské Třebové (https://www.moravskatrebova.cz/filemanager/files/198857.pdf#page=7) a dobová zpráva ČTK (https://www.lidovky.cz/domov/the-exploited-miri-do-trebove.A070817_000090_ln_noviny_sko).
- Aktuální `band_ids` obsahuje 29 identifikovaných kapel. Festivaly.eu uvádí 28 jmen, oficiální archiv Leniwiec přidává Oranžovej vykřičník a Volant potvrzuje vlastní vystoupení 18. 8. 2007 i další účinkující.
- Městská kronika uvádí 33 kapel, dobová zpráva ČTK 35. Rozdíl oproti 29 identifikovaným kapelám znamená, že lineup zůstává neúplný; další jména nelze doplňovat odhadem. Datum 17.–18. 8. 2007 a areál Na Liščí stezce jsou doloženy. Event zůstává bez `ok`.
- Odstraněn duplicitní zdrojový záznam S65 z eventu; S50 zůstává jediným zdrojem festivalového seznamu 28 jmen. Přidán dobový článek ČTK jako S67 a opravena chybná formulace počtu v poznámce k městské kronice (33, nikoli přibližně 35).


### Opětovná kontrola eventu e000231U – Urpín Fest 2017

- Ověřeny oficiální archivy ŠHT (https://sht.szm.sk/koncerty.htm) a Abstract (https://www.abstractband.eu/tour.html), dobový festivalový přehled BBonline (https://bystrica.dnes24.sk/okres/revuca/letny-tahak-pre-milovnikov-hudby-podrobny-zoznam-festivalov-v-banskobystrickom-kraji-274100) a koncertní archiv Attack of Rage (https://bandzone.cz/attackofrage?at=gig&gy=2017).
- Do eventu doplněn Hasiaci prístroj (b000164H) podle oficiálního archivu Abstract. V katalogu již existoval správný profil; nový profil se nezakládal. Aktuální band_ids obsahuje 18 identifikovaných kapel.
- Dobový přehled píše „Resistance ZZ“, zatímco oficiální archiv ŠHT a archiv Attack of Rage shodně uvádějí Resistance 77. Zachováno kanonické ID Resistance 77 (b000628R); variantu „Resistance ZZ“ nelze bez dalšího zdroje zakládat jako druhou kapelu.
- Festivalový přehled Festivaly.eu eviduje také „I AM I“, ale nebyl nalezen nezávislý primární pramen ani bezpečná identifikace tohoto jména. Zatím nepřidávat do band_ids; ponechat jako neověřenou stopu.
- Pramen Attack of Rage uvádí dalších osm nejmenovaných kapel; festivalový program proto není kompletní. Místo je v dostupných zdrojích popsáno jako Banská Bystrica–Šalková, ale konkrétní areál není spolehlivě doložen; venue_id zůstává null. Event zůstává bez ok.


### Konsolidace duplicitního záznamu XII. Punk Fest – e000233X / e000302N

- Porovnány záznamy e000233X a e000302N. Jde o tutéž akci v Hale Bodus v Havlíčkově Brodě dne 24. 2. 2018: shodný název, místo a datum; osm jmen z reportu se překrývá s třinácti kapelami na dobovém plakátu PUNKGEN.
- Kanonický záznam ponechán pod starším ID e000233X. Doplněn úplný plakátový lineup: Purgen, High Society, Rozpor, Načo Názov, Rúbanisko, N.V.Ú., Do Řady!, P.S., Čertůf punk, Just War, RV-4, Zputnik a T.D.O. Všechny kapely používají existující profily.
- Přidán zdroj S77 (PUNKGEN, včetně plakátu https://punkgen.sk/plagaty/punkfest12.jpg), čas začátku 16:00 a potvrzené venue Hala Bodus. Report Punk.cz potvrzuje, že se akce 24. 2. uskutečnila.
- Sekundární Festivaly.eu uvádí interval 24.–25. 2., ale plakát a report potvrzují pouze 24. 2.; druhý den se nepodařilo doložit, proto je event veden pouze na 24. 2.
- Duplicitní soubor e000302N odstraněn, jeho položka odebrána z indexu, odkaz v profilu Načo Názov přesměrován na e000233X. Tracker: e000233X označen ok; e000302N zaznamenán jako duplicitní a sloučený do e000233X.


### Opětovná kontrola eventu e000234C – Číro Fest 2018

- Ověřeny koncertní archivy Nežfaleš/P.U.M. a oba dobové fotoreporty iREPORT: první den (https://www.ireport.cz/ciro-fest-2018-punk-cira-a-skvele-pocasi) a druhý den (https://www.ireport.cz/fotoreporty/ciro-fest-2018-cira-a-skvele-pocasi-podruhe).
- Druhý den 22. 4. 2018 iREPORT výslovně jmenuje Apple Juice, Tragedis, Rozpor, Muerti, P.U.M. a Plexis. Pět kapel už v eventu bylo; doplněn chybějící Tragedis (b000486T) pod existujícím profilem.
- Potvrzen interval 20.–22. 4. 2018 a venue Modrá Vopice. Aktuální lineup má 16 identifikovaných kapel, ale archiv Nežfaleš/P.U.M. stále výslovně uvádí dalších deset nejmenovaných kapel. Event zůstává bez ok; žádná z těchto deseti se nesmí domýšlet.


### Opětovná kontrola eventu e000235P – Punkáči deťom 2022

- Znovu přečten oficiální program pořadatele (https://www.inviton.eu/e-11976/festival-punkaci-detom-2022): potvrzuje 24.–27. 8. 2022, letiště Trenčín, 52 jmenovaných interpretů a současně uvádí „a další“ a téměř 70 účinkujících. Datum i venue jsou nyní ověřeny přímo pořadatelem.
- Zkontrolován seznam Darkzin (https://collaborate.darkzin.cz/archiv-probehlych-akci/punkaci-detom-2022/). Doplněn chybějící Pentagramček (b000696P) pod již existujícím profilem. Aktuální lineup obsahuje 57 identifikovaných kapel: 52 jmen z oficiálního programu a další jména doložená GoOut/Darkzin.
- The Adicts zůstávají správně vynecháni, protože Darkzin je uvádí jako odpadlou kapelu. Organizátor přesto uvádí téměř 70 interpretů; nejméně několik jmen tedy stále chybí. Event zůstává bez ok.
- Aktualizován také profil venue v000098L Letiště Trenčín o přímý zdroj pořadatele.


### Oprava venue Punkáči deťom a sloučení denního záznamu 2025

- Odhalena chybná vazba festivalových ročníků na venue v000091F „Farma Ryby“. Oficiální web pořadatele výslovně varuje, že Farma Ryby Opatovce leží na druhé straně kanálu a není to festivalový areál. Založen samostatný kanonický profil v000241K „Kemping Rybníky Opatovce“ podle oficiálního webu kempu a pokynů pořadatele.
- Venue v000241K propojeno s eventy e000232P (2017), e000241P (2023), e000244P (2024) a e000246P (2025). Profil v000091F byl opraven na samostatnou Farma Ryby; festivalové eventy už na něj neodkazují.
- e000232P – oficiální program Invition potvrzuje 46 jmenovaných interpretů a areál rybníků v Opatovcích. Záznam zachovává interval 31. 8.–3. 9.; pořadatel uvádí tři hrací dny do 2. 9. a ranní kyvadlové odjezdy 3. 9. Rozpor mezi textem stránky a jejím zápatím (Letisko Trenčín) je zaznamenán.
- e000241P – přidán dobový článek Netky/TASR citující zakladatele festivalu; potvrzuje 23.–26. 8. 2023 a kemping Rybníky Opatovce. Duplicity zdrojů S2/S3 odstraněny; 53 identifikovaných kapel zůstává neúplných, protože pořadatel/GoOut uvádí přes 60 účinkujících.
- e000244P – oficiální retrospektiva pořadatele potvrzuje 29.–31. 8. 2024 a doplňuje The Locos, The Skinflicks, Punk Floid a Stará Puška. Pro The Locos (b000786T) a The Skinflicks (b000787T) založeny samostatné profily; ostatní dvě kapely použily existující kanonická ID. „Gulatax“ v retrospektivě je přepis Gutalaxu, nikoli nová kapela. Zdroj končí „a další“, event zůstává bez ok.
- e000246P – oficiální web potvrzuje termín 28.–30. 8. 2025 a Kemping Rybníky Opatovce. Denní event e000607D (30. 8. 2025) obsahoval pouze 16 kapel, které jsou všechny již v 45členném lineupu e000246P; nešlo o samostatnou akci. e000607D byl sloučen do e000246P, jeho JSON a indexová položka odstraněny, tracker označen dup->e000246P.


### Revize eventu e000245K – Klobucké punkování 2024

- Rozpor The Minority versus Hrubý domáci produkt byl znovu ověřen. Darkzin (stav k 3. 10. 2024) uvádí The Minority; Festivaly.eu v následném záznamu uvádí Hrubý domáci produkt. Oficiální koncertní archiv The Minority (https://www.theminority.sk/koncerty) výslovně potvrzuje vystoupení The Minority 12. 10. 2024 ve Valašských Kloboukách. Obě kapely proto zůstávají v band_ids; nejde o vzájemně se vylučující varianty.
- Název eventu a měsíční index rozšířeny o Hrubý domáci produkt. Aktuálně je doloženo sedm kapel: Konflikt, N.V.Ú., Načo Názov, Degradace, The Minority, Hrubý domáci produkt a Vysoké Napětí.
- Festivaly.eu v popisu uvádí „a další interpreti“, proto nelze prohlásit úplnost programu; event zůstává bez ok.


### Opětovná kontrola eventu e000250P – Punkáči deťom: Winter Edition 2026

- Oficiální web pořadatele (https://punkacidetom.sk/koncerty/) potvrzuje 28. 2. 2026 v Smer Klubu 77 v Žilině.
- Předkoncertní archiv Darkzin a GoOut uvádí shodně pět kapel: Načo Názov, Punk Floid, Nekultura, Štamgasti a Rumaska.
- Video z 1. 3. 2026 (https://www.youtube.com/watch?v=ChOYABFCv8o) přímo potvrzuje vystoupení Načo Názov, Nekultura, Štamgasti a Punk Floid. Rumaska zůstává pouze v předkoncertních seznamech bez nezávislého potvrzení skutečného vystoupení.
- Festivaly.eu a LiveMusic uvádějí navíc Driák, ale Darkzin ani GoOut jej v předkoncertním programu nemají a video jeho vystoupení nepotvrzuje. Driák proto zůstává v band_ids jako sporný účinkující, s neověřenou vazbou; doprovodný anglický text Festivaly.eu navíc kopíruje program Winter Edition 2025 (Muerti, Bratislavské Dievčatá, RROR), takže tato tři jména se do eventu nepřidávají.
- Aktuální lineup zůstává šesti jmény, ale úplnost a skutečné vystoupení Rumasky/Driáku nejsou uzavřeny. Event bez ok.


### Revize eventu e000268K – Rockové mrazenie 2007, Púchov

- PUNKGEN uváděl pouze Konflikt, Načo Názov a Arzén s výpustkou. Dobové zdroje Metalopolis (https://www.metalopolis.net/news/18263/Rockove-mrazenie-2007/) a TopStar/SITA (https://topstar.noviny.sk/33023-headlinerom-rockoveho-mrazenia-bude-nazareth) potvrzují kompletní šestici: Arakain, Arzén, Konflikt, Načo Názov, Face of Agony a Nazareth. TopStar výslovně uvádí, že sestavu uzavírá Arzén.
- Oficiální archiv Konfliktu/Pala Chodelky (https://www.palochodelka.com/index.php?where=11) potvrzuje 30. 11. 2007, Púchov a Športovou halu. Event přejmenován na Rockové mrazenie 2007 a doplněn na šest kapel.
- Založen venue v000242S „VŠH Púchov“; přesná adresa zůstává neověřená.
- Arakain propojen s existujícím profilem b000565A. Založeny chybějící profily Face of Agony (b000788F; thrash metal, Púchov, 1995–2018) a Nazareth (b000789N; skotský hard rock, Dunfermline, od 1968). Event označen ok.


### Revize eventu e000271K – Noc punku vol. 2, Piano Club

- Oficiální městský program Trenčína (https://visit.trencin.sk/wp-content/uploads/2021/01/KAM-v-Trencine-03-2007.pdf#page=9) potvrzuje 23. 3. 2007 v Piano Clubu „Noc punku vol. 2“ a čtyři jmenované kapely: Konflikt, Grobiani, Načo Názov a Fatal Error; text pokračuje výpustkou, proto lineup zůstává otevřený.
- Doplněn Fatal Error jako účinkující pod novým profilem b000790F, nikoli pod existujícím b000199F (Fatal Error z Holíče, jehož činnost skončila v roce 2006). Bandzone a Databáza punku dokládají samostatnou punkovou kapelu Fatal Error z Dubnice nad Váhom/Nové Dubnice; její totožnost s kapelou v programu 2007 je pravděpodobná, ale ne zcela prokázaná, proto je vazba v eventu označena jako neověřená.
- Venue Piano Club (v000099P) a datum potvrzuje městský program. Event zůstává bez ok kvůli výpustce v programu a neuzavřené identitě Fatal Error.


### Oprava chybně přiřazeného lineupu eventu e000274K – Bar Laguna, Vranov-Lomnica

- Zjištěna zásadní chyba v původním eventu: lineup Načo Názov / Deformácia / Problém byl převzat z jiné akce 1. 12. 2007 v Žilině (Honey Bunny, e000269K). Pro 29. 9. 2007 ve Vranově-Lomnici PUNKGEN uvádí Mad Pigs, Risposta a Hippie Killer.
- Dobový plakát (https://punkgen.sk/plagaty/madpigsrispostavt.jpg) nezávisle potvrzuje datum, Bar Laguna a přesně tyto tři kapely. Event přejmenován na „Distort and Raw – Mad Pigs / Risposta / Hippie Killer“, opraveny band_ids a doplněn přímý odkaz na plakát.
- Odstraněna chybná koncertní položka e000274K z profilu Načo Názov; správný koncert Načo Názov / Deformácia / Problém zůstává u eventu e000269K v Žilině.
- Mad Pigs propojeno s existujícím profilem b000407M. Založeny samostatné profily Risposta (b000791R; crust/punk z Přísnotic) a Hippie Killer (b000792H; slovenská crustová kapela, místo původu se v pramenech rozchází mezi Vranovem a Prešovem). Event označen ok.


### Korekce úplnosti lineupu – e000314E a e000318E

- e000314E Punk Picnic 45: archiv Vysokého Napětí jmenuje pět kapel a pokračuje „a další“. Příznak úplnosti /band_ids opraven na false; další kapely nejsou doloženy.
- e000318E Detonator Fest No. 4: archiv Totálního nasazení jmenuje Zeměžluč, We-me-no, Aqva Silentia a další. Příznak úplnosti /band_ids opraven na false; další kapely nejsou doloženy.
- Oba eventy zůstávají bez ok.


### Korekce úplnosti lineupu – e000324E Kravál fest No. 3

- Archiv Totálního nasazení potvrzuje 8. 8. 2003 na hřišti Kunčice Aqva Silentia, Kohout plaší smrt, Tass a další kapely. Příznak úplnosti /band_ids opraven na false; další účinkující nejsou pojmenováni.
- Event zůstává bez ok.


### Revize eventu e000334E – Zelesa Fest, Kamýk nad Vltavou

- Oficiální web obce potvrzuje současný název „Kamýk nad Vltavou“; archiv The Fialky používá podobu „Kamejk nad Vltavou“. Opraveno pole city na Kamýk nad Vltavou.
- Zachována pracovní podoba názvu „Zelesa Fest“, ale zdrojový archiv píše „Zalesa fest“; pravopisný rozpor zůstává zaznamenán.
- Archiv uvádí Aqva Silentia, Ohlašovnu a výpustku „…“. Příznak úplnosti /band_ids opraven na false; konkrétní venue ani další účinkující nejsou doloženi. Event bez ok.


### Revize eventu e000337E – U Slunka, Jeseník

- Archiv Vysokého Napětí potvrzuje 30. 1. 2010 v Jeseníku (U Slunka) Aqva Silentia, Vysoké Napětí, Vision Days a další. Žádné další jméno se nepodařilo doložit; příznak úplnosti /band_ids zůstává false.
- Odstraněn duplicitní zdroj S2, který odkazoval na stejnou URL jako S1. Konkrétní venue profil ani další účinkující nejsou doloženi; event bez ok.


### Revize eventu e000338E – Hospoda u Šimaly, Havířov

- Archiv Vysokého Napětí potvrzuje 19. 2. 2010 v Havířově (Hospoda u Šimaly) Aqva Silentia, Vysoké Napětí, Vision Days a další. Další jména se nepodařilo doložit; příznak úplnosti /band_ids zůstává false.
- Odstraněn duplicitní zdroj S2 se stejnou URL jako S1. Venue profil není bezpečně identifikován; event bez ok.


### Revize eventu e000340E – Brněnec fest 2010

- Archiv Vysokého Napětí potvrzuje 26. 6. 2010 Brněnec fest s Aqva Silentia, Vision Days, Vysokým Napětím a dalšími. Další kapely ani přesné místo v obci nejsou pojmenovány; příznak úplnosti /band_ids zůstává false.
- Odstraněn duplicitní zdroj S2 se stejnou URL jako S1. Event bez ok.


### Rozšíření lineupu e000342E – Sweetsen fest 008, Frýdek-Místek

- Nalezen podrobný oficiální program v červnovém Zpravodaji města (https://www.frydekmistek.cz/wp-content/uploads/2022/05/1-6-2008.pdf#page=12). K dosavadním 17 kapelám doplněni Hanka/Hana Kopřivová, Chvilka poezie, Koistinen a Slepí Křováci; Slepí Křováci používají existující profil b000880S. Doplněn také hip-hopový projekt Silezja Unja.
- Na Stoun Stage doplněni Khomator, Sektor III, Turt, Paya, Fatal Error, Kenta/KattyGyal Kenta a Gabriell Money. Kenta je propojena s profilem KattyGyal Kenta; Silezja Unja je jeden projekt, i když se v programu objevuje na obou scénách.
- Doplněno všech osm pojmenovaných DJs/MCs: DJ Burchak, DJ Daniell, DJ Lowa, DJ Wenca, DJ Smario, DJ Pickfick, DJ Wenia a MC Corehard. Pro interprety bez dalších biografických pramenů byly založeny minimální profily s neznámými údaji ponechanými jako null.
- Celkem je nyní propojeno 37 unikátních jmen. Pořadatel uvádí „na 40 kapel a DJs“, proto lineup zůstává označen jako neúplný; několik dalších účinkujících může být nejmenovaných. Opraven duplicitní zdroj S2 a doplněn oficiální zdroj S3.


- Kanonický název eventu e000342E sjednocen na oficiální podobu „Sweetsen fest 008“ (bez chybného spojovníku „Sweet-sen“); aktualizován také měsíční index.


### Revize eventu e000345E – Underground Fest V, Martin

- Název eventu sjednocen na „Underground Fest V – Martin“, aby odpovídal festivalu a měsíčnímu indexu, nikoli jen dvěma z jeho účinkujících.
- Zachováno všech 48 propojených kapel z oficiálního programu. Oznámení pokračuje dalšími jmény („HOW?NO!CUC...“), proto zůstává /band_ids neúplné a event bez ok.
- Odstraněna duplicitní kopie zdroje FOBIAZINE; zachováno jedno oficiální oznámení a samostatný archiv PUNKGEN.


### Revize FM OPEN FEST a DOBRfest 2012 – e000359E / e000360E

- Rozpor v koncertním archivu Mletého Standardu byl rozřešen jako dvě samostatné akce konané ve stejný den: FM OPEN FEST v Sokolíku, Frýdek-Místek (e000359E), a DOBRfest v areálu Cyklobaru, Dobrá (e000360E). Mletý Standard má vlastní archivní záznam pro FM OPEN FEST a dobový obecní report pro DOBRfest; časy vystoupení nejsou známy, takže obě účasti zůstávají evidovány.
- Z e000359E odstraněn nesouvisející zdroj Doberských listů, který popisuje jinou akci v Dobré. Záznam FM OPEN FEST zůstává s jedním doloženým účinkujícím a bez příznaku ok, protože úplný festivalový program není doložen.
- e000360E doplněn o Final Destiny (`b000812F`), čímž skutečný lineup podle obecní reportáže obsahuje šest kapel: Final Destiny, Mletý Standard, The Lights Of Reims, Trochumoc, Rusty Fox a Bidon. Jakoby Nic bylo pouze původně plánované a Mletý Standard je nahradil.
- Založen venue `v000243C` „Cyklobar – Dobrá“ podle obecní pozvánky a následné reportáže. e000360E zůstává `ok`.


### Revize eventu e000364E – Sweetsen Fest 012, Šapitó Pavlač

- Vlastní archiv Mletého Standardu potvrzuje 28. 6. 2012 ve 20:00 vystoupení na scéně „Šapitó Pavlač“. Katalog Muzikus potvrzuje termín festivalu 28.–30. 6. 2012.
- Šapitó Pavlač je zatím doloženo pouze jako název scény/tentu, nikoli jako samostatná budova nebo přesná adresa; venue_id zůstává null. Další účinkující na této scéně nejsou ověřeni, proto /band_ids není úplné a event bez ok.


### Oprava eventu e000369E – Sweetsen fest 007, Frýdek-Místek

- Opraven zásadní chybný měsíc v eventu: Mletý Standard ve vlastním archivu uvádí 30. 7. 2007, ale oficiální program města, oficiální archiv Kajkery, Tomáš Kočko a Muzikus jednoznačně potvrzují konání Sweetsen festu 007 ve dnech 29.–30. 6. 2007 na stadionu TJ Slezan. Datum v archivu Mletého Standardu je zaznamenáno jako rozpor/pravděpodobný překlep; přesný den jeho vystoupení není znám.
- Event přesunut z července do června, opraveny datum 29.–30. 6. 2007 a venue v000157S (stadion TJ Slezan). Název sjednocen na „Sweetsen fest 007 – Frýdek-Místek“.
- Doplněno 19 jmenovaných účinkujících: Tomáš Kočko & Orchestra, Downbelow, Najzar, Kajkery, Sektor III, Prouza, Hanka Kopřivová, Stone Free, TUT, RK130, Slepí Křováci, Chvilka poezie, Garlands, Dobráci od kosti, Almára, Čadi, Die Biene Maja, The Witness a Mletý Standard. Pro Dobráky od kosti, Almáru, Die Biene Maja a The Witness založeny profily b000813D–b000816T; Garlands sjednoceni s existujícím profilem b000829G.
- Oficiální program uvádí ještě řadu nejmenovaných MCs a DJs; /band_ids proto zůstává neúplné a event bez ok.


### Revize eventu e000374E – Sokolík, 31. 5. 2008

- Datum, Sokolík a účast Mletého Standardu potvrzuje vlastní archiv kapely. Samotný název je však uveden pouze jako odhad („akce se asi jmenovala Kubův koncert rokenrol“); pole /name proto opraveno na neověřené a do názvu přidáno upozornění na nejistotu.
- Další účinkující se nepodařilo doložit. Event zůstává bez ok.


### Revize eventu e000375E – Punk-Rock show, U Arnošta

- Označení „Arnošt“ v koncertním archivu Mletého Standardu propojeno s Hudební hospůdkou U Arnošta v areálu TJ Slezan, Těšínská, Frýdek-Místek. Založen venue profil v000244U a doplněna vazba do eventu.
- Datum 23. 8. 2008 a účast Mletého Standardu zůstávají doloženy; další účinkující nejsou známi, proto event bez ok.


### Revize eventu e000228K – Nezávislý festival XIV., Branišovice (24. 7. 2010)

- Dobový archiv PUNKGEN uvádí přesně 14 účinkujících: Cyness, Pigsty, Davová psychóza, Mizar, X-Core, Načo Názov, Čertůf punk, Ybca, Harmony Bay, Mr. Dynaboom, Idiots Parade, Cop de Fona, Portia a Sakumprásk. Všech 14 jmen odpovídá existujícím kanonickým profilům a vazbám v `band_ids` (https://punkgen.sk/koncerty.php?year=2010).
- Nezávislé koncertní archivy kapel Mizar, Sakumprásk a X-Core potvrzují Branišovice a datum 24. 7. 2010; festival je uváděn jako Nezávislý festival XIV. / Branišovice Fest (https://bandzone.cz/mizar?at=info; https://bandzone.cz/sakumprask?at=gig&gy=2010; https://bandzone.cz/xcore?at=gig&gy=2010).
- Opraveno ověření `datum_od`, `datum_do` a `date_claims`, které bylo chybně ponecháno jako neověřené. Čas 13:00 z archivu PUNKGEN je čas uvedený u festivalové položky, nikoli doložený čas setu Načo Názov.
- `venue_id` zůstává `null`: prameny potvrzují obec Branišovice a festival, nikoli bezpečně identifikovaný konkrétní areál/venue profil. Úplnost lineupů je potvrzena pro 14 jmenovaných kapel; další samostatná kontrola venue zůstává otevřená.


### Revize eventu e000229K – Kompas, Zlaté Moravce (27. 8. 2010)

- PUNKGEN uvádí čtyři konkrétní kapely: Pants of fire (`b000214P`), Načo Názov (`b000069N`), Vandali (`b000226V`) a Bačova fujara (`b000187B`), ale seznam končí výpustkou `..`; archiv tedy výslovně naznačuje další účinkující, jejichž jména nejsou uvedena (https://punkgen.sk/koncerty.php?year=2010).
- Datum, město, venue Kompas a čtyři jmenované kapely zůstávají doložené. `band_ids` obsahují všechny čtyři jmenované kapely, ale úplnost lineupů není prokázána. Opraveny zdrojové poznámky a příznak `/band_ids` na neověřenou úplnost; z `event_oprava.json` odstraněno chybné `ok`.


### Revize eventu e000230K – Randal Club, Bratislava (22. 10. 2010)

- Dobový report PUNKGEN uvádí přesně tři vystupující kapely a popisuje jejich pořadí: Cisterna, Nekultúra a Načo Názov. Zároveň potvrzuje, že šlo o poslední koncert Načo Názov před přerušením činnosti (https://www.punkgen.sk/reporty.php?id=239).
- Všechna tři kanonická ID v `band_ids` odpovídají reportu: Cisterna (`b000192C`), Nekultúra (`b000212N`) a Načo Názov (`b000069N`). Venue Randal Club (`v000089R`) je uvedeno přímo v záhlaví reportu.
- Odstraněn duplicitní zdroj `S3`, protože odkazoval na stejný report jako `S55`. Název eventu a měsíční index byly sjednoceny na celý lineup. Opraveny chybné příznaky ověření přesného data a `date_claims`; event zůstává `ok`.


### Kontrola eventu e000235P – Punkáči deťom 2022, Trenčín (24.–27. 8. 2022)

- Event obsahuje 57 různých kanonických `band_ids`; kontrola rekurzivního stromu repozitáře potvrdila, že všech 57 profilů existuje a žádné ID se v seznamu neopakuje.
- Oficiální stránka pořadatele uvádí 52 jmenovaných interpretů a výslovně doplňuje „a ďalší“, přičemž avizuje téměř 70 interpretů. GoOut a Darkzin doplňují další jména; Darkzin zároveň uvádí změnu programu, kdy The Adicts odpadli, a další nejmenované interprety. Stávající lineup proto nelze považovat za úplný a event správně zůstává bez `ok` (https://www.inviton.eu/e-11976/festival-punkaci-detom-2022; https://goout.net/en/punkaci-detom-2022/ezgrsjf/; https://collaborate.darkzin.cz/archiv-probehlych-akci/punkaci-detom-2022/).
- Datum 24.–27. 8. 2022, Trenčín a letiště Trenčín jsou potvrzeny oficiálním programem. Žádné další kapely nebyly domýšleny; otevřeným úkolem je dohledat zbývající účinkující z téměř sedmdesáti avizovaných interpretů.


### Revize eventu e000236N – Night Punk, klub Mír, Uherské Hradiště (3. 9. 2022)

- Přímá kontrola archivní stránky Darkzin potvrzuje datum 3. 9. 2022, začátek v 18:30, klub Mír na náměstí Míru 765 a tři jmenované kapely: Hlavní Jistič (`b000205H`), VPV (`b000227V`) a Načo Názov (`b000069N`) (https://www.darkzin.cz/archiv-probehlych-akci/night-punk/).
- Plakát obsahuje navíc text „Braig Punk – Ostrožská Nová Ves“. Vyhledání přesného názvu nepřineslo spolehlivou identifikaci; není jasné, zda jde o další kapelu, nebo jinou informaci na grafice. Žádný profil ani vazba nebyly vytvořeny odhadem. Úplnost lineupů proto zůstává neověřená a event bez `ok`.
- Opraveny chybné odkazy `S1`/`S2` v `field_verification` `/band_ids` na skutečné zdroje `S45`/`S46`; datum a jeho rozsah jsou nyní označeny jako ověřené.


### Revize eventu e000378E – Lesní PUnK 2009, Ranč u Pecy

- Doloženy dva konkrétní účinkující: Mletý Standard (archiv kapely uvádí 3. 7. 2009) a Mentálně narušená moucha (její koncertní archiv potvrzuje 4. 7. 2009 v Dřeveši, ranči u Pecy). Potvrzeno, že šlo o první dvoudenní ročník festivalu.
- Založen venue profil v000245R „Ranč u Pecy“ a propojen s eventem. Event pokrývá 3.–4. 7. 2009; úplný lineup pořadatelův archiv nezveřejňuje, proto zůstává bez ok.


### Revize eventu e000393H – Collosseum, Košice, 30. 4. 2006

- Znovu ověřen dobový report PUNKGEN: skutečně vystoupili Hasiaci prístroj, australské Ramonettes a S.P.S. Ramonettes již mají ověřený kanonický profil b000373R; odstraněna zastaralá poznámka, že profil chybí.
- Punkreas byli pouze v kalendářové pozvánce, ale podle reportu z Moldavy nedorazili. Nejsou proto v band_ids. Lineup tří skutečných účinkujících je kompletní; event označen ok.


## Navazující kontrola eventů e000244P a e000251K–e000259K

- `e000244P` – Punkáči deťom 2024: 23 různých kapelních ID, všech 23 profilů existuje. Darkzin i oficiální retrospektiva pořadatele uvádějí „a další“, proto úplnost lineupů není prokázána a event zůstává bez `ok`. Oficiální retrospektiva potvrzuje 29.–31. 8. 2024, Kemping Rybníky Opatovce; „Gulatax“ je přepis Gutalaxu (https://collaborate.darkzin.cz/archiv-probehlych-akci/punkaci-detom-2024/; https://punkaci2024.dvebe.sk/).
- `e000251K` – Napoleon, Zlaté Moravce (16. 7. 2005): potvrzeny Načo Názov a Stres; odstraněna druhá kopie téhož zdroje, název eventu a index doplněny o oba účinkující.
- `e000254P` – Punkrock Night, Stoun, Frýdek-Místek (1. 5. 2009): čtyři účinkující Načo Názov, MadFalls, NSOS a Criminal Collection potvrzuje městský zpravodaj; odstraněn duplicitní záznam téhož zdroje a opraveny zdrojové vazby pro `band_ids`.
- `e000255K` – XXX club, Púchov (26. 12. 2009): pět kapel Načo Názov, Ilegality, Odpad, Vysoké Napětí a Fight4life potvrzuje PUNKGEN; odstraněn duplicitní zdroj, název eventu a index sjednoceny na celý lineup.
- `e000256K` – RC Tartaros, Banská Bystrica (12. 2. 2005): potvrzeny Načo Názov, S.N.T.!, No a čo? a Minimálna trvanlivosť; odstraněn duplicitní zdroj a opraveny vazby zdrojů.
- `e000257K` – Béčko, Trebišov (15. 4. 2005): potvrzeny Načo Názov a S.N.T.; odstraněn duplicitní zdroj a opraveny vazby zdrojů.
- `e000258K` – Collosseum, Košice (2. 5. 2009): potvrzeny Rozpor a Načo Názov; odstraněn duplicitní zdroj a opraveny vazby zdrojů.
- `e000259K` – Kolotočovo, Liptovský Mikuláš (17. 2. 2007): potvrzeny Antipatia, Dies irae, Načo Názov, Ilúzia a Godnoise; odstraněn duplicitní zdroj a opraveny vazby zdrojů.

U eventů `e000251K` a `e000254P`–`e000259K` odpovídají současná ID všem jmenovaným účinkujícím v příslušném archivním programu. Názvy eventů a měsíční indexy byly sjednoceny; žádná nová kapela nebyla vytvořena bez potřeby.


### Revize eventu e000394E – Kultúrny dom Podlavice, 1. 5. 2006

- Založen venue profil v000246K „Kultúrny dom Podlavice“, adresa Jaseňová 1, Banská Bystrica; propojeno s eventem.
- Ramonettes již mají ověřený profil b000373R. Skutečně potvrzení účinkující jsou Ramonettes, Hasiaci prístroj a ŠHT podle koncertního archivu ŠHT a PUNKGEN.
- PUNKGEN uvádí také ONP, ale skutečné vystoupení ONP nebylo nezávisle potvrzeno; ponecháno pouze v poznámce, ne v band_ids. Event zůstává bez ok.


### Pokračování oprav eventů e000260K–e000265K

- `e000260K` – RC Tartaros, Banská Bystrica (31. 3. 2007): Operace Artaban, Načo Názov a Streetfight; odstraněn duplicitní záznam zdroje, název a index uvádějí kompletní lineup.
- `e000261K` – Mood bar, Smolenice (20. 4. 2007): Načo Názov, Street Spirit a Zdanie klame; odstraněn duplicitní záznam zdroje, název a index sjednoceny.
- `e000262K` – World Club, Zvolen (21. 3. 2008): Načo Názov, Minimálna trvanlivosť, Streetfight, Prípad pre Samantu a T.Z.B.; odstraněn duplicitní záznam zdroje, název a index sjednoceny.
- `e000263K` – Mír, Uherské Hradiště (19. 4. 2008): Houba, Vision Days, Načo Názov, Tryskáči a Bačkůrky z mechu; odstraněn duplicitní záznam zdroje, název a index sjednoceny.
- `e000264K` – XXX, Púchov (6. 12. 2008): Loikaemie, Thunderbirds, Načo Názov a D.N.S.J. crew; Munícia je v programu přeškrtnutá jako odpadlá, proto není evidována jako vystupující. Odstraněn duplicitní záznam zdroje, název a index sjednoceny.
- `e000265K` – Nové Mesto nad Váhom (1. 11. 2007): Konflikt a Načo Názov; konkrétní venue není v prameni pojmenováno, proto `venue_id` zůstává `null`. Odstraněn duplicitní záznam zdroje, název a index sjednoceny.

U všech šesti eventů odpovídají aktuální `band_ids` jmenovaným účinkujícím v archivu PUNKGEN. Druhé zdrojové záznamy byly odstraněny, protože odkazovaly na stejnou URL téhož ročníkového archivu.


### Revize eventu e000395E – Underground Fest 2006, Martin

- Všech 16 jmenovaných kapel z archivu PUNKGEN je propojeno s existujícími profily; rozdíl proti kratšímu výpisu Last.fm je zaznamenán, ale primární koncertní archiv PUNKGEN uvádí 16 jmen.
- Elefant klub v Martine byl dobově označován také jako Elefant Music Arena (potvrzuje Drom.sk a dobové profily kapel). Založen venue v000247E, přesná adresa zůstává neznámá; event propojen s venue a označen ok.


### Pokračování oprav eventů e000266K–e000279K

- `e000266K` – Collosseum, Košice (2. 11. 2007): Konflikt, Načo Názov a Grobiani; odstraněna duplicitní kopie zdroje, název a index sjednoceny.
- `e000267K` – Holíčstvo, Svidník (3. 11. 2007): Konflikt a Načo Názov; odstraněna duplicitní kopie zdroje, název a index sjednoceny.
- `e000268K` – Rockové mrazenie, VŠH Púchov (30. 11. 2007): šest kapel Arakain, Arzén, Konflikt, Načo Názov, Face of Agony a Nazareth potvrzuje dobová pozvánka i zpráva SITA; oficiální archiv Konfliktu potvrzuje datum a sportovní halu. Lineup i venue jsou doloženy.
- `e000269K` – Honey Bunny, Žilina (1. 12. 2007): Načo Názov, Deformácia a Problém; odstraněna duplicitní kopie zdroje, název a index sjednoceny.
- `e000270K` – XXX club, Púchov (22. 12. 2007): Načo Názov, Ilegality, Odpad a Recidiva; potvrzeno, že Recidiva je čtvrtý účinkující, její profil je založen; odstraněna duplicitní kopie zdroje, název a index sjednoceny.
- `e000271K` – Noc punku vol. 2, Piano Club, Trenčín (23. 3. 2007): městský program jmenuje Konflikt, Grobiani, Načo Názov a Fatal Error, ale pokračuje výpustkou. Identita Fatal Error zůstává nejednoznačná mezi podobně pojmenovanými kapelami; event správně zůstává bez `ok` a bez dalšího domýšlení.
- `e000272K` – Bunker, Prešov (24. 3. 2007): Broken Breed, Načo Názov a Deformácia. Saprophyte je v poznámce pouze jako kapela křtící CD, nikoli doložený účinkující; do `band_ids` nebyl přidán. Odstraněna duplicitní kopie zdroje, název a index sjednoceny.
- `e000273K` – Piano Club, Trenčín (28. 9. 2007): Načo Názov, Zóna A, Problém 5 a No Puls; odstraněna duplicitní kopie zdroje, název a index sjednoceny.
- `e000274K` – Distort and Raw, Bar Laguna, Vranov-Lomnica (29. 9. 2007): správný lineup Mad Pigs, Risposta a Hippie Killer potvrzují archiv i dobový plakát; starší chybné přiřazení kapel z jiné akce bylo opraveno již v eventu. Index odpovídá eventu.
- `e000275K` – Lúč, Trenčín (4. 10. 2008): Načo Názov, Náhodný wískit, Street Spirit, Peter Nať a Anonym kids. Náhodný výskyt v PUNKGEN je přepis kanonického názvu Náhodný wískit podle profilu Punk.cz; odstraněna duplicitní kopie zdroje a sjednocen název i index.
- `e000276K` – RC Naozzay, Nitra (11. 8. 2006): Načo Názov, S.N.T.! a NPK; odstraněna duplicitní kopie zdroje, název a index sjednoceny.
- `e000277K` – U Aničky, Hurbanovo (9. 12. 2006): Načo Názov, Sitňan a Karneval; odstraněna duplicitní kopie zdroje, název a index sjednoceny.
- `e000278K` – Smerr, Žilina (18. 4. 2009): Rozpor, Proti srsti a Načo Názov; odstraněna duplicitní kopie zdroje, název a index sjednoceny.
- `e000279K` – Hasičáreň, Stará Turá (30. 5. 2009): Načo Názov, Rozpor, Stavebný materiál, Poďme do práce a Zotrwačnosť; odstraněna duplicitní kopie zdroje, název a index sjednoceny.

U eventů `e000266K`–`e000270K`, `e000272K`–`e000273K` a `e000275K`–`e000279K` byly potvrzeny všechny jmenované kapely a odstraněny duplicitní záznamy téhož ročníkového archivu. `e000271K` zůstává otevřený kvůli neúplnému programu a nevyřešené identitě Fatal Error.


### Pokračování oprav eventů e000280K–e000288K

- `e000280K` – Queens pub, Púchov (10. 10. 2009): Načo Názov a Slobodná Európa; odstraněn duplicitní záznam stejného ročníkového archivu, opraven název a index.
- `e000281K` – Depo klub, Turzovka (31. 10. 2009): Suffering Mind, Lycantrophy, Idiots Parade a Načo Názov; odstraněn duplicitní zdroj, opraven název a index.
- `e000282K` – Klub 69, Martin (21. 11. 2009): Načo Názov, The Crooked Beats a Degradace; další dvě položky v dobovém seznamu jsou přeškrtnuté a nejsou vedeny jako odehrané. Odstraněn duplicitní zdroj, opraven název a index.
- `e000283K` – Kocka Rock café, Martin (1. 11. 2008): Degradace, Načo Názov, Street Spirit a Jelly Babies; potvrzeno archivem i reportem, název a index doplněny o celý lineup.
- `e000284K` – Klub Beseda, Hodonín (1. 3. 2008): Načo Názov, Zdanie Klame, DPH, Bessare Ungas a Anonym kids; odstraněna duplicitní kopie stejného zdroje, název a index sjednoceny.
- `e000285K` – Tančírna, Ostrava (13. 6. 2008): NVÚ, Čertůf punk, Družba, Načo Názov, The Neunikneš, Backflipping Dog a ČSTV; odstraněna duplicitní kopie stejného zdroje, název a index sjednoceny.
- `e000286K` – Punkáči deťom, Belan pub, Brezová pod Bradlom (1.–2. 8. 2008): PUNKGEN uvádí přesně 17 jmenovaných kapel bez výpustky. Ověření lineupů zpřesněno a duplicitní kopie zdroje odstraněna. Archiv neurčuje přesný den vystoupení Načo Názov.
- `e000287K` – Sitňan Fest vol. 2, Trnavá hora (9. 8. 2008): 15 kapel z PUNKGENu zahrnuje Houba, Punk Floid, Sakumprásk, Načo Názov, Hospital Bukra, Editor, Tri Groše, Punkreas, Sitňan, ŠHT, PPS, Grobiani, Agáta, Definičný Obor a Skapela. Přidán samostatný skutečný zdroj Bandzone Agáty (`https://bandzone.cz/agata?at=info`), který potvrzuje její účast a část sestavy; odstraněn chybně duplicitní zdrojový záznam s URL PUNKGENu. Venue zůstává neidentifikováno.
- `e000288K` – Queens pub, Púchov (4. 6. 2011): Extip a Načo Názov; datum, venue a oba účinkující potvrzuje PUNKGEN. Stávající záznam odpovídá zdroji, bez nutnosti změny lineupů.


### Založení tour t000005U – Uhaste smäd tour 2005

- Biografie Sitňanu potvrzuje sérii společných koncertů s Hasiacím prístrojom pod názvem Uhaste smäd tour 2005; vlastní biografie Verejné Bezpečnosti potvrzuje její účast na této tour.
- Založen profil kapely Verejná Bezpečnosť (`b000817V`) a tour `t000005U`. Do tour je zatím propojeno 13 doložených zastávek v roce 2005: e000412Z, e000402H, e000403E, e000396H, e000404N, e000405A, e000406Z, e000407S, e000408N, e000409L, e000410P, e000411R a e000397E. Hasiaci prístroj a Sitňan jsou hlavní společné kapely; Verejná Bezpečnosť je doloženým účastníkem tour, nikoli automaticky účinkujícím na každé zastávce.
- Rozsah zastávek zůstává otevřený, protože prameny popisují sérii koncertů a nemusí zachycovat všechny termíny. Všechny uvedené eventy dostanou povinné `tour_id`; neúplnost lineupu jednotlivých akcí zůstává samostatně označena.

- Propojeno `tour_id: t000005U` se všemi 13 známými zastávkami Uhaste smäd tour 2005 (e000412Z, e000402H, e000403E, e000396H, e000404N, e000405A, e000406Z, e000407S, e000408N, e000409L, e000410P, e000411R, e000397E). U e000397E doplněno venue v000246K a kompletní lineup šesti kapel; event označen ok.


### Revize eventu e000402H – Babylon Club, Bratislava, 4. 3. 2005

- Ověřen kompletní lineup pěti kapel podle PUNKGEN: S.P.S., Sitňan, Hasiaci prístroj, Imunita a Good Reason. Event je součástí Uhaste smäd tour 2005 (t000005U).
- Babylon identifikován jako historický klub v bývalém kině YMCA na Karpatské 2. Založen venue profil v000248B, propojen s eventem; koncertní záznam označen ok.


### Kontrola a opravy eventů e000300N–e000309E

- `e000300N` – Oko, Havlíčkův Brod (25. 4. 2015): plakát PUNKGENu potvrzuje osm kapel: Total Chaos, Načo Názov, Začiatok Konca, N.V.Ú., Do Řady!, Čertůf Punk, Just Wär a Angry Brigade. Data odpovídají osmi kanonickým ID.
- `e000301N` – Sloboda Fest, Urban Spot, Banská Bystrica (28. 5. 2016): plakát potvrzuje deset kapel: Načo Názov, Dimenzia X, Leniwiec, Skampararas, Just War, The Rockefellas, True Reason, Pivnica, Hasiaci Prístroj a Paskuda. Název eventu opraven z neurčitého „a další“ na celý lineup; duplicitní date claim pro stejné datum sloučen do jednoho záznamu.
- `e000303E` – Detonator 7, Sokolík, Frýdek-Místek (30. 6.–1. 7. 2006): oficiální plakát obsahuje přesně 25 kapel rozdělených po dnech: pátek 10 kapel (Vysoké Napětí, Proti Směru, Degradace, Operace Artaban, All Ska Pone's, E!E, Zóna A, N.V.Ú., Do Řady!, Marxova tchýně), sobota 15 kapel (Public Scandal, Werglův Pjos, Gauneři, Pilsner Oiquell, Začiatok Konca, Rozpor, Gentlemen's Club, Ska'N'Daal, Red Insect, Spínací špendlík, Hoten Toten, Aqva Silentia, Hasiaci Prístroj, Konflikt, Bulbulators). Opraveny zastaralé poznámky, date claims a zdrojové vazby na jediný kanonický zdroj S2. Zjištěna kolize ID: `b000775B` bylo současně použito pro Bulbulators i Bikkinyshop. Zachováno `b000775B` pro Bulbulators; Bikkinyshop přesunut na nové unikátní ID `b000912B`, opraveny indexy CZ/XX, odstraněny dvě duplicitní soubory Bikkinyshop. Zeměžluč nebyla na plakátu a není v lineupu.
- `e000304E` – Melodka, Brno (10. 4. 2010): tour `t000004A` správně propojena; čtyři účinkující Aqva Silentia, Zeměžluč, Vysoké Napětí a Bumbala jsou doloženi oznámením a koncertním archivem Vysokého Napětí.
- `e000305E` – Sokolík, Frýdek-Místek (24. 4. 2010): šest účinkujících Aqva Silentia, Neznalost Neomlouvá, Spínací špendlík, Vision Days, Vysoké Napětí a Criminal Mind. Ověřeny profily Neznalost Neomlouvá (`b000711N`) a Criminal Mind (`b000712C`); odstraněn zastaralý text, že nemají bezpečná ID, a duplicitní záznam téhož zdroje. Tour `t000004A` ponechána.
- `e000306E` – Klub 007, Praha (17. 9. 2010): Aqva Silentia, Spínací špendlík a Družba; opraven chybný odkaz na neexistující zdroj `S2` u `tour_id` na platný `S1`. Tour `t000004A` ponechána.
- `e000307E` – Stodola, Kladno (18. 9. 2010): Aqva Silentia, Spínací špendlík, Soukromey pozemek a Punkus Humbertos. Profil `b000713P` potvrzuje totožnost a původ kapely; odstraněna zastaralá poznámka o chybějícím ID a duplicitní zdroj se stejnou URL. Tour `t000004A` ponechána.
- `e000308E` – Chlív, Ostrava (13. 11. 2010): sedm účinkujících Aqva Silentia, Hasiaci Prístroj, Zeměžluč, Volant, Mad Pigs, Degradace a Vysoké Napětí; stávající lineup odpovídá oznámení.
- `e000309E` – Barrák, Ostrava (25. 9. 2020): Malomocnost prázdnoty, N.V.Ú. a Aqva Silentia; odstraněna duplicitní kopie stejného oficiálního programu a zdrojové vazby lineupu sjednoceny na S1.


### Revize eventu e000403E – Topvar Pub, Moravany nad Váhom, 5. 3. 2005

- Doplněna třetí kapela MF (`b000818M`), identifikovaná jako punkrocková skupina z Nového Mesta nad Váhom působící od roku 2002.
- Topvar Club z PUNKGEN sjednocen s Topvar Pub uváděným v archivech Zóny A a Pala Chodelky. Založen venue profil v000249T bez domýšlení nedoložené adresy.
- Kompletní lineup Hasiaci prístroj, Sitňan a MF; event je zastávkou Uhaste smäd tour 2005 (t000005U), venue i lineup ověřeny, označeno ok.


### Oprava kolizí ID profilů kapel

- Zjištěna kolize `b000793H`: nový profil Hana Kopřivová kolidoval s dřívějším profilem Havárie. Hana Kopřivová přečíslována na `b000913H`; opraveny reference v eventech e000342E a e000369E a český index H. Původní `b000793H` zůstává vyhrazeno Havárii.
- Zjištěna kolize `b000817V`: nový profil Verejná Bezpečnosť kolidoval s dřívějším profilem Výpadok Prúdu. Verejná Bezpečnosť přečíslována na `b000914V`; opraven tour t000005U a slovenský index V. Původní `b000817V` zůstává vyhrazeno Výpadku Prúdu.
- Čítač kapel opraven na 914 podle nejvyššího přiděleného ID.


### Revize eventu e000322E – Hangár, Opava (7. 12. 2002)

- Oficiální koncertní archiv Totálního nasazení uvádí přesné datum, Hangár v Opavě a dvě jmenované kapely: Aqva Silentia (`b000070A`) a Šanov I (`b000008S`). Je to jediný nalezený konkrétní pramen k této akci; samostatné profily ČT/Punk.cz a Bandzone/Punk.cz potvrzují identitu obou kapel, nikoli jejich účast na tomto konkrétním koncertě.
- Identitu a existenci klubu Hangár v Opavě nezávisle potvrzuje retrospektivní článek A2 „Bezruč by se divil“; uvádí jeho polohu poblíž nádraží Opava-východ. Přesná adresa zůstává nedoložená.
- Do eventu a profilu venue byl doplněn nezávislý historický zdroj A2. Ověření `/venue_id` je nyní podloženo dvěma zdroji. `/band_ids` zůstává `verified: false`, protože nebyl nalezen druhý nezávislý pramen ke konkrétnímu line-upu a jeho úplnosti. Event proto **není označen jako ok**. Žádné další kapely nebyly domýšleny.
- Zdroje: https://totaci.cz/koncerty ; https://advojka.cz/a2-article/2006-14-bezruc-by-se-divil/ ; https://www.ceskatelevize.cz/specialy/bigbit/ceskoslovensko/kapely/2616-sanov-1/ ; https://www.punk.cz/index.asp?menu=602&record=5104 ; https://www.punk.cz/index.asp?menu=602&pgf0=0&record=5532&tot0=76 .


### Oprava dalších kolizí ID kapel

- Sloučeny dva profily Nomura `b000776N` do jediného českého profilu `data/band/CZ/N/b000776N_nomura.json`; odstraněna duplicitní kopie v `XX` a její indexový záznam. ID zůstává stejné a je používáno v eventech.
- Kolize `b000420T` mezi britským sólovým interpretem TV Smith a slovenskou kapelou The Bullboxers vyřešena: TV Smith ponechává `b000420T`, The Bullboxers přečíslováni na `b000915B`. Opraveny eventy e000232P a e000559D i index SK_T.
- Čítač kapel nastaven na 915; kontrola přesného ID ukázala, že po opravách už nezůstávají další duplicitní plné band ID.


### Revize eventu e000323E – Vagon, Praha (13. 12. 2002)

- Oficiální koncertní archiv Totálního nasazení uvádí přesné datum, Vagon v Praze a dvě jmenované kapely: Aqva Silentia (`b000070A`) a Zeměžluč (`b000111Z`). Je to jediný nalezený konkrétní pramen k line-upu této akce; profily obou kapel potvrzují jejich identitu, nikoli účast na tomto konkrétním koncertě.
- Identitu a existenci klubu Vagon nezávisle potvrzuje článek MF DNES/iDNES z 12. 12. 2000: klub se nacházel ve sklepě Paláce Metro na Národní třídě a pořádal pravidelné živé koncerty. Přesné číslo domu nebylo ověřeno.
- Do eventu a profilu venue byl doplněn nezávislý historický zdroj iDNES. Ověření `/venue_id` je nyní podloženo dvěma zdroji. `/band_ids` zůstává `verified: false`, protože nebyl nalezen druhý nezávislý pramen ke konkrétnímu line-upu a jeho úplnosti. Event proto **není označen jako ok**.
- Zdroje: https://totaci.cz/koncerty ; https://www.idnes.cz/zpravy/domaci/klub-vagon-na-narodni-tride-patri-rocku-i-kuzelkam.A001212_124901_praha_kultura_lin ; https://www.zemezluc.cz/koncerty.php ; https://www.punk.cz/index.asp?menu=602&record=5104 .


### Revize eventu e000405A – Atlantis, Breznička, 1. 4. 2005

- PUNKGEN potvrzuje čtyři účinkující: Hasiaci prístroj, Sitňan, Pexeso a Paralýza. Doplněny profily Pexeso (`b000916P`) a Paralýza (`b000917P`) jako minimální identity bez domýšlené biografie.
- Založen venue profil v000250A „Atlantis – Breznička“; přesná adresa zůstává nedoložená. Event je zastávkou Uhaste smäd tour 2005 (t000005U), lineup je úplný podle PUNKGEN a event označen ok.


### Revize eventu e000324E – Kravál fest No. 3, hřiště Kunčice (8. 8. 2003)

- Oficiální archiv Totálního nasazení potvrzuje datum 8. 8. 2003, hřiště Kunčice a festival Kravál fest No. 3; původní lineup v databázi byl neúplný.
- Dobový report Němé barikády z třetího Kunčického Kraválu uvádí 11 skutečně vystupujících kapel: Nakopnu Tě Bruce Lí, Promítací Kabina, Hibakusha, Abruptly Dissection, Němá Barikáda, Kohout plaší smrt, Tass, Totální nasazení, The Klemone's, P.V.A. a Aqva Silentia. Výslovně uvádí, že Cerebral Turbulency nedorazili a Abruptly Dissection je nahradili.
- Do `band_ids` byly doplněny bezpečně identifikované existující profily Totálního nasazení (`b000080T`), Aqva Silentia (`b000070A`), Tass (`b000587T`) a Kohout plaší smrt (`b000411K`). Zbývajících sedm kapel vyžaduje samostatnou identifikaci a kontrolu duplicitních profilů; jejich názvy a stav jsou zapsány v eventu. Event proto zůstává bez `ok`.
- Venue je potvrzeno archivem Totálního nasazení a dobovým reportem. Přesná adresa hřiště nebyla doložena.
- Zdroje: https://totaci.cz/koncerty ; https://nemabarikada.czechcore.cz/archiv3.html ; https://nemabarikada.czechcore.cz/rozimpregnate.html ; https://www.czechcore.cz/Abruptly-Dissection-Liquid-Pus-Inkogruence-BY-XsinnerX-P1077450.html ; https://www.czechcore.cz/Hibakusha-P1077601.html .


### Revize eventu e000406Z – Guru Club, Žilina, 2. 4. 2005

- PUNKGEN potvrzuje společný koncert Hasiaci prístroj a Sitňan; jde o zastávku Uhaste smäd tour 2005 (t000005U).
- Guru Club potvrzen dobovými reporty Drom a FOBIAZINE jako žilinský koncertní prostor v podzemním krytu. Založen venue profil v000251G; přesná adresa zůstává neznámá. Lineup dvou kapel je úplný, event označen ok.


### Revize eventu e000325E – Punk Picnic 10, Národní dům, Frýdek-Místek (18. 3. 2006)

- Dobový Frýdecko-místecký zpravodaj (únor 2006, program Národního domu) výslovně uvádí sobotu 18. března ve 20:00, Národní dům, název **PUNK PICNIC 10** a čtyři účinkující: Znouzectnost, Totální nasazení, Aqva Silentia a O.A.M.V.Z. Tím je potvrzen kompletní zveřejněný program; oficiální archiv Totálního nasazení samostatně potvrzuje Znouzectnost a Aqva Silentia.
- Název eventu a měsíční index byly opraveny na Punk Picnic 10. Do `band_ids` bylo doplněno Totální nasazení (`b000080T`); O.A.M.V.Z. je potvrzeným účinkujícím, ale jeho kanonická identita a profil zatím nebyly bezpečně ověřeny, proto zůstává bez ID a event bez `ok`.
- Venue Národní dům je doloženo dobovým programem a oficiálním profilem KulturaFM/VisitFM, který uvádí adresu Palackého 134. Doplněna adresa a zdroje do profilu venue.
- Zdroje: https://www.frydekmistek.cz/wp-content/uploads/2022/05/2-2-2006.pdf#page=10 ; https://totaci.cz/koncerty ; https://www.visitfm.cz/cz/subjekt/narodni-dum-617 ; https://www.kulturafm.cz/kontakty/kulturafm/historie .


### Revize eventu e000326E – Simona fest, hospoda Na Pasekách (20. 10. 2006)

- Oficiální koncertní archiv Totálního nasazení uvádí 20. 10. 2006, hospodu Na Pasekách ve Frýdlantu nad Ostravicí a čtyři účinkující: Aqva Silentia, Proti směru, Degradace a Public Scandall. Všechna čtyři jména odpovídají existujícím kanonickým profilům v katalogu.
- V této rešerši nebyl nalezen nezávislý dobový program ani druhý koncertní archiv potvrzující konkrétní akci. Účast i úplnost line-upu proto zatím stojí na jediném prameni. Identita venue a její přesná adresa rovněž nejsou nezávisle doloženy.
- V eventu bylo opraveno nadhodnocené `verified: true` u `/band_ids` a `/venue_id`; obě pole jsou nyní otevřená. Záznam nesmí být označen `ok`.
- Zdroj: https://totaci.cz/koncerty .


### Revize eventu e000327E – U Pacienta, Babice u Havlíčkova Brodu (20. 4. 2002)

- Cecek Records uvádí dobový plakát pro 20. 4. 2002 v U Pacienta v Babicích u Havlíčkova Brodu a kompletní program devíti kapel: Ilegality (SK), Aggressive Tyrants, Vision Days, Nuit, Aqva Silentia, Svině!, Primitiv Plebs, K.Z.O. a S.P.D. Stávající `band_ids` obsahují devět odpovídajících kanonických profilů; `b000780S` je profil Svině!.
- Archiv Houby nezávisle potvrzuje, že U Pacienta v Babicích bylo opakovaně využívané koncertní místo (mj. punkfest 17. 8. 2002); tento pramen však nepotvrzuje line-up 20. 4. 2002. Založen venue profil `v000252U`, doplněn měsíční index a čítač.
- `/venue_id` je ověřeno dvěma zdroji. `/band_ids` zůstává otevřené, protože konkrétní line-up 20. 4. 2002 je doložen jediným programem Cecek Records. Event proto není `ok`.
- Zdroje: https://cecek.com/main.php3?id=2 ; https://archiv.houba.info/koncerty.php?odehrane=ano .


### Revize eventu e000328E – Fest povodeň, RC Mlejn, Praha (30. 8. 2002)

- Archiv MHD uvádí 30. 8. 2002, Praha, RC Mlejn a šest kapel: Aqua Silentia, 2v1, Mimo Prowoz, Dukla Vozovna, The Fialky a Fousatey Hat. Varianta „Aqua Silentia“ je ponechána jako zdrojová podoba názvu Aqva Silentia.
- Nezávislý oficiální archiv The Fialky potvrzuje tentýž den akci **Fest povodeň** v Praze/Mlejně a účast The Fialky. Název eventu byl proto opraven na Fest povodeň; úplnost ostatních pěti jmen zůstává doložena pouze archivem MHD.
- Městské zdroje Praha 13 potvrzují historii Mlejna od roku 1988 a adresu Kovářova 1615/4. Založen venue profil `v000253M` pro historické RC Mlejn, doplněn index a čítač.
- `/venue_id` je ověřeno; `/band_ids` zůstává otevřené, protože kompletní šestice je uvedena jen v archivu MHD. Event proto není `ok`.
- Zdroje: https://www.mhd.nu/kdy-a-kde.html ; https://thefialky.cz/koncerty-2000-2015/ ; https://www.ipraha13.cz/pripominame-si-15-let-od-velke-rekonstrukce-mlejna ; https://www.ipraha13.cz/firma/kulturni-dum-mlejn .


### Revize eventů e000407S a e000408N – Metro Club Šaľa a Stará Pekáreň Nitra

- V obou akcích doplněni účinkující Pandana (`b000918P`) a Punkhart (`b000919P`), které PUNKGEN uvádí vedle Hasiaciho prístroje a Sitňanu. Založeny minimální profily bez domýšlené biografie.
- e000407S propojen s Metro Clubem v Šali (`v000252M`). Starší a novější adresáře se rozcházejí v přesné adrese, proto zůstává adresa venue nevyplněna. Lineup čtyř kapel je úplný a event označen ok.
- e000408N má nyní kompletní čtyřčlenný lineup; venue Stará Pekáreň v Nitře bude ověřeno samostatně. Obě akce jsou zastávkami Uhaste smäd tour 2005.


### Revize eventu e000329E – RC Roxor, Havlíčkův Brod (28. 9. 2002)

- Cecek Records uvádí 28. 9. 2002 v Havlíčkově Brodě v Roxoru pět kapel: Prawda (PL), Innoxia Corpora, Status Praesents, Aqva Silentia a D.A.D. Všech pět jmen má propojené existující profily; žádný nový profil nebyl vytvořen.
- Místní hudební historie HBHistory potvrzuje Roxor jako koncertní klub v Havlíčkově Brodě. Katalog Music Club Roxor uvádí adresu Masarykova 1283 a vznik provozovatele v roce 1998, ale přesné historické umístění v roce 2002 zůstává bez dobového potvrzení.
- Založen venue profil `v000254R`, doplněn index a čítač. `/venue_id` je ověřeno na úrovni klubu a města; `/address` zůstává otevřené. `/band_ids` zůstává otevřené, protože konkrétní lineup je doložen jediným eventovým zdrojem Cecek Records. Event není `ok`.
- Zdroje: https://cecek.com/main.php3?id=2 ; https://www.hbhistory.cz/fousatej-hat-havlickuv-brod-historie-kapely/ ; https://www.netkatalog.cz/firma/749618-music-club-roxor/ .


### Revize eventu e000408N – Stará Pekáreň, Nitra, 9. 4. 2005

- PUNKGEN potvrzuje kompletní čtveřici Hasiaci prístroj, Sitňan, Pandana a Punkhart; poslední dvě kapely mají nově založené minimální profily b000918P a b000919P.
- Stará Pekáreň identifikována na adrese Rázusova 2, Nitra, podle městského měsíčníku a dalších dobových koncertních archivů. Založen venue profil v000253S.
- Event je zastávkou Uhaste smäd tour 2005 (t000005U), lineup i venue ověřeny a označeno ok.


### Revize eventu e000409L – Dom kultúry Liptovský Mikuláš, 15. 4. 2005

- Ověřen kompletní lineup Hasiaci prístroj, Sitňan a ŠHT podle PUNKGEN a oficiálního archivu ŠHT. Event je zastávkou Uhaste smäd tour 2005 (t000005U).
- Založen venue profil v000254D „Dom kultúry Liptovský Mikuláš“, adresa Hollého 4 podle oficiálního webu a města. Event označen ok.


## Rekurzivní rozšíření sítě N.V.Ú. – 13. 12. 2026

Výchozí kapela: N.V.Ú. (b000134N, CZ). Rozšíření vychází z jejích dohledaných koncertů a pokračuje přes účinkující na těchto akcích. Jde o průběžný audit, nikoli tvrzení, že už byla uzavřena celá rekurzivní síť.

### Zkontrolované větve a opravené event vazby
- Přímé eventy N.V.Ú. z let 1993–2024: zkontrolovány záznamy v ČR i na Slovensku; lineupy použity jako vstupní hrany do dalších větví.
- e000220F Fest Pod Parou 2009: doplněny/obohaceny profily zahraničních i českých účinkujících. Neidentifikované „SAS“ bylo odebráno z band_ids a ponecháno jako otevřená identita v poznámce; bez důkazu nebylo sloučeno s českou kapelou S.A.S. z Nýřan.
- e000345E Underground Fest V (20.–21. 6. 2008, Martin): doplněny profily Ska2tonics, The Riot, V.A.P., Heebie Jeebies, Seven Crowns, Pandemia Sistema, Demarche, Vec Verejná, KSS, Škandál, Forent, Výpadok Prúdu, How?No!Cuc a Nebezpečie Pádu. „FAST FOOD“ bylo bezpečně propojeno na existující kanonický profil Fast Food Orchestra (b001112F), nikoli vytvořeno jako duplicitní entita.
- e000418B Podlavice 2008: doplněno S.R.O. (b001122S). „PPS“ zůstává identitně nevyřešeno; bez doložené identity nemá band ID.
- e000395E Underground Fest 2006, Martin: doplněna Kali-Yuga (b000383K) a normalizovány country kódy u existujících profilů.
- e000331E Punkový Rej č. 3 (11. 12. 2004): propojeno 14 dohledaných kapelních profilů; lineup ověřen dobovým oznámením a retrospektivním archivem Punk Floid.
- e000585D Brněnecfest XIV 2013: doplněny a rozšířeny profily Inseminační stanice, VHS, Driák a Achtung; lineup obsahuje 19 kapel.
- e000233X XII. Punk Fest 2018: rozšířeny profily High Society, Purgen a další propojené kapely; doplněny související profily RV-4 a další.
- e000235P Punkáči deťom 2022: doplněny profily The Bones, Booze & Glory, Mad Sin, The Boys, The Hellfreaks, Stará Puška, Tragedis, Uhol Dopadu a Bez Šance; rozšířeny profily V.V.Ú., Empty Hall of Fame, Fyasco, Parketový lev a P.U.M. „Oi Oi Piratoi“ a „Tribute to Freedom“ zůstávají neidentifikované; jejich chybné placeholder profily a neověřené vazby byly odstraněny, jména zůstala v poznámce eventu.
- e000428P Punkáči deťom 2012: doplněna chybějící vazba na Zhoda Náhod (b000289Z).

### Nové a rozšířené profily
- Nové profily byly ukládány pouze do data/band/{ISO2}/{písmeno}/{id}_{slug}.json; odpovídající rejstříky data/index/indexb_{ISO2}_{písmeno}.json byly aktualizovány.
- Založené profily v této dávce mimo jiné: Ilegality, S.R.O., Kali-Yuga, Existence Nové Doby, Jo!SKA, Lost Generation, SS-Kaliert, The Bones, Booze & Glory, Mad Sin, The Boys, The Hellfreaks, Stará Puška, Tragedis, Bez Šance, Ska2tonics, The Riot, V.A.P., Heebie Jeebies, Seven Crowns, Pandemia Sistema, Demarche, Vec Verejná, KSS, Škandál, Forent, Výpadok Prúdu, How?No!Cuc, Nebezpečie Pádu a Uhol Dopadu.
- Rozšířené profily mimo jiné: Prawda, Leniwiec, Benjaming Band, Konec konců, Paragraf 219, Punkreas, Speichelbroiss, Vyčůrat a spát, Werglův Pjos, Oranžovej vykřičník, Gauneři, Crushing Caspars, Falešný Obvinění, Inseminační stanice, VHS, Driák, Purgen, High Society, Just Wär, Promile, Queens of Everything, Zeměžluč, Vision Days, P.U.M., Fast Food Orchestra, The Rabble, Skarface a The Damned.
- U každého nového či aktualizovaného profilu byly doplněny zdroje a field_verification; kde údaj není doložen, zůstává null/prázdný nebo je výslovně označen jako neověřený. Názvy s nevyřešenou identitou nebyly násilně slučovány s podobně pojmenovanými kapelami.
- V této dávce nebyl vytvořen žádný soubor v data/band/XX/.

### Otevřené identity a další postup
- „SAS“ na Festu Pod Parou 2009 – nelze bezpečně ztotožnit s existujícím S.A.S. z Nýřan.
- „PPS“ na koncertě v KD Podlavice 2008 – chybí nezávislá identifikace kapely.
- „Oi Oi Piratoi“ a „Tribute to Freedom“ na Punkáči deťom 2022 – chybí nezávislá identifikace, země a profil.
- Pokračovat v rekurzivním procházení koncertních historií účinkujících, přednostně kapel, u nichž katalog obsahuje více koncertů nebo archivní seznamy dalších společných akcí. U každé další akce kontrolovat úplnost line-upu, existenci profilů, správnou zemi a vazby v band_ids; neověřené identity ponechávat otevřené místo domýšlení.


## Navazující dávka – koncertní síť N.V.Ú. a festivaly NB Foot Fest – 13. 12. 2026

### Mosh & Pogo Tour 2024
Zkontrolováno všech 19 zastávek uvedených v `data/index/indext_2024.json`. V eventech je evidováno N.V.Ú. (`b000134N`) a Streetmachine (`b001242S`); na zastávce v Kutné Hoře (`e000658M`) je navíc Rumble Ansamble (`b001247R`). Záznamy:
- `e000663P` Rock Café Praha (9. 2.)
- `e000658M` Česká 1 Kutná Hora (17. 2.) – navíc Rumble Ansamble
- `e000664K` Black Road Café Kladno (23. 2.)
- `e000665Z` GoGo klub Znojmo (24. 2.)
- `e000659N` Rock Hill Ostrava (1. 3.) – navíc Primary Resistance (`b001248P`) a IQ:60 (`b001249I`)
- `e000666K` MusicBar Drago Kopřivnice (2. 3.) – navíc IQ:60 (`b001249I`)
- `e000667L` Baronka Litoměřice (8. 3.)
- `e000668P` Boss Bar Poděbrady (15. 3.)
- `e000669H` Beaver Club Hradec Králové (16. 3.)
- `e000660N` Alternativní klub Tyjátr Svitavy (22. 3.) – navíc Upside Down!cz (`b001043U`)
- `e000670U` Klub Kladívko Ústí nad Labem (30. 3.)
- `e000671H` Klub OKO Havlíčkův Brod (5. 4.) – Tass (`b000587T`), Salazar (`b001250S`) a Carrera Kai (`b001251C`)
- `e000661N` Divadlo pod Lampou Plzeň (26. 4.)
- `e000672O` 15 minut music club Olomouc (4. 5.)
- `e000662N` R Klub Chrudim (10. 5.)
- `e000673P` Divadelní klub Polička (17. 5.)
- `e000674U` Dobré Místo Újezdec (31. 5.)
- `e000676U` Klub Mír Uherské Hradiště (27. 9.)
- `e000677B` Melodka Brno (28. 9.)

### Další koncerty a festivaly
- `e000688N` – N.V.Ú. (`b000134N`), Streetmachine (`b001242S`) a Záviš (`b000571Z`), Alternativní klub Tyjátr Svitavy, 31. 3. 2023; ověřeno městským kulturním programem a archivem klubu.
- `e000687N` – NB Foot Fest 2023, 19. 8. 2023, osm účinkujících: Bermudskej kvádr (`b000540B`), Biblbroxx (`b001041B`), Colectiv (`b001264C`), Deloraine (`b001265D`), Foggy Dude (`b001266F`), Hannibal Lecter (`b001211H`), Povodí Ohře (`b001267P`) a XIII. století (`b001268X`). Colectiv je v line-upu Festivaly.eu, ale chybí v dobové pozvánce CS MUSIC; účast proto zůstává doložena jediným zdrojem.
- `e000680N` – NB Foot Fest 2024, 24. 8. 2024, osm účinkujících: SPS (`b000021S`), Pirates of the Pubs (`b000546P`), Vítkovo kvarteto (`b001260V`), Hakmak (`b001261H`), Moravian Bastards (`b001219M`), Streetmachine (`b001242S`), Sukulent Sound (`b001262S`) a Votchi (`b001263V`).
- `e000650N` – NB Foot Fest 2025: doplněn šestý účinkující Jiří Schelinger Tribute Mladen Djelmo (`b001239J`); jeho samostatný profil byl vytvořen a zařazen do indexu.
- Punkplugged Acoustic Fest 2025: `e000651P` ponechán jako kanonický záznam s kompletním 19členným line-upem. Z `e000679P` byl přenesen zdroj Needtohear a záznam byl odstraněn jako duplicita; odstraněna také jeho položka z měsíčního indexu. Všech 19 profilů účinkujících je v eventu propojeno.

Nově vytvořené profily v této dávce: `b001239J`, `b001260V`, `b001261H`, `b001262S`, `b001263V`, `b001264C`, `b001265D`, `b001266F`, `b001267P`, `b001268X`. Všechny byly doplněny do příslušných band indexů. U každého nového eventu jsou uvedeny vazby na existující či nově vytvořené profily účinkujících.


## Pokračování – N.V.Ú. 2025–2026 a úplnost lineupů (13. 12. 2026)

### Kontrola čtyř akcí z roku 2025
Prověřeny existující eventy a všechny vazby na účinkující:
- `e000653P` Punk Legends Fest 2025, Budapest, 24. 5. 2025: 7 účinkujících – N.V.Ú., GBH, Konflikt, Anti-Nowhere League, Discharge, The Exploited a HétköznaPI CSalódások. Doplněn profil venue Barba Negra (`v000277B`) a vazba eventu na místo; potvrzena adresa Szállító utca 3, 1211 Budapest a scéna Blue Stage.
- `e000654M` Metla Fest 5, Dubňany, 16. 8. 2025: 7 účinkujících; pořadatelský SMS Ticket dokládá přesné časy všech setů včetně N.V.Ú. 18:20–19:00.
- `e000655Z` Zimní Metla Fest, Svatobořice-Mistřín, 18. 1. 2025: 4 účinkující – N.V.Ú., Hlavní Jistič, Landscape of Shadows a Street Machine.
- `e000649F` Fest Pod Parou 2025, Olomouc, 17.–19. 7. 2025: 39 účinkujících; kompletní minutový program pořadatele uvádí N.V.Ú. 19. 7. od 18:25 do 19:15. Kontrola ověřila, že všech 39 ID je v eventu a má odpovídající položku `field_verification`.

### Máj a Les vol. 13 – doplnění úplného programu druhé stage
Event `e000656M` byl rozšířen z 15 na 36 profilovaných účinkujících:
- Hlavní program: doplněna Galea (`b001269G`) k již propojeným kapelám a interpretům.
- Druhá stage: Lucasch (`b001270L`), Vyrys (`b001271V`), Stereo DJs (`b001272S`), Czida (`b001273C`), Jorge Horacio (`b001274J`), Gerendash (`b001275G`), Kass (`b001276K`), Drumbreakerz (`b001277D`), Jungling Jay (`b001278J`), Sunchez (`b001279S`), Kik (`b001280K`), Vyos (`b001281V`), LU:ST (`b001282L`), PE3X (`b001283P`), MOLA (`b001284M`), Matuch (`b001285M`), Rocksteady (`b001286R`), Beatboob (`b001287B`) a Tilac (`b001288T`).
- Doplněn kolektiv YellowHills Crew (`b001289Y`), jehož účast na druhé stage uvádí DNB CZ EVENTS.
- Všech 21 nových profilů má vlastní JSON záznam a položku v odpovídajícím indexu. U DJ aliasů bez ověřené biografie zůstávají neznámé údaje prázdné; nepřiřazuji jim domnělou zemi, město ani žánr. U identifikovaných DJ profilů jsou doplněny ověřené údaje DNB CZ EVENTS.
- Zachován rozpor v termínu: text pořadatele a Darkzin uvádějí 1.–2. 5. 2026, zatímco záhlaví některých agregátorů uvádí 1.–3. 5. 2026. Stejně tak zůstává rozpor v místě: Areál sokolovny / Sokolská 410 versus označení Cihelna Morkovice / Nádražní 150.
- DNB CZ EVENTS uvádí v archivu vystoupení LU:ST „Roxtedy & Beatboob“, zatímco SMS Ticket píše „Rocksteady & Beatboob“. Jména Roxtedy a Rocksteady nejsou sloučena; varianta je zaznamenána jako nevyřešený rozpor.

### Doplněný koncert z roku 2023
- `e000689T` The Casualties / Rumkicks / N.V.Ú. / Ostrov P – První Patro, Brno, 16. 11. 2023 od 19:00. Vytvořen event a index `indexe_CZ_2023-11.json`; propojeny všechny čtyři profily. SMS Ticket potvrzuje kompletní čtveřici, zatímco Festivaly.eu ve svém seznamu účinkujících vynechává Ostrov P. Rozpor je zachován v poznámce eventu.
- Venue `v000271P` První Patro doplněno o ověřenou adresu Dominikánská 342/19 podle archivu Darkzin a Festivaly.eu.


### Další koncert N.V.Ú. v roce 2026 – Podzimní punkování, Lesnice
- `e000690P` Podzimní punkování – Kulturní dům Lesnice, 7. 11. 2026. Vytvořen event, měsíční index a profil venue `v000279K`.
- Podrobný program Vikendo uvádí sedm kapel: Punkce (`b001290P`), Do Řady (`b000103D`), Bez Šance (`b000444B`), Punk Floid (`b000371P`), N.V.Ú. (`b000134N`), Volant (`b000360V`) a Doživotní Lekce (`b001291D`). Časy jednotlivých setů jsou zapsány v poznámce eventu; N.V.Ú. má uvedeno 21:35–22:20.
- Vznikly profily Punkce a Doživotní Lekce; existující profily ostatních pěti kapel byly propojeny s akcí.
- Vikendo v souhrnu mluví o šesti kapelách, ale jeho podrobný rozpis obsahuje sedm. Rozpor zůstává zaznamenán.
- Místo je nejednoznačné: Darkzin uvádí Kulturní dům Lesnice, Lesnice 168; Bandsintown uvádí Obecní úřad Lesnice, Lesnice 46; Vikendo uvádí „Punk Floid 370“. Zatím je v eventu propojen Kulturní dům Lesnice podle archivu místa, ostatní varianty jsou zachovány jako rozpor.


### Fest Pod Parou Club Tour – Ostrava, Barrák, 11. 11. 2023
- `e000691T` The Casualties / Rumkicks / N.V.Ú. / Ostrov P – Barrák Music Club, Ostrava, 11. 11. 2023 od 19:00. Vytvořen event a doplněn listopadový index.
- Kompletní čtveřici účinkujících potvrzuje oficiální pořadatel Fest Pod Parou i oficiální archiv Barráku. Pořadatel uvádí, že Ostrov P zahájí program v 19:05.
- Všechny čtyři profily už měly zdroj oficiálního pořadatele připojený; venue `v000140B` bylo doplněno o další záznam z oficiální historie klubu.


### Fest Pod Parou 2023 – sobota 29. 7. (N.V.Ú. day)
- `e000692F` vytvořen jako samostatný denní záznam pro 29. 7. 2023, Bojiště, Trutnov. Line-up obsahuje všech 15 interpretů z denního rozpisu: RV-4, Falešný obvinění, Paragraf 219, Sex Deviants, Censorshit, Staré Pušky, Streetmachine, Blatoidea, Pestpocken, N.V.Ú., Total Chaos, The Carburetors, The Exploited, Dummy Toys a Call the Cops.
- N.V.Ú. vystoupila podle programu v 19:00–19:50. Festivaly.eu/setlist.fm i Atlas Česka přiřazují N.V.Ú. k 29. 7.; oficiální pořadatel připomíná její 20. vystoupení na 20. ročníku.
- Vytvořeny profily chybějících zahraničních kapel: Blatoidea (`b001292B`), Pestpocken (`b001293P`), Dummy Toys (`b001294D`) a Call the Cops (`b001295C`). Všechny nové profily byly zařazeny do band indexů. Ostatní účinkující jsou propojeni s existujícími profily.
- Dva poslední sloty denního programu (Dummy Toys 00:00–00:50 a Call the Cops 01:05–01:50) následují po půlnoci a kalendářně spadají na 30. 7.; ponechány v denním programu 29. 7. podle zdroje Atlas Česka.


### Další koncerty N.V.Ú. nalezené v gigografii za rok 2023
- `e000693Z`: Znouzectnost + N.V.Ú., Divadelní klub Polička, 10. 3. 2023, 20:30. Dva účinkující propojeni, venue `v000267D` doplněno o koncertní referenci.
- `e000694Z`: Znouzectnost + N.V.Ú., Melodka Brno, 7. 4. 2023, 20:00. Dva účinkující propojeni, venue `v000136M` doplněno o koncertní referenci.
- `e000695K`: Konflikt + N.V.Ú. + Hrubý domácí produkt, Cross Club Praha, 6. 10. 2023. Vytvořen profil venue `v000280C` a propojeny všechny tři existující profily účinkujících.


### Slánský festival Valník 2024 – kompletní dvoudenní line-up
- `e000696S` Slánský rockový open air festival Valník 2024 (No. 25), Letní kino Slaný, 16.–17. 8. 2024. Vytvořen event s kompletním archivním line-upem 30 účinkujících.
- Nově vytvořeny profily Mňága a Žďorp (`b001296M`), Pokáč (`b001297P`), Covers for Lovers (`b001298C`), Wotazník (`b001299W`) a Rozkvěty (`b001300R`). Všech pět profilů je zařazeno do indexů.
- Všech 25 již existujících profilů účinkujících bylo doplněno o odkaz na festival; event obsahuje 30 `band_ids` s odpovídajícím `field_verification`.
- Vytvořen profil venue Letní kino Slaný (`v000281L`) s adresou Politických vězňů 1493/9, Slaný.
- Krucipüsk se objevuje v některých předběžných pozvánkách, ale archiv Darkzin jej označuje jako odpadlou kapelu; není proto v line-upu 30 skutečně uváděných účinkujících. Přesný čas setu N.V.Ú. nebyl v ověřených zdrojích nalezen.


### Rozpor v gigografii N.V.Ú. – Krasfest 2026
- Festivaly.eu uvádí N.V.Ú. v line-upu Krasfestu 5. 9. 2026.
- Oficiální program pořadatele uvádí !V.V.Ú. v závěrečném slotu a N.V.Ú. vůbec nezmiňuje. !V.V.Ú. je samostatná kapela; podobnost názvu není důkaz totožnosti.
- Účast N.V.Ú. proto není potvrzena a nebyl vytvořen eventový záznam s N.V.Ú. jako účinkujícím. Rozpor je připojen do profilu N.V.Ú. se zdroji pořadatele a Festivaly.eu.


### Doplňující propojení existující akce – Klobucké punkování 2024
- U existujícího eventu `e000245K` zůstává sedm profilů účinkujících: Konflikt, N.V.Ú., Načo Názov, Degradace, The Minority, Vysoké Napětí a Hrubý domáci produkt.
- Doplněny reference na akci do profilů účinkujících, které ji dosud neměly, a do historie venue KD Klobučan (`v000085K`).
- Rozpor v lineupových zdrojích zůstává: Darkzin uvádí The Minority, Festivaly.eu Hrubý domáci produkt; SMS/official archive potvrzuje The Minority, zatímco event zachovává obě doložené varianty.


### Bastardfest vol. VI – plánovaná, následně zrušená akce
- `e000697B` Bastardfest vol. VI, U Meisnerů / Restaurace Baráčnický Dům, Kladno, původně 22. 1. 2022 od 11:00. Event je vytvořen se stavem `cancelled`; není vykazován jako odehraný koncert.
- SMS Ticket uvádí deset plánovaných kapel: Totální nasazení, Malomocnost Prázdnoty, Vision Days, Tragedis, N.V.Ú., The Fialky, P.U.M., RV-4, Svoloč a Reckless. Festivaly.eu uvádí osm jmen; SMS Ticket obsahuje navíc RV4 a Svoloč.
- Vznikl profil venue `v000282R` s adresou M. Horákové 403, Kladno. Všechny plánované kapely mají existující profily a byly propojeny s událostí; v jejich profilech je výslovně uvedeno, že akce byla zrušena.


### Nejlepší PUNKOVEJ FEST 2022 (vol. 2) – kompletní dvoudenní program
- `e000698N` vytvořen pro 10.–11. 6. 2022, VZA Bunkr – veřejný zábavní areál, Horákov 188, Mokrá-Horákov. Venue má ID `v000283V`.
- Propojeno všech 14 kapel: Kudla v zádech, Bloody Mary, Inseminační stanice, N.V.Ú., Barbar Punk, Znouzectnost, Volant, Stopif, Zbytky sluchu!, Uzavretá spoločnosť, Zeměžluč, Dukla Vozovna, Vision Days a !V.V.Ú.
- Vznikly profily Kudla v zádech (`b001303K`), Zbytky sluchu! (`b001301Z`) a Uzavretá spoločnosť (`b001302U`); ostatní účinkující mají existující profily, které byly propojeny s akcí.
- Program rozdělen do `lineup_by_day`. N.V.Ú. hrála 10. 6. v 18:50; !V.V.Ú. je samostatná kapela a hrála 11. 6. ve 23:00. Záměna názvů je výslovně vyloučena.


### Punk fest Chrudim 2022 (vol. 2)
- `e000699P` vytvořen pro 6. 8. 2022 v Letním kině Chrudim (`v000284L`).
- Kompletní osmipoložkový line-up podle koncertního archivu Vision Days: Znouzectnost, Malomocnost Prázdnoty, N.V.Ú., Záviš, Driák, Banda, Bez Šance a Němá Barikáda.
- Všechny profily účinkujících existují a byly propojeny s akcí. Čas začátku nebyl v ověřených zdrojích nalezen a zůstává prázdný.

### Rock for JK Manětín 2023 – kompletní line-up a profily
- `e000697R`: Rock for JK Manětín 2023 (vol. 14), areál u Kulturního domu Manětín, 5. 7. 2023. Vytvořen event s kompletním line-upem 9 kapel.
- Nově vytvořeny profily Trautenberk (`b001301T`), Artur (`b001302A`), Krucipüsk (`b001305K`) a Sodoma Gomora (`b001304S`). Profily byly zařazeny do indexů a propojeny se zdrojem festivalu.
- Existující profily Vypsaná fiXa (`b000563V`), Cocotte Minute (`b001214C`), SPS (`b000021S`), Streetmachine (`b001242S`) a Totální nasazení (`b000080T`) byly aktualizovány o festivalový zdroj.
- Vytvořen venue profil Areál u Kulturního domu Manětín (`v000282A`) a aktualizovány event, venue a band indexy.
- Zdroje se rozcházejí v začátku akce: Darkzin uvádí 12:00, Bandzone 14:00. Čas zahájení proto zůstává nevyplněn; rozpor je zaznamenán v eventu.
- Při přidělování ID byla odhalena kolize `b001303K` (již patří kapele Kudla v zádech); profil Krucipüsk byl proto opraven na jedinečné ID `b001305K`.

### Fabrika Hardcore Fest 2023 – kompletní line-up a profily
- `e000698F`: Fabrika Hardcore Fest 2023, MC Fabrika, České Budějovice, 14. 10. 2023. Vytvořen event s kompletním sedmičlenným line-upem: Worst (BR), Streetmachine, Abbie Falls, No Face No Case, Konfront, Mad Rabbits a Libido Challenge.
- Nově vytvořeny profily Worst (`b001306W`, BR), Abbie Falls (`b001307A`), No Face No Case (`b001308N`), Mad Rabbits (`b001309M`) a Libido Challenge (`b001310L`). Existující profily Streetmachine (`b001242S`) a Konfront (`b000536K`) propojeny se zdrojem akce.
- Všech sedm kapel má odpovídající `band_ids` v eventu a zdroj festivalu ve vlastním profilu. Vytvořen venue profil MC Fabrika (`v000283M`) a aktualizovány event, venue a band indexy.
- Oficiální program rozlišuje otevření klubu v 16:00 a první koncert v 17:00; do `time_start` je zapsán začátek hudebního programu 17:00.
