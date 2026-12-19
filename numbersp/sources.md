# Zdroje telefonních čísel a hlášení

Tento katalog rozlišuje mezi zdroji, které lze automaticky procházet, zdroji vhodnými pouze pro ruční/řízené ověřování a kandidáty čekajícími na technické ověření. Samotná existence vyhledávacího formuláře neznamená, že je povoleno nebo technicky možné hromadné stahování.

## Aktivní automatické zdroje

| ID ve skriptu | Zdroj | Základní URL | Ověřená struktura | Poznámka |
|---|---|---|---|---|
| `cisloinfo` | Cislo.info | https://cislo.info/ | Detail čísla má cestu `/<9 číslic>`; domovská stránka obsahuje odkazy na nedávno hlášená čísla. | Komunitní hodnocení a komentáře. Výsledky jsou zkušenosti uživatelů, nikoli ověřená identita volajícího. |
| `kdovolal_hledam` | Kdovolal.hledám.info | https://kdovolal.hledam.info/ | Detailní odkaz má tvar `/<9 číslic>-<ID>/`; domovská stránka obsahuje poslední vložená čísla. | Komunitní komentáře. Text může obsahovat osobní názory a neověřená tvrzení. |
| `vyhledatcislo` | Vyhledat číslo | https://www.vyhledatcislo.cz/ | `/cislo/<číslo>` | Již implementováno ve skriptu. |
| `kdovolal` | Kdo-volal.eu | https://kdo-volal.eu/ | `/numbers/detail/<číslo>` | Již implementováno ve skriptu. |
| `muzutozvednout` | Můžu to zvednout | https://www.muzutozvednout.cz/ | Detail `/telefonni-cislo/<číslo>`; web nemá seznam čísel na domovské stránce. | Čísla se dohledávají podle záznamů z ostatních zdrojů (lookup); tvar URL ověřit pomocí `check_sources.py`. |

## Ručně spouštěné lookup zdroje

| ID ve skriptu | Zdroj | Základní URL | Režim | Poznámka |
|---|---|---|---|---|
| `tellows` | Tellows CZ | https://www.tellows.cz/ | Pouze lookup již známých čísel; spouští se explicitně `--sites tellows`. | Parser ukládá Tellows skóre, počet vyhledávání, posouzení, aktivitu a lokalitu do `source_records.raw_json.source_data`. Skóre se nepřevádí na NUMBERSP kategorii. Počet hodnocení se uloží jen při jednoznačném přiřazení ke kartě právě zpracovávaného čísla; související čísla a formulář nového hodnocení se ignorují. Komentáře zůstávají nevytažené, dokud nebude ověřena jejich HTML struktura. Před pravidelným nasazením ověřit aktuální `robots.txt` a podmínky webu. |

## Kandidáti k technickému ověření – zatím bez automatického scrapingu

| Zdroj | URL | Zjištěné možnosti | Proč zatím není aktivní |
|---|---|---|---|
| Prověř číslo | https://provericislo.cz/ | Komunitní hodnocení, moderované zkušenosti a informace o číslovacích řadách. | Je nutné ověřit veřejné seznamy/detailní URL, robots.txt a podmínky použití. Neprovádět automatické vyhledávání jednotlivých čísel bez ověřené a povolené cesty. |
| Zmeškané.cz | https://zmeskane.cz/ | Veřejný firemní/živnostenský telefonní seznam z otevřených rejstříků. | Vyhledávání vyžaduje JavaScript a web uvádí limit 50 hledání za hodinu. Neobcházet limit ani ochrany; před integrací zjistit oficiální export/API nebo licenční podmínky. |
| Najdičíslo.cz | https://najdicislo.cz/ | Detail `/telefon/<číslo>/`; žebříček `/nejnebezpecnejsi-telefonni-cisla/`; parser `najdicislo` připraven. | `robots.txt` a malý živý test ještě ověřit. Zdroj je konfigurován pro ruční test, ale není ve výchozím automatickém seznamu. |
| ČísloInfo.cz | https://cisloinfo.cz/ | Komunitní hlášení a hodnocení. | Samostatná doména; před zařazením ověřit, zda nejde o duplicitní či přesměrovaný obsah a jaká je struktura detailů. |
| Kdovolal.cz | https://kdovolal.cz/ | Starší česká databáze uváděná v přehledech zdrojů. | Aktuální dostupnost a technická struktura nebyly ověřeny. |
| Kdo mi volal (kdomivolal) | https://www.kdomivolal.eu/ | Odkazy na čísla na domovských a přehledových stránkách. | Aktuálně vrací 403/429; zdroj zůstává mimo výchozí automatický seznam. Respektovat blokování. |
| Neznámé čísla.cz | https://neznamecisla.cz/ | Oficiální REST API `/api/v1/cislo/<číslo>`; JSON obsahuje typ čísla, veřejné firemní údaje, rizikovost a poslední komentáře. | API token vydává provozovatel na žádost; limit 1 000 dotazů denně. Integrovat až po získání tokenu a ověření podmínek. |

## Jednotné rozlišení kategorie a dostupnosti informací

- `source_category` / `votes.category` je pouze klasifikace hovoru: `scam|spam|safe|neutral|unknown`. `unknown` se nepřevádí na jinou rizikovou kategorii jen proto, že zdroj poskytl metadata.
- `presentation_status` je společný stav informační hodnoty: `classified` = určená kategorie, `evidence` = zdroj poskytl použitelné údaje, ale neurčil kategorii, `uncertain` = nejsou dostupné použitelné údaje.
- Firma, zdrojový štítek, skóre, hodnocení, počet vyhledávání, lokalita nebo komentáře znamenají `evidence`, pokud mají skutečnou hodnotu. Technické příznaky typu `tellows_no_reviews` a `*_status` samy o sobě nejsou důkazem.
- Vyhledávání se přepne na další zdroj po 20 po sobě jdoucích záznamech se stavem `uncertain`. Záznamy se ukládají do dosažení limitu; další čekající URL daného zdroje se přeskočí. `evidence` a `classified` sérii vynulují.
- Kontrakt `classified|evidence|uncertain` definují `parsers/presentation.py` a používají jej oba scrapery i importéry. Limit 20 a počítání série používají oba scrapery; importéry pouze znovu vypočítají a uloží společný stav. Nepřidává se další riziková kategorie.

## Ukládání zdrojových údajů

- `source_records` uchovává poslední snapshot každého zdroje a čísla; úplný původní záznam zůstává v `raw_json`. Exportní databáze `db/` navíc obsahuje `source_details` s kompaktními metadaty jednotlivých zdrojů, aby aplikace nemusela odvozovat původ výsledné kategorie.
- Pro rychlé filtrování jsou navíc samostatně uloženy `source_category`, `source_label`, `category_source`, `company`, `source_url` a `source_data_json`. Tellows skóre, vyhledávání, lokalita a další jeho vlastní metriky patří do `source_data_json`, nikoli do společné NUMBERSP kategorie.
- `votes` obsahuje aktuální klasifikaci daného zdroje. Nový snapshot nahrazuje předchozí klasifikaci i tehdy, když je nová hodnota `unknown`; tím se nezachovává zastaralé hodnocení, které zdroj už nepotvrzuje.
- Stránky Tellows bez uživatelských hodnocení se také ukládají, pokud obsahují údaje o čísle. Jsou označeny `tellows_no_reviews=true` a jejich společná kategorie zůstává `unknown`.
- Komentáře Tellows zatím nejsou extrahovány: jejich HTML struktura nebyla dostatečně ověřena. Pole `tellows_comments_status` tuto skutečnost výslovně zaznamenává. Nejsou nahrazovány domyšleným obsahem.

## Pravidla pro sběr

1. Respektovat `robots.txt`, podmínky použití, limity a odpovědi serveru. Při 403/429/503 sběr pozastavit (scraper to dělá sám). Klient se identifikuje jako prohlížeč Chrome (`curl_cffi`, `impersonate="chrome"`); to je záměr projektu.
2. Upřednostňovat oficiální otevřená data, exporty a API před procházením uživatelských stránek.
3. U každého záznamu uchovávat původní URL, identifikátor zdroje, čas získání (\`fetched_at\`) a typ zdroje.
4. Zdrojové JSONL soubory jsou append-only historie snapshotů. Při každém běhu se obnovuje až 500 nejstarších známých detailů daného zdroje; nové zjištění se připojí, starší snapshot se nemaže.
5. Agregace používá pouze poslední snapshot každého zdroje pro dané číslo. Nová kategorie z téhož zdroje nahrazuje jeho předchozí hlas, takže staré hodnocení nezůstává trvale započítané.
6. Výsledný záznam v \`db/\` obsahuje \`updated_at\`, tedy nejnovější čas úspěšného ověření některým zdrojem. Neznamená to, že byly ve stejný okamžik obnoveny všechny zdroje.
7. Komunitní hodnocení je orientační signál, nikoli důkaz podvodu nebo identity volajícího.
8. Komunitní hodnocení ukládat jako neověřené hlášení, nikoli jako prokázaný fakt nebo potvrzenou identitu osoby.
9. Nesnažit se odvozovat ani zveřejňovat identitu soukromých osob z neveřejných údajů. Evidovat pouze veřejně dostupné firemní kontakty a agregované signály.
10. Stejné číslo z více zdrojů sloučit až v agregované vrstvě; jednotlivé zdrojové záznamy zachovat odděleně.
11. Nový zdroj označit jako aktivní až po ověření URL detailů, robots.txt, podmínek a úspěšném testu malého počtu požadavků.

## Ověření

- Cislo.info: domovská stránka obsahuje seznam posledních hlášených čísel; odkaz na detail byl ověřen ve tvaru `/352629697`.
- Kdovolal.hledám.info: domovská stránka obsahuje poslední vložená čísla; odkaz na detail byl ověřen ve tvaru `/277207321-2/`.
- Tellows CZ: detail čísla má tvar `/num/<číslo>`; parser je lookup-only a vychází z již známých čísel NUMBERSP. Skóre, vyhledávání a textové posouzení jsou samostatná zdrojová metadata; nelze je zaměňovat za uživatelský počet hodnocení ani za kategorii rizika NUMBERSP.
- Najdičíslo.cz: veřejně indexované detaily mají tvar `/telefon/773634575/`; parser čte pouze výslovný souhrnný verdikt, nikoli volné komentáře ani důvody typu „Podvod“/„Automat“. Živá kontrola `robots.txt` a malý test jsou před aktivací povinné.
- Zmeškané.cz: stránka uvádí, že vyhledávání vyžaduje JavaScript a omezuje počet dotazů.
- Prověř číslo: veřejně popisuje oddělení údajů z ČTÚ, uživatelských zkušeností a statistik vyhledávání.

Poslední revize: 2026-12-19.
