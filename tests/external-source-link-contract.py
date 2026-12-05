#!/usr/bin/env python3
"""Guard official NIST Handbook 44 references in generated output."""
from pathlib import Path

OFFICIAL = "https://www.nist.gov/publications/nist-handbook-44-specifications-tolerances-and-other-technical-requirements-weighing-18"
OLD_DOI = "https://doi.org/10.6028/NIST.HB.44-2026"
OLD_PDF = "https://nvlpubs.nist.gov/nistpubs/hb/2026/NIST.HB.44-2026.pdf"
SBP_OFFICIAL = "https://www.sbp.org.pk/circulars/bprd-circular-letter-no-03-of-2026"
SBP_OLD = "https://www.sbp.org.pk/assets/documents/circulars/CL3-Notification_%282%29.pdf"
SBP_MISDIRECTED_PDF = "https://www.sbp.org.pk/assets/document/bprd/2026/CL3-Notification.pdf"
SINDH_OFFICIAL = "https://www.sindhlaws.gov.pk/Setup/Publications_SindhCode/PUB-16-000006.pdf"
SINDH_OLD = "https://sindhlaws.gov.pk/Setup/Publications_SindhCode/PUB-16-000006.pdf"

math_html = Path("public/math/index.html").read_text(encoding="utf-8")
unit_html = Path("public/unit-converter/index.html").read_text(encoding="utf-8")
zakat_html = Path("public/zakat-calculator/index.html").read_text(encoding="utf-8")
assert math_html.count(OFFICIAL) >= 2, "Math hub must use the official NIST publication page for both Handbook 44 references"
assert OLD_DOI not in math_html, "Math hub must not expose the DOI URL that failed live verification"
assert OFFICIAL in unit_html, "Unit Converter must use the official NIST publication page"
assert OLD_PDF not in unit_html, "Unit Converter must not expose the stale direct PDF URL"
assert SBP_OFFICIAL in zakat_html, "Zakat page must link to the current official SBP notification PDF"
assert SBP_OLD not in zakat_html, "Zakat page must not expose the outdated SBP notification PDF URL"
assert SBP_MISDIRECTED_PDF not in zakat_html, "Zakat page must not link to the SBP path that resolves to its homepage"
assert SINDH_OFFICIAL in zakat_html, "Zakat page must link to the reachable official Sindh Government weights and measures gazette"
assert SINDH_OLD not in zakat_html, "Zakat page must not expose the unreachable non-www Sindh Laws URL"
print("PASS: generated Math and Unit Converter pages use the official NIST Handbook 44 publication page")
