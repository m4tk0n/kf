"""Shared HTTP session, request pacing and cookie recovery for all scrapers."""
import time
import email.utils
from datetime import datetime, timezone

import requests

try:
    from curl_cffi import requests as cffi_requests
except ImportError:
    cffi_requests = None

try:
    from .source_config import UA, HEADERS, DEFAULT_DELAY, HTTP_TIMEOUT
except ImportError:
    from source_config import UA, HEADERS, DEFAULT_DELAY, HTTP_TIMEOUT


def retry_timestamp(value):
    """Convert Retry-After seconds or HTTP date into a Unix timestamp."""
    if not value:
        return time.time() + 60
    try:
        return time.time() + max(0, int(value))
    except (ValueError, TypeError):
        pass
    try:
        dt = email.utils.parsedate_to_datetime(value)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return max(time.time(), dt.timestamp())
    except Exception:
        return time.time() + 60


def retry_delay(value, failures):
    """Shared exponential backoff; Retry-After has priority, maximum one hour."""
    if value:
        return min(3600, max(1, int(retry_timestamp(value) - time.time())))
    return min(3600, 60 * (2 ** min(max(failures - 1, 0), 6)))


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
