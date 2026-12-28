#!/usr/bin/env python3
"""Normalize all generated absolute site URLs to the approved production origin."""
import os
import sys
from pathlib import Path

ROOT = Path(os.environ.get("PUBLIC_ROOT", "public"))
SITE = os.environ.get("SITE_URL", "https://calculators.malikadeelbhatti.workers.dev").rstrip("/")
OLD_HOSTS = (
    "https://calculators.ma.workers.dev",
    "http://calculators.ma.workers.dev",
)

if not ROOT.is_dir():
    raise SystemExit(f"Generated site directory does not exist: {ROOT}")

changed_files = 0
for path in ROOT.rglob("*"):
    if not path.is_file() or path.suffix.lower() not in {
        ".html", ".xml", ".txt", ".json", ".svg", ".webmanifest"
    }:
        continue
    try:
        original = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    updated = original
    for old in OLD_HOSTS:
        updated = updated.replace(old, SITE)
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        changed_files += 1

remaining = []
for path in ROOT.rglob("*"):
    if not path.is_file() or path.suffix.lower() not in {
        ".html", ".xml", ".txt", ".json", ".svg", ".webmanifest"
    }:
        continue
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    if any(old.replace("https://", "").replace("http://", "") in content for old in OLD_HOSTS):
        remaining.append(str(path))

if remaining:
    raise SystemExit("Stale production hostname remains in generated files: " + ", ".join(remaining))

print(f"Production hostname normalized to {SITE}; updated {changed_files} generated files.")
