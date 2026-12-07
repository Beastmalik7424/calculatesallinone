#!/usr/bin/env python3
"""Focused regression checks for the Urdu BMI page's answerability and trust signals."""
import html
import json
import re
from pathlib import Path

PAGE = Path("public/ur/bmi-calculator/index.html")
SITE = "https://calculateallinone.vercel.app"
EXPECTED_TITLE = "بالغ BMI کیلکولیٹر اردو میں | وزن اور قد | CalculatesAll"
EXPECTED_DESCRIPTION = "بالغوں کا BMI اردو میں نکالیں۔ وزن kg/lb اور قد cm یا فٹ/انچ درج کریں، فارمولا اور WHO حدود سمجھیں۔ BMI اسکریننگ ہے، تشخیص نہیں۔"


def visible(value):
    value = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", value)
    value = re.sub(r"<[^>]+>", " ", value)
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def main():
    assert PAGE.is_file(), "Urdu BMI page was not generated"
    raw = PAGE.read_text(encoding="utf-8")
    main_match = re.search(r"<main\b[^>]*>(.*?)</main>", raw, re.S | re.I)
    assert main_match, "Urdu BMI page is missing main content"
    body = main_match.group(1)

    title = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
    description = re.search(r'<meta name="description" content="([^"]*)"', raw)
    assert title and html.unescape(title.group(1)) == EXPECTED_TITLE, "Unexpected Urdu BMI search title"
    assert description and html.unescape(description.group(1)) == EXPECTED_DESCRIPTION, "Unexpected Urdu BMI meta description"
    assert len(EXPECTED_TITLE) < 60, "Title exceeds the site's tested title limit"
    assert 70 <= len(EXPECTED_DESCRIPTION) < 160, "Meta description is outside the site's tested length range"
    assert f'<link rel="canonical" href="{SITE}/ur/bmi-calculator/">' in raw, "Canonical URL changed"
    assert '<meta name="robots" content="index, follow, max-snippet:-1">' in raw, "Urdu BMI page must remain indexable"
    assert '<html lang="ur" dir="rtl">' in raw, "Urdu language or RTL direction changed"

    h1s = re.findall(r"<h1\b[^>]*>(.*?)</h1>", body, re.S | re.I)
    assert len(h1s) == 1, f"Expected exactly one H1, found {len(h1s)}"
    first_paragraph = re.search(r"</h1>\s*<p\b[^>]*>(.*?)</p>", body, re.S | re.I)
    assert first_paragraph, "A direct opening answer must follow the H1"
    opening = visible(first_paragraph.group(1))
    for phrase in ("BMI", "وزن", "قد", "میٹر", "اسکریننگ"):
        assert phrase in opening, f"Answer-first opening is missing {phrase!r}"
    assert "÷" in opening and "²" in opening, "Opening must state the BMI formula directly"
    assert len(opening.split()) >= 20, "Opening answer must contain enough context to stand alone"
    assert "تشخیص نہیں" in opening, "Opening must clarify that BMI is not a diagnosis"

    assert 'id="bmi-form"' in body and "BMI کا حساب کریں" in body, "Existing BMI calculator form or action is missing"
    assert 'id="bmi-urdu-summary"' not in body, "Redundant summary must not repeat the opening formula and category explanation"
    assert "وزن اور قد کی پیمائش کیسے درست رکھیں?" in body, "Missing practical measurement guidance"
    assert "جنوبی ایشیائی افراد کے لیے اضافی BMI حدود کیا ہیں?" in body, "Missing South Asian risk-threshold explanation"
    assert "پاکستان میں BMI calculator" in body, "Missing GSC-backed Pakistan BMI query explanation"
    assert "Body Mass Index کا اردو مطلب جسمانی کمیت کا اشاریہ ہے" in body, "Missing GSC-backed Urdu meaning explanation"
    for repeated_heading in (
        "BMI کیا ہے اور اسے کیسے نکالتے ہیں?",
        "بالغوں کے BMI کی معیاری حدود کیا ہیں?",
        "BMI کن باتوں کی نشاندہی نہیں کرتا?",
        "BMI کے نتیجے کے بعد کیا کرنا چاہیے?",
    ):
        assert repeated_heading not in body, f"Redundant Urdu BMI section remains: {repeated_heading}"

    # The international WHO categories stay unchanged; Asian action points are explicitly contextualised.
    for phrase in ("18.5", "25", "30", "23.0", "27.5", "WHO"):
        assert phrase in visible(body), f"Missing supported BMI threshold or source: {phrase}"
    body_text = visible(body)
    assert "درجہ اصل غیر گول شدہ BMI سے منتخب ہوتا ہے" in body_text, "Urdu BMI category must use the unrounded value"
    assert "اصل BMI 24.9827" in body_text and "25.0" in body_text, "Urdu BMI guidance must explain a rounded 25.0 that remains in the normal category"
    assert "پہلے BMI کو ایک اعشاری جگہ تک گول کرتا ہے" not in body_text, "Urdu BMI copy must not say rounded display values determine the category"
    assert "گول کرکے دکھائی گئی قدر کے مطابق درجہ منتخب کرتا ہے" not in body_text, "Urdu BMI section must not repeat the old rounding rule"
    assert "درجہ بندی کا متبادل نہیں" in body_text, "Asian action points must not be presented as a replacement global classification"
    assert "تمام ایشیائی آبادیوں کے لیے ایک ہی نئی حد مقرر نہیں کی جا سکتی" in body_text, "Asian risk thresholds need a population-specific limitation"

    for domain in ("who.int", "cdc.gov", "nhs.uk", "pubmed.ncbi.nlm.nih.gov"):
        assert domain in body, f"Missing visible authoritative source link: {domain}"
    assert "صفحے کے منتظم" in body and "Muhammad Fayyaz Adeel" in body and 'href="/about/"' in body, "Missing truthful maintainer identity"
    assert "طبی تشخیص یا علاج کا متبادل نہیں" in body, "The page must retain its medical-use limitation"
    assert "طبی ماہر نے جائزہ لیا" not in body, "The page must not claim an unverified medical review"

    schemas = []
    for match in re.finditer(r'<script\b[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', raw, re.S | re.I):
        parsed = json.loads(match.group(1))
        schemas.extend(parsed if isinstance(parsed, list) else [parsed])
    page = next((item for item in schemas if item.get("@type") == "WebPage"), None)
    faq = next((item for item in schemas if item.get("@type") == "FAQPage"), None)
    breadcrumb = next((item for item in schemas if item.get("@type") == "BreadcrumbList"), None)
    organization = next((item for item in schemas if item.get("@type") == "Organization"), None)
    assert page and faq and breadcrumb and organization, "Missing WebPage, FAQPage, BreadcrumbList or Organization JSON-LD"
    assert not any(item.get("@type") == "WebApplication" for item in schemas), "Ineligible SoftwareApplication rich-result markup must be omitted without genuine public ratings or reviews"
    assert "inLanguage" not in breadcrumb, "BreadcrumbList must not use the unsupported inLanguage property"
    assert "https://github.com/Beastmalik7424/calculatesallinone" in organization.get("sameAs", []), "Organization must link to its official source repository"
    assert page.get("author", {}).get("@id") == SITE + "/#maintainer", "WebPage author entity is missing"
    assert page.get("publisher", {}).get("@id") == SITE + "/#organization", "WebPage publisher entity is missing"
    assert page.get("dateModified") == "2026-11-21", "Verified page-specific content update date is missing"
    citations = " ".join(page.get("citation", []))
    for domain in ("who.int", "cdc.gov", "nhs.uk", "pubmed.ncbi.nlm.nih.gov"):
        assert domain in citations, f"Missing structured citation: {domain}"

    visible_questions = [
        visible(q) for q in re.findall(r"<summary\b[^>]*>(.*?)</summary>", body, re.S | re.I)
    ]
    schema_questions = [item.get("name") for item in faq.get("mainEntity", [])]
    assert len(visible_questions) >= 6, "Expected useful visible FAQ coverage"
    assert schema_questions == visible_questions, "FAQ JSON-LD must exactly match visible FAQ questions"
    assert len(re.findall(r"<h2\b[^>]*>.*?\?</h2>", body, re.S | re.I)) >= 2, "Expected distinct question-led answer sections"

    print("PASS: Urdu BMI title, description, canonical and indexability")
    print("PASS: answer-first definition, non-repetitive measurement guidance and South Asian context")
    print("PASS: WHO and South Asian BMI thresholds are distinguished accurately")
    print("PASS: visible authoritative citations, maintainer disclosure and medical-review limitation")
    print("PASS: WebPage, FAQ, BreadcrumbList and Organization structured data match visible content; no unsupported app rating is invented")
    print("PASS: existing BMI form remains present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
