# Vision Days – průběžný výzkum a seed

## Pravidla provázání
- Výchozí kapela: Vision Days (CZ), původ Brněnec.
- Každá akce má vazbu na Vision Days a konkrétní místo.
- U akcí se zjišťuje kompletní lineup a časy, nikoli jen spoluúčinkující uvedení v názvu.
- CZ/SK kapely nalezené v lineupech se přidávají do rekurzivního výzkumu: jejich další akce, lineupy, místa a vazby.
- Zahraniční kapely na českých/slovenských akcích se evidují pouze jako účinkující dané akce; jejich další historie se nerozvíjí.
- Zahraniční akce a zahraniční místa se ukládají stejně jako české; zahraniční kapely se dále nerozvíjejí.
- Každé místo bez ověřené adresy se hledá samostatně podle názvu + města. Při změně adresy se vede samostatné historické fyzické místo.
- Kandidáti z archivů nejsou automaticky potvrzené/publikovatelné záznamy. Neúplný lineup zůstává prázdný, nikdy se nevymýšlí.

## Soubory
- `band.json` – profil Vision Days, původ, žánr, doložená sestava a diskografie.
- `sources.json` – zdroje, jejich rozsah a omezení.
- `events-2026.json` – kandidátní akce roku 2026.
- `venues-2026.json` – místa akcí 2026.
- `events-2025.json` – 51 kandidátních akcí z archivu Vision Days / Darkzin za rok 2025.
- `venues-2025.json` – 43 pracovních záznamů míst pro akce 2025; před sloučením nutné deduplikovat proti 2026 a vyčistit identifikátory.
- `related-bands-to-research.json` – fronta českých kapel nalezených v sestavách.
- `checkpoint.json` – přesné místo pokračování a otevřené úkoly.

## Stav výzkumu
- Oficiální historie kapely uvádí sestavy po jednotlivých letech, včetně 2025–2020.
- Oficiální koncertní kalendář Vision Days a archiv Darkzin jsou hlavními seznamovými zdroji. Darkzin poskytuje datum, název akce, místo, město a stát, ale ne vždy úplnou sestavu ani adresu.
- Setlist.fm a Concert Archives jsou doplňkové zdroje; absence záznamu neznamená, že se koncert nekonal.
- 2025: 51 kandidátních záznamů zachyceno z archivu. Akce označené festival nebo akce s neznámou sestavou mají prázdný seznam účinkujících, dokud nebude dohledán program.
- V záznamu 26. 4. 2025 je anomálie: název zdroje uvádí „E!E & Vision Days - Rakovník 2024“, přestože datum je 2025. Nutno ověřit.
- Adresy potvrzené z oficiálních/městských zdrojů: Vagon Praha, Multižánrový Klub Živák Rakovník, První Patro Brno, Kotelna Litomyšl, Club Na Rampě Mariánské Lázně. Další místa čekají na samostatné ověření.
- V Rakovníku je rozpor názvu místa v různých zdrojích: oficiální koncertní kalendář Vision Days uvádí Dům osvěty, Darkzin uvádí Multižánrový Klub Živák. Nezaměňovat; ověřit, zda jde o dvě akce, chybu zdroje nebo přesun místa.
- Bratislava / Žilina / Opatovce jsou slovenské zastávky; evidovat akce a místa, ale nerozvíjet zahraniční kapely.

## Další postup
1. Opravit identifikátory a deduplikovat `venues-2025.json` proti `venues-2026.json`.
2. Samostatně dohledat adresu, identitu a případnou historii každého zbývajícího místa; rozlišit současné a historické provozovny.
3. Pro rok 2025 dohledat kompletní festivalové lineupy a další účinkující u každé akce; přidat vazby kapel.
4. Pokračovat v letech 2024, 2023, 2022, 2021 a 2020 do samostatných souborů.
5. Z každého potvrzeného CZ/SK spoluúčinkujícího vytvořit samostatnou výzkumnou větev a doplnit jeho koncertní historii.
6. Zpracovat samostatné soubory pro kapely, akce, místa a vazby; připravit SQL pending až po ověření.

## Identifikátory
- Stabilní ID kapely: `vision-days`.
- ID akce používají prefix `vision-days-YYYY-MM-DD-...`.
- ID místa je samostatné pro konkrétní fyzickou lokalitu; při změně adresy vzniká nové místo.
