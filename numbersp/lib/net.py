"""Slušné HTTP stahování (stdlib): pauzy, jitter, gzip, detekce blokace."""
import gzip
import random
import re
import time
import urllib.error
import urllib.request
import zlib


class Blocked(Exception):
    """Server nás blokuje (403/429/503/CAPTCHA) -> zpomalit."""


CAPTCHA_RE = re.compile(r"g-recaptcha|hcaptcha|cf-challenge|Just a moment|captcha", re.I)


class Http:
    def __init__(self, user_agent, delay=1.0, jitter=0.7, timeout=25, retries=2):
        self.ua = user_agent
        self.delay = float(delay)
        self.jitter = float(jitter)
        self.timeout = timeout
        self.retries = retries
        self._last = 0.0

    def _pause(self):
        wait = self.delay + random.uniform(0, self.jitter)
        left = wait - (time.time() - self._last)
        if left > 0:
            time.sleep(left)

    def get(self, url):
        last_err = None
        for attempt in range(self.retries + 1):
            self._pause()
            req = urllib.request.Request(url, headers={
                "User-Agent": self.ua,
                "Accept": "text/html,application/xhtml+xml,application/xml,application/rss+xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "cs,en;q=0.7",
                "Accept-Encoding": "gzip, deflate",
            })
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as r:
                    raw = r.read()
                    enc = (r.headers.get("Content-Encoding") or "").lower()
                    charset = r.headers.get_content_charset() or "utf-8"
                self._last = time.time()
                if enc == "gzip":
                    raw = gzip.decompress(raw)
                elif enc == "deflate":
                    raw = zlib.decompress(raw)
                text = raw.decode(charset, "replace")
                if len(text) < 20000 and CAPTCHA_RE.search(text):
                    raise Blocked("CAPTCHA/challenge: " + url)
                return text
            except urllib.error.HTTPError as e:
                self._last = time.time()
                if e.code in (403, 429):
                    raise Blocked("HTTP %s: %s" % (e.code, url))
                last_err = e
                # 503 je dočasná nedostupnost serveru, ne trvalá blokace.
                if (e.code == 503 or e.code >= 500) and attempt < self.retries:
                    retry_after = e.headers.get("Retry-After") if e.headers else None
                    try:
                        wait = min(60, max(1, int(retry_after))) if retry_after else 5 * (attempt + 1)
                    except (TypeError, ValueError):
                        wait = 5 * (attempt + 1)
                    print("      Server HTTP %d; čekání %d s před opakováním: %s"
                          % (e.code, wait, url), flush=True)
                    time.sleep(wait)
                    continue
                if e.code == 503:
                    raise Blocked("HTTP 503 po opakovaných pokusech: " + url)
                raise
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                self._last = time.time()
                last_err = e
                if attempt < self.retries:
                    wait = 3 * (attempt + 1)
                    print("      Síťová chyba (%s); čekání %d s před opakováním: %s"
                          % (e, wait, url), flush=True)
                    time.sleep(wait)
                    continue
                raise
        raise last_err
