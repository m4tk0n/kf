"""Site-specific parsers for phone-number sources."""
from . import kdomivolal, vyhledatcislo, kdovolal, cisloinfo, kdovolal_hledam, muzutozvednout, najdicislo, tellows

PARSERS = {
    "kdomivolal": kdomivolal,
    "vyhledatcislo": vyhledatcislo,
    "kdovolal": kdovolal,
    "cisloinfo": cisloinfo,
    "kdovolal_hledam": kdovolal_hledam,
    "muzutozvednout": muzutozvednout,
    "najdicislo": najdicislo,
    "tellows": tellows,
}

def get(name):
    try:
        return PARSERS[name]
    except KeyError:
        raise ValueError(f"Chybí parser pro zdroj: {name}") from None
