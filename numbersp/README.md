# numbersp – sběr spam/scam čísel (Termux)

Kód leží v ~/storage/shared/numbersp, DB v ~/numbersp/data/numbers.db (mimo shared).

## Instalace
    pkg install python tmux unzip
    mkdir -p ~/storage/shared/numbersp
    unzip -o ~/storage/downloads/numbersp.zip -d ~/storage/shared/numbersp
    cd ~/storage/shared/numbersp
    python run.py --init

## Kontrola zdroje (nic nezapíše do DB)
    python run.py kdovolal --dump
Uloží HTML do ~/numbersp/logs/dump_kdovolal_1.html a vypíše, co parser našel.
Pokud je výpis špatný, přepiš parse_page() v source/kdovolal.py (nebo vlož parser z repa).

## Běh
    python run.py kdovolal            # jeden průchod
    python run.py kdovolal --loop     # opakuje podle interval_hours
    bash start_all.sh                 # každý zapnutý zdroj ve vlastní tmux session
    bash stop_all.sh
    python run.py --stats             # přehled
    python run.py --recompute         # přepočet vah (útlum stářím), stačí 1x denně

## Pravidla
- číslo se založí jen s verdiktem spam/scam/ano; "ok" a "unclear" se ke známým číslům jen přidají jako protihlas
- verdikt = součet vah zdrojů, váha klesá na polovinu po half_life dnech
- zdroje s weight >= official_weight (policie/banky) zamknou číslo na lock_days: slabší zdroje pak nic nepřidávají
- záznamy z úředních zdrojů mají needs_review=1, dokud je nepotvrdí komunitní zdroj
- whitelist.txt: čísla, která se nikdy nezapíšou
- rss_police / rss_banky: doplň URL feedů v sources.toml a nastav enabled = true
