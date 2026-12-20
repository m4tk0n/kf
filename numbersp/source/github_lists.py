"""Veřejné GitHub seznamy; každý vstup musí mít ověřitelný původ a licenci."""
import re
from base import Rec, Source
from normalize import find_numbers


class Source(Source):
    name = "github_lists"

    def run(self, max_items=None):
        count = 0
        for url in self.cfg.get("urls", []):
            body = self.http.get(url)
            for line in body.splitlines():
                lower = line.lower()
                verdict = None
                if re.search(r"\b(scam|fraud|malicious|podvod)\b", lower):
                    verdict = "scam"
                elif re.search(r"\b(spam|telemarketing)\b", lower):
                    verdict = "spam"
                elif re.search(r"\b(safe|trusted|legitimate)\b", lower):
                    verdict = "safe"
                if not verdict:
                    continue
                for number, _, _ in find_numbers(line):
                    yield Rec(number, verdict, category="GitHub dataset")
                    count += 1
                    if max_items and count >= max_items:
                        return
