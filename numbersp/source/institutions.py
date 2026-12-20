"""Registr oficiálních institucí sledovaných NUMBERSP.

Zatím je zařazena pouze Policie České republiky. Odkazy níže jsou oficiální
informační stránky k podvodným telefonátům; nejsou to seznamy konkrétních
útočných čísel. Samotná zmínka čísla v článku proto nesmí automaticky vytvořit
verdikt scam. Číslo se uloží až tehdy, když ho zdroj výslovně označí jako
telefonní číslo použité pachatelem.
"""

POLICIE = {
    "code": "policie",
    "name": "Policie České republiky",
    "trust": 10,
    "half_life": 120,
    "lock_days": 30,
    "interval_hours": 168,
    "urls": (
        "https://policie.gov.cz/kyberkriminalita/podvodne-telefonaty",
        "https://policie.gov.cz/kyberkriminalita/vishing",
        "https://policie.gov.cz/kyberkriminalita/podvody-v-digitalnim-svete",
    ),
}

INSTITUTIONS = (POLICIE,)
