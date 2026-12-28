#!/usr/bin/env python3
"""Verify all static assets receive one safe day of browser caching."""
import json
import re
from pathlib import Path

config = json.loads(Path("cloudflare-site.json").read_text(encoding="utf-8"))
rules = [rule for rule in config.get("headers", []) if rule.get("source") == "/assets/*"]
assert len(rules) == 1, "Cloudflare site config must define exactly one static asset header rule"
headers = {item.get("key", "").lower(): item.get("value", "") for item in rules[0].get("headers", [])}
cache_control = headers.get("cache-control", "")
match = re.search(r"(?:^|,)\s*max-age=(\d+)(?:,|$)", cache_control, re.I)
assert match, "static assets must declare a numeric Cache-Control max-age"
assert int(match.group(1)) == 86400, "static assets must use a one-day browser cache"
assert "immutable" not in cache_control.lower(), "do not mark query-versioned asset paths immutable in _headers"
assert "has" not in rules[0] and "missing" not in rules[0], "Cloudflare _headers cannot filter query parameters"
print("PASS: static assets have at least one-day browser caching without unsafe immutable caching")
