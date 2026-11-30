# Propojený seed K&F

Všechny katalogové návrhy akcí, kapel, míst a turné jsou ve stavu `pending`; nejsou publikované. U zdrojů pole `status` vyjadřuje ověření zdroje.

## Soubory

- `events.json` – akce, jejich vystoupení, vazby na místa, kapely a turné
- `bands.json` – kapely včetně zpětných vazeb na akce a turné
- `venues.json` – místa včetně zpětných vazeb na akce
- `tours.json` – turné a vazby na zastávky a kapely
- `sources.json` – zdroje, na které odkazují ostatní záznamy
- `status.json` – rozsah sběru, počty a výsledek kontroly integrity

## SQL seed do databázové fronty

Při čisté instalaci se připravené záznamy vloží do tabulky `pending` soubory v `install/sql/seed/`. Plný původní záznam je uložen v `pending.payload`; návrhy se nevkládají do katalogových tabulek. SQL soubory se spouštějí pouze při instalaci / opětovném spuštění instalátoru, nikoli běžným FTP deployem.

## Propojení

Vazby používají stabilní textová ID: akce → místa, vystoupení → kapely, akce → turné, turné → zastávky a kapely. Neznámé vazby zůstávají prázdné nebo `null`; nevytvářejí se odhadem.

## Stav kontroly k 30. 11. 2026

- 1,346 akcí, 137 kapel, 83 míst, 19 turné a 337 zdrojů.
- Všechna ID i existující vazby procházejí kontrolou integrity.
- 1,166 akcí je bez přiřazeného místa.
- U 49 vystoupení chybí vazba na profil kapely a u 45 chybí datum vystoupení; údaje zůstávají k ruční kontrole.
- Doplněno dalších sedm akcí The Fialky: Ostrava, Rock for People, Benátská!, YESFEST, Motosraz Kameňák a obě zastávky Punkrock X-MAS 2026.
- Hřebejkárna 12. 6. v Chomutově je propojena s The Fialky, Nežfaleš, Totálním nasazením, Peshatou a Duklou Vozovnou.
- Punkrock X-MAS 2026 je nadřazené turné/akční řada se dvěma zastávkami: Jablonec nad Nisou a Praha.
- Nově doplněna místa Park 360, Sportovní areál Vesec, Dřenice u Chebu, Motosraz Kameňák a STAGE klub s ověřenými polohami nebo adresami.

## Cena, plakát a logo

- **Akce:** volitelné pole `price` obsahuje ověřené cenové hladiny s měnou; pokud cena není ověřená, pole se vynechá nebo zůstane `null`.
- **Akce:** volitelné pole `poster_url` je přímá URL plakátu konkrétní akce.
- **Kapela:** volitelné pole `logo_url` je přímá URL ověřeného loga kapely; neukládat fotografii kapely.
- Ceny, plakáty a loga musí mít odpovídající zdroj v `sources.json` a odkaz na zdroj v záznamu.
