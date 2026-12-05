# Czech band profiles

Czech band profiles are stored in initial-letter subdirectories (`a/`, `b/`, `c/`, …). Each profile receives its ID only through the write-ahead transaction procedure in `research/artist-network/WRITE-STATE.json`.

The first rebuilt catalogue profile is HNF (`000001`) in `h/000001_hnf.json`, indexed in `index/indexb_cz_h.json`. Further initial-letter directories and matching indexes are created together with their first verified profiles.
