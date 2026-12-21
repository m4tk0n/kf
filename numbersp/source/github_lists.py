"""Veřejné GitHub seznamy; každý vstup musí mít ověřitelný původ a licenci."""
from base import Rec, Source
from normalize import find_numbers
from vocabulary import classify_source_text


class Source(Source):
    name = "github_lists"

    def run(self, max_items=None):
        count = 0
        for url in self.cfg.get("urls", []):
            body = self.http.get(url)
            for line in body.splitlines():
                verdict = classify_source_text("github_lists", line, self.cfg)
                if verdict == "unknown":
                    continue
                for number, _, _ in find_numbers(line):
                    yield Rec(number, verdict, category="GitHub dataset")
                    count += 1
                    if max_items is not None and count >= max_items:
                        return
