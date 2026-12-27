# Integration test on the built site.
# 1) Indexable pages must allow full snippets (max-snippet:-1) and must not block snippets with nosnippet or a numeric max-snippet.
#    AI answer engines and Google features extract snippets from these directives.
# 2) Key answers on the highest-intent pages must be in the raw HTML, so crawlers that do not run JavaScript still read them.
import html as html_lib
import os
import re
import sys

sitemap = open("public/sitemap.xml", encoding="utf-8").read()
urls = re.findall(r"<loc>https://calculateallinone\.malikadeelbhatti\.workers\.dev(/[^<]*)</loc>", sitemap)
fails = []

for u in urls:
    f = os.path.join("public", u.strip("/"), "index.html") if u != "/" else "public/index.html"
    s = open(f, encoding="utf-8").read()
    m = re.search(r'<meta name="robots" content="([^"]*)"', s)
    directives = [d.strip().lower() for d in (m.group(1).split(",") if m else [])]
    if "nosnippet" in directives:
        fails.append(f"{u}: nosnippet blocks AI and search snippets")
    for d in directives:
        mm = re.fullmatch(r"max-snippet:(-?\d+)", d)
        if mm and mm.group(1) != "-1":
            fails.append(f"{u}: {d} limits snippet length")
    if m is None or not any(d.startswith("max-snippet") for d in directives):
        fails.append(f"{u}: no max-snippet directive (full snippets not explicitly allowed)")

RAW_ANSWERS = {
    "/years-to-days-calculator/": ["How many days are in 20 years?", "3,652.425"],
    "/tasbih-counter/": ["Count one", "SubhanAllah", "Lifetime counted total"],
    "/zakat-calculator/": ["Zakat"],
    "/age-calculator/": ["age"],
    "/bmi-calculator/": ["BMI"],
}
for u, phrases in RAW_ANSWERS.items():
    f = os.path.join("public", u.strip("/"), "index.html")
    s = open(f, encoding="utf-8").read()
    raw = html_lib.unescape(s)
    for p in phrases:
        if p not in raw:
            fails.append(f"{u}: key phrase missing from raw HTML: {p!r}")

print("pages checked:", len(urls))
print("FAILURES:", len(fails))
for f in fails:
    print(" ", f)
sys.exit(1 if fails else 0)
