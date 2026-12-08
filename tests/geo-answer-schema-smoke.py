from pathlib import Path
import json, re
from html import unescape
ROOT = Path("public")
PAGES = {
 "percentage-calculator": ("What is 25% of 200?", "50"),
 "percentage-difference-calculator": ("percentage difference between 40 and 60", "40%"),
 "ratio-calculator": ("10:15 simplifies to 2:3", "150"),
 "fraction-calculator": ("One half plus one third", "5/6"),
 "compound-interest-calculator": ("1,000 at a 10% nominal annual rate", "1,102.50"),
 "date-calculator": ("28 February 2024", "2 elapsed days"),
}
for slug, (phrase, result) in PAGES.items():
 source = (ROOT / slug / "index.html").read_text(encoding="utf-8")
 assert source.count('id="geo-quick-answer"') == 1, f"Missing/duplicate answer: {slug}"
 block = re.search(r'<section[^>]*id="geo-quick-answer"[^>]*>(.*?)</section>', source, re.S)
 assert block, f"Cannot parse answer block: {slug}"
 visible = unescape(re.sub(r"<[^>]+>", " ", block.group(1)))
 assert "Quick answer" in visible and phrase.lower() in visible.lower() and result.lower() in visible.lower(), f"Visible answer mismatch: {slug}"
 scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', source, re.S)
 nodes = [json.loads(raw) for raw in scripts]
 page = next((node for node in nodes if node.get("@type") == "WebPage"), None)
 assert page and phrase.lower() in page.get("abstract", "").lower(), f"WebPage abstract mismatch: {slug}"
 assert page.get("about", {}).get("@type") == "Thing" and page["about"].get("name"), f"WebPage about missing: {slug}"
 assert not any(node.get("@type") == "WebApplication" for node in nodes), f"Unexpected SoftwareApplication node: {slug}"
print("GEO answer blocks and WebPage abstract/about schema: PASS (6 pages)")
