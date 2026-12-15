from pathlib import Path
import json
import re

ROOT = Path("public")
SITE = "https://calculateallinone.vercel.app"
PAGES = {
    "percentage-calculator": {
        "hub": "math",
        "app": "UtilitiesApplication",
        "questions": [
            "What is 25% of 200?",
            "What percentage is 45 of 250?",
            "What percentage is 30 out of 120?",
            "How do I calculate percentage of marks?",
            "How do I calculate percentage of marks for multiple subjects?",
            "What is the percentage change from 80 to 100?",
            "Why does a 20% rise followed by a 20% fall not return to the starting amount?",
            "How do I find the whole when I know the part and percentage?",
            "What is the difference between percentage points and percentage change?",
        ],
        "related": ["discount-calculator", "profit-loss-calculator", "fraction-calculator"],
        "headings": ["Worked percentage examples", "Discounts and tax", "Percentage increase and decrease", "How to calculate percentage of marks", "How to calculate percentage of marks for multiple subjects"],
    },
    "percentage-difference-calculator": {
        "hub": "math",
        "app": "UtilitiesApplication",
        "questions": [
            "What is the percentage difference between 80 and 100?",
            "Is percentage difference the same as percentage change?",
            "Does the order of the two values matter?",
            "What happens when one value is zero?",
            "What happens when both values are zero?",
            "Can I compare values with different units?",
        ],
        "related": ["percentage-calculator", "standard-calculator", "fraction-calculator"],
        "headings": ["How does this calculation work?", "What does percentage difference measure?", "What is the percentage difference formula?", "How is percentage difference different from percentage change?"],
    },
    "ratio-calculator": {
        "hub": "math",
        "app": "UtilitiesApplication",
        "questions": [
            "What is a ratio?",
            "How do I simplify a ratio?",
            "Can a ratio have three terms?",
            "How do I solve A:B = C:D?",
            "Can I enter decimal values?",
            "Can a ratio contain zero?",
            "Does scaling change a ratio?",
            "How do I split a total in a ratio?",
        ],
        "related": ["percentage-calculator", "percentage-difference-calculator", "fraction-calculator"],
        "headings": ["How does this calculation work?", "What does a ratio compare?", "How do you simplify a ratio with the GCD?", "Simplify a three-term ratio", "Ratios with decimal inputs", "How do you solve a proportion with one missing value?", "Scale an equivalent ratio", "Input limits and units"],
    },
    "fraction-calculator": {
        "hub": "math",
        "app": "UtilitiesApplication",
        "questions": [
            "What is 1/2 + 1/3?",
            "How do I divide two fractions?",
            "Can a fraction have a zero denominator?",
            "Can I enter decimal numerators or denominators?",
            "How do I convert an improper fraction to a mixed number?",
        ],
        "related": ["percentage-calculator", "standard-calculator", "unit-converter"],
        "headings": ["How does this calculation work?", "How do you add and subtract fractions?", "How do you multiply and divide fractions?", "What happens with improper fractions or zero denominators?"],
    },
    "compound-interest-calculator": {
        "hub": "money",
        "app": "FinanceApplication",
        "questions": [
            "How much is 1,000 at 10% compounded semiannually for one year?",
            "What is the difference between simple and compound interest?",
            "What number should I enter for monthly compounding?",
            "Does this include fees, tax or additional deposits?",
        ],
        "related": ["emi-calculator", "profit-loss-calculator", "discount-calculator"],
        "headings": ["How does this calculation work?", "What does compound interest mean?", "Worked example: semiannual compounding", "How does compound interest differ from simple interest?"],
    },
    "date-calculator": {
        "hub": "time",
        "app": "UtilitiesApplication",
        "questions": [
            "How many days are there from 28 February 2024 to 1 March 2024?",
            "How many days are there from 28 February 2025 to 1 March 2025?",
            "Does the result include both the start date and end date?",
            "Does this calculate business days?",
        ],
        "related": ["age-calculator", "years-to-days-calculator", "query-calculator"],
        "headings": ["How does this calculation work?", "How are elapsed days counted?", "How does a leap year change the day count?", "Verify the result manually"],
    },
}

def schemas_in(html):
    result = []
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        data = json.loads(raw)
        if isinstance(data, list):
            result.extend(data)
        elif isinstance(data, dict) and "@graph" in data:
            result.extend(data["@graph"])
        else:
            result.append(data)
    return result

def main():
    for slug, spec in PAGES.items():
        path = ROOT / slug / "index.html"
        assert path.is_file(), f"Missing generated page: /{slug}/"
        html = path.read_text(encoding="utf-8")
        assert '<nav aria-label="Breadcrumb"' in html, f"Missing visible breadcrumb: /{slug}/"
        assert f'href="/{spec["hub"]}/"' in html, f"Missing category hub path: /{slug}/"
        assert '<h2 class="text-xl font-semibold">Common questions</h2>' in html, f"Missing FAQ heading: /{slug}/"
        for heading in spec["headings"]:
            assert f">{heading}</h2>" in html, f"Missing section heading {heading!r}: /{slug}/"
        for question in spec["questions"]:
            assert f"<summary" in html and question in html, f"Missing visible FAQ: {question!r}"
        nodes = schemas_in(html)
        assert not any(node.get("@type") == "WebApplication" for node in nodes), f"Ineligible WebApplication rich-result markup must be omitted: /{slug}/"
        crumbs = [node for node in nodes if node.get("@type") == "BreadcrumbList"]
        assert len(crumbs) == 1, f"Expected one BreadcrumbList: /{slug}/"
        items = crumbs[0].get("itemListElement", [])
        assert len(items) == 3, f"Breadcrumb depth mismatch: /{slug}/"
        assert items[0].get("item") == SITE + "/", f"Home breadcrumb mismatch: /{slug}/"
        assert items[1].get("item") == SITE + f'/{spec["hub"]}/', f"Hub breadcrumb mismatch: /{slug}/"
        assert items[2].get("item") == SITE + f'/{slug}/', f"Page breadcrumb mismatch: /{slug}/"
        faq = [node for node in nodes if node.get("@type") == "FAQPage"]
        assert len(faq) == 1, f"Expected one FAQPage schema: /{slug}/"
        faq_questions = [item.get("name") for item in faq[0].get("mainEntity", [])]
        assert faq_questions == spec["questions"], f"FAQ schema differs from visible questions: /{slug}/"
        related = html[html.find('aria-label="Related calculators"'):] if 'aria-label="Related calculators"' in html else ""
        for target in spec["related"]:
            assert f'href="/{target}/"' in related, f"Missing related link /{target}/ from /{slug}/"
        print(f"PASS: /{slug}/ structure, breadcrumbs, schema, FAQs and related links")
    print("PASS: all six extra calculator pages have complete semantic navigation and helpful FAQs")

if __name__ == "__main__":
    main()
