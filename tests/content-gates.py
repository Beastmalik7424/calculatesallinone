#!/usr/bin/env python3
"""Verify useful, checkable examples on existing calculator pages.

This deliberately checks examples and transparent assumptions, not a minimum
word count. Google does not prescribe a preferred page length.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path("public")
CASES = {
    "query-calculator": [
        "How many hours are in 2 weeks?",
        "How many minutes are in 3 days?",
        "What are 115 months in years and days?",
        "How many days are in 80 years?",
        "How many years are in 2,555 days?",
        "How many days are in 30 years?",
        "How many days are in 5 years?",
        "5 years is how many days?",
        "How many days is 10 years?",
        "How many days are in 6 years and 10 months?",
        "How many days is 8 and a half years?",
        "How many hours are in 3 weeks?",
        "Examples: “How many days are in 5 years?”, “5 years is how many days?”",
        "2 weeks = 336 hours",
        "3 days = 4,320 minutes",
        "To check a fixed-unit result, reverse the conversion.",
        "How many years and days are in 115 months?",
        "115 months = 9 years and 7 months",
        "80 years ≈ 29,219.4 days",
        "1 year = 8,765.82 hours",
        "mean Gregorian year of 365.2425 days",
        "Pakistan independence date",
        "14 August 1947",
        "For a date-specific result, exact calendar days require a start date and end date",
    ],
    "stopwatch": [
        "An elapsed interval of 83 seconds equals 1 minute and 23 seconds.",
        "An elapsed interval of 3,725 seconds equals 1 hour, 2 minutes and 5 seconds.",
    ],
    "calorie-calculator": [
        "resting energy expenditure (REE)",
        "1,648.75 kcal/day REE",
        "1,978.5 kcal/day",
        "498 healthy adults aged 19–78",
        "activity multipliers are consumer estimates",
        "has not been medically reviewed",
        "REE is not a universal minimum safe calorie intake",
        "does not implement the NIDDK dynamic weight-change model",
    ],
    "ratio-calculator": [
        "10:15",
        "2:3",
        "1.5:2.5",
        "A:B = C:D",
        "cross multiplication",
        "up to six decimal places",
    ],
    "years-to-days-calculator": [
        "10 years = 3,652.425 days",
        "19 years = 6,939.6075 days",
        "For exact calendar dates, this calculator counts whole calendar days between anniversaries.",
        "29 10,585 10,592.25 10,592.0325",
        "6 2,190 2,191.5 2,191.455",
        "15 5,475 5,478.75 5,478.6375",
        "25 9,125 9,131.25 9,131.0625",
        "29 10,585 10,592.25 10,592.0325",
        "30 10,950 10,957.5 10,957.275",
        "1,009 days is 2.76438356 years using a 365-day year, 2.76249144 years using the 365.25-day Julian average, or 2.76254817 years",
        "365.25-day Julian average",
        "1,068 2.9260 2.9240 2.9241",
        "1,188 3.2548 3.2526 3.2526",
        "1,297 3.5534 3.5510 3.5511",
        "2,600 7.1233 7.1184 7.1186",
        "How many years and months are in 1,188 days?",
        "3 years, 3 average months and 0.96 days",
        "1.5 547.5 547.875 547.86375",
        "Worked reference: days to years",
        "724 1.9836 1.9822 1.9822",
        "1,145 3.1370 3.1348 3.1349",
        "1,476 4.0438 4.0411 4.0412",
        "2,436 6.6740 6.6694 6.6695",
        "7,200 19.7260 19.7125 19.7129",
        "27,375 75.0000 74.9487 74.9502",
        "28,000 76.7123 76.6598 76.6614",
        "42,069 115.2575 115.1786 115.1810",
    ],
}

def visible_text(path):
    source = path.read_text(encoding="utf-8")
    source = re.sub(r"(?is)<(script|style|nav)\b.*?</\1>", " ", source)
    source = re.sub(r"<[^>]+>", " ", source)
    return re.sub(r"\s+", " ", html.unescape(source)).strip()

HOW_TO_USE_HEADINGS = {
    "age-calculator": "How to use the age calculator",
    "calorie-calculator": "How to use the adult calorie calculator",
    "compound-interest-calculator": "How to use this compound interest calculator",
    "date-calculator": "How to use the date difference calculator",
    "discount-calculator": "How to use the discount calculator",
    "emi-calculator": "How to use the EMI calculator",
    "fraction-calculator": "How to use the fraction calculator",
    "percentage-difference-calculator": "How to use the percentage difference calculator",
    "profit-loss-calculator": "How to use the profit and loss calculator",
    "query-calculator": "How to use the query calculator",
    "ratio-calculator": "How to use the ratio calculator",
    "unit-converter": "How to use this unit converter",
    "zakat-calculator": "How to use the Zakat calculator",
}

def main():
    failures = []
    for slug, expected_phrases in CASES.items():
        path = ROOT / slug / "index.html"
        if not path.is_file():
            failures.append(f"/{slug}/ was not generated")
            continue
        text = visible_text(path)
        for phrase in expected_phrases:
            if phrase not in text:
                failures.append(f"/{slug}/ is missing worked example: {phrase}")
        if "OWNER TO PROVIDE" in text or "REQUIRES OWNER OR COUNSEL REVIEW" in text:
            failures.append(f"/{slug}/ contains an unresolved legal placeholder")
    # Regression: the generated Query Calculator meta description must match its supported scope.
    query_path = ROOT / "query-calculator" / "index.html"
    if not query_path.is_file():
        failures.append("/query-calculator/ was not generated for the meta-description check")
    else:
        query_html = query_path.read_text(encoding="utf-8")
        meta_match = re.search(r'<meta name="description" content="([^"]*)"', query_html)
        expected_description = "Convert years, months, weeks and hours, calculate Gregorian age, and solve simple arithmetic in plain language. See supported methods and limits."
        actual_description = html.unescape(meta_match.group(1)) if meta_match else ""
        if actual_description != expected_description:
            failures.append("/query-calculator/ meta description does not match its supported intent")
    home_path = ROOT / "index.html"
    if not home_path.is_file():
        failures.append("Homepage / was not generated")
    else:
        home_text = visible_text(home_path)
        for phrase in [
            "Free Online Calculators",
            "Free online calculators for adult BMI, Zakat, EMI, profit and loss, dates, unit conversion and a Tasbih counter. Clear formulas, browser-based results and no sign-up.",
            "Browse all free calculators",
        ]:
            if phrase not in home_text:
                failures.append("Homepage is missing the verified answer-first summary: " + phrase)
    # Regression: the Health hub may discuss published DRI reference material,
    # but must never imply that this site implements pregnancy/breastfeeding estimates.
    health_path = ROOT / "health" / "index.html"
    calorie_path = ROOT / "calorie-calculator" / "index.html"
    if not health_path.is_file():
        failures.append("/health/ was not generated for the calorie-scope consistency check")
    else:
        health_text = visible_text(health_path)
        if "Separate National Academies DRI 2023 reference estimates are published for pregnancy and breastfeeding for adults aged 19 and older" not in health_text:
            failures.append("/health/ must identify DRI values as published reference estimates, not a site calculator feature")
        if "this calculator does not implement those categories." not in health_text:
            failures.append("/health/ must distinguish external DRI reference categories from implemented calculator logic")
        for stale_claim in (
            "The separate pregnancy and breastfeeding path uses the National Academies DRI 2023 activity categories.",
            "The pregnancy and breastfeeding path uses the DRI activity categories",
            "the calculator shows separate estimates",
            "The calorie tool offers a separate pregnancy and breastfeeding path",
            "plus separate National Academies DRI 2023 pregnancy and breastfeeding reference estimates",
            "Pregnancy and breastfeeding use a separate National Academies DRI 2023 life-stage path",
            "The tool displays separate pregnancy and breastfeeding estimates",
        ):
            if stale_claim in health_text:
                failures.append("/health/ still claims the site calculates pregnancy/breastfeeding estimates: " + stale_claim)
        if "The original Mifflin–St Jeor study included 498 healthy adults aged 19–78" not in health_text:
            failures.append("/health/ must distinguish the calculator's 18+ input eligibility from the original equation study's 19–78 sample")
        if "The calorie tool offers Mifflin–St Jeor, Revised Harris–Benedict and Katch–McArdle" not in health_text:
            failures.append("/health/ must describe all three standard adult calorie formula choices")
        if "Estimate adult maintenance calories with Mifflin–St Jeor, Revised Harris–Benedict or Katch–McArdle. Compare assumptions and TDEE. Results are estimates, not medical advice." not in health_text:
            failures.append("/health/ calculator card description must match the live three-formula calculator")
    if not calorie_path.is_file():
        failures.append("/calorie-calculator/ was not generated for the Health hub consistency check")
    else:
        calorie_text = visible_text(calorie_path)
        if "For adults aged 18 or older only" not in calorie_text or "does not estimate energy needs for those life stages" not in calorie_text:
            failures.append("/calorie-calculator/ must clearly state its adult-only scope and exclude pregnancy/breastfeeding estimates")
        if "separate National Academies 2023 Dietary Reference Intakes for Energy method" in calorie_text:
            failures.append("/calorie-calculator/ must not imply that it implements a separate pregnancy/breastfeeding calculation")

    # Each major calculator must explain its actual controls in a distinct usage section.
    for slug, heading in HOW_TO_USE_HEADINGS.items():
        path = ROOT / slug / "index.html"
        if not path.is_file():
            failures.append(f"/{slug}/ was not generated for the usage-guidance check")
            continue
        if heading not in visible_text(path):
            failures.append(f"/{slug}/ is missing its task-specific usage section: {heading}")

    # Repository discovery documents must match the live adult-only calculator scope.
    for name in ("README.md", "llms.txt"):
        document = (ROOT.parent / name).read_text(encoding="utf-8")
        if "does not calculate pregnancy or breastfeeding energy needs" not in document:
            failures.append(f"{name} must state that the adult calorie calculator excludes pregnancy and breastfeeding estimates")
        if re.search(r"pregnancy and breastfeeding use a separate|pregnancy and breastfeeding energy needs.*separate", document, re.I):
            failures.append(f"{name} incorrectly claims the adult calorie calculator implements a separate pregnancy/breastfeeding method")

    if failures:
        for failure in failures:
            print("FAIL:", failure)
        return 1
    print("PASS: query, stopwatch, ratio and years-to-days worked examples are present and checkable")
    print("PASS: no unresolved legal placeholders in the checked calculator pages")
    return 0

if __name__ == "__main__":
    sys.exit(main())
