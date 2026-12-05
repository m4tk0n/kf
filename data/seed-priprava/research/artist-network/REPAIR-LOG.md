# Registr oprav a návratových bodů K&F

Poslední aktualizace: 2026-12-05

Tento soubor je trvalý pracovní registr integrity a pokračování výzkumu. Každý audit odděluje potvrzené chyby od pouhých podezření. Oprava je dokončená až po kontrole entity, source dossier, indexů a čítačů. Produkční data se nemění.

## Aktuální stav

### Opraveno a ověřeno

- Čítač eventů: `counters.json` měl hodnotu `event: 897`, přestože existují a jsou zaindexovány eventy 000898, 000899, 000900 a 000901. Ověřeno v souborech eventů a ročních indexech 1976 a 1967. Opraveno na **901**; další nové event ID může být nejdříve **000902**.
- 1976 Elektrobus: eventy 000895 (19. 3., Mochov), 000901 (3. 4., Music-f-Club), 000897 (9. 4., Mochov), 000898 (8. 5., R-klub) a 000899 (27. 5., Rokoska) jsou samostatné doložené akce. Jejich pořadí v indexu není číselné, ale ID jsou unikátní; pořadí v indexu samo o sobě není kolize.
- 1967: event 000900 je 1. československý beat festival, 20.–22. 12. 1967; index 1967 na něj odkazuje.
- 1978: eventy 000893 (Ebonitový samotář, Klub Eden, 15. 3.) a 000894 (Extempore, KaSS Dubí, 24. 3.) jsou odlišné a správně indexované.
- 1989: event 000896 zůstává Dinoovým narozeninám na parníku; nesmí být znovu použit.
- Typové ID: stejné číslo u band/venue/event není samo o sobě kolize. Například band 000901 a event 000901 jsou různé typy a mají oddělené čítače.
- Venue: poslední checkpoint uvádí venue 000209 VŠ klub 011 Strahov. Venue čítač 209 odpovídá tomuto záznamu.

### K opravě / k dalšímu auditu

- Starší kolize event ID 000579, 000458–000459, 000452–000454 a 000548–000550 byly znovu prověřeny samostatným hledáním přes přesné číselné prefixy souborů. Pro každé z těchto ID byl nalezen právě jeden event soubor; starší duplicity jsou tedy **znovu ověřeny jako opravené**. Vyhledávání může vracet falešné shody z obsahu jiných souborů, proto se počítají jen skutečné event cesty s daným ID v názvu.
- Zbývá úplná kontrola obousměrné integrity event indexů (index → soubor a soubor → právě jeden index) a ověření všech source dossier po přečíslování historických eventů a venue.
- Opakovaný Git tree audit 2026-12-05 potvrdil nulový počet duplicitních ID v názvech souborů band/event/venue/tour; oprava 26 band kolizí a její mapování jsou uvedeny níže.
- Zkontrolovat všechny source dossier po přečíslování historických eventů a venue; neodstraňovat důkazní soubory bez předchozího sloučení obsahu.

## Checkpoint výzkumu

- Poslední zaznamenaná větev: **Chromek 1986–1988 / V3S a Strahov**.
- Poslední doložený zápis: eventy 000881–000884, V3S 000917, venue 000209 a event 000897 (první koncert V3S ve VŠ klubu 011, první polovina 1984).
- Navázat na otevřené úkoly: samostatné line-upy a přesnější data Chromkových akcí v Dubčanech (1986), U Potoka (1987), Na Pile a U Kaple (1988–1989); ověřit fotografickou stopu parníku 1988 proti eventům 000881 (Děvín 1987), 000710 (punkový parník 1988) a 000896 (narozeniny 1989). Následně pokračovat v koncertní síti V3S/F.P.B. a hledat datované programy ze Strahova.
- Při každém návratu nejprve načíst tento registr, `status.json`, `counters.json` a aktivní checkpoint. Před novým ID zkontrolovat všechny existující entity a indexy.
- Produkční import: **zakázán / neproveden**.

## Protokol dalších oprav

Každá nová položka musí mít datum, dotčená ID a cesty, důvod, provedené změny, ověřovací kroky a přesný další bod pokračování.


## Oprava kolizí ID kapel (2026-12-05)

### Výsledek

- Při úplném průchodu Git tree bylo nalezeno **26 kolizních band ID**. Každé kolizní ID patřilo dvěma různým kapelám. Kolize byly vyřešeny přečíslováním jednoho profilu z každé dvojice do nového rozsahu **000920–000945**; původní ID zůstalo profilu, jehož identitu potvrzovaly existující line-upy nebo starší vazby.
- Přesunuto 26 profilů, aktualizována jejich `id` a `identity_id` (pokud pole existovalo), názvy souborů, zdrojové dossier a band indexy. Všech 26 nových profilů má právě jednu vlastní source vazbu a odpovídající položku v indexu.
- V eventu **000414 Jarocin ’87** byla vazba `Wilczy Pająk` opravena z 000482 na **000935** v line-upu i source dossier. Event **000436 Drahovce** si ponechává **Bez ladu a skladu 000482**. Tím se rozlišily dvě kapely, které dříve sdílely ID.
- Aktualizovány další doložené band vazby: Spleen v profilech Rat Race, Stres, Clean Slate a Kritická situace; source vazby Z ničeho nic, Rat Race, Eternal Fire, Delusion, Parkán, E!E/OTAVA, Bon Pari a další. Source 1. československého beat festivalu byl výslovně ponechán u Synkopy 61 000731 a The Soulmen 000736; JAM ’96 zůstává u Ministry 000776, Bad Religion 000777, The Jesus Lizard 000778, Godflesh 000779 a Waltari 000780.
- Znovu ověřen Git tree: **940 band souborů, 896 event souborů, 207 venue souborů a 7 tour souborů; žádné duplicitní ID v názvech souborů v rámci stejného typu entity.** Křížové shody mezi různými typy entit nejsou kolizí.

### Přečíslované profily

| Původní ID | Přesunutý profil | Nové ID |
|---:|---|---:|
| 000785 | Eternal Fire | 000920 |
| 000485 | Admirál Bob | 000921 |
| 000780 | Delusion | 000922 |
| 000731 | Extrakt | 000923 |
| 000736 | Rotor (Strakonice) | 000924 |
| 000468 | Paradox | 000925 |
| 000484 | Sidol | 000926 |
| 000776 | Spleen (Strakonice) | 000927 |
| 000779 | Surface | 000928 |
| 000778 | Dog on a Rope | 000929 |
| 000487 | Actelyc | 000930 |
| 000786 | 108 | 000931 |
| 000480 | Kota-22 | 000932 |
| 000483 | Ex-Tip II | 000933 |
| 000481 | Bubo | 000934 |
| 000482 | Wilczy Pająk | 000935 |
| 000477 | Infarkt | 000936 |
| 000479 | OTX | 000937 |
| 000470 | Dokoran | 000938 |
| 000475 | Direkt | 000939 |
| 000476 | Inkognito | 000940 |
| 000478 | Veteran | 000941 |
| 000469 | Ventil RG | 000942 |
| 000471 | Problem 5 | 000943 |
| 000777 | Integrity | 000944 |
| 000486 | Chadiru | 000945 |

### Ověření a další kontrola

- Ověřeno: všech 26 nových profilových souborů existuje; všechny původní kolizní band soubory byly odstraněny; všech 26 source dossier obsahuje vlastní nový band ID; všech 26 nových ID má správnou položku v příslušném indexu.
- Ověřeno: event 000414 a source dossier Jarocin používají Wilczy Pająk 000935; event 000436 používá Bez ladu a skladu 000482; source beat festivalu 000900 odkazuje na Synkopy 61 000731 a The Soulmen 000736.
- Zbývá globální obousměrný audit všech historických band indexů a úplný audit všech source dossier po starších opravách eventů a venue. Nejsou součástí této dokončené opravy 26 band kolizí.
- Aktuální maxima: band **000945**, venue **000209**, event **000901**, tour **000007**. Další volná ID: band 000946, venue 000210, event 000902, tour 000008.
- Produkční import: **neproveden**.

## Checkpoint po opravě kolizí

- Poslední dokončená pracovní větev zůstává **Chromek 1986–1988 / V3S a Strahov**; poslední doložený event je 000897 (první koncert V3S ve VŠ klubu 011).
- Při návratu nejprve načíst tento registr, `status.json`, `counters.json` a poslední část `README.md`. Navázat na otevřené koncertní a line-up úkoly Chromek/V3S; neopakovat opravu ID.
- Produkční data se nemění.

## Zavedení write-ahead journalu pro vícesouborové zápisy (2026-12-05)

### Důvod

Uživatel upozornil na riziko přerušení práce uprostřed zápisu: může zůstat vytvořená entita bez indexu, neaktualizovaný čítač nebo naopak posunutý čítač bez entity. Takový stav může vést k vadným nebo opakovaně přiděleným ID.

### Změna postupu

- Do `data/seed-priprava/research/artist-network/WRITE-STATE.json` byl přidán write-ahead journal pro právě rozpracovanou transakci.
- Do `data/seed-priprava/README.md` a `data/seed-priprava/RESEARCH.md` byl doplněn povinný transakční postup: připravit journal, rezervovat ID, zapsat entity a indexy, znovu načíst a validovat všechny dotčené soubory, zapsat status/checkpoint a až nakonec označit transakci jako committed.
- Po přerušení se nesmí začít nová alokace. Nejdříve se podle journalu dokončí nebo opraví přesně rozpracovaná operace. Rezervované ID se nikdy nevrací do oběhu.
- WORK-LOG zůstává krátkou stopou posledních pěti kroků; WRITE-STATE je živý stav transakce; tento REPAIR-LOG uchovává trvalou historii rozhodnutí.

### Ověření

- README commit: `c1f162620a1a6b27117a7610d7c3dbc0bc55bf71`.
- WRITE-STATE commit: `2a98b4606905fd0f8393968fb9db9d777bda9880`.
- RESEARCH commit: `9c2c1fa0a874fa02291bb85b16c6c712311df7fb`.
- Vytvořený journal je inicializován ve stavu `idle`; žádná katalogová transakce nebyla tímto krokem zahájena.
- Katalogové entity, indexy, čítače a produkční data nebyly tímto krokem měněny.

### Omezení

GitHub ukládá jednotlivé soubory samostatnými commity; více souborů tedy nelze považovat za jednu atomickou databázovou transakci. Write-ahead journal umožňuje bezpečně zjistit a opravit částečný stav, nikoli zabránit samotnému přerušení mezi commity.


## Oprava auditní stopy a Rockfest 1988 (2026-12-05)

- Při návratu k transakci `hnf-rockfest-1987-lineup-20261205-05` byl WORK-LOG krok 13 stále označen jako čekající na aktualizaci statusu, ačkoli `status.json` i WRITE-STATE již byly ve skutečnosti aktualizovány a transakce byla committed. Stav kroku 13 byl opraven na committed; původní rozpor je popsán v pracovním deníku.
- Starší maxima band 000945 / venue 000209 / event 000901 / tour 000007 uvedená v historických částech tohoto registru pocházejí z katalogu před uživatelským resetem 5. 12. 2026. Nejsou to aktuální čítače nového staging katalogu. Po resetu je aktuální aktivní stav nyní band 000024 / venue 000007 / event 000012 / tour 000000.
- Rockfest 1988: event 000006 zpřesněn na 1. 4. 1988, scénu Tvrdé jádro v Malém sále Paláce kultury. Plakát je důkazem programu, nikoli automaticky uskutečnění všech setů. Potvrzené provedení HNF a Radegastu; pět dalších položek zůstává scheduled. Modrý tanky má doložená dvě vystoupení v rámci Tvrdého jádra, ale bez přesného dne a zatím bez vazby na jednodenní event.
- Produkční import neproveden.


## Dodatečné potvrzení účastníků Rockfestu 1988 (2026-12-05)

- Oficiální koncertní archiv Zóny A (https://www.zonaa.sk/koncerty.html) uvádí 1. 4. 1988, Praha, Palác kultury – Rockfest a jmenuje Visací zámek, Tři sestry a HNF jako spoluúčinkující. Protože jde o vlastní koncertní archiv Zóny A, potvrzuje také její vlastní vystoupení.
- Opraven event 000006: Visací zámek 000023 a Zóna A 000004 změněny ze scheduled na performed; přidány Tři sestry 000025 jako performed s billing=null, protože pořadí není doloženo. Již potvrzené HNF 000001 a Radegast 000021 zůstávají performed. F.P.B. 000019, Majklův strýček 000020 a Už jsme doma 000022 zůstávají scheduled.
- Stejný pramen doplněn do profilů Zóny A, Visacího zámku a Tří sester; zastaralá poznámka, že Tři sestry nelze připojit k 1. 4., byla nahrazena potvrzeným datem.
- Read-back ověřil event, tři profily, jejich existující indexy a event index 1988. Čítače zůstávají band 000025, venue 000007, event 000012, tour 000000; žádné ID nebylo přiděleno ani změněno. Produkční import neproveden.


## Mladá Garda – Bratislava, 23. 4. 1988 (2026-12-05)

- Z primárního koncertního archivu Zóny A vytvořen event 000013: Zóna A 000004, Tři sestry 000025, Visací zámek 000023 a Masomlejn 000002; venue Internát Mladá Garda 000005. Všechny čtyři účasti jsou performed; pořadí ani konkrétní sál nejsou doloženy, billing=null.
- Aktualizovány všechny čtyři band profily a vytvořen indexe_sk_1988.json. Event counter navýšen z 12 na 13; band/venue/tour counters beze změny. Produkční import neproveden.


## DK Vajnorská – Bratislava, 9. 4. 1988 (2026-12-05)

- Z primárního koncertního archivu Zóny A vytvořen event 000014; Zóna A 000004 je confirmed performed. Mandragora je uvedena pouze v poznámce jako neidentifikovaný spoluúčinkující, bez band_id.
- Založeno venue 000008 Dom kultúry Vajnorská, adresa Vajnorská 21, Bratislava. Adresa potvrzena majetkovou evidencí hlavního města; současné Stredisko kultúry sídlí na stejné adrese. Sál a historická institucionální kontinuita nejsou doloženy nad rámec shody místa.
- Aktualizovány indexv_sk, indexe_sk_1988, profil Zóny A, counters a status. Čítače 25/8/14/0. Produkční import neproveden.


## Audit Rockový kolotoč – Bratislava, 11. 4. 1987 (2026-12-05)

- Zkontrolován existující event 000010; nevznikl duplicitní event. Venue 000005 existuje a všechny tři band ID v lineupu existují: Zóna A 000004, HNF 000001, Masomlejn 000002; všechny jsou performed.
- `indexe_sk_1987.json` obsahuje přesnou cestu k eventu 000010. Counters a status souhlasí: 25 kapel / 8 míst / 14 akcí / 0 turné.
- Doplněny historické zmínky a zdroje ve všech třech profilech. Opravena nepřesná formulace v profilu Zóny A („pořádala/odehrála“) na doložené „vystoupila“.
- Bez nových ID a bez změny indexů/čítačů. Produkční import neproveden.

- Dodatečný audit stromu: u existujícího eventu 000002 byl chybný název souboru bez `_` mezi ID a slugem. Soubor přejmenován na `1988-xx-xx_000002_chromekuv-koncert-na-parniku.json`, indexe_cz_1988.json přesměrován na novou cestu, původní soubor odstraněn. ID ani obsah entity se nezměnily; po opravě zůstává jediný soubor pro event 000002.

## Oprava nedokončeného WRITE-STATE – Rockový kolotoč (2026-12-05)

- Nález: transakce `rockovy-kolotac-1987-profile-history-audit-20261205-11` zůstala v `WRITE-STATE.json` označená jako `prepared`; všechny položky checklistu byly false, přestože aktualizované profily HNF 000001, Zóna A 000004 a Masomlejn 000002, event 000010 a související dokumentace byly již uloženy.
- Read-back: event 000010 má datum 1987-04-11, venue_id 000005 a účinkující 000004/000001/000002, všichni `performed`. Venue 000005 je Internát Mladá Garda, Račianska 103, Bratislava. Všechny tři band profily existují a obsahují příslušnou historii a zdroje.
- Inventura aktivního katalogu: band 25/25 jedinečných ID, venue 8/8, event 14/14, tour 0. Žádné duplicitní ID ani chybějící ID v aktivních názvech souborů. Event indexy CZ 1985–1988 a SK 1987–1988 pokrývají všech 14 eventů; venue indexy CZ/SK pokrývají všech 8 míst. Counters a status shodně 25/8/14/0.
- Oprava: checklist transakce byl po kontrole skutečných uložených dat a dokumentace nastaven na true a transakce uzavřena jako `committed`; `last_completed` aktualizován aktuálními blob SHA.
- Produkční import neproveden. Audit neznamená úplnou věcnou revizi všech historických událostí; potvrzuje inventuru aktivních ID/indexů a detailní vazby poslední transakce.

## Rockfest 1988 – ochrana před chybným přiřazením festivalové účasti k 1. 4. (2026-12-05)

- Nové prameny potvrzují festivalovou účast Majklova strýčka 000020 (fotografie Popmusea/iDNES) a dochované videozáběry Už jsme doma 000022 z Rockfestu 1988 (ČT Bigbít). Neuvádějí však přesný den ani scénu.
- ČT Bigbít potvrzuje dvě vystoupení Modrých tanků 000024 v dubnu 1988 v rámci Tvrdého jádra; přesná data nejsou uvedena.
- Oprava nebyla provedena v jednodenním eventu 000006: Majklův strýček a Už jsme doma zůstávají `scheduled` pro 1. 4., Modrý tanky nejsou připojeny. Tím se zabránilo nepodloženému převodu festivalové účasti na konkrétní den.
- F.P.B. 000019 zůstává `scheduled`; nezávislý doklad skutečného vystoupení v roce 1988 nebyl nalezen, zatímco ČT Bigbít uvádí konec činnosti v roce 1987.
- Žádné nové ID, žádný nový event, žádná změna indexů/čítačů. Detailní zdrojový rozbor je v `rockfest-1988-tvrde-jadro.md`.

## Oprava zastaralé poznámky v counters.json (2026-12-05)

- Nález: číselné čítače odpovídaly aktivnímu katalogu po resetu (25 kapel, 8 míst, 14 akcí, 0 turné), ale pole `notes` obsahovalo 26 114 znaků historických poznámek z předchozího katalogu s ID až do 900+, což mohlo být mylně považováno za aktuální inventář.
- Ověření: úplný Git tree na HEAD `587957b79536db8f6b9dbf09245de9cbe9cf4a81` obsahoval 25 band JSON, 8 venue JSON, 14 event JSON a 0 tour JSON. Read-back všech 25 profilů, 8 míst a 14 akcí potvrdil shodu interních ID s názvy souborů. Všech 14 eventů má platné band_id/venue_id odkazy (nebo null tam, kde místo není doloženo). Šest event indexů pokrývá všech 14 akcí; dva venue indexy pokrývají všech 8 míst; 18 band indexů pokrývá všech 25 kapel.
- Oprava: původní obsah `counters.notes` byl beze ztráty přesunut do `counters.legacy_notes_archive`. Pole `notes` nyní popisuje pouze aktivní katalog 25/8/14/0 a výslovně odlišuje archivní historii od aktuálních čítačů.
- Další kontrola: event 000006 Rockfest 1988 má platné venue 000002 a všechny lineup band_id existují; HNF 000001, Radegast 000021, Visací zámek 000023, Zóna A 000004 a Tři sestry 000025 jsou `performed`; F.P.B. 000019, Majklův strýček 000020 a Už jsme doma 000022 zůstávají `scheduled`. Modrý tanky 000024 nejsou k jednodennímu eventu přiřazeny bez přesné datace.
- Žádné entity, ID, event lineups, indexy ani produkční data se neměnily. Produkční import neproveden.

## Doplnění doloženého vystoupení Modrých tanků do Rockfestu 1. 4. 1988 (2026-12-05)

- Nález: Fobiazine v recenzi reedice Modrých tanků (21. 11. 2023) uvádí první vystoupení v pátek před technickým přerušením koncertu a druhé v neděli v bloku „Jen pro ten dnešní den“.
- Porovnání: oficiální plakát datuje páteční Tvrdé jádro na 1. 4. 1988. První páteční set proto patří do existujícího eventu 000006 a byl doplněn jako `performed`, billing=null.
- Nevyřešený rozpor: Fobiazine umísťuje druhý set do neděle 3. 4., zatímco plakát uvádí blok „Jen pro ten dnešní den“ v sobotním programu 2. 4. Nedělní set nebyl připojen k eventu ani nebyl vytvořen nový event, dokud nebude rozpor potvrzen dalším zdrojem.
- Read-back a dokumentace: upraven event 000006, band 000024, výzkumný dokument, checkpoint a WORK-LOG. Žádné nové ID, venue, index ani counter. Produkční import neproveden.

## Rozpor v dataci fotografie Modrých tanků – neprovádět předčasný zápis Rockfestu 1987 (2026-12-05)

- Punk.cz diskuse z 14. 1. 2008 obsahuje fotografii živého vystoupení s popiskem Kilča „Modrý Tanky Rock fest Praha 1987“.
- ČT Bigbít, Fobiazine a Pork Pie naproti tomu uvádějí koncertní premiéru Modrých tanků v Noutonicích v březnu 1988. Původ fotografie ani její datace nebyly ověřeny; popisek proto zůstává rozpornou archivní stopou.
- Oprava: přidána poznámka a zdroj do profilu band 000024 a výzkumné dokumentace. Nebyl založen event 1987, nebyla změněna chronologie ani eventové vazby.
- Další ověření: dohledat autora fotografie Kilča nebo pamětníka, původní negativ/obálku a nezávislé potvrzení místa a data. Produkční import neproveden.

## Zápis koncertní premiéry Modrých tanků – Noutonice 03/1988 (2026-12-05)

- Dobový pramen Voknoviny č. 5, s. 3, přímo popisuje sobotní koncert: Modrý tanky jako první („křest“), Tři sestry jako druhé, Demoliční četa jako třetí; po příchodu „bengálů“ byla produkce ukončena. ČT Bigbít identifikuje koncertní premiéru Modrých tanků jako březen 1988 v Noutonicích.
- Založen event 000015 s datem `1988-03-xx`, city Noutonice, venue_id=null a popisným venue_name „Hospoda v Noutonicích (název nezjištěn)“. Přesný den a jméno hospody nebyly v pramenech doloženy.
- Modrý tanky 000024 a Tři sestry 000025 propojeny jako performed. Demoliční četa je doložena jako třetí účinkující, ale její identita není ověřena vůči skupině SGT – Demoliční četa z nahrávky Eden 1987; není jí proto přidělen band_id ani nové ID.
- Aktualizován indexe_cz_1988, counters.event 14→15 a status.completed.events 14→15. Žádné nové band/venue ID; produkční import neproveden.

## Zápis Suchdolského hardcore – Přehlídka chlivu (10. 3. 1988) (2026-12-05)

- Voknoviny č. 5, s. 3, přímo potvrzují datum 10. 3. 1988, místo „koleje v Suchdole“ a pořadí Kritická situace, Suicidal Commando, P.S. Pramen uvádí dočasné zapojení zpěváka a bubeníka P.S. do sestavy Kritické situace a rychlou výměnu bubeníků před setem P.S.
- Založen event 000016 a profily band 000026–000028. Venue_id zůstává null, protože konkrétní kolej není identifikována.
- Aktualizovány indexy K/P/S a CZ 1988, counters band 28/event 16 a status.completed. Všechny tři nové kapely mají samostatné profily; žádné nové venue ID.
- Produkční import neproveden.

## Zápis debutu Suicidal Commando – Jahodnice 31. 7. 1987 (2026-12-05)

- Zdroj Disorderbrain cituje dobový fanzin Attack č. 2 a uvádí koncertní premiéru Suicidal Commando 31. 7. 1987 na Jahodnici. Před koncertem skupina zkoušela pouze dvakrát.
- Založen event 000017; venue_id=null, protože přesná budova není identifikována. Linka pouze na band 000027, další účinkující nejsou doloženi.
- Aktualizován index CZ 1987, counters.event 16→17 a status.completed.events 16→17. Žádné nové band/venue ID. Produkční import neproveden.


## Reconciliace legacy identity Nátěrové hmoty a Domečku (2026-12-05)

- Legacy source dossiers odkazovaly na dřívější ID Nátěrové hmoty 000213, eventu 000259 a Domečku 000088. Tato ID nejsou součástí aktivního katalogu po resetu; nebyla znovu použita ani přepsána.
- Po kontrole aktivních indexů a cílových cest byly vytvořeny nové aktivní záznamy: band 000029, venue 000009, event 000018 a event 000019. Legacy archivy v `json/source/` zůstaly nedotčené.
- Rozpor v dataci prvního koncertu Nátěrové hmoty (Dobruška 12/1984 vs. Jaroměř 12/1985) byl zachován. Event 000018 zachycuje doloženou akci v Jaroměři, ale není označen jako definitivní debut; event 1984 nebyl vytvořen.
- P.S. na Domečku odehráli dva songy; billing pořadí F.P.B. a Nátěrové hmoty nebylo domýšleno. Přesná budova v Jaroměři zůstává neznámá.
- Produkční import neproveden.

## Audit indexů a uzavření transakce Nátěrová hmota/Domeček (2026-12-05)

- Při kontrole rozpracované transakce byly v prvním načtení indexy venue CZ a eventů 1985/1986 neúplné. Následné indexační commity doplnily venue 000009 do `indexv_cz.json`, event 000018 do `indexe_cz_1985.json` a event 000019 do `indexe_cz_1986.json`; band 000029 je v `indexb_cz_n.json`.
- Fresh read-back na HEAD `c42b15d7a897eae881ffd94a9e5c419b76a3c655` potvrdil všechny čtyři položky. Pět eventových/venue vazeb odpovídá očekávanému stavu.
- Aktualizován `status.json` na 29 band / 9 venue / 19 event / 0 tour; `counters.json` odpovídá stejným hodnotám. WORK-LOG doplněn krokem 33.
- Historická ID 000213, 000259 a 000088 nebyla znovu použita; source dossiers zůstaly beze změny. Produkční import neproveden.

## Zápis Hrádku u Hořic – Nátěrová hmota, květen 1988 (2026-12-05)

- Oficiální historie Našrotu potvrzuje, že Nátěrová hmota vystoupila na undergroundové akci v Hrádku u Hořic v květnu 1988. Založen event 000020 s datem 1988-05-xx a propojen band 000029 jako performed.
- Přesný den a konkrétní prostor nejsou uvedeny; venue_id zůstává null. Další kapely uvedené v prameni jsou zaznamenány v lineup_note bez band_id, dokud nebudou ověřeny jejich identity a profily. Křečové žíly se měly objevit, ale nedorazily; nejsou vedeny jako performed.
- Aktualizován indexe_cz_1988, counters.event 19→20, status.completed.events 19→20, profil Nátěrové hmoty, výzkumný dokument, checkpoint a WORK-LOG. Produkční import neproveden.


## Reconciliace Hrádku 05/1988 a uzavření lineup transakce 24 (2026-12-05)

- Nové nezávislé profily ČT Bigbít pro Našrot, Kmitací Adapter/N.V.Ú., Záře a Naše žití potvrzují lokalizaci Hrádku u Nechanic; oficiální archiv Našrotu používá variantu Hrádek u Hořic. Event 000020 byl proto normalizován na Hrádek u Nechanic, původní variantní citace zůstala zachována v poznámce a source.
- Soubor eventu 000020 byl přejmenován z `1988-05-xx_000020_undergroundova-akce-hradek-u-horic.json` na `1988-05-xx_000020_undergroundova-akce.json`; index CZ 1988 byl aktualizován a starý soubor odstraněn. Read-back potvrzuje, že stará cesta neexistuje a nová existuje.
- Do line-upu 000020 bylo přidáno šest profilovaných kapel: 000030, 000031, 000032, 000033, 000034 a 000035. Křečový žíly 000036 zůstávají mimo line-up, protože na akci nedorazily. Maama 000037 je historická personální vazba, nikoli účinkující.
- Vytvořen event 000021 pro produkci Hudebního hluchu v Rožnově pod Radhoštěm v roce 1986 podle InfoCh 17/1987, s přesností pouze na rok a venue_id=null.
- Při aktualizaci indexu M bylo zjištěno, že soubor `indexb_cz_m.json` již existuje (obsahoval Masomlejn, Majklův strýček a Modré tanky); místo vytvoření duplicitního indexu byl načten a aktualizován. Žádná položka nebyla přepsána.
- Fresh read-back: 37 band, 9 venue, 21 event; žádné duplicitní aktivní ID. Nové band/event indexy obsahují všechny přidané položky. Counters i status odpovídají 37/9/21/0; status.json byl zapsán jako poslední datový soubor po read-backu a aktualizaci dokumentace. Produkční import neproveden.
- ABS kandidáti Jiří Rakaš a Pavel Doležal zůstávají nepropojeni s hudebníky; identita ani spolupráce s StB se nevyvozují z homonymního záznamu.

- Finální korekce: opraveny kanonické URL ČT Bigbít pro Hudební hluch, Naše žití a Maamu; Maama označena jako neveřejně vystupující happeningový projekt; Našrot a Záře mají zpřesněnou chronologii. Read-back všech osmi profilů a dvou eventů prošel.


## Audit a oddělení archivní stopy Obědné – 2026-12-05
- Před zahájením transakce ověřeno: poslední zápis Hrádek/Hudební hluch byl committed; counters/status 37/9/21/0; žádné cílové aktivní ID 000038–000047, venue 000010 ani event 000022 neexistovalo.
- Staré identifikátory 000859 a 000901–000906 se objevují pouze v zachovaných výzkumných/source dokumentech. Nebyly importovány ani znovu použity.
- ABS AKR 36, jednotka 1539, byla otevřena přímo v inventáři. Regest uvádí koncerty v Obědném v roce 1986 a šest názvů, které se nekryjí s line-upem Jankovy svatby. Proto nebyl připojen k eventu 000022. Přesný den a název akce v regestu chybí.
- Katalog INFOCH 4/1987 uvádí Františkův odpočinek a Hudbu pod psa; oba názvy dostaly pouze částečné profily bez potvrzené vazby na line-up. Adolf Morgenstern zůstává v line-upu bez band_id kvůli neprokázané identitě s dolnokounickou skupinou.
- Zatím žádná oprava dat či kolize ID nebyla nutná. Counters byly po rezervaci ID aktualizovány na 47/10/22/0; produkční import neproveden.


## Oprava předběžného závěru – svatba Romana Moravce (2026-12-05 14:11 CET)
- Audit před pokračováním: poslední commit 82936731d3be9a07a62f544684ee9324b647c92e; WRITE-STATE committed; counters/status 47/10/22/0; aktivní tree 47/10/22, indexy 47/22/10; žádné duplicitní aktivní ID.
- Nový primární důkaz: přípis Antonína Mikšíka z 21. 5. 2020, citovaný v knize *Komunistická strana versus mládež, léta osmdesátá*, s. 364–365. Potvrzuje Hally Belly přímo na pódiu v okamžiku zásahu a jmenuje sedm kapel plus Romana Řeřichu. Předchozí tvrzení, že Hally Belly nejsou potvrzeni na svatbě, se ruší.
- Opravené identity: Roman Řeřicha = osoba; Kilashica Band = Brix Bar Band 000039; Krokodýl = přezdívka Zdeňka Dudky; Duševní otřes z Rožnova = inventární „Otřes“ z Rožnova, nikoli automaticky „Duševní deprese – Otřes“.
- Datum 8. 11. (Klikotoč, VONS/Paměť národa) vs. 9. 11. (kniha) zůstává otevřený rozpor; event bude veden na 8. 11. s poznámkou o půlnočním zásahu.
- Legacy ID 000876 a band IDs 000229/000892/000912–000915 zůstávají pouze v archivech předchozího katalogu; do aktivního katalogu se nepřenášejí.
- Individuální veřejné dotazy eBadatelna/ABS pro šest kapel nepřinesly další jednoznačné jmenné záznamy. Inventář AKR 36, jednotka 1539, je pouze regest bez dne/názvu akce; přímé studium kartonu 208 zůstává otevřené.
- Žádné entity ani counters zatím změněny; aktivní stav zůstává 47/10/22/0. Produkční import neproveden.


## Dokončení transakce svatby Romana Moravce – 2026-12-05
- Transakce: roman-moravec-obedne-1986-active-network-20261205-26.
- Založeny profily 000048–000053 a event 000023; aktualizován Brix Bar Band 000039. Venue 000010 zůstává společné s Jankovou svatbou.
- Band indexy A/E/H/O/S/Z a event index CZ 1986 aktualizovány; každý nový záznam je v příslušném indexu právě jednou.
- Read-back: všech šest profilů, event, Brix profil, sedm indexů a counters parsují a odpovídají ID/cestám; event má sedm unikátních band_id a osobu Romana Řeřichu bez band_id. Nové profily nemají pole members.
- Aktivní Git tree po zápisu: 53 band / 10 venue / 23 event / 0 tour; žádné duplicitní ID v rámci typu. Counters rezervovány na 53/10/23/0. Status.json je dosud 47/10/22/0 a čeká na poslední zápis po dokončení dokumentace.
- Žádná nová venue; ABS AKR 36 jednotka 1539 zůstává oddělenou archivní stopou. Hally Belly jsou potvrzeni Mikšíkovým přípisem; předchozí předběžný závěr byl opraven.
- Produkční import neproveden.


## Závěrečné uzavření – 2026-12-05 14:11 CET
- Status.json byl zapsán jako poslední datový soubor: completed 53/10/23/0. Counters.json odpovídá 53/10/23/0.
- Finální read-back potvrdil 53 band / 10 venue / 23 event / 0 tour a nulové duplicitní ID v názvech aktivních souborů v rámci typu.
- Nové band a event indexy obsahují všechny záznamy právě jednou; event 000023 odkazuje na existující venue 000010 a sedm existujících kapelních profilů, Roman Řeřicha je veden bez band_id.
- Všechny změněné entity a indexy parsují; nové profily mají zdroje, bez pole members. Žádné produkční soubory ani data nebyly změněny.
- Transakce roman-moravec-obedne-1986-active-network-20261205-26 je připravena k finálnímu označení committed v WRITE-STATE.json.


## Předběžný audit nové větve Kamenec / Antirockfest – 2026-12-05 14:26 CET
- Poslední transakce Roman Moravec je committed; counters/status 53/10/23/0; aktivní tree 53/10/23; nové cílové ID 000054/000055, venue 000011 a event 000024 jsou volná.
- Kamenec 1986 se podle ČT Bigbít, VONS a USTR pravděpodobně kryje s existujícím eventem 000021; bude rozšířen line-up, nový event se nezakládá.
- Antirockfest 86 na statku Janka Soldána je samostatná lokalita/akce. Datumové zdroje se rozcházejí (21. 6. MCH archiv, 24. 6. profil Jana Soldána, červenec ČT); event bude veden pouze rokem 1986.
- MCH Band vystoupil pod názvem Extempore a s programem Gorleben; Gorleben není samostatná kapela. Otakar/Ota Veverka je osoba; Vlasta Marek měl přednášku.
- Nové profily budou jen Orchestr Bissext a MCH Band; žádný profil pro Gorleben, Extempore, Otu Veverku ani Vlastu Marka. Produkční import neproveden.


## Dokončení transakce Kamenec / Antirockfest 86 – 2026-12-05 14:26 CET
- Transakce: antirockfest-86-kamenec-1986-20261205-27.
- Založeny band 000054 Orchestr Bissext a band 000055 MCH Band, venue 000011 Statek Janka Soldána a event 000024 Antirockfest 86 (datum pouze rok 1986).
- Event 000021 rozšířen o pět doložených kapel z Kamence u Rožnova; duplicitní event nevytvořen.
- Upraveny profily 000031, 000036, 000043, 000048 a 000053; indexy M/O, CZ venue a CZ 1986 event aktualizovány.
- Read-back nových záznamů, eventů, profilů a indexů prošel. Aktivní tree 55 band / 11 venue / 24 event / 0 tour; žádné duplicitní ID v rámci typů. Counters 55/11/24/0; status čeká na poslední zápis.
- Datum Antirockfestu ponecháno jako rok-only kvůli rozporu 21. 6. / 24. 6. / červenec. Gorleben a Extempore nejsou samostatné kapely; Otakar/Ota Veverka je osoba.
- Produkční import neproveden.


## Závěrečné uzavření – Kamenec / Antirockfest 86 – 2026-12-05 14:26 CET
- Status.json byl zapsán jako poslední datový soubor: completed 55/11/24/0. Counters.json odpovídá 55/11/24/0.
- Finální aktivní Git tree: 55 kapel, 11 míst, 24 akcí, 0 turné; žádné duplicitní ID v rámci typů.
- Nové záznamy 000054, 000055, venue 000011 a event 000024 prošly read-backem; event 000021 a pět souvisejících profilů byly znovu načteny a ověřeny.
- Indexy M/O, CZ venues a CZ 1986 events obsahují nové položky právě jednou. Line-upy eventů 000021 a 000024 mají unikátní band_id a osobní účinkující bez band_id.
- Datum Antirockfestu zůstává 1986-xx-xx kvůli rozporu 21. 6. / 24. 6. / červenec. Produkční import neproveden.
- Transakce antirockfest-86-kamenec-1986-20261205-27 je připravena k finálnímu označení committed v WRITE-STATE.json.


## Předběžný audit MCH Band – 2026-12-05 14:31 CET
- Předchozí transakce committed; counters/status 55/11/24/0; aktivní tree 55/11/24; žádné duplicitní ID. Volná ID band 000056, venues 000012–000014, events 000025–000028.
- Ověřeny nové větve MCH Band: Gorleben premiéra 13. 9. 1985 KS Opatov, derniéra 6. 12. 1986 Martin; Wrocław 5. 11. 1989 s MCH Band a Šanov 1; Permutant ’89 2. 12. 1989 Den Grå Hal.
- Nový profil bude pouze Šanov 1; žádný profil pro Gorleben ani Extempore.
- Zatím žádné katalogové zápisy ani změny counters. Produkční import neproveden.


## Uzavření transakce MCH Band – 2026-12-05 14:43 CET
- Při auditu byl nalezen připravený journal `mch-band-gorleben-and-international-1985-1989-20261205-28`. Zápisy profilu Šanov 1, tří zahraničních míst, profilu MCH Band a premiéry Gorlebenu již existovaly; zbývající tři eventy a indexy byly dokončeny podle rezervovaných ID.
- Nové eventy 000026–000028 vytvořeny a zpětně načteny. Event 000026 nemá venue, protože pramen uvádí pouze Martin; eventy 000027 a 000028 odkazují na venue 000013 a 000014.
- Aktualizovány indexy `indexb_cz_s`, `indexv_cz`, `indexv_pl`, `indexv_dk`, `indexe_cz_1985`; vytvořeny `indexe_sk_1986`, `indexe_pl_1989`, `indexe_dk_1989`. Kontrola všech osmi indexů: bez duplicitních položek a se správnými relativními cestami.
- Aktivní Git tree: 56 band / 14 venue / 28 event / 0 tour. Kontrola ID podle názvů souborů: bez duplicit v rámci typů; maxima band 000056, venue 000014, event 000028.
- Counters již byly rezervovány na 56/14/28/0; status zůstával 55/11/24/0 a byl zapsán až po aktualizaci checkpointu a pracovního/repair logu. Produkční import neproveden.


## Kolize ID Mrtvý miminka × Orchestr Bissext – 2026-12-05
- Souběžná transakce Mrtvý miminka rezervovala event ID 000029–000031 ve chvíli, kdy paralelní větev Orchestr Bissext vytvořila tři historické eventy se stejnými ID. Git strom ukázal duplicitní event ID 000029, 000030 a 000031.
- Původní Orchestr event soubory 000029–000031 byly odstraněny; obsah je zachován v kontextu pro nové založení po dokončení transakce, s novými ID 000035–000037. Venue 000015 Baráčnická rychta a aktualizovaný profil Orchestr Bissext 000054 zůstávají.
- Transakce Mrtvý miminka přečíslovala své eventy na 000032 (Slunečná), 000033 (Kladno) a 000034 (Stará Lysá). Staré soubory 000029–000031 byly odstraněny; indexy 1984/1985 byly opraveny na nové cesty.
- Band profily 000057–000060 jsou jedinečné. Aktuální Git strom: 60 kapel, 15 míst, 31 akcí, 0 turné; event high-water counter 34 kvůli retired ID 29–31. Aktivní ID bez duplicit.
- Counters reconciled to band=60, venue=15, event=34, tour=0. Status bude zapsán až po finálním read-backu. Produkční import neproveden.


## Kolize ID při větvi Mrtvý miminka / Orchestr Bissext – 2026-12-05

- Při souběžném zápisu Mrtvých miminek se ukázalo, že původní předběžný audit porovnal počty souborů a čítače, ale neověřil všechny obsazené event ID napříč celým stromem. Ve stejné době byly v jiné pracovní větvi použity event ID 000029–000031 a vzniklo venue 000015 Baráčnická rychta.
- Mrtvým miminkům byla nejprve dočasně přidělena event ID 000029–000031. Po zjištění kolize byly jejich event soubory přeneseny na nová ID 000032–000034, indexy CZ 1984/1985 opraveny a dočasné soubory 000029–000031 odstraněny. Journal WRITE-STATE označuje 000029–000031 jako retired; tato ID se v této transakci nesmějí znovu použít.
- Kolizní soubory souběžné větve Orchestr Bissext byly odstraněny samostatnými souběžnými commity a čekají na vlastní nové ID. Tato oprava je nepovažuje za dokončené ani je nepřepisuje.
- Venue 000015 Baráčnická rychta je aktivní a zahrnuto do čítače. Po opravě: Git tree 60 band / 15 venue / 31 event / 0 tour; counters 60/15/34/0. Indexy Mrtvých miminek obsahují jen finální event ID 000032–000034.
- Trvalá metodická oprava: před každou alokací porovnat konkrétní navržená ID proti všem názvům souborů a obsahům záznamů stejného typu v aktuálním Git tree; samotný čítač ani počet souborů nestačí. Při souběžných commitech znovu načíst strom i dotčené indexy těsně před zápisem a při konfliktu sloučit změny z čerstvého obsahu.
- Po read-backu jsou aktivní band/event/venue ID unikátní. Produkční import neproveden.


## Uzavření Orchestr Bissext po kolizi – 2026-12-05
- Po dokončení transakce Mrtvý miminka byly původní Orchestr eventy znovu založeny pod čerstvými ID 000035–000037. Původní ID 000029–000031 zůstávají retired.
- Eventy 000035 Velichov 1980, 000036 Javornice 1984 a 000037 Baráčnická rychta/Louny 13. 6. 1990 mají validní JSON a odkazují na band 000054. Event 000037 odkazuje na venue 000015.
- Indexy eventů CZ 1980, 1984 a 1990 odpovídají přesným cestám a neobsahují duplicitní položky.
- Aktivní Git tree po opravě: 60 kapel, 15 míst, 34 akcí, 0 turné; bez duplicitních aktivních ID. Counters high-water 60/15/37/0, status se zapíše po závěrečném read-backu.
