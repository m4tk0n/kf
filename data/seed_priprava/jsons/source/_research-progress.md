# K&F – aktuální stav rekurzivního výzkumu

> **Jediný autoritativní checkpoint.** Při každém pokračování výzkumu nejprve načti tento soubor. Ostatní výzkumné dokumenty jsou podpůrný archiv, nikoli aktuální stav.

## Základní údaje

- **Aktualizováno:** 2. 12. 2026
- **Dokončená pracovní jednotka:** PUNKROCK ON THE ROAD – TOUR 2026
- **Klíč turné:** `tour-punkrock-on-the-road-2026`
- **ID turné:** `00001`
- **Stav:** vytvořeno, zapsáno a ověřeno; typové indexy mají jedinečná ID a všech 11 zastávek má správné `tour_id`, `venue_id` a vazby na kapely
- **Rozsah:** 11 samostatných zastávek od 14. 2. do 17. 4. 2026
- **Hlavní kapely:** The Fialky, Totální nasazení, Nežfaleš
- **Další doložení účinkující:** Deratizéři, Dilemma In Cinema, Beautiful Bastards; Peshata pouze na plzeňské zastávce
- **Produkční import:** zakázán; produkční data nebyla měněna

## Zapsaná data

### Turné a zastávky

- Soubor turné: `data/seed_priprava/jsons/_tour.json`
- Turné má ID `00001` a obsahuje chronologicky seřazené event ID `00002` až `00012`.
- Každý z 11 event profilů má jako první pole `tour_id: "00001"`; původní Brněnecfest `00001` má `tour_id: null`.
- Audit všech 11 nových event profilů potvrdil shodu ID, `tour_id`, `venue_id` a všech ID účinkujících.
- Typové indexy kapel, míst a akcí byly zkontrolovány: 8 / 12 / 12 jedinečných ID, bez duplicit.
- Každá zastávka je samostatný event; místo, sestava, pořadí a časy jsou pouze v event profilu.

| ID eventu | Datum | Město | Venue ID |
|---|---|---|---|
| 00002 | 2026-02-14 | Plzeň | 00002 |
| 00003 | 2026-02-27 | Volyně | 00003 |
| 00004 | 2026-03-13 | Teplice | 00004 |
| 00005 | 2026-03-14 | Bratislava | 00005 |
| 00006 | 2026-03-20 | České Budějovice | 00006 |
| 00007 | 2026-03-21 | Praha | 00007 |
| 00008 | 2026-03-27 | Zlín | 00008 |
| 00009 | 2026-03-28 | Brno | 00009 |
| 00010 | 2026-04-10 | Pardubice | 00010 |
| 00011 | 2026-04-11 | Liberec | 00011 |
| 00012 | 2026-04-17 | Karlovy Vary | 00012 |

### Nové profily kapel

- `band_00002` The Fialky
- `band_00003` Totální nasazení
- `band_00004` Nežfaleš
- `band_00005` Deratizéři
- `band_00006` Dilemma In Cinema
- `band_00007` Beautiful Bastards
- `band_00008` Peshata

Všechny profily kapel `00002–00008` byly následně doplněny do úplné struktury: stabilní `key`, `identity_id`, aliasy, město a země, rok vzniku, žánry a klasifikace, oficiální a další ověřené URL, logo (null, pokud nebylo ověřeno), historie, první koncert, informace o současných a bývalých členech pouze v `description.text`, diskografie, kontakty a zdroje. Neznámé údaje zůstávají null nebo prázdné.

### Nová místa

- `venue_00002` Hala Depo 2015, Plzeň
- `venue_00003` Sál Na Nové, Volyně
- `venue_00004` Dům kultury Teplice
- `venue_00005` Majestic Music Club, Bratislava
- `venue_00006` KD Vltava, České Budějovice
- `venue_00007` MeetFactory, Praha
- `venue_00008` Masters of Rock Café, Zlín
- `venue_00009` První Patro, Brno
- `venue_00010` ABC klub, Pardubice
- `venue_00011` Dům kultury Liberec
- `venue_00012` Lidový Dům Stará Role, Karlovy Vary

### Zdroje

Nové samostatné source profily:
- `jsons/source/source_ba.json` – 11 detailních stránek zastávek na Bandzone
- `jsons/source/source_th.json` – oficiální oznámení a koncertní archiv The Fialky
- `jsons/source/source_ne.json` – oficiální zpráva Nežfaleš po turné
- `jsons/source/source_to.json` – oficiální novinky Totálního nasazení
- `jsons/source/source_sm.json` – skupina předprodejů SMS Ticket
- `jsons/source/source_band_profiles.json` – 23 samostatných důkazních záznamů k úplným profilům sedmi kapel

Každý nový event, band a venue má vlastní `sources[]` s URL a vysvětlením, co zdroj dokládá. Zdrojové profily mají vazby v poli `links[]`.

## Aktuální katalog a čítače

Po dokončení této jednotky:

- Kapely: 8 profilů, poslední ID `00008`
- Místa: 12 profilů, poslední ID `00012`
- Akce 2026: 12 profilů, poslední ID `00012`
- Turné: 1 položka, poslední ID `00001`

Autoritativní čítače v `jsons/_counters.json`:
```json
{
  "band": 8,
  "venue": 12,
  "tour": 1,
  "event": 12
}
```

Používají se pouze oddělené typové indexy:
- `jsons/_index_band.json`
- `jsons/_index_venue.json`
- `jsons/_index_event_YYYY.json`

**Společný `_index.json` se nevytváří ani nepoužívá.** Turné nemá samostatný typový index; všechna turné jsou v jediném `jsons/_tour.json`. Zdroje jsou v samostatných profilech a jejich důkazní vazby jsou v `sources[]` entit.

## Otevřené body po této jednotce

- U části venue je GPS ponecháno jako `null`; doplnit pouze po ověření konkrétního prostoru.
- U The Fialky existuje rozpor v oficiálních podkladech ohledně příchodu Toma (říjen 2001 vs. říjen 2002); obě varianty jsou zachovány.
- U Deratizérů Bandzone uvádí současná jména členů bez nástrojů; historická sestava z oficiálního archivu je oddělena a není vydávána za aktuální.
- U Peshaty není u všech vydání doložen fyzický formát ani rok na oficiálním webu; diskografie obsahuje pouze doložené roky a typy nosičů.
- Při budoucí změně turné znovu ověřit obousměrnou integritu `_tour.json` ↔ `event.tour_id` ↔ event index.
- Názvy a sestavy zastávek jsou doloženy jednotlivými stránkami Bandzone; hlavní trojice kapel je potvrzena oficiálními stránkami The Fialky, Totálního nasazení, Nežfaleš a SMS Ticket.

## Další konkrétní krok

Profily kapel 00002–00008 a jejich 23 source záznamů byly zkontrolovány: povinná pole existují, diskografie má validní položky a zdrojové vazby používají samostatná pole. Nevyřešené rozpory a neznámé údaje jsou uvedeny u profilů. Nyní pokračovat v aktivní větvi HNF: Hrdinové nové fronty → Rockfest 87 → F.P.B. → Punkový parník 1985. v dříve rozpracované větvi **Hrdinové nové fronty (HNF)**: auditovat doloženou cestu HNF → Rockfest 87 → F.P.B. → Punkový parník 1985 proti skutečně existujícím profilům a doplňovat pouze chybějící ověřené záznamy. Maximální hloubka zůstává 3 hrany. Historické poznámky jsou v `data/seed_priprava/research/artist-network/README.md`; tento checkpoint je jediný zdroj aktuálního stavu.

## Pravidla pokračování

1. Před novým zápisem načti tento checkpoint, příslušný typový index, čítače a relevantní profily.
2. Zachovej stávající ID; nové ID přiděluj výhradně podle `_counters.json`.
3. Každou novou kapelu, akci, místo a zdroj ihned zapiš do existující struktury seed a připoj doložené vazby.
4. U každé zastávky turné musí souhlasit ID v `_tour.json` a `tour_id` v event profilu.
5. Nepoužívej společný index, nevytvářej paralelní JSON úložiště a nic neimportuj do produkce.
6. Po každé dokončené pracovní jednotce aktualizuj tento checkpoint s přesným stavem a dalším konkrétním krokem.


## Upřesnění struktury profilů kapel

- Samostatné pole `members` se nepoužívá a nesmí se vytvářet.
- Informace o současných i bývalých členech, nástrojích a obdobích působení patří výhradně do `description.text`.
- Profily kapel `00002–00008` byly převedeny: údaje z původního pole `members` byly začleněny do popisu a pole odstraněno.
