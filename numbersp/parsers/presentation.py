"""One shared evidence/presentation contract for every NUMBERSP source.

Only explicit scam/spam/safe verdicts are classified. Neutral and unknown
source verdicts are presented uniformly as "Nelze určit"; raw source details
remain stored separately for audit.
"""
CATEGORIES = {"scam", "spam", "safe", "neutral", "unknown"}
DISPLAY_CATEGORIES = {"scam", "spam", "safe", "unknown"}


def normalize_category(category):
    """Neutral is not a reliable risk verdict; preserve its raw value separately."""
    value = str(category or "unknown").strip().casefold()
    if value == "neutral" or value not in DISPLAY_CATEGORIES:
        return "unknown"
    return value
CATEGORY_LABELS = {
    "scam": "Podvodné číslo",
    "spam": "Obtěžující číslo",
    "safe": "Bezpečné číslo",
}
UNKNOWN_STREAK_LIMIT = 20
NON_INFORMATIVE_LABELS = {
    "unknown", "neznámé", "neznámý", "neznámá", "nehodnoceno",
    "zatím bez hodnocení", "bez hodnocení", "neuvedeno", "none", "null",
}
NON_EVIDENCE_KEYS = {
    "tellows_no_reviews",
}


def _clean_label(value):
    label = " ".join(str(value or "").split())
    if label.casefold() in NON_INFORMATIVE_LABELS:
        return ""
    return label


def _has_value(value):
    if value is None:
        return False
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return bool(_clean_label(value))
    if isinstance(value, (dict, list, tuple, set)):
        items = value.values() if isinstance(value, dict) else value
        return any(_has_value(item) for item in items)
    return True


def _has_source_evidence(source_data):
    """Ignore parser bookkeeping; count only actual source-provided information."""
    if not isinstance(source_data, dict):
        return False
    for key, value in source_data.items():
        normalized_key = str(key).casefold()
        if (normalized_key in NON_EVIDENCE_KEYS
                or normalized_key.endswith("_status")
                or normalized_key.endswith("_error")
                or normalized_key.endswith("_skipped")):
            continue
        if _has_value(value):
            return True
    return False


def build_presentation(category="unknown", company=None, source_label=None,
                       category_source=None, source_data=None):
    """Return the canonical status and label without inventing a risk category."""
    category = normalize_category(category)
    company = _clean_label(company)
    label = _clean_label(source_label)
    source_data = source_data if isinstance(source_data, dict) else {}

    has_evidence = bool(company or label or _has_source_evidence(source_data))
    if category != "unknown":
        status = "classified"
        display_label = CATEGORY_LABELS[category]
    elif has_evidence:
        status = "evidence"
        display_label = "Nelze určit"
    else:
        status = "uncertain"
        display_label = "Nelze určit"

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


def update_unknown_streak(current, presentation):
    """Advance only for records without a verdict or supporting information."""
    status = presentation.get("status") if isinstance(presentation, dict) else "uncertain"
    return current + 1 if status == "uncertain" else 0
