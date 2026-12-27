"""Exact hreflang reciprocity for built pages. Reads public/<slug>/index.html with html.parser.
Rule: a page's self-declared alternate (href equal to its own URL) defines its language. Every alternate
it lists must point to a built page whose alternate list contains the source URL under the source language.
"""
import os, sys
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = "https://calculateallinone.malikadeelbhatti.workers.dev"
SLUGS = ["tasbih-counter", "stopwatch", "years-to-days-calculator", "query-calculator"]

class Alternates(HTMLParser):
    def __init__(self):
        super().__init__(); self.links = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "link" and d.get("rel") == "alternate" and d.get("hreflang") and d.get("href"):
            self.links.append((d["hreflang"], d["href"]))

def alternates_of(url):
    slug = url.replace(BASE, "").strip("/")
    path = os.path.join(ROOT, "public", slug, "index.html") if slug else os.path.join(ROOT, "public", "index.html")
    if not os.path.exists(path):
        return None
    parser = Alternates()
    with open(path, encoding="utf-8") as fh:
        parser.feed(fh.read())
    return parser.links

failures = []
checked = 0
for slug in SLUGS:
    src = f"{BASE}/{slug}/"
    links = alternates_of(src)
    if links is None:
        failures.append(f"{slug}: built page missing"); continue
    own = [lang for lang, href in links if href == src]
    if not own:
        if links:
            failures.append(f"{slug}: has alternates but no self-declared language")
        else:
            print(f"{slug}: no alternates (single-language page), nothing to reciprocate")
        continue
    own_lang = own[0]
    for lang, href in links:
        if href == src or lang == "x-default":
            continue
        checked += 1
        target = alternates_of(href)
        if target is None:
            failures.append(f"{slug}: {lang} target {href} not built"); continue
        if (own_lang, src) not in [(l, h) for l, h in target]:
            failures.append(f"{slug}: {lang} target {href} does not link back as {own_lang} -> {src}")
print(f"reciprocal pairs checked: {checked}")
print(f"hreflang failures: {len(failures)}")
for f in failures: print("  " + f)
sys.exit(1 if failures else 0)
