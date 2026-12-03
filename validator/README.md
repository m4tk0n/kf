# Validátor seed dat

Kontrolní nástroj pouze pro čtení podle `README.md` seed úložiště (kap. 9). Nic nezapisuje, nepřejmenovává ani neimportuje.

## Struktura

```
validator/
├── index.php            stránka (hlavičky, načtení assetů s cache-busting)
├── api.php              serverový sken seed adresáře (JSON, jen čtení, chráněno tokenem)
├── config.php           cesta ke seed datům, token, limity
├── templates/app.html   markup aplikace
└── assets/
    ├── validator.css    styly (kompaktní mobilní rozložení, světlý/tmavý režim)
    └── js/
        ├── core.js      pomocné funkce, stav, schémata typů, normalizace cest
        ├── rules.js     run(): všechny kontroly
        ├── ui.js        vykreslení, načítání složky, filtry
        └── server.js    tlačítko Server (načtení přes api.php)
```

## Použití

1. Nahraj složku `validator/` na server s PHP 8.1+ (stačí i bez PHP, viz bod 3).
2. Server režim: v `config.php` nastav `VALIDATOR_ROOT` a `VALIDATOR_TOKEN`, pak otevři `/validator/?token=TVŮJ_TOKEN`. Prázdný token = server režim je zamčený. Chceš-li použít přihlášení aplikace, uprav `validator_authorized()`.
3. Bez serveru: tlačítkem Složka (nebo přetažením) načti `seed-priprava` či `json` přímo z počítače nebo telefonu; vše běží v prohlížeči.
4. Režimy Katalog a Ukázky se nemíchají. Ukázky (`_examples`) se kontrolují jen strukturálně.

## Nové pravidlo

Přidej kontrolu do `run()` v `assets/js/rules.js` přes `add(rec, 'ERROR'|'WARNING'|'INFO', KÓD, jsonPath, popis, tip)`. Při změně datového modelu uprav nejdřív ukázky a README, potom schémata v `core.js` (`SP`, `IX`).
