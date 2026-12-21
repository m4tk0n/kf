"""Normalizace telefonních čísel na E.164 (+420/+421 ...)."""
import re

PHONE_RE = re.compile(
    r"(?<![\w+])(?:(?:\+|00)\s?(?P<cc>420|421)[\s.\-]?)?"
    r"(?P<a>[2-9]\d{2})[\s.\-]?(?P<b>\d{3})[\s.\-]?(?P<c>\d{3})(?!\d)"
)


def normalize(raw, default_cc="420"):
    """Vrátí '+420123456789' nebo None, pokud to není použitelné číslo."""
    if not raw:
        return None
    s = re.sub(r"[^\d+]", "", str(raw))
    if s.startswith("00"):
        s = "+" + s[2:]
    if not s.startswith("+"):
        if len(s) == 9 and s[0] in "23456789":
            s = "+" + default_cc + s
        elif len(s) == 12 and s[:3] in ("420", "421"):
            s = "+" + s
        else:
            return None
    digits = s[1:]
    if not digits.isdigit():
        return None
    if digits.startswith(("420", "421")):
        if len(digits) != 12 or digits[3] not in "23456789":
            return None
    elif not (8 <= len(digits) <= 15):
        return None
    return s


def format_number(raw):
    """Vrátí E.164 číslo v čitelném formátu, např. +420 777 123 456."""
    e164 = normalize(raw)
    if not e164:
        return None
    digits = e164[1:]
    if len(digits) == 12 and digits.startswith(("420", "421")):
        return "+%s %s %s %s" % (
            digits[:3], digits[3:6], digits[6:9], digits[9:12]
        )
    return e164


def find_numbers(text):
    """Najde čísla v textu: [(e164, start, end), ...]."""
    out = []
    for m in PHONE_RE.finditer(text or ""):
        cc = m.group("cc") or "420"
        e = "+" + cc + m.group("a") + m.group("b") + m.group("c")
        out.append((e, m.start(), m.end()))
    return out
