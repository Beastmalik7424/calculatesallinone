#!/usr/bin/env python3
"""Protect human translation-review annotations during review-sheet generation."""
import csv
import os
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402


class TranslationReviewPreservationTests(unittest.TestCase):
    def test_unchanged_text_keeps_review_and_changed_text_invalidates_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            old_cwd = os.getcwd()
            try:
                os.chdir(tmp)
                os.makedirs("review", exist_ok=True)
                unchanged_text = build.URDU["stopwatch"]["description"]
                with open("review/translations_review.csv", "w", encoding="utf-8", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(["language", "key", "text", "reviewer_status", "reviewer_correction", "reviewer_name"])
                    writer.writerow(["ur", "stopwatch.description", unchanged_text, "reviewed", "", "Reviewer Example"])
                    writer.writerow(["ur", "stopwatch.title", "Old title", "approved", "Old correction", "Reviewer Example"])

                build.write_review_sheet()

                output_bytes = Path("review/translations_review.csv").read_bytes()
                self.assertIn(b"\r\n", output_bytes)
                self.assertNotIn(b"\n", output_bytes.replace(b"\r\n", b""))
                with open("review/translations_review.csv", encoding="utf-8", newline="") as f:
                    rows = {(row["language"], row["key"]): row for row in csv.DictReader(f)}
                unchanged = rows[("ur", "stopwatch.description")]
                self.assertEqual(unchanged["text"], unchanged_text)
                self.assertEqual(unchanged["reviewer_status"], "reviewed")
                self.assertEqual(unchanged["reviewer_name"], "Reviewer Example")
                changed = rows[("ur", "stopwatch.title")]
                self.assertNotEqual(changed["text"], "Old title")
                self.assertEqual(changed["reviewer_status"], "")
                self.assertEqual(changed["reviewer_correction"], "")
                self.assertEqual(changed["reviewer_name"], "")
            finally:
                os.chdir(old_cwd)


if __name__ == "__main__":
    unittest.main()
