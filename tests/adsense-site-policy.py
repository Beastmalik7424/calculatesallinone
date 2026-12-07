#!/usr/bin/env python3
"""Site-side AdSense policy checks for calculateallinone. Checks headings, exact
phrases and date format. Does not check word counts (see tests/content-gates.py)."""
import re
import html
import json
import sys
from pathlib import Path

ROOT = Path("public")
TOOLS_WITH_EXAMPLE = ["stopwatch", "query-calculator", "ratio-calculator"]
AFFILIATE_PHRASE = "Advertising is not enabled on the site at present"
ERRORS = []


def page_text(path):
    raw = (ROOT / path / "index.html").read_text(encoding="utf-8")
    raw = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw))).strip()


def has_heading(path, name):
    raw = (ROOT / path / "index.html").read_text(encoding="utf-8")
    return re.search(r"<h[1-6][^>]*>\s*" + re.escape(name) + r"\s*</h[1-6]>", raw) is not None


def check(cond, msg):
    if not cond:
        ERRORS.append(msg)


all_html = "".join(p.read_text(encoding="utf-8") for p in ROOT.rglob("index.html"))
check("Marketplace guide" not in all_html, "built pages still mention 'Marketplace guide'")
check('href="/marketplaces/"' not in all_html, "a link to /marketplaces/ still exists")

fazier_anchors = re.findall(
    r"""<a\b(?=[^>]*\bhref=["']https://fazier\.com(?:/[^"']*)?["'])[^>]*>""",
    all_html,
    flags=re.I,
)
for anchor in fazier_anchors:
    rel_match = re.search(r"""\brel=["']([^"']*)["']""", anchor, flags=re.I)
    rel_tokens = set(rel_match.group(1).lower().split()) if rel_match else set()
    check(bool(rel_tokens & {"nofollow", "sponsored"}),
          "sitewide Fazier badge links must be qualified with rel=nofollow or rel=sponsored")
    target_match = re.search(r"""\btarget=["']([^"']*)["']""", anchor, flags=re.I)
    if target_match and target_match.group(1).lower() == "_blank":
        check(bool(rel_tokens & {"noopener", "noreferrer"}),
              "sitewide Fazier badge opening a new tab must retain noopener or noreferrer")


check("malikadeelbhatti@gmail.com" in page_text("contact"), "/contact/ does not show the contact email")
check(AFFILIATE_PHRASE in page_text("affiliate-disclosure"),
      "/affiliate-disclosure/ must contain the exact phrase: " + AFFILIATE_PHRASE)


privacy_text = page_text("privacy")
affiliate_text = page_text("affiliate-disclosure")
terms_text = page_text("terms")
check("No Google AdSense ad units are currently displayed" in privacy_text,
      "/privacy/ must distinguish the current no-ad state from future advertising.")
check("does not currently load the AdSense ad-serving script" in privacy_text,
      "/privacy/ must accurately describe the current inactive ad-code state.")
check("No advertising is served and no consent management platform is currently active" in privacy_text,
      "/privacy/ must not imply a CMP is already operating when no CMP is configured.")
check("Google-certified CMP integrated with the IAB Transparency and Consent Framework (TCF)" in privacy_text,
      "/privacy/ must state the certified-CMP/TCF prerequisite before regional personalized ads are enabled.")
check("you will be asked for consent through a Google-certified consent message" not in privacy_text,
      "/privacy/ must not promise a consent flow that is not currently deployed.")
check("CalculatesAll may show advertising served by Google AdSense" not in privacy_text,
      "/privacy/ must not imply that AdSense is currently active.")
for phrase in (
    "Site operator: Muhammad Fayyaz Adeel, operating CalculateAllInOne",
    "Jurisdiction: Punjab, Pakistan",
    "DoubleClick",
    "No advertising consent banner is active",
    "November 28, 2026",
    "Effective date: 28 November 2026",
    "under 13",
    "This policy governs Google AdSense and DoubleClick advertising if and when ads are enabled",
):
    check(phrase.casefold() in privacy_text.casefold(), "/privacy/ is missing required disclosure: " + phrase)
# The four priority calculators must publish a truthful WebApplication entity,
# one visible FAQPage, canonical metadata and the existing footer policy links.
for slug in ("emi-calculator", "tasbih-counter", "years-to-days-calculator", "zakat-calculator"):
    page_path = ROOT / slug / "index.html"
    raw = page_path.read_text(encoding="utf-8")
    check(len(re.findall(r"<h1\b", raw, re.I)) == 1,
          f"/{slug}/ must contain exactly one H1.")
    canonical = re.search(r"<link\b[^>]*rel=['\"]canonical['\"][^>]*href=['\"]([^'\"]+)", raw, re.I)
    check(canonical is not None and canonical.group(1) == "https://calculateallinone.vercel.app/" + slug + "/",
          f"/{slug}/ must have its exact self-referencing canonical.")
    footer_match = re.search(r"<footer\b[^>]*>([\s\S]*?)</footer>", raw, re.I)
    footer_html = footer_match.group(1) if footer_match else ""
    for required_path in ("/privacy/", "/terms/", "/about/", "/contact/"):
        check(f'href="{required_path}"' in footer_html,
              f"/{slug}/ footer must link to {required_path}.")
    parsed = []
    for match in re.finditer(r"<script\b(?=[^>]*type=['\"]application/ld\+json['\"])[^>]*>([\s\S]*?)</script>", raw, re.I):
        try:
            value = json.loads(match.group(1))
            parsed.extend(value if isinstance(value, list) else [value])
        except json.JSONDecodeError:
            check(False, f"/{slug}/ contains invalid JSON-LD.")
    applications = [node for node in parsed if isinstance(node, dict) and node.get("@type") == "WebApplication"]
    faqs = [node for node in parsed if isinstance(node, dict) and node.get("@type") == "FAQPage"]
    check(len(applications) == 1, f"/{slug}/ must contain exactly one WebApplication entity.")
    check(len(faqs) == 1, f"/{slug}/ must contain exactly one FAQPage entity.")
    if applications:
        app = applications[0]
        check(app.get("url") == "https://calculateallinone.vercel.app/" + slug + "/",
              f"/{slug}/ WebApplication URL must match the canonical.")
        check(bool(app.get("name")) and bool(app.get("applicationCategory")) and app.get("operatingSystem") == "Any",
              f"/{slug}/ WebApplication must describe the actual browser calculator.")
        check(app.get("offers", {}).get("price") == "0",
              f"/{slug}/ WebApplication must describe the free calculator accurately.")
        check(not any(key in app for key in ("aggregateRating", "review", "reviews")),
              f"/{slug}/ must not invent ratings or reviews.")
    main_match = re.search(r"<main\b[^>]*>([\s\S]*?)</main>", raw, re.I)
    main_html = main_match.group(1) if main_match else ""
    main_html = re.sub(r"<form\b[\s\S]*?</form>", " ", main_html, flags=re.I)
    main_html = re.sub(r"<script\b[\s\S]*?</script>|<style\b[\s\S]*?</style>", " ", main_html, flags=re.I)
    main_text = html.unescape(re.sub(r"<[^>]+>", " ", main_html))
    editorial_words = len(re.findall(r"[\w’'-]+", main_text, re.UNICODE))
    check(editorial_words >= 400,
          f"/{slug}/ must retain at least 400 words of original explanatory content outside its calculator form (found {editorial_words}).")
    print(f"CONTENT /{slug}/: {editorial_words} explanatory words outside calculator form")
    if faqs:
        visible = page_text(slug)
        questions = faqs[0].get("mainEntity", [])
        check(bool(questions), f"/{slug}/ FAQPage must contain visible questions.")
        for question in questions:
            check(question.get("name", "") in visible,
                  f"/{slug}/ FAQPage question must match visible content: {question.get('name', '')}")
            answer = question.get("acceptedAnswer", {}).get("text", "")
            check(bool(answer) and answer in visible,
                  f"/{slug}/ FAQPage answer must match visible content: {question.get('name', '')}")

privacy_html = (ROOT / "privacy" / "index.html").read_text(encoding="utf-8")
check(re.search(r"""href=["']https://www.google.com/settings/ads["']""", privacy_html) is not None,
      "/privacy/ must link to Google's Ads Settings opt-out.")
check(re.search(r"""href=["']https://www.aboutads.info["']""", privacy_html) is not None,
      "/privacy/ must link to the aboutads.info opt-out.")
check(re.search(r"""<script\b[^>]*src=["']https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js""", all_html, re.I) is None,
      "AdSense must not be loaded in the initial HTML before explicit consent.")
build_source = (Path("build.py")).read_text(encoding="utf-8")
check("ADSENSE_CMP_VERIFIED" in build_source,
      "AdSense must remain disabled until a verified CMP gate is configured.")
check("ADSENSE_CMP_INTEGRATION_ACTIVE = False" in build_source,
      "AdSense must remain code-level disabled until a certified CMP/TCF runtime is integrated.")
check('src="/assets/cookie-consent.js' not in all_html,
      "a non-certified home-grown consent script must not be shipped on generated pages.")
check(not (Path("static") / "cookie-consent.js").exists(),
      "the non-certified home-grown consent source must be removed.")
check("ca-adsense-client" not in all_html and "ca-adsense-consent-ready" not in all_html,
      "unconnected ad-loader configuration must not be emitted into page HTML.")
check("No advertising consent banner is active" in privacy_text,
      "/privacy/ must not present a custom accept/reject notice as legal advertising consent.")
check("does not store an advertising-consent preference" in privacy_text,
      "/privacy/ must not claim to store an advertising consent signal.")
check("No advertising is served and no consent management platform is currently active" in privacy_text,
      "/privacy/ must state that ads and a certified CMP are both inactive.")
check("cookie_consent" not in privacy_text,
      "/privacy/ must not disclose a legacy preference that is no longer used.")
check("No AdSense ad units are currently displayed" in affiliate_text,
      "/affiliate-disclosure/ must accurately state that no ad units are active.")
check("does not currently load the AdSense ad-serving script" in affiliate_text,
      "/affiliate-disclosure/ must distinguish publisher verification from active ad serving.")
check("Advertising is not currently displayed" in terms_text,
      "/terms/ must not imply that advertising is already being displayed.")
check("Advertising may appear on some pages" not in terms_text,
      "/terms/ must not use ambiguous present/future advertising language.")

for slug in TOOLS_WITH_EXAMPLE:
    required_headings = ("How it is calculated", "Use this stopwatch for a single timed interval", "Accuracy and limits", "Worked examples") if slug == "stopwatch" else ("Worked example", "Method", "Limits")
    for name in required_headings:
        check(has_heading(slug, name), f"/{slug}/ has no heading exactly '{name}'")

check(has_heading("tasbih-counter", "Worked example: target and remaining count"),
      "/tasbih-counter/ must contain one checkable target/remaining-count example.")

tasbih_html = (ROOT / "tasbih-counter" / "index.html").read_text(encoding="utf-8")
tasbih_description = re.search(r'<meta name="description" content="([^"]+)"', tasbih_html)
check(tasbih_description is not None and "Tasbih calculator" in tasbih_description.group(1) and "digital Tasbih counter" in tasbih_description.group(1),
      "/tasbih-counter/ search snippet must retain the primary GSC query and the page's established digital Tasbih counter wording.")
check(not has_heading("tasbih-counter", "Method"),
      "/tasbih-counter/ should not repeat a separate generic method section.")
check(not has_heading("tasbih-counter", "Limits"),
      "/tasbih-counter/ should integrate its limits into the relevant privacy and scope sections.")

for p in ROOT.rglob("index.html"):
    m = re.search(r"Last updated:\s*(\d{4}-\d{2}-\d{2})(?=\s|<)", p.read_text(encoding="utf-8"))
    if m:
        check(re.fullmatch(r"\d{4}-\d{2}-\d{2}", m.group(1)) is not None,
              f"{p}: 'Last updated' is not YYYY-MM-DD")

# Regression gates for the two pages where the live preview exposed repeated
# explanations. These checks target duplicate sections, not arbitrary word counts.
discount_html = (ROOT / "discount-calculator" / "index.html").read_text(encoding="utf-8")
for repeated_heading in (
    "Single discount worked example",
    "Stacked discounts",
    "Successive discounts worked example",
):
    check(not has_heading("discount-calculator", repeated_heading),
          f"/discount-calculator/ repeats the concept in '{repeated_heading}'")

savings_formula_count = discount_html.count("Amount saved equals original price multiplied by the discount percentage, divided by 100.")
check(savings_formula_count == 1,
      f"/discount-calculator/ must show its primary savings formula exactly once (found {savings_formula_count})")
final_price_formula_count = discount_html.count("Final price equals original price minus the amount saved.")
check(final_price_formula_count == 1,
      f"/discount-calculator/ must show its final-price formula exactly once (found {final_price_formula_count})")

bmi_html = (ROOT / "bmi-calculator" / "index.html").read_text(encoding="utf-8")
for repeated_heading in (
    "Why BMI is used",
    "Groups where BMI needs care",
    "BMI formula and worked example",
    "BMI questions and mistakes",
    "What a BMI result is useful for and what it is not",
):
    check(not has_heading("bmi-calculator", repeated_heading),
          f"/bmi-calculator/ repeats material already covered in '{repeated_heading}'")
check(has_heading("bmi-calculator", "How to use this BMI calculator"),
      "/bmi-calculator/ must retain clear practical measurement instructions")
check(has_heading("bmi-calculator", "BMI interpretation for South Asian adults"),
      "/bmi-calculator/ must retain its source-backed South Asian thresholds")
check(not has_heading("bmi-calculator", "How to measure consistently"),
      "/bmi-calculator/ must not reintroduce superseded duplicate measurement guidance")
check(not has_heading("bmi-calculator", "Pakistan and South Asia context"),
      "/bmi-calculator/ must not reintroduce the superseded duplicate South Asia section")

check(has_heading("profit-loss-calculator", "When product profit differs from operating profit"),
      "/profit-loss-calculator/ must distinguish product profit from business operating profit with a worked example")

def faq_questions(slug):
    raw = (ROOT / slug / "index.html").read_text(encoding="utf-8")
    main = re.search(r"<main\b[^>]*>(.*?)</main>", raw, re.S | re.I)
    if not main:
        return []
    return [
        re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", item))).strip()
        for item in re.findall(r"<summary\b[^>]*>(.*?)</summary>", main.group(1), re.S | re.I)
    ]

zakat_questions = faq_questions("zakat-calculator")
check(len(zakat_questions) == len(set(question.casefold() for question in zakat_questions)),
      "/zakat-calculator/ must not repeat FAQ questions")
check("Is Zakat due on my home?" not in zakat_questions and "Do I subtract debts?" not in zakat_questions,
      "/zakat-calculator/ must not repeat the home and debt topics already answered in its main FAQs")

profit_html = (ROOT / "profit-loss-calculator" / "index.html").read_text(encoding="utf-8")
for repeated_heading in (
    "Profit and loss in a business",
    "Example with a loss",
    "More common mistakes",
    "Profit loss calculator: cost versus selling price",
    "Profit margin versus markup: practical comparison",
):
    check(not has_heading("profit-loss-calculator", repeated_heading),
          f"/profit-loss-calculator/ repeats material already explained in '{repeated_heading}'")
check(has_heading("profit-loss-calculator", "Pakistan shop example: include direct selling costs"),
      "/profit-loss-calculator/ must retain its distinctive local-cost example")

# Urdu content must accurately describe the calculator modes exposed in the UI.
ur_profit = page_text("ur/profit-loss-calculator")
check("یہ کیلکولیٹر قیمت خرید پر فیصد دکھاتا ہے۔" not in ur_profit,
      "/ur/profit-loss-calculator/ must not claim that every percentage uses cost as its base")
for phrase in ("کاروباری موڈ", "آپریٹنگ منافع", "آپریٹنگ مارجن", "مارک اپ", "مجموعی مارجن", "PKR 880", "PKR 1,100", "PKR 220"):
    check(phrase in ur_profit, "/ur/profit-loss-calculator/ is missing mode-specific explanation or the verified PKR example: " + phrase)

ur_standard = page_text("ur/standard-calculator")
check("نہیں۔ یہ روزمرہ کے بنیادی حساب کے لیے ہے۔" not in ur_standard,
      "/ur/standard-calculator/ must not deny the Scientific Mode that the UI provides")
for phrase in ("سائنسی موڈ", "قوت", "جذر", "لوگارتھم", "فیکٹوریل", "DEG", "RAD"):
    check(phrase in ur_standard, "/ur/standard-calculator/ is missing a supported Scientific Mode explanation: " + phrase)

ur_discount = page_text("ur/discount-calculator")
check("ٹیکس آخری قیمت کے بعد شامل کریں۔" not in ur_discount,
      "/ur/discount-calculator/ must not present one universal tax order")
check("PKR 3,240" in ur_discount,
      "/ur/discount-calculator/ must retain one concrete successive-discount example")
check("ٹیکس کی بنیاد دکان اور مقامی قواعد کے مطابق مختلف ہو سکتی ہے" in ur_discount,
      "/ur/discount-calculator/ must state that tax treatment varies and is excluded")

ur_stopwatch = page_text("ur/stopwatch")
check("ٹیب بدلنے پر بھی وقت درست رہتا ہے" not in ur_stopwatch,
      "/ur/stopwatch/ must not guarantee accuracy when background-tab scheduling is variable")
check("پس منظر میں ٹیب کی تازہ کاری میں تاخیر ہو سکتی ہے" in ur_stopwatch,
      "/ur/stopwatch/ must explain the background-tab display limitation")

ur_age = page_text("ur/age-calculator")
check("28 فروری 2000" in ur_age and "1 مارچ 2024" in ur_age and "24 سال، 0 مہینے اور 2 دن" in ur_age,
      "/ur/age-calculator/ must include a worked leap-day example with the verified calendar-age result")

ur_discount = page_text("ur/discount-calculator")
check("اصل قیمت = رعایت کے بعد قیمت ÷ (1 − ڈسکاؤنٹ فیصد ÷ 100)" in ur_discount and
      "3,600 ÷ 0.80 = PKR 4,500" in ur_discount,
      "/ur/discount-calculator/ must explain how to recover the original price from a discounted price")

ur_unit = page_text("ur/unit-converter")
for phrase in (
    "وزن کے زمرے میں kg، g، lb اور oz دستیاب ہیں",
    "لمبائی کے زمرے میں m، cm، km، ft، in اور mi",
    "درجہ حرارت کے لیے °C، °F اور K موجود ہیں",
    "1 lb = 0.45359237 kg",
    "1 oz = 28.349523125 g",
    "1 km = 1,000 m",
    "1 ft = 30.48 cm",
    "1 in = 2.54 cm",
    "1 mi = 1,609.344 m",
    "°F = (°C × 9 ÷ 5) + 32",
    "K = °C + 273.15",
):
    check(phrase in ur_unit, "/ur/unit-converter/ is missing supported-unit detail or an exact conversion: " + phrase)

# Exact, visible professional-advice disclaimers are required on finance and health tools.
finance_health_disclaimer = "Disclaimer: This calculator provides mathematical estimates for informational and planning purposes only and does not constitute financial, tax, or medical advice."
zakat_disclaimer = "Disclaimer: This calculator provides an estimate for planning purposes only and is not a religious ruling (fatwa). Confirm your Zakat obligation with a qualified Islamic scholar."
for slug in ("emi-calculator", "bmi-calculator"):
    check(finance_health_disclaimer in page_text(slug),
          f"/{slug}/ must show the exact finance/health informational disclaimer.")
calorie_disclaimer = "Disclaimer: This calculator provides mathematical estimates for informational and planning purposes only and does not constitute medical or dietary advice."
check(calorie_disclaimer in page_text("calorie-calculator"),
      "/calorie-calculator/ must show the exact health informational disclaimer.")
check(zakat_disclaimer in page_text("zakat-calculator"),
      "/zakat-calculator/ must show the exact religious-guidance disclaimer.")


# Regression: the stopwatch must not repeat its limitations section.
stopwatch_html = (ROOT / "stopwatch" / "index.html").read_text(encoding="utf-8")
stopwatch_headings = re.findall(
    r"<h[2-3][^>]*>(.*?)</h[2-3]>",
    stopwatch_html,
    re.S | re.I,
)
stopwatch_limit_headings = [
    html.unescape(re.sub(r"<[^>]+>", " ", heading)).strip()
    for heading in stopwatch_headings
    if "limits" in html.unescape(re.sub(r"<[^>]+>", " ", heading)).lower()
]
check(len(stopwatch_limit_headings) == 1,
      f"/stopwatch/ must contain exactly one heading about limits (found {len(stopwatch_limit_headings)})")
check(len([h for h in stopwatch_headings if "worked example" in html.unescape(re.sub(r"<[^>]+>", " ", h)).lower()]) == 1,
      "/stopwatch/ must contain one worked-example section, not repeated worked-example headings")
stopwatch_visible = page_text("stopwatch")
check(stopwatch_visible.count("An elapsed interval of 83 seconds") == 1 and stopwatch_visible.count("An elapsed interval of 3,725 seconds") == 1,
      "/stopwatch/ must not repeat the same 83-second and 3,725-second worked examples")
check("a lap is a checkpoint" not in stopwatch_visible.casefold(),
      "/stopwatch/ must not imply that a lap/split control exists when the UI has no such control")
check("does not provide lap or split controls" in stopwatch_visible.casefold(),
      "/stopwatch/ must state that the current tool measures one interval and has no lap/split control")
stopwatch_heading_text = [
    html.unescape(re.sub(r"<[^>]+>", " ", heading)).strip().casefold()
    for heading in stopwatch_headings
]
for obsolete_heading in ("how it works", "starting and stopping", "method"):
    check(obsolete_heading not in stopwatch_heading_text,
          f"/stopwatch/ must not repeat its calculation or control instructions in a separate '{obsolete_heading}' section; headings={stopwatch_heading_text}")
check("the stopwatch reads the browser clock" not in stopwatch_visible.casefold(),
      "/stopwatch/ must describe the actual performance.now() implementation, not a generic browser clock")
check("elapsed time is calculated from the start time, so it stays accurate" not in stopwatch_visible.casefold(),
      "/stopwatch/ must not promise accurate real-time background-tab display updates")
check("press start to begin timing, stop to pause, and reset to clear" not in stopwatch_visible.casefold(),
      "/stopwatch/ must not repeat the same button instructions in the worked-method callout")
check("performance.now()" in stopwatch_visible,
      "/stopwatch/ must explain the monotonic elapsed-time source actually used by the code")
check("MDN Performance.now()" in stopwatch_visible and "MDN Page Visibility API" in stopwatch_visible,
      "/stopwatch/ must cite the browser timing API and background-tab behavior it describes")
check("background tabs may delay display updates" in stopwatch_visible.casefold(),
      "/stopwatch/ must distinguish elapsed-time measurement from delayed background display refresh")
check(stopwatch_visible.count("completed sessions are not saved") == 1,
      "/stopwatch/ must explain the no-history limitation once, not repeat it in multiple sections")
check("the page does not store completed sessions" not in stopwatch_visible.casefold(),
      "/stopwatch/ must not repeat the no-history limitation in the accuracy section")
check("does it keep running if i switch tabs?" not in stopwatch_visible.casefold(),
      "/stopwatch/ must not repeat the background-tab explanation in both the guide and FAQ")
check("no independent timing calibration is claimed" not in stopwatch_visible.casefold(),
      "/stopwatch/ must not repeat the same accuracy disclaimer in the Sources section")

# Years-to-Days content-quality regression: prevent query-phrase stuffing,
# repeated answers and oversized reference tables from returning.
years_html = (ROOT / "years-to-days-calculator" / "index.html").read_text(encoding="utf-8")
years_visible = page_text("years-to-days-calculator")
years_faq = re.search(r'<h2[^>]*>Common questions</h2>(.*?)<h2[^>]*>Sources</h2>', years_html, re.S)
years_faq_count = len(re.findall(r'<details\\b', years_faq.group(1))) if years_faq else -1
check("Searches such as" not in years_visible and "Search questions about years, months and exact dates" not in years_visible,
      "/years-to-days-calculator/ must answer intent naturally, not narrate keyword variants or search queries")
check(years_visible.count("5 years = 1,826.2125 days") == 1,
      "/years-to-days-calculator/ must present the five-year Gregorian example once, not repeat it in the answer block and guide")
check(years_visible.count("19 years = 6,939.6075 days") == 1,
      "/years-to-days-calculator/ must present the 19-year worked result once, not repeat it in guide and FAQ")
check(years_visible.count("30 years = 10,957.275 days") == 1,
      "/years-to-days-calculator/ must present the 30-year worked result once, not repeat it in guide and FAQ")
check(years_faq_count >= 0 and years_faq_count <= 7,
      f"/years-to-days-calculator/ must keep FAQs focused and non-repetitive (found {years_faq_count})")
check("Show all 65 years-to-days reference examples" not in years_visible and
      "Show 45 additional day-to-years examples" not in years_visible,
      "/years-to-days-calculator/ must not publish exhaustive repetitive lookup tables")
check(len(re.findall(r'<tr\\b', years_html)) <= 20,
      "/years-to-days-calculator/ reference tables must remain a concise aid, not dozens of repeated numeric rows")
check("exact calendar interval" in years_visible.casefold() and
      "365.2425" in years_visible and "365.25" in years_visible,
      "/years-to-days-calculator/ must retain its distinct conversion assumptions and exact-date explanation")

for e in ERRORS:
    print("FAIL:", e)
print(f"{len(ERRORS)} failing checks")
sys.exit(1 if ERRORS else 0)
