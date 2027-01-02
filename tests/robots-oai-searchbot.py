#!/usr/bin/env python3
"""Ensure the generated robots.txt permits OAI-SearchBot to crawl the site."""
import sys
from pathlib import Path

path = Path("public/robots.txt")
if not path.is_file():
    print("FAIL: public/robots.txt is missing; run npm run build first")
    sys.exit(1)

groups = []
agents = []
rules = []

def save_group():
    if agents:
        groups.append((list(agents), list(rules)))

for raw in path.read_text(encoding="utf-8").splitlines():
    line = raw.split("#", 1)[0].strip()
    if not line:
        save_group()
        agents, rules = [], []
        continue
    if ":" not in line:
        continue
    field, value = (part.strip() for part in line.split(":", 1))
    if field.lower() == "user-agent":
        if rules:
            save_group()
            agents, rules = [], []
        agents.append(value.lower())
    elif field.lower() in ("allow", "disallow") and agents:
        rules.append((field.lower(), value))

save_group()
matching = [group_rules for group_agents, group_rules in groups
            if "oai-searchbot" in group_agents]
if not matching:
    print("FAIL: generated robots.txt has no OAI-SearchBot rule group")
    sys.exit(1)
for ruleset in matching:
    if ("allow", "/") not in ruleset:
        print("FAIL: OAI-SearchBot is not explicitly allowed at the site root")
        sys.exit(1)
    if ("disallow", "/") in ruleset:
        print("FAIL: OAI-SearchBot is disallowed from the whole site")
        sys.exit(1)

print("PASS: generated public/robots.txt explicitly allows OAI-SearchBot")
