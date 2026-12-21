import json
import re
from pathlib import Path

ROOT = Path("public")
FORBIDDEN = {"FAQPage", "HowTo"}


def visit(node, path):
    if isinstance(node, list):
        for item in node:
            visit(item, path)
    elif isinstance(node, dict):
        schema_type = node.get("@type")
        types = set(schema_type) if isinstance(schema_type, list) else {schema_type}
        forbidden = types & FORBIDDEN
        assert not forbidden, f"{path} publishes disallowed rich-result schema: {sorted(forbidden)}"
        if "@graph" in node:
            visit(node["@graph"], path)


def main():
    pages = sorted(ROOT.rglob("*.html"))
    assert pages, "No generated HTML pages found"
    for path in pages:
        raw = path.read_text(encoding="utf-8")
        blocks = re.findall(r'<script[^>]*application/ld[+]json[^>]*>(.*?)</script>', raw, re.S | re.I)
        for block in blocks:
            try:
                visit(json.loads(block), str(path))
            except json.JSONDecodeError as error:
                raise AssertionError(f"Invalid JSON-LD in {path}: {error}") from error
    print(f"PASS: no FAQPage or HowTo structured data in {len(pages)} generated HTML files")


if __name__ == "__main__":
    main()
