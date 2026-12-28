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


    def test_about_contact_privacy_and_terms_are_indexable_and_self_canonical(self):
        for route in ("about", "contact", "privacy", "terms"):
            with self.subTest(route=route):
                raw = read_page(route)
                self.assertEqual(len(re.findall(r"<h1\b", raw, re.I)), 1,
                                 f"/{route}/ must have exactly one H1")
                title = re.search(r"<title>(.*?)</title>", raw, re.I | re.S)
                canonical = re.findall(
                    r"<link\b[^>]*rel=\"canonical\"[^>]*href=\"([^\"]+)",
                    raw, re.I
                )
                robots = re.search(
                    r"<meta\b[^>]*name=\"robots\"[^>]*content=\"([^\"]+)",
                    raw, re.I
                )
                self.assertIsNotNone(title, f"/{route}/ must have a title")
                self.assertEqual(len(canonical), 1, f"/{route}/ must have one canonical")
                self.assertEqual(canonical[0], f"https://calculators.malikadeelbhatti.workers.dev/{route}/")
                self.assertIsNotNone(robots, f"/{route}/ must declare its robots policy")
                self.assertNotIn("noindex", robots.group(1).casefold(),
                                 f"/{route}/ is intended to remain indexable")
                footer = re.search(r"<footer\b[^>]*>(.*?)</footer>", raw, re.I | re.S)
                self.assertIsNotNone(footer, f"/{route}/ must retain the shared footer")
                for required in ("/about/", "/contact/", "/privacy/", "/terms/"):
                    self.assertIn(f'href="{required}"', footer.group(1),
                                  f"/{route}/ footer must link to {required}")

    def test_contact_and_privacy_describe_request_data_consistently(self):
        contact_raw = read_page("contact")
        contact = " ".join(parse_page(contact_raw).parts)
        privacy_raw = read_page("privacy")
        privacy = " ".join(parse_page(privacy_raw).parts)
        self.assertIn("Calculator inputs are processed in your browser", contact)
        self.assertIn("standard request logs", contact)
        self.assertIn("IP address", contact)
        self.assertIn("browser type", contact)
        self.assertIn("requested page and request time", contact)
        self.assertIn("Cloudflare", privacy)
        self.assertIn("Cloudflare Privacy Policy", privacy)
        self.assertIn("https://www.cloudflare.com/privacypolicy-update/", privacy_raw)
        self.assertIn("standard request metadata", privacy)
        for detail in ("IP address", "browser type", "requested page", "request time"):
            self.assertIn(detail, privacy)
        self.assertIn("mailto:", contact_raw)
        self.assertNotIn("The only information received is the content of the email", contact)
        self.assertNotIn("We only receive details you choose to include in your message", contact)
        self.assertNotIn("To report a calculation error, include the calculator name", contact)
        self.assertEqual(contact.count("IP address"), 1)
        self.assertIn("No Google AdSense ad units are currently displayed", privacy)
        self.assertIn("does not currently load the AdSense ad-serving script", privacy)
        self.assertIn("No advertising consent banner is active", privacy)
        self.assertIn("no consent management platform is currently active", privacy)
        self.assertIn("Effective date: 28 December 2026", privacy)

    def test_about_and_terms_identify_responsibility_without_false_credentials(self):
        about = " ".join(parse_page(read_page("about")).parts)
        terms = " ".join(parse_page(read_page("terms")).parts)
        self.assertIn("Muhammad Fayyaz Adeel", about)
        self.assertIn("Malik Adeel Bhatti", about)
        self.assertIn("public GitHub profile", about)
        self.assertIn("does not claim a regulated professional qualification or independent expert review", about)
        self.assertIn("Project operator", terms)
        self.assertIn("does not claim a regulated professional qualification or independent legal review", terms)
        self.assertIn("Mandatory laws and consumer protections that apply to you remain in effect", terms)
        self.assertIn("not professional advice", terms.casefold())

    def test_methodology_and_editorial_policy_explain_validation_and_limits(self):
        methodology = " ".join(parse_page(read_page("methodology")).parts)
        editorial = " ".join(parse_page(read_page("editorial-policy")).parts)
        for phrase in (
            "How we check tools",
            "representative examples",
            "Boundary cases and invalid inputs",
            "do not describe automated checks as professional certification",
            "Reference sources and what they support",
            "World Health Organization",
            "National Institute of Standards and Technology",
        ):
            self.assertIn(phrase, methodology)
        for phrase in (
            "The project maintainer is identified on the About and Terms pages",
            "We do not invent expert reviewers",
            "We prefer official or primary references for factual claims",
            "Quality checks cover representative inputs and boundaries",
            "Confirmed issues are investigated and corrected",
            "Update dates reflect tracked substantive changes",
            "A passing automated test is evidence for the cases tested",
        ):
            self.assertIn(phrase, editorial)

    def test_contact_page_does_not_repeat_its_closing_instructions(self):
        contact = " ".join(parse_page(read_page("contact")).parts)
        self.assertEqual(contact.count("six concrete items"), 1)
        self.assertNotIn("This contact page exists so that users can help keep the calculators accurate", contact)
        self.assertNotIn("The only information received is the content of the email", contact)


if __name__ == "__main__":
    unittest.main()
