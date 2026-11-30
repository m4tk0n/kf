# Artist Network – pracovní checkpoint

Aktualizováno: 2026-11-30  
Větev: **The Fialky 2026 → úplný archiv koncertů → line-upy, místa a rekurze**  
Repozitář: `m4tk0n/kf`, větev `main`

## Aktuální stav seedu

Počty entit se nezapisují ručně do checkpointu. Aktuální počet akcí, kapel, míst, zdrojů a turné se zjišťuje přímým přepočtem z JSON souborů v `data/seed_priprava/` a kontrolou `index.json`. Produkční import je zakázán.

## Poslední dávky – Volant 2026

- Oficiální koncertní archiv Volantu byl zpracován do 49 nových eventů; 4 dříve existující eventy byly propojeny bez duplicit.
- Přidáno 24 nových míst a profily Dukla Vozovna, Žádnej Stres a MIMO.
- Větev přes Duklu Vozovnu přidala dalších 5 eventů v říjnu a listopadu 2026, 4 místa a 6 minimálních profilů dalších účinkujících.
- Všechny eventy zůstávají pending / unknown, pokud není nezávisle doloženo skutečné odehrání.
- Přesné údaje a zdroje jsou uvedeny v `docs/research-progress.md`.

## Nedokončená větev a další kroky

1. Projít koncertní archiv Dukly Vozovny od 1. 1. 2026; dohledat její samostatné koncerty, celé line-upy, místa a pořadatele.
2. Projít koncertní archiv Žádného Stresu od 1. 1. 2026 a navazující festivaly.
3. Jednoznačně identifikovat MIMO; do té doby nerozšiřovat jeho samostatnou koncertní historii.
4. Doplnit zbývající účinkující uvedené v oficiálním archivu Volantu (např. Fousatej Hat, Projekt X, Záviš, Baumaxa a další) a ověřit jejich identity.
5. Ověřit adresy nových venue a potvrzení skutečného odehrání, pokud existují reporty, fotografie nebo archivy kapel.
6. Pokračovat rekurzí až do hloubky 10 hran; každou novou akci rozpracovat na celý line-up a každou novou prioritní CZ/SK kapelu zařadit do fronty koncertní historie.

## Kontrolní pravidla

- Nedublovat existující eventy; stejné datum na různých místech zůstává samostatnou akcí.
- Ukládat jen doložené vazby; neznámé údaje ponechávat null.
- U vícedenních akcí zachovat rozlišení dnů a časů vystoupení.
- Nezaměňovat čas vystoupení kapely za začátek celé akce.
- Žádný import do produkce.

1. Projít koncertní archivy nově objevených kapel z větve Dukly Vozovny: Panthenol, Fast Food Orchestra, Počasí, Všechno Špatně, Nukleární hovada a Pořádně Cáklej Tým.
2. Pokračovat samostatnou koncertní historií Žádného Stresu a ověřit identitu MIMO.
3. Doplnit úplné line-upy a adresy nových míst, potvrdit skutečné odehrání, pokud existují reporty/fotografie.
4. Pokračovat rekurzí až do hloubky 10 hran; každou novou akci rozpracovat na celý line-up a každou prioritní CZ/SK kapelu zařadit do fronty.

## Kontrolní pravidla

- Nedublovat existující eventy; stejné datum na různých místech zůstává samostatnou akcí.
- Ukládat jen doložené vazby; neznámé údaje ponechávat null.
- U vícedenních akcí zachovat rozlišení dnů a časů vystoupení.
- Nezaměňovat čas vystoupení kapely za začátek celé akce.
- Žádný import do produkce.


## Poslední dávka – The Fialky 2026

- Z oficiálního archivu odehraných koncertů The Fialky za rok 2026 byly zpracovány všechny položky od ledna do listopadu; dny označené kapelou jako „nehrajeme“ nebyly převedeny na akce.
- V seedu je nyní 56 akcí propojených s `band-thefialky` napříč soubory. `event_2026_tf.json` obsahuje výhradně 25 eventů s klíči `event-thefialky-*`. Jedenáct zastávek PUNKROCK ON THE ROAD je vedeno v `event_2026_pu.json` a Starák Fest 2026 v `event_2026_st.json`. Další účasti The Fialky jsou vazby doplněné do již existujících eventů.
- Založeno turné **PUNKROCK ON THE ROAD – TOUR 2026** s 11 zastávkami a nadřazenou vazbou v `tour.json`.
- Zachováno všech 12 eventů turné **God Save The Punk II. 2026** a doplněna vazba na festivaly Starák Fest, Punkáči deťom, Brněnec Fest, Staré Pušky fest, Kravín Fest, Bez Šance Fest XII. a další koncerty/festivaly z archivu.
- U Starých Pušek fest a Kravín Fest byl rozsah dat upraven podle doloženého vícedenního průběhu; časy The Fialky jsou vedeny jako časy vystoupení, ne začátek celé akce.
- Nic nebylo importováno do produkce.

## Nedokončená větev – The Fialky 2026

1. Doplnit a ověřit přesná fyzická místa u eventů, kde zatím `venue_key` zůstává null; zejména 9 zastávek PUNKROCK ON THE ROAD a festivalové areály.
2. Rozšířit částečné line-upy na kompletní programy podle oficiálních rozpisů a zdrojů pořadatelů; střídající support PUNKROCK ON THE ROAD přiřazovat jen tam, kde je doložen pro konkrétní zastávku.
3. Z každého eventu projít ostatní účinkující, pořadatele, festivaly a místa; nové prioritní CZ/SK kapely zařazovat do fronty koncertní historie.
4. Pokračovat rekurzí až do hloubky 10 hran, deduplikovat každou novou akci a zaznamenávat konkrétní zdroje vazeb.
5. Poté projít aktuální koncertní kalendář The Fialky pro rok 2027 a další roky, odděleně od archivu odehraných koncertů.
6. Žádný import do produkce.


## Oprava rozdělení event souborů – 30. 11. 2026

- Opraveno chybné zařazení: `event_2026_tf.json` nyní obsahuje pouze 25 eventů s klíči začínajícími `event-thefialky-`.
- 11 eventů PUNKROCK ON THE ROAD bylo přesunuto do `event_2026_pu.json`; Starák Fest 2026 do `event_2026_st.json`.
- Ověřeno: všechny tři soubory mají správné cesty v `index.json`; osm omylem vytvořených souborů `event_2018_tf.json` až `event_2025_tf.json` bylo odstraněno a jejich indexové záznamy vyčištěny.
- Odstraněn také nepoužitý zdroj `source-thefialky-concert-archive-2018-2025` a jeho vazba z profilu kapely. Archivní roky 2018–2025 nebyly do seedu zapsány.
- Produkční import nebyl proveden.


## Rekurzivní větev Bulač – 1. 12. 2026

- Přidán event Po nás potopa vol.3 (17. 4. 2026) v Rock Hill music clubu; celý line-up: Zákaz konzumace, Bulač a Štolwerk Děhylov.
- Založena venue Rock Hill music club s ověřenou adresou a nové profily účinkujících. Neověřená identita Štolwerk Děhylov zůstává unclassified.
- Další krok: pokračovat přes koncertní archiv Zákaz konzumace, Bulač a ostatní nové kapely; hloubka až 10 hran, bez produkčního importu.
