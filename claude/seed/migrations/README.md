# Seed databázové migrace

Do této složky přidávej nové verzované SQL soubory ve formátu `NNN_popis.sql`.

- Číslování určuje pořadí aplikace.
- Již nasazené soubory nikdy neupravuj ani nepřejmenovávej.
- Instalátor je aplikuje pouze jednou a eviduje jejich SHA-256 kontrolní součet.
- Při selhání může být část DDL již provedena; migrace proto musí být bezpečně opakovatelná nebo musí mít opravný postup.
- SQL soubory jsou blokovány pro přímý HTTP přístup. Čte je pouze PHP instalátor.

Příklad: `001_add_band_country.sql`.
