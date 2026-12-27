"""Scoped, source-owned additions for existing extra calculator pages."""
import html
import os


SECTIONS = {
    "zakat-calculator": [
        (
            "How to calculate Zakat on cash, gold and savings in PKR",
            [
                "Add cash at home, bank balance, savings, gold, silver and other eligible assets that have stayed with you for one lunar year. Subtract only the debts and immediate liabilities that your selected method allows. If the net amount reaches the Nisab threshold, Zakat is 2.5 percent of the net amount. Example: net eligible wealth of PKR 800,000 gives Zakat of PKR 20,000 because 800,000 multiplied by 0.025 equals 20,000.",
                "Check the Nisab basis before calculating. This page lets you enter current gold and silver prices yourself so the threshold matches the price you trust. Do not use a bank deduction threshold as a personal Nisab rule. For a personal ruling, confirm the method with a qualified scholar.",
            ],
        ),
        (
            "Zakat on gold silver cash and business assets",
            [
                "Cash and bank savings are counted together with gold and silver value when the total reaches Nisab. Business stock held for trade is valued at its sale value on the Zakat date. Loans you have given to others count only when recovery is expected under the rules of your method. Write down each asset separately so you can check the total before applying 2.5 percent.",
            ],
        ),
    ],
    "age-calculator": [
        (
            "How old am I today in years months and days",
            [
                "Age today is the time from your date of birth to today. This calculator shows years, months and days together with total days lived. Example: a person born on 15 August 2000 is 26 years old on 27 December 2026, with extra months and days counted from the last birthday. The exact extra months and days depend on calendar month lengths and leap years.",
                "For forms that ask for age in years only, use the completed years value. For school, job or exam forms, check whether the form wants completed years on a specific date. Enter that required date as the age-at date instead of using today.",
            ],
        ),
    ],
    "bmi-calculator": [
        (
            "BMI categories for adults at a glance",
            [
                "For adults, WHO categories are underweight below 18.5, normal weight from 18.5 to 24.9, overweight from 25.0 to 29.9, and obesity from 30.0 and above. South Asian adults can face higher health risk at lower BMI values, so clinicians often use lower action points when advising South Asian patients. This page shows the standard adult categories and explains the South Asian context separately.",
                "BMI is a screening measure based only on height and weight. It does not measure body fat directly and it does not assess children. Muscle mass, age, waist size and medical history change what the same BMI number means for a person.",
            ],
        ),
    ],
    "percentage-calculator": [
        (
            "Convert a percentage to a decimal or fraction",
            [
                "To convert a percentage to a decimal, divide the percentage number by 100. For example, 18% ÷ 100 = 0.18. To convert a decimal to a percentage, multiply by 100: 0.375 × 100 = 37.5%. The percent sign means “per hundred”, so 18% and 0.18 represent the same value.",
                "For percent to fraction conversion, place the percentage number over 100 and reduce it to lowest terms. For example, 18% = 18/100 = 9/50. For a decimal percentage, first remove the decimal with an equivalent fraction: 37.5% = 37.5/100 = 375/1,000 = 3/8. Reduce the numerator and denominator by their greatest common divisor. A percentage such as 0.18% is 0.0018 as a decimal, not 0.18, so keep the percent sign in mind when converting.",
                "These conversions preserve the same quantity in different forms: 18% = 0.18 = 9/50, and 37.5% = 0.375 = 3/8. Use the fraction form when exact numerator-and-denominator arithmetic is useful, and use the decimal form for multiplication. This section explains number conversion; it does not change the calculator’s marks, percentage-share or percentage-change modes."
            ],
        ),
        (
            "Increase or decrease a number by a fixed percentage",
            [
                "To increase a starting value by p%, multiply it by 1 + p/100. To decrease it by p%, multiply it by 1 - p/100. For example, increasing 500 by 10% gives 500 × 1.10 = 550; decreasing 500 by 10% gives 500 × 0.90 = 450. The change amount is 50 in either direction, but the final values differ.",
                "Do not confuse a fixed percentage increase or decrease with percentage change between two known values. If a value moves from 500 to 550, percentage change is (550 - 500) ÷ 500 × 100 = 10%. The percentage calculator's change mode uses the original starting value as the base; the equations above show how to apply a fixed percentage to a known starting amount."
            ],
        ),
        (
            "A mental-math shortcut for percentages",
            [
                "For any numbers x and y, x% of y = y% of x because both calculations equal x × y ÷ 100. For example, 8% of 50 = 50% of 8 = 4. This can make a quick calculation easier when one of the numbers produces a simpler multiplication.",
                "Use the shortcut only when you are finding a percentage of an amount. It does not change the base used for a discount, markup, margin or percentage change. Identify the original amount before choosing a formula."
            ],
        ),
    ],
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
