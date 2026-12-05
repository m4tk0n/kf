# K&F – pracovní deník posledních pěti kroků

Tento soubor je krátká auditní stopa pro dohledání chyb v postupu. Obsahuje nejvýše pět posledních jednotlivých kroků; trvalé opravy a rozhodnutí se zapisují také do `REPAIR-LOG.md`. Časová zóna: Europe/Prague.

## Krok 1 – kontrola pravidel po upozornění na neúplný line-up
- Datum: 2026-12-05
- Záměr: ověřit, zda metodika vyžaduje rešerši kapel před založením akce.
- Provedeno: znovu načten `install/seed_research/README.md`, `data/seed-priprava/README.md` a `data/seed-priprava/RESEARCH.md`.
- Zjištění: pravidla vyžadují zdrojové ověření line-upu, skutečného vystoupení a profilu každé identifikované kapely; neúplné údaje nelze vydávat za dokončenou rešerši.
- Změny katalogu: žádné.
- Ověření: text metodiky načten z aktuálního GitHubu.
- Stav: dokončeno.

## Krok 2 – kontrola záznamů akcí z roku 1988
- Datum: 2026-12-05
- Záměr: zjistit, jaké údaje byly uloženy u festivalu v Černovíru a koncertu na pražském parníku.
- Provedeno: načteny event JSON soubory `1988-xx-xx_000001_podzemni-hudebni-festival-chromek.json` a `1988-xx-xx_000002-chromekuv-koncert-na-parniku.json`.
- Zjištění: oba záznamy mají prázdný `lineup`; zdroje zatím identifikují akce, nikoli kapely.
- Změny katalogu: žádné.
- Ověření: obsah obou souborů přečten; nebyly upraveny.
- Stav: dokončeno.

## Krok 3 – dohledání fotografických stop Černovíra 1988
- Datum: 2026-12-05
- Záměr: ověřit, zda existují další fotografie nebo popisky umožňující určit účinkující.
- Provedeno: prohlédnuty fotografické stopy v profilu Jaroslava Chromka na Paměti národa; porovnány popisky festivalu 1988 a festivalu z prosince 1986.
- Zjištění: u roku 1988 je fotografie vystoupení, ale dostupný popisek kapelu nejmenuje. U samostatného festivalu 1986 jsou uváděny Psí vojáci, Stará dobrá ruční práce, Klikoroh, Moderní doba a Absolutní bezedno; tento line-up není důkazem pro rok 1988.
- Změny katalogu: žádné; kapely nebyly připojeny k akci 1988.
- Ověření: rozlišení obou ročníků zachováno.
- Stav: částečně dokončeno; identita kapely z fotografie zůstává otevřená.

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
