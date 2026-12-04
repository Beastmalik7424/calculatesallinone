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
            faq_anchor = '<h2 class="text-xl font-semibold">Common questions</h2><div class="mt-3">'
            if page.count(faq_anchor) != 1:
                raise SystemExit("Expected one existing Common questions block on " + page_path)
            faq_markup = '<details class="border-b border-stone-300 dark:border-stone-700 py-4"><summary class="cursor-pointer font-medium text-stone-900 dark:text-stone-100 min-h-[44px] flex items-center">' + html.escape(question) + '</summary><p class="mt-2 text-base text-stone-800 dark:text-stone-200">' + html.escape(answer) + "</p></details>"
            page = page.replace(faq_anchor, faq_anchor + faq_markup, 1)
        page = page.replace("</main>", "".join(markup) + "</main>", 1)
        with open(page_path, "w", encoding="utf-8") as target:
            target.write(page)
