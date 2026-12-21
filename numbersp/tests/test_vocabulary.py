import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, ROOT)

from vocabulary import (
    VALID_VERDICTS,
    VERDICT_DISPLAY_NAMES,
    VERDICT_PRIORITY,
    verdict_display_name,
    aggregate_verdicts,
    classify_source_label,
    classify_source_text,
    classify_text,
)


class CentralVocabularyTests(unittest.TestCase):
    def test_tellows_labels_use_only_central_dictionary(self):
        cases = {
            "Finanční past": "scam",
            "SMS spam": "spam",
            "Agresivní reklama": "telemarketing",
            "Firma vymáhající dluhy": "debt_collection",
            "Výzkum veřejného mínění": "survey",
            "Automatizovaný hovor": "robocall",
            "Bezpečné číslo": "safe",
        }
        for label, expected in cases.items():
            with self.subTest(label=label):
                self.assertEqual(classify_source_label("tellows", label), expected)

    def test_kdovolal_labels_use_only_central_dictionary(self):
        cases = {
            "nebezpečné": "scam",
            "obtěžující": "spam",
            "Vymáhání dluhů": "debt_collection",
            "Průzkum veřejného mínění": "survey",
            "Automatizovaný hovor": "robocall",
            "Telemarketing": "telemarketing",
            "bezpečné": "safe",
        }
        for label, expected in cases.items():
            with self.subTest(label=label):
                self.assertEqual(classify_source_label("kdovolal", label), expected)

    def test_github_dataset_terms_use_central_source_vocabulary(self):
        cases = {
            "scam +420777123456": "scam",
            "spam +420777123456": "spam",
            "telemarketing +420777123456": "spam",
            "trusted +420777123456": "safe",
            "legitimate +420777123456": "safe",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(classify_source_text("github_lists", text), expected)

    def test_debt_collection_has_czech_display_name_and_is_separate(self):
        self.assertEqual(
            VERDICT_DISPLAY_NAMES["debt_collection"],
            "Vymáhání dluhů",
        )
        self.assertEqual(verdict_display_name("debt_collection"), "Vymáhání dluhů")
        self.assertEqual(classify_source_label("tellows", "Firma vymáhající dluhy"), "debt_collection")
        self.assertNotIn("debt_collection", {"scam", "spam"})

    def test_text_classifier_and_priority_are_shared(self):
        self.assertEqual(classify_text("phishing"), "scam")
        self.assertEqual(classify_text("automatizovaný hovor"), "robocall")
        self.assertEqual(aggregate_verdicts(["safe", "scam", "scam"]), "scam")
        self.assertEqual(set(VALID_VERDICTS), set(VERDICT_PRIORITY))

    def test_parser_modules_do_not_define_verdict_dictionaries(self):
        source_dir = os.path.join(ROOT, "source")
        forbidden = (
            "_TYPE_LABELS", "_VERDICT_MAP", "VERDICT_MAP",
            "VALID_VERDICTS", "VERDICT_PRIORITY",
        )
        for filename in os.listdir(source_dir):
            if not filename.endswith(".py"):
                continue
            path = os.path.join(source_dir, filename)
            with open(path, encoding="utf-8") as stream:
                source = stream.read()
            with self.subTest(parser=filename):
                for name in forbidden:
                    self.assertIsNone(
                        re.search(r"^\s*" + re.escape(name) + r"\s*=", source, re.M)
                    )


if __name__ == "__main__":
    unittest.main()
