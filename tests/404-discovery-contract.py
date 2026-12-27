#!/usr/bin/env python3
"""Contract tests for the generated custom 404 recovery experience."""
from pathlib import Path
from html.parser import HTMLParser
import re
import xml.etree.ElementTree as ET

ROOT = Path("public")
SITE = "https://calculateallinone.malikadeelbhatti.workers.dev"
page = ROOT / "404.html"
assert page.is_file(), "The build must generate the custom root 404.html"
html = page.read_text(encoding="utf-8")

assert "<h1" in html and "Page Not Found" in html, "404 heading must clearly say Page Not Found"
assert 'name="robots" content="noindex, follow"' in html, "404 must be noindex, follow"
assert 'rel="canonical"' not in html, "404 must not publish a canonical URL"
assert 'id="calculator-search"' in html, "404 must expose an accessible calculator search field"
assert 'type="search"' in html, "Calculator discovery must use a native search input"
assert 'id="calculator-search-results"' in html, "404 must expose a filterable result list"
assert 'aria-label="Search calculators"' in html, "Search input needs an accessible name"
assert 'id="calculator-category-links"' in html, "404 must link to existing calculator categories"
assert 'href="/contact/"' in html, "404 must offer a way to report broken links"
assert 'href="/"' in html, "404 must offer a home-page recovery link"
assert 'href="#main"' in html, "404 must retain the shared keyboard skip link"
assert "/assets/404-search.js?v=" in html, "404 filter must use the local versioned asset"
assert "/assets/app.js?v=" in html, "404 must retain shared navigation and theme behavior"
assert "zakat-calculator.js" not in html, "404 must not load the unrelated Zakat calculator engine"
assert "calculator-carousel-a11y.js" not in html, "404 must not load carousel behavior that is not present"
assert "fazier.com" not in html, "404 must not request the unrelated third-party footer badge"

asset = ROOT / "assets" / "404-search.js"
assert asset.is_file(), "The local 404 search script must be generated with static assets"
script = asset.read_text(encoding="utf-8")
assert "calculator-search" in script and "calculator-search-results" in script
assert "fetch(" not in script and "XMLHttpRequest" not in script, "404 discovery must not make network requests"

class CalculatorIndexParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_calculator_item = False
        self.links = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "li" and "data-calculator-item" in attributes:
            self.in_calculator_item = True
        elif tag == "a" and self.in_calculator_item and attributes.get("href"):
            self.links.append(attributes["href"])

    def handle_endtag(self, tag):
        if tag == "li" and self.in_calculator_item:
            self.in_calculator_item = False


index_parser = CalculatorIndexParser()
index_parser.feed(html)
result_links = index_parser.links
assert result_links, "404 should render a build-time calculator index with crawlable links"
assert len(result_links) == len(set(result_links)), "404 calculator index must not duplicate tool routes"

robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
assert "User-agent: *" in robots and "Allow: /" in robots
assert not re.search(r"(?im)^Disallow:\s*/404", robots), "robots.txt must not block the 404 endpoint"
assert f"Sitemap: {SITE}/sitemap.xml" in robots

xml = ET.parse(ROOT / "sitemap.xml").getroot()
ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
urls = [node.find("sm:loc", ns).text for node in xml.findall("sm:url", ns)]
assert SITE + "/404" not in urls and SITE + "/404/" not in urls
assert not any(url.endswith("/404.html") for url in urls), "404 must stay out of the XML sitemap"

assert "adsbygoogle.js" not in html and 'class="adsbygoogle"' not in html, "AdSense must remain disabled"
print("PASS: generated 404 metadata, crawlable discovery index, local-only filter, recovery links, robots, sitemap and ads-off contract")
