#!/usr/bin/env python3
"""Validate exactly one canonical link without making a network request."""
from html.parser import HTMLParser
import sys


class CanonicalParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() != "link":
            return
        values = dict(attrs)
        if "canonical" in values.get("rel", "").lower().split():
            self.urls.append(values.get("href"))


def main():
    if len(sys.argv) != 2 or not sys.argv[1]:
        print("Usage: verify-canonical.py EXPECTED_URL", file=sys.stderr)
        return 2

    expected = sys.argv[1]
    parser = CanonicalParser()
    parser.feed(sys.stdin.read())
    if parser.urls != [expected]:
        print(
            f"Canonical mismatch: expected exactly [{expected!r}], got {parser.urls!r}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
