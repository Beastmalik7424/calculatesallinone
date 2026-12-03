#!/usr/bin/env python3
"""Keep the unit-conversion reference on the direct official NIST publication page."""
from pathlib import Path

html = Path("public/math/index.html").read_text(encoding="utf-8")
official = "https://www.nist.gov/publications/nist-handbook-44-specifications-tolerances-and-other-technical-requirements-weighing-18"
assert html.count(official) >= 2, "Math hub must link both NIST Handbook 44 references to the official NIST landing page"
assert "https://doi.org/10.6028/NIST.HB.44-2026" not in html, "Avoid the DOI redirect that independent link crawlers report as HTTP 404"
print("PASS: NIST Handbook 44 references use the direct official NIST publication page")
