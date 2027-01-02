#!/usr/bin/env python3
"""Check date provenance and visible dates in generated HTML."""
import json
import re
import sys
from datetime import date
from pathlib import Path

root = Path("public")
dates = json.loads(Path("content_dates.json").read_text(encoding="utf-8"))
if not isinstance(dates, dict):
    print("FAIL: content_dates.json must be a JSON object")
    sys.exit(1)

failures = []
for route, stamp in dates.items():
    try:
        if date.fromisoformat(stamp).isoformat() != stamp:
            raise ValueError("not canonical YYYY-MM-DD")
    except (TypeError, ValueError) as exc:
        failures.append(f"{route}: invalid date {stamp!r}: {exc}")
        continue
    target = root / route.strip("/") / "index.html"
    if route == "/":
        target = root / "index.html"
    if not target.is_file():
        failures.append(f"{route}: generated page is missing")
        continue
    html = target.read_text(encoding="utf-8")
    expected = f"Last updated: {stamp}"
    if html.count(expected) != 1:
        failures.append(f"{route}: expected exactly one visible '{expected}'")

for page in root.rglob("index.html"):
    route = "/" if page == root / "index.html" else "/" + page.parent.relative_to(root).as_posix() + "/"
    html = page.read_text(encoding="utf-8")
    if route not in dates and re.search(r"Last updated:\\s*\\d{4}-\\d{2}-\\d{2}", html):
        failures.append(f"{route}: visible update date has no content_dates.json provenance")

if failures:
    for failure in failures:
        print("FAIL:", failure)
    sys.exit(1)
print(f"PASS: {len(dates)} provenance-backed visible update dates; no untracked dates")
