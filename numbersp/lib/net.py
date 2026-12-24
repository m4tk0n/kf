"""HTTP stahování (stdlib): pauzy, jitter, gzip."""
import gzip
import random
import re
import time
import urllib.error
import urllib.request
import zlib


class MustWait(Exception):
    """Server žádá čekání (429/503) nebo vrátil skutečnou challenge stránku."""

    def __init__(self, reason, seconds=0):
        super().__init__(reason)
        self.seconds = seconds


CAPTCHA_RE = re.compile(
    r"cf-challenge|cf-browser-verification|verify you are human|robot check|"
    r"unusual traffic|captcha.{0,100}(?:required|verification|challenge)|"
    r"(?:required|verification|challenge).{0,100}captcha",
    re.I,
)
PROBE_SECONDS = 120


def _retry_after(headers):
    try:
        return max(0, int(headers.get("Retry-After")))
    except (AttributeError, TypeError, ValueError):
        return 0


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
        """Stáhne stránku; když server žádá čekání, počká a zkouší po 120 s."""
        waiting = False
        while True:
            try:
                text = self._get_once(url)
            except MustWait as exc:
                waiting = True
                pause = max(PROBE_SECONDS, exc.seconds)
                print("%s %s; další zkouška za %d s: %s" %
                      (time.strftime("%H:%M:%S"), exc, pause, url), flush=True)
                time.sleep(pause)
                continue
            if waiting:
                print("%s cesta je volná, pokračuji" % time.strftime("%H:%M:%S"), flush=True)
            return text

    def _get_once(self, url):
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
                    raise MustWait("server vrátil ověřovací challenge")
                return text
            except urllib.error.HTTPError as e:
                self._last = time.time()
                last_err = e
                if e.code in (429, 503):
                    raise MustWait("HTTP %d" % e.code, _retry_after(e.headers))
                if e.code >= 500 and attempt < self.retries:
                    retry_after = e.headers.get("Retry-After") if e.headers else None
                    try:
                        wait = min(60, max(1, int(retry_after))) if retry_after else 5 * (attempt + 1)
                    except (TypeError, ValueError):
                        wait = 5 * (attempt + 1)
                    print("      Server HTTP %d; čekání %d s před opakováním: %s"
                          % (e.code, wait, url), flush=True)
                    time.sleep(wait)
                    continue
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
