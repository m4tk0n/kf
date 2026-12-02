# Registr kapel – struktura a pojmenování

Tento adresář obsahuje profily kapel. Soubory jsou rozdělené do podadresářů podle prvního znaku zobrazovaného názvu kapely.

## Adresář

- Název kapely se nejprve normalizuje: odstraní se diakritika a převede se na malá písmena.
- Pokud normalizovaný název začíná písmenem a–z, použije se odpovídající adresář: `a/` až `z/`.
- Pokud začíná číslicí, interpunkcí nebo jiným znakem, použije se adresář `#/`.
- Členy názvu jako „The“, „Die“ nebo „Los“ se neodstraňují. Rozhoduje první znak skutečně evidovaného názvu.
- Příklady: `The Fialky` → `t/`; `Čertůf Punk` → `c/`; `123 Punk` → `#/`.

## Název souboru

Používá se formát:

`<ID>_<slug-nazvu>-<iso2>.json`

- `ID` je pětimístné stabilní ID kapely, např. `00024`.
- `slug-nazvu` je ASCII slug názvu: malá písmena, číslice a pomlčky; bez diakritiky.
- `iso2` je malé ISO 3166-1 alpha-2 označení ověřené země původu, např. `cz`, `sk`, `pl`.
- Prefix `band_` se nepoužívá, protože typ entity určuje adresář.
- ID se nemění při změně názvu, slug se může změnit podle aktuálního evidovaného názvu.
- Neznámá země se nesmí odhadovat ani nahrazovat smyšleným kódem. Takový záznam zůstane do ověření bez finálního názvu souboru s ISO2; nejprve se vyřeší země původu.

## Index

Centrální index zůstává v `/jsons/_index_band.json`. Každá položka obsahuje ID a cestu relativní k adresáři `/jsons/`, např.:

```json
{
  "id": "00024",
  "file": "band/s/00024_sps-cz.json"
}
```

Při přesunu nebo přejmenování profilu se musí současně aktualizovat cesta v indexu. Samotné ID a `identity_id` v JSON profilu zůstávají beze změny.

## Plnohodnotný příklad

Soubor `s/00024_sps-cz.json` je existující profil kapely SPS, nikoli duplicitní demonstrační záznam. Zachovává původní ID, identitu, výzkumný popis, diskografické pole a doložené zdroje.
