# K&F – archivní deník rekurzivního výzkumu

> **ARCHIV – NEPOUŽÍVAT JAKO ZDROJ AKTUÁLNÍHO STAVU.** Autoritativní checkpoint je nyní `data/seed_priprava/jsons/source/_research-progress.json`. Tento soubor zůstává pouze historickým archivem; nepokračuj podle jeho starých sekcí „aktuální checkpoint“, „právě prohledávám“ ani starších dalších kroků.


> **Aktuální katalogové pomocné soubory:** společný `_index.json` (stabilní textové klíče a cesty), typové indexy `_index_band.json`, `_index_event_YYYY.json`, `_index_venue.json` (číselná ID), `_counters.json` (číselné řady), `_status.json` (aktivní výzkumný stav) a samostatné zdrojové soubory `source_*.json`. Všechny jsou uloženy v `data/seed_priprava/jsons/`.

## Aktuální checkpoint – starší české punkové kořeny (1. 12. 2026)

- **Původní prioritní kořeny:** Bon Pari (Příbram, začátek 80. let), Hrdinové nové fronty / HNF (Jihlava, 1985), Soukromey pozemek (Příbram, 1999). IQ:60 (Havířov, přelom 1981/1982) je nyní přidán jako další historický kořen a aktivní větev; další starší české a slovenské kapely budou přidávány z doložených vazeb.
- **Žádná předchozí větev není výchozím bodem.** Vision Days byl omylem zvolen jako nový kořen; jeho profil zůstává uložen, ale výzkumná priorita se přesouvá na starší kapely.
- **První uložená jednotka:** tři profily kapel a deset zdrojů v `jsons/`. Zdrojové vazby, jedinečnost klíčů a index byly ověřeny.
- **Původní pořadí práce:** Bon Pari → HNF → Soukromey pozemek. Aktuálně je samostatně aktivní historická větev IQ:60; po jejím zpracování se výzkum vrátí k dalším otevřeným kořenům.
- **Platná hloubka:** až 10 doložených hran od každé samostatně zkoumané prioritní kapely.
- **Ukládání:** nové číslované profily v `band/`, akce v `event/`, místa v `venue/`; zdroje v `source_*.json`. Po změně aktualizovat společný `_index.json`, příslušný typový index a při novém ID také `_counters.json`; po ověření jednotky aktualizovat `_status.json`.
- **Produkční import:** zakázán. Produkční data se nemění.

## Bon Pari – první přesně datované pražské koncerty (1. 12. 2026)

- Dohledán program Junior klubu Na Chmelnici z roku 1984 v soupisu akcí bakalářské práce. Uvádí Bon Pari 23. 3. 1984 v 19:30 a dne 8. 4. 1984 program Garáž + Bon Pari + A 64 ve dvou uvedeních, v 15:00 a 19:00.
- Nezávislý archiv A 64 potvrzuje, že 8. 4. 1984 šlo o první koncert A 64 v klubu Na Chmelnici společně s Bon Pari a Garáží; text hodnotí vystoupení jako úspěšné. Účasti všech tří kapel jsou proto u tohoto eventu confirmed. U 23. 3. zůstává účast pouze announced, protože je doložen program, nikoli odehrání.
- Dobový INFOCH 7/1987 v katalogu nahrávek uvádí Bon Pari – „Live / Nic moc“, nahrávka 23. 10. 1984, místo Gong. Založen kandidátní event; úplný program ani přesný rozsah veřejné akce zatím nejsou známy.
- Založeny historické venues Junior klub Na Chmelnici (Koněvova 219, Praha 3; působení na adrese 12/1980–12/1995) a Obvodní kulturní dům Gong (Sokolovská 969/191, Praha 9). U obou jsou odděleny historické zdroje od současné adresní evidence.
- Založeny profily A 64 (punk rock, Praha, 1983–1984) a Garáž. U Garáže je zatím pouze doložen název účinkující kapely; původ a žánr zůstávají neklasifikované.
- Nové eventy: `event-bon-pari-junior-klub-1984-03-23`, `event-bon-pari-junior-klub-1984-04-08`, `event-bon-pari-gong-1984-10-23`. Nové profily: `band-a-64-cz`, `band-garaz-cz`. Nová místa: `venue-junior-klub-na-chmelnici-praha`, `venue-obvodni-kulturni-dum-gong-praha`.
- Aktualizovány `band_bo-pari_cz.json`, `source_bo.json` a `_index.json`; přidány příslušné band/event/venue/source JSON soubory. Kontrola ověřila jedinečnost nových klíčů, indexové cesty, všechny zdrojové odkazy, všechny vazby event–band a event–venue. Produkční import neproveden.
- Další krok: dohledat přesný termín a místo finále Beat Salonu 1983; prověřit další koncerty Bon Pari na Chmelnici a v Gongu v letech 1983–1986; identifikovat záznamy Live 1985/1986 a Bohuslavice 2001; poté event ve Volyni 27. 6. 2020.

---

## Bon Pari – doplnění oficiálního archivu Junior klubu (1. 12. 2026)

- Otevřen oficiální archiv programu Junior klubu Na Chmelnici pro roky 1984–1986. Pro rok 1984 potvrzuje 23. 3. Bon Pari v 19:30 a 8. 4. program Garáž + Bon Pari + A 64. U 8. 4. archiv pořadatele uvádí 14:00 a 18:00; sekundární soupis v bakalářské práci uvádí odlišně 15:00 a 19:00. V seed je jako autoritativní použit archiv pořadatele, rozpor je zachován v poznámce zdroje.
- V archivu 1986 nalezeny další termíny Bon Pari: 27. 4. v 16:00 a 19:00; 23. 5. v 19:30 v rámci Květné hudební přehlídky; 27. 9. v 16:00 a 19:00. Založeny tři samostatné eventy, účast je zatím announced a event_status unknown, protože archivní program sám nepotvrzuje odehrání.
- Prohlédnut archiv Junior klubu za rok 1985; v dostupném programu nebyl nalezen Bon Pari. Jde pouze o negativní výsledek tohoto konkrétního archivu, nikoli důkaz, že kapela v roce 1985 nekoncertovala.
- ProjektPunk potvrzuje dochované záznamy Live 1985, Live 1986 (dva samostatné záznamy), další Live s neznámým rokem a Live Bohuslavice 2001. U Live 1985 stránka uvádí pouze, že bylo nahráno 1985 nebo 1986, a sestavu Jan Suk, Vlastimil Franek, Petr David, Luboš Zelner; konkrétní datum a místo zatím neuvádí. Tyto nahrávky nebyly chybně převedeny na eventy.
- Beat Salon: zdroje nadále dokládají finále a 3. místo Bon Pari, ale přesné datum a místo se nepodařilo ověřit. Popmuseum uvádí „o dva roky později“ v textu o úmrtí Jana Suka (2009), což je relativní historická formulace; nepoužívám ji jako přesný event.
- Aktualizováno `event_1984_bo.json`, `band_bo-pari_cz.json`, `source_bo.json`, `_index.json`; vytvořen `event_1986_bo.json`. Katalog po dávce: 6 kapel, 6 akcí, 2 místa, 21 zdrojů, 0 turné. Kompletní kontrola indexu, zdrojových odkazů, vazeb event–band, event–venue a zpětných vazeb band–event úspěšná.
- Další krok: hledat dobové plakáty a lokální zprávy k Beat Salonu, přesné místo a den nahrávky Live/Nic moc 23. 10. 1984 v Gongu, konkrétní místo a sestavu Live 1985/1986 a Bohuslavice 2001; poté pokračovat koncertními vazbami Bon Pari → Znouzectnost a další příbramské/plzeňské kapely.

---

### První vyhledávací zdroje

- Bon Pari: https://www.projektpunk.cz/online/Bon-Pari ; https://www.ceskatelevize.cz/specialy/bigbit/kapely/2628-bon-pari/ ; https://www.punk.cz/index.asp?menu=602&record=5544
- HNF: https://www.ceskatelevize.cz/specialy/bigbit/ceskoslovensko/kapely/2662-hrdinove-nove-fronty-hnf/ ; https://bandzone.cz/hnf ; https://www.punk.cz/index.asp?menu=1852&record=7943
- Soukromey pozemek: https://www.pribram.cz/clanek/soukromey-pozemek-jdeme-si-za-svym-snem-chceme-set-na-slagr-tv/828/ ; https://www.pribram.cz/clanek/narozeniny-kapely-soukromey-pozemek-naplnily-bunggrr-k-prasknuti/12783/
- Bon Pari: zdroje se rozcházejí v roce vzniku 1981/1982; rok založení proto zůstává null.
- Další konkrétní krok: dohledat první přesně datované koncerty Bon Pari a jejich místa. Dochované živé nahrávky z let 1985 a 1986 v ProjektPunk jsou vodítkem k dalšímu ověřování, nikoli samy o sobě dostatečným důkazem přesného data a místa.

---
## Historické checkpointy a průběh výzkumu

Následující záznamy zachovávají výsledky dřívějších průchodů. Jejich tehdejší počty, hloubky a cesty souborů nejsou automaticky aktuální. Hloubky 2/3/5 jsou historické; nyní platí limit 10 hran od každé samostatné prioritní kapely.

## 2. Rozsah a pravidla historické větve Punk Island (archivní úkol)

- Festival: slovenský Punk Island v Dobrohošti.
- Historický rozsah: ročníky 2002 až 2008 včetně.
- Ověřovat jednotlivé účasti českých a slovenských kapel samostatně.
- Každá účast musí mít přímé URL ke konkrétní stránce, archivu, dobovému fanzinu, plakátu nebo jinému dohledatelnému důkazu.
- Přednost mají archivy samotných kapel a dobové fanziny; souhrnné festivalové line-upy nemusí být úplné.
- U každého nálezu evidovat rok, datum/den (pokud je doložen), název kapely, ověřenou identitu, zdrojovou URL a přesně co zdroj dokládá.
- Při rozporu zdrojů zachovat obě doložené varianty a označit konflikt. Nevybírat jednu variantu bez důkazu.
- Nedělat duplicitní eventy, kapely, venue ani zdroje. Před vytvořením záznamu kontrolovat existující katalog a `_index.json`.
- Po dokončení této festivalové větve pokračovat koncertní historií českých a slovenských prioritních kapel podle obecné metodiky, včetně rekurzivní hloubky až 10 hran.

---

## 3. Historicky známé výsledky – nutno znovu ověřit proti zdrojům

Následující body pocházejí z předchozího výzkumného checkpointu. Protože původní JSON archivy byly odstraněny při resetu, považují se za **historické poznámky k obnovení**, ne za aktuálně uložená a znovu ověřená data.

### 3.1 Ročníky a dříve prohledané prameny

| Ročník | Dříve prohledaný pramen / poznámka | Stav při obnovení |
|---|---|---|
| 2002 | Archiv ZÓNA A; festival byl spojován se založením Jury/Konflikt | Znovu dohledat přímou URL a ověřit line-up |
| 2003 | Archiv Totální nasazení | Znovu dohledat přímou URL a ověřit účasti |
| 2004 | Metalopolis | Znovu dohledat přímou URL a ověřit program |
| 2005 | PUNKGEN a Punk Portál; dříve zjištěny rozpory v rozdělení kapel po dnech | Zachovat a doložit obě varianty, dokud nebude rozpor vyřešen |
| 2006 | Podrobnější program; dříve dohledávána také ZÓNA A vol. 5 | Znovu ověřit přesné datum, účasti a přímé zdroje |
| 2007 | Podrobnější program; ZÓNA A vol. 6 | Znovu ověřit data a jednotlivé účasti |
| 2008 | PUNKGEN a Cicušky | Znovu dohledat přímé URL a ověřit program |

### 3.2 Konkrétní historické poznámky k ověření

- Festival měl vzniknout v roce 2002 ve spojení s Jury/Konflikt.
- Organizaci měl od pátého ročníku (2006) převzít subjekt DUNA.
- Účast Konfliktu byla dříve doložena pro roky 2005, 2006, 2007 a 2008.
- Dřívější poznámka uvádí ZÓNA A vol. 5 – 21. 7. 2006, Dobrohošť.
- Dřívější poznámka uvádí ZÓNA A vol. 6 – 20.–21. 7. 2007; zmiňovány kapely Konflikt, Menace a Sham 69.
- Dříve se objevilo také tvrzení o účasti ZÓNA A dne 30. 6. 2006. Je v potenciálním rozporu s jinou poznámkou o ročníku/koncertu 21. 7. 2006; neslučovat ani neopravovat bez přímých důkazů.

### 3.3 Historický stav profilů

Předchozí checkpoint uváděl 133 propojených profilů kapel, z nichž 59 mělo úplný profil. Samostatný navazující úkol uváděl 99 nově nalezených účinkujících k ověření identity a původu; tento rozsah je nutné znovu spočítat proti obnovenému katalogu a deduplikovat, nejde o potvrzení 99 nových záznamů v aktuálním katalogu. V tehdejším souboru chybělo:
- země původu u 46 profilů;
- žánr u 67 profilů;
- město u 72 profilů;
- URL profilu u 70 profilů.

Tato čísla jsou pouze orientační, protože příslušné staré soubory byly odstraněny. Po obnovení katalogu se musí skutečné počty spočítat znovu. Historický další úkol byl: ověřovat identitu a původ 99 nově nalezených účinkujících, doplnit město, žánr a oficiální URL neúplných kapel a následně rozšiřovat jejich koncertní historii.

### 3.4 Místo konání

Přesná adresa a GPS festivalového areálu Dobrohošť nebyly v předchozím checkpointu spolehlivě vyřešeny. Neodvozovat adresu ze středu obce ani nepřiřazovat souřadnice obce jako souřadnice areálu. Zapsat pouze po ověření konkrétního prostoru.

---

## 4. Povinný postup průběžného ukládání

Tento postup platí pro každé vyhledávání a každou rekurzivní větev:

1. **Před hledáním:** aktualizovat níže uvedenou sekci „Právě prohledávám“ – konkrétní entita/ročník, otázka, dotaz a očekávaný výsledek.
2. **Po otevření zdroje:** ihned zapsat přímou URL, název/typ zdroje a co může doložit. Pokud zdroj nic relevantního nedokládá, zaznamenat i tento výsledek.
3. **Po každém potvrzeném údaji:** zapsat nebo doplnit odpovídající entitu, source a vazbu do JSON katalogu. Nevytvářet dávku neuložených výsledků.
4. **Po každé malé ucelené jednotce práce:** aktualizovat odpovídající `_index_band.json`, `_index_venue.json` nebo `_index_event_YYYY.json`; při novém ID také `_counters.json`. Poté aktualizovat tento checkpoint a commitnout změny do GitHubu.
5. **Před dalším hledáním:** ověřit, že předchozí zápis skutečně existuje v repozitáři a že index odkazuje na správný soubor.
6. **Při technické chybě:** uložit chybu, URL, čas a stav `failed` nebo `needs_review`; technické selhání nikdy nevykládat jako důkaz, že údaj neexistuje.
7. **Při přerušení spojení:** poslední commit je jediný potvrzený bod obnovení. Po návratu načíst tento soubor, index a dotčené JSON soubory; nezačínat znovu od začátku a neopakovat dokončené hledání.
8. **Při konfliktu:** uložit obě varianty, jejich zdroje a přesný rozpor. Konflikt zůstává otevřený, dokud jej nerozhodne další důkaz nebo ruční kontrola.

**Nesmí existovat neuložená hromadná dávka nálezů.** Pokud je nalezen nový záznam, uloží se ihned; nesmí se čekat na dokončení celé kapely, ročníku nebo výzkumné větve.

### 4.1 Co musí obsahovat každý záznam v deníku

- čas a datum;
- identifikátor úlohy a zkoumanou entitu/ročník;
- konkrétní otázku a použitý vyhledávací dotaz;
- přesnou URL každého otevřeného relevantního zdroje;
- výsledek: co zdroj potvrzuje, vyvrací nebo nedokáže rozhodnout;
- nalezené entity a vazby včetně jejich stabilních `key`;
- přesné JSON soubory změněné v této jednotce;
- commit SHA, který změnu uložil;
- nevyřešené body a přesný další krok.

### 4.2 Jak zacházet s neúspěšným hledáním

- Uložit dotaz, hledanou variantu, URL nebo vyhledávací stránku a důvod, proč výsledek nestačil.
- Rozlišovat „zdroj neobsahuje hledaný údaj“, „stránka není dostupná“, „vyhledávání selhalo“ a „údaj se nepodařilo ověřit“.
- Po technickém selhání lze zkusit archivní kopii nebo jiný typ zdroje; opakovaný pokus musí být zaznamenán.
- Dokončená úloha znamená pouze dokončení definovaného rozsahu hledání, nikoli absolutní důkaz neexistence dalších koncertů.

---

## 5. Aktuálně otevřená úloha – pokračování sítě 2026

| Pole | Hodnota |
|---|---|
| ID úlohy | `KF-2026-NETWORK-3EDGE-SAS-TBN-EE-STAMP` |
| Typ | `band_history` + `event_lineup` + `venue_identity` + `event_verify` |
| Cíl | Dokončit tři hrany od S.A.S., T.B.N., E!E a Stamp Out System a navázat od nově objevených prioritních kapel. |
| Stav | `done` – tři hrany byly uloženy do seed katalogu a ověřeny. |
| Poslední dokončená jednotka | 6 eventů, 6 nových profilů kapel, 5 nových venue a 22 nových zdrojů; index a vazby zkontrolovány. |
| Neuložené výsledky | Žádné. |
| Další konkrétní krok | Pokračovat od hloubky 4 přes koncertní archivy Vision Days, Inseminační stanice, Bulač, Drtimosaz a Stamp Out System; souběžně rozšířit E!E a S.A.S. |
| Omezení | Lucky Pery má rozpor v adrese; VYVRHELLS V PARLÁČI nemá nezávislé potvrzení odehrání. Nevybírat svévolně jednu adresu ani stav akce. |

### Tehdy prohledávaná větev

- **Aktivní větev:** koncertní historie S.A.S., T.B.N., E!E a Stamp Out System; nově nalezené prioritní kapely se zařazují do fronty.
- **Poslední dokončené eventy:** 20. 2. S.A.S. + T.B.N. ve Stříbře; 21. 3. Bulač, Drtimosaz, S.A.S. a T.B.N. v Plzni-Božkově; 29. 8. Den horníků na Lazarce; 12. 9. VYVRHELLS V PARLÁČI; 6. 2. a 13. 2. E!E + Vision Days.
- **Další krok:** prohledat koncertní archivy nových kapel od roku 2026, potom rozšířit podle pravidel až do hloubky 10 hran.
- **Produkční import:** zakázán.

---

## 6. Historie průběžných checkpointů

Tato část je append-only. Každý nový záznam přidej na začátek nebo konec s časem, stavem a commitem. Starší položky nemaž ani nepřepisuj; opravy připoj jako nový záznam.

| Datum | Jednotka / výsledek | Změněné soubory | Commit | Stav / další krok |
|---|---|---|---|---|
| 2026-11-30 | Obnovena první jednotka Punk Island vol. 5 (2006): 35 účinkujících, 1 festivalový event, 1 venue, 5 zdrojů. Následnou kontrolou opraveno umístění všech katalogových souborů do `data/seed_priprava/`; index má 42 položek a všechny event/source reference jsou platné. Punkgen koncertní archiv + ZÓNA A + setlist.fm podporují 21.–22. 7.; Punkgen fotoarchiv uvádí 14.–15. 7., konflikt ponechán otevřený. | `data/seed_priprava/jsons/band_*.json`, `data/seed_priprava/jsons/event_pu.json`, `data/seed_priprava/jsons/venue_fu.json`, `data/seed_priprava/jsons/source_*.json`, `data/seed_priprava/jsons/_index.json`, `data/seed_priprava/jsons/_status.json` | `596c0cb40d7d99b21f3a68ab8b6b168f03bfdd24` (první katalogová verze); `22b54c68861f9d6f4ffbf6aba90698e1c9749b7f` (oprava indexu); `fdc2b3bea35fa92bff0e3d956f6ac649d28b74b4` (přesun do správného adresáře a odstranění chybných kořenových souborů) | Ověřit konflikt data a skutečné účasti; pak další ročníky 2002–2008 |
| 2026-11-30 | Vytvořen obnovovací checkpoint po resetu JSON katalogu. Převzaty historické poznámky Punk Island 2002–2008; staré cesty jsou pouze historické. | Tento soubor; metodika a hlavní README odkazují na něj | `5d635435caee3fa492e980063e526e6f16a960a0` (vytvoření checkpointu) | Obnovit existující výsledky bez plošného opakování; poté ověřit 99 účinkujících |

---

## 7. Kontrola při každém obnovení

Po navázání práce proveď vždy v tomto pořadí:

1. Načti tento soubor a zjisti poslední commit a stav úlohy.
2. Načti `_index.json`, `_counters.json`, `_status.json`, `_index_band.json`, všechny existující `_index_event_YYYY.json` a `_index_venue.json`; pro danou větev otevři odpovídající záznamy. Zdroje dohledávej v `source_*.json` a jejich mapě `sources` v `_index.json`.
3. Ověř, že poslední dokončená jednotka je v datech skutečně přítomna a její reference jsou platné.
4. Zkontroluj sekci „Právě prohledávám“ a pokračuj přesně dalším uvedeným dotazem.
5. Pokud se stav dokumentu a katalogu rozcházejí, za pravdivý považuj uložený katalog a oprav checkpoint; nikdy nevymýšlej chybějící data.
6. Po první nové jednotce práce zapiš výsledek do katalogu, aktualizuj checkpoint a commitni. Poté pokračuj další jednotkou.

**Zásada:** raději časté malé commity s ověřeným výsledkem než velká dávka, která se při ztrátě spojení ztratí.


## Oprava úplnosti podle SQL schématu (2026-11-30)

Kontrola zjistila, že první obnovené profily Punk Island obsahovaly pouze minimální jméno/zemi a zdroj. To neodpovídá datovému kontraktu výzkumných tabulek. Základem jsou `seed_bands`, `seed_venues`, `seed_events`, `seed_event_bands`, `seed_sources` a `seed_source_links` v `claude/seed/sql/`, včetně migrace `003_seed_identity_verification.sql`. Před pokračováním musí být existující JSON profily doplněny na plnou sadu klíčů; následně je nutné dohledat skutečné hodnoty z oficiálních zdrojů. Samotné doplnění klíčů není tvrzením, že hodnoty už byly dohledány. Neznámé hodnoty zůstávají null/prázdná pole. SQL ani produkční data se nemění.


| 2026-11-30 | Profil Vision Days doplněn podle SQL kontraktu: Brněnec, CZ, ska punk, vznik 1990, oficiální web, Facebook, Bandzone, Instagram, YouTube, logo PNG, e-mail a dva telefony. Připojeno 6 přímých zdrojů. | `band_vi.json`, `source_vi.json`, `_index.json` | průběžně uloženo v commitech této jednotky | Další: stejným způsobem doplnit další kapely; poté místa a akce. |


| 2026-11-30 | Konflikt: ověřen profil podle oficiálního webu, agentury ROCK’n’GO, oficiálního YouTube kanálu, Bandzone a FOBIAZINE. Doplněny země SK, město Šamorín, punk-rock, vznik 1990, aliasy Azyl/Konflikt A, web, sociální sítě, kontaktní telefon/e-maily a kontaktní adresa; Bandzone profil nebyl nalezen. Logo zatím neověřeno. | `band_ko.json`, `source_ko.json`, `_index.json` | čeká na potvrzení zápisu v následujících commitech | Následuje rozšíření koncertní historie Konfliktu a identifikace míst; potom další kapely. |


| 2026-11-30 | Punk Island vol. 7 (18.–19. 7. 2008) obnoven jako samostatný event se 38 účinkujícími. Přidány 4 zdroje a 23 nových kapelních entit; u nových profilů jsou neznámé kontakty, weby, loga, města a žánry ponechány null k následnému ověření. The Fialky mají doložený 19. 7. 2008 ve 12:00 vlastním archivem. Venue zůstává null, protože přesný areál není prokázán. | `event_pu.json`, `band_*.json`, `source_pu.json`, `_index.json`, `research-progress.md` | bude doplněn po commitu | Následuje ověření profilů nových kapel a další historické ročníky. |


| 2026-11-30 | Kontrola konzistence Punk Island vol. 7: doplněna chybějící položka Devil Street 13 a opraveno přepsání šesti existujících skupinových JSON souborů při prvním zápisu. Obnoveny původní záznamy The Eccos, The Kľemones, Trvalí Následky, Zóna A, Ska2tonic, SKA-Pécs, Prikázaný smer, Przeciw, Prosectura a Lay Out The Traps; přidány nové profily do stejných souborů bez ztráty starých záznamů. | `band_th.json`, `band_tr.json`, `band_zo.json`, `band_sk.json`, `band_pr.json`, `band_la.json`, `band_de.json`, `event_pu.json`, `_index.json`, `research-progress.md` | bude doplněn po commitu | Ověřit počet 38 kapel a platnost všech indexových cest. |


| 2026-11-30 | Punk Island vol. 7 uložen se 38 unikátními účinkujícími, 4 zdroji a 23 novými kapelními profily; index a všechny vazby ověřeny. Následná kontrola opravila chybějící Devil Street 13 a obnovila šest existujících skupinových souborů bez ztráty původních kapel. | `event_pu.json`, `band_*.json`, `source_pu.json`, `_index.json`, tento soubor | `d51c165e74618d3083542b92b469fa3194709a56` (festival a první zápis); `30a23c8287525eb06d1191ef806af1a9079ef6d7` (oprava a obnova); `doplňuje se` | Pokračovat ověřením profilů nových účinkujících; venue zůstává neidentifikováno. |


| 2026-11-30 | Hasiaci Prístroj: doplněno město Banská Bystrica, SK, žánr punk-rock'n'roll, vznik 1990, Bandzone profil, přímý odkaz na logo, starý web a historická sestava. Připojeno 7 zdrojů. Telefon, e-mail a Facebook zůstaly null; starý web je nedostupný. ProjektPunk uvádí počátek 1989, zatímco rozhovor s členem uvádí vznik 1990 – rozpor zachován. | `band_ha.json`, `source_ha.json`, `_index.json`, `research-progress.md` | bude doplněn po commitu | Další profil: HT / Hoten Toten, následně další slovenské kapely z line-upu 2008. |


| 2026-11-30 | HT / Hoten Toten: doplněno město Žilina, SK, žánr punk-rock, vznik 1989 (zdrojový rozpor s Bandzone 1990 zachován), oficiální web, Facebook, e-mail, Bandzone, YouTube a profilový obrázek s logem. Připojeno 7 zdrojů; telefon a samostatný logo soubor nebyly nalezeny. | `band_ht.json`, `source_ht.json`, `_index.json`, `research-progress.md` | bude doplněn po commitu | Další: ověřit kapely DPH a Sitňan, potom ročníky 2002–2005. |


| 2026-11-30 | DPH: identita rozlišena od DPH-DK z Dolného Kubína. Doložen vznik v létě 1997 v Nitře, žánr streetpunk/punk-rock, e-mail chrapundph@post.sk, Bandzone profil a historické sestavy. Aktuální zobrazení téhož Bandzone profilu uvádí Bratislavu, proto uloženo city=Nitra a current_city=Bratislava s poznámkou o rozdílu. Připojeno 6 zdrojů; web, Facebook, telefon a samostatné logo zůstaly null. | `band_dp.json`, `source_dp.json`, `_index.json`, `research-progress.md` | bude doplněn po commitu | Další: uložit koncert 27. 3. 2004 v Nitre (DPH, Rozpor, Degradace, Bulbulators) a identifikovat venue Santa Fé. |


| 2026-11-30 | Změněna konvence ukládání akcí: povinný soubor `event_{YYYY}_{prefix}.json`, kde YYYY je rok `date_from` a prefix první dvě písmena normalizovaného názvu. Dosavadní tři Punk Island eventy rozděleny do `event_2006_pu.json`, `event_2007_pu.json` a `event_2008_pu.json`; stabilní event keys zachovány a index opraven včetně dosud chybějícího klíče ročníku 2008. | `event_2006_pu.json`, `event_2007_pu.json`, `event_2008_pu.json`, `_index.json`, `_status.json`, obě README | bude doplněn po commitu | Pokračovat obnovou Punk Island 2002–2005 a ukládat každou akci rovnou do souboru podle roku a prefixu. |


| 2026-11-30 | Změněna konvence akcí na `event_{YYYY}_{prefix}.json`. Punk Island vol. 5–7 rozděleny podle roku; index a status opraveny. Ověřeno: 3 eventy, 111 účastí, žádné chybějící band/source reference. Commit `d086cbe8ed65f5b0605d92514589bffaa4e7bebf`. | `event_2006_pu.json`, `event_2007_pu.json`, `event_2008_pu.json`, `_index.json`, `_status.json`, README | `d086cbe8ed65f5b0605d92514589bffaa4e7bebf` | Obnovit Punk Island 2005; pokračovat bez duplicit. |


| 2026-11-30 | Punk Island IV (2005): ověřeno 22.–23. 7. v Dobrohošti, fotbalové hřiště. Založeno 41 unikátních účinkujících z obou programových variant; rozdíl Street Spirit / Free Spirit zachován. Doplněny čtyři profily (Karpina, Nikdy Viac, S.N.T!, Kundotkov Syndróm), u 21 dalších profilů neznámé hodnoty zůstávají null. Přidány 4 festivalové zdroje a 5 profilových zdrojů. | `band_*.json`, `source_*.json`, `venue_fu.json`, `_index.json`, `_status.json`, `research-progress.md` | bude doplněn po commitu | Uložit event Punk Island IV s oběma lineup variants; pak ročník 2004. |


| 2026-11-30 | Punk Island IV (2005) uložen jako `event_2005_pu.json` se 41 unikátními účinkujícími a dvěma zachovanými programovými variantami. Opravena cesta profilu The Vendetta podle normalizovaného názvu: `band_th.json`. Čtyři event zdroje a 25 nových kapelních profilů; u čtyř doplněny ověřené profily. Venue propojeno s fotbalovým hřištěm. | `event_2005_pu.json`, `band_*.json`, `source_*.json`, `venue_fu.json`, `_index.json`, `_status.json`, tento soubor | bude doplněn po commitu | Obnovit Punk Island 2004; ověřovat Street Spirit / Free Spirit a další nové profily. |


| 2026-11-30 | Punk Island vol. 3 (2004) uložen jako `event_2004_pu.json`. Metalopolis potvrzuje 19 skutečných vystoupení v reportu, setlist.fm uvádí 6 plánovaných položek a oficiální archiv Zóny A potvrzuje její účast 16. 7. Venue propojeno na fotbalové hřiště. Přidáno 9 nových kapelních profilů; 4 byly obohaceny z dalších zdrojů. | `event_2004_pu.json`, `band_*.json`, `source_*.json`, `venue_fu.json`, `_index.json`, `_status.json`, tento soubor | `7bcfa8390b9bf625c0e2d1cca5e23a66ccad1dca` | Obnovit Punk Island 2003; dohledat úplný oficiální program 2004. |


| 2026-11-30 | Ověřena integrita Punk Island vol. 3: 21 účastí (19 doložených vystoupení, 2 pouze plánované), 2 lineup varianty, všechny band/source reference existují a všechny indexové cesty vedou na existující soubory. | `event_2004_pu.json`, `_index.json`, `_status.json` | `7bcfa8390b9bf625c0e2d1cca5e23a66ccad1dca` | Pokračovat ročníkem 2003. |


| 2026-11-30 | Punk Island vol. 2 (2003) uložen jako `event_2003_pu.json` se 14 unikátními účinkujícími ve třech doložených seznamech. Zachován rozpor data 18.–19. 7. vs. 25. 7. 2003 a rozlišené plánované / archivem kapely doložené účasti. Přidány profily Davová psychóza, Horkýže Slíže, Volant, Dritte Wahl a čtyři další účinkující s neznámými údaji null. | `event_2003_pu.json`, `band_*.json`, `source_*.json`, `venue_fu.json`, `_index.json`, `_status.json`, tento soubor | `9578300bc69f598bc959055f592da0110584640a` | Obnovit Punk Island 2002 a vyřešit otevřené rozpory. |


| 2026-11-30 | Ověřena integrita Punk Island vol. 2 (2003): 14 unikátních kapel, tři oddělené lineup variants, čtyři datové varianty, žádné chybějící band/source reference ani indexové cesty. | `event_2003_pu.json`, `_index.json`, `_status.json` | `9578300bc69f598bc959055f592da0110584640a` | Pokračovat ročníkem 2002; ponechat otevřený rozpor data 2003. |


| 2026-11-30 | Punk Island vol. 1 (2002) uložen jako `event_2002_pu.json`. Zóna A archiv potvrzuje datum 19. 7. 2002, Dobrohošť a tři jmenovité účinkující; historie Konfliktu dokládá celkem 26 kapel a 1300 návštěvníků. Neznámých 23 jmen a přesné venue zůstávají otevřené, bez odhadů. | `event_2002_pu.json`, `source_pu.json`, `_index.json`, `_status.json`, tento soubor | `2950bfc4f5a6d083b37cdb5b1e7b6cc1f132bd55` | Dohledat 23 chybějících jmen a pokračovat ověřováním ostatních ročníků. |


| 2026-11-30 | Ověřena integrita Punk Island vol. 1: 3 známé band keys, 3 zdroje, indexové cesty existují; celkový počet 26 kapel je uložen odděleně od jmenovitě známé části line-upu. | `event_2002_pu.json`, `_index.json`, `_status.json` | `2950bfc4f5a6d083b37cdb5b1e7b6cc1f132bd55` | Doplnit 23 neznámých účinkujících a pokračovat rekurzí do koncertní historie kapel. |


| 2026-11-30 | Přidán samostatný koncert DPH, Rozpor, Degradace, Bulbulators a Skampararas z 27. 3. 2004 v klubu Santa Fé, Nitra; The Analogs uloženi jako plánovaní a nahrazení. Založen historický venue záznam s doloženou ulicí Fraňa Mojtu a bez domýšlené adresy/GPS. Doplněny profily Degradace, Bulbulators a The Analogs. | `event_2004_dp.json`, `venue_sa.json`, `band_*.json`, `source_*.json`, `_index.json`, `_status.json`, tento soubor | `3097db1f4e92494a41f5f3303d2e1b76685d0e0a` | Pokračovat rekurzivní koncertní historií DPH, Rozpor a Degradace. |


| 2026-11-30 | Ověřena integrita koncertu 27. 3. 2004: 6 účastí včetně plánovaných The Analogs nahrazených Bulbulators, všechny band/source reference existují. Venue Santa Fé má doloženou ulici Fraňa Mojtu; adresa bez čísla a GPS null. | `event_2004_dp.json`, `venue_sa.json`, `_index.json`, `_status.json` | `3097db1f4e92494a41f5f3303d2e1b76685d0e0a` | Rozšířit koncertní historii DPH, Rozpor, Degradace a dalších kapel. |


| 2026-11-30 | Přidány koncerty No Choice + DPH (2. 9. 2006) a Rozpor + Incident (28. 10. 2006) v Collosseum Club, Košice. Založen venue profil s dvěma doloženými adresními variantami, webem a e-mailem. Doplněn profil Incident; No Choice zůstává neidentifikovaný a pending. | `event_2006_no.json`, `event_2006_ro.json`, `venue_co.json`, `band_in.json`, `band_no.json`, `source_*.json`, `_index.json`, `_status.json`, tento soubor | `a836af7878a00cf4910760bc80f2343777fef9bc` | Ověřit No Choice a pokračovat dalšími koncerty kapel. |


| 2026-11-30 | Ověřena integrita dvou koncertů 2006: oba event soubory odpovídají roku a dvoupísmennému prefixu názvu; všechny band/source reference existují. Collosseum Club má tři zdroje, dvě adresní varianty a všechny indexové cesty vedou na existující soubory. | `event_2006_no.json`, `event_2006_ro.json`, `venue_co.json`, `_index.json`, `_status.json` | `a836af7878a00cf4910760bc80f2343777fef9bc` | Pokračovat koncertní historií DPH, Rozpor a Incident. |


| 2026-11-30 | Přidán koncert Začiatok Konca, DPH a Godnoise z 1. 12. 2007 v Metroclubu, Šaľa. Doplněn profil Godnoise (Topoľčany, hardcore, vznik 2004) a historický venue záznam s webem, Facebookem, telefonem a e-mailem. Tři adresní varianty zůstaly nevyřešené, GPS null. | `event_2007_za.json`, `venue_me.json`, `band_go.json`, `source_*.json`, `_index.json`, `_status.json`, tento soubor | `a13637b06e98c1e42abcb9a2dcc4e6c5327f5a43` | Ověřit adresu Metroclubu a pokračovat dalšími koncerty. |


| 2026-11-30 | Ověřena integrita eventu Začiatok Konca, DPH, Godnoise: soubor `event_2007_za.json` odpovídá roku a prefixu; všechny band/source reference existují. Venue Metroclub má tři adresní varianty a čtyři zdroje, adresa pro rok 2007 zůstává otevřená. | `event_2007_za.json`, `venue_me.json`, `_index.json`, `_status.json` | `a13637b06e98c1e42abcb9a2dcc4e6c5327f5a43` | Pokračovat dalšími doloženými koncerty DPH, Godnoise a Začiatok Konca. |


| 2026-11-30 | Přidán koncert Rozpor, Vandali a DPH z 12. 1. 2008 ve 20:00 v Metro klubu, Šaľa. Doplněn profil Vandali: Svätý Jur, power-rock'n'roll, členové, alias Butt Spencer, Bandzone, web, Facebook a e-mail. Rozpor roku založení 2003/2004 zachován; web vandali.sk je nyní zaparkovaný. | `event_2008_ro.json`, `band_va.json`, `source_va.json`, `source_pu.json`, `_index.json`, `_status.json`, tento soubor | `3a62c4632f3ae85d7601d6d293aad51cc0cad2c0` | Pokračovat koncertní historií DPH, Rozpor a Vandali. |


| 2026-11-30 | Ověřena integrita eventu Rozpor, Vandali, DPH: event soubor odpovídá roku a prefixu, všechny tři band keys a všech pět source keys existují v indexu. Profil Vandali má čtyři profilové zdroje a všechny indexové cesty existují. | `event_2008_ro.json`, `band_va.json`, `_index.json`, `_status.json` | `3a62c4632f3ae85d7601d6d293aad51cc0cad2c0` | Pokračovat dalšími koncerty a ověřit Metroclub adresu. |


| 2026-11-30 | Do `event_2008_ro.json` přidán koncert Rozpor, Degustator a Drevotrieska z 11. 1. 2008 v Popradu; místo nebylo v archivu uvedeno. Doplněny profily Degustator (Svit, kontakty a sestava) a Drevotrieska X (Tatranská Štrba); spojení zkráceného názvu Drevotrieska zůstává pracovní. | `event_2008_ro.json`, `band_de.json`, `band_dr.json`, `source_de.json`, `source_dr.json`, `_index.json`, `_status.json`, tento soubor | `2c8e1889044c7b131d86b4ccc34ac6df0900dba2` | Dohledat venue v Popradu a pokračovat dalšími koncerty. |


| 2026-11-30 | Ověřena integrita obou položek v `event_2008_ro.json`: oba eventy sdílejí správný roční a dvoupísmenný prefix, všechny band/source reference existují. | `event_2008_ro.json`, `_index.json`, `_status.json` | `2c8e1889044c7b131d86b4ccc34ac6df0900dba2` | Dohledat venue v Popradu 11. 1. 2008 a pokračovat dalšími koncerty. |


| 2026-11-30 | Rozšířen profil Rozpor podle oficiální biografie a kontaktu; uloženo 24. 11. 2007 jeho 100. vystoupení v klubu Hopa na Kramároch. Hopa a pozdější Intergalaktická Obluda propojeny jako jedna fyzická lokalita s historickými názvy. U Punk Island 18. 7. 2008 potvrzeno skutečné, ale přerušené vystoupení Rozporu; status changed to `performed_partial`. | `band_ro.json`, `source_ro.json`, `venue_ho.json`, `event_2007_ro.json`, `event_2008_pu.json`, `_index.json`, `_status.json`, tento soubor | `a20b72115d5bb38680efc9b3a82cfcb1be2e7f2f` | Pokračovat historickými koncerty Rozporu z let 1999–2001. |


| 2026-11-30 | Ověřena integrita Rozpor 100. koncertu a Hopa: správné soubory a indexové cesty, všechny band/source reference existují. U Punk Island 2008 je status Rozporu `performed_partial` podložen oficiální biografií. | `event_2007_ro.json`, `venue_ho.json`, `event_2008_pu.json`, `band_ro.json`, `_index.json`, `_status.json` | `a20b72115d5bb38680efc9b3a82cfcb1be2e7f2f` | Pokračovat koncerty Rozporu z let 1999–2001. |


| 2026-11-30 | Z oficiální biografie Rozporu založeny tři historické koncerty: 2. 10. 1999 Pionierska, 26. 11. 1999 DK Dúbravka a 30. 6. 2001 Garáže pod Prístavným mostom. Založeny tři venue záznamy a čtyři kapelní profily pro Postoi, Úkryt, Menzes a P.P.; jejich samostatná identita zůstává k ověření. Garážový komplex Pionierska je zařazen do `venue_ga.json` podle názvu „Garážový“. | `event_1999_ro.json`, `event_2001_ro.json`, `venue_ga.json`, `venue_dk.json`, `band_*.json`, `source_*.json`, `_index.json`, `_status.json`, tento soubor | `51c41f38d941f0e39212bb3a8aa20c33ebd58135`; opravy `dd5da23861281c8f850e15e689325714d0004f74`, `9517e3e05026ff26c77b07de0bfd226643c78e56` | Ověřit čtyři kapely a pokračovat historií Rozporu. |


| 2026-11-30 | Ověřena integrita tří koncertů Rozporu z let 1999 a 2001: správné event soubory a prefixy, názvy kapel v lineup variants opraveny, všechny band/source reference existují. Pionierska garage venue správně zařazena do `venue_ga.json` podle názvu „Garážový komplex“. | `event_1999_ro.json`, `event_2001_ro.json`, `venue_ga.json`, `venue_dk.json`, `_index.json` | `51c41f38d941f0e39212bb3a8aa20c33ebd58135` + opravy | Dohledat samostatné profily Postoi, Úkryt, Menzes a P.P. a pokračovat koncertní historií. |


| 2026-11-30 | Doplněny profily Postoi, Úkryt a P.P. podle oficiální biografie Rozporu a dobového reportu Real Enemy. Postoi propojeno s kompilací Punk Rock Made in Slovakia vol. 3 (2002); Úkryt s aliasem Odtál Potál a členem Rumun; P.P. se zakladateli Gubo a Blejco. Menzes zůstává neověřen a není sloučen s pozdější kapelou stejného jména. | `band_po.json`, `band_uk.json`, `band_pp.json`, `source_po.json`, `source_re.json`, `source_ro.json`, `_index.json`, `_status.json`, tento soubor | `ea61db023704f9f4fccd8c572ebd79a773bb5589` | Ověřit Menzes a pokračovat bratislavskou Oi! scénou. |


| 2026-11-30 | Ověřena integrita profilů Postoi, Úkryt a P.P.: všechny profilové source keys a indexové cesty existují. Postoi má tři zdroje, Úkryt a P.P. po dvou. | `band_po.json`, `band_uk.json`, `band_pp.json`, `source_*.json`, `_index.json` | `ea61db023704f9f4fccd8c572ebd79a773bb5589` | Ověřit Menzes; pokračovat bratislavskou Oi! scénou. |


| 2026-11-30 | Přidán koncert Los Fastidios + Stanaz z 5. 10. 2006 v Collosseum, Košice. Tí z Lode jsou v programu přeškrtnutí a vedeni jako cancelled. Doplněn profil Stanaz (Bratislava, vznik 2002, vazba na Úkryt a Postoi) a zahraniční profil Los Fastidios (Verona, vznik 1991, oficiální web a sociální profily). | `event_2006_lo.json`, `band_st.json`, `band_lo.json`, `band_ti.json`, `source_*.json`, `_index.json`, `_status.json`, tento soubor | `18662a388e7e4a033f6e3904f553aa7210864a8d` | Pokračovat koncertní historií Stanaz, Postoi a Úkrytu. |


| 2026-11-30 | Ověřena integrita eventu Los Fastidios + Stanaz: správný soubor `event_2006_lo.json`, všechny tři band keys a zdroje existují. Tí z Lode jsou vedeny jako cancelled podle přeškrtnuté položky v PUNKGEN archivu. | `event_2006_lo.json`, `band_st.json`, `band_lo.json`, `band_ti.json`, `_index.json` | `18662a388e7e4a033f6e3904f553aa7210864a8d` | Pokračovat koncertní historií Stanaz, Postoi a Úkrytu. |


| 2026-11-30 | Přidán koncert Incident, DPH, Rozpor a Fatal Error z 9. 12. 2005 v klubu Global, Trenčianska Teplá. Založen historický venue záznam; Kamnapivo spojuje lokalitu s pozdější Sokolovňou club na ulici Športovcov. Přesná adresa a GPS zůstávají null. | `event_2005_in.json`, `venue_gl.json`, `source_pu.json`, `source_gl.json`, `_index.json`, `_status.json`, tento soubor | `27b46645ad95ff3a37cfb6ab3ee8c4455687a422` | Pokračovat koncertní historií Incidentu, DPH a Rozporu. |


| 2026-11-30 | Ověřena integrita eventu Incident, DPH, Rozpor, Fatal Error: správný roční a dvoupísmenný prefix, všechny band/source reference existují. Venue Global má doloženou návaznost na pozdější Sokolovňu club; adresa zůstává bez čísla a GPS null. | `event_2005_in.json`, `venue_gl.json`, `_index.json`, `_status.json` | `27b46645ad95ff3a37cfb6ab3ee8c4455687a422` | Pokračovat dalšími koncerty Incidentu, DPH a Rozporu. |


| 2026-11-30 | Přidán koncert Začiatok Konca, Tí z Lode, DPH, Stanaz a Mínusová stabilita z 3. 12. 2005 v 18:00 v klubu Hlava 22, Bratislava. Založen historický venue záznam bez nedoložené adresy a základní profil Mínusové stability. | `event_2005_za.json`, `venue_ha.json`, `band_mi.json`, `_index.json`, `_status.json`, tento soubor | `9f3a216e2369bdf0a089c7c610f5ad3ac507b6bb` | Dohledat adresu Hlava 22 a profil Mínusové stability. |


| 2026-11-30 | Ověřena integrita eventu Hlava 22: správný soubor `event_2005_za.json`, všech pět band keys a source key existují. Venue Hlava 22 má pouze doložený název a město; adresa a GPS zůstávají null. | `event_2005_za.json`, `venue_ha.json`, `band_mi.json`, `_index.json` | `9f3a216e2369bdf0a089c7c610f5ad3ac507b6bb` | Dohledat adresu Hlava 22 a profil Mínusové stability. |


| 2026-11-30 | Obnovena větev The Fialky 2026. Doplněny profily The Fialky a SPS z oficiálních profilů a kontaktních zdrojů. Uloženo oficiální oznámení turné God Save The Punk II se 12 zastávkami a 11 fyzickými místy jako zdroj propojení; event záznamy se v této větvi nezakládají. | `band_th.json`, `band_sp.json`, `source_th.json`, `source_sp.json`, `_index.json`, `_status.json`, tento soubor | `bed714edf8f00ef2843f55fec47b0c5ffda7030d` | Ověřit a doplnit profily 11 pořadatelských míst turné. |


| 2026-11-30 | Založeno 11 samostatných venue profilů pro všechna fyzická místa podzimního turné God Save The Punk II. Doplněny ověřené adresy, kontakty a oficiální weby tam, kde byly doloženy. KD Vltava má adresu null; u Bílej Medvěd zůstává otevřeno rozlišení haly a pubu. | `venue_*.json`, `source_*.json`, `_index.json`, `_status.json`, tento soubor | `329e3a345a5b0cf33bd5686b37f337fd462b5508` | Vyřešit KD Vltava a Bílej Medvěd; pokračovat dalšími kapelami a pořadateli. |


| 2026-11-30 | Rozšířena větev The Fialky 2026 o dvě další festivalová místa z oficiálního koncertního archivu: Camping Rybníky Opatovce a Staré koupaliště v Říčanech/Radošovicích. Obě místa mají samostatné záznamy; adresy a GPS zůstaly null, protože nebyly spolehlivě doloženy. | `venue_ca.json`, `venue_st.json`, `source_ca.json`, `source_st.json`, `_index.json`, `_status.json`, tento soubor | `282cbfba410c97c7cafd489852eef521ebf23f9e` | Deduplikovat a doplňovat kapely z line-upů Punkáči deťom a Starák Fest. |

## Výzkumná větev Staré Pušky / Stará Puška (2026-11-30)

- **Nová aktivní větev:** Staré Pušky a samostatný sólový projekt Stará Puška (Petr „Sydney“ Matěj). Tyto entity jsou oddělené.
- **Staré Pušky:** oficiální profil potvrzuje vznik koncem roku 2010, členy Petr „Sydney“ Matěj, Martin „Bart“ Hájek, Stanislav Hanák a Zdeněk „Špony“ Šponar. Vazby na Degradaci, Proti směru a Naarden jsou výslovně uvedeny v oficiální historii.
- **Stará Puška:** samostatný sólový projekt Sydneyho; oficiální web a Český rozhlas potvrzují, že jde o komornější podobu odvozenou od Starých pušek. Nezaměňovat názvy ani záznamy.
- **Koncertní archiv:** Bandzone archiv Starých pušek má ročníkové odkazy 2010–2026; prohledán rok 2011 a otevřeny detaily koncertů. Objeveny další názvy kapel z různých samostatných akcí: Agata, Vaudeville, Thunderbirds, Nežfaleš, Neslyšící děti, FLZ, SPZ 06-05, Žblept, The Adicts, The Lulkers, Eddie and the Hot Rods, Uhol Dopadu, Stoners of Apocalypse, Fishface, The Kľemones, Kaktus, Zhoda Náhod, Zašitá Diera, The 77, Fight4Life, Divalence, One United, Zotrwačnosť, Sistem Erorr, TZB – To Zas Bude, SPS, Konflikt, Kohout plaší smrt, The Fialky, Muerti, Degradace a Cirguz. Část již v indexu existuje; další deduplikace a profily čekají.
- **Staré pušky festival 2026:** městský přehled uvádí 10.–11. 7. 2026 na Hlučínském jezeře a jmenuje The Fialky, Houba, Bratislavské dievčatá, Volant, E!E, Daffy & The Rafters, Priak a Springless; stránka uvádí příklady, nikoli úplný line-up.
- **Uložené entity:** band-starepusky, band-starapuska; zdroje source-starepusky-official-profile, source-starepusky-bandzone-concert-archive, source-starepusky-festival-2026-lineup, source-stara-puska-official-profile, source-stara-puska-cesky-rozhlas.
- **Další krok:** projít všechny ročníky Bandzone 2010–2026 a přímé detaily koncertů; deduplikovat účinkující proti indexu; dohledat zejména Naarden, Proti směru a nově objevené CZ/SK kapely. Poté rozšířit jejich koncertní historii a fyzická místa až do hloubky 10 hran.
- **Produkční import:** zakázán.

## Pokračování Staré Pušky – koncertní archiv 2013 (2026-11-30)

- Prošel jsem archiv 2013 a otevřel detaily pěti koncertů/festivalů. Roky 2012 a 2014–2019 mají v Bandzone ročníkové odkazy, ale načtené stránky v tomto běhu zobrazily pouze profil kapely bez seznamu koncertů; tento technický výsledek není důkazem, že se v daných letech nehrálo.
- Nové kapely uložené jako samostatné profily: The Wilderness (SK, Trnava), Black And Blue (CZ, Frýdek-Místek; konec činnosti 2019), Búrka (SK, Zvolen), Minimálna Trvanlivosť Dúbravy (SK, Dúbravy), Žádnej Stres (CZ, Třemošnice), Aft (CZ, Jihlava) a Mad Pigs (CZ, Brno).
- Další kandidáti z otevřených line-upů: Paramones; dále festivalové sestavy Nežfaleš, The Fialky, Houba, Zóna A, Slobodná Európa, Odpad, Zatrest, Grobiani, Dáša Fon Fľaša, Žádnej Stres, Aft, Mad Pigs, Argies, Ilegality, Začiatok Konca a Boy. Existující profily se nepřidávají znovu.
- Přímé stránky: 2. 2. 2013 Staré Pušky v Motobare (The Wilderness, Paramones, Zotrwačnosť); 31. 5. 2013 KlubART (Black And Blue); 8. 6. 2013 Jihlava's Not Dead Fest 3 (Žádnej Stres, Aft, Mad Pigs a další); 30. 8. 2013 Agatovica fest (Nežfaleš, The Fialky, Zóna A, Slobodná Európa, Odpad, Degradace, Zatrest, Grobiani, Dáša Fon Fľaša); 6. 9. 2013 Banská Bystrica (Zhoda Náhod, Búrka, Minimálna Trvanlivosť Dúbravy).
- Nové soubory: band_st.json, source_st.json, _index.json, _status.json a tento checkpoint.
- Další krok: dohledat samostatnou historii kapely Naarden a Proti směru, poté procházet starší a novější koncertní archivy Starých pušek mimo Bandzone. U nových kapel pokračovat v deduplikaci a rozšiřování koncertní sítě do hloubky 10 hran.

## Proti směru – samostatný profil (2026-11-30)

- Založen samostatný profil kapely Proti směru: Opava, ČR, vznik 2001, punk rock / melodický Oi-punk / streetpunk. Uložena současná sestava a veřejný kontakt z oficiálního webu.
- Proti směru je výslovně uvedena v historii Starých pušek jako jeden z jejich hudebních základů; baskytarista a zpěvák Bárt byl u zrodu Starých pušek.
- Samostatná identita kapely Naarden zatím nebyla nalezena. Jméno je doloženo pouze jako jesenická kapela v rodokmenu Starých pušek; nezakládat profil bez dalšího zdroje.
- Uložené entity: band-protismeru; zdroje source-protismeru-official, source-protismeru-csmusic a source-protismeru-real-enemy-interview.

## Rozpor roku vzniku Starých pušek (2026-11-30)

- Zjištěn a uložen rozpor: oficiální web kapely uvádí počátek historie na konci roku 2010; Bandzone zmiňuje ústní zmínku kolem roku 2005 a tvorbu materiálu na přelomu 2009/10; CS MUSIC a Mighty Sounds uvádějí vznik v roce 2005.
- Pole formed u band-starepusky proto vráceno na null, dokud nebude rozpor vyřešen. Všechny varianty jsou zachovány v samostatných zdrojích.
- Přidány zdroje source-starepusky-csmusic a source-starepusky-mightysounds.


## Proti směru – obrácené rozšíření koncertní sítě (2026-11-30)

- Samostatný profil Proti směru byl již založen; nyní byla doplněna vazba na koncertní archiv Bandzone. Profil uvádí 178 koncertních položek a ročníkové archivy 2007–2026. Archivní seznam je rozcestník, nikoli sám o sobě důkaz skutečného odehrání.
- Přidán zdroj `source-protismeru-bandzone-archive` do `source_pr.json` a připojen k profilu `band-protismeru`.
- Z přímých detailů Bandzone uloženy tři samostatné eventy:
  - 9. 1. 2026 – BOYS ARE BACK IN TOWN, Lidový dům Opava; Proti Směru, Staré Pušky, Degradace.
  - 16. 5. 2026 – Proti Směru a Štamgasti v Nové Korzo, Ružomberok; uveden čas 20:00 a adresa Panská 1, 034 01.
  - 27.–29. 8. 2026 – PUNKÁČI DEŤOM, Kemping Opatovce; Proti Směru je uvedena v částečném výpisu programu.
- Založeno místo Lidový dům Opava (adresa ponechána null) a Nové Korzo v Ružomberku (adresa převzata z detailu koncertu). Přidán minimální profil Štamgasti; město, země, žánr a identita zůstávají null, dokud nebudou ověřeny.
- Eventy jsou vedeny jako `unknown` z hlediska skutečného odehrání; Bandzone detail dokládá zveřejněný program, nikoli nezávislé potvrzení realizace. Všechny nové záznamy zůstávají pending.
- Uloženo do `event_2026_bo.json`, `event_2026_pr.json`, `event_2026_pu.json`, `band_st.json`, `venue_li.json`, `venue_no.json`, `source_bo.json`, `source_pr.json`, `source_pu.json`, `_index.json`, `_status.json`.
- Další krok: zpracovat jednotlivé detaily turné Starých Pušek 2022, kde se Proti Směru objevuje jako host, a paralelně ověřit koncerty z archivů The Fialky 2008–2009. Poté pokračovat ročníkovými archivy Proti Směru 2007–2013. Neopakovat již zapsané tři eventy.
- Produkční import: zakázán.


## Proti směru – turné Starých Pušek „JAK POSTARU TOUR“ (2022)

- Prošel jsem archiv Starých Pušek pro rok 2022 a otevřel všech 12 detailů zastávek, kde je Proti Směru uvedeno jako host. Samostatný koncert Starých Pušek 10. 9. 2022 v Opavě, u něhož je výslovně uvedeno „bez Proti Směru“, nebyl do této větve přidán.
- Uloženo 12 eventů do `event_2022_st.json`: 25. 2. Jindřichův Hradec (Lucky Pery), 11. 3. Bratislava (Randal Club), 12. 3. Žilina (Smer Music Bar), 8. 4. Praha (Rock Café), 9. 4. Roudnice nad Labem (Music Bar Renda), 7. 5. Jeseník (Klub Mlýnice), 19. 8. Volyně (Summer Punk Párty; přesné venue není uvedeno), 23. 9. Uherské Hradiště (Mír), 24. 9. Hradec Králové (Country Club Lucie), 22. 10. Brno (Melodka), 12. 11. Plzeň (Divadlo pod lampou) a 2. 12. Ostrava (Barrák).
- Založeno devět samostatných venue záznamů pro nová fyzická místa; Rock Café a Barrák byly propojeny na již existující venue. U Melodky je evidována konkrétní lokace Kounicova 685/20 pro rok 2022; automatické sloučení s jiným pozdějším působištěm se neprovádí. U Summer Punk Párty zůstává venue null, protože detail uvádí pouze festival a město Volyně.
- Přidán profil Louty (Roudnice nad Labem, punk-rock) podle samostatného Bandzone profilu; účast na koncertě 9. 4. 2022 je tak propojena s identitou kapely.
- Každá zastávka má samostatný přímý zdroj `source-jak-postaru-tour-2022-...` v `source_ja.json`. Všechny účasti jsou vedeny jako `listed` a eventy jako `unknown`; detailní stránka dokládá zveřejněný line-up, ne nezávislé skutečné odehrání.
- Zapsáno do `event_2022_st.json`, `band_lo.json`, `source_lo.json`, `source_ja.json`, devíti souborů `venue_*.json`, `_index.json`, `_status.json` a tohoto checkpointu.
- Další krok: dohledat reporty, fotografie a kapelní archivy k potvrzení skutečného odehrání; následně projít ročníkové koncertní archivy Proti Směru 2007–2013 a společné koncerty s The Fialky 2008–2009. Neopakovat 12 uložených eventů.
- Produkční import: zakázán.


## Rekurzivní výzkum turné CZ/SK kapel (2026-11-30)

- Rozsah první kontroly: Vision Days, SPS, Driák, Houba, Plexis, NVÚ a související kapely nalezené v existujícím seedu.
- Založen jediný centrální soubor `tour.json` se dvěma potvrzenými záznamy:
  - `tour-jak-postaru-2022` – JAK POSTARU TOUR 2022, 12 eventů Starých Pušek s hostujícím Proti Směru. Všechny eventy již byly v `event_2022_st.json`; nově pouze propojeny.
  - `tour-god-save-the-punk-ii-2026` – God Save The Punk II. 2026, 12 zastávek SPS + The Fialky. Nově založeny samostatné eventy v `event_2026_sp.json`; venues již existovaly. Oficiální oznámení The Fialky potvrzuje data a místa. Stav skutečného odehrání je ponechán `unknown`, účasti `listed`.
- Do indexu přidáno 12 event ID, 2 tour ID a 2 nové source ID. Counts: 83 eventů, 277 zdrojů, 2 turné.
- Nové zdroje: `source-sps-official-news-archive` (oficiální novinky SPS) a `source-visiondays-tour-calendar` (oficiální koncertní kalendář Vision Days). Aktualizovány profily SPS, The Fialky a Vision Days a poznámka oficiálního zdroje The Fialky.
- Další ověřené kandidáty na turné, které zatím nemají kompletní eventovou sadu v seedu:
  - SPS + The Fialky – God Save The Punk 2024 (oficiální SPS archiv a Bandzone koncertní archiv).
  - SPS – Punk & Film Turné 2025; oficiální SPS novinky uvádějí jarní i podzimní část, detail Melodky výslovně uvádí 12 jarních koncertů. Ověřit rozsah a zda evidovat jednu tour nebo samostatné části.
  - SPS + Totální nasazení – POPRVÝ SPOLU TOUR 2024; dohledány listopadové zastávky 22., 23., 29. a 30. 11.
  - Vision Days + Driák – Ať je na co vzpomínat Tour od 27. 11. 2026; oficiální kalendář uvádí také 28. 11. a 4., 11., 12., 18. a 19. 12. 2026. Z dřívějších eventů je doložen pouze 27. 11.; ostatní zastávky je nutné založit po ověření venue a detailů.
  - Vision Days + Totální nasazení – oficiální kalendář uvádí společné turné od 12. 2. do 2. 4. 2027; eventy zatím nejsou v seedu.
- Houba: oficiální kalendář 2026 uvádí jednotlivé koncerty včetně „Svět sám pro sebe ´26“ a afterparty, ale z otevřeného zdroje nevyplývá samostatné pojmenované turné.
- Plexis a NVÚ: v prvním průchodu nebyl nalezen spolehlivý důkaz konkrétního turné; pokračovat přes jejich archivy a zdroje, nikoli odvozovat turné ze společných vystoupení.
- Další krok: zpracovat eventy a tour záznamy pro výše uvedené potvrzené kandidáty, počínaje Ať je na co vzpomínat Tour a SPS Punk & Film 2025; poté pokračovat v koncertních archivech dalších kapel do hloubky 10 hran.
- Produkční import: zakázán.


## Oficiální web Houby – rekurzivní koncertní síť (2026-11-30)

- Ověřen primární web `https://www.houba.info/`; oficiální biografie uvádí vznik v roce 1995 v Ústí nad Labem na troskách SRPŠ, punkrockový žánr a historii spolupráce s Punk Floid a Leniwiec.
- Oficiální koncertní archiv má ročníky 1996–2027, s detailními stránkami koncertů a odkazy na další koncerty v konkrétních místech. Je to hlavní zdroj pro doplňování eventů, venue a kapel.
- Založeny source záznamy v `source_ho.json`: oficiální biografie, koncertní archiv, jarní série s Vision Days 2026, podzimní koncertní plán s Nežfaleš/Jet8, explicitní Turné s Nežfaleš a archiv 2024 s Houba/Volant Tour a Houba/Punk Floid Tour.
- Doplněn profil `band-houba`: CZ, Ústí nad Labem, punk rock, vznik 1995, oficiální web a vazby na nové zdroje.
- Připojeny oficiální zdroje k existujícím eventům 18. 4. 2026 Nová Role a zastávkám 6.–7. 11. 2026, kde se překrývají s již uloženými akcemi.
- Výzkumné nálezy turné:
  - 2024: oficiální archiv explicitně uvádí Houba/Volant Tour (23. 2. Praha Vagon, 9. 3. Opava Art, 16. 3. České Budějovice Fabrika, 19. 4. Děčín Garage Noir a další zastávky čekají na průchod ročníku) a Houba/Punk Floid Tour (8. 3. Uherské Hradiště Mír). Nezakládám zatím tour záznamy, dokud nebude ověřen úplný seznam a stávající eventy.
  - 2026: článek „Jaro s Vision Days a dalšími“ uvádí 8 společných koncertů (20. 3. Klatovy, 21. 3. Brno, 10. 4. České Budějovice, 11. 4. Ostrava, 17. 4. Odolena Voda, 18. 4. Nová Role, 24. 4. Uherské Hradiště, 25. 4. Praha). Jde o společnou sérii; článek ji nejmenuje jako samostatné turné, proto se tour záznam nezakládá bez dalšího důkazu.
  - 2026: podzimní plán s Nežfaleš, Jet8 a dalšími uvádí 12 dat/míst, line-up se mění podle zastávky; evidovat samostatné akce, nikoli automaticky jednu tour.
  - 2026: článek z 28. 10. výslovně používá název „Turné s Nežfaleš“ a potvrzuje 6. 11. Znojmo Gogo a 7. 11. Praha Rock Café (+ Supertesla). Ověřit, zda je to pokračování širší podzimní série.
- Další krok: projít všechny detaily ročníků 2024 a 2026, doplnit chybějící eventy a venue, následně 2019–2021 (včetně doloženého turné s The Fialky v roce 2019 a náhradních termínů 2021) a ročníky 2008–2018. U každé akce vytěžit všechny kapely a ověřit historické názvy/adresy míst. Produkční import zakázán.


### Doplnění Houba – jarní koncerty 2026

- Z oficiálních detailů koncertů byly nově založeny samostatné eventy: 20. 3. Klatovy – Falcon klub; 21. 3. Brno – První patro; 10. 4. České Budějovice – mcFABRIKA; 11. 4. Ostrava – Barrák; 17. 4. Odolena Voda – KD; 24. 4. Uherské Hradiště – Mír; 25. 4. Praha – Číro fest / Modrá Vopice.
- 18. 4. Nová Role již existovalo jako event a bylo doplněno o zdroj oficiálního oznámení Houby.
- Založeny dvě nové venue: Falcon klub Klatovy a KD Odolena Voda. Adresy nebyly dohledány a zůstávají null. U Odolena Voda je rozpor: koncertní detail uvádí KD, starší souhrnný článek Santa; vyžaduje kontrolu.
- Každá nová zastávka má samostatný source z oficiální detailní stránky a odkaz na společný jarní přehled. Účasti jsou `listed`, event_status `unknown`, line-up `partial`.
- Série s Vision Days není vložena do `tour.json`, protože oficiální zdroj ji označuje jako jarní koncerty, nikoli výslovně jako pojmenované turné.


### Další ověřené turné a archivní zdroje Houby

- 2024: oficiální článek „Tour s Volantama jede, pokračujeme Moravou a Slezskem“ z 26. 2. 2024 vypisuje osm termínů: 8. 3. Uherské Hradiště Mír; 9. 3. Opava Art; 15. 3. Litoměřice Baronka; 16. 3. České Budějovice Fabrika; 30. 3. Police nad Metují Pellyho domy; 19. 4. Děčín Garage Noir; 20. 4. Praha Čírofest; 20. 4. Kralupy nad Vltavou Kréta. Detail 8. 3. ale výslovně označuje samostatné Houba/Punk Floid Tour '24; ostatní potvrzené detaily nesou Houba/Volant Tour '24. Nezaměňovat dvě souběžné tour.
- 2024: detail 23. 2. Praha Vagon navíc explicitně uvádí Houba/Volant Tour '24; detail 9. 3. Opava, 16. 3. České Budějovice, 30. 3. Police a 19. 4. Děčín potvrzují stejné turné. Úplná eventová sada a venue záznamy budou zpracovány samostatně.
- 2010: oficiální archiv odehraných koncertů obsahuje Podzim Tour 2010 s účastmi Punk Floid, NVÚ, Totálního nasazení, Pipes and Pints a dalšími. Jde o výborný zdroj pro ověřené odehrání, line-upy a historická místa.
- 2027: oficiální detail 20. 11. Ostrava Barrák uvádí „Houba/Punk Floid Tour 2027“. Zatím je doložen pouze tento jeden termín; hledat další zastávky, než bude tour zařazena do `tour.json`.
- Historická biografie Houby navíc zmiňuje turné „U Šílena Tour 2007“, „Ničeho nelitujem tour 2019“, společné turné s The Fialky 2019 a náhradní tour na podzim 2021, a také turné s Punk Floid v roce 2010. Tyto větve jsou zařazeny do navazujícího výzkumu.


### Rozšíření sítě kapel Houba – 2026-11-30

- Z oficiálních koncertních oznámení Houby založeno 7 minimálních profilů: SRPŠ (historický předchůdce), JET8, Supertesla, Tom77, Bermudskej kvádr, Takhle vole a Sex Deviants. Profily jsou pending, bez domýšlení země, města, žánru nebo dalších údajů; zdroje dokládají pouze názvy a vazbu na koncertní oznámení / biografii.
- Houba 2026 jarní eventy a nové venue jsou uloženy: 7 nových eventů, 2 nová místa; společně s již existujícím eventem 18. 4. je pokryto všech osm termínů jarní série.
- Aktuální kontrolované počty podle indexu: kapely 246, eventy 96, venue 70, zdroje 301, turné 3. Počty v `_status.json` byly synchronizovány s `_index.json`.
- Další zásadní kandidáti z oficiální biografie: U Šílena Tour 2007; turné s Punk Floid v roce 2010 a archivem doložené Podzim Tour 2010 (Punk Floid, NVÚ, Totální nasazení, Pipes and Pints); Ničeho nelitujem tour 2019; společné turné s The Fialky v roce 2019 a náhradní turné na podzim 2021; turné se Supertesla v roce 2023; Houba/Volant Tour 2024; Houba/Punk Floid Tour 2024; Houba/Punk Floid Tour 2027.


### Založení Houba/Volant Tour '24 – 2026-11-30

- Oficiální detail Houby jednoznačně pojmenovává turné jako **Houba/Volant Tour '24**. Zpracováno 7 samostatných eventů: 23. 2. Praha – Vagon; 9. 3. Opava – Art; 16. 3. České Budějovice – Fabrika; 30. 3. Police nad Metují – Pellyho domy; 19. 4. Děčín – Garage Noir; 20. 4. Praha – Modrá Vopice / Číro fest; 20. 4. Kralupy nad Vltavou – Kréta.
- Všech 7 eventů je uloženo v `event_2024_ho.json`, má samostatný oficiální zdroj a vazby na Houba + Volant. Turné je založeno v `tour.json` a odkazuje na všech 7 event ID v chronologickém pořadí.
- Hosté: Bez šance (Praha 23. 2., Opava 9. 3., ČB 16. 3.); Police nad Metují uvádí výroční koncert „10 let Bez šance“; Kralupy uvádějí Družba a Blank Out a další. Družba byla založena jako minimální pending profil, Blank Out a Bez šance již existovaly. U Děčína a Číro festu detail další hosty neuvádí.
- Nově doplněna místa Art (Opava), Baronka music club (Litoměřice – související koncert 15. 3. s V.T. Marvin, nikoli zastávka Volant tour), Pellyho domy (Police nad Metují), Garage Noir (Děčín) a Kréta (Kralupy). Existující místa Vagon, Fabrika a Modrá Vopice byla znovupoužita.
- Důležitá deduplikace: 8. 3. Uherské Hradiště – Mír je oficiálně vedeno jako Houba/Punk Floid Tour '24, nikoli Houba/Volant Tour; 15. 3. Litoměřice – Baronka je Houba/V.T. Marvin + Až naprší a uschne. Ani jeden event proto není vložen do Houba/Volant Tour. Článek z 26. 2. uvádí 8 termínů včetně těchto dvou; detailní stránky a oficiální archiv ukazují, že je nutné je rozlišit.
- U 19. 4. Děčín je URL slug chybně datován `20240412`, ale detail stránky uvádí datum 19. 4. 2024; seed používá datum podle obsahu detailu. U Kréty a Číro festu je line-up částečný, protože detail neuvádí úplný seznam kapel. Event status zůstává unknown, účasti listed.
- Otevřené pokračování: ověřit adresy nově založených míst, doplnit úplné line-upy Číro festu a Kréty, ověřit další termíny a případné reporty skutečného odehrání. Produkční import nebyl proveden.


### Houba/Volant Tour '24 – doplnění kapel a venue (2026-11-30)

- Rozšířen profil Volantu: potvrzen pardubický původ, punkrockový žánr, charakteristický saxofon a doplněn oficiální archiv odehraných koncertů `https://www.volant.cz/html/archiv.php?rok=&ukaz=koncerty`. Archiv uvádí 23. 2. 2024 Praha – Vagon + Houba; 9. 3. Opava – Art club + Houba; 16. 3. České Budějovice – Fabrika + Houba; 30. 3. Police nad Metují – Pellyho domy + Houba, Bez šance a další; 19. 4. Praha – Modrá Vopice / Číro fest (Volant od 19:00) a samostatně 19. 4. Děčín – Garáž + Houba. Rozpor s jinými archivními položkami (zejména 20. 4. Praha/Kralupy) zůstává otevřený a nesmí se automaticky sjednocovat.
- Rozšířen profil Bez Šance: česká punková kapela z Police nad Metují, vznik 2014; doplněna čtveřice Ondřej Hornych, Petr Samuel Zuda, Jan Dostál a Petr Michal (od 2023) včetně nástrojů. Bandzone uvádí první koncert 3. 10. 2014 v Polici nad Metují a historii bývalých členů.
- Rozšířen profil Blank Out: česká punková kapela z Kolína, vznik 2011; Kolínský deník dokládá pořadatelství Garage Fest a návrat festivalu v roce 2025 do skutečných garáží. Název profilu normalizován na „Blank Out“.
- Doplněna venue: Pellyho domy – Masarykovo náměstí 75, 549 54 Police nad Metují, web pellyhodomy.cz, telefon a e-mail; provozovatelem je město. Garage Noir – Podmokelská 24, Děčín IV, v budově kina Sněžník; doplněn městský kontakt a web. Baronka – Lidická 72/14, 412 01 Litoměřice, oficiální web a kapacita 150. Klub Kréta – 28. října, 278 01 Kralupy nad Vltavou; přesné číslo popisné neověřeno. Vagon – Národní 25, 110 00 Praha 1, Palác Metro, oficiální web a kontakty. Art zpřesněno na Art club podle archivu Volantu, adresa zatím neověřena.
- Založeny zdrojové soubory `source_ve.json` a `source_bl.json`; doplněn `source-volant-concert-archive`. Index a počty synchronizovány.
- Aktuální počty: 247 kapel, 103 eventů, 75 míst, 319 zdrojů, 4 turné. Žádný produkční import.
- Další výzkum prioritně: ověřit úplné identity a adresy Art club Opava a Garage Noir / starší Garáž v Děčíně; dohledat identitu kapely Družba; zkontrolovat Blank Out další koncerty a profily; vyřešit datum/venue konflikt 19.–20. 4. 2024 v Praze a Kralupech podle originálních detailů Houby a Volantu. Pokračovat v rozšiřování dalších kapel a klubů z koncertního archivu Volantu 2024.

- Dodatečně ověřen Klub Art v Opavě: adresa Ostrožná 236/46, 746 01 Opava; suterén Obecního domu, vstup z Beethovenovy ulice; provozovatel Opavská kulturní organizace, web oko-opava.cz, kontakt obecni.dum@oko-opava.cz a telefon +420 734 518 907. Kapacita se mění podle uspořádání (50/80/150), proto není uložena jako jedno číslo. Zdroj přidán do `source_ve.json` a indexu.
- U eventu Číro fest v Modré Vopici ponechán datum 20. 4. podle detailu Houby; oficiální archiv Volantu uvádí 19. 4. a čas Volantu 19:00. Rozpor je výslovně zaznamenán v eventu a zdrojích, nikoli svévolně opraven.
- Ověření referencí po aktualizaci: všechny source vazby u rozšířených profilů a eventů mají odpovídající položku v indexu. Počty po doplnění Art: 247 kapel, 103 eventů, 75 míst, 320 zdrojů, 4 turné.

- Identifikována a doplněna kapela Družba z Kralup nad Vltavou: český punk/punk-rock, vznik doložen od roku 2000, Bandzone profil potvrzuje Kralupy, e-mail druzba@email.cz, odkaz na oficiální web a nahrávky 2004/2007/2016. Záznam je nyní prioritní CZ punk; aktuální aktivita není samostatně potvrzena. Přidán zdroj Punk.cz a Bandzone do `source_dr.json`.
- Volant: doplněna oficiální aktuální sestava z kontaktní stránky – Pavel Milichovský, Jan Vlasatík, Hanzi Hlubocký, Václav Novotný, Zdeněk Mašek; stálí hosté Zbyněk Bosák a Veronika Chládková. Doplněn veřejný telefon +420 603 958 496 a zdroj do `source_vo.json`.
- Po doplnění Družby a členů Volantu aktualizován index a počty: 247 kapel, 103 eventů, 75 míst, 323 zdrojů, 4 turné.

- Klub Kréta v Kralupech nad Vltavou byl dále zpřesněn: městský zápis z 8. 3. 2011 uvádí restauraci Kréta, čp. 106, v ulici 28. října; záznam venue nyní používá adresu 28. října 106, 278 01. Historické koncertní zdroje dokládají užívání prostoru jako music klub Kréta nejpozději v březnu 2009. Není zatím potvrzeno, zda šlo po celou dobu o totožný provozní klub.
- Družba: doplněna historie z Punk.cz – původní přezdívky Fešo a Balkán (kytary), Gríša (baskytara), později Vašoc po odchodu Balkána; první demo Poslední punker (2004). Plná jména členů nejsou doložena a nebyla domýšlena. Zdroje Družby jsou uloženy do existujícího agregovaného souboru `source_dr.json` společně s dalšími D-zdroji.
- Po synchronizaci indexu/statusu: 247 kapel, 103 eventů, 75 míst, 324 zdrojů, 4 turné.


## Volant – rekurzivní síť koncertů 2026 (2026-11-30)

- Načten oficiální archiv `https://www.volant.cz/konc_main.php?year=2026` a doplňkově aktuální hlavní web Volantu. Archiv obsahuje desítky koncertních položek od ledna do prosince 2026.
- Založeno 49 nových samostatných eventů do `event_2026_vo.json`; zachovány jednotlivé koncerty ve stejný den v různých městech. Časy jsou ukládány jako časy vystoupení Volantu, nikoli jako začátek celé akce. Line-upy jsou označeny jako částečné tam, kde archiv uvádí jen část programu nebo „a další“.
- Založeno 25 nových minimálních profilů míst do `venue_vo.json`; neověřené adresy, provozovatelé a další údaje zůstávají null. U soukromých akcí a položek s neurčeným areálem zůstává `venue_key` null.
- Existující eventy 11. 4. Ostrava (Houba + Vision Days), 26. 6. PUNK FEST HNAČOV, 24. 7. BEZ ŠANCE FEST XII. a 14. 11. Krásný Volant fest nebyly duplikovány; doplněna oficiální archivní source vazba a u 11. 4. také účast Volantu.
- Přidán zdroj `source-volant-2026-official-archive` do `source_vo.json`; nové entity zaindexovány. Stav skutečného odehrání zůstává `unknown`, protože samotný archivní záznam není nezávislým potvrzením realizace.
- Další krok: doplnit celé line-upy a profily nově objevených kapel (zejména Dukla vozovna, MIMO, Fousatej Hat, Projekt X, Záviš, Baumaxa a další); ověřit adresy a identity nových míst; dohledat reporty/fotografie potvrzující odehrání. Poté rozšířit koncertní historii nově objevených prioritních CZ/SK kapel do hloubky 10 hran.
- Počty po této dávce: 247 kapel, 152 eventů, 100 míst, 325 zdrojů, 4 turné.
- Produkční import: zakázán.


### Volant 2026 – druhá hrana přes Duklu Vozovnu, Žádnej Stres a MIMO

- Z line-upu 2. 5. 2026 v KD Třemošnice doplněn úplný program podle Darkzin: Žádnej Stres, Dukla Vozovna, Vision Days, Volant. Ověřen začátek 18:00, adresa KD Internátní 365, Třemošnice; oficiální archiv Volantu uvádí jeho set od 23:30.
- Založeny profily Dukla Vozovna (Pardubice, punk, vznik 1999) a Žádnej Stres (Třemošnice, ska-punk, vznik 2005), včetně oficiálních/odborných profilových zdrojů. Jejich koncertní vazby byly doplněny do odpovídajících Volantových eventů.
- Založen minimální profil MIMO pro koncert 19. 9. 2026 v Dobrém Místě Újezdec; identita zůstává unclassified a město/žánr null. Smsticket potvrzuje MIMO + Volant od 20:00, oficiální archiv Volantu uvádí set Volantu od 22:00.
- Další krok: prohledat koncertní archivy Dukly Vozovny a Žádného Stresu od 1. 1. 2026, doplnit další společné akce a celý program; MIMO nejprve jednoznačně identifikovat. Pokračovat rekurzí až do hloubky 10 hran.


### Volant 2026 – třetí hrana přes koncertní archiv Dukly Vozovny

- Z archivu Dukly Vozovny a přímých detailů akcí založeno 5 samostatných eventů: 23. 10. Žďárná (Dukla Vozovna, Panthenol); 24. 10. Blackout 2026 v KC Jitka (Tragedis, Punk Floid, Dukla Vozovna, Fast Food Orchestra); 11. 11. Praha Vagon (Dukla Vozovna, Počasí, Všechno Špatně); 21. 11. Petráveč (Bermudskej kvádr, Nukleární hovada, Dukla Vozovna); 28. 11. Vysoké Mýto M-klub (Dukla Vozovna, Pořádně Cáklej Tým).
- Založeno 6 minimálních profilů účinkujících, které v seedu chyběly: Panthenol, Fast Food Orchestra, Počasí, Všechno Špatně, Nukleární hovada a Pořádně Cáklej Tým (6 profilů). Neověřené údaje zůstávají null / unclassified. Bermudskej kvádr, Tragedis a Punk Floid byly znovupoužity.
- Založena 4 místa: Restaurace Miláček (Žďárná 73), KC Jitka (Otín 104), Kulturní dům Petráveč (Petráveč 40) a M-klub (Litomyšlská 71, Vysoké Mýto). Vagon byl znovupoužit.
- Další krok: pokračovat přes koncertní historii Panthenol, Fast Food Orchestra, Počasí, Všechno Špatně, Nukleární hovada a Pořádně Cáklej Tým; u prioritních CZ/SK punkových kapel dohledat další akce a úplné programy až do hloubky 10 hran.


## Nový výzkum od nuly – Volant / Punk Floid / Dukla Vozovna (2026-12-01)

Výchozí uzel je koncert **Volant 30 let + Dukla vozovna + Punk Floid**, 22. 1. 2026, Lucerna Music Bar, Praha. Výzkum této dávky nezačíná z historické větve; všechny entity a vazby níže byly znovu ověřeny z aktuálně dostupných zdrojů.

### Ověřené akce

- **22. 1. 2026 – Volant 30 let + Dukla vozovna + Punk Floid**, Lucerna Music Bar, Praha. Oficiální program uvádí otevření dveří v 19:00, začátek programu v 19:30 a časy Punk Floid 19:30, Dukla Vozovna 20:45, Volant 21:55. Bandzone potvrzuje datum, místo, účinkující a adresu Vodičkova 704/36. Skutečné odehrání zatím není nezávisle doloženo, proto event_status=unknown.
- **7. 2. 2026 – VYVRHELL FEST (EX- ÚMRTÍ SIDA FEST)**, Hospoda Pod Kopcem, Plzeň. Bandzone uvádí 16:00–23:55 a šest kapel: S.A.S., T.B.N., E!E, Volant, Dukla Vozovna a Stamp Out System. Nezávislý report potvrzuje uskutečnění a popisuje vystoupení všech šesti; event_status=held. Čas Volantu 20:00 je doložen jeho oficiálním archivem. Ostatní časy nejsou doplněny.
- U Hospody Pod Kopcem je ověřena adresa Božkovské náměstí 101/18, Plzeň a GPS 49.7325151, 13.4237521.

### Tři hrany od každé výchozí kapely

Počítání: Band–Event = 1 hrana, Event–Band = 1 hrana, Band–Event = 1 hrana. Vazby Event–Venue jsou navíc uloženy přímo v event záznamech.

1. Volant → koncert 22. 1. → Dukla Vozovna → Vyvrhell Fest 7. 2.
2. Punk Floid → koncert 22. 1. → Volant → Vyvrhell Fest 7. 2.
3. Dukla Vozovna → koncert 22. 1. → Volant → Vyvrhell Fest 7. 2.

### Nově založené katalogové záznamy

- 7 kapel: Volant, Punk Floid, Dukla Vozovna, S.A.S., T.B.N., E!E a Stamp Out System.
- 2 akce: koncert v Lucerna Music Baru a Vyvrhell Fest.
- 2 místa: Lucerna Music Bar a Hospoda Pod Kopcem.
- 12 zdrojů v samostatných source souborech.
- Index a status byly vytvořeny nově; všechny vazby na band, venue a source klíče byly před zápisem ověřeny.

### Poznámky k ověření

- U Punk Floid Bandzone v hlavičce profilu zobrazuje Olomouc, ale biografický text uvádí Zábřeh na Moravě. V katalogu je zatím použito Zábřeh s výslovnou poznámkou o rozporu.
- Report z Vyvrhell Festu píše v mezititulku „Stramp out System“, zatímco detail stejné akce na Bandzone uvádí „Stamp Out System“. Zapsán je název z detailu akce a překlep je veden jako alias/poznámka, nikoli jako druhá kapela.
- Nové záznamy mají status pending. Do produkce nebylo nic importováno.
- V kořeni data/seed_priprava zůstává historický soubor `undefined` bez indexové vazby; obsahuje starý samostatný profil Houba. Nebyl použit ani změněn, protože nepatří do nového katalogu a jeho odstranění by bylo samostatnou úpravou.

### Další krok

Pokračovat od hloubky 4 přes koncertní archivy S.A.S., T.B.N., E!E a Stamp Out System; souběžně ověřit skutečné odehrání koncertu 22. 1. 2026 a vyřešit rozpor města Punk Floid.


## Rekurzivní síť S.A.S. / T.B.N. / E!E / Stamp Out System – pokračování (2026-12-01)

### Ověřené a uložené akce

- **20. 2. 2026 – S.A.S. + T.B.N.**, Restaurace Peronka, Stříbro, začátek 19:00. Archiv T.B.N. řadí akci mezi odehrané koncerty; místo je ověřeno oficiálním infocentrem Stříbro.
- **21. 3. 2026 – Bulač, Drtimosaz, S.A.S., T.B.N.**, Hospoda Pod Kopcem, Plzeň-Božkov, začátek 19:00. Archiv T.B.N. uvádí všechny čtyři účinkující a místo v sekci odehraných koncertů. Bulač je punková kapela ze Stonavy; Drtimosaz rock-punková kapela z Plzně, vznik 2004.
- **29. 8. 2026 – DEN HORNÍKŮ na Lazarce**, Hospoda Na Lazarce, Nýřany. Celodenní program od 12:00, Nýřaňanka od 15:00 a S.A.S. s T.B.N. přibližně od 18:00. Příspěvek S.A.S. z 31. 8. potvrzuje, že se akce povedla. Místo má ověřenou adresu Revoluční 811, 330 23 Nýřany.
- **12. 9. 2026 – VYVRHELLS V PARLÁČI**, Parlament Club, Plzeň. Oznámené pořadí: T.B.N., S.A.S., Einhorn Krieger, Inseminační stanice. Oznámení S.A.S. (9. 9.) a archiv Plzeňské hudby uvádějí začátek 19:00; výpis koncertu Bandzone uvádí 20:00–23:55. Rozpor zůstává otevřený a skutečné odehrání není nezávisle potvrzené.
- **6. 2. 2026 – E!E & Vision Days**, Lucky Pery, Jindřichův Hradec.
- **13. 2. 2026 – E!E & Vision Days**, Baronka, Litoměřice. Detail uvádí přesun z 12. na 13. února. U obou akcí zůstává event_status unknown, protože nebyl nalezen nezávislý report potvrzující odehrání.

### Nové profily a místa

- Nové kapely: Vision Days (punk-ska, Brněnec), Nýřaňanka (dechová hudba, Nýřany, vznik 1932), Inseminační stanice (aggro-punk, Brno, vznik 2008), Einhorn Krieger (německá kapela, další údaje neověřené), Bulač (punk, Stonava) a Drtimosaz (rock-punk, Plzeň, vznik 2004).
- Nová místa: Lucky Pery, Baronka, Hospoda Na Lazarce, Parlament Club a Restaurace Peronka.
- U Lucky Pery zůstává adresa null: Bandzone uvádí Rezkova 256, Darkzin a GoOut uvádějí 9. května 256/II. GPS z Darkzinu je uložena odděleně, ale nevybírá se jedna sporná adresa.
- Doplněn profil S.A.S. o oficiální web, e-mail a veřejné telefonní kontakty.
- Doplněn profil Stamp Out System o Bandzone profil; jeho přesný název, žánr a město Libořice jsou tímto profilem potvrzeny.

### Tři hrany od každé výchozí kapely

1. S.A.S. → Den horníků na Lazarce → T.B.N. → VYVRHELLS V PARLÁČI.
2. T.B.N. → Den horníků na Lazarce → S.A.S. → VYVRHELLS V PARLÁČI.
3. E!E → E!E & Vision Days v Jindřichově Hradci → Vision Days → E!E & Vision Days v Litoměřicích.
4. Stamp Out System → Vyvrhell Fest 7. 2. → S.A.S. → Den horníků na Lazarce.

Počítání hran: Band–Event = 1, Event–Band = 2, Band–Event = 3. Vazby Event–Venue jsou navíc.

### Uložené změny

- 6 nových eventů, 6 nových kapel, 5 nových venue a 22 nových source záznamů.
- Doplněny zdroje a kontakty u S.A.S.; doplněn profil Stamp Out System.
- Země jsou ukládány jako ISO alpha-2 kódy (CZ, DE), nikoli jako textové názvy nebo produkční číselná ID.
- Nové záznamy zůstávají pending. Produkční import nebyl proveden.
- Kontrola JSON, unikátních klíčů, indexových cest a všech vazeb proběhla před commitem.

### Další krok

Pokračovat od hloubky 4 přes archivy Vision Days, Inseminační stanice, Bulač, Drtimosaz a Stamp Out System. Rozšířit koncertní archiv E!E a S.A.S.; u každé nové akce zpracovat celý line-up, místo a zdroje. Samostatně vyřešit adresní rozpor Lucky Pery a dohledat potvrzení skutečného odehrání koncertů s event_status unknown.


## Bulač – Po nás potopa vol.3 (2026-12-01)

- **17. 4. 2026 – Po nás potopa vol.3**, Rock Hill music club, Ostrava, 17:00–6:00 následujícího dne. Bandzone detail uvádí Zákaz konzumace, Bulač a Štolwerk Děhylov; archiv Bulače řadí akci mezi proběhlé koncerty. Stav eventu: held.
- Založeny profily Zákaz konzumace (Havířov, garage-punk, vznik 2018) a minimální unclassified profil Štolwerk Děhylov bez odvozování sídla z názvu.
- Založeno Rock Hill music club, adresa 28. října 258/296, 709 00 Ostrava; potvrzeno oficiálním webem a Firmy.cz.
- Hloubka výzkumu nastavena na 10 hran. Další krok: prověřit koncertní historii Zákaz konzumace a další koncerty Bulače; žádný produkční import.

Aktuální počty: 15 kapel, 9 akcí, 8 míst, 38 zdrojů.


## Bulač – HARDCORE PUNK FEST (2026-12-01)

- **15. 8. 2026 – HARDCORE PUNK FEST**, Rock Hill music club, Ostrava, 19:00–23:55. Bandzone uvádí Antivirus (HC/Punk Brazílie), Khatano, Zákaz konzumace a Bulač; akce je vedena v archivu proběhlých koncertů, event_status=held.
- Založen profil Antivirus s údaji o zemi a žánru pouze podle oznámení akce; samostatná identita zůstává neověřená. Založen profil Khatano (Ostrava, metal-hardcore, vznik 2012), klasifikace unclassified.
- Rock Hill music club je znovupoužit z existujícího venue záznamu; žádná duplicita.
- Hloubka výzkumu zůstává 10 hran. Další krok: pokračovat přes koncertní archiv Khatano a ostatní nově objevené kapely; žádný produkční import.

Aktuální počty: 17 kapel, 10 akcí, 8 míst, 40 zdrojů.


## Inseminační stanice – PUNK FEST Mírovka (2026-12-01)

- **18. 12. 2026 – PUNK FEST**, Kulturní dům Mírovka, Mírovka u Havlíčkova Brodu, začátek 18:00. Pořadatel Cecek, Bandzone a Jihlava.info uvádějí sedm účinkujících: Stará Pešatová, Inseminační stanice, Odpad, P.V.A., Atomová Mihule, Kudla v zádech a Mladej bordel. Event_status=planned.
- Založeny minimální profily všech šesti účinkujících, kteří v seedu dosud chyběli; zatím mají pouze název a vazbu na line-up, další údaje zůstávají null/unclassified.
- Založena venue Kulturní dům Mírovka, Mírovka 66, 580 01 Havlíčkův Brod. Adresa je doložena kulturními/eventovými přehledy, verification_level=event_listing_only.
- Pořadí line-upu se mezi pořadatelským kalendářem Cecek a detailem Bandzone liší; v eventu je pořadí převzato z Bandzone a rozpor je uveden v poznámce.
- Další krok: doplnit profily a prohledat koncertní archivy nových CZ/SK kapel; hloubka výzkumu 10 hran, produkční import zakázán.

Aktuální počty: 23 kapel, 11 akcí, 9 míst, 44 zdrojů.


## Drtimosaz – STENLY FEST (2026-12-01)

- **13. 6. 2026 – STENLY FEST**, Plzeňská Formanka, Plzeň, 13:00–23:55. Bandzone detail a archiv Drtimosaz uvádějí akci jako proběhlou; line-up a časy: Chuť 13:00, Ci5 Plzeň 14:20, Miloš Novotný (sólo) 15:40, Cerberos 17:00, Amores Perros 18:20, Od nás zázrak nečekej 19:40 a Drtimosaz 21:00.
- Založeny profily Amores Perros (rock-punk, Plzeň, vznik 2005), Chuť (dance music/rock, Plzeň), Ci5 Plzeň (hard rock/rock, Plzeň, vznik 2000), Cerberos (big-beat/rock, Plzeň; správný profil Bandzone ID 81667) a Od nás zázrak nečekej (rock/big-beat, Plzeň).
- Založena venue Plzeňská Formanka, Purkyňova 706/41, 301 00 Plzeň; oficiální web uvádí Purkyňova 41 a PlzeňskéKapely/Firmy.cz doplňují číslo 706.
- Miloš Novotný je uveden v úplném programu jako sólový interpret, nikoli jako kapela; proto je zachován v description a není vytvořen band záznam.
- Další krok: prohledat koncertní archivy nově objevených kapel a další akce Drtimosaz; hloubka výzkumu 10 hran, produkční import zakázán.

Aktuální počty: 28 kapel, 12 akcí, 10 míst, 47 zdrojů.


### PUNK FEST Mírovka – zpřesnění profilů účinkujících (2026-12-01)

Přímý detail Bandzone potvrzuje: Odpad – Martin (SK), punk-rock; P.V.A. – Plzeň, punk-rock; Stará Pešatová – Tábor, punk-rock; Atomová Mihule – Žďár nad Sázavou, alternative-progressive; Kudla v zádech – Boskovice, punk. Opraven údaj Odpad: dříve uvažované město Žilina se nepoužívá, protože přímý detail akce uvádí Martin. Všechna tato pole jsou doložena zdrojem `source-punk-fest-mirovka-bandzone-event`; ostatní minimální údaje zůstávají null.


## Drtimosaz – další archivní akce 2026 (2026-12-01)

- **31. 1. 2026 – Kravál v Tachovský**, Hospoda Tachovská, Plzeň, 20:00–23:55. Archiv Drtimosaz jej řadí mezi odehrané koncerty; řádek akce uvádí Od nás zázrak nečekej. Detail akce nebyl nalezen, proto je line-up označen jako možná neúplný. Venue má adresu Tachovská 2189, 323 00 Plzeň; katalogy se rozcházejí v čísle popisném, proto je rozpor zaznamenán.
- **9. 5. 2026 – PUNKOVÝ ŽNĚ vol.3**, Letní parket, Žerovice. Bandzone detail uvádí devět účinkujících: Indiánská rezervace, Falešný Obvinění, Drtimosaz, Bijolit, P.V.A., Švagrův Punk, KT Bandits, D.B.H a Čtyrlístek. Report potvrzuje osm odehraných kapel, Bijolit nezmiňuje; Bijolit je proto pouze announced. Místo je ponecháno jako Letní parket s úrovní event_listing_only; report jej popisuje jako fotbalové hřiště/sportovní areál D.B.H., přesná adresa není doložena.
- **14. 11. 2026 – Podzimní bouře**, Hospoda Pod Kopcem, Plzeň, 19:00–23:55. Report potvrzuje uskutečnění a tři kapely: Vypitý Lahváče, Drtimosaz a Pod stolem. Bandzone program místa uvádí navíc Bijolit; jeho účast není nezávisle potvrzena a je označena announced.
- Doplněny profily Indiánská rezervace (Plzeň, punk, 2011), Falešný Obvinění (Kladno, punk-rock), Bijolit (Klatovy, punk), Švagrův Punk (Písek, punk-hardcore, 2020), KT Bandits (Klatovy, HC/punk, 2022), D.B.H (punk-rock), Čtyrlístek (Plzeň, big-beat), Vypitý Lahváče (Toužim, šanson-metal, 1995) a Pod stolem (Plzeň, punk-rock, 1992). P.V.A. byl doplněn o profil, město, žánr a rok vzniku 1994.
- Založena venue Letní parket Žerovice (event_listing_only) a Hospoda Tachovská, Plzeň. U Tachovské zůstává v poznámce rozpor adresních katalogů (Tachovská 2189 vs. 2341/10); použitá adresa je převzata ze Stagezone a plzeňských hudebních katalogů.
- **Festival na ulici 2026** (14.–22. 8.) nebyl zatím zapsán jako neúplný event. Jeho program zahrnuje osm scén a PlzeňskéKapely uvádějí 142 vystoupení; Drtimosaz i S.A.S. hráli na scéně U Ježíška 16. 8. Další krok je uložit celý program festivalu, všechny účinkující a odpovídající scény/místa.
- Další ověřovací úkoly: detailní line-up Kraválu v Tachovský a skutečná účast Bijolitu na Podzimní bouři.

Aktuální počty: 37 kapel, 15 akcí, 12 míst, 63 zdrojů.


## Vision Days – první část koncertního archivu 2026 (2026-12-01)

- **23. 1. 2026 – Houba, Vision Days a Nežfaleš…**, Dům kultury, Ústí nad Labem. Kompletní line-up: Houba, Vision Days, Nežfaleš, Blank Out a The Fialky. Bandzone uvádí adresu Velká hradební 19, 400 01 Ústí nad Labem.
- **14.–15. 3. 2026 – Punkáči na sněhu fest V.**, Dělnický dům, Jihlava. Otevření 17:00, začátek 18:00, konec 02:00. Kompletní line-up: Punk Floid, Houba, Vision Days, Driák, P.U.M a I.Z.S. Adresa místa: Žižkova 1696/15, 586 01 Jihlava.
- **18. 4. 2026 – ŠpuntQaně, Vision Days a Houba**, Kulturní dům Nová Role. Kompletní line-up: ŠpuntQaně, Vision Days a Houba. Oficiální městský zdroj potvrzuje adresu Chodovská 236/6, 362 25 Nová Role.
- Doplněny profily Houba (Ústí nad Labem, punk-rock, 1995), Nežfaleš (Praha, punk-rock'n'roll, 2002), Blank Out (Kolín, punk-rock), Driák (Lánov, punk-rock, 2003), P.U.M (Praha, metal-punk, 2010), I.Z.S. (Havlíčkův Brod, punk, vznik na přelomu 2024/2025), ŠpuntQaně (Andělská Hora, punk-rock, 2003) a The Fialky (Praha, punk-rock, 2000).
- Založena místa Dům kultury, Ústí nad Labem; Dělnický dům, Jihlava; Kulturní dům Nová Role. U Nové Role byla adresa a souřadnice převzata z oficiálního webu města.
- Profil Vision Days má rozpor v roce vzniku: Darkzin uvádí 1990, GoOut 1993; pole formed zůstává null.
- Další krok: zpracovat zbývajících 13 položek archivu Vision Days z roku 2026, vždy ověřit účast v detailu akce a uložit kompletní line-up.

Aktuální počty: 45 kapel, 18 akcí, 15 míst, 77 zdrojů.


## Vision Days – další ověřená jednotka (2026-12-01)

- Prošel jsem oficiální koncertní kalendář kapely: https://www.visiondays.cz/koncerty. Kalendář slouží jako kontrolní archiv pro zbývající koncerty 2026 a aktuální plánované koncerty.
- Ověřen **Tři sestry 41 let Open Air**, 22.–23. 5. 2026, A-Park Ledárny Braník, Praha. Oficiální program pořadatele https://trisestryopenair.cz/?q=program uvádí v pátek Vision Days 17:05–17:50 a dalších šest pátečních interpretů; sobotní program obsahuje dalších šest interpretů. Sekundární archiv https://collaborate.darkzin.cz/archiv-probehlych-akci/tri-sestry-41-let-open-air-2026/ uvádí adresu Ledařská 5 a potvrzuje kompletní třináctičlenný line-up.
- Skutečné odehrání Vision Days je potvrzeno oficiálním videem kapely https://www.youtube.com/watch?v=v1TNv3X-gIs (zveřejněno 28. 6. 2026, celý koncert z 22. 5.).
- Čtyři nové zdroje byly uloženy do `source_vi.json`, připojeny k profilu `band-vision-days` a zaindexovány. Počet zdrojů v katalogu nyní činí 81. Event ani venue zatím nebyly vytvořeny; před zápisem se doplní kompletní profily účinkujících a ověří se deduplikace.
- Další krok: založit samostatný dvoudenní event s line-upem rozděleným podle dne, časem vystoupení Vision Days 17:05, místem A-Park Ledárny Braník a všemi třinácti účinkujícími; poté pokračovat přes Něco jako Punk do Police a další archivní položky.


## Tři sestry 41 let Open Air 2026 – event zapsán (1. 12. 2026)

- Vytvořen samostatný event `event-tri-sestry-41-let-open-air-2026-05-22-praha`, 22.–23. 5. 2026, event_status `held`, se všemi 13 kapelami oficiálního programu a denním rozdělením.
- Pátek: Bratislavské Dievčatá 14:00, Driák 15:00, Nežfaleš 16:00, Vision Days 17:05–17:50, Totální nasazení 18:10, The Fialky 19:20, SPS 20:30. Sobota: MZH 13:00, Synové výčepu 14:10, Degradace 15:30, Doctor P.P. 16:50, E!E 18:10, Tři sestry 19:45. Časy podle oficiálního programu pořadatele.
- Vytvořeno venue `venue-a-park-ledarny-branik`; adresa ulice Ledařská, 147 00 Praha 4 – Braník. Číslo popisné a GPS zůstávají null, protože nebyly spolehlivě ověřeny.
- Přidáno osm nových kapelních entit (Bratislavské Dievčatá, Totální nasazení, SPS, MZH, Synové výčepu, Degradace, Doctor P.P., Tři sestry) a jejich zdroje. U všech zůstává status pending.
- Vision Days má participation_status `performed`, doloženo oficiálním celým koncertem; ostatní účinkující mají status `announced`, protože samotný oficiální program nepotvrzuje individuální odehrání.
- Rozpor: profil Bratislavské Dievčatá uvádí v seznamu festivalových vystoupení také Zaseklý stroje; konečný oficiální pořadatelský program je neuvádí. Zaseklý stroje proto nejsou součástí potvrzeného line-upu.
- Založeny nové úlohy pro koncertní historii prioritních nově objevených CZ/SK punkových kapel. Další na původní větvi Vision Days jsou termíny od 6. 6. do 14. 11. 2026.


## Něco jako Punk do Police 2026 – kandidát zpracován (1. 12. 2026)

- Založen event `event-neco-jako-punk-do-police-2026-06-05-police`, 5.–6. 6. 2026, místo `venue-zamek-police`.
- Konečný program pořadatele https://dopolice.cz/ uvádí 12 kapel: pátek Nauzea Orchestra, Gloster 69, Bermudskéj Kvádr, Yamaha Oriental; sobota Volant, Záviš, Tygroo, Hello Marcel, RV-4, 1flfsoap, Frequency Illusion a The Queues.
- Vision Days jsou uvedeni v SMS Ticket, Darkzin (archivní stav 21. 5.) a předkoncertním článku Pro kulturu, ale chybí v konečném programu pořadatele. Zůstávají proto v eventu jako `announced`; účast není označena jako performed.
- Přidáno 11 nových kapelních entit s klasifikací `unclassified`; zatím jsou doloženy pouze jako účinkující a jejich původ/žánr zůstává nevyplněn.
- Venue Zámek Police má adresu Police 1, 675 34 Police a GPS převzaté z profilu místa. Akce probíhala v prostoru zámecké galerie (Galerky), ale není doložena jako samostatná venue.
- Event_status zůstává `unknown`: datum je minulé, ale nebyl nalezen nezávislý report/fotografie potvrzující skutečné konání. Založena samostatná ověřovací úloha.


## Rock for JK Manětín 2026 – ověřený event (1. 12. 2026)

- Založen event `event-rock-for-jk-manetin-2026-06-20-manetin`, 20. 6. 2026, s osmi kapelami a časy podle detailu Bandzone.
- Line-up: Artur 13:00, E!E 14:30, Status Praesents 16:00, Totální nasazení 17:30, Vision Days 19:00, Alkehol 20:30, Protheus 22:00, SPS 23:30.
- Následný report QAP z 21. 6. 2026 potvrzuje skutečné vystoupení všech osmi kapel a obsahuje 95 fotografií.
- Venue je vedeno jako `Areál u Kulturního domu Manětín`, protože report popisuje open-air prostor u KD; adresa a GPS nejsou ověřeny.
- Přidány čtyři kapelní profily: Artur (Manětín, hard rock, 1992), Status Praesents (Praha, metal-hardcore), Alkehol (český beer-rock; město/rok neznámé) a Protheus (kapela Jana Macků, aktivní od 2022). Všechny mají status pending.
- Založeny samostatné úlohy pro dohledání dalších relevantních koncertů nově objevených kapel.


## Motákfest 2026 – ověřený event (1. 12. 2026)

- Založen event `event-motakfest-2026-06-12-trebetice`, 12.–13. 6. 2026, event_status `held`, s kompletním oficiálním programem 17 kapel.
- Pátek 12. 6.: Laters 17:00, Warning Vision 18:30, Zputnik 20:00, Rasmane 21:30, Vítkovo kvarteto 23:00. Sobota 13. 6.: Kohout plaší smrt 12:00, Byt číslo 4 12:45, The Fialky 13:40, Černá 14:40, Poletíme? 15:40, Vision Days 16:50, Panoptiko 17:50, Lautr 19:00, Krucipüsk 20:00, Tři sestry 21:50, Morčata na útěku 23:45, Hairy Groupies 00:45 (již 14. 6.).
- Oficiální program pořadatele obsahuje u soboty chybný údaj 12.6.; sobota je správně 13.6. podle termínu 12.–13.6. a obecní fotogalerie.
- Oficiální zpráva pořadatele z 16.6. děkuje návštěvníkům a potvrzuje konání festivalu. Individuální odehrání kapel není tímto potvrzeno, proto participation_status zůstává `announced`.
- Přidáno venue `Sportovní areál Třebětice u Dačic`; GPS je převzata z oficiálního webu Motákfestu.
- Přidáno 14 nových kapelních entit. Ověřené profily doplněny pro Warning Vision, Zputnik, Vítkovo kvarteto, Kohout plaší smrt a Byt číslo 4; ostatní zůstávají unclassified do ověření.


## Punk Fest Hnačov 2026 – ověřený event (1. 12. 2026)

- Založen event `event-punk-fest-hnacov-2026-06-26-hnacov`, 26. 6. 2026, event_status `held`.
- Nezávislý report Luďka Blovského s fotografiemi potvrzuje všech pět kapel a pořadí: Znouzectnost, Totální nasazení, Vision Days, Volant, KT Bandits.
- Předprodej SMS Ticket a Darkzin uvádějí jeden časový rozpis; Bandzone uvádí jiný. Report sety potvrzuje, ale časy neuvádí; všechny `time_play` proto zůstávají null.
- Venue je vedeno jako samostatná `Pergola U dvou přátel (ATC Hnačov)`, nikoli jako celý Autokemp Hnačov. Přesná adresa a GPS pergoly nejsou doloženy.
- Přidán profil Znouzectnost (Plzeň, punk-rock, od 1986) s oficiálním zdrojem; zařazen do prioritní větve hloubky 3.


## Világoš fest vol. 3 – Vision Days 2026 (2026-12-01)

- Přidán event `event-vilagos-fest-vol-3-2026-08-15-bystrice`, 15.–16. 8. 2026, Zámecký park Bystřice nad Úhlavou. Program uvádí sedm kapel: KT Bandits, Žádnej Stres, Fiasko, Byt číslo 4, Vision Days, E!E a Bez Šance.
- Jízdní řád Vikendo uvádí časy 15:00, 16:30, 18:00, 19:30, 21:00, 22:30 a 00:00; půlnoční set Bez Šance je veden na 16. 8. 2026.
- Nové profily: Žádnej Stres (Třemošnice, ska-punk), Fiasko (Klatovy, punk-rock) a Bez Šance (Police nad Metují, punk). Všechny tři jsou `priority_cz_sk_punk` a mají otevřené úlohy koncertní historie od hloubky 3.
- Venue `Zámecký park Bystřice nad Úhlavou` má adresu Bystřice nad Úhlavou 1, 340 22 Nýrsko a GPS 49.307452, 13.153460 z oficiálního webu zámku. Přesná poloha festivalového pódia v parku není doložena.
- Zdroje se shodují na datu, místě a účinkujících; nezávislé potvrzení skutečného odehrání nebylo nalezeno. `event_status` zůstává `unknown`, všechny účasti `announced`.
- Změněné soubory: `band_vl.json`, `event_2026_vl.json`, `venue_vl.json`, `source_vl.json`, `band_vi.json`, `band_ee.json`, `band_mf.json`, `band_kt.json`, `_index.json`, `_status.json`, `docs/research-progress.md`, `research/artist-network/README.md`.
- Zdroje: https://www.jsmezplzne.cz/eventdetail.aspx?id=215872 ; https://vikendo.cz/events/vilagos-fest-vol-3-2026 ; https://goout.net/cs/vilagos-vol-3/szdmkfy/ ; https://www.zamekbystricenaduhlavou.cz/navsteva/ ; https://bandzone.cz/zadnejstres ; https://www.punk.cz/index.asp?menu=602&record=5536 ; https://kapelafiasko.cz/ ; https://bandzone.cz/fiaskorock ; https://www.bezsance.com/ .
- Další krok: prohledat archivy Žádnej Stres, Fiasko a Bez Šance; pokračovat zbytkem archivu Vision Days 2026.


## Totáči & Vision Days – Melodka na Střeláku (2026-12-01)

- Přidán event `event-totalaci-vision-days-2026-07-30-brno`, 30. 7. 2026, open-air před Melodkou na Střeláku. Bandzone uvádí 18:00–22:00, Totální nasazení 19:00–20:15 a Vision Days 20:45–22:00.
- Založeno samostatné venue `Melodka na Střeláku – venkovní scéna`; aktuální adresu Pisárecká 525/7a, 603 00 Brno ověřuje oficiální web klubu. Venkovní prostor je odlišen od vnitřního klubu. GPS konkrétní scény není doložena.
- Darkzin uvádí starší adresu Pisárecká 270/9; tato varianta nebyla použita, protože oficiální aktuální kontakt klubu uvádí 525/7a.
- Bez nezávislého reportu zůstává `event_status` unknown a obě účasti announced.
- Zdroje: https://bandzone.cz/koncert/562181-2026-07-30-totaci-melodka ; https://collaborate.darkzin.cz/archiv-probehlych-akci/totalni-nasazeni-vision-days-brno-2026/ ; https://melodka.cz/kontakt/ ; https://www.melodka.cz/aktualita/16-11-2025-melodka-zije-zije-zije .


## Vision Days 2026 – šest nových akcí (2026-12-01)

- **Běh žatecké 11° – 6. 6., Žatec:** čtyři účinkující Stamp Out System, Falešný Hulič, RattenWut a Vision Days; Bandzone uvádí koncertní blok 16:30–23:00, Vikendo živou hudbu od 17:00. Venue Žatecký pivovar, Žižkovo náměstí 81.
- **Brněnecfest XXV – 4. 7., Brněnec:** 18 kapel podle Punk Floid/Kdykám/Darkzin a alternativně uvedený Volant. Rozpor harmonogramů: VHS/Inseminační stanice a Houba/Volant mají rozdílné uvedení. Venue Areál hasičského hřiště za teplárnou, Podlesí 9; navigační bod festivalu Mlýn Brněnec nebyl zaměněn za GPS pódia.
- **Bez Šance Fest XII – 24.–25. 7., Police nad Metují:** 18 kapel včetně časů; poslední set začíná 00:10 dne 26. 7. Venue Hospůdka U Pavla, Žděřina 390.
- **Valník No. 27 – 21.–22. 8., Slaný:** oficiální program 28 kapel; poslední set pokračuje do 23. 8. Venue Letní kino Slaný, Politických vězňů 1493/9.
- **Upside Down!cz Fest no.2 – 17. 10., Litomyšl:** 10 kapel; městský kalendář uvádí 9 a neuvádí Upside Down!cz, ticketing jej zahrnuje. Venue Music Club Kotelna, Kpt. Jaroše 1129.
- **Krásný Volant fest 2026 – 14. 11., Pardubice:** osm kapel; bez individuálních časů. Venue ABC Klub, Štolbova 2665.
- Všech šest eventů zůstává `event_status: unknown`; účasti `announced`, dokud nebude dohledán post-event důkaz. Nové kapely bez ověřené identity a žánru jsou `unclassified`.


## Punkáči deťom 2026 – propojení Vision Days / Proti Směru (2026-12-01)

- Přidán event `event-punkaci-detom-15-2026-08-27-opatovce`, 27.–29. 8. 2026 (hudební program do 00:00 dne 30. 8.), Kemping Rybníky Opatovce, Slovensko.
- Uloženo 40 kapelních vystoupení ze dvou souběžných scén; program zahrnuje Vision Days, Proti Směru, Tragedis, !V.V.Ú., Upside Down!cz, The Fialky, Nežfaleš, Punk Floid, Driák, Štamgasti a další. Stará Puška má dva sety (16:50 a 18:10); v relaci je vedena jednou a druhý set popsán v poznámce.
- Oficiální web po festivalu uvádí, že 15. ročník se vydařil a děkuje návštěvníkům, proto `event_status: held`. Individuální účasti zůstávají `announced`.
- Venue má GPS 48.8598185, 17.9666783 z profilu místa; přesná uliční adresa není potvrzena.
- Doplněny profily Proti Směru (Opava, punk-rock, vznik 2001), Upside Down!cz (Litomyšl, punk-rock, vznik 2014), Tragedis (Jindřichův Hradec, folk-punk/punk-rock, vznik 2008) a !V.V.Ú. (punk'n'roll); všechny čtyři jsou priority CZ/SK punk.
- Otevřeny další úlohy pro hloubku 4 Proti Směru a hloubku 3 Tragedis, !V.V.Ú. a Upside Down!cz.
- Zdroje: https://punkacidetom.sk/program/ ; https://punkacidetom.sk/ ; https://www.darkzin.cz/mista-slovensko/kemping-rybniky-opatovce/ ; https://www.protismeru.wtf/ ; https://bandzone.cz/protismeru?at=gig&gy=2026 ; https://tragedis.cz/v2/modules/all/all.php ; https://www.lodherov.cz/zivot-v-obci/spolky-a-sdruzeni/punkrockova-kapela-tragedis/ ; https://www.veveucka.cz/ ; https://www.upsidedownpunk.cz/ .


## Proti Směru – archiv 2026, sedm dalších akcí (2026-12-01)

- Zpracováno sedm dosud nezařazených položek archivu Proti Směru 2026; tři další koncerty (Bez Šance Fest XII, Punkáči deťom a Upside Down!cz Fest no.2) už v katalogu byly a nebyly duplikovány.
- **9. 1. – BOYS ARE BACK IN TOWN, Lidový dům Opava:** Proti Směru, Staré Pušky, Degradace. Oficiální web místa uvádí Otická 10; jiné katalogy rozepisují Otická 1711/10.
- **24. 1. – Punks and skins united vol.11, Brno:** Proti Směru, Driák, Bratislavské Dievčatá, Plesnivý Fazole. Konkrétní venue není uvedena a zůstává null.
- **8. 5. – Trenchtown gangsters party vol.9, Klub Lúč, Trenčín:** Proti Směru, Bratislavské Dievčatá, SPS, Dafy and the Rafters a Skampararas. Bandzone uvádí první tři, AJdnes doplňuje další dvě. Začátek 19:00 podle městského kalendáře, Bandzone uvádí 20:00. Klub Lúč je od října 2023 na adrese Mierové námestie 17.
- **16. 5. – Všetci za jedného, jeden za všetkých, Piváreň Nové Korzo, Ružomberok:** městský kalendář uvádí Proti Směru, Dimenzia X, Štamgasti, Ataraxia a Godnoise; začátek 18:00. Bandzone potvrzuje Proti Směru a Štamgasti a časové okno 20:00–23:55. Dimenzia X je ověřena jako bratislavská punková kapela (vznik 1991); Godnoise jako hardcore z Topoľčan (historie od konce 2004). Ataraxia zůstává unclassified kvůli možné nejednoznačnosti identity.
- **18. 6. – Za Koule Punk Fest 2026, Modrá Vopice, Praha:** osm účinkujících a časy podle Kdykám/Vikendo; Proti Směru 23:00. Kdykám označuje akci jako proběhlou, ale bez nezávislého post-event důkazu zůstává event_status unknown. Bandzone uvádí K Žižkovu 381/1; Kdykám má odlišnou adresní variantu.
- **19. 6. – SOS FEST VOL. XI, Jeseník:** archiv uvádí pouze Proti Směru; konkrétní místo ani další program nejsou doloženy.
- **8. 8. – Soběpunk vol. I, Plovárna Soběslav:** archiv uvádí Proti Směru. Městský web potvrzuje Plovárnu v kempu na Na Petříně a orientační GPS; přesná poloha pódia ani úplný line-up nejsou známy.
- Všech sedm akcí má event_status unknown a účasti announced. Přidáno 27 účinkujících vazeb, pět kapelních profilů (Plesnivý Fazole, Skampararas, Dimenzia X, Ataraxia a Godnoise) a pět venue. Otevřeny další úlohy pro koncertní archivy Dimenzia X a Godnoise a pro ověření odehrání, úplných line-upů a chybějících míst.
- Zdroje: https://bandzone.cz/protismeru?at=gig&gy=2026 ; https://bandzone.cz/koncert/555931-2026-01-09-protismeru-lidovy-dum-opava ; https://bandzone.cz/koncert/552802-2026-01-24-protismeru-brno ; https://www.ajdnes.sk/trenchtown-gangsters-party/trencin/155377 ; https://www.klubluc.sk/kontakt/ ; https://www.ruzomberok.sk/podujatia/vsetci-za-jedneho-jeden-za-vsetkych/ ; https://kdykam.com/cs/event/568/ ; https://vikendo.cz/events/za-koule-punk-fest-2026-e-e-the-fialky-houba-punk-floid-nezfales ; https://www.musobeslav.cz/urad/informace/odpady/separovany-odpad/24-plovarna-0_52.html ; https://bandzone.cz/dimenziax?at=info ; https://bandzone.cz/godnoise?at=info .


## Dimenzia X a Godnoise – hloubka 5/6 (2026-12-01)

- **20. 3. – Stupavar Brewing Punk, Nová Cvernovka, Bratislava:** oficiální program a TicketLIVE uvádějí Slobodná Európa, Dimenzia X, Švablast a Zputnik; začátek 18:00. Nová Cvernovka je vedena na Račianské 78.
- **14. 5. – M.D.C. [USA], Barackca [HU], Dimenzia X [SK], Collosseum Club Košice:** oficiální rozpis: otevření 18:00, Dimenzia X 19:00–19:45, Barackca 20:00–20:45, M.D.C. 21:00–22:00.
- **6. 6. – Soya fest! 2026, SoyaHaus, Lesonice u Moravského Krumlova:** archiv Darkzin potvrzuje akci a místo; Bandzone kapely Dimenzia X ji avizuje. Kompletní line-up a čas nejsou doloženy, event_status unknown.
- **15. 8. – Metla fest 6, Přírodní areál Dubňany:** programové zdroje uvádějí Total Chaos, Malignant Tumour, Anti Anti Anti, Godnoise, Glejt, Catastrofy, Disfigured Corpse a Slavenkust; SMS Ticket má místo Slavenkust MÄRNØ. Jako aktuální line-up je uložen Slavenkust; MÄRNØ zůstává jen poznámkou o zastaralém textu SMS Ticketu. Adresa se rozchází mezi Hodonínskou 1680 a Sportovní 1766; místní kalendáře uvádějí Hodonínskou 1680. Event_status unknown.
- **6. 11. – Benefit pre Vlka, KC Kláštor, Rožňava:** oficiální program uvádí Vydrapená Bužírka Punk System, Dimenzia X a My o vlkoch; začátek 18:00.
- **7. 11. – Benefit pre VLKa, Collosseum Club, Košice:** Dimenzia X, My o vlkoch a Causa Motiva. Fotogalerie PUNKGEN z daného večera obsahuje snímky všech tří kapel, proto event_status held; účasti jsou nadále announced, protože schema nemá oddělené foto-potvrzení.
- Nové profily: Slobodná Európa (SK punk-rock, od 1989), Švablast (SK metal-grind), Barackca (HU punk-rock), M.D.C. (US hardcore punk), VBPS (SK punk), My o vlkoch (Košice, hardcore punk od 2014), Causa Motiva (zatím unclassified), Catastrofy (SK thrash metal), Malignant Tumour (CZ), Anti Anti Anti (DE thrashpunk), Disfigured Corpse (CZ death metal/grindcore), Glejt (Dubňany, punk od 2002) a Slavenkust (PL grind/crust/d-beat). Nové venue: Nová Cvernovka, Collosseum Club, KC Kláštor, Přírodní areál Dubňany a SoyaHaus.
- Otevřené další větve: Slobodná Európa, My o vlkoch, Glejt, VBPS; ověřit Soya fest a rozpor Metla festu. Žádný produkční import.
- Zdroje: https://novacvernovka.eu/program/stupavar-brewing-punk ; https://www.ticketlive.sk/sk/event/stupavar-brewing-punk-bratislava-20-03-2026 ; https://collosseum.sk/2026/02/11/m-d-c-usa-barackca-hu/ ; https://kcklastor.sk/event/benefit-pre-vlka ; https://corobime.sk/udalost/benefit-pre-vlka-dimenzia-x-my-o-vlkoch-a-causa-motiva-2026-4744eef4848a ; https://www.punkgen.sk/fotky.php/fotky/zemuk/fotky.php?album=878 ; https://www.smsticket.cz/vstupenky/70584-metla-fest-6-prirodni-areal-dubnany-total-chaos-malignant-tumour-anti-anti-anti ; https://www.regionhodoninsko.cz/kalendar-akci/obec/4953-dubnany/66293-metla-fest-6-dubnany.html ; https://www.kdykde.cz/akce/metla-fest-6/ ; https://collaborate.darkzin.cz/mista-cesko/soyahaus/ .


## My o vlkoch – průchod koncertním kalendářem 2026, hloubka 6 (2026-12-01)

- Z PUNKGEN kalendáře 2026 zpracováno osm dalších koncertů My o vlkoch; benefit pre VLKa 7. 11. v Collosseum už v seedu byl a nebyl duplikován.
- **17. 4. – Bratislava, Garáže pod Prístavným mostom:** Godot Youth, My o vlkoch, Pipesh, Pleseň; 19:00.
- **18. 4. – Brno, Sibiř:** My o vlkoch, Interpunkce, Komplex Viny, Rozruch, Kurare; 18:30.
- **1. 5. – Košice, Collosseum:** Innoxia Corpora, Antisocial Skills, My o vlkoch; čas neuveden.
- **29. 5. – Prešov, Klub 263:** My o vlkoch, Uchafu, Causa Motiva; 20:00.
- **5. 6. – Banská Bystrica, Bosorka:** Nabosoposkle, My o vlkoch, Tvoi Postoi, xCharlesDelongex; 20:00.
- **6. 6. – Olomouc, SF Mini:** My o vlkoch, Tvoi Postoi, Nabosoposkle, Mekenzy; čas neuveden. Archiv Darkzin potvrzuje stejnou sestavu v SF Mini.
- **11. 9. – Košice-Kavečany, Chata Hrešná:** FÄT, The Pau, Incriminate, My o vlkoch, Causa Motiva; čas neuveden.
- **30. 10. – Snina, Fiesta bar:** Decis, Pivnica, My o vlkoch, Nic Śmiesznego; Bandzone uvádí 18:00–23:59 a tři kapely, PUNKGEN doplňuje Nic Śmiesznego.
- Přidáno 32 vazeb kapela–akce, 20 minimálních kapelních profilů a sedm venue. Pivnica je doložena jako slovenská hardcore-punková kapela z Banské Bystrice; ostatní nové profily bez vlastního ověření zůstávají unclassified.
- Všech osm nových event_status zůstává unknown; archivní listing sám o sobě nepotvrzuje skutečné odehrání. Otevřen úkol pro post-event ověření a další průchod kapelou Pivnica. Žádný produkční import.
- Zdroje: https://www.punkgen.sk/koncerty.php?year=2026 ; https://bandzone.cz/koncert/562761-2026-10-30-decis-fiesta-bar ; https://cloud.citylife.sk/miesto/koncerty-na-garazach-garaze-pod-pristavnym-mostom-bratislava ; https://collaborate.darkzin.cz/kluby-cesko/sibir/ ; https://vamosout.com/sk/presov/nightlife/263-pub/ ; https://goout.net/sk/bosorka/vzcaae/ ; https://www.darkzin.cz/mista-cesko/sf-mini/ ; https://chatahresna.sk/ ; https://www.ticketlive.sk/sk/venue/fiesta-bar-snina .


## Slobodná Európa – koncertní větev 2026, hloubka 4 (2026-12-01)

- **17. 7. – PINK WHALE, Bratislava:** Slobodná Európa + Chiki Liki Tu-a; 18:30. Plovoucí kulturní prostor na Nábreží arm. gen. L. Svobodu.
- **18. 7. – Smer Klub 77, Žilina:** Slobodná Európa + Chiki Liki Tu-a; přesný čas v archivu neuveden.
- **14. 8. – Amfiteáter Banská Štiavnica:** Slobodná Európa + Chiki Liki Tu-a; 18:30.
- **21. 8. – Záhrada CNK, Banská Bystrica:** Slobodná Európa + Chiki Liki Tu-a; 18:30 podle městského kulturního programu.
- **28. 8. – Slížovica 2026, Agrokomplex Nitra:** začátek 12:00. Darkzin uvádí Horkýže Slíže, Soulfly, Korpiklaani, Ivan Mládek Banjo Band, Vidiek, SPS, Slobodná Európa, Catastrofy, Lanaya, Polemic a Totální nasazení; Hellmagazine doplňuje Dr. Zetor a Symfobia. Marcel Ihnačák je kuchařský host, ne kapelní záznam.
- **16. 10. – Melodka Brno:** Slobodná Európa + Chiki Liki Tu-a; 19:45 (doors 19:00).
- **17. 10. – Barrák Music Club Ostrava:** Slobodná Európa + Chiki Liki Tu-a; 19:45 (doors 19:00).
- **23. 10. – Klub Mír Uherské Hradiště:** Slobodná Európa + Chiki Liki Tu-a; 19:45 (doors 19:00).
- Přidáno 27 účinkujících vazeb, 10 profilů a osm míst. Nové prioritní CZ/SK větve: Horkýže Slíže (punk-rock) a Polemic (ska, Bratislava). Všechny nové event_status zůstávají unknown; TicketLIVE označení „proběhlo“ není samo o sobě post-event potvrzením.
- Další otevřená část archivu: Koľaj 22 Poprad, Stromoradie Prešov, RC Mlyn Vrútky, Sakura Zvolen, Majestic Bratislava, Lucerna Praha a vánoční turné 24.–27. 12. Žádný produkční import.
- Zdroje: https://www.darkzin.cz/archiv-probehlych-akci/slobodna-europa-chiki-liki-tu-a-bratislava-2026/ ; https://www.darkzin.cz/archiv-probehlych-akci/slobodna-europa-chiki-liki-tu-a-zilina-2026/ ; https://www.ajdnes.sk/slobodna-europa--chiki-liki-tu-a/banska-stiavnica/157356 ; https://www.bystricoviny.sk/wp-content/uploads/2026/06/Banskobystricke-kulturne-leto-Program-Jun-Jul-August-September-2026.pdf#page=1 ; https://www.darkzin.cz/archiv-probehlych-akci/slizovica-2026/ ; https://www.hellmagazine.eu/horkyze-slize-okrstia-novy-album-priamo-na-slizovici-do-nitry-mieri-soulfly-aj-korpiklaani/ ; https://www.ticketlive.cz/cs/event/slobodna-europa-chiki-liki-tu-a-brno-16-10-2026 ; https://www.ticketlive.cz/cs/event/slobodna-europa-chiki-liki-tu-a-ostrava-17-10-2026 ; https://www.ticketlive.cz/cs/event/slobodna-europa-chiki-liki-tu-a-uherske-hradiste-23-10-2026 .


## Slobodná Európa – dokončení koncertního seznamu 2026 (2026-12-01)

- **22. 8. – Koľaj 22, Poprad:** Slobodná Európa + Chiki Liki Tu-a, 18:30. Koľaj 22 se po požáru z listopadu 2025 přestěhovala do nových prostor na Murgašově 19; historický prostor u železniční tratě je samostatná lokalita.
- **30. 10. – Stromoradie, Prešov:** Slobodná Európa, 20:00.
- **31. 10. – RC Mlyn, Vrútky:** Slobodná Európa, 20:00.
- **12. 11. – Sakura Klub, Zvolen:** Slobodná Európa, Garage & Tony Ducháček, Bez ladu a skladu; 21:00.
- **13. 11. – Majestic Music Club, Bratislava:** Slobodná Európa, Garage & Tony Ducháček, Chiki Liki Tu-a; 20:00.
- **14. 11. – Lucerna Music Bar, Praha:** Slobodná Európa + Chiki Liki Tu-a; doors 18:00, start 18:45.
- **24. 12. – Randal Club, Bratislava:** Slobodná Európa; Citylife uvádí 22:00, TicketLIVE 22:30, rozpor je zachován v poznámce.
- **26. 12. – Collosseum Club, Košice:** Slobodná Európa, 20:00.
- **27. 12. – Smer Klub 77, Žilina:** Slobodná Európa, 20:00.
- Přidán profil Garage & Tony Ducháček (český underground rock, vznik 1979) a šest míst: Koľaj 22, Stromoradie, RC Mlyn, Sakura Klub, Majestic Music Club a Randal Club. Koľaj 22 je nová adresa po přesunu z vyhořelého prostoru; staré místo u železnice se neslučuje s novým.
- Zpracován celý nalezený seznam 2026; otevřen úkol pro post-event ověření všech 17 koncertů a další průchod kapelou Garage & Tony Ducháček. Všechny nové event_status unknown, žádný produkční import.
- Zdroje: https://www.ajdnes.sk/slobodna-europa--chiki-liki-tu-a/poprad/157361 ; https://www.teraz.sk/presovsky-kraj/kolaj-22-sa-po-poziari-vracia-novy-p/986748-clanok.html ; https://www.ticketlive.sk/sk/event/slobodna-europa-presov-30-10-2026 ; https://www.ticketlive.sk/sk/event/slobodna-europa-vrutky-31-10-2026 ; https://www.ticketlive.sk/sk/event/slobodna-europa-garage-tony-duchacek-zvolen-12-11-2026 ; https://majestic.sk/event-detail/6abccdd59264105a5b6c3997/ ; https://musicbar.cz/cs/program/slobodna-europa-chiki-liki-tu-a-sk/ ; https://www.ticketlive.sk/sk/event/slobodna-europa-bratislava-24-12-2026 ; https://www.ticketlive.sk/sk/event/slobodna-europa-kosice-26-12-2026 ; https://www.ticketlive.sk/sk/event/slobodna-europa-zilina-27-12-2026 .


## Horkýže Slíže – Čarovné tour 2026 (2026-12-01)

- Přidáno všech 20 zastávek podzimního turné 9. 10.–27. 11. 2026: Valašské Klobouky, Drnovice, Brno, Jablonec nad Nisou, Kolín, Karlovy Vary, Kralupy nad Vltavou, Velká Bíteš, Ostrava, Dolní Benešov, Boskovice, Praha (3. a 4. 11. samostatně), Bozkov, Most, Košice, Dačice, Žilina, Banská Bystrica a Bratislava.
- Kolín 17. 10. je doložen jako Horkýže Slíže & Cocotte Minute; vznikl profil Cocotte Minute (český crossover z Prahy).
- Nově 20 akcí a 18 míst. Názvy míst a města jsou ověřené archivem kapely a tour listingem; přesné adresy zatím zůstávají null a budou doplněny samostatným průchodem. Lucerna Music Bar je již existující venue.
- Všech 20 event_status zůstává unknown; tour listing sám o sobě nepotvrzuje skutečné odehrání. Další otevřená práce: jarní a letní festivalová vystoupení Horkýže Slíže a koncertní archiv Cocotte Minute. Žádný produkční import.
- Zdroje: https://www.darkzin.cz/shlednute-kapely/horkyze-slize/ ; https://vikendo.cz/events/horkyze-slize-carovne-tour-2026-most ; https://xticket.sk/koncert-festival/2576-horkyze-slize-carovne-tour-2026---praha---lucerna-music-bar---3112026 ; https://xticket.sk/koncert-festival/2577-horkyze-slize-carovne-tour-2026---praha---lucerna-music-bar---4112026 ; https://www.cocotteminute.org/index.html ; https://www.rockbikefest.cz/archiv/archiv-rock-bike-fest-2019/kapely-2019/cocotte-minute/ .


## Horkýže Slíže – 12 samostatných jarních koncertů 2026 (2026-12-01)

- 19. 2. Pardubice – Žlutý pes, Ke Koupališti 62.
- 20. 2. Šumperk – Dům kultury Šumperk, Fialova 3.
- 21. 2. Olomouc – Sklub, 17. listopadu 43.
- 6. 3. Písek – Kulturní Dům Písek, nábř. 1. máje 1605.
- 7. 3. Tábor – Hotel Palcát, 9. května 2471.
- 12. 3. Praha – Lucerna Music Bar, Vodičkova 704/3.
- 13. 3. Mariánské Lázně – Club Na Rampě (D-Club), Kollárova 707/7.
- 14. 3. Hořovice – Společenský dům, Nádražní 606.
- 20. 3. Fryšták – Kulturní dům, Holešovská 166.
- 21. 3. Studénka – Dělnický dům, 2. května 7.
- 27. 3. Teplice – KNAK, Rooseveltovo nám. 265/3.
- 28. 3. Kadaň – Kulturní dům Orfeum, J. Švermy 824.
- Všech 12 koncertů má jednu doloženou kapelu Horkýže Slíže; přesné začátky ani post-event potvrzení archiv neuvádí. Všechny event_status unknown. Přidáno 12 detailních zdrojů a 11 nových venue; Lucerna byla již v seedu.
- Profil Horkýže Slíže doplněn o původ Nitra, punk-rock a vznik 1992 z jejich kapelního profilu Darkzin. Další otevřená větev: festivalová vystoupení 25.4.–19.9.2026. Žádný produkční import.


## Horkýže Slíže – festivalová větev 2026, první dávka (1. 12. 2026)

- Přidány čtyři zastávky Majálesů: Hradec Králové (25. 4.), Praha (1. 5.), Brno (8. 5.) a Ostrava (16. 5.). Každá akce má 18 účinkujících z doloženého společného seznamu; Brněnský Majáles má navíc čas Horkýže Slíže 23:05 z harmonogramu BVV.
- Přidán Lážo Plážo Fest (12.–13. 6., Štěrkáč Otrokovice) s 12 účinkujícími a časy podle zveřejněného harmonogramu.
- Přidán Ogar Fest (19. 9., fotbalové hřiště TJ Sokol Kunčice pod Ondřejníkem) s pěti účinkujícími a časy hlavní stage podle oficiálního programu.
- Hradecký Majáles nemá v detailu Darkzin potvrzené konkrétní venue; zůstává bez vazby na místo. Ostatní místa mají adresu z event listingu nebo oficiálního zdroje.
- Všech šest event_status zůstává unknown a účasti announced; bez post-event potvrzení nelze plánovaný program považovat za skutečně odehraný. Nové profily performerů bez samostatného ověření jsou unclassified.
- Zdroje: https://www.majales.cz/artist/ ; https://www.bvv.cz/pronajmy/aktuality/vystaviste-rozezni-brnensky-majales ; https://www.inzlin.info/downloads/inZlin_duben_2026.pdf#page=51 ; https://ogarfest.cz/program-ogarfest/ ; https://art.ceskatelevize.cz/kulturni-prehled/ogar-fest-aneb-september-fest-po-nasimu-2026/0DtDC ; jednotlivé detailní stránky Darkzin jsou zapsány v source_26.json.


## Horkýže Slíže – série Rock in 2026 (1. 12. 2026)

- Přidáno 14 festivalových akcí série Rock in: 23.5. České Budějovice (Pivovar Samson), 30.5. Jaroměř (pevnost Josefov), 5.6. Jihlava, 6.6. Loket, 12.6. Ostrava (Dolní oblast Vítkovice), 13.6. Moravský Krumlov, 18.6. Kačina, 19.6. Pardubice, 25.6. Protivín, 27.6. Chomutov, 8.8. Ústí nad Labem, 14.8. Slavkov, 15.8. Rohozec a 22.8. Konopiště.
- Z detailů Darkzin převzaty pouze jmenovitě uvedené kapely; stránky u line-upu končí „a další“, proto nejsou sestavy označeny jako kompletní. Časy začátku akce jsou 14:00 podle jednotlivých detailů.
- Přidáno 13 nových míst (Dolní oblast Vítkovice již v seedu byla) a tři minimální profily Traktor, Dymytry a Koblížci!, zatím unclassified do ověření jejich profilů.
- Všech 14 event_status unknown a účasti announced; bez post-event reportů nelze potvrdit odehrání ani kompletní line-up. Žádný produkční import.


## Horkýže Slíže – další festivaly červenec až září 2026 (1. 12. 2026)

- Přidáno 4. Frymburské kulturní léto (25.7., Horkýže Slíže + Morčata na útěku), Prague Open Air (28.7., samostatný koncert Horkýže Slíže), Brod 1995 (22.8., deset jmenovitých interpretů), 69. Žatecké slavnosti/Dočesná (4.–5.9., šest jmen), Banícky jarmok (4.–6.9., osm jmen) a Rock in Olomouc (12.9., pět jmen).
- Přidáno pět míst: Pláž Frymburk, Výstaviště Praha Holešovice, Areál Kutilka, Letní kino Žatec a Korunní pevnůstka Olomouc. U Baníckého jarmoku zůstává venue null, protože detail neuvádí konkrétní prostor.
- U vícedenních festivalů jsou uloženi pouze jmenovitě uvedení interpreti; u Brod 1995, Dočesné, Baníckého jarmoku a Rock in Olomouc zdroj naznačuje další účinkující, takže sestavy nejsou úplné.
- Všech šest event_status unknown, účasti announced; bez post-event důkazů nelze tvrdit, že se všechny sety odehrály. Žádný produkční import.


## Hrdinové nové fronty – Punk Picnic 15 a historická větev (2026-12-01)

- Aktivní výzkum byl na pokyn uživatele přepnut z Horkýže Slíže na HNF (Hrdinové nové fronty). Větev Horkýže Slíže se dále nerozšiřuje.
- Založen profil Hrdinové nové fronty: punková kapela z Jihlavy, původní období 1985–1988, původní sestava Petr „Biafra“ Štěpán, Pavel „Naci“ Štěpán a Leoš „Kosťa“ Kostelecký. Profil a historické milníky dokládá Česká televize / Bigbít; Bandzone slouží jako doplňkový profil.
- Přidán event PUNK PICNIC 15 (6. 8. 2022), Kulturní areál Kamenité, Vyšní Lhoty. PUNKGEN post-event report potvrzuje skutečné vystoupení HNF, Davové psychózy, Šanov 1 a Hasiaci prístroj; Darkzin archiv místa uvádí šestici včetně Nekultúry a AQVA SILENTIA.
- Účasti Nekultúra a AQVA SILENTIA zůstávají announced, protože je zatím dokládá pouze archivní line-up. Časy HNF ani začátek celé akce nejsou doloženy a zůstávají null.
- Přidáno místo Kulturní areál Kamenité, Vyšní Lhoty 159; GPS převzata z Darkzin a čeká na ověření proti oficiálnímu zdroji.
- Nově 6 kapelních profilů, 1 event, 1 venue a 4 zdroje. Počty po zápisu: 250 kapel, 129 akcí, 113 míst, 314 zdrojů. Všechny entity pending. Produkční import zakázán.
- Další úlohy: historické koncerty HNF 1985–1988 (Zborná, Rockfest, Rock bilance 88, Ostrava), další koncerty po návratu v roce 2022 a návaznost přes členy na XIII. století.
- Zdroje: https://www.ceskatelevize.cz/specialy/bigbit/kapely/2662-hrdinove-nove-fronty-hnf/ ; https://bandzone.cz/hnf ; https://www.punkgen.sk/reporty.php?id=740 ; https://collaborate.darkzin.cz/mista-cesko/kulturni-areal-kamenite/ .


## Hrdinové nové fronty – Rockfest ’88 (2026-12-01)

- Přidán samostatný event **Rockfest ’88 – Tvrdé jádro**, 1. 4. 1988, Malý sál Paláce kultury, Praha. Jde o konkrétní páteční scénu, nikoli celý třídenní festival.
- Archivní plakát reprodukovaný v publikaci ÚSTR uvádí začátek programu v 17:00 a sedm účinkujících: Radegast, F.P.B., Majklův strýček, VZ, Zona A, HNF a Už jsme doma. Česká televize nezávisle potvrzuje vystoupení HNF na Rockfestu 1988.
- Účast HNF je confirmed; ostatních šest kapel je zatím announced, protože samotný plakát dokládá program, nikoli skutečné odehrání každého setu. Časy jednotlivých vystoupení zůstávají null. Identita VZ je nevyřešena.
- Přidáno šest minimálních profilů účinkujících a samostatný historický záznam místa **Palác kultury – Malý sál**. Adresa a GPS místa zůstávají null.
- Koncertní archiv Zona A navíc uvádí Rock Bilance 88 v Lucerně dne 4. 12. 1988 s HNF; tato akce zatím zůstává otevřenou úlohou k samostatnému zpracování.
- Po této dávce: 256 kapel, 130 akcí, 114 míst, 317 zdrojů. Všechny entity pending. Produkční import zakázán.
- Zdroje: https://www.ustrcr.cz/wp-content/uploads/2017/10/Kazdodenni-zivot_pdf.pdf#page=176 ; https://www.ceskatelevize.cz/specialy/bigbit/kapely/2662-hrdinove-nove-fronty-hnf/ ; https://www.zonaa.sk/koncerty.html .


## Hrdinové nové fronty – Rock Bilance ’88 a poslední koncert (2026-12-01)

- Přidán event **Rock Bilance ’88**, 4. 12. 1988, Lucerna – Velký sál, Praha. Záznam je oddělen od Lucerna Music Baru; jde o historický velký sál Paláce Lucerna.
- Dobová recenze ve fanzinu Za 2 piva popisuje skutečné vystoupení MCH Bandu, Echtu, Psích vojáků, Egypta, Krásných nových strojů, Zóny A, HNF a Michael's Uncle. HNF zde oznámili konec původní činnosti, ale později ještě odehráli závěrečný koncert v ostravském Žaláku.
- Přesné datum 4. 12. 1988 uvádí archiv Zona A a Concert Archives. Záhlaví dobového fanzinu nese 3. 12. 1988; může jít o datum vydání čísla, nikoli koncertu. Rozpor zůstává otevřen k ověření primárním plakátem.
- Majklův strýček a Michael's Uncle jsou vedeny jako jeden profil s aliasem, nikoli jako dvě kapely. Přidáno pět nových minimálních profilů: MCH Band, Echt, Psí vojáci, Egypt a Krásné nové stroje. Line-up nemusí být kompletní; jsou uvedeny všechny kapely jmenovitě popsané recenzí.
- Přidáno historické venue Lucerna – Velký sál, oddělené od Lucerna Music Baru. Přidány dva zdroje.
- Po dávce: 261 kapel, 131 akcí, 115 míst, 319 zdrojů. Všechny entity pending. Produkční import zakázán.
- Zdroje: https://files.scriptum.cz/scriptum/za-2-piva/za-2-piva_1988_64_ocr.pdf#page=4 ; https://www.zonaa.sk/koncerty.html ; https://www.concertarchives.org/bands/michael-s-uncle .


## Hrdinové nové fronty – skutečně poslední koncert v ostravském Žaláku (2026-12-01)

- Opravena chronologie: Rock Bilance ’88 v Lucerně (4. 12. 1988) nebyla posledním odehraným koncertem HNF. Kapela zde oznámila ukončení původní činnosti, ale následně ještě vystoupila v Ostravě.
- Přidán event **Hrdinové nové fronty – poslední koncert v Žaláku**, 11. 12. 1988, Klub Žalák, Ostrava-Mariánské Hory. Magazín Patriot uvádí přesné datum, HNF, Masomlejn a Buřinky II; rozhovor s Petrem Štěpánem potvrzuje, že šlo o poslední koncert a že jeho záznam vyšel na trojalbu *Svět se posral*.
- Přidáno historické venue Klub Žalák, Přemyslovců 38/503. Magazín Patriot dokládá rockovou etapu od roku 1986 a historickou identitu sálu hostince; adresa je doplněna z katalogového zdroje. Konec provozu rockového klubu není doložen.
- Přidány minimální profily Masomlejn a Buřinky II; obě kapely zůstávají unclassified do ověření identity a žánru.
- Opraven popis Rock Bilance: šlo o koncert, na kterém HNF oznámili konec, nikoli o jejich poslední odehrané vystoupení.
- Po dávce: 263 kapel, 132 akcí, 116 míst, 322 zdrojů. Všechny entity pending. Produkční import zakázán.
- Zdroje: https://www.patriotmagazin.cz/zalak-kdysi-knajpa-ockeru-dnes-ji-drzi-marianskohorsti-patrioti-a-stamgasti?regionId=1 ; https://www.idnes.cz/ostrava/zpravy/ostravske-stopy-petr-stepan-hudba-xiii-stoleti-gotic-rock-punk-hudba-ostrava.A260330_897505_ostrava-zpravy_dmk ; https://www.restaurantguru.com/Novy-Zalak-Ostrava .


## Hrdinové nové fronty – návaznost na XIII. století (2026-12-01)

- Rozšířen již existující minimální profil `band-xiii-stoleti`; nový duplicitní záznam nevznikl. Doplněna Jihlava, žánr gothic rock a společné členství Petra a Pavla Štěpánových v HNF a XIII. století.
- Návaznost kapel dokládá iDNES: XIII. století vzniklo na troskách HNF a sestavu debutového alba Amulet tvořili mimo jiné bratři Petr a Pavel Štěpánovi. Pavel je jako člen obou kapel uveden také v databázi CzechMusic.
- Rok vzniku XIII. století zůstává null: Darkzin uvádí 1989, GoOut 1990 a další historické texty 1991. Rozpor se nesjednocuje odhadem.
- V seedu už byla XIII. století uvedena v programu Slánského festivalu Valník No. 27 (21.–22. 8. 2026); existující event se neduplikoval.
- Přidáno pět zdrojů. Otevřen úkol pro úplný průchod koncertního archivu XIII. století 2026, s důrazem na kontrolu existujících eventů a doplnění pouze chybějících vazeb.
- Po dávce: 263 kapel, 132 akcí, 116 míst, 327 zdrojů. Produkční import zakázán.
- Zdroje: https://goout.net/cs/xiii-stoleti/pzmmkgb/ ; https://www.darkzin.cz/shlednute-kapely/xiii-stoleti/ ; https://www.idnes.cz/kultura/hudba/xiii-stoleti-hrdinove-nove-fronty-petr-stepan.A220628_103026_hudba_jgo ; https://www.czechmusic.net/artist.php?id=2646-Pavel-Stepan&lang=CZ .


## Hrdinové nové fronty – Zborná, 10 let punku a Rockfest ’87 (2026-12-01)

- **2. 11. 1985 – Přehlídka punkových skupin, Zborná u Jihlavy:** potvrzeno jako první oficiální vystoupení HNF. Datum a místo uvádí iDNES v rozhovoru s Petrem Štěpánem; ČT Bigbít eviduje dochovaný záznam „Zborná 1985“ s HNF. Fyzický sál a další účinkující zůstávají neznámí. Přidán event `event-hnf-premiere-zborna-1985-11-02-jihlava`.
- **4. 10. 1986 – 10 let punku:** kapelní historie Punk Schrott uvádí, že HNF zde naposledy uvedli program Válka. Město, místo a další line-up nejsou doloženy; ponecháno null. Přidán event `event-hnf-10-let-punku-1986-10-04`.
- **24.–26. 4. 1987 – Rockfest ’87:** přidán samostatný vícedenní festival v Paláci kultury v Praze. PHR a archivní live záznam potvrzují vystoupení HNF; popis nahrávky uvádí 24. 4. jako den setu, ale není potvrzen primárním programem. Fotogalerie Punk.cz zachycuje také FPB, Majklův strýček, Modré Tanky, Radegast a Zónu A; program není úplný. Přidán event `event-rockfest-87-1987-04-24-26-praha`.
- Přidán samostatný záznam budovy Paláce kultury (`venue-palac-kultury-praha`), odlišený od již existujícího Malého sálu, a minimální profil Modrých Tanků (`band-modry-tanky`). Identita Modrých Tanků zůstává neověřená.
- U Punk Picnic 15 (6. 8. 2022) doplněn Mirek Paleček jako baskytarista živého návratu HNF. Návrat 2021 byl studiovým projektem, nikoli doloženým veřejným koncertem. Ve veřejně dohledaných zdrojích nebyl nalezen další živý koncert HNF po Punk Picnic 15.
- Po dávce: **264 kapel, 135 akcí, 117 míst, 335 zdrojů** podle `_index.json`. Všechny entity pending. Produkční import zakázán.
- Otevřené úlohy: dohledat sál a kompletní line-up Zborné; určit místo akce 10 let punku; rozklíčovat koncertní šňůru HNF 1987 a premiéru Obyčejných hrdinů; dohledat datum a line-up Live Brno-Musilka 1988; ověřit identitu Modrých Tanků.
- Zdroje: https://www.idnes.cz/jihlava/zpravy/pribeh-punkera-petra-stepana-z-doby-hrdinu-nove-fronty-v-jihlave.A150910_2190582_jihlava-zpravy_mv ; https://www.punk.cz/index.asp?menu=3&record=10272 ; https://www.punk.cz/index.asp?menu=1852&record=7972 ; https://www.dvorana-rakovnik.cz/z-historie-bigbitu-na-rakovnicku-61.html ; https://www.punkrock.cz/hrdinove-nove-fronty---punk-a-pogo-rockfest-87/ ; https://www.youtube.com/watch?v=31ngZv_biJo ; https://www.praguecc.cz/ .


## Hrdinové nové fronty – Bratislava 1987: Rockový kolotoč a Čertovo kolo (2026-12-01)

- **11. 4. 1987 – Rockový kolotoč, Mladá Garda, Bratislava:** přidán event s HNF, Zónou A a Masomlejnem. Datum a místo dokládá archiv Zóny A; dochovaná nahrávka HNF potvrzuje koncert v areálu Mladá Garda a setlist.fm uvádí sedm skladeb. Přesný sál v areálu není znám. Přidán venue `venue-mlada-garda-bratislava`.
- **26. 10. 1987 – Čertovo kolo, Športová hala Pasienky, Bratislava:** přidán event s kompletním doloženým pořadím 11 účinkujících: Krokoband, HNF, Zóna A, Bez ladu a skladu, Krásné nové stroje, Ciment, Tublatanka, PVO (Psí vojáci), Z kopce, Dunaj a Laura a její tygři. Přesné datum, halu a pořadí popisuje dobový report v Západočeském průseru; archiv Zóny A nezávisle potvrzuje část programu a Fragment-K přináší dobovou recenzi. Přidán venue `venue-sportova-hala-pasienky-bratislava`.
- PVO je oficiální krycí označení Psích vojáků („Psí vojáci osobně“), nikoli samostatná kapela; doplněno jako alias do existujícího profilu.
- Přidáno pět nových profilů účinkujících a indexován dříve existující neindexovaný profil Krokobandu.
- Po dávce: **270 kapel, 137 akcí, 119 míst, 344 zdrojů** podle `_index.json`. Všechny entity pending. Produkční import zakázán.
- Otevřené úlohy: koncertní šňůra HNF 1987 (včetně listopadových Drahovic), premiéra Obyčejných hrdinů, Live Brno-Musilka 1988, přesný sál a úplný program Zborné 1985, místo koncertu 10 let punku a identita Modrých Tanků.
- Zdroje: https://www.zonaa.sk/koncerty.html ; https://www.youtube.com/watch?v=uVoCQH2BbeI ; https://www.setlist.fm/setlist/hrdinove-nove-fronty/1987/unknown-venue-bratislava-slovakia-3f9a1d7.html ; https://files.scriptum.cz/scriptum/zapadoceskej-pruser/zapadoceskej-pruser_2_ocr.pdf#page=23 ; https://files.scriptum.cz/scriptum/fragment_k/fragment-k_1988_1_ocr.pdf#page=91 ; https://garda.sk/ ; https://zastupitelstvo.bratislava.sk/data/att/51710.pdf ; https://register-architektury.sk/objekt/126-sportova-hala-pasienky .


## Hrdinové nové fronty – předchůdné vystoupení Vylízaných palic v Henčově (2026-12-01)

- Přidán event `event-hnf-vylizany-palice-hencov-1985`: festival v Henčově u Jihlavy v létě 1985, na kterém stejné trio později známé jako HNF vystoupilo jednorázově pod názvem Vylízaný palice. Paměť národa a Příběhy našich sousedů uvádějí léto 1985; ČT Bigbít uvádí září 1985. Přesný den a sál nejsou známy, proto `date_from`, `date_to` a venue zůstávají null.
- Dobová reportáž Punk Maglajz uvádí program Sidol, Parta Brusiče Karhana, Franta Mast a závěrečné dvě skladby Vylízaných palic. Přidány profily těchto tří kapel.
- Přidán profil Admirál Bob a propojení na předchozí působení Petra Štěpána (Admirál Bob) a Pavla Štěpána s Leošem Kosteleckým (Sidol). Vylízaný palice jsou evidováni jako jednorázový předchůdný název tria, nikoli samostatná trvalá kapela.
- Po dávce: **274 kapel, 138 akcí, 119 míst, 347 zdrojů** podle `_index.json`. Všechny entity pending. Produkční import zakázán.
- Zdroje: https://www.pametnaroda.cz/cs/stepan-pavel-20170216-0 ; https://www.pribehynasichsoused.cz/media/Pavel-%C5%A0t%C4%9Bp%C3%A1n-%C5%BEivotopis.pdf ; https://www.punk.cz/index.asp?menu=3&record=10574 ; https://www.ceskatelevize.cz/specialy/bigbit/kapely/2662-hrdinove-nove-fronty-hnf/ .


## Hrdinové nové fronty – Drahovce, listopad 1987 (2026-12-01)

- Přidán event `event-hnf-drahovce-dom-kultury-1987-11-unknown`: koncert Zóny A a HNF v Domě kultury v Drahovcích. Koncertní archiv Zóny A uvádí `??.11.1987`, takže přesný den zůstává null.
- Název Dom kultúry je převzat z archivu; venue_key a adresa zůstávají null, dokud nebude ověřena historická identita sálu.
- Po dávce: **274 kapel, 139 akcí, 119 míst, 348 zdrojů** podle `_index.json`. Všechny entity pending. Produkční import zakázán.
- Zdroj: https://www.zonaa.sk/koncerty.html .


## Hrdinové nové fronty – Live Brno-Musilka (1988)

- Přidán event `event-hnf-live-brno-musilka-1988` na základě katalogu dochovaných nahrávek ČT Bigbít. Koncert HNF v Brně je doložen na úrovni roku 1988; přesné datum a další účinkující nejsou uvedeni, proto datum zůstává null.
- Přidán venue `venue-lidovy-dum-musilka-brno`, Lidový dům Musilka, Musilova 2, Brno-Husovice. Oficiální KS Omega rozlišuje Lidový dům Musilka na Musilova 2 od svého sídla na Musilova 2a; zapsána je adresa kulturního domu.
- Po dávce: **274 kapel, 140 akcí, 120 míst, 349 zdrojů** podle `_index.json`. Všechny entity pending. Produkční import zakázán.
- Zdroje: https://www.ceskatelevize.cz/specialy/bigbit/kapely/2662-hrdinove-nove-fronty-hnf/ ; https://www.ksomega.cz/pronajmy-a-vylepy/prostory/1 .


## Hrdinové nové fronty – premiéry programů a festival Бджола-88 (2026-12-01)

- **Duben 1986 – koncertní premiéra Války:** ČT Bigbít uvádí, že HNF představili program Válka živě poprvé v dubnu 1986. Přidán event `event-hnf-valka-live-premiere-1986-04-unknown`; den, město a venue zůstávají neznámé.
- **Březen 1987 – premiéra Obyčejných hrdinů:** Punk Schrott a ČT Bigbít uvádějí březen 1987; Punk Schrott dodává publikum cca 250 osob v sále pro 100. Přidán event `event-hnf-obycejni-hrdinove-premiere-1987-03-unknown`; přesný den a venue zůstávají neznámé.
- **1988 – Бджола-88 / Vítr přeměn, Dněpropetrovsk:** Pavel Štěpán v Paměti národa potvrzuje dvě vystoupení HNF na festivalu Vítr přeměn v Dněpropetrovsku. Organizátor Valerij Ljubčenko v ZN.ua identifikuje svůj druhý mezinárodní festival Бджола-88 jako akci se stejným druhým názvem Ветер перемен. Přidán event `event-hnf-bdzola-88-dnepropetrovsk-unknown`; datum, fyzické místo a úplný line-up nejsou doloženy.
- **Henčov 1985 – upřesnění programu:** ČT profil Závodničky 5 potvrzuje její koncertní premiéru na henčovské akci v roce 1985 a další vystoupení ve Zborné a Pístově. Přidán profil `band-zavodnicka-5` a confirmed vazba na Henčov. Podle svědectví Pavla Štěpána byl Sidol na akci pozván, ale Bedřich Musil nemohl dorazit; Petr Štěpán jej pro tento večer zastoupil v sestavě Vylízaný palice. Sidol je proto v line-upu pouze announced, nikoli confirmed. Doplněna sestava Sidolu: Pavel Štěpán, Leoš Kostelecký, Bedřich Musil.
- Svědectví Paměti národa dále potvrzuje, že HNF pořádali koncerty ve Zborné, Pístově a Jíříně a zvali Závodničku 5, Partu Brusiče Karhana a Frantu Mast. Konkrétní data a line-upy nejsou uvedeny; otevřeny samostatné úlohy pro Pístov a Jířín.
- Po dávce: **275 kapel, 143 akcí, 120 míst, 352 zdrojů** podle `_index.json`. Všechny entity pending. Produkční import zakázán.
- Zdroje: https://www.ceskatelevize.cz/specialy/bigbit/kapely/2662-hrdinove-nove-fronty-hnf/ ; https://www.punk.cz/index.asp?menu=3&record=10272 ; https://www.memoryofnations.eu/en/stepan-pavel-20260719-0 ; https://zn.ua/ART/otkroveniya_v_stile_rok_ispoved.html ; https://www.ceskatelevize.cz/specialy/bigbit/ceskoslovensko/kapely/3978-zavodnicka-5/ .


### Doplnění – sportovní hala v Dněpropetrovsku (2026-12-01)

- Rozhovor Petra Štěpána pro iDNES nezávisle potvrzuje koncert HNF v Dněpropetrovsku v roce 1988 a upřesňuje, že se konal v obrovské zaplněné sportovní hale. Do eventu `event-hnf-bdzola-88-dnepropetrovsk-unknown` doplněn obecný textový údaj `Sportovní hala (název nezjištěn)`; venue_key a adresa zůstávají null, protože konkrétní objekt nebyl identifikován.
- Aktuální počty: **275 kapel, 143 akcí, 120 míst, 353 zdrojů**. Produkční import zakázán.
- Zdroj: https://www.idnes.cz/jihlava/zpravy/pribeh-punkera-petra-stepana-z-doby-hrdinu-nove-fronty-v-jihlave.A150910_2190582_jihlava-zpravy_mv .


### Doplnění – Zborná, „Vzpomínání na Sida Viciouse“ (2026-12-01)

- Historický článek Punk.cz uvádí účast HNF na akci „Vzpomínání na Sida Viciouse“ dne 1. února ve Zborné u Jihlavy. Rok není uveden. Přidán samostatný event `event-hnf-sid-vicious-memorial-zborna-unknown-year`, oddělený od premiéry HNF 2.11.1985; přesné datum, venue a line-up zůstávají neznámé.
- Otevřena úloha k dohledání původního článku Vokno, roku, sálu a úplného programu.
- Po dávce: **275 kapel, 144 akcí, 120 míst, 354 zdrojů** podle `_index.json`. Všechny entity pending. Produkční import zakázán.
- Zdroj: https://www.punk.cz/index.asp?menu=623&record=9696 .


### Bibliografické upřesnění – Vokno 11/1986 (2026-12-01)

- Původní článek Václava Žufana „Punk made in Czechoslovakia? Punk v Čechách? Žije dál nebo je tu po smrti?“ byl bibliograficky identifikován ve Voknu č. 11/1986, s. 37–41; číslo vyšlo na podzim 1986. To naznačuje, že akce „Vzpomínání na Sida Viciouse“ 1. února ve Zborné mohla proběhnout 1.2.1986. Původní text však rok akce výslovně neuvádí, proto event date zůstává null a rok se neukládá jako potvrzený.
- Aktuální počty: **275 kapel, 144 akcí, 120 míst, 355 zdrojů**. Produkční import zakázán.
- Zdroje: https://scriptum.cz/cs/periodika/vokno ; https://files.scriptum.cz/scriptum/pomucky/kudlackova_vybrane-samizd-casop-1979-89_txt.pdf#page=25 .


## Zastávka Mileč – koncertní síť do hloubky 3 (1. 12. 2026)

- Založen profil **Zastávka Mileč** (Plzeň, punk, 1983–1984) podle ČT Bigbít a rozhovoru s Petrem Škabradou. Sestava: Déma (Petr Škabrada), Jožžin (Rudolf Procházka), Bowí (Daniel Nakládal). Přejmenování na M.P. Provoz je uvedeno jako doložená varianta, ale jeho přesný status zůstává poznámkou.
- Založen profil **Bon Pari** (Příbram, punk/new wave) a propojen se Zastávkou Mileč jako její předkapelou. Pamětnická vzpomínka Honzy Suka popisuje zaplněný sál v neidentifikované jihočeské vesnici; Punk.cz navíc uvádí Mládežnický klub za Prahou. Není prokázáno, zda jde o jeden, nebo dva koncerty, proto je uložen pouze jeden nerozlišený event.
- Přidán event **Punková svatba ve Slunečné – derniéra Zastávky Mileč**. ČT potvrzuje září 1984 a obec Slunečná u České Lípy; přesný den, objekt a další účinkující zůstávají neznámí.
- Přes Bon Pari rozšířena síť na **Beat Salon 1983**: Moped zvítězil, Společenství Bédy Foltýna skončilo druhé a Bon Pari třetí. Založeny minimální profily Mopedu a Společenství Bédy Foltýna, bez dalšího rozšiřování jejich koncertní historie.
- Nové otevřené úlohy: rozlišit obě předskakování Bon Pari a dohledat jejich data/místa; identifikovat sál punkové svatby; dohledat přesný termín, místo a celý program Beat Salonu 1983.
- Žádné venue nebylo založeno bez doložené fyzické identity. Všechny nové entity zůstávají pending. Produkční import neproveden.

Aktuální počty po dávce: **279 kapel, 147 akcí, 120 míst, 363 zdrojů**.


## Znouzectnost – koncertní síť do hloubky 3 (1. 12. 2026)

- Aktualizován existující profil **Znouzectnost / ZNC**: Plzeň, založení 1986, zakládající sestava Caine, Déma, Golda a Jožžin; doplněny zdroje ČT Bigbít, oficiální archiv kapely a Plzeňský deník.
- Přidána doložená koncertní chronologie: první veřejné vystoupení v plzeňském VŠ klubu OKO 26.11.1986 (OPM, Tančírna, PVC); I. Hodokvas v Božkově 5.9.1987 (Bradavice); Božkov 29.9.1987 (OPM); klub OKO 18.11.1987 a Koterov 21.11.1987 (Minstrel, OPM, Ložisko); Dasnice 20.2.1988 (Luncheonbeat, Beatové družstvo, Ložisko); Opatov 11.6.1988 (Helmutova stříkačka, OPM, F.A.S., Do řady!, Masomlejn); Dýšina 18.6.1988; Sokolka u Plas 16.7.1988; Karlovy Vary M-klub 7.10.1988; městské kolo Rockfestu v KD Šeříkovka 23.10.1988; živé nahrávání Happy Xmas v Sboru Karla Farského 17.12.1988.
- Přesná data a účasti vycházejí primárně z oficiální koncertní chronologie ZNC; Karlovy Vary jsou potvrzeny také oficiálním videem. U prvního Oka je nezávislé potvrzení Plzeňským deníkem; Opatov podporuje také katalog živé nahrávky F.A.S.
- Třetí hrana s návazností na již existující síť: **Znouzectnost → Opatov 11.6.1988 → Masomlejn → Rockový kolotoč 11.4.1987** (Mladá Garda, Bratislava; existující event z HNF/Zóny A větve).
- Založeny minimální profily OPM, Tančírna, PVC, Bradavice, Minstrel, Kuličkové ložisko, Luncheonbeat, Beatové družstvo, Gigantická pauza, Helmutova stříkačka, F.A.S., Do řady!, Po čtyřech, Velký žert a Ložisko. U Ložiska není zatím prokázána totožnost s Kuličkovým ložiskem; všechny profily zůstávají unclassified, pokud původ/žánr není doložen.
- Založena místa VŠ klub OKO (bez neověřené úplné adresy), KD Šeříkovka (Šeříková 2428/13) a Sbor Karla Farského (Husova 1). U dalších akcí jsou venue ponechána neurčená, pokud archiv uvádí pouze město, hospodu nebo obecný popis.
- Otevřené úlohy: ověřit úplný line-up Opatova a prvního Oka; pokračovat zbývajícími koncerty 1988; prověřit rozpor posledního koncertu Jožžina (stručná historie uvádí 25.9.1987, chronologie 29.9.1987).
- Produkční import neproveden.

Aktuální počty po dávce: **294 kapel, 159 akcí, 123 míst, 372 zdrojů**.


## Bon Pari – historická vazba na E!E (2026-12-01)

- **Bon Pari → E!E:** ČT Bigbít, Punk.cz a regionální zpráva potvrzují, že vystupování Bon Pari bylo hlavním impulsem ke vzniku příbramské punkové kapely E!E na podzim 1987. Existující profil E!E byl doplněn o původní sestavu a vazbu na Bon Pari.
- **Koncertní premiéra E!E:** zapsán event `event-ee-premiere-podarilu-1988-01-pribram` v hospodě U Podařilů v Příbrami. ČT Bigbít a Punk.cz uvádějí leden 1988, Zprávy Příbram léto 1988; přesný den a datum zůstávají null do ověření.
- **Místo:** přidáno historické venue `venue-hospoda-u-podarilu-pribram` na náměstí T. G. Masaryka. Městský zpravodaj lokalizuje historický hotel/hostinec U Podařilů na západní frontě náměstí; číslo popisné není doloženo.
- Cesta hloubky 3: Bon Pari → E!E (historický vliv) → koncertní premiéra E!E → Hospoda U Podařilů. Žádný produkční import.
- Další úkol: ověřit leden vs. léto 1988 a projít koncertní historii Bon Pari 1983–1986 včetně dvojkoncertů Na Chmelnici a v Gongu.
- Po dávce: **294 kapel, 160 akcí, 124 míst, 376 zdrojů**.


## Radegast – havířovská hardcore-punková síť (2026-12-01)

- Radegast (Havířov, 1981–1993) doplněn podle ČT Bigbít a CzechMusic; žánr hardcore punk, členové a časové souvislosti.
- Přidány profily Klec, IQ:60, Krach, Brachyblast a Hlavy 2000.
- Přidán historický koncert Klec, Radegast, IQ:60 a Brachyblast v ostravské restauraci Družba. Datum i přesná adresa zůstávají null; žádné venue nebylo založeno.
- Radegast na Rockfestu ’88 – Tvrdé jádro 1. 4. 1988 potvrzen jako skutečný účinkující podle ČT Bigbít; existující event byl aktualizován, nikoli duplikován.
- Personální síť: Milan Jonšta (Hlavy 2000, Krach, Radegast), Jaroslav Sonnek (IQ:60/Radegast), Jiří Prokš a Dana Kalous (Radegast/Masomlejn), Jiří Pavlica (Klec/Radegast).
- Hloubka 3 doložena přes společný koncert Družba a přes program Rockfestu ’88; další větev přes Masomlejn je personální, nikoli samostatný event.
- Otevřeno: Družba datum/adresa, krajské kolo Rockfestu Ostrava 1987, koncertní data 1985–1989.
- Po dávce: **299 kapel, 161 akcí, 124 míst, 383 zdrojů**. Produkční import zakázán.


## IQ:60 – koncertní síť a návrat (2026-12-01)

- Opraven profil IQ:60 podle ČT Bigbít a přímého rozhovoru se Semišem. Kapela vznikla na přelomu 1981/82, první sestava skončila v roce 1984, obnovená sestava působila v letech 1987–1988 a další návrat inicioval Zrzek v roce 2015.
- Historické koncertní body: Létorocky v Žilině (prosinec 1982; s Krach a Třírychlostním Pepíčkem), Valná hromada v Praze (únor 1983; IQ:60 spontánně zahráli několik skladeb, další den na jiném místě nebyli vpuštěni), koncertní sezóna 1983 (Praha-Strašnice, Ostrava-Radvanice, Hnojník, Třanovice) a obnovená sestava 1987–1988 (Havířov, Třanovice, Ostrava, Janovice u Frýdku-Místku). Všechny nedatované uzly mají otevřené ověřovací úkoly.
- Voknoviny 1988 přinášejí dobovou reportáž z přehlídky v Třanovicích na začátku října v místním kulturním domě; vystoupili Radegast, PBK & Blues, IQ:60 a Brachyblast. Rok konání není uveden, proto nebyl odhadnut.
- Přidán event 18.9.2021 v Rock Hill music clubu: Inseminační stanice, IQ:60 a Mletý Standard. Archiv Bandzone jej uvádí jako proběhlý koncert, ale bez samostatného post-event dokladu zůstává event_status unknown.
- Přidán koncert IQ:60 – 44 let (3.10.2026, Rock Hill music club, Ostrava) s Mletým Standardem a The Thinners; Bandzone a Bandsintown potvrzují datum a program.
- Přidán Punkdistrofest Vol. II (10.10.2026, Modrá Vopice, Praha), kompletní program 11 kapel. Video IQ:60 z 24.11.2026 potvrzuje jejich vystoupení; ostatní účasti zůstávají announced.
- Nové profily: Mletý Standard, The Thinners (PL), Posilový autobus, Rumble Ansamble a Zvýšený riziko. Všechny nové entity pending.
- Po dávce: **304 kapel, 164 akcí, 124 míst, 396 zdrojů**. Produkční import neproveden.


- Do aktuálního seed katalogu znovu zapsán profil `band-iq-60-cz` včetně osmi doložených diskografických položek. Vznik 1981/82 zůstává `formed:null`; u vydání `Punk'n'roll` je zachován rozpor ČT 2001 / Bandzone 2000 / Czech Blade 2020.
- Založeny historické eventy `event-iq60-letorocky-zilina-1982-12` (prosinec 1982; Krach a Třírychlostní Pepíček), `event-iq60-valna-hromada-praha-1983-02`, `event-iq60-ostrava-radvanice-1983`, `event-iq60-hnojnik-1983` a `event-iq60-tranovice-showcase-unknown-year`.
- Třanovická dobová reportáž potvrzuje celý line-up v pořadí PbK I, Adolf Morgenstern, Radegast, PBK & Blues, IQ:60, Brachyblast a Druhá směna kovošrotu. Rok a přesný den nejsou uvedeny; nelze potvrdit, zda jde o koncert Třanovice zmíněný ČT v roce 1983.
- Založeny profily Krach, Třírychlostní Pepíček, Radegast, PBK & Blues, Brachyblast, PbK I, Adolf Morgenstern a Druhá směna kovošrotu. Založena místa VŠD Žilina a Kulturní dům Třanovice pouze na úrovni `event_listing_only`, bez domýšlení adres.
- Kontrola aktuálního indexu a všech nových JSON: **16 kapel, 12 akcí, 5 míst, 30 zdrojů, 0 turné**; 22 nových objektů načteno, žádné chybné source/band/event/venue vazby. Produkční import neproveden.
- Další krok: ověřit třanovickou možnou duplicitu, dohledat přesná data a místa koncertů 1987–1988 a projít koncertní archiv Bandzone od comebacku v roce 2015 včetně kompletních line-upů a post-event potvrzení.
## Čertůf punk – svitavská punková síť (2026-12-01)

- Založen profil Čertůf punk (Svitavy, 1988, punk). Střílek Records potvrzuje původní sestavu Fifi, Čabas, Blondýn a půjčované bubeníky; v roce 1989 nastoupil Ludwig, později Samba. Fifi odešel v listopadu 2005, Kočka ze Sněžný Slepoty jej nahradil a kapela obnovila činnost v květnu 2006.
- Přidán Úmrtí Sida fest 7.–8.2.2015 v Hospoda Pod Kopcem, Plzeň-Božkov; line-up 10 kapel a časy z Plzeňské hudby. Čertůf punk v 19:00.
- Přidán Úmrtí Sida fest 3.2.2018 na stejném místě; reportáž potvrzuje skutečně odehraný program 10 kapel.
- Přidán koncert k 21 letům kapely 26.6.2009 na Náměstí Míru ve Svitavách (Kenton, Magnetik, Čertůf punk); přesná scéna není známa.
- Přidán koncert 11.4.2025 v Klubu Ve Zdi v Zábřehu (Našrot, Čertůf punk, Myši v savu, Punkce, Ztracená generace).
- Přidán Číro Fest 25.–26.4.2025 v Modré Vopici; Čertůf punk v sobotu 26.4. ve 22:00, doplněn program po dnech.
- Přidáno Klobucké Punkování 2 (25.10.2025, KD Klobučan) a festivaly 2026: Detonator punk fest 12, Punkplugged Acoustic Fest, Zatrest Fest vo.5, Krasfest a koncert ve Znojmě 3.10.2026.
- Otevřené ověření: úplný Bandzone archiv 2006–2027, rané koncerty 1988–1990, přesná scéna na Náměstí Míru a nejasná identita místa „Jakub Tauber“. Neověřené venkovní areály nebyly založeny jako venues.
- Aktuální počty: **344 kapel, 175 akcí, 125 míst, 414 zdrojů**. Všechny nové entity pending; produkční import neproveden.


## Změna datového modelu – diskografie (2026-12-01, aktuální pravidlo)

- Diskografie se ukládá přímo do pole `discography` v JSON souboru příslušné kapely. Samostatné soubory polem `discography` přímo v profilu kapely se nevytvářejí.
- Každá položka má výhradně `year`, `title`, `format`, `reissue`. Reedice je samostatná položka s `reissue: true`; původní vydání má `false`.
- Zdroje se vedou standardně u profilu kapely a v registru zdrojů, nikoli jako další pole položky.
- Předchozí pokus se samostatnými soubory diskografie je překonán a po vyčištění katalogu se nepoužívá.
- Produkční import neproveden.


## Aqva Silentia – diskografie (2026-12-01)

- Kapela již existovala jako `band-aqva-silentia` v `band_hr.json`; duplicitní profil nebyl vytvořen.
- Historicky byl chybně vytvořen samostatný soubor diskografie; tento způsob je překonaný. Pět ověřených vydání se nyní ukládá pouze do pole `discography` přímo v profilu kapely: 1997 `Po nás potopa` MC; 1998 `Úděl Kassandry` MC; 1999 `Úděl Kassandry` CD (reedice); 2003 `Doba zrcadlová` CD; 2006 `Otočte mapy` CD.
- 1999 CD vydání je doloženo textem kapely jako CD-ROM v roce následujícím po MC vydání z roku 1998. Remaster v roce 2003 nebyl bez důkazu nového vydání zapsán jako samostatná reedice.
- Přidány zdroje `source-aqva-punkcz-discography`, `source-aqva-metalopolis-doba-zrcadlova` a `source-aqva-fobia-otocte-mapy`; profil kapely je propojen s těmito zdroji. `_index.json` obsahuje mapování diskografie.
- Změněné soubory: `band_hr.json`, `source_hr.json`, `_index.json`, `_status.json`, `research/artist-network/README.md`, `docs/research-progress.md` a nový polem `discography` přímo v profilu kapely.
- Produkční import neproveden.


## AQVA SILENTIA – koncertní síť do hloubky 3 (2026-12-01)

- Doplněn profil kapely: Ostrava, punk-rock, kořeny 1991; první oficiální zkouška 17.11.1995 a první koncert 9.2.1996 ve Wagoonu v Novém Jičíně jako předkapela Znouzectnosti.
- Založeno 9 eventů: první koncert 1996; dvě zastávky 15 LET PROTI ZKÁZE TOUR 2010 (Melodka a Sokolík); derniéra v Chlívě 13.11.2010; 20. výročí v Barráku 14.11.2015; Rock Depo 18.9.2020; Cidre Punk Fest vol. 5 (16.7.2022); Rock Bike Fest (23.7.2022, set AQVA 18:50–19:40); a inzerovaný Rock Hill 14.11.2026.
- Cidre Punk Fest a Rock Bike Fest mají post-event potvrzení a kompletní line-upy; koncert v Barráku 2015 potvrzuje následná zpráva kapely. Ostatní předkoncertní záznamy zůstávají announced/unknown. Punk Picnic 15 zůstává u AQVA announced, protože report její set výslovně nepopisuje.
- Přidáno 17 nových profilů účinkujících, 7 samostatných fyzických míst a 16 zdrojů. Tři zdroje již uložené diskografie AQVA byly doplněny do mapy `index.sources`.
- Ověřené tříhranné cesty vedou přes Volant a Degradaci; u dvou historických hostujících vazeb zůstává účast announced.
- Otevřeny úlohy pro ověření AQVA na Punk Picnic 15, post-event potvrzení Rock Hillu a pokračování od hloubky 4. Produkční import neproveden.


## Hrdinové nové fronty – nový začátek katalogu (2026-12-01)

- Po vyčištění všech JSON souborů byl výzkum HNF zahájen znovu podle aktuálního datového modelu.
- Vytvořen `band_hrdinove-nove-fronty_cz.json` se stabilním klíčem `band-hrdinove-nove-fronty`, profilem, původní i comebackovou sestavou a diskografií vloženou přímo do profilu.
- Diskografie obsahuje 20 ověřených vydání včetně původních demokazet, posmrtných kompilací, reedicí a nahrávek po návratu v letech 2021–2025.
- Vytvořen `source_hn.json` s 29 zdroji, aktualizovány `_index.json` a `_status.json`. Kontrola potvrdila všechny vazby profilu na zdroje a všechny mapy zdrojů v indexu.
- Zapsány tři eventy: první oficiální koncert HNF na přehlídce punkových skupin ve Zborné 2. 11. 1985, koncert 10 let punku 4. 10. 1986 a návratový koncert PUNK PICNIC 15 ve Vyšních Lhotách 6. 8. 2022.
- U PUNK PICNIC 15 je archivem místa doložen kompletní šestikapelový program; post-event report potvrzuje Šanov 1, Hasiaci prístroj, HNF a Davovou Psychózu. Nekultura a Aqva Silentia zůstávají announced.
- Založeno místo Kulturní areál Kamenité včetně adresy a GPS. Vedle HNF vzniklo pět minimálních profilů kapel z line-upu; jejich historie a diskografie čekají na samostatné zpracování.
- Aktuální katalog: 6 kapel, 3 akce, 1 místo, 0 turné, 30 zdrojů. Kontrola ověřila jedinečnost všech ID, všechny mapy indexu a všechny zdrojové vazby.
- Další krok: pokračovat koncertní historií HNF 1985–1988, poté dalšími koncerty po návratu a rekurzí přes kompletní line-upy do hloubky 10 hran. Žádný produkční import.

## Bon Pari – rozšíření přes Znouzectnost (2026-12-01)

- ČT Bigbít potvrzuje historický vliv Bon Pari na vznik plzeňské Znouzectnosti; tato inspirační vazba je odlišena od koncertního/personálního vztahu.
- Založen profil `band-znouzectnost-cz` jako nové prioritní CZ punkové kapely. Její koncertní síť má vlastní hloubku až 10 hran.
- Z archivu Plzeňská hudba nalezen společný koncert Bon Pari + Znouzectnost dne 26. 12. 2014 v Divadle pod lampou v Plzni, začátek 20:30. Založen event `event-bon-pari-znc-divadlo-pod-lampou-2014-12-26`; bez nezávislého potvrzení odehrání zůstává event_status unknown a obě účasti announced.
- Založeno venue `venue-divadlo-pod-lampou-plzen`, adresa Havířská 11, Plzeň; oficiální web dokládá adresu a vznik klubu v roce 1990.
- Beat Salon 1983: dohledán rozhovor s Karlem Šůchou, který potvrzuje druhé místo Společenství Bédy Foltýna za Mopedem. Přesné datum a fyzické místo soutěže zůstávají nedoloženy; event nebyl založen.
- Další krok: samostatný průchod Znouzectnosti a dohledání primárního archivu Beat Salonu, poté návrat k dalším koncertním stopám Bon Pari.


## IQ:60 – dvojkoncert 12. října 2019 (2026-12-01)

- Bandzone archiv koncertů IQ:60 pro rok 2019 uvádí dva samostatné koncerty 12. 10. 2019: oslavy 50. výročí Gymnázia Komenského v Havířově (16:15–17:00) a Sokolík Rockfest ve Frýdku-Místku (od 18:00).
- Následná koncertní reportáž zveřejněná na profilu IQ:60 potvrzuje skutečné odehrání obou vystoupení; u Sokolíku popisuje odehraný set. Obě účasti a oba eventy jsou proto označeny jako confirmed/occurred.
- Založeny dva samostatné eventy a dvě místa. Adresu gymnázia potvrzuje oficiální kontakt školy; adresu Sokolíku uvádí místní katalog Info-Frýdek, proto je místo označeno jako directory_identity_and_address a historická adresa zůstává poznámkou neověřená.
- Úplný program Sokolík Rockfestu nebyl dohledán; eviduje se pouze potvrzený účinkující IQ:60 a výslovně neúplný line-up. U školní oslavy nejsou doloženy další účinkující ani konkrétní místnost/pódium.
- Aktuální katalog po zápisu: **16 kapel, 14 akcí, 7 míst, 0 turné, 33 zdrojů**. Produkční import neproveden.
- Další krok: dohledat konkrétní koncerty obnovené sestavy IQ:60 v letech 1987–1988 a pokračovat po jednotlivých ročních archivech Bandzone 2015–2026; u každé akce doplnit celý program, místo a post-event potvrzení.


## IQ:60 – festival v Třanovicích 1982 doložen fotografií (2026-12-01)

- Paměť národa v galerii Radomíra Kisse uvádí popisek fotografie „IQ60, kapela, která vystupovala na festivalu v Třanovicích (1982)“. Životopis pamětníka uvádí, že v letech 1982 a 1983 pořádal hudební festivaly na statku své babičky v Třanovicích.
- Bakalářská práce Jakuba Doležala (UPOL, 2016, kap. 6.3, s. 31–32) potvrzuje první ročník v roce 1982 na statku, přibližně 250 návštěvníků; dále ročník 1983, třetí ročník po roční pauze v kulturním domě a poslední ročník v roce 1986.
- Založen samostatný event **Minifestival v Třanovicích 1982** s potvrzenou účastí IQ:60. Přesný den/měsíc a identita konkrétní usedlosti zůstávají neznámé; venue proto není vytvořeno.
- Festival 1982 není slučován s přehlídkou popsanou ve Voknovinách 1988/04. Její přesný rok zůstává neznámý; akademická chronologie pomáhá odlišit více ročníků, ale reportáž zatím nelze bezpečně přiřadit.
- Popisky fotografií dalších kapel v galerii se v některých případech rozcházejí s akademickou chronologií; do line-upu 1982 jsou proto zařazeny pouze IQ:60.
- Aktuální katalog po zápisu: **16 kapel, 15 akcí, 7 míst, 0 turné, 35 zdrojů**. Produkční import neproveden.


## Oprava rozdělení event souborů podle známého roku (2026-12-01)

- Opraveno chybné zařazení historických akcí IQ:60 do `event_unknown_iq.json`. U Létorocků a třanovického minifestivalu je doložen rok 1982; u Valné hromady, Ostravy-Radvanic a Hnojníku je doložen rok 1983, i když přesný den nebo měsíc není znám.
- Záznamy byly rozděleny do `event_1982_iq.json` (2 akce) a `event_1983_iq.json` (3 akce). Do obou ročních skupin bylo přidáno pole `year`; přesná data zůstávají `date_from:null` a `date_to:null`, kde nejsou doložena.
- `event_unknown_iq.json` nyní obsahuje pouze třanovickou přehlídku z Voknovin, u které není bezpečně znám ani rok.
- Závazná metodika v `install/seed_research/README.md`, kapitola 10, byla zpřesněna: soubor se řadí podle doloženého roku konání, ne podle toho, zda je znám přesný den. Pole `year` nese známý rok, zatímco neznámé přesné datum zůstává null.
- `_index.json` byl přemapován na nové soubory. Produkční import neproveden.


## Radegast – profil, diskografie a koncertní síť (2026-12-01)

- Aktivní větev: **Radegast (Havířov, hardcore punk)**. Zkontrolovány profily a historické zdroje ČT Bigbít, CzechMusic, Bandzone, Christiania, bakalářská práce UPOL, článek Jiřího Prokše v magazínu Uni, archiv Plexis, Fobiazine, plakát Rockfestu ’88 a Voknoviny 15/1990.
- Profil kapely doplněn: vznik 1981 jako počátek neformálního projektu, původní trojice Milan „Afoň“ Jonšta, Jaroslav „Semiš“ Sonnek a Miroslav „Zrzek“ Staněk; pozdější členové Jiří „Bobeš“ Prokš, Pavel „Eskimo“ Kaniok, Dana Kalousová, Josef Jano a Jiří „Ďábel“ Pavlica. Veřejné koncertování doloženo od roku 1985, přestávka 1986–1987, konec 1993.
- Rozpor ve vzniku zůstává zachován: ČT, CzechMusic, Bandzone a Christiania uvádějí 1981; akademická práce Jakuba Doležala uvádí přibližně 1983. Profil používá 1981 jako vznik neformálního projektu a rozdíl vysvětluje v poznámce.
- Diskografie doplněna o ověřené demos, kompilace a živá vydání 1986–2021. Formát je vyplněn jen u vydání, kde je doložen; ostatní formáty zůstávají null.
- Založeny nové eventy: Stará Lysá 1985 (datum v rozporu 7. 9. vs. 4. 10.; ponechán pouze rok), ostravské krajské kolo Rockfestu 1987, Rockfest ’88 – Tvrdé jádro (1. 4. 1988, Malý sál Paláce kultury), Majáles VŠCHT Pardubice (1. 5. 1990) a koncert v Sokolovně Čechovice (rok 1990, 16:00; přesný den není z OCR jistý).
- Rockfest ’88 má úplný program Tvrdé jádro: Radegast, FPB, Majklův strýček, VZ, Zóna A, HNF a Už jsme doma. Pouze účast Radegastu je potvrzena i historickým profilem ČT; ostatní účasti zůstávají announced podle plakátu.
- Majáles VŠCHT má v dobovém programu uvedeny Gun Dreams, Bokomaru, Fleret, Bez ladu a skladu, Petr Lulka, Garáž, Visací zámek, Radegast a Hudbu Praha; dále Divadlo Sklep. Divadlo Sklep je nehudební účinkující, proto není vedeno jako kapela. Všechny účasti jsou zatím announced.
- Sokolovna Čechovice: Voknoviny uvádějí Radegast, Zeměžluč, Czechcore S. R. K., Přesovves, A. D. M. a Elektrickou svini. OCR přepis „Přesovves“ zůstává neověřený. Účasti jsou announced a přesný den není přiřazen.
- Založeno 19 minimálních profilů účinkujících nalezených v line-upech; jejich země a žánry zůstávají unclassified, dokud nebudou samostatně ověřeny. Doplněna tři místa v úrovni event_listing_only bez domýšlení adres.
- Přidáno 10 zdrojů do `source_radegast.json`; Radegast je propojen s pěti novými eventy a s dříve evidovanou přehlídkou v Třanovicích.
- Otevřené stopy: koncerty Radegastu ve Valmezu a Havířově v roce 1985; Pardubice, Havířov a Brno v roce 1987; přesné datum ostravského krajského Rockfestu; prosincový koncert 1989 v KD Novodvorská (zatím pouze komentář návštěvníka Bandzone); další koncerty 1989–1993. Článek Jiřího Prokše zmiňuje také Dělnický dům, Zámeček a havířovská Rocková pódia, ale zatím bez přesného datování konkrétních akcí.
- Aktuální katalog po zápisu: **35 kapel, 20 akcí, 10 míst, 45 zdrojů, 0 turné**. `_index.json` aktualizován. Produkční import neproveden.
- Další krok: pokračovat koncertní historií Radegastu 1985–1993, prioritně ověřit Starou Lysou (zda jde o jednu či dvě akce), koncerty 1985 ve Valmezu/Havířově a ročníky Rockfestu 1987–1989; poté dohledat úplné programy a skutečné odehrání květnových akcí 1990.


## Radegast – ostravská Družba a kontrola Staré Lysé (2026-12-01)

- Znovu prověřen rozpor data koncertu ve Staré Lysé. Archiv Plexis uvádí 7. 9. 1985 a Bandzone Radegastu nezávisle potvrzuje živý záznam „V.A. – Stará Lysá (1985)“ se společnou účastí FPB a Plexis. Fobiazine nadále uvádí 4. 10. 1985 a sestavu Plexis P.M., FPB, Mrtvý miminka a Radegast. Bandzone potvrzuje rok a vazbu, nikoli konkrétní den; rozpor 7. 9. / 4. 10. proto zůstává otevřený a event nebyl rozdělen.
- V profilu České televize ke kapele Klec nalezen další konkrétní koncert: Klec, Radegast, IQ:60 a Brachyblast vystoupili v restauraci Družba v Ostravě. Pořadatel Vlastimil Dlabaja koncert zorganizoval pod hlavičkou SSM a následně byl předvolán k výslechu StB. Zdroj neuvádí rok ani přesné datum.
- Založen event `event-radegast-ostrava-druzba-unknown-date` v `event_unknown_ko.json`. Účasti čtyř kapel jsou confirmed a event occurred podle historického profilu ČT. Rok, datum a konkrétní fyzická identita restaurace zůstávají neznámé; `venue_key` je proto null.
- Založen profil kapely Klec (`band-klec-cz`, `band_klec_cz.json`) jako unclassified; její žánr a přesný rok založení nebyly z dostupného pramene bezpečně určeny. Doplněny zpětné vazby eventu u Radegastu, IQ:60 a Brachyblastu.
- Nový zdroj `source-radegast-ct-klec-druzba` odkazuje na historický profil ČT: https://www.ceskatelevize.cz/specialy/bigbit/kapely/2683-klec-p-o-k-krach/
- Prohledání archivů zatím nepřineslo přesné koncertní termíny Radegastu ve Valmezu a Havířově 1985 ani v Pardubicích, Havířově a Brně 1987; ČT potvrzuje pouze města a roky. Nejsou vytvářeny domyšlené eventy.
- Katalog po zápisu: **36 kapel, 21 akcí, 10 míst, 46 zdrojů, 0 turné**. Index a cesty nových souborů ověřeny; produkční import neproveden.
- Další krok: pokračovat ověřením ostravského krajského Rockfestu 1987 a dalších ročníků 1988–1989; dohledat přesnější doklady ke Staré Lysé, Valmezu a Havířovu 1985 a k pražskému KD Novodvorská v prosinci 1989.


## Rekurzivní větev Radegast → Masomlejn (2026-12-01)

- Česká televize potvrzuje, že Masomlejn založil Martin Lukáš v Havířově v roce 1986. V sestavě hráli Jiří „Bobeš“ Prokš a Dana Kalous, kteří předtím působili v Radegastu. Masomlejn je popsán jako crazy punk s krátkými údernými skladbami, ironií a scénickými skeči; jde o novou samostatnou prioritní CZ punkovou větev.
- Založen profil `band-masomlejn-cz` v `band_masomlejn_cz.json`, včetně doložené diskografie. Neověřené formáty vydání zůstávají null.
- Zapsány čtyři samostatné koncertní akce:
  - **Mixuláš 1986**, S-klub Olomouc – koncertní premiéra Masomlejnu na konci roku 1986;
  - **Branky u Valašského Meziříčí 1986** – dochované video z koncertu;
  - **Havířov, duben 1987** – jediný koncert kapely v rodném městě v letech 1986–1988;
  - **Ostravské krajské kolo Rockfestu 1989** – ČT uvádí dochované video celého koncertu.
- Založeno venue `venue-s-klub-olomouc` v `venue_sk.json`. Historické zdroje potvrzují identitu S-klubu a jeho přehlídky Mixuláš; adresa z aktuálního oficiálního kontaktu nebyla bezpečně ověřena pro rok 1986, proto zůstává null.
- Přidány tři zdroje do `source_masomlejn.json` (ČT Bigbít – profil kapely; studie UPOL o olomoucké scéně; ČT – Z Valmezu na Hanou). U eventů s neznámým dnem zůstává `date_from` null a doložený rok je v poli `year`.
- Katalog po zápisu: **37 kapel, 25 akcí, 11 míst, 49 zdrojů, 0 turné**. Ověřeny všechny indexové cesty, zdrojové vazby a zpětné vazby Masomlejn → eventy. Produkční import neproveden.
- Další krok: dokončit otevřené koncertní stopy Radegastu 1985–1993; Masomlejn je zařazen mezi samostatné kořeny s vlastním limitem 10 hran a bude rozpracován po dokončení aktivní větve Radegast.


## Radegast – doložení koncertů 1985 a 1987, rozšíření valmezské sítě (2026-12-01)

- Znovu otevřen profil ČT Bigbít Radegastu. Zdroj výslovně uvádí první koncertní zastávky v roce 1985: Valmez, Havířov a Stará Lysá. Pro Stará Lysá zůstává dříve evidovaný rozpor dat 7. 9. / 4. 10. 1985. Pro Valmez a Havířov byly založeny samostatné městské eventy bez přesného dne a venue.
- ČT dále výslovně uvádí úspěšné koncerty Radegastu v Pardubicích, Havířově a Brně v roce 1987 po obnovení činnosti v sestavě Milan Jonšta, Jiří Prokš a Josef Jano. Založeny tři samostatné eventy s rokem 1987, přesný den a venue zůstávají null.
- Ostravské krajské kolo Rockfestu 1987 je podle ČT v prosinci; stávající event zůstává bez přesného dne, ale popis zachovává měsíc a postup do pražského finále 1988.
- Profil Radegastu doplněn o koncertní vývoj 1985–1988 a příchod Jiřího „Ďábla“ Pavlici (ex-Klec) na podzim 1988. Rozšířeny důkazní vazby zdroje ČT na všech pět nových městských eventů.
- Článek ČT **Havířovsko-valmezská Rytmická mládež** rozšířil síť: potvrzuje M-klub ve Valašském Meziříčí jako pravidelně programovaný hudební klub a uvádí širší okruh kapel kolem Jiřího Prokše. Založeno venue `venue-m-klub-valasske-mezirici` v `venue_mk.json`; historická adresa zůstává null. M-klub nebyl přiřazen k Radegastovu koncertu ve Valmezu, protože zdroj konkrétní prostor neurčuje.
- Zdroj `source-radegast-ct-rytmicka-mladez` přidán do `source_radegast.json`.
- Katalog po zápisu: **37 kapel, 30 akcí, 12 míst, 50 zdrojů, 0 turné**. Ověřeny indexové cesty, nové eventy, zpětné vazby Radegast → eventy a zdroje. Produkční import neproveden.
- Další krok: dohledat konkrétní datum a úplný program ostravského krajského Rockfestu 1987; ověřit stopu KD Novodvorská v prosinci 1989; hledat další doložené koncerty Radegastu 1988–1993. Následně rozvinout nově objevené větve havířovsko-valmezské sítě (Katafalk, Středně rychlé šípy, Piráti klidných vod, Kmochova paralýza, Slepé střevo a další) do hloubky až 10 hran.

## Radegast – Třanovice a otevřená stopa Rockfestu 1987 (2026-12-01)

- Znovu prověřena dobová reportáž „Severní Morava taky žije“ ve Voknovinách 1988/04. Popisuje začátek října v Třanovicích, koncert od 19:00 v místním kulturním domě a pořadí sedmi kapel: PbK I, Adolf Morgenstern, Radegast, PBK & Blues, IQ:60, Brachyblast a Druhá směna kovošrotu.
- Existující event `event-iq60-tranovice-showcase-unknown-year` byl doplněn o čas začátku 19:00 a celý doložený line-up; žádná duplicitní akce nevznikla. Rok zůstává null: bibliografický katalog řadí Voknoviny 4/1988 do ledna 1988, takže říjen 1987 je pravděpodobný, ale reportáž rok výslovně neuvádí. Přesný den také není doložen.
- Nově prověřena fotogalerie Punk.cz „Rockfest – Palác kultury – Praha – 1987“. Popisek řadí fotografii Radegastu mezi snímky z pražského Rockfestu 1987. ČT však popisuje ostravské krajské kolo v prosinci 1987 a postup do pražského finále v dubnu 1988. Rozpor není vyřešen; přidán zdroj `source-radegast-punkcz-rockfest-1987` pouze jako otevřená stopa, nový event nebyl založen.
- Přesné datum a úplný program ostravského krajského kola Rockfestu 1987 se nepodařilo dohledat. KD Novodvorská v prosinci 1989 zůstává jedinou neověřenou vzpomínkou návštěvníka Bandzone. Pro roky 1991–1993 nebyl nalezen další konkrétní koncertní termín; diskografie a existence kapely do roku 1993 samy o sobě konkrétní koncert nedokládají.
- Aktuální katalog po zápisu: **37 kapel, 30 akcí, 12 míst, 51 zdrojů, 0 turné**. Index zdrojů aktualizován; produkční import neproveden.
- Další krok: rozplést chronologii pražského Rockfestu 1987 versus ostravské krajské kolo; hledat dobové programy/ohlasy ostravského kola, ověřit KD Novodvorská a pokračovat po koncertních archivech 1988–1993. Poté rozvinout další havířovsko-valmezské kapely do hloubky 10 hran.

## Středně rychlé šípy – nová havířovská větev (2026-12-01)

- ČT Bigbít potvrzuje kapelu Středně rychlé šípy z Havířova, působící v letech 1985–1986. Sestava: Luboš „Hubert“ Niesner (zpěv), Oldřich „Medvídek“ Juran (baskytara; zároveň Klec), Kláda (kytara) a Pavel „Mladý Ďábel“ Pavlica (bicí).
- V září 1986 pořídil Jiří „Bobeš“ Prokš (Radegast a Masomlejn) jejich sedmipísňovou nahrávku. Doprovodné sbory nazpívali členové Radegastu a Klece. Po nahrávání se skupina rozešla.
- Založen profil `band-stredne-rychle-sipy-cz` v `band_stredne-rychle-sipy_cz.json`. Přidána doložená kompilace `Razie 86` (LP, 2021), na níž jsou skladby „Hrdina naší doby“ a „Hvězdy“; původní nahrávku nelze zaměňovat za rok vydání LP.
- Přidány zdroje ČT Bigbít a tracklist Punkdistro do `source_st.json`; článek Jiřího Prokše v magazínu Uni byl propojen jako třetí podpůrný zdroj bez duplikace zdrojového záznamu.
- Uni článek uvádí, že snad proběhl koncert v Dělnickém domě s kapelami včetně Středně rychlých šípů. Formulace je nejistá, proto nebyl vytvořen event ani venue a účast se nepovažuje za potvrzenou.
- Nová kapela byla přidána mezi samostatné prioritní kořeny s vlastním limitem 10 hran. Aktuální katalog: **38 kapel, 30 akcí, 12 míst, 53 zdrojů, 0 turné**. Indexové cesty, jedinečnost ID a zdrojové vazby ověřeny; produkční import neproveden.

## Havířovsko-valmezská síť – Třírychlostní Pepíček, Slepé střevo a Kmochova paralýza (2026-12-01)

- **Třírychlostní Pepíček:** znovu prověřen profil ČT Bigbít. Potvrzuje založení na jaře 1982, sestavu Petr „Karkula“ Randula, Jiří Dvořák a Jiří „Bobeš“ Prokš; první vystoupení v Havířově v srpnu 1982, Valnou Hromadu v Brně na podzim 1982 a dvě vystoupení v Praze v roce 1983. Založeny čtyři samostatné eventy s rokem a městem, bez domyšleného dne či venue. Dochovaný záznam z parníku Jazzové sekce (1983) nebyl bez jistoty přiřazen k jedné z pražských zastávek. Profil byl rozšířen a soubor opraven na metodicky správný název `band_triryrychlostni-pepicek_cz.json`; původní chybný soubor odstraněn a index aktualizován.
- **Slepé střevo:** ČT Bigbít a Paměť národa potvrzují vznik Petrem Fialou ve Valašském Meziříčí v roce 1983, první veřejné vystoupení na Beatové lize v létě/červnu 1983 a vazbu na Petra Randulu z Třírychlostního Pepíčka. Retrospektiva Všezvěst uvádí jediný koncert v Dolní Bečvě v roce 1984 a nahrání repertoáru v dubnu–květnu 1985. Založen profil a dva eventy; přesná data a venue zůstávají neznámé. Profil zahrnuje krycí názvy Fíkus a Rytmus 84 a kazetu Nečum a tleskej (1985).
- **Kmochova paralýza:** Ministerský profil Radomíra Kisse potvrzuje jeho působení jako saxofonisty od roku 1987, recesistickou undergroundovou dechovku, festival ve Věrovanech na jaře 1989 a rozehnaný koncert v hospodě v Mostech u Českého Těšína. ProjektPunk eviduje koncertní nahrávku Live Tovačov z dubna 1989. Založen profil a tři eventy; Mosty zůstávají bez roku, Věrovany bez přesného dne a areálu, Tovačov bez přesného dne a venue.
- **Katafalk a Piráti klidných vod:** ČT Bigbít je jmenuje v přehledu havířovské scény: Katafalk jako hardcoreovou kapelu, Piráty klidných vod jako punkovou kapelu závěru 80. let. Založeny minimální profily s neznámým rokem vzniku, sestavou, diskografií a koncerty. Samostatný výzkum obou kapel je otevřený.
- Přidány zdrojové soubory `source_tr.json`, `source_sl.json`, `source_km.json`; rozšířen `source_radegast.json`. Nové eventové soubory: `event_1982_tr.json`, `event_1983_tr.json`, `event_1983_sl.json`, `event_1984_sl.json`, `event_1989_km.json`, `event_unknown_km.json`.
- Nové aktivní kořeny: Třírychlostní Pepíček, Slepé střevo, Kmochova paralýza, Katafalk a Piráti klidných vod. Všechny mají hloubku výzkumu až 10 hran; zatímní profily nejsou označeny jako dokončené.
- Katalog po zápisu: **42 kapel, 39 akcí, 12 míst, 60 zdrojů, 0 turné**. Ověřeny všechny indexové cesty, jedinečnost nových klíčů, zdrojové vazby, event–band vazby a oprava názvu souboru Třírychlostního Pepíčka. Produkční import neproveden.
- Další krok: rozvinout Slepé střevo přes Happyend, Korozi, Mňágu & Žďorp, Valnou Hromadu a Valašský špalíček; dohledat konkrétní programy a nahrávky Třírychlostního Pepíčka; pokračovat v historii Katafalku, Pirátů klidných vod a Kmochovy paralýzy. Paralelně se vrátit k otevřeným koncertním stopám Radegastu 1987–1993.

## Valmez → Happyend, Koroze, Mňága & Žďorp; Antirockfest 1987 (2026-12-01)

- **Třírychlostní Pepíček – zpřesnění Prahy:** přímá vzpomínka Petra Randuly v magazínu Uni upřesňuje tři pražské koncertní produkce: 25. 2. 1983 v Čáslavské a dvojkoncert 26. 2. 1983 v Žižkovském divadle. Dva dosavadní obecné eventy byly doplněny přesnými daty a místy; dvojkoncert 26. 2. je veden jako jedna akce se dvěma produkcemi. Tím se vysvětluje rozdíl proti stručnějšímu údaji ČT, která uvádí dvě pražská vystoupení. Založeno historické venue Žižkovské divadlo, adresa Štítného 520/5, Praha 3; historický název se používal 1976–1989. Čáslavská zůstává bez identifikovaného venue.
- **Happyend:** ČT potvrzuje činnost 1985–1987, sestavu, první koncert zajištěný dramaturgem M-klubu, účast na Rockfestech 1986 a 1987, kazetu …Happyend! (1986) a video z koncertu v ostravském klubu Delta (1987). Založen profil a čtyři eventy: první koncert ve Valašském Meziříčí (rok a prostor neznámé), Rockfest 1986, Rockfest 1987 a Delta Ostrava 1987. První koncert nebyl přiřazen přímo M-klubu, protože zdroj uvádí pouze dramaturga klubu, nikoli výslovně místo konání. Oba Rockfesty jsou propojeny s již existujícím venue Palác kultury.
- **Koroze:** založen profil valmezské punkové kapely. ČT ji uvádí v první polovině 80. let a zmiňuje pozdější označení Knorrovo těleso. Přesný rok vzniku, sestava, diskografie a koncerty zůstávají otevřené.
- **Mňága a Žďorp:** založen profil navazující alternativně-rockové skupiny, vzniklé v květnu 1987 z okruhu bývalých členů Slepého střeva. Zapsána koncertní premiéra na Valašském špalíčku v červnu 1987. Kapela není klasifikována jako punk. ČT dále uvádí, že její členové byli na Antirockfestu 1987 v Oskavě kontrolováni StB; tato přítomnost není důkazem vystoupení, proto Mňága není v line-upu festivalu.
- **Smrt mladého sebevraha:** založen profil punkové kapely z Valašského Meziříčí, vzniklé v květnu 1987. Punk.cz uvádí první zkoušku 6. 6. 1987 a první koncert 27. 6. 1987 na Antirockfestu v Oskavě. Založen event Antirockfest 1987 a historické venue Statek Janka Soldána v Oskavě-Libině; přesná adresa statku zůstává neznámá. ČT a Paměť národa potvrzují, že se na statku konaly ročníky Antirockfestu 1986 a 1987.
- Přidány zdroje `source_he.json`, `source_va.json`, `source_mn.json`, `source_ro.json`, `source_an.json`, `source_sm.json`; rozšířeny `source_tr.json` a `source_sl.json`. Přidány profily Happyend, Koroze, Mňága a Žďorp a Smrt mladého sebevraha; nová venue Žižkovské divadlo a Statek Janka Soldána.
- Katalog po zápisu: **46 kapel, 45 akcí, 14 míst, 69 zdrojů, 0 turné**. Všechny nové entity a vazby jsou zařazeny do indexu. Produkční import neproveden.
- Další krok: rozvinout Smrt mladého sebevraha přes demo Veselý hřbitov a další koncerty; dohledat konkrétní programy Antirockfestu 1986–1987; prověřit Korozi/Knorrovo těleso, Happyend a další valmezské projekty (Velký Plytkoš, Minimální orchestr, Betula Pendula, Ciment). Poté pokračovat koncertní historií Mňágy a Žďorp a vrátit se k otevřeným stopám Radegastu.


## Telex / Novodur / Armavir – první koncertní síť (1. 12. 2026)

- Rozšířen existující profil `band-telex-cz` z účinkujícího na Antifestu 2004 na prioritní strakonickou punk/hardcore kapelu. Zachována jedna entita s aliasy Novodur, Armavir a TELEX 2019; názvové a časové rozpory jsou popsány v profilu.
- Založena zrušená akce Novoduru ve Volenicích 15. 3. 1986 (zákaz přibližně 2,5 hodiny před začátkem), retrospektivní pražská soutěž v říjnu 1989 bez přesného dne a místa a potvrzený koncert Telex/Novodur 31. 8. 1996 v KD Katovice.
- Založen koncert 6. 7. 2012 v Letním kině Strakonice (Telex, Muerti, Exni!to; Telex potvrzen post-event reportem) a oznámený koncert 15. 9. 2012 v DK Slavie (Telex, Dezinfekce, Z ničeho nic, Na Hadry; odehrání zatím nepotvrzeno).
- Založen 1. Rockový fest Strakonice 3. 9. 2016 s osmi účinkujícími; čas 16:30 vs. 17:30 zůstává sporný. Založen den Punk As Fuck Festu / Obscene Extreme 3. 7. 2019 v Trutnově s deseti kapelami; oficiální video potvrzuje Telex.
- Přidáno 18 podpůrných profilů účinkujících, 7 eventů, 5 fyzických míst (včetně doplnění KD Katovice do existujícího venue souboru) a 13 zdrojů. `_index.json`, zpětné vazby kapely–akce a aktivní checkpoint byly aktualizovány. Produkční import neproveden.
- Hloubka zatím 3 hrany. Další krok: koncerty Novoduru/Armaviru/Telexu 1984–1995, identifikace míst živých záznamů České Budějovice a Praha 1989, další koncerty 1996–2005 a personální větev L.D. Totenkopf; následně pokračovat do hloubky 10.


### Do řady! – koncerty a festivaly 2006–2012 (doplněno 1. 12. 2026)

- **11. 8. 2006 – Koncert Punk, Letní amfiteátr Kyselka, Bílina, 18:00.** Bílinský zpravodaj z 3. 8. 2006 uvádí Do řady!, Apple Juice, Zero-Zero, Totální nasazení a Hudr Banden. Založen event `event-do-rady-punk-koncert-bilina-kyselka-2006-08-11`, plný line-up a vazba na již existující venue. Jde o oznámený program bez post-event potvrzení; event i účasti zůstávají `scheduled`.
- **1. 9. 2007 – 20 let Do řady!, Bílina, 13:00.** Zapsán kompletní osmnáctičlenný line-up podle dobového příspěvku Punk.cz; Novinky a archiv Plexis nezávisle potvrzují datum, Bílina/amfiteátr a část účinkujících. Pozdější článek Punk.cz z roku 2011 potvrzuje, že výroční koncert proběhl a navštívilo jej téměř tisíc lidí. Event je `occurred`, účasti jednotlivých kapel zůstávají `scheduled`, pokud nejsou doloženy samostatně.
- **15. 4. 2011 – Do řady! + Znouzectnost + Zputnik, KD Fontána, Bílina.** Dvě nezávislé archivní položky Bandzone (Zputnik a Znouzectnost) uvádějí stejnou akci. Založen event `event-do-rady-zputnik-znc-bilina-kd-fontana-2011-04-15` a samostatné venue `venue-kd-fontana-bilina`; přesná adresa zůstává neznámá.
- **3.–4. 9. 2011 – Do řady! Open Air, Letní amfiteátr Na Kyselce, Bílina, od 12:00.** Založen festival `event-do-rady-open-air-bilina-kyselka-2011-09-03` s finálním osmnáctičlenným line-upem podle Punk.cz. Zahraniční hosté GBH a Del Moe; zrušené Sham 69, Anti-Nowhere League a Slobodná Európa nejsou v line-upu. Archiv Našrotu a návštěvnický komentář z 4. 9. potvrzují uskutečnění; individuální účast je `confirmed` jen u GBH, Už jsme doma a Našrot, u ostatních zůstává `scheduled`. Archivy Zputniku, Zatrestu a Znouzectnosti poskytují nezávislé, ale neúplné varianty programu.
- **22. 10. 2011 – Punks Not Dead, KD Žihle, 20:00–01:00.** Archivy Zputniku a Plexis potvrzují Do řady!, Plexis a Zputnik. Založen event `event-do-rady-plexis-zihle-kd-2011-10-22` a samostatné venue `venue-kulturni-dum-zihle`; přesná adresa není doložena.
- **12.–13. 5. 2012 – 25 let Do řady! Open Air Fest, Letní amfiteátr Na Kyselce, Bílina.** Založen event `event-do-rady-25-let-open-air-bilina-kyselka-2012-05-12`. Příspěvek na Bandzone zveřejněný 10. 5. uvádí jedenáct kapel s hracími časy od 13:00 do 00:55; další koncertní archivy uvádějí také Remember The Heroes bez doloženého slotu. Event i účasti zůstávají `scheduled`, protože nebyl nalezen spolehlivý post-event report.
- Opraveny osiřelé vazby z předchozí dávky: profily Do řady!, Zero-Zero a účinkujících 2006–2007 mají nyní reciproční `event_ids[]`; nové eventy, venues, kapely a zdroje jsou zapsány do `_index.json`. Každý event má zdroje pro datum, místo a line-up. Žádné produkční záznamy nebyly měněny.
- Hloubka této větve je držena na 2 hranách: Do řady! → event → venue + celý line-up. Historie nově nalezených spoluúčinkujících se bez samostatného prioritního zadání nerozvíjí.
- Další krok: dohledat úplný line-up a potvrzené odehrání festivalu Track Brack 2013, případně navazující ročníky Do řady! Open Air 2014+; následně se vrátit k dosud slabě pokrytým koncertním letům 2000–2005 a 1993–1996. Produkční import zůstává zakázán.


### Track Brack Open Air Bílina 2013 (doplněno 1. 12. 2026)

- Založen event event-track-brack-open-air-bilina-2013-06-15 dne **15. 6. 2013** v již existujícím venue venue-amfiteatr-kyselka-bilina. Festivaly.eu označuje akci za proběhlou; dobové oznámení e-region z 29. 4. 2013 potvrzuje datum, místo, dvě scény a dobrovolné vstupné.
- Doplněn úplný **21členný line-up** podle Festivaly.eu a AtlasČeska: Koonda Holaa, Los Placebos, Frantic Flintstones, OVO, Anger Inside, Do řady!, Chantal Morte, Radical Satan, Dilated, Sapiens, Headwar, John Makay, La Singe Blanc, Petula Clarck, Duflan Duflan, Faces Are Fiction, F.A.King, Austin Towsend, Solar Skeleton, Don Vito a Fuzz Orchestra.
- Založeno 20 minimálních profilů pro účinkující, kteří dosud nebyli v indexu; profily slouží pouze k propojení line-upu a nerozvíjejí samostatnou historii zahraničních kapel ani dalších podpůrných účinkujících. Do řady! má reciproční event_ids[]; existující venue Kyselka má doplněnou vazbu na ročník 2013.
- Rozpor v datu: archiv Dilated uvádí 8. 6. 2013, ale dobové oznámení, Festivaly.eu, AtlasČeska a koncertní archiv F.A.King uvádějí 15. 6. 2013. Event proto používá 15. 6. a rozpor je zaznamenán v poznámce. Časy jednotlivých vystoupení nejsou doloženy; všechny účasti zůstávají scheduled.
- Index, zdroje, event a všechny profily jsou propojeny. Produkční import neproveden.
- Další krok: pokračovat dalšími ročníky Track Brack / Bořeň Mysteria a dohledat případné koncerty Do řady! na festivalech 2014–2016; poté se vrátit k otevřeným rokům 2000–2005 a 1993–1996. Hloubka větve Do řady! zůstává omezena na 2 hrany.


### Do řady! – koncerty 2014–2015 (doplněno 1. 12. 2026)

- **4. 10. 2014 – Ponorka, Litvínov, 20:00.** Archiv klubu Ponorka uvádí Do řady!, Zero Zero a Legalizaci. Založen event event-do-rady-ponorka-litvinov-2014-10-04 a venue venue-ponorka-litvinov.
- **10. 4. 2015 – RockPUBlica, Slaný.** Archiv proběhlých koncertů Legalizace uvádí akci s Do řady!, Legalizací, Propan-Butan a dalšími; v seznamu účinkujících jsou Do řady!, Propan-Butan a Bezstarost. Založen event event-do-rady-legalizace-propan-butan-rockpubblica-slany-2015-04-10 a venue venue-rockpubblica-slany. Protože Legalizace je uvedena v názvu, ale chybí ve výslovném seznamu účinkujících, její attendance_status zůstává scheduled; úplnost programu není potvrzena.
- **31. 10. 2015 – Klub Hvjezda, Teplice.** Dobový článek Žít Teplice z 26. 10. oznamuje Do řady! + Zero Zero + překvapení; archiv Legalizace potvrzuje minulou koncertní položku a dva známé účinkující. Založen event event-do-rady-zero-zero-hvjezda-teplice-2015-10-31 a venue venue-hvjezda-teplice. Neidentifikované překvapení není domýšleno ani zapisováno jako kapela.
- Doplněny minimální profily Propan-Butan a Bezstarost a reciproční event_ids u Do řady!, Zero Zero a Legalizace. Všechny tři akce mají zdroje, venue a vazby v indexu. Produkční import neproveden.
- Další krok: prohledat koncertní archivy Do řady! a spoluúčinkujících 2016–2020; poté se vrátit k otevřeným rokům 2000–2005 a 1993–1996. Hloubka větve zůstává 2 hrany.


### Do řady! – koncerty a festivaly 2016–2019 (doplněno 1. 12. 2026)

- **22. 1. 2016 – Mucha do řady!, Cargo Gallery, Praha, 20:30.** Bandzone koncertní stránka potvrzuje Do řady! a Muchu. Založen event event-do-rady-mucha-cargo-gallery-praha-2016-01-22 a venue venue-cargo-gallery-praha.
- **27. 2. 2016 – Karlovy Vary, Hudební klub Irská & Restaurace Racek, 20:00–02:00.** Archiv Radiator uvádí samostatný koncert Do řady!; založen event event-do-rady-karlovy-vary-irska-2016-02-27 a venue venue-irska-racek-karlovy-vary.
- **12. 3. 2016 – Music Sklep, Spálené Poříčí, 20:35–02:00.** Archiv Radiator uvádí Do řady! a Stars Are So Far. Založen event event-do-rady-stars-are-so-far-music-sklep-2016-03-12 a venue venue-music-sklep-spalene-porici.
- **10. 9. 2016 – Pankrác u Nýřan, 19:00.** Archiv S.A.S. uvádí Absolutní všechno, Do řady!, Pirates of the Pubs, S.A.S. a T.B.N. Zdroj uvádí jen obecný hostinec, proto event nemá venue_key.
- **7. 10. 2016 – Do Řady tour, V+V Rock bar, Most, 19:00–00:00.** Archiv Legalizace uvádí samostatný koncert Do řady!; založen event a venue.
- **5. 10. 2017 – Punk Night, Cross Club, Praha.** Výroční zpráva Cross Clubu a říjnový program AtlasČeska potvrzují koncert k 30 letům Do řady! s kompletním line-upem Do řady!, Urgent Fury, Až Naprší a Uschne a Flaška Visočini. Založen event a venue Cross Club.
- **17. 3. 2018 – Benefiční Vyvrhells párty pro Kubíka, U Malátů, Týnec u Klatov, 17:00.** Archiv S.A.S. uvádí šest kapel: Bijolit, Do řady!, Košutka Hills, NHT, S.A.S. a Zputnik.
- **15. 9. 2018 – Pankrác u Nýřan, 20:00.** Archiv S.A.S. uvádí Do řady!, Hakmak, S.A.S., Speichelbroiss a VPV. Venue není samostatně identifikováno.
- **21. 9. 2018 – MC Božák, Teplice, 20:00–02:00.** Archiv proběhlých koncertů Legalizace uvádí Do řady!, Zputnik, Legalizaci a The Peacemakers; založen event a venue.
- **2.–3. 2. 2019 – Úmrtí Sida Fest, Bílej Medvěd, Plzeň, od 16:00.** Archiv S.A.S. uvádí devět účinkujících: 999, Presumpce neviny, Bradavice, VPV, Falešný Obvinění, Znouzectnost, Do řady!, Stamp Out System a Trest Smrti. Plzeňská hudba potvrzuje proběhlý festival a místo.
- **14. 12. 2019 – Pankrác u Nýřan, 20:00.** Archiv S.A.S. uvádí Do řady!, N.V.Ú., P.V.A., S.A.S. a T.B.N. Venue zůstává nepropojeno, protože zdroj uvádí pouze obecné označení hostinec.
- Doplněno 18 minimálních profilů spoluúčinkujících, 8 historických venues a reciproční vazby event–band; existující profily Do řady!, S.A.S., Zputniku, Legalizace, N.V.Ú. a dalších byly doplněny o event_ids. Indexové cesty pro roky 2016–2019 byly ověřeny a opraveny. Produkční import neproveden.
- Další krok: pokračovat koncertními archivy Do řady! v letech 2020–2026 a následně se vrátit k otevřeným rokům 2000–2005 a 1993–1996. Hloubka větve zůstává 2 hrany.


### Do řady! – koncerty a festivaly 2020–2024 + otevřené stopy 2022–2026 (doplněno 1. 12. 2026)

- **4. 3. 2020 – The Vibrators + Do řady!, Klub 007 Strahov, Praha, 19:30.** Archiv označuje koncert za proběhlý; založen event se dvěma účinkujícími a venue Klub 007 Strahov.
- **25. 11. 2022 – A bude hůř + Do řady!, Klub 007 Strahov, Praha, 19:00.** GoOut uvádí oba účinkující a přesné místo; založen event.
- **21. 1. 2023 – Do řady! + Legalizace + Smötli Crüe, Hvjezda, Teplice.** Archiv Legalizace potvrzuje tři kapely.
- **4. 3. 2023 – První Otovický punk, La Sahula, Otovice, 20:00.** Dobové oznámení potvrzuje kompletní line-up !V.V.Ú., Do řady! a Leniwiec.
- **25. 3. 2023 – Legalizace + Do řady! + Chyba 404, Klub Máčko, Karlovy Vary, 19:00–00:00.** Archiv Legalizace potvrzuje line-up a čas.
- **17. 6. 2023 – Miki Rock Fest, Horní Jiřetín, 13:00–23:55.** Festivaly.eu uvádí Motorband, Do řady!, Deathonar, Doupov, Legalizaci, Libido Challenge, PLÁN TO KILL, Player a Poppy Seed Grinder. Archiv Legalizace uvádí místo Player kapely Extaze a Fatal Punishment. V seed je zachována sjednocená množina 11 jmen a všem účastem zůstává scheduled; rozpor není rozhodnut domněnkou.
- **13. 7. 2024 – Driák + Do řady! + Legalizace, Poniklá.** Archiv Legalizace potvrzuje tři kapely; konkrétní prostor není uveden, proto venue_key zůstává null.
- **30. 11. 2024 – O 5 Do Řady na Hvjezdě, Teplice, 19:00–07:00.** Archiv Legalizace uvádí samostatný koncert Do řady! v již existujícím klubu Hvjezda.
- **13. 12. 2024 – Vánoční punk, Huháč, Chomutov, 20:00–23:55.** Line-up Do řady!, Niobe a Ztráta Času.
- **28. 12. 2024 – Berlin Blackouts + Do řady!, Baronka, Litoměřice.** Archiv Legalizace a klubový archiv potvrzují datum, místo a oba účinkující.
- **28. 9. 2024 – Erstausgabe + Do řady! + MZH, Klub 007 Strahov, Praha.** Založen také zrušený event; stav je cancelled a účasti jsou cancelled, nikoli odehrané.
- Doplněno 17 minimálních profilů spoluúčinkujících, 6 venues, reciproční vazby event–band a zdrojové vazby. Index cest pro roky 2020, 2022, 2023 a 2024 byl ověřen. Produkční import neproveden.
- **Otevřené stopy bez založení eventu:** Do řady! má video z Fest Pod Parou 2022 (29. 7. 2022), ale katalog uvádí 48 kapel a kompletní line-up nebyl přepsán; video z Izerbejdzan Punk Eko Festu v Pobiedně (25. 8. 2023) potvrzuje vystoupení, ale chybí kompletní line-up a přesné místo. Obě stopy jsou uloženy jako zdroje, nikoli jako neúplné eventy.
- **Konflikt pro 12. 12. 2026:** jeden listing uvádí Punková třicítka v Hospoda Tachovská v Plzni od 16:00 se sedmi kapelami; druhý uvádí Punk & Oi! Advent v Bartholomeus v Teplicích od 17:00 s devíti kapelami. Do řady! figuruje v obou, což je časově i geograficky rozporné. Oba zdroje jsou uložené jako pending; event zatím nebyl založen.
- Další krok: vyřešit 2026 termín, dohledat úplný line-up pro Fest Pod Parou 2022 a Izerbejdzan 2023, poté pokračovat 2025–2026 a vrátit se k otevřeným rokům 2000–2005 a 1993–1996. Hloubka větve zůstává 2 hrany.


### Do řady! – budoucí koncert 11. 12. 2026 (doplněno 1. 12. 2026)

- **11. 12. 2026 – Tradiční punkrock koncert v Huháči, Chomutov.** Vikendo uvádí kompletní line-up Do řady!, Legalizace a Station Beggars a adresu Huháč, 28. října 1068/13. Založen event event-do-rady-huhac-chomutov-2026-12-11 se stavem scheduled; přesný čas začátku není uveden. Doplněna ověřená adresa již existujícího venue Huháč a minimální profil Station Beggars.
- Dvě rozporné nabídky na 12. 12. 2026 (Plzeň vs. Teplice) zůstávají pending bez eventu. Nebyla provedena domnělá deduplikace ani vybrána jedna varianta bez potvrzení pořadatele.


### Kontrola konzistence větve Do řady! – 1. 12. 2026

- Zkontrolováno 33 event záznamů v letech 2006–2026: všechny event klíče ukazují na správný soubor v _index.json, všechny band_key mají indexovaný profil, všechny source_key existují v source_do.json i indexu a všechny nenulové venue_key mají indexované místo.
- V těchto eventech je 172 vazeb event–kapela. U oznámených, ale individuálně nepotvrzených vystoupení zůstává attendance_status scheduled; zrušená akce 28. 9. 2024 je cancelled; budoucí koncert 11. 12. 2026 je scheduled.
- Větev má 171 zdrojových záznamů včetně otevřených stop a rozporných budoucích listingů. Produkční import nebyl proveden.


### Houba – doplnění hran, lineupů a míst (1. 12. 2026)

- **21. 11. 2026 – Houba + Jet8, Prostor I4I5, Strakonice:** oficiální web Houby oznámil v den konání přesun koncertu na 20. 3. 2027. Původní event `event-houba-jet8-strakonice-prostor-i4i5-2026-11-21` je nyní `postponed`; obě původní účasti mají `cancelled`. Založen samostatný event `event-houba-jet8-strakonice-prostor-i4i5-2027-03-20` se stavem `scheduled`, se dvěma účinkujícími a stejným místem. Nový termín potvrzuje také oficiální koncertní stránka Houby.
- Založeno venue `venue-prostor-i4i5-strakonice` jako samostatný sál v objektu Ostrov 1415, adresa Na Ostrově 1415, Strakonice 386 01. Oficiální web rozlišuje sál Prostor I4I5 od celého objektu Ostrov 1415 a uvádí provozovatele Ostrov 1415 z.s.; historický provoz od roku 2018 a změna provozovatele v roce 2026 jsou uvedeny v popisu.
- **5. 12. 2026 – S čerty nejsou žerty, Biograffs, Děčín:** založen budoucí event `event-houba-hot-pants-dcradio-decin-biograffs-2026-12-05` se třemi doloženými kapelami HOT PANTS, DCRadio a Houba. Propojeno venue `venue-biograffs-decin`, adresa Teplická 348/44, a tři zdroje (oficiální archiv Houby, Bandzone a oznámení pořadatele). Oznámení uvádí dvě scény; doložen je pouze hlavní line-up, program akustické místnosti zůstává otevřený. Dveře od 18:00; Bandzone uvádí začátek v 19:00.
- **10. 12. 2005 – Roxor, Havlíčkův Brod:** doplněno venue `venue-roxor-havlickuv-brod` v úrovni `event_listing_only`, bez adresy. Dobová recenze potvrzuje pořadí No Sympathy, Brajgl, nepojmenovaná kapela, Punk Floid, Aurora a Houba. Neznámá kapela zůstává bez profilu; její slot je zachován mezerou v `sort_order`. Současná katalogová adresa Music clubu ROXOR nebyla přenesena do roku 2005, protože kontinuita adresy není doložena.
- Opraven `_index.json`: dříve přidané záznamy kapel, eventů a zdrojů, které byly chybně na kořenové úrovni, byly přesunuty do příslušných map `bands`, `events` a `sources`. Nové venue a eventy mají správné cesty.
- Kontrola: profil Houby nyní obsahuje **92 event_ids**; všechny tyto klíče jsou v indexu. Zkontrolované eventy 2005/2026 mají platné odkazy na kapely, zdroje a místa. Produkční import neproveden.
- **Otevřené položky další dávky:** doplnit nepojmenovanou kapelu 15. 12. 2006 ve Skrýchově; dohledat účinkující 24. 2. 2006 v Trenčíně; ověřit pořadí závěrečných kapel 18. 3. 2006 v Říčanech; doplnit program 12. 11. 2005 v Opavě; rozšířit line-upy 2026, kde zdroje používají pouze „support“ nebo „další“. U koncertu 5. 12. 2026 v Biograffsu dohledat druhou akustickou scénu.
- Pro aktuální Houba dávku se u každé akce doplňují nejméně tři doložené typy hran: kapela–akce, akce–místo a zdroj–entita/vazba. Každý dostupný další účinkující se přidává do line-upu; neidentifikované kapely zůstávají výslovně nepojmenované. Produkční import zakázán.


### RozpoR (Slovensko) – profil, diskografia, koncerty a graf väzieb (1. 12. 2026)

- Založen kompletný seed profil `band-rozpor-sk`: Bratislava, Slovensko, vznik máj 1999, štýly Oi!/hardcore punk/punk rock, aliasy Rozpor / RozpoR / ЯozpoR, oficiálny web, Bandzone, Facebook, Instagram a verejný kontakt. Profil obsahuje historickú a súčasnú zostavu vrátane nástrojov a období pôsobenia; súčasnú štvoricu Fabko, Datra, Zooroo a Bedla potvrdzuje oficiálne video z albumu Hrubá sila. Zaznamenané aj predchádzajúce mená Walter, Filip, Lupes, Rumun, Jazzy a Žlna.
- Doplnená diskografia ôsmich titulov z rokov 2000, 2002, 2004, 2009, 2011, 2014, 2016 a 2022. Pri prvom deme sú samostatne uvedené CD a MC; split Soundtrack out of the Box je evidovaný ako LP. Ku každému albumu je pripojený samostatný oficiálny zdroj.
- Založených **26 eventov** s **93 hranami event–kapela**: prvý koncert 2. 10. 1999 na Pionierskej ulici; koncert s Postoi, Úkryt, Menzes a P.P. pod Prístavným mostom 30. 6. 2001; všetkých deväť zastávok MAKE MORAVIA GREAT AGAIN Tour 2024 (RozpoR, Distax, MÄRNØ); šesť koncertov v roku 2025; deväť záznamov v roku 2026 vrátane zrušeného benefitu 5. 12. a koncertov pre VLKa 27. 11. v Lučenci a 28. 11. vo Svidníku.
- Novembrové koncerty pre VLKa: oficiálny koncertný program RozpoRu uvádza Slimák Pub v Lučenci a Klub Holičstvo vo Svidníku; nezávislý kalendár Capeet dopĺňa line-upy RozpoR / Veľkosklad / Prievan a RozpoR / Sistem Error / Nazi Tampons. Staršia cache domovskej stránky uvádzala pre 28. 11. Collosseum Košice, ale aktuálna koncertná stránka aj Capeet uvádzajú Svidník; starý údaj sa považuje za zastaraný. Adresa Slimák Pub je doplnená podľa GoOut ako Begova 23/15 (niektoré katalógy skracujú na Begova 15). Pri Holičstve zostáva adresa null, pretože verejné katalógy uvádzajú viac podobne pomenovaných miest na rôznych adresách a presnú identitu nie je bezpečné zlúčiť.
- Vytvorených **38 minimálnych profilov** spoluúčinkujúcich, **20 profilov venues** a **42 zdrojových záznamov**. Existujúce profily Zputnik, Volant, Čertůf Punk, V.V.Ú., Načo názov, Just Wär, The Peacemakers, Vysoké Napětí a Sistem Error dostali recipročné event_ids a zdrojové väzby. Každý event odkazuje na všetky doložené kapely, venue a zdroje; source records majú spätné hrany na event, kapely a miesto.
- Kontrola konzistencie: 26/26 eventov má správny súbor v `_index.json`; všetky kapely, venues a zdroje v eventoch majú indexované záznamy; profil RozpoRu obsahuje presne 26 event_ids. Pri poslednej kontrole boli zistené a opravené dve chýbajúce indexové položky pre novembrové koncerty. Produkčný import neprebehol.
- **Otvorené pokračovanie vetvy RozpoR:** doplniť úplné line-upy a eventy z archívov 2020–2023; doplniť ďalšie samostatné akcie 2024 mimo turné; overiť festivalové stopy Pohoda 2026, DIY Fest 2026 a Trnava 2026, kde sú line-upy neúplné alebo je uvedené „a ďalší“; doplniť koncerty medzi rokmi 2002–2023, ktoré oficiálna biografia spomína bez úplných dátumov a lineupov; následne rozširovať väzby spoluúčinkujúcich a miest podľa všeobecnej metodiky do hĺbky až 10 hrán. Neúplné festivalové záznamy neboli vytvorené ako hotové eventy. Produkčný import zakázaný.
