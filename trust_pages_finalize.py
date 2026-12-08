#!/usr/bin/env python3
"""Apply the Contact-page copy override after static page generation.

The legacy static-page template contains three paragraphs that repeat the
maintainer's detailed CONTACT_EXTRA guidance and one inaccurate description
of what the site receives. Remove only those exact generated paragraphs.
All canonical, robots, schema, navigation and calculator markup stays intact.
"""
from html import unescape
from pathlib import Path
import re

CONTACT_PAGE = Path("public/contact/index.html")
DUPLICATE_PARAGRAPHS = (
    "To report a calculation error, include the calculator name, page URL, exact input values, displayed result, expected result and steps to reproduce the issue. For date or time calculations, include the date format and time zone if relevant.",
    "Do not email passwords, payment card numbers, bank details, medical records or other sensitive personal information. Calculator entries remain in your browser. We only receive details you choose to include in your message.",
    "For formula methods, read the calculation methodology. For the correction process, read the editorial policy. For data handling, read the privacy policy.",
)


def paragraph_text(markup):
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", markup)).split())


def main():
    if not CONTACT_PAGE.is_file():
        raise SystemExit("Generated Contact page is missing: " + str(CONTACT_PAGE))

    page = CONTACT_PAGE.read_text(encoding="utf-8")
    for expected in DUPLICATE_PARAGRAPHS:
        matches = [
            match for match in re.finditer(r"<p\\b[^>]*>.*?</p>", page, re.I | re.S)
            if expected in paragraph_text(match.group(0))
        ]
        if len(matches) != 1:
            raise SystemExit(
                "Expected exactly one legacy Contact paragraph for safe removal; "
                f"found {len(matches)} for: {expected[:90]}"
            )
        match = matches[0]
        page = page[:match.start()] + page[match.end():]

    CONTACT_PAGE.write_text(page, encoding="utf-8")
    print("Contact page copy finalized: removed 3 duplicate/contradictory paragraphs")


if __name__ == "__main__":
    main()
