# Regression: remove the full redundant title suffix, not just truncate words.
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from seo_finalize import normalize_meta
_sample_title = "Advanced Example Online Calculator | Free Online Tool | CalculatesAll"
_sample_desc = 'A' * 100
_sample_html = ('<title>' + _sample_title + '</title>'
                + '<meta name="description" content="' + _sample_desc + '">'
                + '<meta property="og:title" content="' + _sample_title + '">'
                + '<meta property="og:description" content="' + _sample_desc + '">'
                + '<meta name="twitter:title" content="' + _sample_title + '">'
                + '<meta name="twitter:description" content="' + _sample_desc + '">')
_normalized, _title, _description = normalize_meta(_sample_html, "/example-calculator/", "en")
assert _title == "Advanced Example Online Calculator | CalculatesAll", _title
assert "<title>" + _title + "</title>" in _normalized
assert '<meta property="og:description" content="' + _description + '">' in _normalized, "Open Graph description should match normalized metadata"

import hashlib
import html as html_lib
import json
import os
import re
from decimal import Decimal
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse
ROOT = Path("public")
SITE = "https://calculateallinone.vercel.app"
css_asset = ROOT / "assets" / "site.css"
assert css_asset.is_file(), "Built site must include the deployed CSS asset"
css_version = hashlib.sha256(css_asset.read_bytes()).hexdigest()[:16]
for generated_page in ROOT.rglob("*.html"):
    generated_html = generated_page.read_text(encoding="utf-8")
    if "<html" not in generated_html.lower():
        continue  # Plain verification files may use an .html suffix without being web pages.
    if generated_page == ROOT / "emi-calculator" / "index.html" and '/assets/site.css' not in generated_html:
        assert "<style>" in generated_html and "</style>" in generated_html, (
            "The standalone EMI page must retain its own inline stylesheet when it does not load the shared CSS asset"
        )
        continue
    assert f'/assets/site.css?v={css_version}' in generated_html, (
        f"{generated_page} must reference the content-hash version of the CSS actually deployed"
    )

# Shared JavaScript must use content-hash URLs so browser caches cannot retain stale calculator code.
for js_asset_name in ("zakat-calculator.js", "app.js"):
    js_asset = ROOT / "assets" / js_asset_name
    assert js_asset.is_file(), f"Built site must include {js_asset_name}"
    js_version = hashlib.sha256(js_asset.read_bytes()).hexdigest()[:16]
    js_references = []
    for generated_page in ROOT.rglob("*.html"):
        generated_html = generated_page.read_text(encoding="utf-8")
        if "<html" not in generated_html.lower():
            continue
        js_references.extend(re.findall(
            r'<script[^>]*src="/assets/' + re.escape(js_asset_name) + r'[?]v=([^"]+)"',
            generated_html
        ))
    assert js_references, f"Generated pages must reference the shared {js_asset_name} asset"
    assert all(version == js_version for version in js_references), (
        f"Every {js_asset_name} URL must use the deployed file's SHA-256 version "
        f"{js_version}; found {js_references!r}"
    )

xml = ET.parse(ROOT / "sitemap.xml").getroot()
ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
urls = [node.find("sm:loc", ns).text for node in xml.findall("sm:url", ns)]
sitemap_urls = set(urls)
titles = {}
descriptions = {}
assert urls, "Sitemap has no URLs"
assert SITE + "/emi-calculator/" in set(urls), "The live EMI calculator must be included in the XML sitemap"
assert SITE + "/percentage-difference-calculator/" in set(urls), "The new percentage difference calculator must be included in the XML sitemap"
assert SITE + "/ratio-calculator/" in set(urls), "The new ratio calculator must be included in the XML sitemap"
ratio_html = (ROOT / "ratio-calculator" / "index.html").read_text(encoding="utf-8")
assert ("value='three'" in ratio_html or 'value="three"' in ratio_html), "Ratio Calculator must expose the three-term mode"
assert "Can a ratio have three terms?" in ratio_html and "100:200:400" in ratio_html and "1:2:4" in ratio_html, "Ratio Calculator must explain and demonstrate three-term simplification"
assert len(urls) == len(set(urls)), "Duplicate URLs found in sitemap"
lastmod_entries = {
    node.find("sm:loc", ns).text: node.find("sm:lastmod", ns).text
    for node in xml.findall("sm:url", ns)
    if node.find("sm:lastmod", ns) is not None
}
assert set(lastmod_entries) <= set(urls), "Sitemap lastmod entries must refer only to listed URLs"
assert all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) for value in lastmod_entries.values()), (
    "Sitemap lastmod values must use YYYY-MM-DD format."
)
seo_source = Path("seo_finalize.py").read_text(encoding="utf-8")
date_block = re.search(r"VERIFIED_PAGE_UPDATE_DATES\s*=\s*\{(.*?)\n\}", seo_source, re.S)
assert date_block, "Verified page-specific update-date registry must exist"
verified_dates = dict(re.findall(r'"([^"]+)": "([0-9]{4}-[0-9]{2}-[0-9]{2})"', date_block.group(1)))
expected_lastmod = {SITE + path: value for path, value in verified_dates.items()}
assert lastmod_entries == expected_lastmod, (
    "Sitemap lastmod must be emitted only for pages with verified substantive update dates. "
    f"Expected {expected_lastmod!r}, got {lastmod_entries!r}"
)
assert lastmod_entries.get(SITE + "/zakat-calculator/") == "2026-11-25"
assert lastmod_entries.get(SITE + "/tasbih-counter/") == "2026-11-27"
def output_for_url(url):
    parsed = urlparse(url)
    assert parsed.scheme == "https" and parsed.netloc == urlparse(SITE).netloc, f"Unexpected sitemap host: {url}"
    path = parsed.path.strip("/")
    return ROOT / path / "index.html" if path else ROOT / "index.html"
zakat_html = output_for_url(SITE + "/zakat-calculator/").read_text(encoding="utf-8")
assert "Last updated: 2026-11-25" in zakat_html, "Zakat visible update date must match the wallet and debt guidance update"
assert "This Pakistan Zakat calculator supports people in Pakistan and worldwide" in zakat_html and "annual bank-deduction threshold separately from personal Nisab" in zakat_html, "Zakat page must clearly state its Pakistan-specific and international scope"
zakat_main_class = re.search(r'<main id="main" class="([^"]*)"', zakat_html)
assert zakat_main_class and "bg-white" in zakat_main_class.group(1) and "dark:bg-stone-900" in zakat_main_class.group(1), "Calculator main content must use an opaque, theme-aware surface so body gradients cannot make text contrast indeterminate"
zakat_h1_class = re.search(r'<h1 class="([^"]*)"', zakat_html)
assert zakat_h1_class and "text-indigo-900" in zakat_h1_class.group(1) and "dark:text-indigo-100" in zakat_h1_class.group(1) and "bg-gradient" not in zakat_h1_class.group(1), "Calculator H1 must use a solid accessible text colour rather than gradient-clipped transparent text"
zakat_header_class = re.search(r'<header class="([^"]*)"', zakat_html)
zakat_footer_class = re.search(r'<footer class="([^"]*)"', zakat_html)
assert zakat_header_class and "bg-white " in zakat_header_class.group(1) and "bg-white/80" not in zakat_header_class.group(1), "Site header must use an opaque surface for predictable text contrast"
assert zakat_footer_class and "bg-white " in zakat_footer_class.group(1) and "bg-white/80" not in zakat_footer_class.group(1), "Site footer must use an opaque surface for predictable text contrast"
zakat_footer = re.search(r'<footer class="[^"]*">(.*?)</footer>', zakat_html, re.S)
assert zakat_footer and re.search(r'<div class="max-w-5xl mx-auto px-5 py-8 flex flex-col gap-4 text-sm [^"]*dark:text-stone-200', zakat_footer.group(1)), "Footer copy must use a light text token on the dark footer surface in dark mode"
home_html = output_for_url(SITE + "/").read_text(encoding="utf-8")
home_head = re.search(r"<head\b[^>]*>(.*?)</head>", home_html, re.S | re.I)
assert home_head, "Homepage must have a valid head element"
assert re.match(r"\s*<meta\s+charset=", home_head.group(1), re.I), "Homepage UTF-8 charset must be the first head element"
assert home_head.group(1).find('name="msvalidate.01"') > home_head.group(1).find('charset='), "Bing verification must follow the charset declaration"
assert not re.search(r"\r?\n[ \t\r]*\r?\n", home_head.group(1)), "Homepage head must not contain blank-line pollution"
assert "Free Online Calculators" in home_html, "Homepage H1 must identify the calculator collection"
assert "Free online calculators for adult BMI, Zakat, EMI, profit and loss, dates, unit conversion and a Tasbih counter. Clear formulas, browser-based results and no sign-up." in home_html, "Homepage must provide a concise answer-first description of its calculator scope"
assert "Browse all free calculators" in home_html, "Homepage must expose a clear calculator-browsing action"
assert 'href="#all-tools"' in home_html and "Choose a free calculator" in home_html, "Homepage must expose a clear first-screen calculator CTA"
for phrase in ("online calculator", "profit and loss calculator", "tasbih counter", "years to days calculator", "adult calorie calculator", "emi calculator", "free browser-based calculators"):
    assert phrase in home_html.lower(), f"Homepage should naturally explain this relevant service phrase: {phrase}"
assert "Muhammad Fayyaz Adeel" in home_html and 'href="/about/"' in home_html, "Homepage should identify its maintainer and link to the About page"
assert SITE + "/#organization" in home_html and SITE + "/#maintainer" in home_html, "Homepage entity graph should use stable Organization and Person @id values"
assert "How it works" in home_html and "Choose a calculator" in home_html and "Enter your values" in home_html and "Review the result and formula" in home_html, "Homepage should explain the calculator workflow"
assert 'href="/money/"' in home_html and 'href="/math/"' in home_html and "Money and Business" in home_html and "Math and Converters" in home_html, "Homepage should provide clear category hub calls to action"
assert "CalculatesAll is a free online calculator project independently maintained by Muhammad Fayyaz Adeel." in home_html, "Homepage should identify the free service and maintainer consistently"
assert "Free Online Calculators" in home_html and "Free online calculators for adult BMI, Zakat, EMI, profit and loss, dates, unit conversion and a Tasbih counter. Clear formulas, browser-based results and no sign-up." in home_html, "Homepage should describe its full calculator scope in the opening copy"
assert re.search(r"<summary[^>]*>\s*Choose a free calculator\s*<span[^>]*>⌄</span></summary>", home_html), "Homepage tools menu must provide a clear free-calculator call to action"
assert "<h2>Calculator tools</h2>" in home_html, "Homepage tools section should explicitly identify calculator tools"
assert 'href="#ca-all-tools-menu"' in home_html and "Browse all free calculators</a>" in home_html, "Homepage must expose a recognisable link-based calculator browsing action"
assert "Free Online Standard Calculator" not in home_html and "Free browser calculators: Tasbih Calculator, Days to Years Calculator and EMI Calculator. No sign-up." not in home_html, "Homepage must not retain the outdated calculator-only headline or tool list"
for phrase in ("Mifflin–St Jeor", "Revised Harris–Benedict", "Katch–McArdle", "fixed-rate monthly installment", "fixed nominal annual rate and compounding frequency", "signed Gregorian calendar days"):
    assert phrase.lower() in home_html.lower(), ("homepage method context", phrase)
for href in ("/calorie-calculator/", "/emi-calculator/", "/compound-interest-calculator/", "/percentage-calculator/", "/fraction-calculator/", "/date-calculator/", "/years-to-days-calculator/"):
    assert f'href="{href}"' in home_html, f"Homepage should link to the relevant calculator: {href}"
assert "Free browser-based calculators for adult BMI, Zakat, EMI, profit and loss, dates, unit conversions and a Tasbih counter. Clear formulas, no sign-up." in home_html, "Homepage should state a clear, consistent service description"
about_html = output_for_url(SITE + "/about/").read_text(encoding="utf-8")
assert "https://github.com/Beastmalik7424" in about_html and "source repository" in about_html, "About page should expose the verified public maintainer profile and source repository"
assert "CalculatesAll is the public site name for CalculateAllInOne." in about_html, "About page must reconcile the public brand name with the source-project name"
assert "CalculatesAll is the public site name for CalculateAllInOne. Free browser tools cover adult BMI, Zakat, EMI, profit and loss, dates, unit conversion and Tasbih counting. Each relevant page explains its method and limits." in about_html, "About page must state the core calculators and their browser-based scope clearly"
for page_name, page_html in (("About", about_html), ("Contact", output_for_url(SITE + "/contact/").read_text(encoding="utf-8")), ("Methodology", output_for_url(SITE + "/methodology/").read_text(encoding="utf-8"))):
    assert '"@id":"' + SITE + '/#organization"' in page_html and '"@id":"' + SITE + '/#maintainer"' in page_html, f"{page_name} page should include the canonical organization and maintainer entities"
about_main_match = re.search(r"<main\b[^>]*>(.*?)</main>", about_html, re.S)
assert about_main_match, "About page should have a main content landmark"
about_main_html = re.sub(r"<script\b.*?</script>", " ", about_main_match.group(1), flags=re.S)
about_text = html_lib.unescape(re.sub(r"<[^>]+>", " ", about_main_html))
about_words = re.findall(r"\b[\w'-]+\b", about_text)
assert 420 <= len(about_words) <= 700, f"About page should provide concise, substantive project information (420-700 words), got {len(about_words)}"
assert about_html.count("<h1") == 1, "About page must have exactly one H1"
about_headings = ["Who maintains CalculatesAll?", "What calculators and tools are available?", "How are calculator methods and changes checked?", "What happens to calculator inputs?", "What are the limits of these tools?", "How can a calculation issue be reported?"]
assert all(heading in about_html for heading in about_headings), "About page should have distinct, question-led sections that answer reader questions"
assert "The Query Calculator accepts defined plain-language time and date conversions" in about_html and "rejects unsupported questions instead of guessing" in about_html, "About page should describe the Query Calculator accurately and state its scope"
assert about_html.index("Who maintains CalculatesAll?") < about_html.index("What calculators and tools are available?") < about_html.index("How are calculator methods and changes checked?") < about_html.index("What happens to calculator inputs?") < about_html.index("What are the limits of these tools?") < about_html.index("How can a calculation issue be reported?"), "About sections should follow a clear reader-first sequence"
for href in ("/profit-loss-calculator/", "/discount-calculator/", "/emi-calculator/", "/age-calculator/", "/years-to-days-calculator/", "/query-calculator/", "/unit-converter/", "/bmi-calculator/", "/zakat-calculator/", "/percentage-difference-calculator/", "/methodology/", "/editorial-policy/", "/privacy/", "/contact/", "/money/", "/math/", "/time/", "/health/", "/worship/"):
    assert 'href="' + href + '"' in about_html, f"About page should link to the relevant site resource: {href}"
for href in ("https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight", "https://www.nist.gov/pml/owm/si-units-length", "https://openstax.org/books/principles-finance/pages/5-1-the-income-statement", "https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f2/technical-articles/ratio-analysis.html"):
    assert 'href="' + href + '"' in about_html and 'rel="noopener noreferrer"' in about_html, f"About source links should be explicit and safe: {href}"
assert 'href="mailto:malikadeelbhatti@gmail.com"' in about_html, "About page should provide a direct, verified correction contact"
assert re.search(r"<caption\b", about_html) and re.search(r"<th\s+scope=", about_html), "About page's assumptions table should have accessible caption and column headers"
assert "Every calculator is independently verified" not in about_html and "certified expert" not in about_html.lower(), "About page must not invent universal review or credential claims"
assert '<title>About CalculatesAll | Project, Methods &amp; Privacy</title>' in about_html, "About title should clearly identify the page and its useful scope"
assert 'name="description" content="Meet the CalculatesAll maintainer, explore free browser calculators, and review methods, privacy and contact information."' in about_html, "About meta description should accurately summarize the page"
def jsonld_nodes(page_html):
    nodes = []
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', page_html, re.S):
        value = json.loads(raw)
        nodes.extend(value.get("@graph", []) if isinstance(value, dict) and "@graph" in value else [value])
    return nodes

home_nodes = jsonld_nodes(home_html)
home_orgs = [node for node in home_nodes if node.get("@type") == "Organization" and node.get("name") == "CalculatesAll"]
assert len(home_orgs) == 1 and home_orgs[0].get("@id") == SITE + "/#organization", "Homepage must expose exactly one canonical CalculatesAll Organization entity"
home_sites = [node for node in home_nodes if node.get("@type") == "WebSite" and node.get("name") == "CalculatesAll"]
assert len(home_sites) == 1 and home_sites[0].get("@id") == SITE + "/#website", "Homepage must expose exactly one canonical WebSite entity"
assert home_sites[0].get("alternateName") == "CalculateAllInOne", "Homepage WebSite schema must identify CalculateAllInOne as the alternate source-project name"
assert home_orgs[0].get("description") == "Free browser-based calculators for adult BMI, Zakat, EMI, profit and loss, dates, unit conversions and a Tasbih counter. Clear formulas, no sign-up." and home_sites[0].get("description") == "Free browser-based calculators for adult BMI, Zakat, EMI, profit and loss, dates, unit conversions and a Tasbih counter. Clear formulas, no sign-up.", "Organization and WebSite descriptions must match the visible core calculator offering"
home_people = [node for node in home_nodes if node.get("@type") == "Person" and node.get("name") == "Muhammad Fayyaz Adeel"]
assert len(home_people) == 1 and home_people[0].get("@id") == SITE + "/#maintainer", "Homepage must expose exactly one canonical maintainer entity"
assert home_people[0].get("sameAs") == ["https://github.com/Beastmalik7424"], "Maintainer entity should link only to the verified public GitHub profile"
assert "CalculatesAll is a free online calculator" in home_html, "Homepage should state its free online calculator purpose in visible content"
about_nodes = jsonld_nodes(about_html)
about_pages = [node for node in about_nodes if node.get("@type") == "AboutPage"]
assert len(about_pages) == 1 and about_pages[0].get("mainEntity", {}).get("@id") == SITE + "/#organization", "About page should describe the project as its primary entity"
assert about_pages[0].get("about", {}).get("@id") == SITE + "/#maintainer", "About page should identify the actual maintainer as a related person"
assert not [node for node in about_nodes if node.get("@type") == "ProfilePage"], "Project About page should not be mislabelled as a personal profile page"
assert not [node for node in about_nodes if node.get("@type") == "WebPage"], "AboutPage is already a WebPage subtype and should not receive a duplicate generic WebPage node"
assert len([node for node in about_nodes if node.get("@type") in ("AboutPage", "WebPage", "ProfilePage")]) == 1, "About page should expose one page-level entity, not duplicate page nodes"
about_breadcrumbs = [node for node in about_nodes if node.get("@type") == "BreadcrumbList"]
assert len(about_breadcrumbs) == 1 and [item["name"] for item in about_breadcrumbs[0]["itemListElement"]] == ["Home", "About CalculatesAll"], "About page should expose a matching breadcrumb graph"
about_people = [node for node in about_nodes if node.get("@type") == "Person" and node.get("@id") == SITE + "/#maintainer"]
assert len(about_people) == 1 and "Malik Adeel Bhatti" in about_people[0].get("alternateName", []), "Maintainer schema must consistently include the publicly stated alternate name"
bmi_html = output_for_url(SITE + "/bmi-calculator/").read_text(encoding="utf-8")
bmi_nodes = jsonld_nodes(bmi_html)
bmi_pages = [node for node in bmi_nodes if node.get("@type") == "WebPage"]
assert len(bmi_pages) == 1, "English BMI page must expose exactly one WebPage entity"
assert "free bmi calculator online for adults" in bmi_html.lower(), "BMI page must state its online adult calculator purpose in natural visible copy"
bmi_page = bmi_pages[0]
assert bmi_page.get("@id") == SITE + "/bmi-calculator/#webpage", "BMI WebPage must have a stable page-specific @id"
assert bmi_page.get("author", {}).get("@id") == SITE + "/#maintainer", "BMI WebPage author must resolve to the visible maintainer"
assert bmi_page.get("publisher", {}).get("@id") == SITE + "/#organization", "BMI WebPage publisher must resolve to the site Organization"
assert bmi_page.get("isPartOf", {}).get("@id") == SITE + "/#website", "BMI WebPage must reference the canonical WebSite"
assert bmi_page.get("breadcrumb", {}).get("@id") == SITE + "/bmi-calculator/#breadcrumb", "BMI WebPage must reference its own breadcrumb entity"
assert bmi_page.get("citation") == ["https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight"], "BMI WebPage citations must match its visible WHO source"
bmi_breadcrumbs = [node for node in bmi_nodes if node.get("@type") == "BreadcrumbList"]
assert len(bmi_breadcrumbs) == 1 and bmi_breadcrumbs[0].get("@id") == SITE + "/bmi-calculator/#breadcrumb", "BMI page must expose one linked BreadcrumbList"
assert [item["name"] for item in bmi_breadcrumbs[0]["itemListElement"]] == ["Home", "Health", "BMI Calculator"], "BMI breadcrumb schema must match the visible page hierarchy"
assert "Maintained by <a" in bmi_html and "Muhammad Fayyaz Adeel" in bmi_html and 'href="/about/"' in bmi_html, "BMI page schema author must be supported by a visible maintainer byline"
assert 'href="https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight"' in bmi_html, "BMI structured citation must be visible on the page"
assert "category using the unrounded BMI" in bmi_html and "rounds only the displayed number to one decimal place" in bmi_html, "BMI guidance must distinguish exact category thresholds from rounded display values"
assert "rounds BMI to one decimal place before assigning the displayed category" not in bmi_html, "BMI guidance must not claim that rounded values determine the category"
health_html = output_for_url(SITE + "/health/").read_text(encoding="utf-8")
assert "unrounded BMI" in health_html and "rounds only the displayed number to one decimal place" in health_html, "Health hub BMI guidance must match the exact-threshold calculator behavior"
assert not [node for node in bmi_nodes if node.get("@type") == "WebApplication"], "BMI page must not restore ineligible WebApplication rich-result markup"
profit_html = output_for_url(SITE + "/profit-loss-calculator/").read_text(encoding="utf-8")
profit_nodes = jsonld_nodes(profit_html)
profit_orgs = [node for node in profit_nodes if node.get("@type") == "Organization" and node.get("name") == "CalculatesAll"]
assert len(profit_orgs) == 1 and profit_orgs[0].get("@id") == SITE + "/#organization", "Profit and Loss page must reference one canonical Organization entity"
assert re.search(r"profit.{0,40}loss", profit_html, re.IGNORECASE), "Profit and Loss page should open with a concise definition and calculation scope"
assert 'href="https://openstax.org/books/introduction-business/pages/14-5-the-income-statement"' in profit_html, "Profit and Loss page should cite the checked OpenStax inventory and income-statement source"
assert 'href="https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f2/technical-articles/ratio-analysis.html"' in profit_html, "Profit and Loss page should cite ACCA ratio-analysis guidance"
assert "Markup versus margin at a glance" in profit_html and "<table" in profit_html, "Profit and Loss page should include a useful comparison table"
contact_html = output_for_url(SITE + "/contact/").read_text(encoding="utf-8").lower()
for phrase in ("page url", "input values", "expected result", "sensitive personal information", "privacy policy", "editorial policy",
               "single public contact point", "independently maintained by muhammad fayyaz adeel",
               "six concrete items", "browser name and device type", "no guaranteed reply time",
               "passwords", "one-time codes", "medical records", "keyboard, screen reader or mobile browser",
               "commercial and advertising enquiries", "clear, reproducible reports"):
    assert phrase in contact_html, f"Contact page should explain safe, reproducible issue reporting: {phrase}"
assert contact_html.count("how to report a calculation issue") == 1, "Contact page should have one clear issue-reporting section"
assert 'href="mailto:' in contact_html, "Contact page must retain its direct email link"
profit_html = output_for_url(SITE + "/profit-loss-calculator/").read_text(encoding="utf-8")
assert "Maintained by <a" in profit_html and "Muhammad Fayyaz Adeel" in profit_html and 'href="/about/"' in profit_html, "Calculator guide should have an honest maintainer byline"
assert any(node.get("@type") == "WebPage" and node.get("author", {}).get("@id") == SITE + "/#maintainer" for node in profit_nodes), "Calculator WebPage schema should reference the named maintainer"
assert '"description":"Free browser-based calculators for adult BMI, Zakat, EMI, profit and loss, dates, unit conversions and a Tasbih counter. Clear formulas, no sign-up."' in profit_html, "Calculator schema should use the same organization description as the homepage"
# Only pages flagged by the completed crawler get metadata changes; keep copy page-specific.
for path in ("/affiliate-disclosure/", "/compound-interest-calculator/", "/contact/", "/date-calculator/", "/discount-calculator/", "/fraction-calculator/", "/stopwatch/", "/worship/", "/zakat-calculator/"):
    page_html = output_for_url(SITE + path).read_text(encoding="utf-8")
    meta = re.search(r'<meta name="description" content="([^"]+)"', page_html)
    assert meta and 120 <= len(html_lib.unescape(meta.group(1))) <= 160, f"Flagged English description should be specific and 120-160 characters: {path}"
for path in ("/about/", "/contact/", "/health/", "/terms/", "/time/"):
    page_html = output_for_url(SITE + path).read_text(encoding="utf-8")
    title = re.search(r"<title>([^<]+)</title>", page_html)
    assert title and 30 <= len(html_lib.unescape(title.group(1))) <= 60, f"Flagged page title should clearly identify its purpose: {path}"
for path in ("/ur/age-calculator/", "/ur/bmi-calculator/", "/ur/discount-calculator/", "/ur/profit-loss-calculator/", "/ur/standard-calculator/", "/ur/stopwatch/", "/ur/tasbih-counter/", "/ur/unit-converter/", "/ur/zakat-calculator/"):
    page_html = output_for_url(SITE + path).read_text(encoding="utf-8")
    meta = re.search(r'<meta name="description" content="([^"]+)"', page_html)
    assert meta and 120 <= len(html_lib.unescape(meta.group(1))) <= 160, f"Flagged Urdu description should be complete and page-specific: {path}"
urdu_age_html = output_for_url(SITE + "/ur/age-calculator/").read_text(encoding="utf-8")
urdu_age_title = re.search(r"<title>([^<]+)</title>", urdu_age_html)
assert urdu_age_title and len(html_lib.unescape(urdu_age_title.group(1))) >= 30, "Urdu age calculator title should describe its result"
query_html = output_for_url(SITE + "/query-calculator/").read_text(encoding="utf-8")
assert 'value="How many days are in 5 years?"' in query_html, "Query Calculator should start with a complete natural-language question, not a number-only prompt"
assert "5 years is how many days?" in query_html, "Query Calculator must show the full forward natural-language variant"
assert "How many years are in 2,555 days?" in query_html, "Query Calculator must show the full reverse natural-language variant"
assert "How many hours are in 3 weeks?" in query_html, "Query Calculator should demonstrate a full sentence outside the years-to-days topic"
assert query_html.index('id="qt-question"') < query_html.index("Calculate Answer") < query_html.index("Examples:"), "Query Calculator must keep the primary action before the expanded example copy"
years_html = output_for_url(SITE + "/years-to-days-calculator/").read_text(encoding="utf-8")
assert re.search(r'<input[^>]*id="yd-value"[^>]*type="text"[^>]*inputmode="text"', years_html), "Years-to-Days generated markup must accept text questions without a focus-time type swap"
assert "GSC-informed" not in years_html and "Search Console queries" not in years_html, "Years-to-Days visible content must not claim an unverified Search Console source"
assert "Last updated: 2026-12-16" in years_html, "Years-to-days visible update date must match the verified 16 December 2026 GSC-backed content refresh"
assert "How many days are in 5 years?" in years_html, "Years-to-days page must answer the five-year conversion immediately after the calculator"
assert "<strong>5 years = 1,825 days</strong>" in years_html and "<strong>1,826.25 days</strong>" in years_html and "<strong>1,826.2125 days</strong>" in years_html, "The visible five-year answer must show all three documented year conventions"
assert "3,652.425 days" in years_html and "Days to years" in years_html, "The page must cover the ten-year example and reverse-conversion mode"
assert years_html.index('id="yd-result"') < years_html.index('id="years-days-quick-answer"') < years_html.index("Quick reference: years to days"), "The answer block must remain after the calculator and before the reference content"
assert all(value in years_html for value in ("8,760", "8,766", "8,765.82")), "24-year reference must show all three documented day conventions"
assert "24 years contain exactly 288 calendar months" in years_html, "24-year month conversion must be explicit and mathematically exact"
assert "Years to months: quick reference" in years_html, "Years-to-days page must include the months conversion reference table"
assert "<title>Years to Days Calculator | How Many Days in X Years?</title>" in years_html, "Years-to-Days title should match the observed how-many-days-in-years search intent"
_years_snippet = "How many days are in 5 years? Convert years to days or days to years with 365, 365.25 or 365.2425. Exact dates count leap days."
assert f'<meta name="description" content="{_years_snippet}">' in years_html, "Years-to-Days search snippet must accurately describe supported conversion methods and exact dates"
assert f'<meta property="og:description" content="{_years_snippet}">' in years_html, "Years-to-Days Open Graph description must match the search snippet"
assert f'<meta name="twitter:description" content="{_years_snippet}">' in years_html, "Years-to-Days Twitter description must match the search snippet"
assert "Days to years" in years_html and "1,009 days" in years_html and "2 years, 9 months and 4.58 days" in years_html, "Years-to-Days page should explain the reverse conversion example and month estimate"
assert "Quick reference: years to days" in years_html, "Years-to-Days page should include a scannable reference table"
for phrase in (
    "How many days are in 13 years?",
    "How many days in 19 years?",
    "How many days in 30 years?",
    "How many years are in 4,745 days?",
    "10,000",
):
    assert phrase in years_html, "Years-to-Days page is missing a common question example: " + phrase
assert years_html.count('scope="row" class="border-b p-3"') == 138, "All 27 quick, 38 additional year, 14 month and 59 reverse-day reference rows must be present without overlap"
assert 'id="days-years-full-reference"' in years_html, "Reverse day-to-years reference must be collapsible rather than exposing all 58 rows by default"
assert "Show 45 additional day-to-years examples" in years_html, "Expanded reverse reference should disclose the 45 additional examples"
_reverse_4745_row = '<tr><th scope="row" class="border-b p-3">4,745</th><td class="border-b p-3">13.0000</td><td class="border-b p-3">12.9911</td><td class="border-b p-3">12.9914</td></tr>'
assert _reverse_4745_row in years_html, "The GSC-observed 4,745-day reverse-conversion answer must be in the compact reference"
assert "4,745 days is 13 years" in years_html and "12.9911 years" in years_html and "12.9914 years" in years_html, "The visible FAQ must distinguish all three reverse-conversion methods"

assert "Show 38 additional years-to-days examples" in years_html, "The expanded reference must advertise only 38 additional values while the two tables cover 65 distinct years"
assert '<tr><th scope="row" class="border-b p-3">12</th><td class="border-b p-3">4,380</td><td class="border-b p-3">4,383</td><td class="border-b p-3">4,382.91</td></tr>' in years_html, "The 12-year row must show all three year conventions"
# Keep the expanded reference values independently reproducible from the three conversion formulas.
_year_4_row = '<tr><th scope="row" class="border-b p-3">4</th><td class="border-b p-3">1,460</td><td class="border-b p-3">1,461</td><td class="border-b p-3">1,460.97</td></tr>'
_year_7_row = '<tr><th scope="row" class="border-b p-3">7</th><td class="border-b p-3">2,555</td><td class="border-b p-3">2,556.75</td><td class="border-b p-3">2,556.6975</td></tr>'
_year_9_row = '<tr><th scope="row" class="border-b p-3">9</th><td class="border-b p-3">3,285</td><td class="border-b p-3">3,287.25</td><td class="border-b p-3">3,287.1825</td></tr>'
_year_15_row = '<tr><th scope="row" class="border-b p-3">15</th><td class="border-b p-3">5,475</td><td class="border-b p-3">5,478.75</td><td class="border-b p-3">5,478.6375</td></tr>'
_year_19_row = '<tr><th scope="row" class="border-b p-3">19</th><td class="border-b p-3">6,935</td><td class="border-b p-3">6,939.75</td><td class="border-b p-3">6,939.6075</td></tr>'
_year_24_row = '<tr><th scope="row" class="border-b p-3">24</th><td class="border-b p-3">8,760</td><td class="border-b p-3">8,766</td><td class="border-b p-3">8,765.82</td></tr>'
assert years_html.count(_year_4_row) == 1, "The 4-year row must appear only once across the reference tables"
assert years_html.count(_year_7_row) == 1, "The 7-year row must appear only once across the reference tables"
assert years_html.count(_year_9_row) == 1, "The 9-year row must appear only once across the reference tables"
assert years_html.count(_year_15_row) == 1, "The 15-year row must appear only once across the reference tables"
assert years_html.count(_year_19_row) == 1, "The 19-year row must appear only once across the reference tables"
assert years_html.count(_year_24_row) == 1, "The 24-year row must appear only once across the reference tables"
assert '<tr><th scope="row" class="border-b p-3">24</th><td class="border-b p-3">288</td></tr>' in years_html, "The years-to-months table must convert 24 years to 288 months"
assert years_html.count("<summary") >= 4, "Years-to-Days FAQs must remain visible as concise collapsible questions"
years_faq_html = years_html.split("Common questions", 1)[1]
assert "How many days are in 10 years?" in years_faq_html and "3,652.425 days" in years_faq_html and "1 January 2020 to 1 January 2030 spans 3,653 days" in years_faq_html, "The 10-year question must be answered in the visible FAQ, not only guide prose"
assert "For exact calendar dates, this calculator counts whole calendar days between anniversaries." in years_html, "Exact calendar explanation must use the approved wording"
assert "For this calculator’s date-only anniversary method" not in years_html, "Obsolete date-only anniversary wording must be removed"
assert years_html.index('id="years-days-form"') < years_html.index("Quick reference: years to days") < years_html.index("Show 38 additional years-to-days examples"), "Calculator and short reference must precede the expanded table"
for phrase in (
    "Choose a conversion method",
    "Days = Years × Selected days per year.",
    "Exact calendar years from a start date",
    "29 February 2024 plus one year ends exclusively on 1 March 2025, after 366 days.",
    "Results display up to eight decimal places.",
    "Inputs range from 0 to 1,000,000.",
):
    assert phrase in years_html, f"Years-to-Days guide must preserve verified method, precision and input-limit detail: {phrase}"
_reverse_day_examples = (
    "1,068 2.9260 2.9240 2.9241",
    "1,188 3.2548 3.2526 3.2526",
    "1,297 3.5534 3.5510 3.5511",
    "2,600 7.1233 7.1184 7.1186",
    "2,504 6.8603 6.8556 6.8557",
)
_years_text = html_lib.unescape(re.sub(r"<[^>]+>", " ", years_html))
_years_text = re.sub(r"\s+", " ", _years_text).strip()
_missing_reverse_days = [value for value in _reverse_day_examples if value not in _years_text]
_table_pos = _years_text.find("Worked reference: days to years")
assert not _missing_reverse_days, f"Missing reverse day-count examples {_missing_reverse_days}; actual table text: {_years_text[_table_pos:_table_pos + 800]}"
assert "How many years and months are in 1,188 days?" in years_html and "3 years, 3 average months and 0.96 days" in years_html, "The 1,188-day reverse estimate must remain as a worked example"
assert "29,200" in years_html and "29,220" in years_html and "29,219.4" in years_html, "The 80-year row must show all verified conversion methods"
assert "36,500" in years_html and "36,525" in years_html and "36,524.25" in years_html, "The 100-year row must show all verified conversion methods"
assert all(value in years_html for value in ("1,460", "1,461", "1,460.97", "4,015", "4,017.75", "4,017.6675", "4,745", "4,748.25", "4,748.1525")), "Quick reference table should include the 11- and 13-year conversions for all methods"
assert years_html.count("<summary") == 20, "The page must have fifteen distinct FAQs plus two collapsible reference tables"
for question in ("Which year length should I choose?", "Does exact calendar mode include leap days?", "Can I convert days to years?", "Can exact calendar mode use decimal years?", "How many days are in 13 years?", "How many years are in 4,745 days?", "How many days are in 11 years?", "How many days are in 14 years?", "How many days are in 16 years?", "How many days are in 18 years?"):
    assert question in years_html, f"Missing behavior-accurate FAQ: {question}"
# GSC 24–26 Nov 2026 exposed direct queries for 1, 2.5, 6 and 17 years.
# Keep those exact answers visible in the compact reference, not only the collapsed table.
_quick_start = years_html.index("Quick reference: years to days")
_quick_end = years_html.index('<details id="years-days-full-reference"', _quick_start)
_quick_html = years_html[_quick_start:_quick_end]
_gsc_quick_rows = {
    "1": ("365", "365.25", "365.2425"),
    "2.5": ("912.5", "913.125", "913.10625"),
    "6": ("2,190", "2,191.5", "2,191.455"),
    "17": ("6,205", "6,209.25", "6,209.1225"),
}
for _years, (_simple, _julian, _average) in _gsc_quick_rows.items():
    _row = (
        '<tr><th scope="row" class="border-b p-3">' + _years + '</th>'
        '<td class="border-b p-3">' + _simple + '</td>'
        '<td class="border-b p-3">' + _julian + '</td>'
        '<td class="border-b p-3">' + _average + '</td></tr>'
    )
    assert _row in _quick_html, f"Missing compact GSC-aligned quick-reference row for {_years} years"
    assert Decimal(_years) * Decimal("365") == Decimal(_simple.replace(",", "")), _years
    assert Decimal(_years) * Decimal("365.25") == Decimal(_julian.replace(",", "")), _years
    assert Decimal(_years) * Decimal("365.2425") == Decimal(_average.replace(",", "")), _years
# Lock the calculator-first DOM order and core controls while SEO copy/table data evolves.
assert years_html.index('id="years-days-form"') < years_html.index('id="yd-value"') < years_html.index('id="yd-submit"') < years_html.index('id="yd-result"') < _quick_start
assert 'id="yd-direction"' in years_html and 'id="yd-method"' in years_html and 'id="yd-start-date"' in years_html

# Keep the reference table useful for common year counts, and verify each value with Decimal.
_year_reference_expected = {
    "1.5": ("547.5", "547.875", "547.86375"),
    "4": ("1,460", "1,461", "1,460.97"),
    "9": ("3,285", "3,287.25", "3,287.1825"),
    "15": ("5,475", "5,478.75", "5,478.6375"),
    "25": ("9,125", "9,131.25", "9,131.0625"),
    "14": ("5,110", "5,113.5", "5,113.395"),
    "16": ("5,840", "5,844", "5,843.88"),
    "21": ("7,665", "7,670.25", "7,670.0925"),
    "32": ("11,680", "11,688", "11,687.76"),
    "40": ("14,600", "14,610", "14,609.7"),
    "60": ("21,900", "21,915", "21,914.55"),
    "74": ("27,010", "27,028.5", "27,027.945"),
    "65": ("23,725", "23,741.25", "23,740.7625"),
    "8": ("2,920", "2,922", "2,921.94"),
    "17": ("6,205", "6,209.25", "6,209.1225"),
    "18": ("6,570", "6,574.5", "6,574.365"),
    "22": ("8,030", "8,035.5", "8,035.335"),
    "23": ("8,395", "8,400.75", "8,400.5775"),
    "28": ("10,220", "10,227", "10,226.79"),
    "36": ("13,140", "13,149", "13,148.73"),
}
for _years, (_simple, _julian, _average) in _year_reference_expected.items():
    _row = (
        '<tr><th scope="row" class="border-b p-3">' + _years + '</th>'
        '<td class="border-b p-3">' + _simple + '</td>'
        '<td class="border-b p-3">' + _julian + '</td>'
        '<td class="border-b p-3">' + _average + '</td></tr>'
    )
    assert _row in years_html, f"Missing verified quick-reference row for {_years} years"
    assert Decimal(_years) * Decimal("365") == Decimal(_simple.replace(",", "")), _years
    assert Decimal(_years) * Decimal("365.25") == Decimal(_julian.replace(",", "")), _years
    assert Decimal(_years) * Decimal("365.2425") == Decimal(_average.replace(",", "")), _years
assert '<option value="365.25">Julian average (365.25)</option>' in years_html, "The calculator UI must expose the Julian average as a selectable method"
assert "NASA/JPL astrodynamic parameters" in years_html and "U.S. Naval Observatory leap-year guidance" in years_html, "The year definitions must cite authoritative primary sources"
# The standalone EMI page must use the shared SVG favicon instead of triggering a missing /favicon.ico request.
emi_html = output_for_url(SITE + "/emi-calculator/").read_text(encoding="utf-8")
emi_head = re.search(r"<head\b[^>]*>(.*?)</head>", emi_html, re.S | re.I)
assert emi_head, "EMI page must have a valid head element"
assert re.match(r"\s*<meta\s+charset=", emi_head.group(1), re.I), "EMI page UTF-8 charset must be the first head element"
assert not re.search(r"\r?\n[ \t\r]*\r?\n", emi_head.group(1)), "EMI head must not contain blank-line pollution"
assert re.search(r'<main\b[^>]*\bid="main"[^>]*>', emi_html, re.I), "EMI page main landmark must have the stable main ID"
assert '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">' in emi_html, "EMI calculator must use the site's existing favicon asset"
# Category hubs are indexable when their explanatory sections and tool links are present.
for hub in ("/money/", "/health/", "/math/", "/time/", "/worship/"):
    assert SITE + hub in sitemap_urls, f"Substantive category hub should be indexable: {hub}"
# Localized homepages remain noindex until their translated tool journeys receive competent review.
for locale_home in ("/ar/", "/hi/", "/es/", "/fr/", "/ur/"):
    locale_file = ROOT / locale_home.strip("/") / "index.html"
    assert locale_file.is_file(), f"Localized homepage missing: {locale_home}"
    locale_html = locale_file.read_text(encoding="utf-8")
    assert 'name="robots" content="noindex, follow"' in locale_html, f"Unreviewed localized homepage must stay noindex: {locale_home}"
    assert SITE + locale_home not in sitemap_urls, f"Unreviewed localized homepage must not be in sitemap: {locale_home}"
for url in urls:
    page = output_for_url(url)
    assert page.is_file(), f"Sitemap URL has no generated HTML: {url} -> {page}"
    html = page.read_text(encoding="utf-8")
    assert "Last reviewed: 2026-10-18" not in html and "آخری جائزہ: 2026-10-18" not in html, f"Unverified blanket review date remains: {url}"
    title_match = re.search(r"<title>([^<]+)</title>", html)
    desc_match = re.search(r'<meta name="description" content="([^"]+)"', html)
    assert title_match, f"Missing title: {url}"
    assert desc_match, f"Missing description: {url}"
    titles[url] = title_match.group(1)
    descriptions[url] = desc_match.group(1)
    assert 70 <= len(descriptions[url]) <= 160, f"Meta description length outside 70-160 characters: {url} ({len(descriptions[url])})"
    if url == SITE + "/zakat-calculator/":
        assert html_lib.unescape(descriptions[url]) == "Estimate Zakat in PKR or other currencies with Hanafi or Sayyid Sistani's limited Ja'fari method. Add cash, wallets, gold, silver and eligible debts.", "Zakat description must preserve the approved search-intent copy after HTML escaping"
    if url in {SITE + path for path in ("/age-calculator/", "/unit-converter/", "/profit-loss-calculator/", "/tasbih-counter/", "/discount-calculator/", "/stopwatch/")}:
        for attr, name, expected in (
            ("property", "og:title", title_match.group(1)),
            ("property", "og:description", desc_match.group(1)),
            ("name", "twitter:title", title_match.group(1)),
            ("name", "twitter:description", desc_match.group(1)),
        ):
            social = re.search('<meta ' + attr + '="' + name + '" content="([^"]*)"', html)
            assert social and html_lib.unescape(social.group(1)) == html_lib.unescape(expected), f"Stale {name} on {url}"
    assert "Review the formula, worked example and limits before relying on the result" not in descriptions[url], f"Generic irrelevant metadata appended: {url}"
    if url == SITE + "/profit-loss-calculator/":
        assert title_match.group(1) == "Profit and Loss Calculator | Markup and Margin", (
            "Profit and Loss title must be complete and descriptive."
        )
    if url == SITE + "/tasbih-counter/":
        assert html_lib.unescape(title_match.group(1)) == "Tasbih Calculator Online | Dhikr Counter | CalculatesAll", (
            "Tasbih title must reflect relevant user search intent without keyword stuffing."
        )
        assert desc_match.group(1) == "Free Tasbih calculator and digital Tasbih counter for Zikr, Dhikr or Tasbeeh. Set 33, 99, 100, undo taps, save on-device when available.", (
            "Tasbih description must be specific, useful and aligned with the page."
        )
    if url == SITE + "/age-calculator/":
        assert html_lib.unescape(title_match.group(1)) == "Age Calculator by Date of Birth | CalculatesAll", (
            "Age calculator title must communicate its exact-age use case."
        )
        assert desc_match.group(1) == "Age calculator by date of birth: calculate exact years, months and days, plus total days lived as of today, with leap-year rules explained.", (
            "Age calculator description must be useful and page-specific."
        )
    if url == SITE + "/unit-converter/":
        assert title_match.group(1) == "Unit Converter | Weight, Length &amp; Temperature", (
            "Unit converter title must describe its supported conversion categories."
        )
        assert desc_match.group(1) == "Convert kilograms, grams, pounds, ounces, metric and imperial lengths, and Celsius, Fahrenheit or Kelvin. See formulas, examples and input limits.", (
            "Unit converter description must match supported conversions and search intent."
        )
        assert len(title_match.group(1)) <= 59, "Unit converter title should remain concise"
        assert "How do I convert centimeters to inches?" in html, "Unit converter must answer the high-demand cm-to-inches query"
        assert "How do I convert kilograms to pounds?" in html, "Unit converter must answer the high-demand kg-to-lbs query"
        assert "One inch is exactly 2.54 centimeters." in html, "Centimeter/inch conversion must use the exact NIST relationship"
        assert "0.45359237 kg" in html, "Kilogram/pound conversion must include the exact reference relationship"
    if url == SITE + "/discount-calculator/":
        assert html_lib.unescape(title_match.group(1)) == "Discount Calculator: Sale Price & Savings | CalculatesAll"
        assert desc_match.group(1) == "Calculate your discount amount, final sale price and total savings from the original price and discount percentage. See the formula and a worked example."
    if url == SITE + "/stopwatch/":
        assert html_lib.unescape(title_match.group(1)) == "Free Online Stopwatch | CalculatesAll"
        assert desc_match.group(1) == "Use a free online stopwatch in your browser with start, stop and reset controls. Measure elapsed time to hundredths of a second without installing an app."
    assert html.count("<h1") == 1, f"Expected exactly one primary heading: {url}"
    assert f'<link rel="canonical" href="{url}">' in html, f"Canonical mismatch: {url}"
    assert '<meta name="robots" content="index, follow, max-snippet:-1">' in html, f"Page not indexable: {url}"
# Keep titles specific to each calculator's actual job, without promising unsupported features.
EXPECTED_INTENT_TITLES = {
    "/zakat-calculator/": "Pakistan Zakat Calculator | Hanafi & Sistani Ja'fari",
    "/query-calculator/": "Time & Date Query Calculator | CalculatesAll",
    "/percentage-calculator/": "Percentage Calculator: What Is X% of Y? | CalculatesAll",
    "/fraction-calculator/": "Fraction Calculator: Simplify Answers 2026",
    "/compound-interest-calculator/": "Compound Interest Calculator: Growth Estimate 2026",
    "/date-calculator/": "Date Difference Calculator: Days Between Dates 2026",
    "/money/": "Money Calculators: EMI, Zakat, Profit | CalculatesAll",
    "/math/": "Math Calculators and Unit Converters | CalculatesAll",
}
for path, expected_title in EXPECTED_INTENT_TITLES.items():
    page_html = output_for_url(SITE + path).read_text(encoding="utf-8")
    title = re.search(r"<title>(.*?)</title>", page_html, re.S)
    assert title and html_lib.unescape(title.group(1)) == expected_title, f"Search-intent title mismatch: {path}"
    title_limit = 60
    assert len(expected_title) <= title_limit, f"Search-intent title too long: {path}"
    for attr, name in (("property", "og:title"), ("name", "twitter:title")):
        social = re.search('<meta ' + attr + '="' + name + '" content="([^"]*)"', page_html)
        assert social and html_lib.unescape(social.group(1)) == expected_title, f"Stale {name}: {path}"

date_html = output_for_url(SITE + "/date-calculator/").read_text(encoding="utf-8")
expected_date_description = "Compare dates with elapsed or inclusive day counts, calendar years, months and days, and decimal weeks. Gregorian leap-year and month-end rules are explained."
description = re.search(r'<meta name="description" content="([^"]*)"', date_html)
assert description and html_lib.unescape(description.group(1)) == expected_date_description, "Date calculator description must explain elapsed/inclusive counts, calendar breakdown and weeks"
for attr, name in (("property", "og:description"), ("name", "twitter:description")):
    social = re.search('<meta ' + attr + '="' + name + '" content="([^"]*)"', date_html)
    assert social and html_lib.unescape(social.group(1)) == expected_date_description, f"Stale {name} on date calculator"

query_page = output_for_url(SITE + "/query-calculator/").read_text(encoding="utf-8")
assert "How many years and days are in 115 months?" in query_page, "Query Calculator should show a complete month-conversion question"
assert "Pakistan independence date query" in query_page and "14 August 1947" in query_page, "Query Calculator should explain the supported Pakistan date lookup"
assert "exact calendar days require a start date" in query_page, "Month-to-day estimates must disclose the calendar limitation"

# Important calculator controls need stable form names for native form semantics and progressive fallback.
age_html = output_for_url(SITE + "/age-calculator/").read_text(encoding="utf-8")
assert 'id="a-dob" name="dob" type="date"' in age_html, "Age input must expose a stable form name"
bmi_html = output_for_url(SITE + "/bmi-calculator/").read_text(encoding="utf-8")
for control_name in ("bmi-height-unit", "bmi-weight-unit", "b-kg", "b-lb", "b-cm", "b-ft", "b-in"):
    assert 'name="' + control_name + '"' in bmi_html, f"BMI control missing form name: {control_name}"
assert 'id="bmi-height-cm"' in bmi_html and 'id="bmi-height-ftin"' in bmi_html, "BMI height mode radios are required"
assert 'id="b-kg-error"' in bmi_html and 'aria-describedby="b-cm-error"' in bmi_html, "BMI fields need associated error messages"
assert 'id="b-ft" name="b-ft"' in bmi_html and 'type="text" inputmode="numeric" pattern="[0-9]+"' in bmi_html, "Feet input must preserve raw text for strict validation"
assert 'id="b-kg" name="b-kg"' in bmi_html and 'type="text" inputmode="decimal" pattern="[0-9]+([.][0-9]+)?"' in bmi_html, "Weight input must preserve raw text for strict validation"
assert 'id="b-lb"' in bmi_html and 'id="bmi-weight-lb"' in bmi_html, "Target BMI page must offer pounds alongside kilograms"
assert "<title>Adult BMI Calculator | kg, lb, cm &amp; ft/in | CalculatesAll</title>" in bmi_html, "BMI title must be complete and unique"
assert "This calculator and its explanations are for general information only. They are not a medical diagnosis, individual risk assessment or substitute for professional medical advice." in bmi_html, "English BMI disclaimer must be visible in page content"
assert "Metric formula: BMI = weight in kilograms" in bmi_html and "U.S. customary formula: BMI = 703" in bmi_html, "English BMI guide must document metric and U.S. customary formulas"
urdu_bmi_html = output_for_url(SITE + "/ur/bmi-calculator/").read_text(encoding="utf-8")
for control_name in ("bmi-height-unit", "bmi-weight-unit", "b-kg", "b-lb", "b-cm", "b-ft", "b-in"):
    assert 'name="' + control_name + '"' in urdu_bmi_html, f"Urdu BMI control missing form name: {control_name}"
assert 'id="b-lb"' in urdu_bmi_html and 'id="bmi-weight-lb"' in urdu_bmi_html, "Urdu BMI page must offer pounds alongside kilograms"
assert "BMI ایک عمومی اسکریننگ پیمانہ ہے" in urdu_bmi_html, "Urdu BMI disclaimer is required"
# Calculator shortcuts now use the shared in-header carousel rather than a dropdown.
assert 'class="ca-calculator-carousel"' in urdu_bmi_html, "Urdu pages must expose the calculator shortcut carousel"
english_menu_html = output_for_url(SITE + "/bmi-calculator/").read_text(encoding="utf-8")
assert 'class="ca-calculator-carousel"' in english_menu_html, "English pages must expose the calculator shortcut carousel"
assert 'data-tool-shortcut="bmi-calculator"' in english_menu_html, "Current calculator shortcut must remain available"
assert len(titles.values()) == len(set(titles.values())), "Duplicate page titles found: " + repr(titles)
assert len(descriptions.values()) == len(set(descriptions.values())), "Duplicate meta descriptions found: " + repr(descriptions)
# The root URL is the site homepage, not a duplicate Standard Calculator landing page.
home_url = SITE + "/"
assert titles[home_url].startswith("CalculatesAll |"), (
    "Homepage title must identify the site and its broad purpose, not a single calculator: " + titles[home_url]
)
assert "Standard Calculator" not in titles[home_url], (
    "Homepage title incorrectly targets the Standard Calculator page."
)
assert descriptions[home_url].startswith("Free online calculators for"), (
    "Homepage description should describe the site's main calculator/tool categories."
)
# Bing Webmaster ownership verification must be present in the delivered homepage head.
home_html = output_for_url(home_url).read_text(encoding="utf-8")
bing_tag = '<meta name="msvalidate.01" content="07D62A8BA67BA474B5A13A27E6770782" />'
head_match = re.search(r"<head\b[^>]*>(.*?)</head>", home_html, re.S | re.I)
body_match = re.search(r"<body\b", home_html, re.I)
assert head_match and body_match and head_match.start() < body_match.start(), (
    "Homepage must have a valid head before body for Bing verification."
)
assert home_html.count(bing_tag) == 1 and bing_tag in head_match.group(1), (
    "Bing verification meta tag must appear exactly once inside the homepage head."
)
# Homepage organization/entity signals and descriptive brand navigation must be machine-readable.
assert 'aria-label="CalculatesAll home page"' in home_html, "Brand link should describe its homepage destination"
assert 'href="mailto:' in home_html, "Homepage should expose a direct correction contact"
home_schemas = [
    json.loads(match.group(1))
    for match in re.finditer(r"""<script\b(?=[^>]*\btype=["']application/ld\+json["'])[^>]*>(.*?)</script>""", home_html, re.S | re.I)
]
organization_schema = next((schema for schema in home_schemas if schema.get("@type") == "Organization"), None)
assert organization_schema is not None, "Homepage Organization schema is required"
contact_point = organization_schema.get("contactPoint", {})
assert contact_point.get("@type") == "ContactPoint" and contact_point.get("email"), "Organization schema must expose the configured support email"
assert contact_point.get("url") == SITE + "/contact/", "Organization schema must link to the canonical contact page"
assert "CalculateAllInOne" in organization_schema.get("alternateName", []), "Organization schema must expose the verified source-project name as an alternate name"
assert "silver or gold Nisab" in home_html and "25.0 to 29.9" in home_html, "Homepage proof points must describe selectable Zakat methods and WHO adult BMI ranges"
# The Urdu root is a localized site homepage, not a standard-calculator landing page.
urdu_home_url = SITE + "/ur/"
ur_home_html = output_for_url(urdu_home_url).read_text(encoding="utf-8")
if urdu_home_url in sitemap_urls:
    assert titles[urdu_home_url].startswith("CalculatesAll |"), (
        "Urdu homepage title must identify the site and its broad purpose: " + titles[urdu_home_url]
    )
    assert "معیاری کیلکولیٹر" not in titles[urdu_home_url], (
        "Urdu homepage title incorrectly targets only the standard calculator."
    )
    ur_home_h1 = re.search(r"<h1[^>]*>(.*?)</h1>", ur_home_html, re.S)
    assert ur_home_h1 and "مفت آن لائن کیلکولیٹرز" in ur_home_h1.group(1), (
        "Urdu homepage H1 must describe the calculator collection."
    )
else:
    assert 'name="robots" content="noindex, follow"' in ur_home_html, (
        "Urdu homepage omitted from sitemap must be marked noindex."
    )
sitemap_urls = set(urls)
generated = set()
for page in ROOT.rglob("index.html"):
    rel = page.parent.relative_to(ROOT).as_posix()
    path = "/" + (rel + "/" if rel != "." else "")
    generated.add(SITE + path)
indexable_paths = [line.strip() for line in Path("indexable.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
noindex_paths = [line.strip() for line in Path("noindex.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
assert {SITE + path for path in indexable_paths} == sitemap_urls, "indexable.txt must exactly match sitemap URLs"
seo_report = Path("seo-build-report.txt").read_text(encoding="utf-8")
assert "Indexable pages: " + str(len(indexable_paths)) in seo_report, "SEO build report indexable count must match indexable.txt"
assert "Sitemap URLs: " + str(len(sitemap_urls)) in seo_report, "SEO build report sitemap count must match sitemap.xml"
assert not ({SITE + path for path in noindex_paths} & sitemap_urls), "noindex URLs must not appear in sitemap"
assert {SITE + path for path in indexable_paths + noindex_paths} == generated, (
    "Manifest/page mismatch. Missing manifests: " + repr(sorted(generated - {SITE + path for path in indexable_paths + noindex_paths})) +
    "; unexpected manifest URLs: " + repr(sorted({SITE + path for path in indexable_paths + noindex_paths} - generated))
)
for path in noindex_paths:
    page_html = output_for_url(SITE + path).read_text(encoding="utf-8")
    assert 'name="robots" content="noindex, follow"' in page_html, "noindex manifest page lacks robots tag: " + path
robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
assert "User-agent: *" in robots and "Allow: /" in robots
assert f"Sitemap: {SITE}/sitemap.xml" in robots
llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
assert llms.startswith("# CalculatesAll"), "Root llms.txt must be published as readable Markdown"
assert SITE + "/emi-calculator/" in llms, "llms.txt should reference the EMI calculator"
# Verify root-relative links point to generated pages or existing static assets.
broken = []
for page in ROOT.rglob("index.html"):
    html = page.read_text(encoding="utf-8")
    for href in re.findall(r'href="(/[^"]*)"', html):
        path = urlparse(href).path
        if path.startswith("/assets/"):
            target = ROOT / path.lstrip("/")
            if not target.is_file():
                broken.append((str(page), href))
        else:
            normalized = path.strip("/")
            target = ROOT / normalized / "index.html" if normalized else ROOT / "index.html"
            if not target.is_file():
                broken.append((str(page), href))
            elif path != "/" and not path.endswith("/"):
                broken.append((str(page), href + " (page URL missing trailing slash)"))
assert not broken, "Broken or non-canonical internal hrefs found: " + repr(broken[:20])
# Every indexable sitemap URL should have at least one crawlable incoming internal link.
# Count root-relative links; canonical tags are absolute and do not count as discovery links.
incoming = {url: set() for url in sitemap_urls}
for page in ROOT.rglob("index.html"):
    rel = page.parent.relative_to(ROOT).as_posix()
    source_url = SITE + "/" + (rel + "/" if rel != "." else "")
    html = page.read_text(encoding="utf-8")
    for href in re.findall(r'href="(/[^"]*)"', html):
        target = SITE + urlparse(href).path
        if target in incoming and target != source_url:
            incoming[target].add(source_url)
orphans = sorted(url for url, sources in incoming.items() if not sources)
assert not orphans, "Sitemap URLs without an incoming crawlable internal link: " + repr(orphans)
contact_html = (ROOT / "contact" / "index.html").read_text(encoding="utf-8")
assert 'href="mailto:' in contact_html, "Contact email must be a clickable mailto link"
terms_html = (ROOT / "terms" / "index.html").read_text(encoding="utf-8")
for required in (
    "Project operator. CalculatesAll is an independently maintained project.",
    "Muhammad Fayyaz Adeel is responsible for site updates and the correction process.",
    "Applicable law and disputes. These general terms do not designate an exclusive governing law or court venue.",
    "Mandatory laws and consumer protections that apply to you remain in effect.",
    'href="/contact/"',
):
    assert required in terms_html, "Terms page is missing transparent operator or legal-scope information: " + required
# Verify local image/script asset references resolve in the generated output.
for page in ROOT.rglob("index.html"):
    html = page.read_text(encoding="utf-8")
    for src in re.findall(r'src="(/assets/[^"]+)"', html):
        target = ROOT / urlparse(src).path.lstrip("/")
        assert target.is_file(), f"Broken local asset reference in {page}: {src}"
for required in ("/affiliate-disclosure/", "/about/", "/privacy/", "/contact/"):
    assert SITE + required in sitemap_urls, f"Required public page missing from sitemap: {required}"
vercel_config = json.loads(Path("vercel.json").read_text(encoding="utf-8"))
assert vercel_config.get("cleanUrls") is False, "Vercel cleanUrls must stay disabled so the Google ownership HTML file is served at its exact URL"
legacy_urdu_zakat_routes = [route for route in vercel_config.get("routes", []) if route.get("src") == r"^/ur/zakat/?$"]
assert len(legacy_urdu_zakat_routes) == 1, "Historical /ur/zakat URL must redirect to the current Urdu Zakat calculator"
legacy_urdu_zakat_route = legacy_urdu_zakat_routes[0]
assert legacy_urdu_zakat_route.get("status") == 301 and legacy_urdu_zakat_route.get("headers", {}).get("Location") == "/ur/zakat-calculator/", "Legacy Urdu Zakat URL must permanently redirect to its current canonical page"
route_list = vercel_config.get("routes", [])
legacy_route_index = route_list.index(legacy_urdu_zakat_route)
generic_slash_index = next(i for i, route in enumerate(route_list) if route.get("src") == r"^/(?!.*\.[^/]+$)(.*[^/])$")
assert legacy_route_index < generic_slash_index, "Legacy Urdu Zakat redirect must precede the generic trailing-slash rule"
assert SITE + "/ur/zakat-calculator/" in sitemap_urls, "Legacy Urdu Zakat redirect target must remain in the canonical sitemap"
csp_header = next(item["value"] for item in vercel_config["headers"][0]["headers"] if item["key"] == "Content-Security-Policy")
assert "https://news.google.com" not in csp_header.split(), (
    "CSP must not allow the unused Google Preferred Sources origin after its publisher integration was removed."
)
connect_src = re.search(r"(?:^|;)\s*connect-src\s+([^;]+)", csp_header)
assert connect_src and all(host in connect_src.group(1).split() for host in ("https://ep1.adtrafficquality.google", "https://ep2.adtrafficquality.google")), (
    "CSP connect-src must allow only the exact Google Ad Traffic Quality endpoints observed in production."
)
script_src = re.search(r"(?:^|;)\s*script-src\s+([^;]+)", csp_header)
assert script_src and "https://ep2.adtrafficquality.google" in script_src.group(1).split(), (
    "CSP script-src must allow the exact Google Ad Traffic Quality script host observed in production."
)
frame_src = re.search(r"(?:^|;)\s*frame-src\s+([^;]+)", csp_header)
assert frame_src and "https://ep2.adtrafficquality.google" in frame_src.group(1).split(), (
    "CSP frame-src must allow the exact Google SODAR iframe host observed in production."
)
img_src = re.search(r"(?:^|;)\s*img-src\s+([^;]+)", csp_header)
assert img_src and "https://ep1.adtrafficquality.google" in img_src.group(1).split(), (
    "CSP img-src must allow the exact Google Ad Traffic Quality image host observed in production."
)
assert "https://fazier.com" in img_src.group(1).split(), (
    "CSP img-src must allow the Fazier footer badge image host."
)
fazier_badge = re.search(r'<img\b[^>]*alt="Fazier badge"[^>]*>', home_html, re.S)
assert fazier_badge, "Homepage must render the Fazier footer badge."
fazier_badge_src = re.search(r'\bsrc="([^"]+)"', fazier_badge.group(0))
assert fazier_badge_src, "Fazier footer badge must have an image source."
fazier_badge_url = urlparse(fazier_badge_src.group(1))
assert fazier_badge_url.scheme == "https" and fazier_badge_url.netloc == "fazier.com", (
    "Fazier badge image must use the exact HTTPS host permitted by the img-src directive."
)
privacy_html = (ROOT / "privacy" / "index.html").read_text(encoding="utf-8")
assert not (ROOT / "marketplaces").exists(), "Internal marketplace setup guide must not be published"
assert SITE + "/marketplaces/" not in sitemap_urls, "Removed marketplace guide must not be in the sitemap"
for required_text in (
    "Google and other third-party vendors use advertising cookies to serve and measure ads based on a user's prior visits to this website or other websites",
    "Google's use of advertising cookies enables it and its partners to serve personalized or non-personalized ads",
    "DoubleClick",
    "No advertising consent banner is active",
    "does not store an advertising-consent preference",
    "December 17, 2026",
    "https://policies.google.com/technologies/partner-sites",
    "https://www.google.com/settings/ads",
    "https://www.aboutads.info",
    "No advertising is served and no consent management platform is currently active",
    "web beacons", "IP addresses",
):
    assert required_text in privacy_html, "Privacy page missing required AdSense disclosure: " + required_text
for leaked in ("ADSENSE_CONSENT_READY", "publisher ID is configured", "deployment setting", "The build publishes"):
    assert leaked not in privacy_html, "Privacy page must not expose internal build/deployment notes: " + leaked
# ads.txt must never contain a fabricated publisher ID or an entry unrelated to the configured account.
ads_path = ROOT / "ads.txt"
ads_client = os.environ.get("ADSENSE_CLIENT", "ca-pub-9453966537556063").strip()
if ads_client:
    assert re.fullmatch(r"ca-pub-\d{16}", ads_client), "ADSENSE_CLIENT must be a real-format AdSense publisher ID"
    expected_ads_line = "google.com, " + ads_client.removeprefix("ca-") + ", DIRECT, f08c47fec0942fa0"
    assert ads_path.is_file(), "Configured AdSense publisher ID requires a generated ads.txt"
    assert ads_path.read_text(encoding="utf-8").strip() == expected_ads_line, "ads.txt must match the configured publisher ID exactly"
else:
    assert not ads_path.exists(), "Do not generate ads.txt without the real AdSense publisher ID"
# Ad code must remain fail-closed unless all required deployment settings are present.
ads_slot = os.environ.get("ADSENSE_SLOT", "").strip()
consent_ready = os.environ.get("ADSENSE_CONSENT_READY", "").strip().lower() == "true"
ads_enabled = bool(ads_client and ads_slot.isdigit() and consent_ready)
all_generated_html = "\n".join(
    page.read_text(encoding="utf-8") for page in ROOT.rglob("index.html")
)
ads_script = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client="
if ads_client:
    assert '<meta name="google-adsense-account" content="' + ads_client + '">' in all_generated_html, "AdSense ownership meta tag must be present for the configured publisher ID"
if ads_enabled:
    assert ads_script + ads_client in all_generated_html, "Configured ads must load the matching publisher script"
else:
    assert "adsbygoogle.js" not in all_generated_html, "Do not load the external AdSense JavaScript while ads are disabled"
    assert 'class="adsbygoogle"' not in all_generated_html, "Ad slots must not render while monetization is disabled"
# Google Search Console ownership HTML must be present in the deployed output.
verification_file = ROOT / "google2e764d068684499b.html"
assert verification_file.is_file(), "Google Search Console verification file missing from Vercel output"
assert verification_file.read_text(encoding="utf-8").strip() == "google-site-verification: google2e764d068684499b.html", "Google Search Console verification file content mismatch"
# Urdu homepage visible UI must not leak English marketing labels or calculator aria labels.
for english_text in ("CALCULATE WITH CONFIDENCE", "ONE PLACE, MANY ANSWERS", "Marketplace guide", "Affiliate disclosure", 'aria-label="Open parenthesis"', 'aria-label="Divide"', 'aria-label="Square root"'):
    assert english_text not in ur_home_html, "English UI text remains on Urdu homepage: " + english_text
# Load the Urdu calculator output before checking its shared navigation and footer.
urdu_standard_html = (ROOT / "ur" / "standard-calculator" / "index.html").read_text(encoding="utf-8")
# Urdu calculator breadcrumbs and shared navigation/footer must use Urdu labels.
for english_text in ("Math and Converters", "Marketplace guide", "Affiliate disclosure", 'aria-label="Main"', 'aria-label="Footer"'):
    assert english_text not in urdu_standard_html, "English shared UI text remains on Urdu calculator: " + english_text
# Shared navigation and footer must be localized on every translated homepage.
localized_home_checks = {
    "ar": {
        "terms": "شروط الاستخدام", 
        "affiliate": "إفصاح الروابط التابعة", "main": 'aria-label="القائمة الرئيسية"',
        "footer": 'aria-label="تذييل الصفحة"',
    },
    "hi": {
        "terms": "उपयोग की शर्तें", 
        "affiliate": "एफिलिएट प्रकटीकरण", "main": 'aria-label="मुख्य नेविगेशन"',
        "footer": 'aria-label="पाद लेख"',
    },
    "es": {
        "terms": "Términos de uso", 
        "affiliate": "Divulgación de afiliación", "main": 'aria-label="Navegación principal"',
        "footer": 'aria-label="Pie de página"',
    },
    "fr": {
        "terms": "Conditions d’utilisation", 
        "affiliate": "Divulgation d’affiliation", "main": 'aria-label="Navigation principale"',
        "footer": 'aria-label="Pied de page"',
    },
}
for locale, expected in localized_home_checks.items():
    localized_html = output_for_url(SITE + "/" + locale + "/").read_text(encoding="utf-8")
    for key, expected_text in expected.items():
        assert expected_text in localized_html, f"Missing localized {key} label on /{locale}/"
    assert 'href="/marketplaces/"' not in localized_html, f"Removed marketplace guide still linked on /{locale}/"
    for english_text in ("All tools", "Terms of use", "Marketplace guide", "Affiliate disclosure", 'aria-label="Main"', 'aria-label="Footer"'):
        assert english_text not in localized_html, f"English shared UI text remains on /{locale}/: {english_text}"
# Tool-menu labels on translated homepages must not fall back to English.
localized_tool_labels = {
    "ar": ("حاسبة الزكاة", "حاسبة مؤشر كتلة الجسم", "حاسبة العمر"),
    "hi": ("ज़कात कैलकुलेटर", "BMI कैलकुलेटर", "आयु कैलकुलेटर"),
    "es": ("Calculadora de Zakat", "Calculadora de IMC", "Calculadora de edad"),
    "fr": ("Calculatrice de Zakat", "Calculatrice d’IMC", "Calculatrice d’âge"),
}
english_tool_labels = (
    "Zakat Calculator", "BMI Calculator", "Profit and Loss Calculator",
    "Discount Calculator", "Age Calculator", "Unit Converter",
    "Standard Calculator", "Tasbih Counter", "Online Stopwatch",
)
for locale, labels in localized_tool_labels.items():
    localized_html = output_for_url(SITE + "/" + locale + "/").read_text(encoding="utf-8")
    for label in labels:
        assert re.search(r"<a\b[^>]*class=\"ca-calculator-link\"[^>]*>.*?" + re.escape(label) + r".*?</a>", localized_html, re.S), f"Missing localized tool label on /{locale}/: {label}"
    for label in english_tool_labels:
        assert not re.search(r"<a\b[^>]*class=\"ca-calculator-link\"[^>]*>.*?" + re.escape(label) + r".*?</a>", localized_html, re.S), f"English tool label remains in /{locale}/ menu: {label}"
# The Zakat page must not show an unfinished expert-review note when no reviewer is listed.
zakat_html = (ROOT / "zakat-calculator" / "index.html").read_text(encoding="utf-8")
assert "Subject expert review by a qualified scholar is pending." not in zakat_html, (
    "Do not expose the unfinished Zakat expert-review note to visitors."
)
# Urdu calculator UI controls must not retain English accessible labels.
for english_label in ("Open parenthesis", "Close parenthesis", "Delete last character", "Divide", "Multiply", "Subtract", "Add", "Square root"):
    assert 'aria-label="' + english_label + '"' not in urdu_standard_html, (
        "English calculator accessibility label remains on Urdu page: " + english_label
    )
# Per-page structured-data and language audit.
# Parse every JSON-LD block rather than only checking that a script tag exists.
for url in urls:
    page = output_for_url(url)
    html = page.read_text(encoding="utf-8")
    lang_match = re.search(r'<html lang="([^"]+)"', html)
    assert lang_match, f"Missing document language: {url}"
    page_lang = lang_match.group(1)
    jsonld_blocks = re.findall(r"""<script\b(?=[^>]*\btype=["']application/ld\+json["'])[^>]*>(.*?)</script>""", html, re.S | re.I)
    assert jsonld_blocks, f"Missing JSON-LD structured data: {url}"
    parsed_schemas = []
    for block in jsonld_blocks:
        try:
            parsed_schemas.append(json.loads(block))
        except json.JSONDecodeError as exc:
            raise AssertionError(f"Invalid JSON-LD on {url}: {exc}") from exc
    faq_schemas = [item for item in parsed_schemas if item.get("@type") == "FAQPage"]
    assert len(faq_schemas) <= 1, f"Duplicate FAQPage JSON-LD blocks on {url}: {len(faq_schemas)}"
    for faq_schema in faq_schemas:
        questions = faq_schema.get("mainEntity", [])
        assert questions and isinstance(questions, list), f"FAQPage must contain Question entities: {url}"
        for question in questions:
            name = question.get("name", "")
            answer = question.get("acceptedAnswer", {}).get("text", "")
            assert 1 <= len(name) <= 200, f"FAQ question name is empty or suspiciously long on {url}: {len(name)}"
            assert name.rstrip().endswith(("?", "؟")), f"FAQ question name must be a concise visible question on {url}: {name[:100]!r}"
            assert 1 <= len(answer) <= 3000, f"FAQ answer is empty or suspiciously long on {url}: {len(answer)}"
    if url == SITE + "/":
        assert len(faq_schemas) == 1, "Homepage must have one FAQPage schema"
        names = {item.get("name") for item in faq_schemas[0].get("mainEntity", [])}
        expected = {
            "Are the calculators free?",
            "Do you store the numbers I enter?",
            "Are the results accurate enough for important decisions?",
        }
        assert expected.issubset(names), f"Homepage FAQ schema must contain the concise visible questions: {expected - names}"
    if url.endswith("/emi-calculator/"):
        assert len(faq_schemas) == 1, "EMI page must have exactly one FAQPage schema generated from visible FAQ content"
        app_schemas = [item for item in parsed_schemas if item.get("@type") == "WebApplication"]
        assert len(app_schemas) == 1, "EMI page must publish one truthful WebApplication description"
        emi_app = app_schemas[0]
        assert emi_app.get("url") == SITE + "/emi-calculator/", "EMI WebApplication URL must match its canonical"
        assert emi_app.get("offers", {}).get("price") == "0", "EMI WebApplication must describe the free calculator"
        assert not any(key in emi_app for key in ("aggregateRating", "review", "reviews")), "EMI schema must not invent ratings or reviews"
    for item in parsed_schemas:
        if item.get("@type") == "WebPage":
            if url == SITE + "/age-calculator/":
                assert item.get("dateModified") == "2026-11-11", (
                    "Age page dateModified must match the verified leap-day disclosure update."
                )
            elif url.endswith("/ur/bmi-calculator/"):
                assert item.get("dateModified") == "2026-11-21", (
                    "Urdu BMI dateModified must match the search-intent explanation."
                )
            elif url == SITE + "/years-to-days-calculator/":
                assert item.get("dateModified") == "2026-12-16", (
                    "Years-to-Days dateModified must match the verified 16 December GSC-backed content refresh."
                )
            elif url == SITE + "/unit-converter/":
                assert item.get("dateModified") == "2026-11-21", (
                    "Unit Converter dateModified must match the dimensional-conversion explanation."
                )
            elif url == SITE + "/tasbih-counter/":
                assert item.get("dateModified") == "2026-11-27", (
                    "Tasbih Counter dateModified must match the verified metadata correction."
                )
            elif url in (SITE + "/zakat-calculator/", SITE + "/ur/zakat-calculator/"):
                assert item.get("dateModified") == "2026-11-25", (
                    "Zakat dateModified must match the wallet and debt guidance update in both locales."
                )
            elif url == SITE + "/profit-loss-calculator/":
                assert item.get("dateModified") == "2026-11-21", (
                    "Profit and Loss dateModified must match the online calculator explanation."
                )
            elif url == SITE + "/query-calculator/":
                assert item.get("dateModified") == "2026-11-27", (
                    "Query Calculator dateModified must match the question-led examples and parser coverage refresh."
                )
            elif url == SITE + "/percentage-calculator/":
                assert item.get("dateModified") == "2026-12-08", (
                    "Percentage Calculator dateModified must match the verified percentage-conversion and formula guidance update."
                )
            else:
                assert "dateModified" not in item, (
                    f"Do not publish unverified dateModified on {url}."
                )
        if item.get("@type") in ("WebSite", "WebPage", "CollectionPage", "WebApplication"):
            if "inLanguage" in item:
                assert item.get("inLanguage") == page_lang, (
                f"Schema language mismatch on {url}: HTML={page_lang}, schema={item.get('inLanguage')}"
            )
    if url.endswith("/ur/"):
        websites = [x for x in parsed_schemas if x.get("@type") == "WebSite"]
        apps = [x for x in parsed_schemas if x.get("@type") == "WebApplication"]
        assert websites and websites[0].get("url") == url, "Urdu homepage WebSite schema URL must match its canonical URL"
        assert apps and apps[0].get("url") == url, "Urdu homepage WebApplication schema URL must match its canonical URL"
    if "/ur/" in url and url.rstrip("/").split("/")[-1] in {
        "zakat-calculator", "bmi-calculator", "profit-loss-calculator", "discount-calculator",
        "age-calculator", "unit-converter", "standard-calculator", "tasbih-counter", "stopwatch"
    }:
        assert any(x.get("@type") == "BreadcrumbList" for x in parsed_schemas), (
            f"Urdu calculator page missing BreadcrumbList schema: {url}"
        )
        assert 'aria-label="صفحہ کی ترتیب"' in html, f"Urdu calculator page missing visible breadcrumb: {url}"
# Verify explicit contrast styles for operation buttons survive the production CSS build.
site_css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
for selector in (
    '#main.max-w-3xl #calc-pad button[data-key="/"]',
    '#main.max-w-3xl #calc-pad button[data-key="="]',
):
    assert selector in site_css, f"Missing calculator contrast selector in built CSS: {selector}"
assert "background-color:#0f766e!important" in site_css, "Operator button background must be explicitly high-contrast"
assert "background-color:#0f172a!important" in site_css, "Equals button background must be explicitly high-contrast"
homepage_html = (ROOT / "index.html").read_text(encoding="utf-8")
assert f"/assets/site.css?v={css_version}" in homepage_html, "Homepage must load the content-hash version of the calculator layout stylesheet"
assert ".ca-home-layout{display:grid" in site_css, "Homepage calculator layout must use the responsive single-column grid"
homepage_layout_rule_start = site_css.find("#main .ca-home-layout{")
homepage_layout_rule_end = site_css.find("}", homepage_layout_rule_start)
homepage_layout_rule = site_css[homepage_layout_rule_start:homepage_layout_rule_end] if homepage_layout_rule_start >= 0 and homepage_layout_rule_end >= 0 else ""
assert "display:grid!important" in homepage_layout_rule and "grid-template-columns:minmax(0,1fr)!important" in homepage_layout_rule, "Desktop homepage must force tools below the calculator with a high-specificity one-column rule"
assert ".ca-home-side-left{display:none!important}" in site_css, "Homepage promotional sidebar must not push the calculator below the fold"
assert ".ca-home-calculator .ca-calculator-engine{width:100%;max-width:100%" in site_css, "Homepage calculator must use the available width"
# Every dynamic calculator message, unit label, category label, and theme label
# must be translated for all supported languages, not silently fall back to English.
# This checks source coverage at build time; browser tests separately verify rendered output.
app_js = (ROOT / "assets" / "app.js").read_text(encoding="utf-8")
required_message_keys = (
    "zakatNoPrice", "zakatInput", "zakatBelow", "zakatHawl", "zakatDue",
    "bmiInput", "bmiInputImp", "bmiResult", "bmiUnder", "bmiNormal",
    "bmiOver", "bmiObese", "profitEnter", "profitWord", "lossWord",
    "profitNA", "profitPct", "ageEnter", "ageFuture", "ageCheck",
    "ageResult", "discInput", "discResult", "convEnter",
    "convAbsoluteZero", "convKelvin", "convNeg", "convResult",
    "calcError", "calcDiv", "calcSqrtNegative", "calcNeedValue",
    "tasbihNone", "tasbihReached", "tasbihLeft", "themeDark", "themeLight",
    "numeric", "units", "cats"
)
locale_order = ("en", "ur", "ar", "hi", "es", "fr")
locale_blocks = {}
for index, locale in enumerate(locale_order):
    start = app_js.find("    " + locale + ": {")
    assert start >= 0, f"Missing calculator message dictionary for locale {locale}"
    end = min(
        (position for next_locale in locale_order[index + 1:]
         if (position := app_js.find("    " + next_locale + ": {", start + 1)) >= 0),
        default=app_js.find("\n  }\n\n  var UNITS", start)
    )
    assert end > start, f"Could not isolate calculator message dictionary for locale {locale}"
    locale_blocks[locale] = app_js[start:end]
    for key in required_message_keys:
        assert re.search(r"\b" + re.escape(key) + r"\s*:", locale_blocks[locale]), (
            f"Locale {locale} is missing calculator message key: {key}"
        )
    for key in ("kg", "g", "lb", "oz", "m", "cm", "km", "ft", "in", "mi", "C", "F", "K"):
        assert re.search(r"\b" + re.escape(key) + r"\s*:", locale_blocks[locale]), (
            f"Locale {locale} is missing unit label: {key}"
        )
    for key in ("weight", "length", "temp"):
        assert re.search(r"\b" + key + r"\s*:", locale_blocks[locale]), (
            f"Locale {locale} is missing converter category label: {key}"
        )
assert 'var code = (document.documentElement.lang || "en").toLowerCase().split("-")[0]' in app_js, (
    "Calculator message selection must support language tags such as es-ES and fr-FR."
)
expected_markup_na = {
    "en": "Markup is N/A because cost price is zero.",
    "ur": "قیمتِ خرید صفر ہے، اس لیے مارک اَپ کا فیصد دستیاب نہیں۔",
    "ar": "نسبة الزيادة على التكلفة غير متاحة لأن التكلفة صفر.",
    "hi": "लागत शून्य है, इसलिए मार्कअप प्रतिशत उपलब्ध नहीं है।",
    "es": "El porcentaje de recargo (markup) no está disponible porque el coste es cero.",
    "fr": "Le pourcentage de majoration (markup) n’est pas disponible car le coût est nul.",
}
for locale, phrase in expected_markup_na.items():
    assert phrase in locale_blocks[locale], f"Locale {locale} must clearly identify unavailable markup when cost is zero."
assert "Object.prototype.hasOwnProperty.call(MSG, code) ? code : \"en\"" in app_js, (
    "Unknown languages must safely fall back to English."
)
assert "eval(" not in app_js and "new Function" not in app_js, "Dynamic code execution found in app.js"
# The standalone EMI page must be discoverable through the main site and related calculators.
emi_html = (ROOT / "emi-calculator" / "index.html").read_text(encoding="utf-8")
assert '<link rel="canonical" href="https://calculateallinone.vercel.app/emi-calculator/">' in emi_html, "EMI canonical must use the slash URL"
assert '<a href="/">Browse all free calculators</a>' in emi_html, "EMI page must link back to the calculator hub"
assert '<a href="/money/">Money and Business</a>' in emi_html, "EMI page must link to its Money category hub"
for related in ("/zakat-calculator/", "/bmi-calculator/", "/discount-calculator/", "/profit-loss-calculator/", "/methodology/", "/about/"):
    assert 'href="' + related + '"' in emi_html, "EMI page is missing crawlable related link: " + related
assert 'aria-label="Related calculators"' in emi_html, "EMI related links must be grouped in a labelled navigation region"
# SEO/GEO content floor for indexable discovery pages. This intentionally excludes
# legal/privacy/contact disclosures, where padding copy to hit a word target would hurt clarity.
def visible_main_text(page_html):
    match = re.search(r"<main\b[^>]*>(.*?)</main>", page_html, re.S | re.I)
    assert match, "Indexable page is missing its main landmark"
    text = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", " ", match.group(1), flags=re.S | re.I)
    text = re.sub(r"<nav\b[^>]*>.*?</nav>", " ", text, flags=re.S | re.I)
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = html_lib.unescape(re.sub(r"<[^>]+>", " ", text))
    return re.sub(r"\s+", " ", text).strip()
def content_words(text):
    return re.findall(r"[\w]+(?:['’][\w]+)?", text, flags=re.UNICODE)
excluded_short_pages = {"/privacy/", "/terms/", "/contact/", "/affiliate-disclosure/"}
content_floor_pages = [
    url for url in urls
    if urlparse(url).path not in excluded_short_pages
]
# Keep the Urdu homepage useful even while it remains noindex pending native-language review.
urdu_home_for_content = SITE + "/ur/"
if urdu_home_for_content not in content_floor_pages:
    content_floor_pages.append(urdu_home_for_content)
thin_pages = []
for url in content_floor_pages:
    page_html = output_for_url(url).read_text(encoding="utf-8")
    words = content_words(visible_main_text(page_html))
    if len(words) < 300:
        thin_pages.append((urlparse(url).path, len(words)))
assert not thin_pages, (
    "Indexable SEO/GEO landing pages must contain at least 300 words of visible, page-specific main content "
    "(excluding shared navigation/footer and legal/contact disclosures): " + repr(thin_pages)
)
# Require each SEO landing page to contain enough distinct terms to catch repeated boilerplate.
low_unique = []
for url in content_floor_pages:
    page_html = output_for_url(url).read_text(encoding="utf-8")
    words = [w.casefold() for w in content_words(visible_main_text(page_html))]
    unique_count = len(set(words))
    if unique_count < 90:
        low_unique.append((urlparse(url).path, unique_count))
assert not low_unique, "SEO/GEO landing pages appear too repetitive or thin: " + repr(low_unique)
print(f"PASS: {len(urls)} unique sitemap URLs, indexability, canonical URLs, internal links, valid JSON-LD, language metadata, and translated breadcrumbs.")
# Homepage content should provide direct, qualified answers and primary-source references.
home_html = (ROOT / "index.html").read_text(encoding="utf-8")
tool_grid_match = re.search(r'<ul class="ca-home-tool-grid">(.*?)</ul>', home_html, re.S)
assert tool_grid_match, "Homepage must render the primary tools grid"
tool_grid_html = tool_grid_match.group(1)
assert tool_grid_html.count('href="/emi-calculator/"') == 1, "Homepage tools grid must contain exactly one EMI Calculator link"
assert "EMI Calculator" in tool_grid_html, "Homepage tools grid must visibly label the EMI Calculator"
# The standard calculator is already the homepage hero. Every other live calculator
# must also appear exactly once in the compact tools grid.
expected_home_grid_paths = {
    "/calorie-calculator/", "/zakat-calculator/", "/bmi-calculator/",
    "/profit-loss-calculator/", "/discount-calculator/", "/age-calculator/",
    "/unit-converter/", "/tasbih-counter/", "/stopwatch/",
    "/years-to-days-calculator/", "/query-calculator/", "/emi-calculator/",
    "/percentage-calculator/", "/fraction-calculator/",
    "/compound-interest-calculator/", "/date-calculator/",
}
home_grid_paths = re.findall(r'href="(/[^"]+/)"', tool_grid_html)
assert len(home_grid_paths) == len(expected_home_grid_paths), (
    f"Homepage tools grid must contain {len(expected_home_grid_paths)} unique calculator links; "
    f"found {len(home_grid_paths)}: {home_grid_paths!r}"
)
assert len(set(home_grid_paths)) == len(home_grid_paths), (
    f"Homepage tools grid must not contain duplicate calculator links: {home_grid_paths!r}"
)
assert set(home_grid_paths) == expected_home_grid_paths, (
    "Homepage tools grid must include every non-hero calculator exactly once; "
    f"missing={sorted(expected_home_grid_paths - set(home_grid_paths))!r}, "
    f"unexpected={sorted(set(home_grid_paths) - expected_home_grid_paths)!r}"
)
money_html = output_for_url(SITE + "/money/").read_text(encoding="utf-8")
money_list_match = re.search(r'<ul class="mt-8 grid gap-4">(.*?)</ul>', money_html, re.S)
assert money_list_match, "Money and Business hub must render its calculator list"
money_list_html = money_list_match.group(1)
assert money_list_html.count('href="/emi-calculator/"') == 1, "Money and Business hub must contain exactly one EMI Calculator link"
assert "EMI Calculator" in money_list_html, "Money and Business hub must visibly label the EMI Calculator"
all_tools_match = re.search(r'<div class="ca-calculator-group" data-tool-set="primary">(.*?)</div>', home_html, re.S)
assert all_tools_match, "Homepage must render the primary calculator carousel group"
all_tools_html = all_tools_match.group(1)
assert all_tools_html.count('href="/emi-calculator/"') == 1, "Calculator carousel must contain exactly one EMI Calculator link"
assert "EMI Calculator" in all_tools_html, "Calculator carousel must visibly label the EMI Calculator"
assert "<h2" in home_html and "What can you calculate with these free tools?" in home_html, "Homepage must include a clear, question-formatted explanatory heading"
assert "Frequently asked questions: Are these calculators free, private, and reliable?" in home_html, "Homepage must include a clear FAQ section heading"
assert "a 20% discount on a price of 1,000 leaves 800" in home_html, "Homepage worked example must remain present"
assert "https://www.who.int/data/gho/data/themes/topics/topic-details/GHO/body-mass-index" in home_html, "Homepage health reference must link to WHO"
assert "https://www.nist.gov/pml/owm/si-units-length" in home_html, "Homepage conversion reference must link to NIST"
assert "BMI is a screening measure, not a diagnosis" in home_html, "Homepage must retain BMI limitation wording"
assert "Free Online Calculators" in home_html, "Homepage H1 must describe the full calculator collection"
# The opening-copy requirement is covered by the core-tools summary assertion above.
# The standard calculator landing page now explicitly describes its scientific mode.
scientific_url = SITE + "/standard-calculator/"
assert "Scientific" in titles[scientific_url], "Calculator page title must identify the scientific mode"
assert "scientific calculator" in descriptions[scientific_url].lower(), "Calculator meta description must describe scientific calculations"
scientific_html = output_for_url(scientific_url).read_text(encoding="utf-8")
assert "Scientific Mode" in scientific_html, "Scientific mode toggle must be present in generated HTML"
assert "how to use the online standard and scientific calculator" in visible_main_text(scientific_html).lower(), "Scientific calculator guide must be visible to crawlers"
# Calculator-first layout contract: all tool pages except the standard calculator
# put the working tool directly after the heading/short lead, before explanatory notes.
calculator_slugs = (
    "zakat-calculator", "bmi-calculator", "profit-loss-calculator",
    "discount-calculator", "age-calculator", "unit-converter",
    "tasbih-counter", "stopwatch", "years-to-days-calculator",
)
for slug in calculator_slugs:
    tool_html = (ROOT / slug / "index.html").read_text(encoding="utf-8")
    calc_pos = tool_html.find('<section id="tool-calculator"')
    h1_pos = tool_html.find("<h1")
    lead_pos = tool_html.find('<p class="mt-3 text-lg', h1_pos)
    if slug in {"tasbih-counter", "profit-loss-calculator", "years-to-days-calculator"}:
        opening_lead_pos = tool_html.find('ca-tool-lead ', h1_pos)
        assert h1_pos >= 0 and opening_lead_pos > h1_pos and calc_pos > opening_lead_pos, (
            f"Priority calculator must follow its heading and value proposition: /{slug}/"
        )
    elif slug in {"bmi-calculator", "zakat-calculator", "discount-calculator", "age-calculator", "unit-converter", "stopwatch"}:
        moved_lead_pos = tool_html.find('ca-tool-lead-after', h1_pos)
        assert h1_pos >= 0 and calc_pos > h1_pos and moved_lead_pos > calc_pos, (
            f"Calculator must precede moved explanatory lead: /{slug}/"
        )
    else:
        assert h1_pos >= 0 and lead_pos > h1_pos and calc_pos > lead_pos, (
            f"Calculator must follow the heading and short lead: /{slug}/"
        )
    main_open = re.search(r'<main id="main" class="[^"]*ca-tool-main[^"]*">', tool_html)
    assert main_open, f"Non-standard calculator page must use the compact calculator-first main layout: /{slug}/"
    note_pos = tool_html.find("Evidence-based note")
    if note_pos >= 0:
        assert calc_pos < note_pos, f"Calculator must appear before the explanatory note: /{slug}/"
    method_pos = tool_html.find("How it is calculated")
    assert method_pos < 0 or calc_pos < method_pos, f"Calculator must appear before guide content: /{slug}/"
# Urdu tool pages follow the same positioning contract where a translated tool exists.
for slug in calculator_slugs:
    urdu_page = ROOT / "ur" / slug / "index.html"
    if not urdu_page.is_file():
        continue
    urdu_html = urdu_page.read_text(encoding="utf-8")
    calc_pos = urdu_html.find('<section id="tool-calculator"')
    h1_pos = urdu_html.find("<h1")
    lead_pos = urdu_html.find("<p", h1_pos) if h1_pos >= 0 else -1
    if slug == "zakat-calculator":
        assert h1_pos >= 0 and calc_pos > h1_pos and lead_pos > calc_pos, (
            "Urdu Zakat must use Standard Calculator order: heading, calculator, then lead"
        )
    else:
        assert h1_pos >= 0 and lead_pos > h1_pos and calc_pos > lead_pos, (
            f"Urdu calculator must follow the heading and short lead: /ur/{slug}/"
        )
    assert calc_pos < urdu_html.find("<h2"), f"Urdu calculator must appear before guide content: /ur/{slug}/"
    assert re.search(r'<main id="main" class="[^"]*ca-tool-main[^"]*">', urdu_html), (
        f"Urdu tool page must use the compact calculator-first main layout: /ur/{slug}/"
    )
# The standalone EMI tool keeps its complete form ahead of jump links and long repayment content.
emi_html = output_for_url(SITE + "/emi-calculator/").read_text(encoding="utf-8")
emi_calc_pos = emi_html.find('<section id="calculator"')
emi_jump_pos = emi_html.find('<nav aria-label="Jump links">')
emi_schedule_pos = emi_html.find('<section id="schedule"')
assert emi_calc_pos >= 0 and emi_jump_pos > emi_calc_pos, "EMI calculator must appear before jump links"
assert emi_schedule_pos > emi_jump_pos, "EMI jump links must remain before the long repayment schedule"
assert "#main.ca-tool-main" in site_css and ".ca-tool-calculator" in site_css, "Calculator-first spacing rules must be present in the compiled stylesheet"
# Guard the homepage Standard Calculator against layout regressions.
home_html = (ROOT / "index.html").read_text(encoding="utf-8")
home_calc_pos = home_html.find('class="ca-home-calculator"')
home_h1_pos = home_html.find("<h1")
assert home_h1_pos >= 0 and home_calc_pos > home_h1_pos, "Homepage Standard Calculator must follow the heading"
site_css_compact = re.sub(r"\s+", "", site_css)
assert ".ca-home-layout" in site_css_compact and "grid-template-columns:minmax(0,1fr)" in site_css_compact, "Homepage calculator must use a single wide column"
assert ".ca-home-side-left{display:none!important}" in site_css_compact and ".ca-home-tools{display:block!important;width:100%" in site_css_compact, "Homepage should hide decorative side copy but preserve the other-tools list below the calculator"
assert ".ca-home-calculator" in site_css, "Homepage calculator styles must survive the CSS build"
input_css = (ROOT.parent / "styles" / "input.css").read_text(encoding="utf-8")
assert re.search(r"@media\s*\(max-width:\s*640px\)[\s\S]*?\.ca-home-calculator\s+#calc-pad\s+button\s*\{\s*min-height:\s*2\.8rem", input_css), "Homepage mobile calculator sizing must be explicitly defined in source CSS"
assert f"/assets/site.css?v={css_version}" in home_html, "Homepage must load the content-hash version of the calculator-first stylesheet"
layout_marker = "/* Persistent homepage calculator-first layout override. Keep this in source CSS because build:css regenerates static/site.css. */"
assert layout_marker in input_css, "Calculator-first desktop layout must live in source CSS, not only the generated stylesheet"
layout_override = input_css.split(layout_marker, 1)[1]
assert re.search(r"#main\s+\.ca-home-layout\s*\{[^}]*grid-template-columns:\s*minmax\(0,\s*1fr\)\s*!important", layout_override), "Persistent homepage layout override must force one desktop column with higher specificity after legacy rules"
assert homepage_layout_rule_start >= 0, "Generated CSS must retain the high-specificity one-column desktop override"
assert 'id="all-tools" class="ca-home-tools"' in home_html, "Homepage must expose a stable All Tools anchor for cross-page navigation"
# The homepage All Tools disclosure must expose every calculator in a keyboard-operable,
# native details menu and retain readable light/dark theme classes.
assert '<details id="ca-all-tools-menu"' in home_html, "Homepage must provide an expandable All Tools menu"
assert '<summary' in home_html[home_html.index('<details id="ca-all-tools-menu"'):home_html.index('</details>', home_html.index('<details id="ca-all-tools-menu"'))], "All Tools menu must have a native clickable summary"
assert "Choose a free calculator" in home_html, "English homepage must label the expandable calculator menu with a clear action"
for _slug in ("calorie-calculator", "zakat-calculator", "bmi-calculator", "profit-loss-calculator", "discount-calculator", "age-calculator", "unit-converter", "standard-calculator", "tasbih-counter", "stopwatch", "years-to-days-calculator", "query-calculator", "emi-calculator", "percentage-calculator", "fraction-calculator", "compound-interest-calculator", "date-calculator"):
    assert f'href="/{_slug}/"' in home_html, f"All Tools menu must include /{_slug}/"
assert "dark:bg-stone-900" in home_html and "dark:text-stone-100" in home_html, "All Tools menu must remain readable in dark mode"
_urdu_all_tools_home = output_for_url(SITE + "/ur/").read_text(encoding="utf-8")
assert '<details id="ca-all-tools-menu"' in _urdu_all_tools_home and "تمام ٹولز" in _urdu_all_tools_home, "Urdu homepage must have a localized All Tools menu"
assert 'href="/ur/zakat-calculator/"' in _urdu_all_tools_home, "Urdu All Tools menu must use the Urdu Zakat route"

standard_tool_html = output_for_url(SITE + "/standard-calculator/").read_text(encoding="utf-8")
assert '<title>Standard and Scientific Calculator | CalculatesAll</title>' in standard_tool_html, "Standard calculator title must not be cut off mid-word"
assert "ca-tool-main" not in standard_tool_html, "Standard Calculator tool route must not receive compact non-standard tool styling"
standard_tool_h1_pos = standard_tool_html.find("<h1")
standard_tool_lead_end = standard_tool_html.find("</p>", standard_tool_h1_pos)
standard_tool_calc_pos = standard_tool_html.find('id="calc-display"')
standard_tool_note_pos = standard_tool_html.find("Evidence-based note")
assert standard_tool_h1_pos < standard_tool_calc_pos < standard_tool_lead_end, "Standard calculator widget must appear immediately after title and before explanatory lead"
assert 'class="ca-tool-standard-calculator mt-2' in standard_tool_html, "Standard calculator must use compact top spacing"
assert standard_tool_note_pos < 0 or standard_tool_calc_pos < standard_tool_note_pos, "Standard calculator widget must precede explanatory notes"

# Page-specific first-screen layout and Tasbih visual styling regression checks.
assert 'ca-tool-bmi-calculator' in bmi_html, "BMI form must have scoped first-screen styling"
tasbih_layout_html = output_for_url(SITE + "/tasbih-counter/").read_text(encoding="utf-8")
assert 'ca-tool-tasbih-counter' in tasbih_layout_html, "Tasbih must have scoped visual styling"
assert 'ca-tasbih-shell' in tasbih_layout_html, "Tasbih controls must retain styling hook"
for token in ('#main #bmi-form', '#main .ca-tasbih-shell #t-count', '#main .ca-tasbih-shell #t-tap'):
    assert token in site_css, f"Missing first-screen style: {token}"

# BMI keeps its established calculator-first layout; Tasbih now puts its value proposition before the controls.
bmi_first_screen = output_for_url(SITE + "/bmi-calculator/").read_text(encoding="utf-8")
assert 'id="bmi-form"' in bmi_first_screen and 'ca-tool-lead-after' in bmi_first_screen
assert bmi_first_screen.index('id="bmi-form"') < bmi_first_screen.index('ca-tool-lead-after')
tasbih_first_screen = output_for_url(SITE + "/tasbih-counter/").read_text(encoding="utf-8")
assert 'id="tasbih-app"' in tasbih_first_screen and 'ca-tool-lead ' in tasbih_first_screen
assert tasbih_first_screen.index("<h1") < tasbih_first_screen.index('ca-tool-lead ') < tasbih_first_screen.index('id="tasbih-app"')
for token in ('#main .ca-tasbih-shell #t-count', '#main .ca-tool-bmi-calculator #bmi-form'):
    assert token in site_css, f"Missing compact viewport layout: {token}"

# Tasbih first-screen priority: all primary controls precede optional settings.
tasbih_first_html = (ROOT / "tasbih-counter" / "index.html").read_text(encoding="utf-8")
for control_id in ('id="t-count"', 'id="t-tap"', 'id="t-undo"', 'id="t-reset"'):
    assert control_id in tasbih_first_html, f"Missing Tasbih control: {control_id}"
assert tasbih_first_html.index('class="ca-tasbih-settings"') < tasbih_first_html.index('id="t-phrase"') < tasbih_first_html.index('id="t-target"') < tasbih_first_html.index('id="t-count"') < tasbih_first_html.index('id="t-tap"') < tasbih_first_html.index('id="t-reset"'), "Tasbih phrase, target, count and buttons must appear in first-screen priority order"
assert '#main .ca-tool-tasbih-counter .ca-tasbih-settings' in site_css, "Missing compact Tasbih settings styling"

assert '#main .ca-tool-tasbih-counter #t-tap' in site_css, "Missing Tasbih mobile button sizing rules"
assert 'body:has(.ca-tool-tasbih-counter) #main' in site_css, "Missing Tasbih main spacing reduction"

# Existing pages retain their calculator-first layout; Phase 1 pages use H1, value proposition, then tool.
for _slug in ("zakat-calculator", "discount-calculator", "age-calculator", "unit-converter", "stopwatch"):
    _page = Path("public", _slug, "index.html").read_text(encoding="utf-8")
    assert _page.index('id="tool-calculator"') < _page.index("ca-tool-lead-after"), _slug + " must prioritize tool before lead"
for _slug in ("tasbih-counter", "profit-loss-calculator", "years-to-days-calculator"):
    _page = Path("public", _slug, "index.html").read_text(encoding="utf-8")
    assert _page.index("<h1") < _page.index("ca-tool-lead ") < _page.index('id="tool-calculator"'), _slug + " must put the value proposition before the tool"
for _slug in ("standard-calculator", "bmi-calculator"):
    _page = Path("public", _slug, "index.html").read_text(encoding="utf-8")
    assert 'ca-tool-lead-after' in _page or _slug == "standard-calculator", "Existing calculator-first page changed: " + _slug
_profit_page = Path("public/profit-loss-calculator/index.html").read_text(encoding="utf-8")
for _id in ("pl-form", "pl-business-fields", "p-revenue", "p-cogs", "p-expenses", "pl-product-fields", "p-cost", "p-sell", "pl-result"):
    assert 'id="' + _id + '"' in _profit_page, "Missing profit field: " + _id
assert "Business P&amp;L" in _profit_page, "Business profit mode missing"
assert "net operating" in _profit_page.lower(), "Profit page must explain net operating profit"
assert "ca-profit-mode" in site_css, "Profit mode CSS missing"

# Fraction inputs must use the same whole-number constraint documented on the page.
fraction_html = output_for_url(SITE + "/fraction-calculator/").read_text(encoding="utf-8")
for fraction_id in ("a", "b", "c", "d"):
    assert re.search(r'<input\b[^>]*\bid="' + fraction_id + r'"[^>]*\btype="number"[^>]*\bstep="1"', fraction_html), (
        f"Fraction {fraction_id} must reject decimal inputs at the HTML form level"
    )

# AdSense content-quality regression: checkable conversion examples and honest precision.
_unit_quality = output_for_url(SITE + "/unit-converter/").read_text(encoding="utf-8")
assert "approximately 5 km, not exactly 5 km" in _unit_quality, "Rounded reverse conversion must not claim exact equality"
for _fact in ("12 inches equals 30.48 centimetres", "10 pounds equals 4.5359237 kilograms", "25 degrees Celsius equals 77 degrees Fahrenheit"):
    assert _fact in _unit_quality, "Missing checkable conversion example: " + _fact
assert "gives back 5 kilometres" not in _unit_quality, "Misleading exact round-trip claim remains"


# Editorial content regression checks for approved four-page guide updates.
from content_v5 import GUIDE_EXTRA
for slug, phrases in {
    "bmi-calculator": ["22.8571", "18.5 to below 25", "not a diagnosis"],
    "zakat-calculator": ["PKR 612,360", "PKR 27,500", "PKR 22,500", "not a religious ruling"],
    "discount-calculator": ["PKR 3,600", "PKR 4,500", "PKR 3,240", "28%"],
    "tasbih-counter": ["three groups of 33 presses", "browser storage", "does not prescribe a religious practice", "Physical beads provide a tactile count", "33 - 21 = 12", "does not synchronize the count"],
    "profit-loss-calculator": ["PKR 800", "PKR 880", "PKR 1,100", "25%", "20%"],
    "years-to-days-calculator": ["3,650 days", "3,652.5 days", "28, 29, 30 or 31 days", "Choose a conversion method", "3,653 days", "3,652.425 days"],
}.items():
    if slug in {"tasbih-counter", "zakat-calculator", "bmi-calculator", "years-to-days-calculator"}:
        guide = (ROOT / slug / "index.html").read_text(encoding="utf-8")
    else:
        guide = " ".join(paragraph for _, paragraphs in GUIDE_EXTRA.get(slug, []) for paragraph in paragraphs)
    for phrase in phrases:
        assert phrase.lower() in guide.lower(), (slug, phrase)
emi_guide = (ROOT / "emi-calculator" / "index.html").read_text(encoding="utf-8")
for phrase in ("PKR 36,152.40", "PKR 1,301,486.24", "PKR 1,301,486.40", "PKR 301,486.24", "PKR 0.16 difference"):
    assert phrase in emi_guide, phrase
assert "PKR 36,153" not in emi_guide

# Regression: the specialized BMI template must include the supplemental editorial guide.
_bmi_html = (ROOT / "bmi-calculator" / "index.html").read_text(encoding="utf-8")
assert "BMI formula and unit conversions" in _bmi_html, "BMI formula and worked example section missing from generated page"
assert "22.8571" in _bmi_html and "22.9" in _bmi_html, "BMI 70 kg / 1.75 m example missing"
assert "Common questions" in _bmi_html, "BMI FAQ guide missing"

# Urdu Profit and Loss: all visible form labels are localized, without altering IDs.
_ur_profit = (ROOT / "ur/profit-loss-calculator" / "index.html").read_text(encoding="utf-8")
for _label in ("حساب کی قسم", "کاروبار کا نفع و نقصان", "پروڈکٹ کا نفع", "کل آمدنی", "فروخت شدہ اشیاء کی لاگت", "کاروبار کے دیگر اخراجات", "نفع یا نقصان کا حساب لگائیں"):
    assert _label in _ur_profit, "Urdu Profit and Loss label missing: " + _label
for _id in ("pl-form", "pl-business-fields", "p-revenue", "p-cogs", "p-expenses", "pl-product-fields", "p-cost", "p-sell", "pl-result"):
    assert 'id="' + _id + '"' in _ur_profit, "Urdu profit field ID changed: " + _id
for _english in ("> Business P&amp;L</label>", "> Product profit</label>", ">Calculate profit or loss</button>"):
    assert _english not in _ur_profit, "Untranslated profit control: " + _english

# Urdu localization regression: visible storage note and scientific toggle must not stay English on Urdu pages.
_ur_tasbih = output_for_url(SITE + "/ur/tasbih-counter/").read_text(encoding="utf-8")
assert "Saving is unavailable in this browser" not in _ur_tasbih, "Urdu tasbih storage note must be localized"
assert "اس براؤزر میں گنتی محفوظ کرنا ممکن نہیں ہے" in _ur_tasbih, "Urdu tasbih storage note missing"
assert "موجودہ گنتی، منتخب عبارت اور ہدف" in _ur_tasbih, "Urdu Tasbih page must explain that count, phrase and target are saved"
assert "دوسرے براؤزر یا آلے سے ہم آہنگ نہیں ہوتیں" in _ur_tasbih, "Urdu Tasbih page must explain that settings do not sync"
for _ur_page in ("/ur/", "/ur/standard-calculator/"):
    _ur_html = output_for_url(SITE + _ur_page).read_text(encoding="utf-8")
    assert ">Scientific Mode</button>" not in _ur_html, _ur_page + " Scientific Mode toggle must be localized"
    assert "سائنسی کیلکولیٹر</button>" in _ur_html, _ur_page + " Urdu Scientific Mode toggle missing"
# Urdu footer regression: the EMI footer link must use the Urdu label on Urdu pages.
_ur_zakat = output_for_url(SITE + "/ur/zakat-calculator/").read_text(encoding="utf-8")
assert ">EMI Calculator</a>" not in _ur_zakat, "Urdu footer EMI link must be localized"
assert "ای ایم آئی کیلکولیٹر</a>" in _ur_zakat, "Urdu footer EMI label missing"
# Urdu homepage hero regression: the Tasbih link must stay in Urdu and point to the Urdu route.
_ur_home = output_for_url(SITE + "/ur/").read_text(encoding="utf-8")
assert 'href="/ur/tasbih-counter/"' in _ur_home, "Urdu homepage Tasbih hero link must use /ur/tasbih-counter/"
assert 'aria-label="Open Tasbih Counter"' not in _ur_home, "Urdu homepage must not expose an English Tasbih aria-label"
assert "📿 Tasbih Counter" not in _ur_home, "Urdu homepage must not show the English Tasbih label"
_en_home = output_for_url(SITE + "/").read_text(encoding="utf-8")
assert 'aria-label="Open Tasbih Counter"' in _en_home, "English homepage Tasbih hero must be unchanged"

# Regression: stopwatch readout must have responsive typography and no forced min-width.
for _sw_path in ("/stopwatch/", "/ur/stopwatch/"):
    _sw_html = output_for_url(SITE + _sw_path).read_text(encoding="utf-8")
    assert 'id="sw-display"' in _sw_html, _sw_path + " stopwatch readout missing"
    assert 'text-[clamp(1.35rem,6vw,3rem)]' in _sw_html, _sw_path + " stopwatch readout lacks narrow-screen sizing"
    assert 'min-w-0' in _sw_html, _sw_path + " stopwatch wrapper must shrink at 320px"


# Editorial regression: the age page must retain its calculator-specific,
# independently checkable leap-day example and legal-use limitation.
_age_editorial_html = (Path(__file__).resolve().parents[1] / "public" / "age-calculator" / "index.html").read_text(encoding="utf-8")
assert "Worked example: age across a leap day" in _age_editorial_html
assert "2024 includes 29 February" in _age_editorial_html
assert "uses 28 February as the anniversary in non-leap years" in _age_editorial_html
assert "does not determine legal eligibility" in _age_editorial_html


# Editorial regression: discount guidance must explain the tax-base assumption
# and the order of successive percentage adjustments.
_discount_editorial_html = (Path(__file__).resolve().parents[1] / "public" / "discount-calculator" / "index.html").read_text(encoding="utf-8")
assert "Worked example: discount and sales tax" in _discount_editorial_html
assert "The final amount is 1,870" in _discount_editorial_html
assert "Why the order of percentage changes matters" in _discount_editorial_html

# Localized landing pages must reuse the single canonical WebSite entity.
for _lang_path in ("/ar/", "/es/", "/fr/"):
    _lang_html = output_for_url(SITE + _lang_path).read_text(encoding="utf-8")
    _lang_schemas = [
        json.loads(match.group(1))
        for match in re.finditer(
            r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
            _lang_html,
            re.S | re.I,
        )
    ]
    _websites = [schema for schema in _lang_schemas if schema.get("@type") == "WebSite"]
    assert len(_websites) == 1, f"{_lang_path} must expose exactly one WebSite entity"
    assert _websites[0].get("@id") == SITE + "/#website", f"{_lang_path} WebSite must use the canonical entity ID"
    assert _websites[0].get("url") == SITE + "/", f"{_lang_path} WebSite URL must point to the canonical site root"

# Compact Zakat fields must remain fully localized on the Urdu calculator.
_ur_zakat_compact = output_for_url(SITE + "/ur/zakat-calculator/").read_text(encoding="utf-8")
for _label in ("نقد اور بینک بیلنس", "سونے کی مالیت", "چاندی کی مالیت",
               "کاروباری اسٹاک اور وصولیاں", "ابھی واجب الادا قرضے",
               "چاندی کی قیمت", "حول مکمل ہو چکا ہے", "زکوٰۃ کا حساب کریں"):
    assert _label in _ur_zakat_compact, "Urdu Zakat label missing: " + _label
for _english_label in ("Cash and bank balances", "Gold value", "Silver value",
                       "Business stock and receivables", "Debts due now",
                       "One full lunar year (hawl) is complete", "Calculate Zakat"):
    assert _english_label not in _ur_zakat_compact, "English Zakat label leaked into Urdu page: " + _english_label
for _field_id in ("z-currency", "z-nisab-method", "z-cash", "z-gold", "z-silver", "z-businesscash", "z-debts", "z-paid", "z-silverprice", "z-goldprice", "z-hawl", "zakat-result"):
    assert 'id="' + _field_id + '"' in _ur_zakat_compact, "Urdu Zakat field ID changed: " + _field_id

# Urdu calculator templates must carry the same page-specific responsive hooks as English tools.
for _slug in ("age-calculator", "bmi-calculator", "discount-calculator", "profit-loss-calculator",
              "stopwatch", "tasbih-counter", "unit-converter"):
    _html = output_for_url(SITE + "/ur/" + _slug + "/").read_text(encoding="utf-8")
    assert 'id="tool-calculator" class="ca-tool-calculator ca-tool-' + _slug + ' mt-4"' in _html, (
        "Urdu calculator lost its page-specific responsive class: " + _slug
    )
for _lang in ("", "/ur"):
    _html = output_for_url(SITE + _lang + "/zakat-calculator/").read_text(encoding="utf-8")
    assert ('id="tool-calculator" class="ca-tool-standard-calculator ca-tool-zakat-calculator '
            'mt-2 rounded-2xl bg-white dark:bg-stone-900 shadow-xl ring-1 '
            'ring-stone-200 dark:ring-stone-700 p-3 sm:p-4"') in _html, (
        "Zakat calculator must reuse the exact Standard Calculator shell: " + (_lang or "en")
    )
_ur_standard = output_for_url(SITE + "/ur/standard-calculator/").read_text(encoding="utf-8")
assert 'id="tool-calculator" class="ca-tool-standard-calculator mt-4"' in _ur_standard, (
    "Urdu Standard Calculator must use the standard calculator responsive layout"
)


# Health and religious-method notices must be visible before the calculator inputs.
for page_path, input_id, notice in (
    ("/bmi-calculator/", 'id="b-kg"', "Not a diagnosis"),
    ("/ur/bmi-calculator/", 'id="b-kg"', "تشخیص نہیں"),
    ("/zakat-calculator/", 'id="z-currency"', "Choose a silver or gold Nisab method."),
    ("/ur/zakat-calculator/", 'id="z-currency"', "چاندی یا سونے کا نصاب منتخب کریں۔"),
):
    page_html = output_for_url(SITE + page_path).read_text(encoding="utf-8")
    assert notice in page_html, f"Missing prominent method/safety notice on {page_path}"
    assert page_html.index(notice) < page_html.index(input_id), f"Notice must appear before the first calculator input on {page_path}"


# Header brand links must always return to the canonical site homepage.
# This prevents a translated homepage logo from linking back to itself.
for _logo_path in ("/", "/ur/", "/ur/bmi-calculator/", "/ar/", "/es/", "/fr/", "/hi/"):
    _logo_html = output_for_url(SITE + _logo_path).read_text(encoding="utf-8")
    _logo_match = re.search(
        r'<a href="([^"]+)" aria-label="CalculatesAll[^"]*" class="font-extrabold text-xl',
        _logo_html,
    )
    assert _logo_match and _logo_match.group(1) == "/", (
        "Header logo must link to the root homepage: " + _logo_path
    )
print("PASS: header brand logo links to the root homepage on all locale routes")


# 2026 priority-page content quality regression checks.
# These checks guard source-backed, page-specific value rather than word-count targets.
_bmi_2026 = output_for_url(SITE + "/bmi-calculator/").read_text(encoding="utf-8")
assert "2026 Standards of Care in Overweight and Obesity" in _bmi_2026, "BMI must explain the current 2026 clinical assessment context"
assert "waist-to-height ratio" in _bmi_2026.lower(), "BMI must explain waist-to-height ratio alongside BMI"
assert "does not ask for ethnicity or waist measurements" in _bmi_2026, "BMI must state that the calculator does not apply ethnicity- or waist-based clinical criteria"
assert "doi.org/10.2337/doci26-0003" in _bmi_2026, "BMI must link the 2026 clinical standards source"
assert "https://www.nhs.uk/health-assessment-tools/calculate-your-body-mass-index/calculate-bmi-for-adults" in _bmi_2026, "BMI must link the NHS adult BMI benchmark"
assert "https://www.nhs.uk/health-assessment-tools/calculate-your-waist-to-height-ratio" in _bmi_2026, "BMI must link the NHS waist-to-height benchmark"
assert "This note is general educational information." not in _bmi_2026, "BMI must replace the redundant generic South Asia disclaimer with useful clinical context"

_ur_bmi_2026 = output_for_url(SITE + "/ur/bmi-calculator/").read_text(encoding="utf-8")
assert "کمر کے گھیر اور قد کا تناسب" in _ur_bmi_2026, "Urdu BMI must explain waist-to-height ratio"
assert "2026 Standards of Care" in _ur_bmi_2026, "Urdu BMI must cite the current 2026 clinical context"
assert "https://www.nhs.uk/health-assessment-tools/calculate-your-body-mass-index/calculate-bmi-for-adults" in _ur_bmi_2026, "Urdu BMI must cite the NHS adult BMI benchmark"
assert "https://www.nhs.uk/health-assessment-tools/calculate-your-waist-to-height-ratio" in _ur_bmi_2026, "Urdu BMI must cite the NHS waist-to-height benchmark"
assert "does not ask for waist measurements" not in _ur_bmi_2026, "English BMI limitation text must not leak into Urdu"

_profit_2026 = output_for_url(SITE + "/profit-loss-calculator/").read_text(encoding="utf-8")
for _phrase in ("Opening inventory + net purchases + direct inward costs − closing inventory",
                "PKR 150,000", "PKR 70,000", "PKR 10,000", "PKR 30,000", "13.64%",
                "does not calculate cash flow",
                "loaded unit cost is PKR 1,200", "PKR 300", "20%",
                "before those omitted costs"):
    assert _phrase.lower() in _profit_2026.lower(), "Profit and Loss COGS/cash-flow guidance missing: " + _phrase
assert "openstax.org/books/introduction-business/pages/14-5-the-income-statement" in _profit_2026, "Profit and Loss must cite the checked OpenStax income-statement source"

_money_2026 = output_for_url(SITE + "/money/").read_text(encoding="utf-8")
for _phrase in ("A practical monthly close: from sales to operating profit",
                "opening inventory", "closing inventory", "reconcile profit to cash",
                "do not calculate cash flow"):
    assert _phrase.lower() in _money_2026.lower(), "Money hub workflow guidance missing: " + _phrase
assert "openstax.org/books/introduction-business/pages/14-5-the-income-statement" in _money_2026, "Money hub must cite its inventory and income-statement method"

_zakat_2026 = output_for_url(SITE + "/zakat-calculator/").read_text(encoding="utf-8")
for _phrase in ("Illustrative small-shop Nisab comparison", "PKR 650,000",
                "PKR 122,472", "PKR 2,187,000", "PKR 16,250",
                "JazzCash", "Easypaisa", "count those available balances once",
                "not a live market quote",
                "do not choose a Nisab method based on which result is lower"):
    assert _phrase.lower() in _zakat_2026.lower(), "Zakat worked Nisab comparison missing: " + _phrase


# Query Calculator must not contradict its mean Gregorian year conversion method.
_query_calculator_html = output_for_url(SITE + "/query-calculator/").read_text(encoding="utf-8")
assert "this calculator uses the mean Gregorian year of 365.2425 days" in _query_calculator_html, "Query Calculator must disclose the mean Gregorian year used by its year conversions"
assert "Questions about years use 365 days per year in this calculator." not in _query_calculator_html, "Outdated 365-day claim conflicts with the Query Calculator's mean Gregorian year method"


# Health hub content contract: source-backed explanations, verified examples and a single complete FAQ set.
health_html = output_for_url(SITE + "/health/").read_text(encoding="utf-8")
health_text = html_lib.unescape(re.sub(r"<[^>]+>", " ", health_html))
health_text = re.sub(r"\s+", " ", health_text).strip()
for phrase in (
    "How adult BMI is calculated",
    "WHO adult BMI categories",
    "Asian populations and additional BMI action points",
    "Adult daily calorie estimates",
    "How to use health estimates responsibly",
    "BMI = weight (kg) ÷ height (m)²",
    "70 kg",
    "1.75 m",
    "22.86",
    "154 lb",
    "69 inches",
    "22.7",
    "18.50",
    "24.99",
    "25.00",
    "29.99",
    "30.00",
    "34.99",
    "35.00",
    "39.99",
    "40.00",
    "23.0",
    "27.5",
    "32.5",
    "37.5",
    "Mifflin-St Jeor",
    "1,648.75 kcal/day",
    "1,978.5 kcal/day",
    "1,320.25 kcal/day",
    "1,584.3 kcal/day",
    "Revised Harris–Benedict",
    "Katch–McArdle",
    "337 subjects",
    "fat-free mass",
    "Cunningham is a separate equation (500 + 22",
    "All three standard adult formula paths",
    "National Academies DRI 2023 activity categories",
    "not validated for Pakistan or every population",
    "does not implement pregnancy or breastfeeding calculations",
    "activity multiplier",
    "not a diagnosis",
    "has not been medically reviewed",
    "CDC BMI calculation guidance",
    "CDC BMI calculation guidance",
    "the English calculator result displays four broad labels",
    "does not display obesity classes I, II and III as separate result labels",
    "703 factor is a rounded conversion factor",
):
    assert phrase.lower() in health_text.lower(), f"Health hub is missing verified content: {phrase}"
for href in (
    "/bmi-calculator/",
    "/calorie-calculator/",
    "/methodology/",
    "/editorial-policy/",
    "https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight",
    "https://iris.who.int/bitstream/handle/10665/43190/9241593024_eng.pdf",
    "https://pubmed.ncbi.nlm.nih.gov/14726171/",
    "https://pubmed.ncbi.nlm.nih.gov/2305711/",
    "https://pubmed.ncbi.nlm.nih.gov/6741850/",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC5477436/",
    "https://pubmed.ncbi.nlm.nih.gov/7435418/",
    "https://www.cdc.gov/growth-chart-training/hcp/using-bmi/calculating-bmi.html",
    "https://www.cdc.gov/bmi/child-teen-calculator/index.html",
    "https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html",
    "https://www.cdc.gov/bmi/adult-calculator/index.html",
    "https://www.ncbi.nlm.nih.gov/books/NBK588659/",
):
    assert 'href="' + href + '"' in health_html, f"Health hub must link to the relevant internal tool or primary source: {href}"
for external_href in (
    "https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight",
    "https://iris.who.int/bitstream/handle/10665/43190/9241593024_eng.pdf",
    "https://pubmed.ncbi.nlm.nih.gov/14726171/",
    "https://pubmed.ncbi.nlm.nih.gov/2305711/",
    "https://pubmed.ncbi.nlm.nih.gov/6741850/",
    "https://pmc.ncbi.nlm.nih.gov/articles/PMC5477436/",
    "https://pubmed.ncbi.nlm.nih.gov/7435418/",
    "https://www.cdc.gov/growth-chart-training/hcp/using-bmi/calculating-bmi.html",
    "https://www.cdc.gov/bmi/child-teen-calculator/index.html",
    "https://www.cdc.gov/bmi/adult-calculator/bmi-categories.html",
    "https://www.cdc.gov/bmi/adult-calculator/index.html",
    "https://www.ncbi.nlm.nih.gov/books/NBK588659/",
):
    source_anchor = re.search(r'<a\b(?=[^>]*href="' + re.escape(external_href) + r'")[^>]*>', health_html)
    assert source_anchor and 'rel="noopener noreferrer"' in source_anchor.group(0), f"External health source link must be safe: {external_href}"
health_faq_questions = (
    "How is adult BMI calculated?",
    "What are the WHO adult BMI categories?",
    "What do the additional Asian BMI action points mean?",
    "Can BMI tell me how much body fat I have?",
    "How should BMI be interpreted for children and teenagers?",
    "How does the adult calorie estimate work?",
    "Why can two calorie calculators give different results?",
    "Is a BMI or calorie estimate a medical diagnosis?",
)
health_faq_summaries = [html_lib.unescape(re.sub(r"<[^>]+>", "", summary)).strip() for summary in re.findall(r"<summary\b[^>]*>(.*?)</summary>", health_html, re.S)]
assert all(health_faq_summaries.count(question) == 1 for question in health_faq_questions), "Health hub must render each of its eight approved FAQ questions exactly once in the visible FAQ summaries"
health_faq_blocks = re.findall(r"<details\b[^>]*>(.*?)</details>", health_html, re.S)
calorie_faq_block = next((block for block in health_faq_blocks if "How does the adult calorie estimate work?" in block), "")
calorie_faq_answer = html_lib.unescape(re.sub(r"<[^>]+>", " ", calorie_faq_block))
assert "This site does not implement pregnancy or breastfeeding calculations" in calorie_faq_answer, "Calorie FAQ must state that pregnancy and breastfeeding estimates are not implemented"
who_faq_block = next((block for block in health_faq_blocks if "What are the WHO adult BMI categories?" in block), "")
who_faq_answer = html_lib.unescape(re.sub(r"<[^>]+>", " ", who_faq_block))
assert "groups the obesity classes into one displayed obesity label" in who_faq_answer, "BMI FAQ must disclose the difference between the WHO table and the calculator result labels"
assert "70 ÷ (1.75 × 1.75) = 70 ÷ 3.0625" in health_html and "22.86" in health_html, "Metric BMI example must retain the unrounded denominator and independently checked result"
assert "703 × 154 ÷ (69 × 69) = 108,262" in health_html, "Imperial BMI example must show the correct 703 formula and unrounded result"
assert "23.0, 27.5, 32.5 and 37.5" in health_html, "Asian BMI action points must remain distinct from international category bands"
assert "1,648.75" in health_html and "1,978.5" in health_html and "1,320.25" in health_html and "1,584.3" in health_html and "1,695.667" in health_html and "2,034.8" in health_html and "1,579.6" in health_html and "1,895.5" in health_html, "All three formula worked examples must match their equations and selected activity factor"
assert "the original mifflin–st jeor study included 498 healthy adults aged 19–78" in health_text.lower(), "Mifflin source population and age range must be explicit"
assert "BMI is a screening measure" in health_text, "Health hub must not present BMI as a diagnosis"
assert health_text.count("Those are reference estimates, not personal prescriptions.") == 0, "Health hub must not repeat the pregnancy and breastfeeding reference-estimate disclaimer"
assert "unrounded BMI" in health_html and "rounds only the displayed number to one decimal place" in health_html, "Health hub must preserve the calculator's exact-threshold and display-rounding behavior"
assert health_html.count("<h1") == 1, "Health hub must retain exactly one H1"
assert 'href="/bmi-calculator/"' in health_html and 'href="/calorie-calculator/"' in health_html, "Health hub must retain direct links to both health calculators"


# Removed Google Preferred Sources integration must stay absent from every generated page.
for generated_page in ROOT.rglob("*.html"):
    generated_html = generated_page.read_text(encoding="utf-8")
    if "<html" not in generated_html.lower():
        continue
    assert "https://news.google.com/swg/js/v1/publisher.js" not in generated_html, (
        f"{generated_page} must not load Google's Preferred Sources publisher script"
    )
    assert "google-add-preferred-source-btn" not in generated_html, (
        f"{generated_page} must not render Google's Preferred Sources button"
    )


# The worship hub must describe the Tasbih controls that actually exist on the counter.
worship_html = output_for_url(SITE + "/worship/").read_text(encoding="utf-8")
assert "Choose a preset target of 33, 99 or 100, or enter a custom target from 1 to 10,000" in worship_html, "Worship hub Tasbih instructions must match the live preset and custom target controls"
assert "Choose a target of 33, 100 or 1000, or choose unlimited" not in worship_html, "Worship hub must not advertise unsupported Tasbih targets"

# Pakistan EMI guidance must distinguish the SBP policy rate from a lender's quoted rate.
assert "The SBP policy rate is not the same as a lender's quoted loan markup or a KIBOR-linked rate" in emi_html, "EMI guidance must distinguish the central-bank policy rate from the lender's actual borrowing rate"
assert 'href="https://www.sbp.org.pk/our-operations/monetary-policy"' in emi_html, "EMI guidance must link to the official State Bank of Pakistan monetary-policy source"


# PR #366 locked baseline: CSS, calculator UI geometry and URL inventory.
# Values are Git blob SHA-1s captured from exact base commit bed42dbb446742d5dc241da2e4de7d3b843e18a9.
def _git_blob_sha(text):
    data = text.encode("utf-8")
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()

_repo = Path(".")
_build_source = (_repo / "build.py").read_text(encoding="utf-8")
_emi_source = (_repo / "emi-calculator.html").read_text(encoding="utf-8")
import subprocess
_tracked_css = subprocess.check_output(["git", "show", "HEAD:static/site.css"], text=True)
assert _git_blob_sha(_tracked_css) == "98dd6552a31c084499ea879efc0de023615c54a3", "Tracked shared CSS source changed; working-tree generated CSS is deliberately ignored after build:css."
_tracked_input_css = subprocess.check_output(["git", "show", "HEAD:styles/input.css"], text=True)
assert _git_blob_sha(_tracked_input_css) == "95334e38d97edb97b764f6c23517125543bc47c0", "Locked Tailwind input CSS changed outside the reviewed Zakat contrast-surface update."
_tracked_tailwind_config = subprocess.check_output(["git", "show", "HEAD:tailwind.config.js"], text=True)
assert _git_blob_sha(_tracked_tailwind_config) == "1cc7ac939a68b9a6168d5a8d87e44d568d5aeefa", "Tailwind CSS generation configuration changed."
# Vercel CLI may normalize or rewrite the working-tree config during its build.
# Compare the committed source, as the locked CSS checks above do, so the
# deployment tool cannot create a false-positive baseline failure.
_tracked_vercel_config = subprocess.check_output(["git", "show", "HEAD:vercel.json"], text=True)
assert _git_blob_sha(_tracked_vercel_config) == "739e3146fbee853d06df09f59e3972acdad7944e", "Committed Vercel routes/redirects or the approved A7s CSP baseline changed."
_emi_style = re.search(r"<style\b[^>]*>[\s\S]*?</style>", _emi_source, re.I)
assert _emi_style and _git_blob_sha(_emi_style.group(0)) == "313fa77c1f120bc2c6d205d6df7cac1bdeb7f360", "Locked inline EMI calculator CSS changed."
_emi_form = re.search(r'<form id="loan-form"[^>]*>[\s\S]*?</form>', _emi_source, re.I)
assert _emi_form and _git_blob_sha(_emi_form.group(0)) == "dff94086048c64abcb643c2d32654b578a4c95b6", "Locked EMI calculator form markup/positioning changed."

def _ui_fragment(marker):
    pos = _build_source.index(marker)
    start = _build_source.rfind('"ui":', 0, pos)
    end = _build_source.index('"guide":', pos)
    assert start >= 0 and end > pos, "Unable to isolate locked calculator UI source for " + marker
    fragment = _build_source[start:end]
    if marker == 'id="zakat-submit"':
        # The ticker is an approved additive navigation strip, not part of the locked calculator form.
        fragment, removed = re.subn(r'^\s*\'<div class="zakat-ticker"[\\s\\S]*?</div></div>\' \\+\\n', "", fragment, count=1, flags=re.M)
        assert removed == 1, "Expected exactly one additive Zakat ticker before the locked calculator form"
    if marker == 'id="yd-submit"':
        original_input = '<input class="@I@" id="yd-value" type="number" min="0" max="1000000" step="any" inputmode="decimal" value="80" required>'
        text_input = '<input class="@I@" id="yd-value" type="text" inputmode="text" value="80" required>'
        assert fragment.count(text_input) == 1, "Years-to-Days must expose exactly one static text-capable value input"
        fragment = fragment.replace(text_input, original_input, 1)
    return fragment

for _marker, _expected in (
    ('id="t-count"', "be61d415a0ad7fb5d5c2a0515f3fdb2cb03b3301"),
    ('id="yd-submit"', "62ebae0620e8c92fe97fc4d6e412f59b689673ef"),
    ('id="zakat-submit"', "492a9eb171087db2746efcd538be4b12605e9b06"),
):
    assert _git_blob_sha(_ui_fragment(_marker)) == _expected, "Locked calculator UI markup/positioning changed: " + _marker

_tools_block = _build_source.split("TOOLS = [", 1)[1].split("CATEGORIES = [", 1)[0]
_categories_block = _build_source.split("CATEGORIES = [", 1)[1].split("URDU = {", 1)[0]
_static_block = _build_source.split("static_pages = [", 1)[1].split("    for path, title", 1)[0]
_tool_slugs = re.findall(r'"slug"\s*:\s*"([^"]+)"', _tools_block)
_category_slugs = re.findall(r'"slug"\s*:\s*"([^"]+)"', _categories_block)
_static_paths = re.findall(r'\(\s*"(\/[^"]+\/)"', _static_block)
assert _tool_slugs == ["zakat-calculator", "bmi-calculator", "profit-loss-calculator", "discount-calculator", "age-calculator", "unit-converter", "standard-calculator", "tasbih-counter", "stopwatch"], "Existing calculator URL inventory changed."
assert _category_slugs == ["money", "health", "time", "math", "worship"], "Existing category URL inventory changed."
assert _static_paths == ["/about/", "/privacy/", "/methodology/", "/editorial-policy/", "/terms/", "/affiliate-disclosure/", "/accessibility/", "/contact/"], "Static-page URL inventory changed unexpectedly."
assert _git_blob_sha((_repo / "extra_calculator_pages.py").read_text(encoding="utf-8")) == "510409bad9f261422b12687bbb83f51a5ac62075", "Additional calculator URL generator changed."
assert _git_blob_sha((_repo / "hub_page.py").read_text(encoding="utf-8")) == "9caf58de2eb1cf2c29a32754cfe1128cd52d7098", "Hub URL generator changed."
print("PASS: PR #366 baseline locks preserve shared/inline CSS, all four calculator UI fragments, Vercel redirects and existing URL inventories.")
# A7s analytics must be present exactly once in every generated HTML page.
a7s_tag = '<script defer data-site="s_dohdeyaq" data-scroll-depth data-outbound-links data-url-privacy="standard" referrerpolicy="no-referrer" src="https://a7s.ai/js/a7s-privacy.js"></script>'
generated_html_pages = [
    path for path in ROOT.rglob("*.html")
    if "<html" in path.read_text(encoding="utf-8").lower()
]
assert generated_html_pages, "No generated HTML pages available for A7s verification"
for generated_page in generated_html_pages:
    generated_html = generated_page.read_text(encoding="utf-8")
    assert generated_html.count(a7s_tag) == 1, (
        f"A7s privacy script must appear exactly once in {generated_page}"
    )
    assert generated_html.index(a7s_tag) < generated_html.lower().index("</head>"), (
        f"A7s privacy script must be inside the document head in {generated_page}"
    )
