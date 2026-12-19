#!/usr/bin/env python3
"""Backward-compatible NUMBERSP entry point.

The implementation lives in focused modules. Existing Termux commands remain
unchanged: python3 scrape_sqlite.py ...
"""
try:
    from .scraper_core import *
    from .scraper_http import *
    from .scraper_discovery import *
    from .scraper_latest import *
    from .scraper_runner import *
    from .scraper_cli import main
except ImportError:
    from scraper_core import *
    from scraper_http import *
    from scraper_discovery import *
    from scraper_latest import *
    from scraper_runner import *
    from scraper_cli import main


if __name__ == "__main__":
    main()
