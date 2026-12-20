"""Shared HTTP session, request pacing and cookie recovery for all scrapers."""
import time

import requests

try:
    from curl_cffi import requests as cffi_requests
except ImportError:
    cffi_requests = None

try:
    from .source_config import UA, HEADERS, DEFAULT_DELAY, HTTP_TIMEOUT
except ImportError:
    from source_config import UA, HEADERS, DEFAULT_DELAY, HTTP_TIMEOUT


class SharedHTTPClient:
    """One transport contract for both JSONL and SQLite ingestion pipelines."""

    def __init__(self, delay=DEFAULT_DELAY):
        self.delay = max(0.0, float(delay))
        if cffi_requests:
            self.session = cffi_requests.Session(impersonate="chrome131")
            self.session.headers.update(HEADERS)
            self.engine = "curl_cffi (Chrome)"
        else:
            self.session = requests.Session()
            self.session.headers.update({"User-Agent": UA, **HEADERS})
            self.engine = "requests"

    def get(self, url, timeout=HTTP_TIMEOUT):
        """GET with common pacing, timeout and one HTTP 431 cookie-reset retry."""
        if self.delay > 0:
            time.sleep(self.delay)
        response = self.session.get(url, timeout=timeout)
        if response.status_code == 431:
            try:
                self.session.cookies.clear()
            except Exception:
                pass
            if self.delay > 0:
                time.sleep(self.delay)
            response = self.session.get(url, timeout=timeout)
        return response
