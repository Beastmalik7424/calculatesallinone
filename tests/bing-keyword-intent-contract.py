#!/usr/bin/env python3
"""Regression contract for natural, page-specific Bing keyword targeting.

Checks search intent in metadata and visitor-facing copy without requiring
keyword lists, changing calculator UI, or creating near-duplicate pages.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path("public")
SITE = "https://calculateallinone.vercel.app"

EXPECTED = {
    "/standard-calculator/": {
        "title": "Standard and Scientific Calculator | CalculatesAll",
        "description": "Free basic calculator online for arithmetic, percentages and parentheses. Switch to Scientific Mode for trigonometry, powers, roots, logarithms and statistics.",
        "h1": "Standard Calculator with Scientific Mode",
    },
    "/tasbih-counter/": {
        "title": "Online Tasbih Counter | Dhikr & Tasbeeh",
        "description": "Use a digital Tasbih counter for Dhikr in your browser. Set 33, 99, 100 or a custom target, undo taps and save progress on this device when available.",
        "h1": "Free Online Tasbih Counter",
    },
    "/stopwatch/": {
        "title": "Online Stopwatch | Start, Stop & Reset",
        "description": "Use a digital stopwatch in your browser to measure one elapsed-time interval. Start, stop and reset. It is not a countdown timer.",
        "h1": "Online Stopwatch",
    },
    "/percentage-calculator/": {
        "title": "Percentage Calculator: What Is X% of Y? | CalculatesAll",
        "description": "Use this percent calculator to find a percentage of an amount, compare two numbers or calculate percentage change. Review formulas and worked examples.",
    },
    "/bmi-calculator/": {
        "title": "BMI Calculator Online for Adults | CalculatesAll",
        "description": "Calculate adult BMI online with kg/cm or lb/ft. Review WHO categories and South Asian action points. BMI is a screening measure, not a diagnosis.",
        "h1": "BMI Calculator for Adults",
    },
    "/zakat-calculator/": {
        "title": "Pakistan Zakat Calculator | Hanafi & Sistani Ja'fari",
        "description": "Zakat calculator online for PKR or another currency. Choose Hanafi or Sayyid Sistani's limited Ja'fari trading-goods method.",
        "h1": "Zakat Calculator (Hanafi & Ja'fari)",
    },
}

def fail(message):
    print("FAIL:", message)
    return False

def main():
    failures = []
    titles = []
    for route, expected in EXPECTED.items():
        page = ROOT / route.strip("/") / "index.html"
        if not page.is_file():
            failures.append(f"{route}: generated page is missing")
            continue
        raw = page.read_text(encoding="utf-8")
        title = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
        description = re.search(r'<meta name="description" content="([^"]*)"', raw, re.I)
        h1 = re.search(r"<h1\\b[^>]*>(.*?)</h1>", raw, re.S | re.I)
        actual_title = html.unescape(title.group(1).strip()) if title else ""
        actual_description = html.unescape(description.group(1)) if description else ""
        actual_h1 = re.sub(r"<[^>]+>", " ", h1.group(1)) if h1 else ""
        actual_h1 = re.sub(r"\\s+", " ", html.unescape(actual_h1)).strip()
        titles.append(actual_title)
        if actual_title != expected["title"]:
            failures.append(f"{route}: title mismatch: {actual_title!r}")
        if actual_description != expected["description"]:
            failures.append(f"{route}: description mismatch: {actual_description!r}")
        if len(actual_description) >= 160:
            failures.append(f"{route}: meta description is 160+ characters")
        if "h1" in expected and actual_h1 != expected["h1"]:
            failures.append(f"{route}: H1 mismatch: {actual_h1!r}")
    if len(titles) != len(set(titles)):
        failures.append("Target calculator pages have duplicate title tags")

    tasbih_path = ROOT / "tasbih-counter" / "index.html"
    if tasbih_path.is_file():
        tasbih = tasbih_path.read_text(encoding="utf-8")
        visible = re.sub(r"(?is)<(script|style|nav)\\b.*?</\\1>", " ", tasbih)
        visible = re.sub(r"<[^>]+>", " ", visible)
        visible = re.sub(r"\\s+", " ", html.unescape(visible)).strip()
        if "People searching for" in visible or "calculator tasbih" in visible.lower():
            failures.append("/tasbih-counter/: remove keyword-list wording; explain the actual counting task")
        for required in ("Count one", "Undo", "Reset", "Lifetime counted total", "localStorage"):
            if required not in visible:
                failures.append("/tasbih-counter/: preserve verified behaviour detail " + required)

    stopwatch_path = ROOT / "stopwatch" / "index.html"
    if stopwatch_path.is_file():
        stopwatch = stopwatch_path.read_text(encoding="utf-8")
        if "not a countdown timer" not in html.unescape(stopwatch).lower():
            failures.append("/stopwatch/: distinguish elapsed-time stopwatch from unsupported countdown timer intent")

    if failures:
        for failure in failures:
            print(failure)
        print("BING KEYWORD INTENT CONTRACT: FAIL")
        return 1
    print("BING KEYWORD INTENT CONTRACT: PASS")
    print("Unique page titles, intent-specific descriptions, truthful stopwatch scope and Tasbih visitor-first copy: PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
