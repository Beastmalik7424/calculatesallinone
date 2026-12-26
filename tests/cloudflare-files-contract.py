import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
wrangler = json.loads((ROOT / "wrangler.jsonc").read_text(encoding="utf-8"))
assert isinstance(wrangler.get("previews"), dict), "Wrangler previews block is required by the Cloudflare preview build command"
out = ROOT / "public"
H = (out / "_headers").read_text(encoding="utf-8").splitlines()
R = (out / "_redirects").read_text(encoding="utf-8").splitlines()
csp = [h["value"] for r in cfg["headers"] if r["source"] == "/(.*)" for h in r["headers"] if h["key"] == "Content-Security-Policy"][0]
assert "  Content-Security-Policy: " + csp in H, "CSP must match vercel.json exactly"
assert all(len(l.encode("utf-8")) <= 2000 for l in H), "_headers line over 2000 characters"
assert sum(1 for l in H if l and not l.startswith(" ")) <= 100, "more than 100 header rules"
assert all(len(l.encode("utf-8")) <= 1000 for l in R), "redirect line over 1000 characters"
assert len(R) <= 2000, "more than 2000 redirects"
for want in ["/favicon.ico /assets/favicon.svg 301", "/contact /contact/ 301", "/marketplaces / 301", "/ur/zakat /ur/zakat-calculator/ 301", "/ur/zakat/ /ur/zakat-calculator/ 301", "/emi-calculator.html /emi-calculator/ 301"]:
    assert want in R, "missing redirect: " + want
assert not any(" has" in l or "missing" in l for l in H + R), "query conditions leaked into output"
print("PASS: _headers, _redirects, and Wrangler preview configuration match the verified deployment contract")
