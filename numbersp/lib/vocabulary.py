"""Jediný centrální slovník a klasifikační pravidla NUMBERSP.

Parsery smějí předat pouze původní označení nebo text získaný ze zdroje.
Převod na interní verdikty, aliasy a priorita se definují výhradně zde.
"""
import re
import unicodedata

VALID_VERDICTS = frozenset({
    "scam", "spam", "safe", "telemarketing", "debt_collection",
    "survey", "robocall", "unknown",
})

# Uživatelské názvy výsledných verdiktů; interní kódy zůstávají beze změny.
VERDICT_DISPLAY_NAMES = {
    "scam": "Podvod",
    "spam": "Spam",
    "safe": "Bezpečné",
    "telemarketing": "Telemarketing",
    "debt_collection": "Vymáhání dluhů",
    "survey": "Průzkum",
    "robocall": "Automatizovaný hovor",
    "unknown": "Nelze určit",
}


def verdict_display_name(verdict):
    """Vrátí český zobrazovaný název interního verdiktu."""
    code = normalize_verdict(verdict)
    return VERDICT_DISPLAY_NAMES[code]
ALIASES = {"ano": "spam", "ok": "safe", "unclear": "unknown"}
SPOOFING_STATUSES = frozenset({"suspected", "confirmed"})
BANK_ALIASES = {
    "csas": "banka_csas", "csob": "banka_csob", "kb": "banka_kb",
    "airbank": "banka_airbank", "moneta": "banka_moneta", "fio": "banka_fio",
    "rb": "banka_rb", "mbank": "banka_mbank", "unicredit": "banka_unicredit",
}

VERDICT_PRIORITY = {
    # Pořadí zachovává historická ID z původního schema.sql.
    "scam": 8,
    "spam": 7,
    "safe": 2,
    "telemarketing": 5,
    "debt_collection": 4,
    "survey": 3,
    "robocall": 6,
    "unknown": 1,
}

# Slovníky názvosloví jednotlivých webů jsou zde, nikoli v jejich parserech.
# Klíčem je normalizovaný popisek zdroje; hodnotou je interní verdikt.
SOURCE_RATING_RE = {"kdovolal": r"nebezpečné|obtěžující|neutrální|bezpečné|užitečné"}

SOURCE_LABEL_DISPLAY = {
    "telefonnidatabaze": {
        "nebezpečné": "Nebezpečné",
        "obtěžující": "Obtěžující",
        "neutrální": "Neutrální",
        "bezpečné": "Bezpečné",
    },
    "tellows": {
        "sms spam": "SMS spam",
    },
    "vyhledatcislo": {
        "nebezpečné": "Nebezpečné",
        "obtěžující": "Obtěžující",
        "neutrální": "Neutrální",
        "bezpečné": "Bezpečné",
        "užitečné": "Užitečné",
    },
}

SOURCE_LABELS = {
    "telefonnidatabaze": {
        "nebezpečné": "scam",
        "obtěžující": "spam",
        "neutrální": "unknown",
        "bezpečné": "safe",
    },
    "tellows": {
        "finanční past": "scam",
        "soutěž": "scam",
        "nákladová past": "scam",
        "podvod": "scam",
        "sms spam": "spam",
        "agresivní reklama": "telemarketing",
        "telefonní teror": "spam",
        "ping call": "spam",
        "firma vymáhající dluhy": "debt_collection",
        "výzkum veřejného mínění": "survey",
        "horká linka prodejce": "telemarketing",
        "automatizovaný hovor": "robocall",
        "bezpečné číslo": "safe",
        "legitimní číslo": "safe",
    },
    "github_lists": {
        "scam": "scam", "fraud": "scam", "malicious": "scam", "podvod": "scam",
        "spam": "spam", "telemarketing": "spam",
        "safe": "safe", "trusted": "safe", "legitimate": "safe",
    },
    "muzutozvednout": {
        "podvodný hovor": "scam",
        "obtěžující hovor": "spam",
        "nevyžádaný hovor": "spam",
        "tichý hovor / prozvánění": "spam",
        "žertovný hovor": "spam",
        "telemarketing": "telemarketing",
        "call centrum": "telemarketing",
        "dluhová služba": "debt_collection",
        "průzkum": "survey",
        "automat": "robocall",
    },
    "kdovolal": {
        "nebezpečné": "scam",
        "obtěžující": "spam",
        "neutrální": "unknown",
        "bezpečné": "safe",
        "užitečné": "safe",
    },
    "vyhledatcislo": {
        "nebezpečné": "scam",
        "obtěžující": "spam",
        "neutrální": "unknown",
        "bezpečné": "safe",
        "užitečné": "safe",
    },
}

# Výrazy pro volnější kategorie kdovolal.cz. I tyto výjimky jsou centrální.
SOURCE_LABEL_PATTERNS = {
    "kdovolal": (
        (r"hlásí se jako|podvod|phishing", "scam"),
        (r"vymáhání dluh|inkas", "debt_collection"),
        (r"průzkum|výzkum|anket", "survey"),
        (r"automatiz|robocall", "robocall"),
        (r"marketing|reklam|prodejní", "telemarketing"),
        (r"urážliv|spam", "spam"),
        (r"bezpečné číslo", "safe"),
    ),
}

# Centrální textová klasifikace používaná všemi zdroji.
TEXT_PATTERNS = (
    (r"podvod|scam|phishing|vishing|smishing|vylák|spoof|falešn|finanční past|nákladová past", "scam"),
    (r"vymáhání dluh|inkasní agent|dluhov", "debt_collection"),
    (r"průzkum|výzkum veřejného mínění|anket", "survey"),
    (r"automatizovan|robocall|hlasový automat|automatický hovor", "robocall"),
    (r"telemarket|agresivní reklama|reklam|nevyžádan|obchodn|nabídk|prodej|energi|pojišť|prodejní link", "telemarketing"),
    (r"spam|telefonní teror|obtěžuj|vyrušov|ping call", "spam"),
    (r"v pořádku|neškodn|legit|důvěryhodn|kamarád|rodina|bezpečn", "safe"),
)
SCAM_RE = re.compile(TEXT_PATTERNS[0][0], re.I)
DEBT_RE = re.compile(TEXT_PATTERNS[1][0], re.I)
SURVEY_RE = re.compile(TEXT_PATTERNS[2][0], re.I)
ROBOCALL_RE = re.compile(TEXT_PATTERNS[3][0], re.I)
TELEMARKETING_RE = re.compile(TEXT_PATTERNS[4][0], re.I)
SPAM_RE = re.compile(TEXT_PATTERNS[5][0], re.I)
OK_RE = re.compile(TEXT_PATTERNS[6][0], re.I)

_COMPILED_TEXT = tuple((re.compile(pattern, re.I), verdict) for pattern, verdict in TEXT_PATTERNS)


# Sdílené názvy měsíců a typy ověřených institucionálních kontaktů.
CZECH_MONTHS = {
    name: index
    for index, name in enumerate((
        "", "ledna", "února", "března", "dubna", "května", "června",
        "července", "srpna", "září", "října", "listopadu", "prosince",
    ))
    if name
}
CONTACT_TYPE_PATTERNS = (
    (r"partner|extern[ií]|smluvn|call.?cent", "official_partner"),
    (r"blok|ztrát|odcizen|bezpečnostn[ií].{0,30}link|security", "official_security"),
    (r"odchoz[ií]|voláme|zavoláme|budeme.{0,20}volat|kontaktovat vás", "official_outbound"),
    (r"klientsk|zákaznick|zakaznick|infolink|kontaktujte|zavolejte|ústředn|ústredn", "official_inbound"),
)
_COMPILED_CONTACT_TYPES = tuple(
    (re.compile(pattern, re.I), label) for pattern, label in CONTACT_TYPE_PATTERNS
)


def classify_contact_type(context):
    """Jednotné vyhodnocení typu oficiálního institucionálního kontaktu."""
    for pattern, label in _COMPILED_CONTACT_TYPES:
        if pattern.search(str(context or "")):
            return label
    return "unverified"


def _key(value):
    value = unicodedata.normalize("NFKC", str(value or "")).casefold()
    return re.sub(r"\s+", " ", value).strip(" .,:;|")


def normalize_verdict(value):
    key = _key(value)
    key = ALIASES.get(key, key)
    return key if key in VALID_VERDICTS else "unknown"


def classify_source_label(source, label, score=None, context=None, cfg=None):
    """Převede původní štítek zdroje na společný verdikt."""
    cfg = cfg or {}
    key = _key(label)
    direct = SOURCE_LABELS.get(source, {}).get(key)
    if direct:
        return direct
    for pattern, verdict in SOURCE_LABEL_PATTERNS.get(source, ()):
        if re.search(pattern, key, re.I):
            return verdict
    return classify_text(context or label, score, cfg)


def classify_source_text(source, text, cfg=None):
    """Klasifikuje zdrojový text podle centrálních slovníků."""
    value = str(text or "")
    labels = SOURCE_LABELS.get(source, {})
    for label, verdict in labels.items():
        if re.search(r"(?<![\w])" + re.escape(label) + r"(?![\w])", value, re.I):
            return verdict
    return classify_text(value, None, cfg or {})


def extract_source_label_counts(source, section, full_text=None):
    """Vytáhne počty známých štítků; názvy a jejich význam jsou centrální."""
    labels = SOURCE_LABELS.get(source, {})
    if not labels:
        return {}

    counts = {}
    ordered = sorted(labels, key=len, reverse=True)
    if source == "vyhledatcislo":
        labels_re = "|".join(re.escape(label) for label in ordered)
        label_pattern = re.compile(
            r"(?<![\w])(" + labels_re + r")(?![\w])\s+(\d+)"
            r"(?=\s*(?:" + labels_re + r"|$))",
            re.I,
        )
    else:
        label_pattern = re.compile(
            r"(?<![\w])(" + "|".join(re.escape(label) for label in ordered) +
            r")(?![\w])\s*(\d+)\s*(?:Zpráv|Hodnocení|Bewertungen|ratings?)",
            re.I,
        )
    for match in label_pattern.finditer(str(section or "")):
        label = next(
            known for known in labels
            if known.casefold() == match.group(1).casefold()
        )
        display_label = SOURCE_LABEL_DISPLAY.get(source, {}).get(label, label)
        counts[display_label] = counts.get(display_label, 0) + int(match.group(2))

    # Některé profily Tellows uvádějí pouze věty „Nkrát hodnoceno jako …“.
    if not counts and full_text:
        for label in ordered:
            pattern = re.compile(
                r"(\d+)\s*krát\s+hodnoceno\s+jako\s+" +
                re.escape(label) + r"(?![\w])",
                re.I,
            )
            for match in pattern.finditer(str(full_text)):
                display_label = SOURCE_LABEL_DISPLAY.get(source, {}).get(label, label)
                counts[display_label] = counts.get(display_label, 0) + int(match.group(1))
    return counts


def classify_source_counts(source, counts, score=None, context=None, cfg=None):
    """Vyhodnotí počty štítků jedním společným algoritmem."""
    totals = {}
    for label, amount in counts.items():
        verdict = classify_source_label(source, label, score, context, cfg)
        if verdict == "unknown":
            continue
        totals[verdict] = totals.get(verdict, 0) + int(amount)
    if not totals:
        return "unknown"
    return max(totals, key=lambda verdict: (totals[verdict], VERDICT_PRIORITY[verdict]))


def aggregate_verdicts(verdicts):
    """Většina hlasů; při shodě rozhoduje centrální priorita."""
    totals = {}
    for verdict in verdicts:
        code = normalize_verdict(verdict)
        if code != "unknown":
            totals[code] = totals.get(code, 0) + 1
    if not totals:
        return "unknown"
    return max(totals, key=lambda verdict: (totals[verdict], VERDICT_PRIORITY[verdict]))


def classify_text(text, score=None, cfg=None):
    """Společná klasifikace textu a skóre; bez důkazu vrací unknown."""
    cfg = cfg or {}
    bad_min = float(cfg.get("score_bad_min", 8))
    higher_is_worse = bool(cfg.get("score_higher_is_worse", True))
    if score is None:
        bad = low = None
    elif higher_is_worse:
        bad, low = score >= bad_min, score <= 3
    else:
        bad, low = score <= 11 - bad_min, score >= 8

    value = str(text or "")
    for pattern, verdict in _COMPILED_TEXT:
        if pattern.search(value):
            if verdict in {"scam", "spam"} and bad is False:
                continue
            if verdict == "safe" and not low:
                continue
            return verdict
    if bad:
        return "spam"
    return "unknown"


# Věta z oficiálního upozornění: číslo se uloží jen s výslovnou vazbou na podvod.
OFFICIAL_CALL_RE = re.compile(r"volá|volají|volal|hovor|sms|zpráv", re.I)
OFFICIAL_SCAM_RE = re.compile(r"podvod|vishing|smishing|útočn", re.I)


def classify_official_sentence(sentence):
    if OFFICIAL_CALL_RE.search(sentence) and OFFICIAL_SCAM_RE.search(sentence):
        return "scam"
    return "unknown"
