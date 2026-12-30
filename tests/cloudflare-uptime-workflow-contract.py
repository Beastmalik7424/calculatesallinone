from pathlib import Path
import re

workflow = Path(".github/workflows/monitor-cloudflare-uptime.yml").read_text(encoding="utf-8")

def require(condition, message):
    if not condition:
        raise AssertionError(message)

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

print("Cloudflare uptime workflow pipefail regression contract: PASS")
