#!/usr/bin/env python3
"""Guard official NIST Handbook 44 references in generated output."""
from pathlib import Path

OFFICIAL = "https://www.nist.gov/publications/nist-handbook-44-specifications-tolerances-and-other-technical-requirements-weighing-18"
OLD_DOI = "https://doi.org/10.6028/NIST.HB.44-2026"
OLD_PDF = "https://nvlpubs.nist.gov/nistpubs/hb/2026/NIST.HB.44-2026.pdf"

math_html = Path("public/math/index.html").read_text(encoding="utf-8")
unit_html = Path("public/unit-converter/index.html").read_text(encoding="utf-8")
assert math_html.count(OFFICIAL) >= 2, "Math hub must use the official NIST publication page for both Handbook 44 references"
assert OLD_DOI not in math_html, "Math hub must not expose the DOI URL that failed live verification"
assert OFFICIAL in unit_html, "Unit Converter must use the official NIST publication page"
assert OLD_PDF not in unit_html, "Unit Converter must not expose the stale direct PDF URL"
print("PASS: generated Math and Unit Converter pages use the official NIST Handbook 44 publication page")
