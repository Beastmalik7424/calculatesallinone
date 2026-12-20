from pathlib import Path
import json
import re
from html import unescape
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import extra_calculator_pages as page_content

# Page-specific verification notes. Each sentence names only checks that exist in the repository tests.
VERIFICATION_NOTES = {
    "percentage-calculator": "Verification: percentage calculations on this page are checked against known values and against zero or invalid inputs, and this is not an independent professional review.",
    "percentage-difference-calculator": "Verification: percentage difference results are checked against known number pairs and against invalid inputs, and this is not an independent professional review.",
    "ratio-calculator": "Verification: ratio simplification, proportion solving and scaling are checked against known examples and invalid inputs, and this is not an independent professional review.",
    "fraction-calculator": "Verification: fraction arithmetic is checked for exact intermediate values and boundary cases, and this is not an independent professional review.",
    "compound-interest-calculator": "Verification: compound growth results are checked against known inputs and against invalid entries, and this is not an independent professional review.",
    "date-calculator": "Verification: day counts are checked against exact calendar dates, including leap years and century years, and this is not an independent professional review.",
}
assert len(set(VERIFICATION_NOTES.values())) == len(VERIFICATION_NOTES), "Verification notes must be unique per page"

ROOT = Path("public")
CASES = {
    "percentage-calculator": {
        "category": "/math/",
        "phrases": [
            "What is X% of a number?",
            "What percentage is one number of another?",
            "What is the percentage change?",
            "25% of 200",
            "30 out of 120",
            "starting value",
            "45 is 18% of the whole",
            "45 ÷ 0.18 = 250",
            "percentage points",
            "5 percentage points",
            "relative percentage change",
            "Convert a percentage to a decimal or fraction",
            "18% = 0.18 = 9/50",
            "0.375 × 100 = 37.5%",
            "percent to fraction",
            "greatest common divisor",
            "Increase or decrease a number by a fixed percentage",
            "500 × 1.10 = 550",
            "500 × 0.90 = 450",
            "x% of y = y% of x",
            "8% of 50 = 50% of 8 = 4",
            "change mode uses the original starting value as the base",
            "marks percentage calculator",
            "percentage = (obtained marks ÷ total marks) × 100",
            "82.4%",
            "board or university grading scales can differ",
            "Pakistan grading note",
            "IBCC's revised 10-point SSC/HSSC grading policy",
            "First Annual Examinations 2026",
            "Grade 9 and Grade 11",
            "full adoption is expected by 2028",
            "40% minimum passing percentage",
            "does not assign a grade, GPA, division or pass/fail result",
            "check your board's current notification",
            "Last updated: 2026-12-08",
            "overall percentage = (Σ obtained marks ÷ Σ total marks) × 100",
            "do not average subject percentages when their total marks differ",
            "105/150 = 70%",
        ],
    },
    "percentage-difference-calculator": {
        "category": "/math/",
        "phrases": [
            "Percentage difference compares two non-negative values",
            "percentage difference = |A - B|",
            "For 40 and 60",
            "For 80 and 100",
            "Percentage difference and percentage change answer different questions",
            "returns 200%",
            "both values are zero",
            "same unit and measurement basis",
        ],
    },
    "ratio-calculator": {
        "category": "/math/",
        "phrases": [
            "10:15",
            "2:3",
            "1.5:2.5",
            "A:B = C:D",
            "cross multiplication",
            "up to six decimal places",
            "positive known values",
            "100:200:400",
            "1:2:4",
            "three-term ratio",
            "150 split in 2:3",
            "60 and 90",
            "does not have a dedicated total-allocation mode",
        ],
    },
    "fraction-calculator": {
        "category": "/math/",
        "phrases": [
            "1/2 + 1/3",
            "5/6",
            "common denominator",
            "improper fractions",
            "denominator cannot be zero",
            "7/4 = 1 3/4",
            "does not convert the result into a mixed-number display",
        ],
    },
    "compound-interest-calculator": {
        "category": "/money/",
        "phrases": [
            "1,102.50",
            "1,000",
            "10%",
            "nominal annual rate",
            "fees",
            "inflation",
        ],
    },
    "date-calculator": {
        "category": "/time/",
        "phrases": [
            "28 February 2024",
            "29 February",
            "elapsed Gregorian calendar days",
            "calendar breakdown",
            "month-end clamping",
            "4.14 weeks",
            "business days",
            "inclusive",
        ],
    },
}

for slug, headings_for_page in page_content.SECTION_HEADINGS.items():
    assert len(headings_for_page) == len(page_content.GUIDES[slug]), f"Section headings and guide paragraphs are out of sync: {slug}"

for slug, spec in CASES.items():
    path = ROOT / slug / "index.html"
    assert path.is_file(), f"Missing /{slug}/"
    source = path.read_text(encoding="utf-8")
    decoded = unescape(source)
    title = re.search(r"<title>(.*?)</title>", source, re.S)
    description = re.search(r'<meta name="description" content="([^"]*)"', source)
    canonical = f'<link rel="canonical" href="https://calculateallinone.vercel.app/{slug}/">'
    title_text = unescape(title.group(1)) if title else ""
    title_limit = 60
    assert title and 25 <= len(title_text) <= title_limit, f"Invalid title: {slug}"
    if slug == "date-calculator":
        assert title_text == "Date Difference Calculator: Days Between Dates 2026", "Date calculator title must preserve the exact keyword, benefit and year"
        headings = [unescape(value) for value in re.findall(r"<h2[^>]*>(.*?)</h2>", source, re.S)]
        assert "Gregorian leap-year rule" in headings, "Date calculator must label its Gregorian leap-year explanation accurately"
        assert "Calendar-day counting limitations" in headings, "Date calculator limitations need a heading that matches the content"
        assert "Check the required counting rule" in headings, "Date calculator must explain that elapsed, inclusive and business-day rules differ"
        assert "Inclusive versus elapsed dates" not in headings, "Date calculator must not label business-day limitations as a counting-mode explanation"
        section_text = {
            unescape(heading): unescape(paragraph)
            for heading, paragraph in re.findall(
                r'<section class="mt-6"><h2[^>]*>(.*?)</h2><p[^>]*>(.*?)</p></section>',
                source,
                re.S,
            )
        }
        limitations = section_text["Calendar-day counting limitations"]
        assert "does not exclude weekends or public holidays" in limitations and "legal deadline rules" in limitations, "Date calculator must state its business-day and holiday limitations"
        counting_rule = section_text["Check the required counting rule"]
        assert "elapsed days, inclusive calendar days or business days" in counting_rule, "Date calculator must distinguish the three counting rules"
        signed_results = section_text["Date order and negative results"]
        assert "later end date produces a positive result" in signed_results, "Date calculator must explain positive signed results"
        assert "earlier end date produces a negative result" in signed_results, "Date calculator must explain negative signed results"
        assert "reversing the dates changes the sign" in signed_results.lower(), "Date calculator must explain how reversing dates affects the sign"
    assert description and 70 <= len(unescape(description.group(1))) <= 160, f"Invalid description: {slug}"
    if slug == "percentage-calculator":
        assert "Convert percentages to decimals or fractions" in unescape(description.group(1)), "Percentage meta description must reflect the new conversion guide"
    assert canonical in source, f"Canonical mismatch: {slug}"
    assert '<meta name="robots" content="index, follow, max-snippet:-1">' in source, f"Unexpected indexability: {slug}"
    assert f'href="{spec["category"]}"' in source, f"Missing category breadcrumb: {slug}"
    assert 'id="extra-calculator-form"' in source and ">Calculate</button>" in source, f"Missing calculator form: {slug}"
    assert "Maintained by" in source and "Muhammad Fayyaz Adeel" in source and 'href="/about/"' in source, f"Missing honest maintainer byline: {slug}"
    assert VERIFICATION_NOTES[slug] in source, f"Missing page-specific verification note: {slug}"
    assert "representative results and invalid inputs are covered by automated tests" not in source, f"Generic verification template still present: {slug}"
    if slug in ("fraction-calculator", "compound-interest-calculator", "ratio-calculator"):
        assert source.index('id="extra-calculator-form"') < source.index("Maintained by"), f"Compact form must precede trust notes: {slug}"
        assert "grid-cols-2" in source, f"Missing compact two-column form: {slug}"
    assert "Report this calculator" in source and 'href="/contact/"' in source, f"Missing calculator-specific feedback path: {slug}"
    assert source.count("<details") >= 4, f"Expected four useful FAQs: {slug}"
    assert source.count("<h2") >= 7, f"Missing explanatory sections: {slug}"
    for phrase in spec["phrases"]:
        assert phrase.lower() in decoded.lower(), f"Missing page-specific content {phrase!r}: {slug}"
    if slug == "percentage-calculator":
        for phrase in (
            "Convert a percentage to a decimal or fraction",
            "Increase or decrease a number by a fixed percentage",
            "A mental-math shortcut for percentages",
            "18% = 0.18 = 9/50",
            "500 × 1.10 = 550",
            "8% of 50 = 50% of 8 = 4",
        ):
            assert decoded.casefold().count(phrase.casefold()) == 1, (
                f"Percentage guidance must appear once without duplicated sections or examples: {phrase}"
            )
    scripts = re.findall(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', source, re.S)
    schemas = [json.loads(item) for item in scripts]
    types = {schema.get("@type") for schema in schemas}
    assert "WebApplication" not in types, f"Ineligible SoftwareApplication rich-result markup must be omitted: {slug}"
    assert "BreadcrumbList" in types, f"Missing breadcrumb schema: {slug}"
    expected_domain = {
        "percentage-calculator": "openstax.org",
        "percentage-difference-calculator": "mathsisfun.org",
        "ratio-calculator": "openstax.org",
        "fraction-calculator": "openstax.org",
        "compound-interest-calculator": "investor.gov",
        "date-calculator": "aa.usno.navy.mil",
    }[slug]
    assert expected_domain in decoded, f"Missing authoritative reference link: {slug}"
    assert any(schema.get("@type") == "WebPage" and expected_domain in " ".join(schema.get("citation", [])) for schema in schemas), f"Missing structured source citations: {slug}"
    page_node = next(schema for schema in schemas if schema.get("@type") == "WebPage")
    assert page_node.get("@id") == f"https://calculateallinone.vercel.app/{slug}/#webpage", f"Missing stable WebPage @id: {slug}"
    assert page_node.get("publisher", {}).get("@id") == "https://calculateallinone.vercel.app/#organization", f"Missing publisher entity link: {slug}"
    assert page_node.get("isPartOf", {}).get("@id") == "https://calculateallinone.vercel.app/#website", f"Missing WebSite entity link: {slug}"
    assert page_node.get("breadcrumb", {}).get("@id") == f"https://calculateallinone.vercel.app/{slug}/#breadcrumb", f"Missing linked breadcrumb entity: {slug}"
    breadcrumb_nodes = [schema for schema in schemas if schema.get("@type") == "BreadcrumbList"]
    assert len(breadcrumb_nodes) == 1, f"Expected exactly one BreadcrumbList entity: {slug}"
    assert breadcrumb_nodes[0].get("@id") == page_node["breadcrumb"]["@id"], (
        f"WebPage breadcrumb reference must resolve to the emitted BreadcrumbList entity: {slug}"
    )
    if slug == "percentage-calculator":
        assert page_node.get("dateModified") == "2026-12-08", "Percentage WebPage schema must use its verified substantive update date"

percentage_html = (ROOT / "percentage-calculator" / "index.html").read_text(encoding="utf-8")
assert 'href="https://ibcc.edu.pk/faqs/new-grading-system-of-ssc-hssc-faqs/"' in percentage_html, "Missing official IBCC grading-policy reference"
percentage_scripts = re.findall(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>', percentage_html, re.S)
percentage_schemas = [json.loads(item) for item in percentage_scripts]
assert any(schema.get("@type") == "WebPage"
           and schema.get("dateModified") == "2026-12-08"
           and "ibcc.edu.pk" in " ".join(schema.get("citation", []))
           for schema in percentage_schemas), "Missing verified IBCC source and 2026-12-08 date in percentage page-level schema"

for value in (r'value=["\']of["\']', r'value=["\']share["\']', r'value=["\']change["\']', r'id=["\']percentage-mode["\']'):
    assert re.search(value, percentage_html), f"Missing percentage mode control: {value}"

about_html = (ROOT / "about" / "index.html").read_text(encoding="utf-8")
for href in (
    "/compound-interest-calculator/",
    "/date-calculator/",
    "/percentage-calculator/",
    "/percentage-difference-calculator/",
    "/fraction-calculator/",
):
    assert f'href="{href}"' in about_html, f"Missing About-page link: {href}"

print("Extra calculator content, metadata, breadcrumb, schema, mode and About-page link checks: PASS")
