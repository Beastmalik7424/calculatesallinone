"""Layout fingerprint for the four calculator pages. Portable: paths are relative to the repository root.
Baseline: tests/fixtures/layout-fingerprint.json (generated from main d57462d and committed).
Requires a built public/ directory (run npm run build first)."""
import hashlib, json, os, sys
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASELINE = os.path.join(ROOT, "tests", "fixtures", "layout-fingerprint.json")

class Controls(HTMLParser):
    def __init__(self):
        super().__init__(); self.items = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag in ("input", "select", "textarea", "button", "output") or d.get("id"):
            self.items.append([tag, d.get("id", ""), d.get("name", ""), d.get("type", ""),
                               " ".join(sorted((d.get("class") or "").split()))])

def fingerprint(slug):
    path = os.path.join(ROOT, "public", slug, "index.html")
    if not os.path.exists(path):
        raise FileNotFoundError(f"{path} missing; run npm run build first")
    parser = Controls()
    with open(path, encoding="utf-8") as fh:
        parser.feed(fh.read())
    items = [i for i in parser.items if i[0] in ("input", "select", "textarea", "button", "output") or i[1]]
    digest = hashlib.sha256(json.dumps(items, ensure_ascii=False).encode("utf-8")).hexdigest()[:16]
    return len(items), digest

def main():
    with open(BASELINE, encoding="utf-8") as fh:
        baseline = json.load(fh)
    failures = 0
    for slug, expected in baseline.items():
        count, digest = fingerprint(slug)
        ok = digest == expected["fingerprint"] and count == expected["controls_found"]
        failures += 0 if ok else 1
        print(f"{slug} controls={count} fingerprint={digest} {'MATCH' if ok else 'CHANGED'}")
    print(f"layout fingerprint failures: {failures}")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
