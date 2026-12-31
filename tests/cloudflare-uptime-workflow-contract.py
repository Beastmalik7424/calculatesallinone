from pathlib import Path
import re

workflow = Path(".github/workflows/monitor-cloudflare-uptime.yml").read_text(encoding="utf-8")

def require(condition, message):
    if not condition:
        raise AssertionError(message)

require(re.search(r"(?m)^  push:\\n    branches: \\[main\\]$", workflow) is not None,
        "Production uptime monitor must run immediately after every main-branch update.")
require(re.search(r"(?m)^  schedule:\\n", workflow) is not None,
        "Production uptime monitor must retain its scheduled checks.")
require("workflow_dispatch:" in workflow,
        "Production uptime monitor must remain manually runnable.")

require("sitemap_tmp=" in workflow, "Sitemap response must be stored before content validation.")
require("robots_tmp=" in workflow, "Robots response must be stored before content validation.")
require(re.search(r'curl[^\n]*--output "\$sitemap_tmp"', workflow) is not None,
        "Sitemap response must be downloaded to a temporary file.")
require(re.search(r'grep -Fq [^\n]*"\$sitemap_tmp"', workflow) is not None,
        "Sitemap validation must grep the completed response file.")
require(re.search(r'curl[^\n]*--output "\$robots_tmp"', workflow) is not None,
        "Robots response must be downloaded to a temporary file.")
require(re.search(r'grep -Fq [^\n]*"\$robots_tmp"', workflow) is not None,
        "Robots validation must grep the completed response file.")
require(not re.search(r'curl[^\n]*\|\s*grep\s+-Fq', workflow),
        "Do not pipe curl into grep -Fq; early grep exit can cause curl exit 23 under pipefail.")

# Live route checks must inspect first-hop responses rather than hiding redirects.
require("http://calculators.malikadeelbhatti.workers.dev" in workflow,
        "Monitor must explicitly test the production HTTP endpoint.")
require("--max-redirs 0" in workflow,
        "Monitor must inspect redirects without automatically following them.")
require("location:" in workflow.lower(),
        "Monitor must validate the complete redirect Location header.")
require("--location" not in workflow,
        "Monitor must not automatically follow redirects and hide intermediate responses.")
require("Content-Type" in workflow,
        "Monitor must validate endpoint content types, not only non-empty bodies.")
require("HEAD" in workflow,
        "Monitor must include HEAD behaviour for canonical production routes.")
require("404" in workflow,
        "Monitor must verify the custom 404 response.")
require("query" in workflow.lower(),
        "Monitor must verify query-string preservation across redirects.")

print("Cloudflare uptime workflow redirect and response contract: PASS")
