"""Editorial content for CalculatesAll. Edit text here, then run npm run build."""

REVIEW_STATUS = {
    "bmi-calculator": "Formula is weight divided by height squared. Categories follow the adult ranges shown on this page. This tool is not a clinical assessment.",
    "profit-loss-calculator": "Formulas follow the method stated on this page.",
    "discount-calculator": "Formulas follow the method stated on this page.",
    "age-calculator": "Calendar method counts whole years, months and days between the two dates entered.",
    "unit-converter": "Conversions use the factors shown in the worked examples on this page.",
    "standard-calculator": "Expressions follow standard operator precedence, as shown in the examples on this page.",
}

GUIDE_EXTRA = {
    "zakat-calculator": [],
    "bmi-calculator": [],
    "profit-loss-calculator": [],
    "discount-calculator": [
        ("Worked example: discount and sales tax", [
            "Suppose an item has a listed price of 2,000, a 15% discount and a 10% sales tax calculated on the discounted price. The discount is 300, the discounted price is 1,700, and the tax is 170. The final amount is 1,870.",
            "If a store calculates tax before applying a discount, the receipt can differ. This example assumes tax is charged on the discounted price. The calculator reports the discount result only and is not a tax-inclusive checkout quote.",
        ]),
        ("Why the order of percentage changes matters", [
            "A 25% discount followed by a 10% price increase leaves a 100-unit starting price at 82.50: first 100 becomes 75, then 75 increases by 7.50. It is not the same as subtracting 15% from the starting price.",
            "For sequential adjustments, apply each percentage to the amount immediately before that step. Keep intermediate values unrounded when calculating a final payable amount, then follow the applicable currency and merchant rounding rules.",
        ]),
        ("Calculate a second discount from the reduced price", [
            "On PKR 4,500, a 20% discount first reduces the price to PKR 3,600. A further 10% applies to PKR 3,600, so it saves PKR 360 and leaves PKR 3,240. The total saving is PKR 1,260, or 28% of the original price, not 30%.",
            "The second percentage uses the reduced amount as its base. Calculate each step in order instead of adding the two percentages together.",
        ]),
        ("Find the original price from a discounted price", [
            "When the final price and discount rate are known, original price = final price ÷ (1 − discount rate). The discount rate must be written as a decimal, and the discount must be below 100%.",
            "Example: a final price of PKR 3,600 after a 20% discount represents 80% of the original price. Therefore 3,600 ÷ 0.80 = PKR 4,500. This reverse calculation does not verify whether a seller's advertised original price was genuine.",
        ]),
    ],
    "age-calculator": [
        ("Worked example: age across a leap day", [
            "A person born on 28 February 2000 is 24 full calendar years old on 28 February 2024. The period from 28 February 2024 to 1 March 2024 spans two elapsed days because 2024 includes 29 February. Calendar age and total elapsed days answer different questions.",
            "When you need an exact day count for a deadline, enter both dates rather than estimating years times 365. The number of leap days depends on the specific years in the interval, and the result can differ by several days over a lifetime.",
        ]),
        ("What a calendar-age result does not tell you", [
            "An age expressed in years, months and days is based on calendar dates, not the time of birth. Two people born on the same date but at different hours will receive the same calendar-age result.",
            "For an official age requirement, verify which date and time zone the issuing authority uses. This calculator does not determine legal eligibility, and a document's rules may differ from an ordinary calendar calculation.",
        ]),
        ("Leap years", [
            "A leap year has 366 days. The extra day falls on 29 February. Leap years occur in years divisible by 4, except years divisible by 100 that are not divisible by 400.",
            "The calculator follows the Gregorian calendar, so day counts include every leap day between the two dates.",
        ]),
        ("Birthdays on 29 February", [
            "For a 29 February birth, this calculator uses 28 February as the anniversary in non-leap years. This is a calculation convention, not a legal rule. Legal age and eligibility rules can differ by jurisdiction, so check the relevant authority for official decisions.",
        ]),
        ("Using the total days figure", [
            "The total days figure is useful for planning, for example counting days until a milestone. It counts whole days, not hours, so the result does not change during the day.",
        ]),
    ],
    "unit-converter": [
        ("Metric and imperial systems", [
            "Most of the world uses the metric system. The United States uses customary units, and the United Kingdom uses imperial units for many everyday measures. Converting between them is common for travel, cooking and building.",
        ]),
    ],
    "standard-calculator": [
        ("Parentheses", [
            "Use parentheses to change the order of operations. For example, (2 + 3) multiplied by 4 is 20, while 2 + 3 multiplied by 4 is 14.",
            "Nested parentheses are also supported. For example, ((1 + 2) multiplied by (3 + 4)) is 21.",
        ]),
        ("Multiplication, division and explicit grouping", [
            "Multiplication and division have the same priority, so the calculator evaluates them from left to right. For example, 18 ÷ 3 × 2 = 12: first 18 ÷ 3 = 6, then 6 × 2 = 12. Addition and subtraction at the same priority are also evaluated from left to right.",
            "For a calculator expression with parentheses, enter the multiplication sign explicitly. Use 2 × (3 + 4), not 2(3 + 4); neither Standard nor Scientific Mode infers multiplication when a number is placed directly beside an opening parenthesis. Parentheses also make different groupings clear: 6 ÷ 2 × (1 + 2) = 9, while 6 ÷ (2 × (1 + 2)) = 1.",
        ]),
        ("Worked percentage examples", [
            "To find 15% of 200, enter 200 × 15% = 30. To apply a 15% discount to 200, enter 200 − (200 × 15%) = 170. These examples show the percentage amount and the final arithmetic explicitly, so you can check each step.",
        ]),
        ("Choose Standard or Scientific Mode", [
            "Standard Mode covers addition, subtraction, multiplication, division and parentheses. Pressing √ evaluates the current expression and replaces it with its square root. Scientific Mode adds trigonometric, inverse and hyperbolic functions, powers, roots, logarithms, factorials, constants, memory and statistics. Switch modes with the mode button. Switching modes clears the current expression from the display, so finish or note a calculation before changing modes.",
        ]),
        ("Degrees and radians for trigonometry", [
            "Scientific Mode starts in DEG (degrees). In DEG mode, sin(30) = 0.5. Tap the DEG button to switch to RAD. In RAD mode, sin(π ÷ 6) = 0.5 because π/6 radians equals 30 degrees. The selected angle unit applies to sin, cos, tan and their inverse functions. Inverse trigonometric results are returned in the selected angle unit.",
        ]),
        ("Powers, roots, logarithms and constants", [
            "Use xʸ or ^ for exponentiation, x² and x³ for shortcuts, √ for a square root, ∛ for a cube root, and ⁿ√ for an nth root. For example, 2^10 = 1024, √144 = 12, ∛27 = 3, and the cube root of −8 is −2. The log function is base 10 and ln is the natural logarithm: log(1000) = 3 and ln(e) = 1. The π and e keys insert mathematical constants.",
        ]),
        ("Memory and the previous answer", [
            "M+ stores the evaluated expression in memory and replaces the previously stored value. It does not add to the old memory. MR inserts the stored value into the expression and MC clears memory. After calculating 2 + 3 = 5, use Ans followed by + 4 and = to calculate 9. Memory and Ans are held in page memory and reset when the page reloads.",
            "The history line shows recent completed expressions. It is temporary and is not saved after a page reload.",
        ]),
        ("Statistics and integer functions", [
            "mean(1, 2, 3) = 2 returns the average, while median(1, 3, 2) = 2 returns the middle value after sorting. stdev and var calculate sample standard deviation and variance and require at least two values. stdevp and varp calculate population standard deviation and variance. For values 2 and 4, stdevp(2, 4) = 1, while stdev(2, 4) is approximately 1.414213562373.",
            "Other supported functions include sum, min, max, gcd, lcm, mod, nCr and nPr. For example, nCr(5, 2) = 10, nPr(5, 2) = 20, gcd(12, 18) = 6, lcm(4, 6) = 12, and mod(7, 4) = 3. nCr and nPr require non-negative whole numbers, with the second input no greater than the first and the first no greater than 170. GCD and LCM require whole numbers with absolute values no greater than 1,000,000,000.",
        ]),
        ("Percentage behavior and common errors", [
            "Standard Mode converts the last entered number to a decimal percentage. For example, 200 × 15% = 30. To calculate a 15% discount from 200, enter 200 − (200 × 15%) = 170. Scientific Mode treats % as a postfix percentage operator, so 15% represents 0.15 there too. For percentage increases or decreases, write the full arithmetic expression rather than expecting the percent key to infer a discount.",
            "Division by zero displays Cannot divide by zero. In Scientific Mode, invalid inputs such as a negative square root, a logarithm of zero or a negative number, tangent at a singular angle, or inverse sine outside −1 to 1 display Math domain error. Standard Mode gives a separate message for a negative square root. The factorial function accepts non-negative whole numbers up to 170. Scientific Mode automatically closes unmatched opening parentheses when = is pressed, but explicit grouping is still recommended.",
        ]),
        ("Precision and result display", [
            "The calculator uses JavaScript Number floating-point arithmetic, not arbitrary-precision decimal arithmetic. To keep ordinary results readable, values with an absolute magnitude below 1,000,000,000,000 are rounded to 12 decimal places for display. This display rule does not make a result exact for financial ledgers or scientific measurements. Use a dedicated high-precision tool when exact decimal arithmetic is required.",
        ]),
        ("Keyboard shortcuts and calculation history", [
            "Use keyboard digits and the +, −, *, and / operators for basic entry. Press Enter or = to evaluate, Backspace to delete the last character, and Escape to clear the current expression. The history line displays recent completed calculations but does not persist after a page reload.",
        ]),
    ],
    "stopwatch": [
        ("Accuracy and limits", [
            "Background tabs may delay display updates because browsers can throttle timer callbacks. When a callback runs again, the stopwatch refreshes from accumulated elapsed-time readings rather than counting screen refreshes. The underlying monotonic clock may behave differently during device sleep across browsers and operating systems. Hundredths of a second are display resolution, not certified accuracy. Use this tool for everyday tasks, not official sport results, laboratory measurements or legal evidence.",
        ]),
    ],
}

GUIDE_EXTRA["unit-converter"].append(
    ("Check a conversion without trusting a rounded display", [
        "One international inch is exactly 2.54 centimetres. For example, 12 inches equals 30.48 centimetres (12 × 2.54). 10 pounds equals 4.5359237 kilograms using the exact factor 0.45359237 kilograms per pound. 25 degrees Celsius equals 77 degrees Fahrenheit using (25 × 9/5) + 32. Divide the displayed length and weight results by their factors to check the reverse conversion.",
        "Converting the rounded value 3.10686 miles back to kilometres gives approximately 5 km, not exactly 5 km. Keep the unrounded value for intermediate steps when a precise round trip matters.",
    ]),
)

# Distinctive, query-matched explanations benchmarked against calculator competitors.
# Keep one canonical page per intent and explain assumptions instead of duplicating pages.

GUIDE_EXTRA["profit-loss-calculator"].extend([
    ("Build cost of goods sold from stock records", [
        "Before entering Business P&L, calculate cost of goods sold (COGS) for the same accounting period: opening inventory + net purchases + direct inward costs − closing inventory, where net purchases exclude the inward freight or handling shown separately. Closing stock remains an asset, so it is not charged to this period's COGS. If your purchase total already includes inward freight or handling, do not add it again. Use a consistent inventory valuation method and avoid counting a purchase, freight charge or item twice.",
        "Worked shop example: opening saleable stock is PKR 100,000, net purchases excluding inward freight are PKR 70,000, direct inward freight and handling are PKR 10,000, and closing saleable stock is PKR 30,000. COGS is PKR 100,000 + PKR 70,000 + PKR 10,000 − PKR 30,000 = PKR 150,000. If net sales for the same period are PKR 220,000, gross profit is PKR 70,000. After PKR 40,000 of other operating expenses, operating profit is PKR 30,000 and operating margin is PKR 30,000 ÷ PKR 220,000 × 100 = 13.64%. Enter PKR 150,000 in the COGS field, not the full purchases figure.",
    ]),
    ("Profit is not the same as cash available", [
        "A business can report operating profit while some customers have not paid. If PKR 35,000 of the example's sales remain unpaid at month-end, that receivable may be part of reported sales but is not money in the bank. Supplier payment timing, stock purchases, loan principal, tax timing and owner withdrawals also change cash movement.",
        "This calculator estimates product profit or a simplified operating result from the values entered. It does not calculate cash flow, working capital, receivables, payables, depreciation or a complete statutory income statement. Reconcile the estimate with your accounting records before using it for tax, lending or formal reporting.",
    ]),
])


GUIDE_EXTRA["profit-loss-calculator"].append(
    ("Load the full per-item cost before trusting product margin", [
        "Product Profit mode accepts one unit-cost figure and one selling price. It does not separately model payment or marketplace fees, customer-acquisition cost, packaging, storage, seller-paid delivery or returns. If you want those costs included in the per-item result, allocate the relevant amount to each unit and include it in the unit-cost input. If you enter purchase cost alone, read the result as pre-fee product contribution, not take-home profit.",
        "Worked example: purchase cost is PKR 1,000 per item, allocated marketplace and payment fees are PKR 60, seller-paid delivery and packaging are PKR 90, and advertising cost per acquired sale is PKR 50. The loaded unit cost is PKR 1,200. At a selling price of PKR 1,500, estimated product profit is PKR 300 and margin is 20%. If you enter only the PKR 1,000 purchase cost, the calculator shows PKR 500 and 33.33% margin before those omitted costs. Do not include the same fee in both loaded unit cost and Business P&L expenses.",
    ])
)



# Original worked examples for query and stopwatch tools.
GUIDE_EXTRA["query-calculator"] = [
    ("Worked example", [
        "Question: 4 hours in minutes. One hour contains 60 minutes, so 4 x 60 = 240 minutes. To check the answer, divide 240 by 60 and confirm that the result is 4 hours.",
    ]),
]
GUIDE_EXTRA["stopwatch"].append(
    ("Worked examples", [
        "An elapsed interval of 83 seconds equals 1 minute and 23 seconds. Step 1: 1 x 60 = 60 seconds. Step 2: 60 + 23 = 83 seconds.",
        "An elapsed interval of 3,725 seconds equals 1 hour, 2 minutes and 5 seconds. Step 1: 1 x 3,600 = 3,600 seconds. Step 2: 3,725 - 3,600 = 125 seconds. Step 3: 2 x 60 = 120 seconds, leaving 125 - 120 = 5 seconds.",
    ])
)

HOME_EXTRA = {
    "en": {
        "heading": "What can you calculate with these free tools?",
        "paragraphs": [
            "CalculatesAll brings together free browser-based tools for everyday calculations. Use the Zakat calculator to compare silver or gold Nisab methods, enter a supported ISO currency code, list eligible assets and debts, and confirm the lunar-year condition. Pakistan's statutory bank deduction threshold is explained separately. Religious rulings can differ, so review the stated method and consult a trusted qualified scholar for your circumstances.",
            "Use the profit and loss calculator to compare selling price with cost, and the discount calculator to work out savings and a final price. For example, a 20% discount on a price of 1,000 leaves 800 before any applicable tax or fees. Your actual business profit may also depend on shipping, packaging, payment fees, tax and other costs not entered into a simple calculator.",
            "The adult BMI calculator uses weight divided by height squared, with unit handling for metric and imperial inputs. BMI is a screening measure, not a diagnosis, and it does not directly measure body fat. Read the limitations and the World Health Organization's adult BMI information before using the result to discuss health with a clinician: <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"https://www.who.int/data/gho/data/themes/topics/topic-details/GHO/body-mass-index\">WHO body mass index information</a>.",
            "The age calculator works with calendar dates, the unit converter applies defined conversion factors, and the stopwatch and tasbih counter support simple timing and counting tasks. For a reference example, one inch is defined as exactly 25.4 millimetres. See the <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"https://www.nist.gov/pml/owm/si-units-length\">National Institute of Standards and Technology's length-unit reference</a> for the inch definition.",
            "How are results checked? Each calculator page explains its formula, includes a worked example where it helps, and states important limitations.  For high-stakes financial, medical or religious decisions, confirm the result with a qualified professional.",
            "Calculations are designed to run in your browser without sending calculator entries to our server. The tasbih counter stores its count on your device. The site may load third-party advertising or other resources, which are described in the privacy policy. Avoid entering sensitive personal information into any online tool unless you understand how it handles data.",
            "The <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/calorie-calculator/\">adult calorie calculator</a> estimates adult maintenance energy using Mifflin–St Jeor, Revised Harris–Benedict or Katch–McArdle, followed by a stated activity factor. Katch–McArdle requires a body-fat estimate to derive fat-free mass. Results are estimates, not measured metabolic rates or diet prescriptions. The <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/emi-calculator/\">EMI calculator</a> estimates a fixed-rate monthly installment and shows a repayment schedule. The <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/compound-interest-calculator/\">compound interest calculator</a> models one starting balance at a fixed nominal annual rate and compounding frequency, excluding additional deposits, fees and taxes. The <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/percentage-calculator/\">percentage calculator</a> and <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/fraction-calculator/\">fraction calculator</a> explain the arithmetic steps, while the <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/date-calculator/\">date calculator</a> counts signed Gregorian calendar days and the <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/years-to-days-calculator/\">Years to Days calculator</a> distinguishes fixed-year conversions from exact calendar-date results. The Zakat calculator compares selectable silver or gold Nisab methods, accepts a browser-supported ISO currency code and separates Pakistan's year-specific bank deduction threshold from personal Zakat. It uses user-entered metal prices and does not claim live market data. Read the <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/zakat-calculator/\">Zakat method</a> and note that scholarly rulings can differ. The adult BMI tool uses the WHO adult categories: below 18.5, 18.5 to 24.9, 25.0 to 29.9, and 30 or above. See the <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight\" rel=\"noopener noreferrer\">WHO fact sheet</a> for context. Use the <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/ratio-calculator/\">Ratio Calculator</a> to simplify two- or three-term ratios, and the <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"/percentage-difference-calculator/\">Percentage Difference Calculator</a> to compare two values using their average as the base.",
        ],
        "faq": [
            ("Are the calculators free?", "Yes. The calculators and utility tools are free to use."),
            ("Do you store the numbers I enter?", "Calculator entries are processed in your browser and are not sent to our server. The tasbih counter keeps its count on your device. See the privacy policy for third-party resources and advertising."),
            ("Are the results accurate enough for important decisions?", "The tools use stated methods and examples, but results depend on correct inputs and each tool's limitations. Confirm financial, health or religious decisions with an appropriate qualified professional."),
        ],
    },
    "ur": {
        "heading": "CalculatesAll پر آپ کیا کر سکتے ہیں",
        "paragraphs": [
            "CalculatesAll میں وہ ٹولز اکٹھے ہیں جو لوگ ہر ہفتے استعمال کرتے ہیں۔ زکوٰۃ اور منافع کے حساب مالی فیصلوں میں مدد دیتے ہیں۔ BMI بالغوں کے لیے ایک اسکریننگ نمبر دیتا ہے۔ عمر، ڈسکاؤنٹ اور یونٹ کے ٹولز روزمرہ حساب کرتے ہیں۔ اسٹاپ واچ اور تسبیح کاؤنٹر وقت اور ذکر کے لیے ہیں۔",
            "ہر ٹول کا صفحہ اس کا فارمولا، ایک مثال اور اس کی حدود بتاتا ہے۔ اس سے آپ نتیجہ خود جانچ سکتے ہیں اور جان سکتے ہیں کہ کب کسی ماہر سے رجوع کرنا ہے۔",
            "مالی حساب کے لیے زکوٰۃ کیلکولیٹر میں اپنی کرنسی کا ISO کوڈ، چاندی یا سونے کا نصاب، اثاثے، قابلِ کٹوتی قرض اور متعلقہ دھات کی فی گرام قیمت درج کریں۔ پاکستان کی بینک کٹوتی کی سرکاری حد ذاتی شرعی نصاب سے الگ بیان کی گئی ہے۔ منافع اور نقصان کے ٹول میں قیمت خرید اور قیمت فروخت ایک ہی کرنسی میں لکھیں۔ ڈسکاؤنٹ کیلکولیٹر اصل قیمت اور رعایت کا فیصد استعمال کرتا ہے، مگر ٹیکس، شپنگ اور دکان کی اضافی فیس خود شامل نہیں کرتا۔",
            "صحت کے لیے BMI کیلکولیٹر بالغ افراد کے وزن اور قد سے ایک عمومی اسکریننگ نمبر نکالتا ہے، تشخیص نہیں کرتا۔ عمر کیلکولیٹر تاریخ پیدائش سے سال، مہینے اور دن گنتا ہے، جبکہ یونٹ کنورٹر وزن، لمبائی اور درجہ حرارت کی اکائیاں بدلتا ہے۔ نتیجہ استعمال کرنے سے پہلے درج کردہ اکائیوں اور مثال کو دوبارہ دیکھیں۔",
            "تسبیح کاؤنٹر کی گنتی اسی آلے کے براؤزر میں رہتی ہے اور ڈیٹا صاف کرنے سے مٹ سکتی ہے۔ اسٹاپ واچ روزمرہ کاموں کے وقت کے لیے ہے، سرکاری کھیلوں یا سائنسی پیمائش کے لیے تصدیق شدہ آلے کا متبادل نہیں۔ حساب براؤزر میں کیا جاتا ہے، تاہم اہم مالی، طبی یا دینی فیصلے کے لیے متعلقہ ماہر سے تصدیق ضروری ہے۔",
        ],
        "faq": [
            ("کیا یہ کیلکولیٹر مفت ہیں؟", "ہاں۔ CalculatesAll کے تمام ٹولز مفت ہیں۔"),
            ("کیا آپ کے درج کردہ اعداد محفوظ ہوتے ہیں؟", "نہیں۔ حساب آپ کے براؤزر میں ہوتا ہے۔ تسبیح کاؤنٹر گنتی صرف آپ کے آلے پر رکھتا ہے۔"),
        ],
    },
}

TRUST_EXTRA = {
    "/about": [
        "CalculatesAll exists to give clear, checkable calculations in one place. Each tool explains its formula and its limits, so you can see how a number was produced.",
        "We do not sell your data and we do not run accounts. If the site shows advertising, the advertising partner follows its own policies, which are described on the privacy page.",
    ],
    "/contact": [
        "Use this address for corrections, feedback, accessibility problems and Urdu translation fixes. Please include the tool name, the inputs you used and the result you expected.",
        "We read every message. Confirmed formula or content errors are corrected on the affected tool page.",
    ],
    "/methodology": [
        "Zakat compares eligible net wealth with the selected silver or gold Nisab, uses the metal price and ISO currency entered by the user, and applies 2.5 percent only when the selected threshold and lunar-year conditions are confirmed. Pakistan's statutory bank deduction threshold is a separate year-specific rule.",
        "BMI uses weight divided by height squared in metric units, and the equivalent 703 factor in imperial units. Categories follow the World Health Organization adult ranges.",
        "Profit and discount calculations use percentages with a clear base. Age is calculated from calendar dates on the Gregorian calendar. Unit conversions use fixed factors from published definitions.",
        "For a money calculation, the most important first check is the base used for the percentage. Profit percentage is calculated on cost price, while a discount is calculated on the original price. A business margin uses selling price as its base, so it should not be confused with markup. If shipping, taxes, platform charges or refunds affect the real result, include them separately rather than assuming a simple calculator knows those costs.",
        "For unit conversions, weight and length use defined conversion factors, while temperature requires offset formulas. Celsius and Fahrenheit do not share the same zero point. Results may be rounded for readability, so retain extra digits for intermediate calculations when precision matters. Age uses calendar dates because months have different lengths and leap years affect total days.",
        "A calculation page should make its assumptions visible, provide a checkable example and state what it does not model. These pages are designed for transparent everyday arithmetic. They are not a substitute for an accountant, clinician, qualified religious scholar or certified measurement instrument when a decision requires professional judgement."
    ],
    "/editorial-policy": [
        "Where a page has been checked against a stated method or official source, the page names that source. We do not claim review by a doctor, scholar or other expert unless that review has actually taken place.",
        "Worked examples are calculated before they are published and are recalculated when a tool changes.",
        "Content quality checks focus on accuracy, usefulness, and clear limits rather than repeating search phrases. Calculator pages should answer the main user question near the top, define the inputs, explain the formula, show a worked example where it helps, and answer common follow-up questions. Category pages should help visitors choose the right tool rather than repeat the same paragraph for every calculator.",
        "Before a change is published, each calculator is tested with representative inputs, including boundary values and invalid entries, so that errors are shown clearly instead of producing a misleading number.",
        "We prefer official or primary references for definitions and factual claims. Health content is general information and should not be presented as a diagnosis. Zakat guidance states the method used and acknowledges that religious rulings can differ. Conversion factors should match recognised definitions, and example arithmetic should be reproducible from the numbers shown.",
        "A correction should include the page URL, input values, the displayed result and the expected result or source. Confirmed errors are corrected and the calculator is re-tested before the update is published. We avoid inventing review dates, expert endorsements, user testimonials or performance claims that cannot be verified."
    ],
    "/privacy": [
        "You can ask us about the personal information we hold about you by contacting the address on the contact page. Because the calculators run in your browser, we normally hold no personal information about you.",
    ],
}




GUIDE_EXTRA["query-calculator"].extend([
    ("Method", [
        "The parser first identifies the requested quantity and direction, then matches recognized number words, unit names and operation patterns. It returns a result only when the question matches a supported pattern; it does not invent a missing step or fetch outside information.",
    ]),
    ("Limits", [
        "Use one clear question with an identifiable number, starting unit and requested result. Ambiguous wording, mixed quantities, unsupported terms or missing dates may not match a supported pattern. The parser does not infer an unstated date, currency rate or current external fact.",
    ]),
])


# Phase 1 priority-page additions: query-specific examples and practical limits.

GUIDE_EXTRA["profit-loss-calculator"].append(
    ("Pakistan shop example: include direct selling costs", [
        "Suppose a shop buys an item for PKR 800 and pays PKR 50 freight plus PKR 30 packaging before sale. If those direct costs are included, the product cost is PKR 880. Selling it for PKR 1,100 gives PKR 220 profit. Markup on cost is 220 / 880 x 100 = 25%, while gross margin on selling price is 220 / 1,100 x 100 = 20%.",
        "If the PKR 50 freight and PKR 30 packaging are not included in the product cost, the displayed product profit will be overstated by PKR 80. Enter the full cost relevant to the calculation, and keep tax, refunds, platform charges and other operating expenses separate unless the selected mode and inputs include them.",
    ])
)

# Focused educational depth for the Zakat, BMI and profit/loss tools.
# Zakat guidance is maintained in build.py's bilingual Zakat page entry.
GUIDE_EXTRA["profit-loss-calculator"].extend([
    ("When product profit differs from operating profit", [
        "Suppose a business records PKR 100,000 in revenue, PKR 60,000 in cost of goods sold and PKR 15,000 in entered operating expenses. Gross profit is PKR 40,000. Net operating profit is PKR 25,000, and operating margin is PKR 25,000 ÷ PKR 100,000 × 100 = 25%. This business-level result is not the same as the markup or gross margin on one product.",
        "Product mode compares one item's cost price with its selling price. Business mode uses total revenue, cost of goods sold and the other operating expenses entered. Costs not entered, including interest, tax, refunds or other charges, are not inferred. Use the mode that matches the question and reconcile the estimate with invoices and business records.",
    ]),
])


# Consolidated Years-to-Days guide; calculator methods and input behavior remain unchanged.
GUIDE_EXTRA["years-to-days-calculator"] = [
    ("How to use this calculator", [
        "Select Years to days when you have a year duration, or Days to years when you have a day count. Choose the year-length convention that matches your question: fixed 365 days, Julian 365.25 days or Gregorian average 365.2425 days.",
        "Enter a non-negative value and submit the form. Fixed methods accept decimal values. For an exact anniversary count, choose Exact calendar years, enter a valid Gregorian start date and a whole number of years. Exact mode is available only for Years to days.",
        "Read fixed-method results as duration estimates. Use exact calendar mode when the actual start date matters, especially for intervals that include 29 February. Use the Date Difference Calculator when both the start and end dates are already known."
    ]),
    ("Choose a conversion method", [
        "Convert years to days by multiplying by the selected year length, or days to years by dividing by it. Forward results also show weeks, hours, minutes and seconds; reverse results include decimal years and an estimated years, months and days breakdown.",
        "The 365-day option is a simple convention. A Julian year is exactly 365.25 days. The Gregorian average is 365.2425 days across its 400-year cycle, which contains 97 leap days. These fixed lengths estimate durations; exact calendar mode uses an actual Gregorian start date.",
    ]),
    ("Gregorian leap-year rule", [
        "In the Gregorian calendar, a common year has 365 days and a leap year has 366 days because 29 February is added. A year divisible by 4 is normally a leap year, except century years must also be divisible by 400. Therefore 1900 was not a leap year, while 2000 was. Each 400-year Gregorian cycle contains 97 leap days, so the mean year is exactly 365.2425 days. This is an average, not the length of every calendar year."
    ]),
    ("Formulas and precision", [
        "Days = Years × Selected days per year. Decimal years = Days ÷ Selected days per year. Weeks = days ÷ 7; hours = days × 24; minutes = days × 1,440; seconds = days × 86,400.",
        "Results display up to eight decimal places. Fixed conversions are durations, not clock-time, time-zone or daylight-saving calculations.",
    ]),
    ("Fixed-year conversion: 80 years", [
        "For 80 years, the 365-day method gives 29,200 days, the 365.25-day Julian method gives 29,220 days, and the 365.2425-day Gregorian average gives 29,219.4 days. For 10 years, the same methods give 3,650 days, 3,652.5 days and 3,652.425 days, so 10 years = 3,652.425 days using the Gregorian average. For 19 years, the Gregorian average gives 19 years = 6,939.6075 days. For exact calendar dates, this calculator counts whole calendar days between anniversaries.",
    ]),
    ("Common year counts and a calendar check", [
        "Using the Gregorian average of 365.2425 days per year, 1 year = 365.2425 days, 5 years = 1,826.2125 days, 10 years = 3,652.425 days, 20 years = 7,304.85 days, 25 years = 9,131.0625 days, 50 years = 18,262.125 days and 100 years = 36,524.25 days. Multiply the number of years by 365.2425 to check any other value.",
        "A calendar count can differ from these averages. From 1 January 2016 to 1 January 2026 there are 3,653 days, because the leap days of 2016, 2020 and 2024 all fall inside the interval, which is 3 more than 10 × 365. Use exact calendar mode when the start date and any 29 February matter, and use the fixed average when you need an estimate for a long period."
    ]),
    ("How many days are in 20 years?", [
        "20 years is 7,304.85 days using the Gregorian average (20 × 365.2425). The fixed 365-day convention gives 7,300 days, while the 365.25-day Julian average gives 7,305 days. These are duration estimates; an exact 20-year calendar interval depends on its start date and the leap days it crosses."
    ]),
    ("Exact calendar years from a start date", [
        "An average cannot give exact days between anniversaries. Select Years to days, choose Exact calendar years, then enter a Gregorian start date and whole years.",
        "It counts up to, but excludes, the ending anniversary. Results include days, whole weeks plus leftover days, hours, minutes, seconds, the exclusive end date and leap days included.",
        "1 January 2024 to 1 January 2028 is 1,461 days, including 29 February 2024. A 29 February start uses 1 March when the ending year is not a leap year: 29 February 2024 plus one year ends exclusively on 1 March 2025, after 366 days. Exact mode accepts whole years only.",
    ]),
    ("Age, contract and project examples", [
        "Age example: 1 January 2020 to 1 January 2030 spans 3,653 elapsed calendar days. Multiplying ten years by 365.2425 gives 3,652.425 days, which is an average and not an exact birthday count. Use actual birth and comparison dates for age.",
        "Contract example: read the agreement's definition of a year. If it explicitly defines a year as 365 days, use that fixed convention. If it refers to a calendar year or anniversary, count from the effective date and follow the contract's date and end-of-month clauses. A calculator estimate does not determine a legal deadline.",
        "Project timeline example: a five-year duration is 1,825 days under a fixed 365-day convention, or about 1,826.2125 days using the Gregorian average. For a committed start and end date, use exact calendar mode. These are calendar-day totals and do not subtract weekends, public holidays or business shutdowns."
    ]),
    ("Days to years: estimated breakdown", [
        "In Days to years, the selected fixed year length converts the input to decimal years and an estimated years/months/days breakdown. Average month length is the selected year length divided by 12.",
        "Search example: How many years and months are in 1,188 days? Using 365.2425, the result is about 3.25263352 years, or 3 years, 3 average months and 0.96 days. The average month is 30.436875 days. This is not an exact age because months have 28, 29, 30 or 31 days.",
        "1,009 days is 2.76438356 years using a 365-day year, 2.76249144 years using the 365.25-day Julian average, or 2.76254817 years using the 365.2425-day Gregorian average. Using average Gregorian months, the same duration is about 2 years, 9 months and 4.58 days. This is an estimate, not an exact calendar age. Use actual start and end dates when calendar months matter.",
    ]),
    ("Input limits and related tools", [
        "Inputs range from 0 to 1,000,000. Fixed methods accept decimals. Exact mode requires whole years, a valid Gregorian date from 1 January 0001 to 31 December 9999, and an ending year no later than 9999. Invalid dates and unsupported values are rejected.",
        "For two dates, use the <a href='/date-calculator/'>Date Difference Calculator</a>. For age from a birth date, use the <a href='/age-calculator/'>Age Calculator</a>.",
    ]),
]


# Search Console-backed language additions. These sections answer real query wording
# without changing calculator controls, formulas, page URLs or first-screen layout.
GUIDE_EXTRA.setdefault("tasbih-counter", []).append(
    ("Tasbih calculator and free online Tasbeeh counter", [
        "People searching for a tasbih calculator, a tasbih counter online, calculator tasbih or a free online Tasbeeh counter want a simple way to count dhikr. This page does that in your browser. Tap the Count one button to add one count. You can also press Space or Enter when focus is not on a button, field or link.",
        "Choose a phrase from SubhanAllah, Alhamdulillah, Allahu Akbar, Astaghfirullah and La ilaha illallah, or select Custom phrase and type your own (up to 40 characters). Choose a target of 33, 99 or 100, or select Custom target and enter a whole number from 1 to 10,000. The progress line shows how many counts are left and confirms when the target is reached.",
        "Undo removes the last count and never goes below zero. Reset sets the current count to zero after you confirm. The Lifetime counted total is a running total of every count you have added on this device, and it is not reduced by undo or reset.",
        "The page stores the current count, the selected phrase, the target and the lifetime total in this browser's localStorage. Counts are not sent to our server. If the browser blocks saving, a note appears and your count and settings stay in memory only until you leave or reload this page.",
        "When the target is reached for the first time, a supported phone vibrates briefly. Only adding a count causes this, so undo and reset do not trigger it.",
        "It is a counting tool only. It does not listen to recitation, verify pronunciation or determine a religious ruling. It does not send reminders, does not play sounds and does not sync counts across devices.",
    ])
)

GUIDE_EXTRA["profit-loss-calculator"].append(
    ("Using an online profit and loss calculator", [
        "This online profit and loss calculator has two distinct modes. Business P&L estimates gross profit and net operating profit from revenue, cost of goods sold and entered expenses. Product profit compares a selling price with its cost price and shows profit or loss, markup and gross margin.",
        "A profit and loss calculator online is only as complete as the amounts entered. Include relevant direct costs, keep all amounts in one currency, and check whether taxes, refunds, platform charges or other expenses are outside the selected inputs.",
    ])
)

GUIDE_EXTRA["unit-converter"].append(
    ("Can centimeters be converted to pounds or kilograms?", [
        "No direct conversion exists between centimeters and pounds or kilograms. Centimeters measure length, while pounds and kilograms measure mass. A question such as 'how many centimeters are in a pound', or a request for cm to kg or cm to lb, mixes different physical quantities, so there is no valid conversion factor.",
        "Use the length category to convert centimeters to inches, or the weight category to convert pounds to kilograms. Convert like quantities only.",
    ])
)


GUIDE_EXTRA["profit-loss-calculator"].append(
    ("Gross profit, operating profit and net profit are different measures", [
        "A gross profit calculator, operating profit calculator and profit margin calculator answer related but different questions. In Business P&L mode, gross profit = revenue − cost of goods sold. Operating profit = gross profit − the operating expenses entered. Each margin is the relevant profit divided by revenue and multiplied by 100. Product mode instead compares one item’s selling price with its entered cost to show product profit, markup and gross margin.",
        "This calculator does not calculate net profit after interest and tax. It also does not calculate break-even sales, because those measures require additional inputs that these modes do not collect. Do not treat operating profit as take-home profit or as a complete financial statement. Reconcile the estimate with the full accounting records before making a business or tax decision.",
    ])
)

# Full natural-language questions for the Query Calculator.
# Each example is a supported question pattern with its method and limitations.
GUIDE_EXTRA["query-calculator"].append(
    ("Full questions with worked answers", [
        "How many hours are in 2 weeks? Two weeks contain 2 × 7 = 14 days. Each day contains 24 hours, so 14 × 24 = 336 hours. The result is 336 hours.",
        "How many minutes are in 3 days? Three days contain 3 × 24 = 72 hours. Each hour contains 60 minutes, so 72 × 60 = 4,320 minutes. The result is 4,320 minutes.",
        "What are 115 months in years and days? 115 months equal 9 years and 7 months because 115 ÷ 12 gives 9 whole years with 7 months remaining. Using the mean Gregorian month of 30.436875 days, 115 months are approximately 3,500.24 days. This is an average-duration estimate, not an exact calendar interval.",
        "How many days are in 80 years? Using the Query Calculator's mean Gregorian year of 365.2425 days, 80 × 365.2425 = 29,219.4 days. This is a fixed-duration conversion. An exact 80-year calendar interval must be counted from its actual start date.",
        "How many years are in 2,555 days? Divide 2,555 by 365.2425. The result is approximately 6.9954 Gregorian-average years, rounded to four decimal places. This is a decimal-year estimate, not an exact calendar age.",
        "How many days are in 30 years? Using the mean Gregorian year, 30 × 365.2425 = 10,957.275 days. A 365-day convention gives 10,950 days, while a 365.25-day Julian average gives 10,957.5 days. The Query Calculator uses the Gregorian average for this fixed-unit question.",
    ])
)


# Keyword-gap content additions (2026-12-05).
# Evidence-led additions to existing canonical calculator pages. No new thin URLs.
GUIDE_EXTRA.setdefault("zakat-calculator", []).extend([
    ("Pakistan's 2026 bank-deduction Nisab", [
        "For Zakat Year 1446–1447 AH (2026), the Government of Pakistan's Ministry of Poverty Alleviation and Social Safety notified Rs 503,529 as the Nisab threshold for Zakat deduction at source from specified savings bank, profit-and-loss sharing and similar accounts (asset code 101). The State Bank of Pakistan circulated the notification to banks on 16 February 2026. The notification says source deduction applies to a qualifying account balance of Rs 503,529 or more on the first day of Ramadan 1447 AH. Read the original <a class=\"underline text-sky-800 dark:text-sky-300\" href=\"https://www.sbp.org.pk/circulars/bprd-circular-letter-no-03-of-2026\" target=\"_blank\" rel=\"noopener noreferrer\">State Bank of Pakistan circular and government notification</a>.",
        "This statutory threshold applies to specified bank accounts for deduction at source. It is not a universal personal religious Nisab, does not decide whether an individual's full assets meet the Nisab under their school of thought, and does not replace the calculator's entered gold or silver method. A bank deduction may differ from a person's own Zakat assessment. Check the applicable account rules, the method you follow and qualified religious guidance before making a personal decision.",
        "The 2026 figure is specific to Zakat Year 1446–1447 AH. Do not carry it forward as the 2027 threshold. A new annual notification is required for a later Zakat year.",
    ]),
    ("Bank Zakat deduction in Pakistan: what the threshold covers", [
        "Pakistan's source-deduction system described in the 2026 notification concerns specified savings bank, profit-and-loss sharing and similar accounts. It does not state that every asset owned by every person is assessed by the same bank-balance threshold. The notification identifies asset code 101 and sets Rs 503,529 for Zakat Year 1446–1447 AH.",
        "A personal Zakat calculation is a separate question. Depending on the religious method followed, a person may need to consider eligible cash, precious metals, trade goods, qualifying receivables, liabilities and the relevant lunar-year conditions. Do not use the bank's source-deduction threshold as a substitute for the personal Nisab method selected in this calculator.",
        "If a deduction appears on a bank statement, review the bank's Zakat declaration and exemption process with the bank and the applicable government rules. This page explains the published threshold and calculator arithmetic; it does not issue a fatwa or determine an individual's religious obligation.",
    ]),
]);

GUIDE_EXTRA.setdefault("compound-interest-calculator", []).extend([
    ("Compound interest formula and worked example", [
        "For a nominal annual interest rate compounded a fixed number of times per year, the standard future-value formula is A = P(1 + r/n)^(nt). P is the starting principal, r is the annual rate written as a decimal, n is the number of compounding periods per year, t is the number of years, and A is the balance after interest is compounded. The interest earned is A − P. This formula assumes a fixed rate and no deposits, withdrawals, fees or taxes.",
        "Worked example: start with PKR 10,000 at a 6% nominal annual rate, compounded monthly for one year. P = 10,000, r = 0.06, n = 12 and t = 1. A = 10,000 × (1 + 0.06/12)^(12 × 1) = 10,000 × 1.005^12 = approximately PKR 10,616.78. The estimated interest is PKR 616.78 before any fees or taxes. Displayed totals can differ slightly if a calculator rounds intermediate periods rather than only the final result.",
        "The compounding frequency matters because each period's interest can itself earn interest in later periods. With the same nominal rate and starting principal, monthly compounding generally produces a slightly higher one-year balance than annual compounding. Compare like with like: check whether a quoted rate is nominal annual interest or an effective annual yield (APY), and do not enter an APY as a nominal rate without converting it.",
    ]),
    ("Compound interest versus simple interest", [
        "Simple interest is calculated only on the original principal: A = P(1 + rt). Compound interest adds earned interest to the balance at each compounding period, so later interest can be earned on both the original principal and earlier interest. The difference grows with time, rate and compounding frequency.",
        "Example using PKR 10,000, a 6% annual rate and one year: simple interest is PKR 600, giving PKR 10,600. With monthly compounding under the nominal-rate assumption, the balance is approximately PKR 10,616.78. The difference is about PKR 16.78 for this one-year example. This comparison excludes deposits, withdrawals, charges, tax and inflation.",
    ]),
]);

GUIDE_EXTRA.setdefault("date-calculator", []).append(
    ("Date difference: elapsed days and inclusive counting", [
        "Elapsed-day counting measures the duration between two dates. For example, the elapsed interval from 1 March to 2 March is one day. Inclusive counting includes both named calendar dates, so the same two-date range contains two calendar dates. These conventions answer different questions and should not be mixed.",
        "For a deadline, contract, leave balance or legal filing, check the relevant authority's counting rule. Some rules exclude the starting date, include the ending date, move deadlines that fall on weekends or public holidays, or use a specified time zone. This calculator reports calendar arithmetic and does not determine a legal deadline.",
    ])
)

GUIDE_EXTRA.setdefault("calorie-calculator", []).append(
    ("Maintenance calories: what the estimate means", [
        "Maintenance calories are an estimate of the daily energy intake at which body weight may remain broadly stable over time under the activity assumptions entered. The result is not a measured metabolic rate or a guarantee of future weight change. Actual energy needs vary with health, body composition, activity, sleep, medication and other individual factors.",
        "This adult-only calculator uses the selected equation, including Mifflin–St Jeor, Revised Harris–Benedict or Katch–McArdle, and then applies the selected activity assumption. Different equations can produce different estimates for the same inputs. Use the result as a planning estimate, not as medical or dietary advice, and consult a qualified clinician or dietitian for individual guidance.",
        "A maintenance estimate should be interpreted over a trend rather than as an exact daily target. Food-label rounding, portion estimates, changing activity and normal day-to-day body-weight variation can all affect the comparison between estimated intake and observed weight.",
    ])
)
