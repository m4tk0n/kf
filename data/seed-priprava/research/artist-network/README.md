# K&F – výzkumný registr koncertní sítě

## Aktivní větev: P.V.A. → Taras Bullba a další navazující kapely

- **Kořen:** P.V.A. (Plzeň; první zkouška leden 1994).
- **Cíl rekurze:** rozvíjet doložené cesty do **10 hran hloubky**. Jde o hloubku sítě, nikoli o počet všech hran. Pokračovat do šířky, dokud přibývají nové ověřitelné vazby.
- **Stav:** rozpracováno. P.V.A. a Taras Bullba mají koncertní a festivalové uzly z archivů Plzeňské hudby; část vazeb je doplněna vlastními historiemi kapel a dalšími reportážemi. Hloubky 5–10 zatím nejsou dokončeny.
- **Režim:** pouze výzkumné Markdown registry. Žádné katalogové entity, JSON profily, produkční ID, čítače, import ani zásah do produkce.
- **Poslední kontrola:** 2026-12-05. Ověřen HEAD a poslední změny; opraven chybný duplicitní záznam 27. 10. 2011 v Nepomuku a sloučeny duplicitní koncertní/festivalové uzly mezi profily P.V.A. a Taras Bullba.

## Struktura registru

| Soubor | Obsah |
|---|---|
| [bands.md](bands.md) | Kapely, jejich identita, aliasy, žánr, stav ověření a pořadí dalších větví |
| [concerts.md](concerts.md) | Jednotlivé koncertní uzly, data, místa, line-upy, historické milníky a opravy |
| [festivals.md](festivals.md) | Festivaly a samostatné ročníky; sdílené ročníky pouze jednou |
| [venues.md](venues.md) | Kluby, kulturní domy, festivalové areály a další místa; identity se neslučují bez důkazu |
| [edges.md](edges.md) | Explicitní hrany s hloubkou, typem vztahu, zdrojem a stavem ověření |
| [sources.md](sources.md) | Bibliografie a hodnocení zdrojů |

## Výsledek poslední dávky

- Rozpracována starší historie P.V.A. 1994–2003: první zkouška, rané nahrávky, vazba na Vencu Vacíka a Pod Stolem, rozpad a poslední slovenské vystoupení.
- Zapsána samostatná evidence koncertů P.V.A. 2010–2026.
- Rozšířena větev Taras Bullba: koncerty 2010–2026, festivalové ročníky 2011–2026 a nové spoluúčinkující kapely.
- Rozšířena větev Adult Misery (AM): první samostatné koncertní uzly 2010–2013, tři navazující větve Minute of Fame, SPZ 06-05 a Vipýchaná fčela a festivalový archiv 2010–2025. Sdílené koncerty a festivalové ročníky mají jeden kanonický uzel.
- Zapsány uzly míst a festivalů; u nejasných míst se zatím neslučují identity.
- Zapsány explicitní hrany pro historické vazby P.V.A. a rekurzivní větve Taras Bullba, Adult Misery a Zputnik.
- Doložena jedna úplná cesta do hloubky 10: P.V.A. → Zputnik → Plexis → Genetická chyba → Wayward Caines → The Peacocks. The Peacocks je zahraniční koncový uzel a dále se nerozvíjí.
- Archiv Plzeňské hudby je evidován jako agregovaný koncertní pramen, nikoli jako nezávislé potvrzení konání každé akce.

## Kontrola chyb, duplicit a kolizí

1. **Nepomuk / Coffee shop:** potvrzený záznam je 27. 10. 2010. Řádek 27. 10. 2011 byl chybná duplicita a byl vyřazen z potvrzené evidence.
2. **Sdílené koncerty P.V.A. a Taras Bullba:** 11. 9. 2010, 29. 1. 2011, 27. 9. 2011, 26. 10. 2013 a 25. 6. 2021 mají vždy jeden koncertní uzel.
3. **Sdílené festivaly P.V.A. a Taras Bullba:** XXI. Nepomucké pivní slavnosti 2013, Borský pank 2013 a Něcobraní 2023 mají vždy jeden festivalový uzel; účast každé kapely je samostatná hrana.
4. **Dva koncerty Taras Bullba 26. 3. 2011:** Chudenice / Stará škola a Domažlice / Moskyto jsou různé události.
5. **Dva koncerty Taras Bullba 14. 6. 2025:** Plzeň-Božkov / Pod kopcem a Železná Ruda-Špičák / Ski&Bike Špičák jsou různé události.
6. **Horažďovice:** Vinárna pod věží, Černý kafe a Černý orel zůstávají oddělené, dokud nebude ověřeno, zda jde o různá místa nebo historické názvy.
7. **Flaška visočini / Flaška Vysočini:** pravopis a identita zůstávají otevřené; žádné automatické sloučení.
8. **Adolpho / Adolpho gang:** identita a případná změna názvu zůstávají otevřené.
9. Každý archivní výpis musí být odlišován od nezávislého potvrzení dobovým plakátem, reportáží, klubovým archivem nebo svědectvím.

## Otevřené úkoly

### Priorita A – hloubka 5 až 10
- Rozvinout kapely z koncertů Taras Bullba: Adult Misery, Noisy Whores, Bohužel, Košutka Hills, Tass, Zeměžluč, Vipýchaná fčela, Děti chaosu a další.
- U každé nově otevřené kapely dohledat vlastní koncertní archiv, festivaly, místa a další spoluúčinkující; pak pokračovat další hranou.
- U každé hrany zaznamenat přesný pramen, stav ověření a případný rozpor.

### Priorita B – P.V.A. 1994–2003
- Najít dobové koncerty, plakáty a fanziny z období před rokem 2003.
- Dohledat přesný poslední koncert P.V.A. na Slovensku na podzim 2003.
- Prověřit vazbu na Papagájův Hlasatel a ranou plzeňskou kapelu Pod Stolem.

### Priorita C – místa a festivaly
- Ověřit adresy a historické názvy klubů.
- Dohledat úplné line-upy festivalových ročníků a oddělit potvrzené kapely od pouhé účasti P.V.A. nebo Taras Bullba.
- Rozlišovat festival, jeho ročník, jednotlivé koncertní dny a místo konání.

## Přesný další krok

Pokračovat od větve **Adult Misery → Minute of Fame / SPZ 06-05 / Vipýchaná fčela**: projít jejich další koncertní archivy, deduplikovat společné akce, doplnit line-upy, místa a festivalové ročníky. Nejhlubší aktuálně zapsaná cesta P.V.A. → Zputnik → Plexis → Genetická chyba → Wayward Caines → The Peacocks dosahuje 10 hran; další větve pokračují paralelně. Paralelně ponechat nedokončenou větev P.V.A. 1994–2003 v seznamu otevřených úkolů.

---
