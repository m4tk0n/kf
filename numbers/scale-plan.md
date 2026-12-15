# Plán rozšíření databáze na 300 000 telefonních čísel

## Cíl

Cílový rozsah projektu je nejméně **300 000 unikátních telefonních čísel**. Jde o cíl pro záznamy získané z povolených veřejných zdrojů nebo na základě licence/souhlasu. Nesmí se doplňovat generováním náhodných čísel ani procházením celého číselného prostoru: taková čísla nejsou veřejnými hlášeními a mohou patřit soukromým osobám.

## Co je nutné k dosažení cíle

1. Datový export od provozovatele komunitní databáze s výslovným souhlasem k převzetí a dalšímu uchování.
2. Licencovaný dataset s právem dalšího zpracování.
3. Veřejné API, jehož podmínky výslovně dovolují hromadné získávání a uchovávání.
4. Vlastní uživatelská hlášení získaná přímo pro tento projekt s jasným informačním textem a pravidly pro odstranění.

## Omezení evidovaných webů

- kdomivolal.eu: veřejné indexové stránky lze využít pro objevování jednotlivých čísel a omezenou rešerši. Před automatizovaným sběrem ověřit aktuální podmínky a technická pravidla.
- vyhledatcislo.cz: FAQ výslovně uvádí, že API není a nebude poskytováno. Komentáře jsou odpovědností uživatelů; web umožňuje požádat o odstranění čísla. Neplánovat hromadný import bez svolení.
- kdo-volal.eu: podmínky zakazují automatizované stahování databáze a kopírování obsahu bez povolení; nepoužívat jako automatický zdroj, dokud provozovatel nedá výslovný souhlas.
- muzutozvednout.cz: před automatizací ověřit podmínky, robots.txt a možnost licencovaného exportu. Dokud to není potvrzeno, nepovažovat za povolený bulk zdroj.
- neznamecisla.cz/api: evidovaná omezení zakazují systematické kopírování/hromadné stahování; nepoužívat pro naplnění 300k.
- kdotovolal.cz API: vyžádat písemné oprávnění, které výslovně pokrývá objem 300k, ukládání a další zpracování.

## Datový model

Každé číslo je jeden kanonický záznam podle E.164. Záznam obsahuje phone, country, region, company a company_status (firma spojovaná s hovorem), operator a operator_status (telekomunikační operátor; není totožný s volající firmou), categories, reports, sources, confidence, last_checked, first_seen a review_status. Neznámé údaje jsou null. Uživatelská tvrzení se nesmí vydávat za ověřenou identitu. Číslo bez zdrojového dokladu se do produkční databáze nezařazuje.

## Uspořádání dat pro velký objem

Jeden JSON soubor pro všech 300k záznamů není vhodný. Po získání dostatečného objemu přejít na dělené soubory:

- numbers/data/CZ/00.jsonl až numbers/data/CZ/99.jsonl – oddíly podle normalizovaného prefixu nebo hash bucketu;
- obdobně pro další země podle ISO 3166-1 alpha-2;
- jeden řádek = jeden úplný JSON záznam (NDJSON/JSONL);
- numbers/index.json bude kompaktní manifest a počty, ne kopie celé databáze;
- numbers/sources-index.json bude obsahovat zdroje, jejich oprávnění, limity a stav;
- kategoriální indexy budou seznamy ID/telefonů nebo generované pohledy, nikoli kopie plných záznamů.

Import musí být idempotentní, kontrolovat E.164, country code, zdroj, oprávnění a konzistenci kategorií. Před migrací zachovat kompatibilitu a vytvořit validační/importní skript.

## Provozní metriky

V numbers/index.json sledovat unique_numbers, target_numbers=300000, coverage_percent, počty podle zemí a kategorií, records_with_company, records_with_operator, records_with_reports, records_with_multiple_sources, unreviewed_records a last_import_at.

## Kvalita a ochrana osobních údajů

- Nesbírat jména, adresy ani jiné osobní údaje soukromých osob.
- Ukládat jen nezbytné shrnutí komentářů, nikoli celé dlouhé texty.
- Evidovat žádosti o odstranění a propagovat výmaz do všech kategorií a indexů.
- Čísla mohou být spoofovaná nebo přenesená mezi operátory; prefix není důkaz aktuálního operátora.
- Záznamy o firmách musí mít zdroj a stav ověření.
- Před zveřejněním rozsáhlého datasetu ověřit právní titul a podmínky zdrojů.

## Aktuální stav

Dosavadní databáze je pouze malý prototyp. Počty v kategoriích se překrývají, proto se cíl měří podle unikátních E.164 čísel v hlavním indexu, nikoli součtem kategorií. K dosažení 300 000 je potřeba získat licencovaný nebo poskytnutý datový zdroj; samotné veřejné vyhledávací stránky tento objem oprávněně negarantují.
