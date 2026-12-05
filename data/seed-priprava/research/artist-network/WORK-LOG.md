# K&F – pracovní deník posledních pěti kroků

Tento soubor je krátká auditní stopa pro dohledání chyb v postupu. Obsahuje nejvýše pět posledních jednotlivých kroků; trvalé opravy a rozhodnutí se zapisují také do `REPAIR-LOG.md`. Časová zóna: Europe/Prague.

## Krok 4 – kontrola pražského parníku 1988
- Datum: 2026-12-05
- Záměr: zjistit, zda dvě fotografie potvrzují loď nebo účinkující.
- Provedeno: zkontrolovány dvě fotografie a jejich popisky v archivu Paměti národa; porovnány s oddělenými stopami parníku 1987 a 1989.
- Zjištění: popisky dokládají koncert pořádaný Jaroslavem Chromkem na pražském parníku v roce 1988, nikoli jméno lodi ani kapely. Účinkující z akcí 1987/1989 nelze přenést.
- Změny katalogu: žádné.
- Ověření: žádná neprokázaná kapelní ani venue vazba nebyla vytvořena.
- Stav: dokončeno pro dostupné popisky; identifikace zůstává otevřená.

## Krok 5 – vyhodnocení procesní chyby
- Datum: 2026-12-05
- Záměr: zaznamenat příčinu nedostatečného postupu a zavést auditní stopu.
- Provedeno: porovnána posloupnost založení eventů s metodikou; připravena povinnost vést posledních pět kroků a oddělovat rešerši line-upu od zápisu eventu.
- Zjištění: eventy byly založeny před dokončením hledání a ověření účinkujících. Prázdný line-up zakryl neprovedenou rešerši.
- Změny katalogu: žádné v tomto kroku.
- Ověření: pravidla auditního deníku doplněna do README a RESEARCH metodiky; katalogové záznamy zůstaly beze změny.
- Stav: dokončeno.

## Další krok
Než se vytvoří nebo upraví jakákoli akce, pokračovat v identifikaci účinkujících pro Černovír 1988 a pražský parník 1988. Pro každou nalezenou kapelu nejprve ověřit identitu, vytvořit její profil a doložit skutečné vystoupení. Teprve poté upravovat line-up a vazby akce.

## Krok 6 – zavedení obnovitelného zápisu a ochrany ID
- Datum: 2026-12-05
- Záměr: zabránit tomu, aby přerušení vícesouborového zápisu zanechalo neúplnou entitu, vadný index nebo nesoulad čítače.
- Provedeno: doplněn transakční postup do `data/seed-priprava/README.md` a `data/seed-priprava/RESEARCH.md`; vytvořen `research/artist-network/WRITE-STATE.json`; trvalé rozhodnutí zapsáno do `REPAIR-LOG.md`.
- Zjištění: jednotlivé GitHub soubory se ukládají samostatně, proto vícesouborový zápis není atomický. Je nutné evidovat rozpracovanou operaci a po návratu ji nejprve dokončit nebo opravit.
- Rozhodnutí: nové ID se nejprve rezervuje; při přerušení se nikdy neuvolní ani znovu nepoužije. Nová alokace je zakázána, dokud journal není vyřešen.
- Změněné soubory: `README.md`, `RESEARCH.md`, `WRITE-STATE.json`, `REPAIR-LOG.md`, `WORK-LOG.md`.
- Ověření: README commit `c1f1626`, WRITE-STATE commit `2a98b46`, RESEARCH commit `9c2c1fa`, REPAIR-LOG commit `869d6a4`. Následuje zpětné načtení všech pěti souborů.
- Stav: pravidla a journal zapsány; závěrečná read-back kontrola právě probíhá.

## Krok 7 – doplnění chybějící složky kapel
- Datum: 2026-12-05
- Záměr: sjednotit fyzickou strukturu katalogu; json/band/ chyběla, přestože ji README a příklady předpokládají.
- Provedeno: ověřen obsah json/, json/index/ a _examples; vytvořeny json/band/README.md a json/band/cz/README.md.
- Zjištění: _examples/band/ obsahuje pouze vzorový profil, nikoli skutečnou složku katalogu ani kapelní záznamy. indexf.json je rejstřík fanzinů, nikoli kapel. Příklad kapelního indexu stanoví tvar indexb_cz_{letter}.json.
- Rozhodnutí: nevytvářet prázdné ani smyšlené kapelní profily a nepřidělovat ID. Písmenovou podsložku a odpovídající index vytvořit společně až s prvním ověřeným profilem daného písmene.
- Změněné soubory: data/seed-priprava/json/band/README.md, data/seed-priprava/json/band/cz/README.md, WORK-LOG.md.
- Ověření: čeká se na zpětné načtení obou nových souborů a tohoto deníku.
- Stav: strukturální oprava provedena; žádná entita ani čítač nebyly změněny.


## Krok 8 – vytvoření nového profilu HNF
- Datum/čas: 2026-12-05 11:32–11:36 Europe/Prague
- Záměr: znovu vytvořit úplný profil HNF v čistém staging katalogu, nikoli převzít starý profil nebo jeho ID.
- Provedeno: znovu ověřena identita a historie podle ČT Bigbít, Fobia/Pařát, PHR Records, iDNES, CzechMusic a Bandzone; zpracována původní sestava, předchůdci, časová osa 1985–1988, nahrávky a pozdější návrat v roce 2021.
- Změny: vytvořen `json/band/cz/h/000001_hnf.json`; vytvořen `json/index/indexb_cz_h.json`; aktualizován `json/band/cz/README.md`; rezervován band counter 000001.
- ID: nový katalogový HNF má ID 000001. Staré ID 000175 zůstává pouze v zachovaných historických source dossiers a není aktivní vazbou.
- Zdroje: https://www.ceskatelevize.cz/specialy/bigbit/kapely/2662-hrdinove-nove-fronty-hnf/ ; https://www.fobiazine.net/article/2438/xiii--stoleti--15-let-bratrstva-vlkodlaka---cast-1-/ ; https://phr.cz/hnf.htm ; https://www.idnes.cz/kultura/hudba/petr-stepan-hrdinove-punkova-legenda-album-koncerty.A210611_175240_hudba_stad ; https://w.czechmusic.net/band.php?id=1256-Hrdinove-nove-fronty ; https://bandzone.cz/hnf
- Ověření: čeká na zpětné načtení profilu, indexu, čítače a statusu.
- Stav: profil a index vytvořeny; transakce zůstává otevřená do read-back validace a aktualizace statusu.
