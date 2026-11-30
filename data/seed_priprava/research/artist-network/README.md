# Artist Network – pracovní checkpoint

Aktualizováno: 2026-11-30  
Větev: **Volant 2026 → Dukla Vozovna → další koncertní síť**  
Repozitář: `m4tk0n/kf`, větev `main`

## Aktuální stav seedu

- Kapely: 254
- Akce: 157
- Místa: 103
- Zdroje: 339
- Turné: 4
- Produkční import: zakázán

Jediným zdrojem pravdy je seed v `data/seed_priprava/`, index a stav v `index.json` a `status.json`. Podrobný průběh je v `docs/research-progress.md`.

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
