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
- `events-2025.json` – 53 kandidátních akcí z archivu Vision Days / Darkzin a doplněných lineupů 2025.
- `venues-2025.json` – 43 pracovních záznamů míst pro akce 2025; před sloučením nutné deduplikovat proti ostatním rokům.
- `events-2024.json`, `events-2023.json`, `events-2022.json`, `events-2021.json`, `events-2020.json` – kandidátní roční archivy.
- `venues-2024.json` až `venues-2020.json` – samostatné pracovní inventáře míst.
- `related-bands-to-research.json` – fronta CZ/SK kapel nalezených v sestavách.
- `../bands/<slug>/band.json` – samostatné profily šesti navazujících CZ kapel.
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
1. Ověřit kompletní lineupy všech akcí 2025–2020, včetně festivalových programů a časů.
2. Samostatně dohledat adresu, identitu a případnou historii každého místa podle názvu + města; rozlišit současné a historické provozovny.
3. Deduplikovat fyzická místa napříč roky a zachovat odlišné adresy jako samostatné záznamy.
4. Z každého potvrzeného CZ/SK spoluúčinkujícího vytvořit samostatnou výzkumnou větev a doplnit jeho koncertní historii.
5. Zahraniční kapely evidovat pouze u konkrétních akcí; neprohlubovat jejich vlastní historii.
6. Zpracovat samostatné soubory pro kapely, akce, místa a vazby; připravit SQL pending až po ověření.

## Identifikátory
- Stabilní ID kapely: `vision-days`.
- ID akce používají prefix `vision-days-YYYY-MM-DD-...`.
- ID místa je samostatné pro konkrétní fyzickou lokalitu; při změně adresy vzniká nové místo.


## Povinná kontaktní a lokalizační pole

Všechny roční i souhrnné JSON soubory používají jednotnou strukturu:

- **Kapela:** `name`, `country_code`, `city`, `url`, `phone`. Zachovávají se také žánry, vznik, sestava, zdroje a stav ověření.
- **Místo:** `name`, `city`, `country_code`, `address`, `gps`, `phone`, `url`. `gps` je objekt `{"latitude": číslo, "longitude": číslo}`, případně `null`.
- **Akce:** `url`, `phone` vedle názvu, dat, města, země, místa, účinkujících a vazeb na kapely.

Nezjištěné údaje mají hodnotu `null`, nikoli odhad. U telefonů ukládat mezinárodní formát, pokud jej zdroj uvádí. URL má být přednostně oficiální stránka kapely, místa nebo konkrétní akce. GPS musí odpovídat fyzické adrese daného místa, ne pouze středu města. Pokud se klub přestěhoval, každá historická adresa je samostatné fyzické místo a období působení se uvádí jen při doložení.

U každého doplněného kontaktu, adresy a GPS uvést zdroj v příslušném `source_ids` / `sources` poli a stav ověření. Samotné doplnění prázdných polí do starších záznamů neznamená, že jsou údaje ověřené.


## Média kapel a akcí
- **Kapela:** volitelné pole `logo_url` obsahuje přímou URL ověřeného loga kapely. Použít logo z oficiálního webu nebo oficiálního profilu; nezaměňovat za fotografii kapely. Pokud ověřitelné logo není dostupné, hodnota je `null`.
- **Akce:** volitelné pole `poster_url` obsahuje přímou URL plakátu konkrétní akce. Upřednostnit plakát pořadatele nebo oficiální události; nezaměňovat za obecnou fotografii místa či kapely. Pokud plakát není dohledatelný nebo nelze bezpečně přiřadit ke konkrétní akci, hodnota je `null`.
- Odkazy na loga a plakáty evidovat i jako zdroj v `sources.json` a přiřadit je k příslušnému profilu/akci. Přednost má stabilní přímá URL obrázku; pokud zdroj nabízí pouze stránku s plakátem, uložit URL této stránky a typ zdroje jasně označit.
- Tato pole jsou volitelná a doplňují stávající schéma; nepřidávat vymyšlené nebo neověřené URL.


## Cena, plakát a logo

- **Akce:** volitelné pole `price` má tvar `{"currency":"CZK","tiers":[{"amount":300,"note":"předprodej"},{"amount":350,"note":"na místě"}]}`. Každá doložená cenová hladina je samostatná položka; `note` může být `null`. U zdarma lze použít částku 0 s poznámkou `zdarma`. Pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce; neukládat běžnou fotografii nebo výchozí obrázek stránky.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.
