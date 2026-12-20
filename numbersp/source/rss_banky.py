"""Bezpečnostní upozornění bank (RSS/Atom). Stejná logika jako rss_police, jiné URL a váha."""
from source import rss_police


class Source(rss_police.Source):
    name = "rss_banky"
