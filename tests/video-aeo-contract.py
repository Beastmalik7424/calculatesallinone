#!/usr/bin/env python3
"""Regression checks for the video AEO/GEO post-build metadata pass."""
import json
import re
import sys
from pathlib import Path

ROOT = Path("public")
SITE = "https://calculateallinone.malikadeelbhatti.workers.dev"
EXPECTED = {
    "/percentage-difference-calculator/": (
        "Percentage Difference Calculator: Compare Values 2026",
        "How Does the Percentage Difference Calculator Compare Values?",
    ),
    "/ratio-calculator/": (
        "Ratio Calculator: Simplify and Solve Ratios 2026",
        "How Does the Ratio Calculator Simplify Ratios?",
    ),
    "/fraction-calculator/": (
        "Fraction Calculator: Simplify Answers 2026",
        "How Does the Fraction Calculator Handle Fraction Operations?",
    ),
    "/compound-interest-calculator/": (
        "Compound Interest Calculator: Growth Estimate 2026",
        "How Does the Compound Interest Calculator Estimate Growth?",
    ),
    "/date-calculator/": (
        "Date Difference Calculator: Days Between Dates 2026",
        "How Many Days Are Between Dates? Date Difference Calculator",
    ),
}

QUESTION_HEADINGS = {
    "/percentage-difference-calculator/": (
        "How does this calculation work?",
        "What does percentage difference measure?",
        "What is the percentage difference formula?",
        "How is percentage difference different from percentage change?",
    ),
    "/ratio-calculator/": (
        "How does this calculation work?",
        "What does a ratio compare?",
        "How do you simplify a ratio with the GCD?",
        "How do you solve a proportion with one missing value?",
    ),
    "/fraction-calculator/": (
        "How does this calculation work?",
        "How do you add and subtract fractions?",
        "How do you multiply and divide fractions?",
        "What happens with improper fractions or zero denominators?",
    ),
    "/compound-interest-calculator/": (
        "How does this calculation work?",
        "What does compound interest mean?",
        "What formula calculates compound interest?",
        "How does compound interest differ from simple interest?",
    ),
    "/date-calculator/": (
        "How does this calculation work?",
        "How are elapsed days counted?",
        "How does a leap year change the day count?",
    ),
}

CRAWLERS = ("Googlebot", "Google-Extended", "Bingbot", "Applebot", "Applebot-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Meta-WebIndexer", "Meta-ExternalAgent", "Meta-ExternalFetcher", "CCBot")
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


for route, (expected_title, expected_h1) in EXPECTED.items():
    page = ROOT / route.strip("/") / "index.html"
    check(page.is_file(), route + ": generated page missing")
    if not page.is_file():
        continue
    raw = page.read_text(encoding="utf-8")
    title_match = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
    check(bool(title_match), route + ": title missing")
    if title_match:
        title = title_match.group(1)
        check(title == expected_title, route + ": title mismatch")
        check("2026" in title and len(title) <= 59, route + ": title must include 2026 and remain concise")
    h1s = re.findall(r"<h1\b[^>]*>(.*?)</h1>", raw, re.S | re.I)
    check(len(h1s) == 1, route + ": expected exactly one H1")
    if len(h1s) == 1:
        h1 = re.sub(r"<[^>]+>", " ", h1s[0])
        h1 = " ".join(h1.split())
        check(h1 == expected_h1, route + ": question H1 mismatch")
    opening = re.search(r"</h1>\s*<p\b[^>]*>(.*?)</p>", raw, re.S | re.I)
    check(bool(opening), route + ": direct answer must immediately follow H1")
    if opening:
        words = re.findall(r"[\w’'-]+", opening.group(1), re.UNICODE)
        check(60 <= len(words) <= 70, route + f": answer has {len(words)} words, expected 60-70")
    h2_texts = [" ".join(re.sub(r"<[^>]+>", " ", item).split()) for item in re.findall(r"<h2\b[^>]*>(.*?)</h2>", raw, re.S | re.I)]
    for heading in QUESTION_HEADINGS[route]:
        check(heading in h2_texts, route + ": missing question-led section heading " + repr(heading))

    for attr, name in (("property", "og:title"), ("name", "twitter:title")):
        meta = re.search(r'<meta\s+' + attr + r'="' + re.escape(name) + r'"\s+content="(.*?)"', raw, re.I)
        check(bool(meta and meta.group(1) == expected_title), route + f": {name} must match title")
    canon = re.search(r'<link\b[^>]*rel="canonical"[^>]*href="([^"]+)', raw, re.I)
    check(bool(canon and canon.group(1) == SITE + route), route + ": canonical changed or mismatched")
    for block in re.findall(r'<script\b[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', raw, re.S | re.I):
        try:
            parsed = json.loads(block)
        except json.JSONDecodeError:
            errors.append(route + ": invalid JSON-LD")
            continue
        nodes = parsed if isinstance(parsed, list) else [parsed]
        for node in nodes:
            if isinstance(node, dict) and node.get("@type") in ("WebPage", "WebApplication"):
                check(node.get("name") == expected_title, route + ": page/application schema name must match title")

robots_path = ROOT / "robots.txt"
check(robots_path.is_file(), "robots.txt missing")
if robots_path.is_file():
    robots = robots_path.read_text(encoding="utf-8")
    for crawler in CRAWLERS:
        check(re.search(r"(?im)^User-agent:\s*" + re.escape(crawler) + r"\s*$", robots) is not None,
              "robots.txt missing explicit user-agent group for " + crawler)
    check("Sitemap: " + SITE + "/sitemap.xml" in robots, "robots.txt sitemap URL must use the production domain")
    check(re.search(r"(?im)^User-agent:\s*\*\s*$", robots) and re.search(r"(?im)^Allow:\s*/\s*$", robots),
          "robots.txt must retain a general allow rule")

if errors:
    print("VIDEO AEO/GEO CONTRACT: FAIL")
    for error in errors:
        print("FAIL:", error)
    sys.exit(1)
print("VIDEO AEO/GEO CONTRACT: PASS")
print("Question H1, 60-70 word answer, question subheadings, 2026 title, social metadata, schema and crawler policy verified on five non-percentage routes.")
