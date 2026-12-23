"""Kompatibilní vstup k parseru zdroje telefonnidatabaze.

Implementace zdroje je v numbersp/source/telefonnidatabaze.py, aby ji
společný runner mohl spouštět stejně jako ostatní zdroje.
"""
from source.telefonnidatabaze import parse_detail, parse_latest, parse_related

__all__ = ["parse_detail", "parse_latest", "parse_related"]
