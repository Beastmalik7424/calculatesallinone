#!/usr/bin/env python3
"""Guard Cloudflare build, security-header, custom-404, and safe asset-cache contracts."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
assert not (ROOT / "hosting configuration").exists(), "previous hosting provider deployment configuration must be absent; Cloudflare is the sole hosting platform"
gitignore_lines = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
assert ".legacy-hosting/" not in gitignore_lines, "Remove obsolete previous hosting provider local-artifact ignore entry"
config = json.loads((ROOT / "cloudflare-site.json").read_text(encoding="utf-8"))
wrangler = json.loads((ROOT / "wrangler.jsonc").read_text(encoding="utf-8"))
assets_config = wrangler.get("assets", {})
assert assets_config.get("directory") == "./public", "Cloudflare must publish the generated public directory"
assert wrangler.get("main") == "./worker.mjs", "Cloudflare must use the HTTPS-enforcing Worker entrypoint"
assert assets_config.get("binding") == "ASSETS", "Static assets must be exposed through the ASSETS binding"
assert assets_config.get("run_worker_first") is True, "Worker must inspect requests before static assets are served"
assert assets_config.get("not_found_handling") == "404-page", (
    "Workers Static Assets must serve the generated custom 404.html with HTTP 404"
)

global_rules = [rule for rule in config.get("headers", []) if rule.get("source") == "/(.*)"]
assert len(global_rules) == 1, "Expected one global security-header rule"
global_headers = {item["key"].lower(): item["value"] for item in global_rules[0].get("headers", [])}
assert "access-control-allow-origin" not in global_headers, "Do not add an unnecessary global CORS policy"
csp = global_headers.get("content-security-policy", "")
for directive in ("default-src 'self'", "object-src 'none'", "base-uri 'self'",
                  "form-action 'self'", "frame-ancestors 'none'"):
    assert directive in csp, f"Required CSP protection missing: {directive}"
for key, expected in (
    ("x-content-type-options", "nosniff"),
    ("referrer-policy", "strict-origin-when-cross-origin"),
    ("x-frame-options", "DENY"),
):
    assert global_headers.get(key) == expected, f"Security header changed unexpectedly: {key}"

rules = config.get("headers", [])
asset_rules = [rule for rule in rules if rule.get("source", "").startswith("/assets")]
assert len(asset_rules) == 1, "Use one wildcard rule for all static assets"
asset_rule = asset_rules[0]
assert asset_rule.get("source") == "/assets/*", "Cloudflare _headers requires a supported wildcard path"
assert "has" not in asset_rule and "missing" not in asset_rule, (
    "Cloudflare _headers does not support query-string conditions"
)
asset_values = [h["value"] for h in asset_rule.get("headers", [])
                if h.get("key", "").lower() == "cache-control"]
assert asset_values == ["public, max-age=86400"], (
    "All static assets must use a safe one-day browser cache; query-specific "
    "immutable caching is not supported by Cloudflare _headers"
)

build_source = (ROOT / "build.py").read_text(encoding="utf-8")
for marker in (
    'CSS_ASSET_VERSION = css_asset_version()',
    'APP_JS_ASSET_VERSION = static_asset_version("app.js")',
    'ZAKAT_JS_ASSET_VERSION = static_asset_version("zakat-calculator.js")',
    'href="/assets/site.css?v=',
    'src="/assets/app.js?v=',
    'src="/assets/zakat-calculator.js?v=',
):
    assert marker in build_source, f"Versioned asset source contract changed: {marker}"


# A7s loads its privacy script and posts analytics events to a7s.ai.
script_src = next((part.split(None, 1)[1] for part in csp.split(";")
                   if part.strip().startswith("script-src ")), "")
connect_src = next((part.split(None, 1)[1] for part in csp.split(";")
                    if part.strip().startswith("connect-src ")), "")
assert "https://a7s.ai" in script_src.split(), "CSP script-src must allow the A7s privacy script"
assert "https://a7s.ai" in connect_src.split(), "CSP connect-src must allow A7s analytics event requests"

print("PASS: Cloudflare security headers, A7s CSP, custom 404, CORS policy and asset-cache contracts")
