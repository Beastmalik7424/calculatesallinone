import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "cloudflare-site.json").read_text(encoding="utf-8"))
out = ROOT / "public"
H = (out / "_headers").read_text(encoding="utf-8").splitlines()
R = (out / "_redirects").read_text(encoding="utf-8").splitlines()
csp = [h["value"] for r in cfg["headers"] if r["source"] == "/(.*)" for h in r["headers"] if h["key"] == "Content-Security-Policy"][0]
assert "  Content-Security-Policy: " + csp in H, "CSP must match Cloudflare site config exactly"
assert all(len(l.encode("utf-8")) <= 2000 for l in H), "_headers line over 2000 characters"
assert sum(1 for l in H if l and not l.startswith(" ")) <= 100, "more than 100 header rules"
assert all(len(l.encode("utf-8")) <= 1000 for l in R), "redirect line over 1000 characters"
assert len(R) <= 2000, "more than 2000 redirects"
for want in ["/favicon.ico /assets/favicon.svg 301", "/contact /contact/ 301", "/marketplaces / 301", "/ur/zakat /ur/zakat-calculator/ 301", "/ur/zakat/ /ur/zakat-calculator/ 301", "/emi-calculator.html /emi-calculator/ 301"]:
    assert want in R, "missing redirect: " + want
assert not any(" has" in l or "missing" in l for l in H + R), "query conditions leaked into output"

# Parse the actual Cloudflare _headers artifact, not only its source config.
header_blocks = []
current_pattern = None
for line in H:
    if line and not line[0].isspace():
        current_pattern = line.strip()
        header_blocks.append((current_pattern, []))
    elif current_pattern and ":" in line:
        key, value = line.strip().split(":", 1)
        header_blocks[-1][1].append((key.lower(), value.strip()))

asset_cache_rules = [
    (pattern, value)
    for pattern, values in header_blocks
    if pattern.startswith("/assets")
    for key, value in values
    if key == "cache-control"
]
assert asset_cache_rules == [("/assets/*", "public, max-age=86400")], (
    "Generated _headers must apply exactly one safe one-day cache rule to all assets; "
    f"found {asset_cache_rules!r}"
)
print("PASS: _headers and _redirects match the verified mapping and asset cache behavior")
