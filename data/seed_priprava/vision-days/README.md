# Vision Days – průběžný výzkum a seed

## Rozsah
- Výchozí kapela: Vision Days (CZ), původ Brněnec.
- Výzkum koncertů: roky 2020–2026.
- Všechny koncerty se propojují s kapelou Vision Days a konkrétním místem.
- U každé akce se dohledává kompletní CZ/SK sestava a časy vystoupení, pokud jsou zveřejněné.
- Zahraniční kapely na akcích se evidují pouze jako účinkující dané akce; jejich další koncertní historie se nerozvíjí.
- Pokud se koncert konal v zahraničí, ukládá se akce i zahraniční místo. To samo o sobě nezakládá další výzkum zahraničních kapel.
- CZ/SK kapely nalezené v sestavách se přidávají do další fronty výzkumu podle společných pravidel K&F.

## Soubory
- `band.json` – profil Vision Days, původ, žánr, doložená sestava a diskografie.
- `sources.json` – zdroje a jejich rozsah / omezení.
- `events-2026.json` – první kandidátní dávka koncertů a festivalů z roku 2026.
- `venues-2026.json` – místa uvedená u akcí 2026; adresy zůstávají null, dokud nejsou nezávisle ověřené.

## Stav první dávky (2026)
- Záznamy jsou kandidátní a mají stav `pending_verification`; nejsou připravené k publikaci bez dalšího ověření.
- Zdroj Darkzin poskytuje datum, název akce, místo, město a stát, ale ne vždy úplnou sestavu ani adresu.
- Společné koncerty s E!E jsou navíc porovnávány s oficiálním koncertním kalendářem E!E.
- U festivalů nesmí být účinkující domýšleni z názvu festivalu nebo z pouhé účasti Vision Days. Sestava se doplní až z programu pořadatele nebo jiného přímého zdroje.
- Zrušený koncert 16. 10. 2026 ve Vimperku je zachován jako zrušená akce, ne jako uskutečněný koncert.

## Další postup
1. Ověřit a doplnit zbylé koncerty 2026 včetně listopadových termínů, časů a úplných sestav.
2. Dohledat adresy a samostatné záznamy míst; historicky odlišné adresy vést jako odlišná fyzická místa.
3. Projít roky 2025, 2024, 2023, 2022, 2021 a 2020 do samostatných souborů.
4. U každé CZ/SK kapely z lineupů pokračovat v rekurzivním výzkumu; zahraniční kapely pouze evidovat u konkrétních akcí.
5. Až po ověření připravit malé SQL dávky do pending fronty. Nezapisovat tyto kandidáty přímo mezi publikované záznamy.

## Identifikátory
- Stabilní ID kapely: `vision-days`.
- ID akce používají prefix `vision-days-YYYY-MM-DD-...`.
- ID místa je samostatné pro konkrétní fyzickou lokalitu; při změně adresy vzniká nové místo.
