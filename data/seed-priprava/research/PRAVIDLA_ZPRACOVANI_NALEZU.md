# Pravidla okamžitého zpracování nálezů – projekt K&F

Tento dokument stanovuje závazný pracovní postup pro veškerý historický výzkum a doplňování katalogu K&F.

## Základní pravidlo

**Každý nový nález se musí bez odkladu ověřit, zdokumentovat a zpracovat v odpovídajících katalogových souborech.** Nálezy se nesmějí hromadit pouze v poznámkách s tím, že se do katalogu zapíší někdy později.

## Postup pro každý nález

1. **Identifikovat nález** – určit, zda jde o koncert/událost, kapelu či interpreta, venue, turné, osobu, nebo jiný údaj.
2. **Ověřit důkazy** – dohledat dostupné zdroje, rozlišit primární a sekundární svědectví, zaznamenat rozpory a míru jistoty. Neověřený údaj nesmí být prezentován jako potvrzený fakt.
3. **Zkontrolovat existující katalog** – vyhledat odpovídající záznamy a vazby, aby nevznikaly duplicity.
4. **Rozhodnout a ihned zapsat:**
   - **Nový doložený záznam:** vytvořit příslušný JSON soubor.
   - **Existující neúplný nebo chybný záznam:** aktualizovat správný JSON soubor.
   - **Již ověřený a správně uložený záznam:** přeskočit zápis; nevytvářet duplicitu. Pokud je to užitečné, zaznamenat výsledek kontroly do výzkumného protokolu.
   - **Nejistá nebo rozporná stopa:** zapsat ji do výzkumné dokumentace jako neověřenou/rozpornou stopu; nevytvářet z ní potvrzený katalogový fakt.
5. **Provázat entity** – správně propojit eventy s kapelami a venue, turné s eventy a další entity podle datového modelu K&F. Používat existující ID, pokud entita již existuje.
6. **Ověřit zápis** – zkontrolovat syntaxi JSON, povinná pole, konzistenci ID a referencí, umístění souboru podle katalogové struktury a výsledek zápisu na GitHubu.
7. **Zaznamenat zdroje** – u každého nového nebo opraveného údaje uchovat zdrojové odkazy a poznámky potřebné k pozdějšímu auditu.

## Co se zapisuje kam

- **Katalogové JSON soubory** jsou primárním místem pro ověřené entity a data: eventy, kapely, venue, turné a jejich vazby.
- **Výzkumné Markdown dokumenty** slouží jako doplňkový protokol: metodika, zdroje, neověřené stopy, rozpory, vysvětlení rozhodnutí a průběh auditu.
- Výzkumné README ani jiný Markdown dokument **nenahrazuje zápis do katalogového JSON**.

## Zákaz falešného potvrzení

Za uložený údaj lze označit pouze takový, jehož správný soubor byl skutečně vytvořen nebo aktualizován a jehož uložení bylo potvrzeno. Samotné nalezení informace, její uvedení v chatu nebo zápis do výzkumného Markdownu neznamená, že je zanesena do katalogu.

Pokud zápis nelze dokončit (například chybí dostatečné důkazy, neznáme správné ID nebo selže GitHub operace), musí být tato skutečnost výslovně uvedena. Nesmí se tvrdit, že katalog byl aktualizován.

## Kontrola již zpracovaných údajů

Při každém dalším výzkumném běhu se nové nálezy porovnávají s existujícími JSON soubory. Již správně ověřené a uložené údaje se znovu nezakládají. Při zjištění neúplnosti, chyby nebo nového důkazu se aktualizuje příslušný existující záznam a změna se zdokumentuje.

---

Tato pravidla platí pro každý výzkumný běh projektu K&F a mají přednost před postupem, při kterém by se nové informace pouze shromažďovaly do souhrnných poznámek.

## Povinná úplná kontrola každé nalezené události

**Událost se nepovažuje za zpracovanou, dokud nejsou prověřeni všichni její doložení účinkující.** Nestačí doplnit pouze kapelu, přes jejíž archiv jsme na koncert narazili.

Při každé nalezené události se povinně provede tento postup:

1. **Rekonstruovat celý program:** projít všechny dostupné zdroje k události – plakát, pozvánku, program festivalu, archiv každé zúčastněné kapely, klubový archiv, reportáž, fotografie a další dobové doklady. Zaznamenat všechny uvedené účinkující, nejen hlavního pořadatele nebo kapelu, jejíž profil právě zkoumáme.
2. **Rozdělit účinkující:** odlišit kapely, sólové interprety, DJs, pořadatele a další typy účastníků. Nejasný OCR přepis nebo neúplný název nesmí být automaticky považován za identitu kapely.
3. **Prověřit každou kapelu jednotlivě:** hledat přesný název i varianty zápisu, ověřit zemi a město původu, historii a další identifikační znaky. V katalogu vyhledat existující profil a zabránit duplicitě.
4. **Založit nebo opravit profil:** každá dostatečně identifikovaná kapela musí dostat vlastní profil band, pokud jej dosud nemá. Profil doplnit o doložené údaje a zdroje. U historických akcí do 31. 12. 1993 je vytvoření profilu každé doložené kapely povinné bez ohledu na žánr.
5. **Doplnit kompletní vazby události:** do band_ids vložit všechny účinkující s ověřenou identitou a katalogovým ID. Neomezovat se na jednu či dvě kapely. Pokud účinkující nelze bezpečně identifikovat, ponechat jej jako výslovně neověřenou stopu v poznámce a výzkumném protokolu; nevymýšlet ID.
6. **Prověřit další entity:** identifikovat místo konání a případné turné. Existující venue a tour propojit existujícími ID; nově doložené entity založit, pokud splňují podmínky katalogu.
7. **Aktualizovat všechny související záznamy:** event JSON, profily všech identifikovaných kapel, profil venue, profil turné, měsíční a další příslušné indexy a výzkumný protokol. Zdroje a jejich důkazní význam uvést u dotčených údajů.
8. **Provést kontrolu úplnosti před uzavřením:** porovnat seznam účinkujících v každém zdroji s band_ids, ověřit, že každé ID existuje a odpovídá správné kapele, že nechybí žádný doložený účinkující a že nevznikly duplicity. Rozdíly mezi různými verzemi programu zaznamenat.
9. **Připravit ke schválení:** událost označit ve výzkumném protokolu jako kompletně prověřenou až po dokončení kontroly všech účinkujících a návazných zápisů. Pokud některá identita zůstává nejasná, přesně uvést co chybí a proč; ostatní ověřené části se přesto bez odkladu zapíší.

**Výstupní kontrolní pravidlo:** ke každé události musí být možné doložit (a) úplný seznam účinkujících nalezený ve zdrojích, (b) výsledek identifikace každého jména, (c) existující nebo nově vytvořené ID každé potvrzené kapely a (d) vysvětlení každé nepropojené položky. Událost s neprověřenými jmény se nesmí vydávat za kompletně zpracovanou.
