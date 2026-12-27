# Integration test on the built site: AI search, user-request and training crawlers must be named explicitly and allowed.
# Agent names were checked against vendor documentation: Anthropic (ClaudeBot, Claude-SearchBot, Claude-User),
# Meta (Meta-WebIndexer, Meta-ExternalAgent, Meta-ExternalFetcher), Common Crawl (CCBot),
# OpenAI (GPTBot, OAI-SearchBot, ChatGPT-User), Perplexity (PerplexityBot, Perplexity-User),
# Apple (Applebot, Applebot-Extended), Google (Googlebot, Google-Extended) and Microsoft (Bingbot).
import re
import sys

REQUIRED = (
    "Googlebot", "Google-Extended", "Bingbot",
    "Applebot", "Applebot-Extended",
    "GPTBot", "OAI-SearchBot", "ChatGPT-User",
    "ClaudeBot", "Claude-SearchBot", "Claude-User",
    "PerplexityBot", "Perplexity-User",
    "Meta-WebIndexer", "Meta-ExternalAgent", "Meta-ExternalFetcher",
    "CCBot",
)

robots = open("public/robots.txt", encoding="utf-8").read()
groups = {}
for block in re.split(r"\n\s*\n", robots.strip()):
    lines = [l.strip() for l in block.splitlines() if l.strip() and not l.strip().startswith("#")]
    agents = [l.split(":", 1)[1].strip() for l in lines if l.lower().startswith("user-agent:")]
    rules = [l for l in lines if not l.lower().startswith("user-agent:")]
    for a in agents:
        groups.setdefault(a, []).extend(rules)

fails = []
for agent in REQUIRED:
    rules = groups.get(agent)
    if rules is None:
        fails.append(f"missing user-agent group: {agent}")
    elif "Allow: /" not in rules:
        fails.append(f"{agent} group does not allow /")
    elif any(r.replace(" ", "") == "Disallow:/" for r in rules):
        fails.append(f"{agent} group disallows the whole site")

for agent, rules in groups.items():
    if any(r.replace(" ", "") == "Disallow:/" for r in rules):
        fails.append(f"site-wide Disallow found for {agent}")

if "Sitemap: https://calculateallinone.malikadeelbhatti.workers.dev/sitemap.xml" not in robots:
    fails.append("sitemap line missing from robots.txt")

print("user-agent groups:", len(groups), "| required:", len(REQUIRED))
print("FAILURES:", len(fails))
for f in fails:
    print(" ", f)
sys.exit(1 if fails else 0)
