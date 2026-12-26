"""Apply a source-preserving AEO/GEO content pass to five non-percentage tools."""
import html
import json
import os
import re
from pathlib import Path

ROOT = Path(os.environ.get("PUBLIC_ROOT", "public"))
SITE = os.environ.get("SITE_URL", "https://calculatesallinone.malikadeelbhatti.workers.dev").rstrip("/")

PAGES = {
    "/percentage-difference-calculator/": {
        "title": "Percentage Difference Calculator: Compare Values 2026",
        "h1": "How Does the Percentage Difference Calculator Compare Values?",
        "answer": "The Percentage Difference Calculator compares two values that have equal status, such as two supplier quotes or independent measurements. It divides the absolute difference by the average of the values, then multiplies by 100. For 40 and 60, the difference is 20 and the average is 50, so the percentage difference is 40%. Use percentage change when one value is the starting point.",
        "headings": {
            "How this calculation works": "How does this calculation work?",
            "What percentage difference measures": "What does percentage difference measure?",
            "Formula and worked example": "What is the percentage difference formula?",
            "Percentage difference vs percentage change": "How is percentage difference different from percentage change?",
        },
    },
    "/ratio-calculator/": {
        "title": "Ratio Calculator: Simplify and Solve Ratios 2026",
        "h1": "How Does the Ratio Calculator Simplify Ratios?",
        "answer": "The Ratio Calculator simplifies two-term and three-term ratios, scales an equivalent ratio, and solves a proportion when one value is missing. To simplify 10:15, divide both terms by their greatest common divisor, 5, to get 2:3. For a proportion, enter three positive values and use cross multiplication. Inputs must follow the mode-specific limits shown on the page, with decimal support.",
        "headings": {
            "How this calculation works": "How does this calculation work?",
            "What a ratio compares": "What does a ratio compare?",
            "Simplify a ratio with the GCD": "How do you simplify a ratio with the GCD?",
            "Solve a proportion with one missing value": "How do you solve a proportion with one missing value?",
        },
    },
    "/fraction-calculator/": {
        "title": "Fraction Calculator: Simplify Answers 2026",
        "h1": "How Does the Fraction Calculator Handle Fraction Operations?",
        "answer": "The Fraction Calculator adds, subtracts, multiplies and divides two fractions, then reduces the result to lowest terms. For addition, use a common denominator: 1/2 + 1/3 becomes 3/6 + 2/6 = 5/6. Denominators cannot be zero, and division by a fraction with a zero numerator is undefined. The calculator accepts whole-number numerators and denominators before displaying the answer for clearer checking.",
        "headings": {
            "How this calculation works": "How does this calculation work?",
            "Adding and subtracting fractions": "How do you add and subtract fractions?",
            "Multiplying and dividing fractions": "How do you multiply and divide fractions?",
            "Improper fractions and zero denominators": "What happens with improper fractions or zero denominators?",
        },
    },
    "/compound-interest-calculator/": {
        "title": "Compound Interest Calculator: Growth Estimate 2026",
        "h1": "How Does the Compound Interest Calculator Estimate Growth?",
        "answer": "The Compound Interest Calculator estimates how a starting balance grows when interest is added to the balance each compounding period. It uses A = P × (1 + r/n)^(n×t), where P is principal, r is the nominal annual rate as a decimal, n is periods per year and t is years. It assumes a fixed rate and no additional deposits, withdrawals, fees or taxes.",
        "headings": {
            "How this calculation works": "How does this calculation work?",
            "What compound interest means": "What does compound interest mean?",
            "Formula and variables": "What formula calculates compound interest?",
            "Simple versus compound interest": "How does compound interest differ from simple interest?",
        },
    },
    "/date-calculator/": {
        "title": "Date Difference Calculator: Days Between Dates 2026",
        "h1": "How Many Days Are Between Dates? Date Difference Calculator",
        "answer": "The Date Difference Calculator counts Gregorian calendar days between two dates and can show elapsed or inclusive totals. Elapsed counting excludes the start date, while inclusive counting includes both endpoints. For example, 28 February 2024 to 1 March 2024 is two elapsed days because 2024 is a leap year. The tool does not calculate business days or time-zone hours in either direction.",
        "headings": {
            "How this calculation works": "How does this calculation work?",
            "How elapsed days are counted": "How are elapsed days counted?",
            "Leap-year example": "How does a leap year change the day count?",
        },
    },
}

AI_CRAWLERS = ("Googlebot", "Google-Extended", "Bingbot", "Applebot", "Applebot-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Meta-WebIndexer", "Meta-ExternalAgent", "Meta-ExternalFetcher", "CCBot")


def word_count(text):
    visible = html.unescape(re.sub(r"<[^>]+>", " ", text))
    return len(re.findall(r"[\w’'-]+", visible, re.UNICODE))


def update_jsonld(raw, route, title):
    pattern = r'(<script\b[^>]*type="application/ld\+json"[^>]*>)(.*?)(</script>)'

    def replace(match):
        try:
            data = json.loads(match.group(2))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{route}: invalid JSON-LD before AEO update: {exc}")
        nodes = data if isinstance(data, list) else [data]
        for node in nodes:
            if not isinstance(node, dict):
                continue
            if node.get("@type") in ("WebPage", "AboutPage", "ProfilePage", "WebApplication"):
                node["name"] = title
            if node.get("@type") == "BreadcrumbList":
                for item in node.get("itemListElement", []):
                    if isinstance(item, dict) and item.get("item") == SITE + route:
                        item["name"] = title
        return match.group(1) + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + match.group(3)

    updated, count = re.subn(pattern, replace, raw, flags=re.S | re.I)
    if count == 0:
        raise SystemExit(f"{route}: no JSON-LD script found for AEO metadata alignment")
    return updated


def update_page(route, config):
    file = ROOT / route.strip("/") / "index.html"
    if not file.is_file():
        raise SystemExit(f"Missing generated AEO target page: {file}")
    raw = file.read_text(encoding="utf-8")
    title, answer, h1 = config["title"], config["answer"], config["h1"]

    if len(title) > 59 or "2026" not in title:
        raise SystemExit(f"{route}: title must include 2026 and stay within 59 characters")
    if not 60 <= word_count(answer) <= 70:
        raise SystemExit(f"{route}: answer must contain 60-70 words, found {word_count(answer)}")

    opening = re.compile(r"(<h1\b[^>]*>)(.*?)(</h1>\s*<p\b[^>]*>)(.*?)(</p>)", re.S | re.I)
    raw, opening_count = opening.subn(
        lambda m: m.group(1) + html.escape(h1) + m.group(3) + html.escape(answer) + m.group(5),
        raw, count=1,
    )
    if opening_count != 1:
        raise SystemExit(f"{route}: expected one H1 immediately followed by its opening paragraph")

    for old, new in config["headings"].items():
        pattern = r"(<h2\b[^>]*>)" + re.escape(old) + r"(</h2>)"
        raw, count = re.subn(pattern, lambda m: m.group(1) + html.escape(new) + m.group(2), raw, count=1, flags=re.I)
        if count != 1:
            raise SystemExit(f"{route}: expected exactly one existing H2 heading {old!r}")

    raw, title_count = re.subn(r"<title>.*?</title>", "<title>" + html.escape(title) + "</title>", raw, count=1, flags=re.S | re.I)
    if title_count != 1:
        raise SystemExit(f"{route}: expected exactly one title element")

    for attr, name in (("property", "og:title"), ("name", "twitter:title")):
        meta_pattern = r'(<meta\s+' + attr + r'="' + re.escape(name) + r'"\s+content=")(.*?)(")'
        raw, count = re.subn(meta_pattern, lambda m: m.group(1) + html.escape(title, quote=True) + m.group(3), raw, count=1, flags=re.I)
        if count != 1:
            raise SystemExit(f"{route}: missing or duplicate {name} metadata")

    raw = update_jsonld(raw, route, title)
    file.write_text(raw, encoding="utf-8")


def write_robots():
    robots = "".join(f"User-agent: {agent}\nAllow: /\n\n" for agent in AI_CRAWLERS)
    robots += "User-agent: *\nAllow: /\n\nSitemap: " + SITE + "/sitemap.xml\n"
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8")


def main():
    if not ROOT.is_dir():
        raise SystemExit(f"Generated output directory not found: {ROOT}")
    for route, config in PAGES.items():
        update_page(route, config)
    write_robots()
    print("Video AEO/GEO pass: five non-percentage calculator pages updated; AI crawler allow rules emitted.")


if __name__ == "__main__":
    main()
