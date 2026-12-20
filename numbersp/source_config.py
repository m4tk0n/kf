"""Single shared source registry and phone-number normalization for NUMBERSP.

Per-source configuration contains only real site differences. HTTP policy and
runtime defaults live in the shared scraper modules.
"""
import re

try:
    import phonenumbers
except ImportError:
    phonenumbers = None

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
)

# Jednotne HTTP hlavicky pro vsechny zdroje a oba scrapery.
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "cs-CZ,cs;q=0.9,en;q=0.7",
    "Upgrade-Insecure-Requests": "1",
    "Cache-Control": "no-cache",
}

SITES = {
    "vyhledatcislo": {
        "base": "https://www.vyhledatcislo.cz",
        "seeds": ["/"],
        "num_re": r"^/cislo/(\+?\d{6,})$",
    },
    "kdovolal": {
        "base": "https://kdo-volal.eu",
        # Sitemap tohoto webu vyjmenovává miliony čísel (22,9 mil. URL ve frontě
        # za 2 hodiny). Fronta se plní jen z odkazů na stránkách a z "nejnovějších".
        "sitemap": False,
        "seeds": [
            "/",
            "/numbers/last",
            "/numbers/",
            "/numbers/comments",
        ],
        "num_re": r"^/numbers/detail/(\+?\d{6,})$",
        "latest": ["/numbers/last", "/numbers/comments"],
    },
    "cisloinfo": {
        "base": "https://cislo.info",
        "seeds": ["/"],
        "num_re": r"^/(\d{9})/?$",
    },
    "kdovolal_hledam": {
        "base": "https://kdovolal.hledam.info",
        "seeds": ["/"],
        "num_re": r"^/(\d{9})(?:-[\w-]+)?/?$",
        "list_re": r"^/(?:category|kategorie)/[^/]+(?:/page/\d+)?/?$",
        "latest": ["/", "/comments/feed/"],
    },
    "kdomivolal": {
        "base": "https://www.kdomivolal.eu",
        "seeds": ["/"],
        "num_re": r"^/(\d{6,16})$",
        "latest": ["/", "/rss"],
    },
    "muzutozvednout": {
        "base": "https://www.muzutozvednout.cz",
        "seeds": ["/"],
        "num_re": r"^/telefonni-cislo/(\d{6,})/?$",
        "lookup": "https://www.muzutozvednout.cz/telefonni-cislo/{national}",
        "lookup_country": "CZ",
    },
    "najdicislo": {
        "base": "https://najdicislo.cz",
        "seeds": ["/", "/nejnebezpecnejsi-telefonni-cisla/"],
        "num_re": r"^/telefon/(\+?\d{6,16})/?$",
        # WordPress REST API: seznam všech detailů (typ příspěvku "telefon").
        "wp_api": "/wp-json/wp/v2/telefon",
        "latest": ["/wp-json/wp/v2/telefon?per_page=60&orderby=modified&order=desc&_fields=link"],
    },
    "tellows": {
        "base": "https://www.tellows.cz",
        "seeds": [],
        "num_re": r"^/num/(\+?\d{6,16})/?$",
        "lookup": "https://www.tellows.cz/num/{national}",
        "lookup_country": "CZ",
        "lookup_only": True,
        "latest": ["/"],
    },
}

# Candidate sources are deliberately excluded from unattended defaults until
# robots.txt, terms, and a small live test have been verified. Tellows is
# lookup-only and can be run explicitly with --sites tellows.
DEFAULT_SITES = (
    "vyhledatcislo", "kdovolal", "cisloinfo",
    "kdovolal_hledam", "muzutozvednout",
)

PREFIX_COUNTRY = {
    "420": "CZ", "421": "SK", "48": "PL",
    "49": "DE", "43": "AT", "44": "GB",
    "39": "IT", "33": "FR", "34": "ES",
    "36": "HU", "380": "UA", "389": "MK",
    "30": "GR", "1": "US", "7": "RU",
    "31": "NL", "32": "BE", "41": "CH",
    "40": "RO", "359": "BG",
}


def normalize(raw):
    """Normalize a phone number to E.164 and reject impossible numbers.

    In particular, Czech numbers must have country code 420 followed by
    exactly nine national digits. A malformed source URL such as
    +420420734267331 must never enter the database as a phone number.
    """
    raw = str(raw or "").strip()
    plus = raw.startswith("+")
    digits = re.sub(r"\D", "", raw)

    if digits.startswith("00"):
        digits = digits[2:]
    elif not plus and len(digits) == 9:
        digits = "420" + digits

    # E.164 allows at most 15 digits. Czech and Slovak national
    # numbers are exactly nine digits after their country calling code.
    # Enforce this independently of libphonenumber's possible-number result.
    if not 6 <= len(digits) <= 15:
        return None, None
    if digits.startswith(("420", "421")) and len(digits) != 12:
        return None, None

    number = "+" + digits
    country = None

    if phonenumbers:
        try:
            parsed = phonenumbers.parse(number, None)
            if not phonenumbers.is_possible_number(parsed):
                return None, None
            country = phonenumbers.region_code_for_number(parsed)
        except (phonenumbers.NumberParseException, ValueError):
            return None, None
    else:
        # Fallback for environments where the optional library is absent.
        # Czech and Slovak national numbers have nine digits.
        if digits.startswith(("420", "421")) and len(digits) != 12:
            return None, None

    if not country:
        for n in (3, 2, 1):
            if digits[:n] in PREFIX_COUNTRY:
                country = PREFIX_COUNTRY[digits[:n]]
                break

    return number, country

# Shared runtime policy: these values are identical for every source.
DEFAULT_DELAY = 3.0
ROBOTS_TIMEOUT = 25
HTTP_TIMEOUT = 25
RETRYABLE_HTTP_STATUSES = frozenset({408, 425, 429, 431, 500, 502, 503, 504, 522, 524})
