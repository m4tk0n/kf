> **AKTUÁLNÍ REŽIM (uživatelský pokyn 2026-12-05):** Pracuje se pouze na výzkumu a ověřování vazeb mezi kapelami, koncerty, festivaly, místy, osobami, pořadateli a prameny. Žádné katalogové entity, profily, JSON, ID, čítače ani indexy se nevytvářejí. Výsledky a nehotová práce musí být evidovány jako výzkumné poznámky v Markdownu; každá vazba má stav (ověřená / pravděpodobná / nepotvrzená / vyvrácená), zdroj a konkrétní další krok. Starší části metodiky popisující katalogové zápisy jsou pozastavené, dokud uživatel režim výslovně nezmění.

# Concert-network research methodology

## Objective

Build a source-backed graph of Czech and Slovak bands, concerts, festivals, tours and venues. The active root branch is the origins of Czech punk (1977–1981), with the HNF (1985–1988) network retained as a later connected branch. The current research distinguishes the first clearly punk band, the first public punk repertoire by an alternative band, and the first dedicated punk bands; it does not collapse these into a single unsupported 'first'.

## Scope

- Primary genre scope: punk, punk rock and ska-punk, including mixed-genre events when a punk band is part of the verified line-up.
- HNF historical exception through 31 December 1990: include hardcore, metal, rock and underground acts when they are directly connected to HNF's concert/festival network or to a band discovered through that network. Preserve the source's own genre description; do not relabel an act as punk without evidence.
- After 1990, include non-punk genres only where a documented punk connection remains.
- Historical foreign-band expansion through 31 December 1999 is allowed: add foreign bands when they are documented participants in a researched historical concert, festival or tour, even if the event has no direct Czech/Slovak performer. Jarocin and comparable historical festival networks may therefore form their own connected research branches. Build profiles and follow their documented event/venue/band links within the historical scope; do not expand unrelated scenes without a verified graph edge. Foreign venues are added when needed to represent a documented event.

## Historical band catalogue rule

- User instruction: for the historical period through 31 December 1990, save every identifiable band encountered in relevant research sources, regardless of genre and even if it has no direct Czech/Slovak event edge yet. The goal is to preserve historical context and source trails that may later reveal connections.
- Create a source-backed band profile with the best available biography, timeline, genre, discography and aliases. Mark partial profiles honestly and leave unknown fields null. Do not label non-punk bands as punk.
- This catalogue rule does not authorize inventing event participation or linking a band to an event without evidence. It also does not require expanding unrelated scenes indefinitely: follow further links only where research sources establish a relevant historical context or graph edge.

## Genre priority and historical bridges (user instruction, 2026-12-05)

- **Punk remains the primary priority**: punk, punk rock, hardcore punk / HC, Oi! and ska-punk are the central research focus. This priority does not restrict the historical network to punk-only acts.
- Use Czechoslovak underground / second culture, big beat, rock, new wave, alternative, hardcore, metal, jazz-rock and other documented genres to establish band origins, personnel histories, shared performances, collaborations, organizers, venues and festival connections. Include Oi! and HC scenes wherever the sources document them; do not treat genre boundaries as barriers to researching a real historical connection.
- A non-punk band or project is a valid catalogue node when it is identifiable in a relevant historical source or provides a documented bridge to the punk network. Preserve its historically documented genre and period-specific labels; never relabel it as punk merely because it shares a bill, person or venue with punk acts.
- Research each band's beginnings and development in its own historical context, even when that history starts in underground, big beat, rock or another genre before the band or its members connect with punk.
- Distinguish a real relationship from proximity: shared membership, collaboration, a confirmed shared line-up, a documented venue/festival circuit or an explicit contemporary scene connection can establish an edge. Similar style, geographic proximity or later association alone cannot.
- Build profiles and relationships from the earliest verifiable origins, not only from the period when a band intersects with punk. Record the evidence and its exact scope on each edge.

## Mandatory source strategy: fanzines, samizdat, state-security archives and international research

- Source research must not rely on one language, one national archive or retrospective web summaries. Triangulate each important identity, date, venue and relationship across independent source types whenever possible.
- **Contemporary scene sources:** punk, HC, Oi!, underground and alternative fanzines; samizdat periodicals and bulletins; concert flyers, posters, programs, letters, club chronicles, cassette inserts, record sleeves, recordings, photographs and contemporary press. Search full issues and OCR/text where available, not only catalogue descriptions.
- **State and police documentation:** StB and SNB records, including ABS archival files, indexes, registers, operational reports, situation summaries, records of surveillance, bans, raids, arrests, permits and court proceedings. Treat these as evidence of what the document records, not automatically as proof that an announced concert happened or that a named person collaborated with the regime.
- **Czech and Slovak institutional / research sources:** ABS, ÚSTR, eBadatelna, Scriptum, Libri prohibiti, Popmuseum, regional museums and archives, academic theses, oral-history collections and participant testimony. Follow archival signatures and references back to the original document whenever possible.
- **International research is mandatory where historically relevant:** search Russian, English (including sources from England and the wider UK), Polish, Slovak, Hungarian, German, Dutch and other languages. Include sources and archives from Poland, Slovakia, Hungary, Germany, England, the Netherlands, Russia and any further country connected through a band's members, tour, festival, label, publisher, fanzine exchange or scene network.
- Search foreign fanzines, samizdat and underground press, festival and venue archives, national/regional libraries, discographies, labels, contemporary newspapers, oral histories and band-member recollections. Foreign-language research is not limited to foreign bands: use it to independently verify Czechoslovak bands, cross-border concerts, festival bills, touring routes, aliases and scene contacts.
- Preserve the original language, spelling, title, issue number, publication date, page number and archival signature. Add a concise Czech explanation of what the source supports. Distinguish a primary document from a catalogue entry, later quotation, recollection or secondary summary.
- For every material relationship, cite the source directly in the relevant entity's own `sources` array and state exactly which fact or edge it supports. If a source supports multiple entities, cite it in each relevant entity record. Record unsuccessful searches and their scope where they prevent repeated work.
- No source type automatically overrides another. Resolve contradictions by comparing provenance, contemporaneity, directness and independent corroboration; preserve unresolved conflicts rather than silently choosing one version.

## Historical and international source coverage

- For every historical record dated on or before 31 December 1990, search both Czech/Slovak sources and relevant foreign-language sources. This is mandatory even when the event took place in Czechoslovakia or the band is Czech/Slovak.
- Search in languages relevant to the connected scene and geography, not only Czech/Slovak or English. Explicitly consider Russian, English (including UK), Polish, Slovak, Hungarian, German, Dutch and other languages relevant to a band's members, tours, festivals, labels, publishers or scene links. Include foreign archives, contemporary press, fanzines, venue/festival archives, discographies, posters, recordings and first-person recollections.
- Foreign-language sources are useful for confirming tours abroad, festival bills, visiting bands, venue identities and historical spellings, as well as independently corroborating domestic events.
- Keep the graph boundary: through 1999, a foreign band may enter through a documented historical event/festival/tour in an active research branch, without requiring a Czech/Slovak performer on that bill. Continue only along verified graph edges. Foreign venues are recorded when needed for those events; do not expand unrelated scenes.
- Record the searched languages, source URLs and useful negative findings in the relevant source record or branch checkpoint. A historical event is not considered fully researched until relevant foreign-language searches have been attempted or a clear reason why they are not applicable is recorded.
- Translate and normalize source information carefully; preserve original event, band and venue spellings in aliases/notes where useful. Do not treat machine translation or an unsourced repost as independent corroboration.
 
## Czechoslovak underground and the second culture

- Treat the Czechoslovak underground as a major historical research branch alongside punk and alternative music, not merely as a genre label.
- Through 31 December 1990, catalogue every identifiable band and musical project encountered in relevant sources regardless of genre or direct punk connection. Keep solo poets, organizers, artists and other non-band actors in event line-ups, descriptions and source notes rather than inventing band records for them.
- Research private and unofficial concerts, weddings and other cover occasions, rural houses/estates, pubs, studios, clubs, festivals of the second culture, organizers, samizdat and state repression. Preserve the distinction between announced, planned, cancelled, prohibited and actually performing acts.
- Initial chronological leads: roots and PPU (1968–1972); DG 307 and related groups (1973 onward); Rudolfov and Postupice (1974); Bojanovice (1976); Hrádeček (1977); Nová Víska (1979); then continue through the 1980s and cross-check with alternative music, Jazz Section and punk networks without conflating them.
- Prefer contemporary flyers, samizdat (including Vokno), recordings, participant testimony, archival police/state-security files and court records; use academic and institutional histories as finding aids. Record conflicting recollections and unresolved venue identities explicitly.
- Starting references: ČT Bigbít (https://www.ceskatelevize.cz/specialy/bigbit/), Institute of Contemporary History (https://usd.cas.cz/wp-content/uploads/CS_dejiny_web_komplet.pdf), ÚSTR (https://www.ustrcr.cz/), and the Plastic People historical archive (https://plastic-people.cz/historie-skupiny/1971-1975/). Overview pages do not replace event-level verification.

## Graph expansion

- Treat the catalogue as a graph: band ↔ event/festival ↔ venue, plus band ↔ band links supported by shared line-ups, membership histories, collaborations or documented scene relationships.
- For every newly discovered band, aim to collect up to 1,000 verified edges and relationships across the connected graph. This is a research target, not permission to invent links or repeat existing records.
- Expand breadth-first from the active checkpoint, following newly discovered bands to their independently documented concerts, festival appearances, line-ups and venues. Continue through connected bands where evidence supports the next edge.
- Do not stop at an arbitrary three-edge path. Keep a clear distinction between graph depth, the number of verified edges, and completed research tasks.
- Build a complete profile as soon as a new band identity is sufficiently established. If the available sources are sparse, create a clearly marked partial profile with unknown fields left null and continue research later.
- Every event should link to all confidently identified performers. Do not add an uncertain performer as confirmed; use an explicit uncertainty note or leave the relationship open.

## Evidence and uncertainty

- Prefer primary evidence: contemporary posters, fanzines, concert reports, archival recordings, band archives and first-person testimony. Use reliable institutional histories and academic research to corroborate.
- Cross-check dates, locations, band identities, spellings and line-up order. Distinguish the event date from the publication date and from a recording's release date.
- A recording titled after a place/year is not automatically proof of a concert date or a specific venue.
- If a source gives only a year or month, preserve that precision in the event date and filename. Never guess a day.
- If a source gives a city but not a venue, keep `venue_id` null. If the event is a private rural concert with concealed location, do not infer a village or hall.
- Record negative findings and unresolved conflicts in the active checkpoint, including the sources and search scope already checked. Do not repeat completed searches without a new lead.
- Distinguish separate bands with similar names; resolve OCR and transcription variants against contemporary sources and independent band histories before merging identities.

## Deduplication and data integrity

- Search existing profiles, events, venues and indexes before creating a record.
- One event may have several conflicting location descriptions; retain a single record until evidence demonstrates separate events.
- Use six-digit IDs allocated from `counters.json`. Never recycle an ID, even if a record is retired or a previous attempt was removed.
- Keep filenames and event titles independent of city metadata. City belongs in the event's `city` field.
- Keep every entity's citations and archival references directly in its own `sources` array. Maintain entity profiles, indexes and counters together. Write `status.json` last.
- Do not add a `members` property to band profiles; put historical membership and line-up changes in the description.
- All work is staging-only. Never import or sync research into production.

## Checkpoint discipline

Each branch checkpoint should state its root, verified records and relationships, sources, exact unresolved questions, negative findings, and the next concrete branch to investigate. Mark a branch complete only when its available connected sources have been checked and the remaining gaps are explicitly documented.

## Current date boundary and priority (user instruction, 2026-12-04)

- Research and create event records only for events dated on or before **31 December 2000**. Do not add concerts, festivals or tour stops after 2000, even when they appear in a band's current concert archive.
- Prioritize the earliest history chronologically: Czechoslovak underground and second culture, alternative music, the roots and first wave of punk, then continue forward through 2000.
- The 1,000-edge target is an upper research goal where useful and evidence supports it, not a mandatory quota. Follow as many verified links as materially improve the historical network; never pad the graph.


## Systematické archivní prověřování StB / ABS (uživatelský pokyn, 2026-12-05)

- Pro **každou československou kapelu a hudební projekt působící do 31. 12. 1990**, bez ohledu na žánr, proveď samostatnou archivní rešerši v evidencích a archivních pomůckách ABS. Neomezuj hledání na punk; zahrň později doplňované hardcore, rock, novou vlnu, underground, jazz-rock, alternativu, metal i další dobové proudy. Zahraniční kapely prověřuj tehdy, když jsou doloženě součástí československé koncertní, festivalové nebo personální vazby.
- Hledej nejen název kapely. Použij všechny doložené varianty názvu, zkratky, přepisy bez diakritiky, dobové přezdívky a názvy projektů; jména a příjmení členů, bývalých členů, pořadatelů, organizátorů, fotografů, vydavatelů a dalších aktérů; krycí názvy; názvy klubů, kulturních domů, hospod, sálů, festivalů, obcí a měst; názvy fanzinů, samizdatů, časopisů, vydavatelství a nahrávek. Osoby přidávej do dotazu jen tehdy, když je jejich spojení s danou scénou doloženo.
- Zkoumej osobní, objektové, agenturní, kontrarozvědné a operativní svazky, registrační a archivní protokoly, rejstříky, denní situační/operativní hlášení, svodky, zprávy o kulturních akcích, dokumentaci zásahů SNB, domovní prohlídky, zákazy, povolovací řízení, soudní spisy a fondy dalších bezpečnostních složek. Nezaměňuj druh evidence ani význam zkratek; vysvětli, zda jde o svazek osoby, objektu, akce nebo pouze o okrajovou zmínku.
- V eBadatelně hledej v metadatech, rejstřících a dostupném OCR/fulltextu. Používej varianty dotazu bez diakritiky, kořeny slov, zástupné znaky a časové filtry; zkontroluj i sousední inventární jednotky a vyšší úroveň fondu. Zohledni, že OCR může být chybné a digitalizované fondy nejsou úplné. Pokud nenajdeš výsledek, pokračuj přes oficiální jmenné evidence ABS, inventáře a tematický dotaz archivu; negativní výsledek online katalogu není důkazem neexistence spisu.
- Pro každý konkrétní nález zaznamenej přesnou signaturu, krycí jméno, typ svazku/dokumentu, evidenční číslo, datum a útvar, fond, inventární jednotku, číslo knihy/strany, archivní uložení a stav digitalizace – pouze pokud jsou údaje přímo doloženy. Rozlišuj: (1) přímý sken/archiválie, (2) katalogový záznam, (3) citaci archiválie v odborné práci, (4) pamětnické svědectví, (5) sekundární zmínku. Tyto úrovně nikdy neslévej.
- Archivní záznam o evidenci osoby **není důkazem spolupráce ani viny**. Samotné uvedení kapely nebo člověka ve svodce není důkazem, že se akce konala nebo že daná kapela vystoupila. Zaznamenávej kontext, roli osoby, časovou souvislost a případné soudní rozhodnutí o neoprávněné evidenci; formuluj neutrálně.
- Propojuj archivní zjištění s dobovými prameny: koncertními plakáty a programy, fanziny a časopisy, fotografiemi, nahrávkami, kronikami klubů, regionálním tiskem, vzpomínkami účastníků a akademickými pracemi. Z archivního dokumentu vytěž jména, aliasy, místa, data, názvy akcí, pořadatele, kapely a další kulturní publikace; následně tyto identifikátory ověř nezávislým pramenem.
- U každé prověřené kapely eviduj v jejím profilu, zejména v `sources` a `description.text`, dotazované varianty a osoby, použité databáze/fondy, nalezené signatury, relevantní výňatky, negativní výsledky a datum rešerše. U rozsáhlých společných nálezů (např. festival, klub nebo zásah) zapiš společný archivní dokument do zdrojů události/místa a propoj všechny bezpečně identifikované kapely a osoby. Nevytvářej duplicitní eventy ani profily.
- Výzkum rozvíjej po vrstvách: nejprve všechny existující historické kapely v katalogu, potom nově identifikované kapely z dobových archivních dokumentů a periodik. Záznamy HC, rocku a dalších žánrů nejsou mimo rozsah; jejich pozdější systematické doplňování je výslovně plánováno.
- Oficiální vstupy: eBadatelna ABS (fulltext inventářů, rejstříků a dostupného OCR): https://www.ebadatelna.cz/ ; oficiální archivní pomůcky a jmenné evidence: https://www.abscr.cz/archivni-pomucky/ a https://www.abscr.cz/jmenne-evidence/ ; při neúspěchu podat přesně strukturovaný tematický dotaz na info@abscr.cz. Eviduj, co bylo skutečně prohledáno a co je pouze doporučený další krok.


## Auditní stopa každého pracovního kroku

- Vedle checkpointu aktivní větve veď `research/artist-network/WORK-LOG.md` jako posuvný deník posledních pěti jednotlivých kroků. Aktualizuj jej průběžně po každém kroku, ne až na konci celé dávky.
- Záznam musí oddělit záměr, provedený úkon, konkrétní použité zdroje, zjištění, rozhodnutí, změněné soubory/ID a ověřovací výsledek. Uveď také neúspěšné hledání a co přesně nebylo potvrzeno.
- U každé události musí být samostatně dohledatelné: (1) hledání účinkujících, (2) ověření identity každé kapely, (3) ověření, zda skutečně vystoupila, nikoli jen byla ohlášena, (4) vytvoření/aktualizace profilů kapel, (5) vytvoření akce a vazeb, (6) následná kontrola indexů a ID. Nevynechávej kroky jen proto, že výsledek je negativní.
- Deník udržuj jako okno posledních pěti kroků; zásadní opravy, chybné postupy a trvalá metodická rozhodnutí přenes také do `research/artist-network/REPAIR-LOG.md` (tam se historie nemaže).
- Před pokračováním načti deník a navazuj přesně na poslední ověřený krok. Neopakuj hotové hledání bez důvodu, ale nikdy nepovažuj pouhý záměr nebo neověřenou stopu za hotový výsledek.


## Recoverable catalogue writes and ID integrity

- Každá operace měnící katalog je vícesouborová transakce: entita, příslušný index, čítač a případně status/checkpoint. Jednotlivé GitHub zápisy nejsou atomické jako celek; přerušení proto může zanechat částečný stav.
- Před prvním katalogovým zápisem založ transakci ve `research/artist-network/WRITE-STATE.json` se stavem `prepared`. Uveď transakční ID, čas, typ operace, typ entity, rezervovaná ID, přesné cílové cesty, indexy, očekávané vazby a kontrolní seznam kroků.
- Rezervuj ID v `counters.json` a nikdy jej při chybě ani přerušení nevracej k opětovnému použití. Zápis entity, indexu, čítače a statusu považuj za dokončený až po zpětném načtení a validaci všech dotčených souborů.
- Pořadí: (1) write-state prepared, (2) rezervace ID/čítač, (3) entity JSON, (4) indexy, (5) zpětné načtení a kontrola JSON/ID/cest/vazeb/zdrojů, (6) status a checkpoint, (7) write-state committed s ověřenými soubory a výsledkem validace.
- Při návratu vždy načti WRITE-STATE jako první. Pokud je stav `prepared` nebo `recovering`, nesmí začít žádný nový výzkumný zápis ani alokace ID. Nejprve dokonči nebo oprav přesně rozpracovanou transakci; neopakuj naslepo již provedené create operace.
- Pokud bylo ID rezervováno, ale entita nevznikla, ID zůstává rezervované. Transakci dokonči se stejným ID, nebo ID výslovně označ jako retired; nikdy nesnižuj čítač a nikdy ID znovu nepoužij.
- Pokud entita existuje, ale chybí index, čítač nebo vazba, oprav nejprve tyto části. Rozpor mezi journalem a repozitářem zaznamenej také do REPAIR-LOG.md.
- Stav `committed` je povolen až po čerstvém načtení všech změněných souborů a úspěšné kontrole: parsovatelný JSON, shoda ID v obsahu a názvu, unikátnost v rámci typu, právě jedna položka v indexu, existující a typově správné cíle vazeb a úplné zdroje.
- WORK-LOG eviduje posledních pět pracovních kroků; WRITE-STATE je živý recovery journal právě probíhající transakce; REPAIR-LOG uchovává trvalou historii chyb a oprav. Tyto tři evidence se navzájem nenahrazují.
