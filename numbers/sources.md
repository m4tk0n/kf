# Zdroje pro databázi telefonních čísel

Tento soubor je pracovní registr zdrojů pro získávání a ověřování veřejně dostupných informací o telefonních číslech. Neznamená automatické oprávnění k hromadnému kopírování obsahu. Před automatizací je nutné zkontrolovat aktuální podmínky, robots.txt, limity a případná pravidla API.

## Primární komunitní databáze

| Zdroj | Vstupní adresa | Použití | Poznámky / omezení |
|---|---|---|---|
| Můžu to zvednout | https://www.muzutozvednout.cz/ | Vyhledávání čísel, firemních identifikací, komentářů a hodnocení | Zatím neověřeno, zda existuje veřejné API nebo povolený export. Neprovádět plošné stahování bez ověření podmínek. |
| Vyhledat číslo | https://www.vyhledatcislo.cz/ | Uživatelská hlášení a komentáře; doplňkový zdroj pro křížovou kontrolu | FAQ uvádí, že API neposkytují. Komentáře vkládají uživatelé a za jejich obsah odpovídají autoři. Respektovat žádosti o odstranění a skrytí obsahu. |
| KdoMiVolal.eu | https://www.kdomivolal.eu/ | Vyhledávání detailů čísel, komentářů, hodnocení a údajů o operátorovi | Rozlišovat identitu volající firmy od operátora/číselného rozsahu. Ověřit podmínky a limity před automatizací. |
| Kdo-volal.eu | https://kdo-volal.eu/ | Komunitní databáze pro ruční vyhledání a případnou žádost o licenci/export | Podmínky zakazují automatizované stahování databáze a kopírování obsahu bez povolení. **Nescrapovat a neimportovat hromadně bez výslovného souhlasu provozovatele.** Zdroj: https://kto-vola.eu/terms-of-use (ověřit doménovou variantu a aktuální podmínky před použitím). |

## Další užitečné zdroje objevené při rešerši

| Zdroj | Adresa | Použití | Omezení |
|---|---|---|---|
| Neznámé čísla – API | https://neznamecisla.cz/api | Jednotlivé dotazy na číslo, údaje o typu/oblasti, držiteli přídělu, veřejných firmách a komentářích | Vyžaduje ručně vydaný token; limit 1 000 dotazů/den. Podmínky výslovně zakazují hromadné stahování, systematické kopírování databáze, další poskytování a marketingové využití. Komunitní hodnocení/komentáře lze ukládat nejvýše 30 dní. Nepoužívat jako zdroj pro hromadný import. |
| Kdotovolal.cz – partnerské API | https://api.kdotovolal.cz/docs | Jednotlivé lookup dotazy a reputace čísla; dokumentace popisuje české a slovenské předvolby | Vyžaduje autentizaci a partnerské podmínky. Hromadný dotaz na více čísel API záměrně nenabízí; respektovat výmazy a smluvní mazání cache. |
| KdoZavolal.cz – podmínky | https://kdozavolal.cz/page/podminky | Referenční pravidla pro interpretaci komunitních hodnocení, přenositelnost a spoofing | Podmínky upozorňují, že uživatelské štítky nejsou úředním rozhodnutím a předvolba nemusí odpovídat současnému operátorovi. Automatizované hromadné kopírování může být omezeno. |

## Pravidla získávání dat

1. Upřednostňovat veřejné vyhledávání a jednotlivé veřejné detailní stránky; žádné obcházení přihlášení, CAPTCHA, rate limitů ani technických ochran.
2. Před spuštěním crawleru zkontrolovat podmínky služby, `robots.txt`, sitemapu a případné oficiální API. Při nejasnostech zůstat u ručního/omezeného ověřování.
3. U každého získaného záznamu ukládat konkrétní URL detailu a datum kontroly.
4. Telefonní číslo normalizovat do E.164, ale zachovat i původní zápis v `reported_as`. Země se určuje primárně podle mezinárodní předvolby, nikoli podle jazyka komentáře.
5. Oddělit:
   - `company`: firmu/službu, kterou hlášení nebo důvěryhodný zdroj spojuje s hovorem;
   - `operator`: telekomunikačního operátora/číselný rozsah, pokud jej zdroj uvádí;
   - `region`: oblast pevné linky, pokud je zdroj doloží.
   Operátor není automaticky volající firma a předvolba nezaručuje aktuálního operátora kvůli přenositelnosti čísel.
6. Komentáře a kategorie jsou komunitní tvrzení. Uchovávat stručné shrnutí, datum, sentiment a míru jistoty; jednotlivé hlášení nepřevádět na ověřený fakt.
7. Duplicitní čísla slučovat napříč zdroji, ale zachovat všechny zdrojové odkazy a rozdílná hlášení. Rozpory nezahlazovat.
8. Respektovat žádosti o odstranění, opravy a omezení dalšího šíření. Nezjišťovat ani nepublikovat totožnost soukromých osob.
9. Při neznámé hodnotě použít `null`; nevymýšlet firmu, zemi ani kategorii.
10. Databázi používat pro informování o nevyžádaných hovorech a ochranu uživatelů, nikoli pro marketingové oslovování.

## Navržené indexy a pracovní evidence

- `sources.md` – tento registr zdrojů a pravidel.
- `index.json` – souhrnný index čísel napříč kategoriemi (E.164, country, kategorie, odkazy na detailní záznam).
- `sources-index.json` – strojově čitelný seznam zdrojů, jejich typu, URL, země, způsobu přístupu a stavu ověření.
- `numbers/` – kategoriální JSON soubory; jedno číslo může být v několika kategoriích. Při duplicitách musí být záznamy obsahově konzistentní.

Indexy vytvářet až z reálně importovaných záznamů a aktualizovat je při každém importu; nesmí obsahovat domyšlená čísla.

## Cíl 300 000 záznamů

Projekt má cílový rozsah 300 000 unikátních čísel. Postup a datový model pro tento objem jsou popsány v [scale-plan.md](scale-plan.md). Cíle nelze dosahovat generováním čísel ani neoprávněným kopírováním komunitních databází; je nutný licencovaný export, výslovné svolení nebo API s povoleným hromadným užitím.


## Ručně ověřené záznamy – 2026-12-15

Při omezené ruční rešerši byly otevřeny a zkontrolovány jednotlivé detailní stránky KdoMiVolal.eu. Do databáze byly doplněny nebo znovu potvrzeny záznamy pro čísla +420 790 401 131, +420 770 156 063, +420 703 462 037 a +420 736 534 652. Uložené popisy jsou stručná shrnutí komunitních hlášení; nejsou důkazem identity volajícího ani nezávislým potvrzením podvodu. Označení operátora v hlavičce detailu nebylo převáděno na identitu firmy. Zdroje: https://www.kdomivolal.eu/790401131, https://www.kdomivolal.eu/770156063, https://www.kdomivolal.eu/703462037, https://www.kdomivolal.eu/736534652.
