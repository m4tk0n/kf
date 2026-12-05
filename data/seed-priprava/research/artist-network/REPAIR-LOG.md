# Registr oprav a návratových bodů K&F

Poslední aktualizace: 2026-12-05

Tento soubor je trvalý pracovní registr integrity a pokračování výzkumu. Každý audit odděluje potvrzené chyby od pouhých podezření. Oprava je dokončená až po kontrole entity, source dossier, indexů a čítačů. Produkční data se nemění.

## Aktuální stav

### Opraveno a ověřeno

- Čítač eventů: `counters.json` měl hodnotu `event: 897`, přestože existují a jsou zaindexovány eventy 000898, 000899, 000900 a 000901. Ověřeno v souborech eventů a ročních indexech 1976 a 1967. Opraveno na **901**; další nové event ID může být nejdříve **000902**.
- 1976 Elektrobus: eventy 000895 (19. 3., Mochov), 000901 (3. 4., Music-f-Club), 000897 (9. 4., Mochov), 000898 (8. 5., R-klub) a 000899 (27. 5., Rokoska) jsou samostatné doložené akce. Jejich pořadí v indexu není číselné, ale ID jsou unikátní; pořadí v indexu samo o sobě není kolize.
- 1967: event 000900 je 1. československý beat festival, 20.–22. 12. 1967; index 1967 na něj odkazuje.
- 1978: eventy 000893 (Ebonitový samotář, Klub Eden, 15. 3.) a 000894 (Extempore, KaSS Dubí, 24. 3.) jsou odlišné a správně indexované.
- 1989: event 000896 zůstává Dinoovým narozeninám na parníku; nesmí být znovu použit.
- Typové ID: stejné číslo u band/venue/event není samo o sobě kolize. Například band 000901 a event 000901 jsou různé typy a mají oddělené čítače.
- Venue: poslední checkpoint uvádí venue 000209 VŠ klub 011 Strahov. Venue čítač 209 odpovídá tomuto záznamu.

### K opravě / k dalšímu auditu

- Provést úplný průchod všemi event soubory v Git tree a ověřit, že žádné dva různé event soubory nemají stejné event ID. Starší audit označil 000579, 000458–000459, 000452–000454 a 000548–000550; pozdější zápis tvrdí, že byly opraveny. Při tomto běhu byly ověřeny konkrétně jen skupiny 000893–000901, ne celý strom. Do úplného auditu je stav starších ID **předběžně uzavřený, nikoli nově znovu ověřený**.
- Po úplném průchodu ověřit, že každý event index odkazuje na existující soubor, každý event soubor je uveden právě v odpovídajícím indexu a source dossier ukazuje na správné entity.
- Zkontrolovat stejné typové kolize u band, venue a tour; křížové shody mezi různými typy nehlásit jako chybu.
- Zkontrolovat všechny source dossier po přečíslování historických eventů a venue; neodstraňovat důkazní soubory bez předchozího sloučení obsahu.

## Checkpoint výzkumu

- Poslední zaznamenaná větev: **Chromek 1986–1988 / V3S a Strahov**.
- Poslední doložený zápis: eventy 000881–000884, V3S 000917, venue 000209 a event 000897 (první koncert V3S ve VŠ klubu 011, první polovina 1984).
- Navázat na otevřené úkoly: samostatné line-upy a přesnější data Chromkových akcí v Dubčanech (1986), U Potoka (1987), Na Pile a U Kaple (1988–1989); ověřit fotografickou stopu parníku 1988 proti eventům 000881 (Děvín 1987), 000710 (punkový parník 1988) a 000896 (narozeniny 1989). Následně pokračovat v koncertní síti V3S/F.P.B. a hledat datované programy ze Strahova.
- Při každém návratu nejprve načíst tento registr, `status.json`, `counters.json` a aktivní checkpoint. Před novým ID zkontrolovat všechny existující entity a indexy.
- Produkční import: **zakázán / neproveden**.

## Protokol dalších oprav

Každá nová položka musí mít datum, dotčená ID a cesty, důvod, provedené změny, ověřovací kroky a přesný další bod pokračování.
