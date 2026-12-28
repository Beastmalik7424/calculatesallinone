import json, re, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public"
cfg = json.loads((ROOT / "cloudflare-site.json").read_text(encoding="utf-8"))
skipped = []
header_out = []
for rule in cfg.get("headers", []):
    src = rule["source"]
    if "missing" in rule:
        skipped.append("headers " + src + ": missing-query condition not expressible")
        continue
    if "has" in rule:
        skipped.append("headers " + src + ": has-query condition dropped, exact path kept")
    if src == "/(.*)":
        src = "/*"
    header_out.append(src)
    for h in rule["headers"]:
        header_out.append("  " + h["key"] + ": " + h["value"])
redirect_out = []
for r in cfg.get("routes", []):
    src = r.get("src", "")
    loc = (r.get("headers") or {}).get("Location")
    if loc is None:
        skipped.append("routes " + src + ": no Location header")
        continue
    m = re.fullmatch(r"\^(.+)\$", src)
    if not m or "(" in m.group(1) or "*" in m.group(1):
        skipped.append("routes " + src + ": regex not expressible in _redirects")
        continue
    body = m.group(1).replace("\\.", ".")
    variants = [body[:-2], body[:-2] + "/"] if body.endswith("/?") else [body]
    for v in variants:
        redirect_out.append(v + " " + loc + " " + str(r["status"]))
too_long = [l for l in header_out + redirect_out if len(l.encode("utf-8")) > 2000]
if too_long:
    sys.exit("line over 2000 characters: " + too_long[0][:60])
rules = sum(1 for l in header_out if l and not l.startswith(" "))
if rules > 100:
    sys.exit("more than 100 header rules")
if len(redirect_out) > 2000:
    sys.exit("more than 2000 redirects")
OUT.mkdir(exist_ok=True)
(OUT / "_headers").write_text("\n".join(header_out) + "\n", encoding="utf-8")
(OUT / "_redirects").write_text("\n".join(redirect_out) + "\n", encoding="utf-8")
print("header rules:", rules, "redirects:", len(redirect_out))
for s in skipped:
    print("SKIPPED:", s)
