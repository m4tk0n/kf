# Databáze telefonních čísel

Databáze veřejně uživatelsky hlášených telefonních čísel, původně zamýšlená pro zpracování údajů z KdoMiVolal.eu.

## Stav importu

**Databáze obsahuje ručně ověřené jednotlivé záznamy z veřejných detailních stránek a komunitních indexů.** Nejde o úplný import žádného zdroje; počty v `index.json` vyjadřují pouze aktuálně uložené unikátní záznamy.

## Kategorie

- `spam.json` – nevyžádané a obtěžující hovory
- `scam.json` – podezření na podvod, phishing nebo vydávání se za jiný subjekt
- `telemarketing.json` – marketing a obchodní nabídky
- `bank.json` – banky a finanční instituce
- `insurance.json` – pojišťovny
- `operator.json` – telekomunikační operátoři
- `delivery.json` – doručovací a přepravní služby
- `business.json` – ostatní firmy a služby
- `positive.json` – pozitivně hodnocené hovory
- `neutral.json` – neutrální zkušenosti
- `unknown.json` – neklasifikovaná nebo rozporná hlášení

Jedno číslo může mít více štítků. Kategorie jsou pracovní klasifikace, nikoliv záruka identity volajícího.

## Struktura záznamu

Každá položka obsahuje normalizované telefonní číslo, kód země volacího čísla, případný název firmy/operátora, původ tohoto přiřazení, štítky, souhrn uživatelských hlášení, důvěryhodnost klasifikace a zdroje. `company_status` rozlišuje `directory_label` (označení operátora uvedené v detailu čísla), `user_reported` (firmu uvedl komentující uživatel), `verified` (nezávisle ověřeno) a `unknown`. Označení operátora nesmí být zaměňováno za identitu skutečného volajícího. Telefonní čísla se ukládají jako řetězce, nikdy jako čísla.

Přesné osobní identifikační údaje volajících se nezaznamenávají. Uživatelské komentáře se mají ukládat jen v rozsahu nezbytném pro doložení klasifikace; přednost má stručné shrnutí.

## Ověřování

- Uživatelské tvrzení není samo o sobě ověřenou skutečností.
- Podezření na podvod musí být označeno jako hlášení/podezření, pokud jej nepotvrzuje nezávislý zdroj.
- Rozporná hlášení se zachovávají a vedou k více štítkům nebo stavu `unknown`.
- U každého záznamu se eviduje zdrojová URL a datum získání.
- Neznámé údaje jsou `null`, nikoliv odhad.
- Duplicitní čísla se slučují podle normalizované podoby, původní formát lze uchovat v `reported_as`.

## Omezení zdroje

Tato databáze není oficiálním registrem vlastníků telefonních čísel. KdoMiVolal.eu je komunitní zdroj a komentáře mohou být chybné, zastaralé nebo neúplné. Automatické hromadné stahování se nesmí provádět v rozporu s podmínkami webu nebo technickými omezeními.

## Formát souborů

Každý kategoriální soubor je JSON pole záznamů. Záznam může být například:

```json
{
  "phone": "+420123456789",
  "country": "CZ",
  "company": null,
  "company_status": "unknown",
  "reported_as": ["123 456 789"],
  "categories": ["spam", "telemarketing"],
  "classification": {
    "status": "user_reported",
    "confidence": "low",
    "summary": null
  },
  "reports": [],
  "sources": [],
  "first_seen": null,
  "last_checked": null
}
```
