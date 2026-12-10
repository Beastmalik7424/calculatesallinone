import re, sys
# Current built descriptions must satisfy: unique per page, 120 to 160 characters, primary intent term present.
PAGES = {
 "tasbih-counter": "Tasbih calculator",
 "stopwatch": "stopwatch",
 "years-to-days-calculator": "days",
 "query-calculator": "Query",
}
fails=[]; lengths={}; descs={}
for slug, term in PAGES.items():
    html = open(f"public/{slug}/index.html", encoding="utf-8").read()
    m = re.search(r'<meta name="description" content="([^"]*)"', html)
    if not m: fails.append(f"{slug}: missing meta description"); continue
    d = m.group(1); descs[slug]=d; lengths[slug]=len(d)
    if not (120 <= len(d) <= 160): fails.append(f"{slug}: length {len(d)} outside 120-160")
    if term.lower() not in d.lower(): fails.append(f"{slug}: intent term '{term}' missing")
if len(set(descs.values())) != len(descs): fails.append("duplicate descriptions across the four pages")
print("lengths:", lengths)
print("FAILURES:", len(fails)); [print(" ", f) for f in fails]
sys.exit(1 if fails else 0)
