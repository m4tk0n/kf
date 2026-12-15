# Datová sada telefonních čísel

## Formát `all.txt`

- UTF-8 bez BOM, konce řádků LF.
- Jedno normalizované číslo ve formátu E.164 na řádek (např. `+420...`).
- Bez hlavičky, bez duplicit, lexikograficky seřazeno.
- Soubor se vytváří dočasně jako `all.txt.tmp`, po úplném zápisu a `fsync` se atomicky přejmenuje na `all.txt`.
- Po vytvoření se streamově kontroluje počet řádků, formát a řazení.

## Bezpečné čtení

U větších souborů (5 MB a více) čti po řádcích, nikoli metodou `read_text()` / `read()` do paměti:

```python
from pathlib import Path

with Path("numbersp/all.txt").open("r", encoding="utf-8") as f:
    for line in f:
        number = line.rstrip("\\r\\n")
        # zpracuj jedno číslo
```

Při stažení z GitHubu používej raw soubor nebo `git clone`; nezobrazuj celý obsah přes GitHub Contents API ani do logů Actions. Zápis do repozitáře provádí workflow přes Git a ne přes Contents API, takže se celý 5MB soubor neposílá jako jeden obsahový požadavek.

## Obnova a kontrola

- Zdrojové JSONL soubory se čtou streamově.
- Při navázání se případný neúplný poslední JSONL řádek po přerušeném zápisu odstraní; úplné řádky zůstanou zachovány.
- `all.csv` i `all.txt` se nahrazují atomicky, takže čtenář neuvidí částečně zapsaný výstup.
- Workflow před commitem ověřuje, že TXT existuje, je správně seřazený a má platný formát.
- `.gitattributes` sjednocuje konce řádků na LF.

Příklad stažení bez načítání přes API:

```bash
curl -L https://raw.githubusercontent.com/m4tk0n/kf/main/numbersp/all.txt -o all.txt
```
