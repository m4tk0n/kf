"""Jednorázová živá kontrola Tellows pro GitHub Actions; nic neukládá."""
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "numbersp" / "lib"))
sys.path.insert(0, str(ROOT / "numbersp"))

from net import Http
from source.tellows import Source
from base import strip_html


def main():
    with (ROOT / "numbersp" / "config" / "sources.toml").open("rb") as stream:
        cfg = tomllib.load(stream)
    source_cfg = cfg["tellows"]
    http = Http(
        cfg["global"].get("user_agent", "NUMBERSP/1.0 (+local research)"),
        delay=3.0,
        jitter=1.0,
    )
    source = Source(source_cfg, http, None)
    numbers = source.seed_numbers()
    if not numbers:
        raise RuntimeError("Tellows listing nevrátil žádné odkazy na telefonní profily")

    detail = source._get_detail(numbers[0])
    if not detail:
        raise RuntimeError("První Tellows profil se nepodařilo načíst")
    plain = strip_html(detail)
    if "Hodnocení" not in plain or "Typy hovorů" not in plain:
        raise RuntimeError("Načtený profil nemá očekávanou strukturu hodnocení")

    record = source.parse_detail(detail, numbers[0])
    if record is None:
        print(
            "Tellows LIVE OK: výpis našel %d profilů, detail má správnou strukturu; "
            "první profil nemá použitelné hodnocení." % len(numbers),
            flush=True,
        )
    else:
        print(
            "Tellows LIVE OK: výpis našel %d profilů, detail a parser fungují; "
            "klasifikace=%s, datum_evidence=%s."
            % (len(numbers), record.verdict, record.reported_at),
            flush=True,
        )


if __name__ == "__main__":
    main()
