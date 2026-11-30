# Artist Network – pracovní checkpoint

Aktualizováno: 2026-11-30  
Větev: **Volant – koncertní síť od 1. 1. 2026**  
Repozitář: `m4tk0n/kf`, větev `main`

## Aktuální stav seedu

- Kapely: 250
- Akce: 152
- Místa: 99
- Zdroje: 333
- Turné: 4
- Produkční import: zakázán

Jediným zdrojem pravdy je seed v `data/seed_priprava/`, index a stav v `index.json` a `status.json`. Podrobný průběh je v `docs/research-progress.md`.

## Poslední dokončená dávka – Volant 2026

- Oficiální koncertní archiv Volantu byl zpracován do 49 nových eventů v `event_2026_vo.json`.
- Založeno 24 nových minimálních profilů míst v `venue_vo.json`; adresy a provozní údaje zůstávají null, pokud nebyly ověřeny.
- Existující akce 11. 4. Ostrava, 26. 6. Hnačov, 24. 7. Bez Šance Fest XII. a 14. 11. Krásný Volant fest byly propojeny bez zakládání duplicit.
- Přidány profily Dukla Vozovna, Žádnej Stres a minimální neklasifikovaný profil MIMO. Linky na koncerty jsou doplněny do odpovídajících eventů.
- 2. 5. Třemošnice: úplný line-up Žádnej Stres, Dukla Vozovna, Vision Days, Volant; KD Třemošnice, Internátní 365, začátek 18:00; Volant od 23:30.
- 19. 9. Újezdec: Volant + MIMO, začátek 20:00; Volantův set od 22:00. Identita MIMO zůstává neověřená.
- Všechny nové eventy zůstávají `pending`; samotný archivní záznam není nezávislým potvrzením skutečného odehrání.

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
