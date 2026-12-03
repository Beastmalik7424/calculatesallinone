#!/usr/bin/env python3
"""Require the current official NIST publication landing page in generated math content."""
from pathlib import Path

html = Path("public/math/index.html").read_text(encoding="utf-8")
official = "https://www.nist.gov/publications/nist-handbook-44-specifications-tolerances-and-other-technical-requirements-weighing-18"
assert html.count(official) >= 2, "Math hub must use the official NIST publication landing page for both Handbook 44 references"
assert "https://doi.org/10.6028/NIST.HB.44-2026" not in html, "Do not use the DOI URL that the link checker reports as HTTP 404"
unit_html = Path("public/unit-converter/index.html").read_text(encoding="utf-8")
assert official in unit_html, "Unit Converter must use the official NIST publication landing page"
assert "https://nvlpubs.nist.gov/nistpubs/hb/2026/NIST.HB.44-2026.pdf" not in unit_html, "Avoid the stale direct PDF URL that returns 404"
print("PASS: all NIST Handbook 44 references use the official NIST publication page")
