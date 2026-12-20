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
    from .scraper_cli import main, show_status
    from . import scraper_http as _http_module
    from . import http_client as _client_module
except ImportError:
    from scraper_core import *
    from scraper_http import *
    from scraper_discovery import *
    from scraper_latest import *
    from scraper_runner import *
    from scraper_cli import main, show_status
    import scraper_http as _http_module
    import http_client as _client_module


class SiteFetcher(_http_module.SiteFetcher):
    """Compatibility adapter for callers that patch scraper_sqlite.cffi_requests."""

    def __init__(self, *args, **kwargs):
        _http_module.cffi_requests = globals().get("cffi_requests")
        _client_module.cffi_requests = globals().get("cffi_requests")
        super().__init__(*args, **kwargs)


if __name__ == "__main__":
    main()
