"""Shared presentation contract for all NUMBERSP source parsers.

The parser's normalized category is an evidence classification. Presentation
is deliberately separate: an unclassified number can still have useful source
information, and must not be rendered as an empty/unknown result.
"""
CATEGORIES = {"scam", "spam", "safe", "neutral", "unknown"}
CATEGORY_LABELS = {
    "scam": "Podvodné číslo",
    "spam": "Obtěžující číslo",
    "safe": "Bezpečné číslo",
    "neutral": "Neutrální číslo",
}
NON_INFORMATIVE_LABELS = {
    "unknown", "neznámé", "neznámý", "neznámá", "nehodnoceno",
    "zatím bez hodnocení", "bez hodnocení", "neuvedeno",
}


def _has_value(value):
    if value is None or value == "":
        return False
    if isinstance(value, bool):
        return value
    if isinstance(value, (dict, list, tuple, set)):
        items = value.values() if isinstance(value, dict) else value
        return any(_has_value(item) for item in items)
    return True


def _clean_label(value):
    label = " ".join(str(value or "").split())
    if label.casefold() in NON_INFORMATIVE_LABELS:
        return ""
    return label


def build_presentation(category="unknown", company=None, source_label=None,
                       category_source=None, source_data=None):
    """Build the same app-facing contract for every source/parser.

    status is classified/evidence/uncertain. The normalized category remains
    conservative; source evidence is never discarded.
    """
    category = category if category in CATEGORIES else "unknown"
    company = " ".join(str(company or "").split())
    label = _clean_label(source_label)
    source_data = source_data if isinstance(source_data, dict) else {}

    has_evidence = bool(company or label or _has_value(source_data))
    if category != "unknown":
        status = "classified"
        display_label = CATEGORY_LABELS[category]
    elif has_evidence:
        status = "evidence"
        display_label = label or ("Identifikovaný volající" if company else "Informace ze zdroje")
    else:
        status = "uncertain"
        display_label = "Nelze spolehlivě určit"

    return {
        "status": status,
        "label": display_label,
        "has_information": has_evidence,
        "category": category,
        "company": company or None,
        "source_label": label or None,
        "category_source": str(category_source or ""),
        "source_data": source_data,
    }
