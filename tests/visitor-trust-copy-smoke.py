#!/usr/bin/env python3
"""Generated-page regression tests for specific visitor-facing trust claims."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"


class PageText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = False
        self.h1 = False
        self.h2_count = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.title = True
        elif tag == "h1":
            self.h1 = True
        elif tag == "h2":
            self.h2_count += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self.title = False
        elif tag == "h1":
            self.h1 = False

    def handle_data(self, data):
        text = data.strip()
        if text:
            self.parts.append(text)


def read_page(route):
    path = PUBLIC / route.strip("/") / "index.html"
    return path.read_text(encoding="utf-8")


def parse_page(raw):
    parser = PageText()
    parser.feed(raw)
    return parser


class VisitorTrustCopyTests(unittest.TestCase):
    def test_time_hub_describes_stopwatch_elapsed_time_method_accurately(self):
        text = " ".join(parse_page(read_page("time")).parts).casefold()
        self.assertIn("performance.now()", text)
        self.assertNotIn("stopwatch reads the device clock", text)

    def test_urdu_stopwatch_names_implemented_timer_and_reset_action(self):
        raw = read_page("ur/stopwatch")
        text = " ".join(parse_page(raw).parts)
        self.assertIn("performance.now()", text)
        self.assertNotIn("براؤزر کی گھڑی سے وقت لیتا ہے", text)
        self.assertIn("صفر کریں", text)
        self.assertIn("MDN Performance.now()", text)
        self.assertIn("MDN Page Visibility API", text)
        self.assertIn("https://developer.mozilla.org/en-US/docs/Web/API/Performance/now", raw)
        self.assertIn("https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API", raw)

    def test_about_page_identifies_maintainer_and_verification_limits(self):
        text = " ".join(parse_page(read_page("about")).parts).casefold()
        self.assertIn("maintained by muhammad fayyaz adeel", text)
        self.assertIn("automated checks", text)
        self.assertIn("passing tests reduce regression risk", text)
        self.assertIn("does not claim a regulated professional qualification", text)
        self.assertIn("contact page", text)

    def test_terms_page_uses_headings_to_separate_existing_topics(self):
        raw = read_page("terms")
        parser = parse_page(raw)
        self.assertGreaterEqual(parser.h2_count, 4)
        text = " ".join(parser.parts).casefold()
        self.assertIn("advertising is not currently displayed", text)
        self.assertIn("if advertising is enabled later", text)
        self.assertNotIn("advertising may appear on some pages", text)

    def test_affiliate_disclosure_metadata_matches_visible_heading(self):
        raw = read_page("affiliate-disclosure")
        title_match = re.search(r"<title>(.*?)</title>", raw, re.I | re.S)
        h1_match = re.search(r"<h1\b[^>]*>(.*?)</h1>", raw, re.I | re.S)
        self.assertIsNotNone(title_match)
        self.assertIsNotNone(h1_match)
        clean = lambda value: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", value)).strip()
        self.assertIn("Advertising and Affiliate Disclosure", clean(title_match.group(1)))
        self.assertEqual(clean(title_match.group(1)).split(" | ")[0], clean(h1_match.group(1)))


if __name__ == "__main__":
    unittest.main()
