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
