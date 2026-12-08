"""Scoped, source-owned additions for existing extra calculator pages."""
import html
import os


SECTIONS = {
    "compound-interest-calculator": [
        (
            "Compound interest formula and worked example",
            [
                "For a nominal annual rate compounded n times per year, the future-value formula is A = P × (1 + r/n)^(n×t). P is the starting principal, r is the annual rate as a decimal, n is the number of compounding periods per year, t is time in years, and A is the balance after compounding.",
                "Worked example: PKR 10,000 at 6% nominal annual interest compounded monthly for one year gives 10,000 × (1 + 0.06/12)^12 = approximately PKR 10,616.78. Estimated interest is PKR 616.78 before fees or taxes. This assumes one starting amount, a fixed rate and no deposits or withdrawals.",
                "Compounding frequency matters because interest added in one period can earn interest in later periods. Check whether a quoted rate is nominal annual interest or an effective annual yield (APY). Do not enter an APY as a nominal rate unless the product documentation confirms the rates are equivalent.",
            ],
        )
    ],
    "date-calculator": [
        (
            "Date difference: elapsed days and inclusive counting",
            [
                "Elapsed days measure the time from the start date up to, but not including, the end date. Inclusive counting includes both endpoint dates. For example, 1 March to 2 March is 1 elapsed day or 2 inclusive calendar dates.",
                "Use elapsed counting for a duration between dates. For contracts, leave balances, court filings or official deadlines, check the applicable counting rule because some rules define endpoint, weekend, public-holiday and time-zone handling separately.",
            ],
        )
    ],
}

ROMAN_URDU_FAQS = {
    "zakat-calculator": [
        ("Pakistan mein 2026 bank Zakat deduction ka Nisab kitna tha?", "Zakat Year 1446–1447 AH (2026) ke liye specified savings, PLS aur milte-julte bank accounts par source deduction ka threshold Rs 503,529 tha. Yeh personal religious Nisab ka universal rule nahi hai. Official notification State Bank of Pakistan ke circular mein mojood hai: https://www.sbp.org.pk/circulars/bprd-circular-letter-no-03-of-2026"),
        ("Zakat ka hisab kaise nikalen?", "Apne selected fiqhi method ke mutabiq eligible assets jama karein, sirf woh liabilities minus karein jo us method mein allowed hon, phir net amount ko selected Nisab se compare karein. Hawl aur doosri sharaait poori hon to is calculator ka Hanafi estimate 2.5% use karta hai. Personal ruling ke liye apne qualified scholar se tasdeeq karein."),
        ("Silver Nisab ya gold Nisab kaise choose karen?", "Yeh choice aapke school of thought aur jis qualified scholar ki guidance aap follow karte hain us par depend karti hai. Sirf kam amount nikalne ke liye method select na karein. Calculator mein method aur metal price ki assumptions check karein.")
    ],
    "bmi-calculator": [
        ("BMI kaise nikalte hain?", "Metric formula BMI = weight in kg ÷ height in metres squared hai. Misal ke taur par 70 kg aur 1.75 m height par 70 ÷ (1.75 × 1.75) = 22.86 hota hai. Feet aur inches use kar rahe hon to imperial formula 703 × weight in pounds ÷ height in inches squared hai."),
        ("BMI ka normal range kya hai?", "WHO ki adult classification mein 18.5 se 24.9 normal-weight range hai. BMI sirf screening measure hai, diagnosis nahi, aur body fat ko directly measure nahi karta. Personal health decision ke liye clinician se mashwara karein."),
        ("Kya BMI har shakhs ke liye accurate hota hai?", "Nahi. Muscle mass, age aur doosre health factors ki wajah se BMI kisi individual ki body composition ya health ko mukammal tor par explain nahi karta. Is result ko akela diagnosis ya treatment decision na banayein.")
    ]
}

DATE_FAQ = (
    "What is the difference between elapsed and inclusive days?",
    "Elapsed days exclude the start date and count the duration up to the end date. Inclusive counting includes both the start and end dates. For example, 1 March to 2 March is 1 elapsed day or 2 inclusive calendar dates.",
)



QUICK_ANSWERS = {
    "percentage-calculator": (
        "What is 25% of 200? The answer is 50 because 200 × 25 ÷ 100 = 50. "
        "For marks, divide marks obtained by total possible marks and multiply by 100. "
        "Percentage change uses the starting value as its base, so it is not the same as percentage difference."
    ),
    "percentage-difference-calculator": (
        "The percentage difference between 40 and 60 is 40%: the absolute gap is 20, "
        "the average is 50, and 20 ÷ 50 × 100 = 40%. Use percentage change instead "
        "when one value is specifically the starting value."
    ),
    "ratio-calculator": (
        "The ratio 10:15 simplifies to 2:3 by dividing both terms by 5. "
        "To split a total of 150 in a 2:3 ratio, add the parts (2 + 3 = 5), "
        "then allocate 150 × 2 ÷ 5 = 60 and 150 × 3 ÷ 5 = 90. "
        "This page explains the allocation method; its calculator does not have a dedicated total-split mode."
    ),
    "fraction-calculator": (
        "One half plus one third equals five sixths: use the common denominator 6, "
        "so 1/2 + 1/3 = 3/6 + 2/6 = 5/6. A fraction denominator cannot be zero. "
        "The calculator returns a simplified fraction, not a mixed-number display."
    ),
    "compound-interest-calculator": (
        "With 1,000 at a 10% nominal annual rate compounded twice in one year, "
        "the result is 1,000 × (1 + 0.10/2)^2 = 1,102.50 before fees and taxes. "
        "Enter a nominal annual rate and the compounding frequency, not an APY as though it were nominal."
    ),
    "date-calculator": (
        "From 28 February 2024 to 1 March 2024 there are 2 elapsed days because 2024 is a leap year. "
        "The same interval in 2025 is 1 elapsed day. Inclusive counting includes both endpoints. "
        "This calculator does not exclude weekends or public holidays."
    ),
}


def inject_keyword_gap_content(output_root):
    """Append evidence-led sections to existing pages after their normal generator runs."""
    for slug, sections in SECTIONS.items():
        page_path = os.path.join(output_root, slug, "index.html")
        if not os.path.isfile(page_path):
            raise SystemExit("Keyword-gap target page was not generated: " + page_path)
        with open(page_path, encoding="utf-8") as source:
            page = source.read()
        if page.count("</main>") != 1:
            raise SystemExit("Expected exactly one main closing tag on " + page_path)
        markup = []
        for heading, paragraphs in sections:
            markup.append('<section class="mt-6"><h2 class="text-xl font-semibold text-stone-900 dark:text-stone-100">' + html.escape(heading) + "</h2>")
            for paragraph in paragraphs:
                markup.append('<p class="mt-3 leading-7 text-stone-800 dark:text-stone-200">' + html.escape(paragraph) + "</p>")
            markup.append("</section>")
        # Add a concise answer-first summary with a checked example and explicit limits.
        if slug in QUICK_ANSWERS:
            if 'id="geo-quick-answer"' in page:
                raise SystemExit("GEO quick-answer block already exists in generated page: " + slug)
            markup.append(
                '<section id="geo-quick-answer" class="mt-8 rounded-lg border border-stone-300 dark:border-stone-700 p-4">'
                '<h2 class="text-xl font-semibold text-stone-900 dark:text-stone-100">Quick answer</h2>'
                '<p class="mt-3 leading-7 text-stone-800 dark:text-stone-200">'
                + html.escape(QUICK_ANSWERS[slug]) + "</p></section>"
            )
        if slug == "date-calculator":
            question, answer = DATE_FAQ
            markup.append('<h3 class="mt-4 font-semibold text-stone-900 dark:text-stone-100">' + html.escape(question) + "</h3>")
            markup.append('<p class="mt-2 leading-7 text-stone-800 dark:text-stone-200">' + html.escape(answer) + "</p>")
        page = page.replace("</main>", "".join(markup) + "</main>", 1)
        with open(page_path, "w", encoding="utf-8") as target:
            target.write(page)

    for slug, questions in ROMAN_URDU_FAQS.items():
        page_path = os.path.join(output_root, "ur", slug, "index.html")
        if not os.path.isfile(page_path):
            raise SystemExit("Roman Urdu FAQ target page was not generated: " + page_path)
        with open(page_path, encoding="utf-8") as source:
            page = source.read()
        if page.count("</main>") != 1:
            raise SystemExit("Expected exactly one main closing tag on " + page_path)
        markup = ['<section class="mt-8"><h2 class="text-xl font-semibold text-stone-900 dark:text-stone-100">Roman Urdu mein aam sawalat</h2>']
        for question, answer in questions:
            markup.append('<h3 class="mt-4 font-semibold text-stone-900 dark:text-stone-100">' + html.escape(question) + "</h3>")
            markup.append('<p class="mt-2 leading-7 text-stone-800 dark:text-stone-200">' + html.escape(answer) + "</p>")
        markup.append("</section>")
        page = page.replace("</main>", "".join(markup) + "</main>", 1)
        with open(page_path, "w", encoding="utf-8") as target:
            target.write(page)
