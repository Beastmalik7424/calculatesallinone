#!/usr/bin/env python3
"""Ensure the ownership proof file is emitted into Vercel's static output."""
from pathlib import Path

PROOF = Path("public/.well-known/agent-tools-exposure.txt")
EXPECTED = "8ddbd6294a5606fecdcad41a0eeaa4f2"

assert PROOF.is_file(), "build.py must emit the .well-known ownership proof file"
assert PROOF.read_text(encoding="utf-8").strip() == EXPECTED, "ownership proof token must match the requested value"
print("PASS: ownership proof file is generated with the exact challenge token")
