# Výzkumná větev: S.P.S. – Jsme v hajzlu Tour 2022

## Stav
- Stav větve: active
- Kořen: kapela S.P.S. (band ID `000001`)
- Cíl: doložit 14 zastávek turné, místa, kompletní programy a navazující české/slovenské kapely.
- Hloubka: maximálně 3 hrany od S.P.S.
- Poslední dávka: založen profil kapely, 14 samostatných eventů, 14 venue, turné a zdrojové/indexové vazby.
- Produkční import: neproveden.

## Zpracovaná síť

### Hrana 0 – kořen
- S.P.S. – `band/000001`, profil a historie ověřeny na oficiálním webu.

### Hrana 1 – koncerty
- 14 samostatných eventů `event/000001` až `event/000014`, chronologicky od 7. 10. do 10. 12. 2022.
- Všechny eventy mají `tour_id: 000001` a jsou v registru turné.
- Oficiální archiv kapely potvrzuje všech 14 zastávek; rekapitulace z 15. 12. 2022 potvrzuje, že kapela odehrála 14 koncertů.

### Hrana 2 – místa a další kapely
- 14 samostatných venue `venue/000001` až `venue/000014`, včetně jedné zastávky na Slovensku.
- S.N.A.D. (`band/000002`) – potvrzena jako předkapela na zastávce Plzeň, Bílej Medvěd, 14. 10. 2022.
- No More Hiroshima (`band/000003`) – potvrzena jako spoluúčinkující na zastávce Klatovy, Falcon Club, 25. 11. 2022.

### Hrana 3 – čeká na zpracování
- Dohledat další koncerty kapel S.N.A.D. a No More Hiroshima, které spadají do české/slovenské punkové sítě.
- U těchto akcí zpracovat celé doložené line-upy, místa a další vazby; dále již nerekurzovat.

## Seznam zastávek turné

| Datum | Město | Venue | Event ID |
|---|---|---|---|
| 7. 10. 2022 | Liberec | Bunkr | 000001 |
| 8. 10. 2022 | Ostrava | Barrák Music Club | 000002 |
| 14. 10. 2022 | Plzeň | Bílej Medvěd | 000003 |
| 21. 10. 2022 | Praha | Rock Café | 000004 |
| 22. 10. 2022 | Aš | Cihellna | 000005 |
| 28. 10. 2022 | Bratislava | Randal Club | 000006 |
| 29. 10. 2022 | Brno | Melodka | 000007 |
| 18. 11. 2022 | Litoměřice | Baronka | 000008 |
| 19. 11. 2022 | České Budějovice | MC Fabrika | 000009 |
| 25. 11. 2022 | Klatovy | Falcon Club | 000010 |
| 26. 11. 2022 | Jindřichův Hradec | Lucky Pery Club | 000011 |
| 3. 12. 2022 | Pec pod Sněžkou | Klub Klondike | 000012 |
| 9. 12. 2022 | Karlovy Vary | Slash Bar | 000013 |
| 10. 12. 2022 | Teplice | KNAK | 000014 |

## Otevřené úkoly a rozpory

1. **Line-upy:** Kompletní zveřejněný program je zatím doložen pouze pro Plzeň (S.N.A.D. + S.P.S.) a Klatovy (No More Hiroshima + S.P.S.). U zbývajících 12 zastávek dohledat další účinkující; do té doby se jejich line-up nepovažuje za úplný.
2. **Teplice:** Oficiální archiv S.P.S. uvádí 10. 12. 2022 v KNAK; sekundární archiv uvádí 16. 12. 2022. Zatím zapsáno podle primárního zdroje, rozpor neuzavřen a druhý event nezaložen.
3. **Venue:** U všech 14 míst chybí nezávisle ověřené adresy, GPS a případné další kontaktní údaje. Nepřebírat současné adresy bez ověření historického stavu v roce 2022.
4. **S.N.A.D. a No More Hiroshima:** Profily jsou založeny na dostupných profilech a regionálních zdrojích; pokračovat jejich koncertní historií do třetí hrany.

## Zdroje

- Oficiální historie S.P.S.: https://sps.litvinoff.cz/_kapela.html
- Oficiální archiv turné a rekapitulace 14 koncertů: https://sps.litvinoff.cz/_novinky.html
- Plzeň 14. 10. 2022 – dobová reportáž: https://www.plzenskekapely.cz/fr/jsme-v-hajzlu-tour-sps-snad-bilej-medved-10-2022
- S.P.S. koncertní archiv – další line-upy: https://www.plzenskahudba.cz/kapely.php?detail=750
- S.N.A.D. – profil a historie: https://www.csmusic.cz/skup-742-s-n-a-d
- No More Hiroshima – profil: https://plzenskahudba.cz/kapely.php?detail=8910

## Další konkrétní krok
Prověřit koncertní historii S.N.A.D. a No More Hiroshima a rozšířit síť o doložené eventy na třetí hraně. Následně postupně doplnit line-upy ostatních zastávek turné.
