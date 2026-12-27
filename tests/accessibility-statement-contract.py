from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public"
statement_path = OUT / "accessibility" / "index.html"
assert statement_path.is_file(), "Generated /accessibility/ page is missing"
statement = statement_path.read_text(encoding="utf-8")
assert "Accessibility Statement" in statement
assert re.search(r"do not currently claim that this website fully conforms to WCAG 2\.2 AA", statement, re.I)
assert re.search(r"not been independently certified", statement, re.I)
assert 'href="mailto:' in statement, "Accessibility statement must expose a real contact email link"
assert "automated" in statement.lower() and "manual" in statement.lower()
assert "limitations" in statement.lower() or "may still present barriers" in statement.lower()

for relative in (
    "index.html",
    "contact/index.html",
    "calorie-calculator/index.html",
    "zakat-calculator/index.html",
    "bmi-calculator/index.html",
    "ur/index.html",
):
    page = OUT / relative
    assert page.is_file(), f"Expected generated page is missing: {relative}"
    html = page.read_text(encoding="utf-8")
    assert 'href="/accessibility/"' in html, f"{relative} is missing the footer Accessibility Statement link"

sitemap = (OUT / "sitemap.xml").read_text(encoding="utf-8")
assert "https://calculateallinone.malikadeelbhatti.workers.dev/accessibility/" in sitemap
print("PASS: accessibility statement page, honest status, contact method, footer links and sitemap entry are generated.")
