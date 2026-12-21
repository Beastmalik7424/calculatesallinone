#!/usr/bin/env python3
"""Regression contract for the approved keyword-gap content additions."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "zakat-calculator": [
        "Pakistan's 2026 bank-deduction Nisab",
        "Rs 503,529",
        "This statutory threshold applies to specified bank accounts",
        "It is not a universal personal religious Nisab",
        "State Bank of Pakistan",
    ],
    "compound-interest-calculator": [
        "Compound interest formula and worked example",
        "A = P × (1 + r/n)^(n×t)",
        "PKR 10,000",
        "PKR 10,616.78",
    ],
    "date-calculator": [
        "Date difference: elapsed days and inclusive counting",
        "elapsed days",
    ],
    "calorie-calculator": [
        "Maintenance calories: what the estimate means",
        "Mifflin–St Jeor",
    ],
    "standard-calculator": [
        "Multiplication, division and explicit grouping",
        "18 ÷ 3 × 2 = 12",
        "2 × (3 + 4), not 2(3 + 4)",
        "Worked percentage examples",
        "200 × 15% = 30",
        "200 − (200 × 15%) = 170",
        "Choose Standard or Scientific Mode",
        "Pressing √ evaluates the current expression and replaces it with its square root.",
        "Degrees and radians for trigonometry",
        "In DEG mode, sin(30) = 0.5.",
        "In RAD mode, sin(π ÷ 6) = 0.5 because",
        "Powers, roots, logarithms and constants",
        "Memory and the previous answer",
        "M+ stores the evaluated expression in memory and replaces the previously stored value.",
        "Statistics and integer functions",
        "mean(1, 2, 3) = 2",
        "nCr(5, 2) = 10",
        "stdevp(2, 4) = 1",
        "stdev and var calculate sample standard deviation and variance and require at least two values.",
        "nCr and nPr require non-negative whole numbers",
        "absolute values no greater than 1,000,000,000",
        "Division by zero displays Cannot divide by zero.",
        "JavaScript Number floating-point arithmetic",
        "Press Enter or = to evaluate",
        "The Standard Mode percent key divides the last number entered by 100.",
        "Scientific Mode treats % as a postfix percentage operator",
        "Factorial accepts non-negative whole numbers up to 170.",
        "Scientific Mode automatically closes unmatched opening parentheses when = is pressed",
        "Switching modes clears the current expression",
    ],
}

for slug, required in CASES.items():
    page = ROOT / "public" / slug / "index.html"
    if not page.is_file():
        raise SystemExit(f"Missing generated page: {page}")
    html = page.read_text(encoding="utf-8")
    for phrase in required:
        if phrase not in html:
            raise SystemExit(f"Missing keyword-gap content on /{slug}/: {phrase}")
    if slug == "standard-calculator":
        assert "How to use the online standard and scientific calculator" not in html, "Generic calculator introduction must not duplicate the feature guide"
        assert "Scientific calculator functions and angle modes" not in html, "Generic scientific-mode section must not duplicate the detailed angle guide"
        assert "Sources</h2>" not in html, "Do not label a self-referential method note as an external source"

    unique_sections = {
        "compound-interest-calculator": ["Compound interest formula and worked example"],
        "date-calculator": ["Date difference: elapsed days and inclusive counting"],
        "calorie-calculator": ["Maintenance calories: what the estimate means"],
        "standard-calculator": [
            "Choose Standard or Scientific Mode",
            "Degrees and radians for trigonometry",
            "Powers, roots, logarithms and constants",
            "Memory and the previous answer",
            "Statistics and integer functions",
            "Percentage behavior and common errors",
            "Precision and result display",
            "Keyboard shortcuts and calculation history",
        ],
    }.get(slug, [])
    for heading in unique_sections:
        occurrences = html.count(heading)
        if occurrences != 1:
            raise SystemExit(f"Expected one visible section on /{slug}/, found {occurrences}: {heading}")

bmi_html = (ROOT / "public" / "bmi-calculator" / "index.html").read_text(encoding="utf-8")
if bmi_html.count("BMI formula and unit conversions") != 1:
    raise SystemExit("BMI page must keep one complete formula and unit-conversion section")
if "BMI formula: metric and imperial examples" in bmi_html:
    raise SystemExit("BMI page must not repeat its formula and worked-example guide")
for phrase in ("Metric formula: BMI = weight in kilograms", "U.S. customary formula: BMI = 703", "22.8571 kg/m²"):
    if phrase not in bmi_html:
        raise SystemExit(f"BMI page lost canonical formula guidance: {phrase}")

URDU_CASES = {
    "zakat-calculator": [
        "Roman Urdu mein aam sawalat",
        "Pakistan mein 2026 bank Zakat deduction ka Nisab kitna tha?",
        "Zakat ka hisab kaise nikalen?",
    ],
    "bmi-calculator": [
        "Roman Urdu mein aam sawalat",
        "BMI kaise nikalte hain?",
        "BMI ka normal range kya hai?",
    ],
}
for slug, required in URDU_CASES.items():
    page = ROOT / "public" / "ur" / slug / "index.html"
    if not page.is_file():
        raise SystemExit(f"Missing generated Urdu page: {page}")
    html = page.read_text(encoding="utf-8")
    for phrase in required:
        if phrase not in html:
            raise SystemExit(f"Missing Roman Urdu FAQ content on /ur/{slug}/: {phrase}")

print("Keyword-gap content contract: PASS")
