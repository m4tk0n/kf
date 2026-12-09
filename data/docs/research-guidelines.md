# K&F – pravidla historického výzkumu

Tento dokument stanovuje tematické zaměření projektu K&F, pravidla práce s historickými zdroji a zásady evidence akcí a jejich programu.

## Tematické zaměření

Hlavním předmětem výzkumu je historie punku a punkové scény v České republice a na Slovensku, zasazená do širšího mezinárodního kontextu.

Primárně se zaměřujeme na:

- vznik a počátky punku;
- punk a punkrock;
- ska-punk;
- další hudební a kulturní odnože punku;
- vznik, vývoj a historii kapel české a slovenské punkové scény.

Jiné žánry, například jazz nebo bigbít, zkoumáme pouze tehdy, pokud mají přímou nebo nepřímou souvislost s konkrétní kapelou, jejími členy, hudebním vývojem nebo vznikem punkové scény.

## Zdroje informací

Výzkum se neomezuje na české a slovenské zdroje. Používáme všechny dostupné jazyky a vyhledáváme relevantní materiály bez ohledu na zemi jejich původu.

Mezi využívané zdroje patří zejména:

- fanziny, samizdaty a další nezávislé dobové tiskoviny;
- archivní dokumenty a spisy StB;
- materiály Archivu bezpečnostních složek (ABS);
- knihy, odborné publikace, studie a kvalifikační práce;
- PDF dokumenty a digitalizované publikace;
- novinové, časopisecké a internetové články;
- koncertní plakáty, letáky, pozvánky, programy a fotografie;
- rozhovory, výpovědi a osobní svědectví hudebníků, pořadatelů, fanoušků a dalších pamětníků;
- další dostupné primární i sekundární zdroje.

## Ověřování a interpretace informací

- U důležitých tvrzení dohledáváme původní zdroj a zaznamenáváme jeho původ, datum a jazyk, pokud jsou tyto údaje dostupné.
- Rozlišujeme dobové dokumenty od pozdějších vzpomínek a interpretací.
- Pokud je to možné, porovnáváme informace z více nezávislých zdrojů.
- Rozpory mezi zdroji zaznamenáváme; nevybíráme svévolně jednu verzi.
- Doložené skutečnosti oddělujeme od domněnek, odhadů a pozdějších rekonstrukcí.
- Neznámé údaje nedoplňujeme odhadem tak, aby působily jako ověřená fakta.
- Zachováváme původní jazyk, názvy a podobu dobových materiálů, kde je to relevantní.

## Evidence akcí

Každá akce má evidováno:

- `datum_od` – datum začátku akce;
- `datum_do` – datum konce akce.

U jednodenní akce jsou `datum_od` a `datum_do` stejné. U vícedenní akce, například festivalu, se vyplní skutečné datum začátku i konce.

Pokud některá část data není známa, nezaměňujeme neznámou hodnotu za odhadované přesné datum.

## Evidence účinkujících a lineupu

Kapely a další účinkující zaznamenáváme vždy, když je doloženo, že se akce zúčastnili. Znalost pořadí vystoupení není podmínkou pro jejich zařazení do záznamu akce.

Platí tyto zásady:

- Pokud známe účinkující i jejich pořadí, uložíme lineup ve správném pořadí.
- Pokud známe účinkující, ale pořadí neznáme, zaznamenáme všechny doložené účinkující bez pořadí.
- Pokud známe pouze část lineupu, zaznamenáme doložené účinkující; chybějící údaje nedoplňujeme odhadem.
- Pokud pořadí není doloženo, nesmíme ho odvozovat ani vymýšlet.

## Časy vystoupení

Pokud jsou dostupné dostatečně přesné informace, můžeme u jednotlivých vystoupení zaznamenat:

- čas začátku vystoupení;
- čas konce vystoupení;
- případně délku vystoupení.

Znalost časů není podmínkou pro evidenci kapely ani akce. Pokud časy nejsou známy, záznam účinkujícího se přesto vytvoří. Přibližné nebo rekonstruované časy musí být jasně odlišeny od doložených časů.

## Základní zásada úplnosti

Cílem je zachytit co nejúplnější doložitelnou historii české a slovenské punkové scény v mezinárodním kontextu. Chybějící informace nesmějí být důvodem k vynechání již známých a doložených údajů.

## Úplnost kapel podle doložených koncertů

- Pro historické období do 31. 12. 1993 zakládáme samostatný profil každé kapely, u níž je doloženo alespoň jedno skutečné koncertní vystoupení, a to bez ohledu na to, zda šlo přímo o punk, příbuzný žánr nebo jiný hudební styl v rámci zkoumané koncertní scény.
- Rozhodujícím kritériem je doložené vystoupení, nikoli žánrová nálepka. Žánr se v profilu uvede podle zdrojů; pokud není znám, zůstane prázdný/neověřený. Kapelu nevynecháváme jen proto, že není punková.
- Každý doložený účinkující z koncertu do roku 1993 musí mít vlastní profil `band` a být propojen přes `band_ids` v záznamu akce. Pokud už profil existuje, použije se jeho ID a nevytváří se duplicita.
- Pokud zdroj uvádí název kapely, ale není jasné, zda jde o kapelu, sólového interpreta, nebo chybný přepis, nejprve se identita prověří. Nejasný případ se eviduje jako neověřená stopa, nikoli jako potvrzená kapela.
- Pravidlo platí i zpětně: při revizi starších akcí se doplní všechny doložené kapely, které dosud nemají profil, a opraví se jejich vazby v event JSON a příslušných indexech.
