# Artist Network – pracovní checkpoint

Aktualizováno: 2026-11-30  
Větev: **The Fialky 2026 → PUNKROCK ON THE ROAD → festivalové a klubové vazby**  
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

- Z oficiálního archivu a oznámení kapely doplněno samostatné turné **PUNKROCK ON THE ROAD – TOUR 2026** s 11 zastávkami od 14. 2. do 17. 4. 2026.
- Založeno 11 eventů a nadřazený záznam turné; všechny zastávky propojeny s The Fialky, Totálním nasazením a Nežfaleš.
- Doplněn samostatný event Starák Fest 2026 v Říčanech a vazba The Fialky.
- The Fialky doplněny do existujících eventů Brněnec Fest a Staré Pušky fest; Staré Pušky fest opraven na rozsah 10.–11. 7. 2026.
- Již existující vazby na The Fialky v akcích Tři sestry 41 let, Houba/Vision Days (23. 1.), Bez Šance Fest XII., Punkáči deťom a 12 zastávkách God Save The Punk II. byly zachovány.
- Všechna data zůstávají v pracovním seedu; nic nebylo importováno do produkce.

## Nedokončená větev – The Fialky 2026

1. Pokračovat zbývajícími položkami oficiálního archivu The Fialky z ledna až září 2026, které zatím nemají event v seedu (Winter punk mini tour, Zimní Brněnec, samostatné koncerty a festivaly).
2. U každé položky ověřit shodu data, města a místa proti existujícím eventům; nevytvářet duplicity.
3. Doplnit přesná venue pro 9 zastávek PUNKROCK ON THE ROAD, kde zatím zůstává venue_key null, a normalizovat kompletní line-upy včetně střídajícího supportu.
4. Z každé nové akce rozšířit line-up, místa, pořadatele a prioritní CZ/SK kapely; pokračovat rekurzí až do hloubky 10 hran.
5. Žádný import do produkce.
