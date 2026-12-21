"""Jednotná kontrola přístupových oprávnění zdrojů."""
from net import Blocked


def require_source_access(name, cfg):
    policy = cfg.get("authorization", {})
    required = set(policy.get("required_sources", []))
    authorized = set(policy.get("authorized_sources", []))
    if name in required and name not in authorized:
        raise Blocked(
            "Zdroj %s vyžaduje předchozí písemný souhlas provozovatele nebo autorizované API; "
            "oprávnění se nastavuje pouze v sekci [authorization] souboru sources.toml."
            % name
        )
