"""Standalone calculator page definitions. Uses the existing site's shell and metadata pipeline."""
import html
from seo_finalize import VERIFIED_PAGE_UPDATE_DATES

PAGES = [
 ("percentage-calculator","Percentage Calculator","Use this percentage calculator for marks, percentage share, finding the whole and percentage change, with clear formulas and worked examples.",[("value","Percentage (%)","number"),("total","Number","number")],"What is 25% of 200? Enter 25 and 200 to get 50. Formula: percentage divided by 100, multiplied by the number."),
 ("percentage-difference-calculator","Percentage Difference Calculator","Compare two non-negative values with a symmetric percentage difference calculator. See the absolute gap, average, formula and a worked example.",[("first","First value (0 or more)","number"),("second","Second value (0 or more)","number")],"Percentage difference compares two non-negative values when neither is a starting point. Divide the absolute difference by the average of the two values, then multiply by 100. Swapping the values does not change the result."),
 ("ratio-calculator","Ratio Calculator","Reduce two- or three-term ratios, scale equivalent ratios, or solve A:B = C:D with one value missing. Includes decimal support and clear input limits.",[("a","First term (A)","number"),("b","Second term (B)","number"),("c","Third term (C)","number"),("d","Fourth term (D)","number"),("factor","Scale factor","number")],"A ratio compares quantities in a stated order. Simplify two- or three-term ratios by dividing every term by the greatest common divisor. To solve A:B = C:D, enter exactly three positive values and use A × D = B × C. Scaling multiplies both terms by the same positive factor."),
 ("fraction-calculator","Fraction Calculator","Add, subtract, multiply or divide fractions and simplify the result.",[("a","First numerator","number"),("b","First denominator","number"),("c","Second numerator","number"),("d","Second denominator","number")],"For addition, a/b + c/d = (ad + bc)/bd. Fractions are reduced to lowest terms."),
 ("compound-interest-calculator","Compound Interest Calculator","Estimate compound growth from a starting amount, annual rate, time and compounding frequency.",[("principal","Starting amount","number"),("rate","Annual interest rate (%)","number"),("years","Years","number"),("frequency","Compounding times per year (1 to 365)","number")],"Formula: A = P × (1 + r/n)^(nt). Rates are entered as annual percentages. This estimate excludes fees, taxes and additional deposits."),
 ("date-calculator","Date Difference Calculator","Count signed elapsed or inclusive days between two Gregorian dates, with a calendar years, months and days breakdown plus weeks.",[("start","Start date","date"),("end","End date","date")],"Elapsed days = end date minus start date. Inclusive mode counts both endpoints. Calendar months use month-end clamping, so 31 January plus one month reaches the last day of February."),
]


GUIDES = {
"percentage-calculator": [
    "Use this mode for one precise question: what is x percent of a given amount? For example, 18% of PKR 2,500 is calculated as 2,500 × 18 ÷ 100 = PKR 450. The result is the percentage amount, not the final price after a discount or tax. Select the reverse mode when you know a part and a whole and need to find what percentage the part represents of another amount.",
    "Worked example: a shop lists an item at PKR 2,500 and offers an 18% discount. The discount amount is PKR 450. Subtract it from the original price: 2,500 − 450 = PKR 2,050 before any separately applied tax or delivery charge. If the question is instead what percentage PKR 450 is of PKR 2,500, use the reverse mode: 450 ÷ 2,500 × 100 = 18%.",
    "Percentage changes are applied to the current base at each step. Starting at 100, an increase of 20% gives 120. A later decrease of 20% is 24, leaving 96. The two changes do not cancel because the second percentage uses 120 as its base. For a tax-inclusive price or stacked discount, confirm the order and the base used by the seller.",
    "Enter finite numbers. The find-the-whole calculation requires a non-zero percentage. The formula is whole = part ÷ (percentage ÷ 100). Percentage change is calculated as (new value − starting value) ÷ starting value × 100 and requires a positive starting value. A zero or negative starting value makes an ordinary increase/decrease percentage undefined or misleading. Results use browser number arithmetic and are formatted for readability, so do not treat the displayed decimal as a bank settlement or tax filing amount. This tool does not determine local tax rules, eligibility or legal pricing requirements.",
    "To find what percentage one amount is of another, divide the part by the whole and multiply by 100. For example, 18 out of 72 is 25 percent because 18 ÷ 72 × 100 = 25. This is a different question from finding 25 percent of 72, which gives 18. Check which quantity is the part and which is the whole before entering values.",
    "A marks percentage calculator uses the marks obtained as the part and the total possible marks as the whole. Formula: percentage = (obtained marks ÷ total marks) × 100. For example, 412 marks out of 500 gives 412 ÷ 500 × 100 = 82.4%. On this page, choose the percentage-share mode and enter 412 as Part and 500 as Whole. This calculates the percentage only; it does not assign a grade, GPA, division or pass/fail result because board or university grading scales can differ. Pakistan grading note: the IBCC's revised 10-point SSC/HSSC grading policy began phased implementation from the First Annual Examinations 2026, with the first phase covering Grade 9 and Grade 11. The IBCC states a 40% minimum passing percentage and full adoption is expected by 2028. Foreign examination boards, universities and individual programmes may follow other rules. Check your board's current notification and result card; this calculator does not infer a grade or pass/fail outcome.",
    "For multiple subjects, add all obtained marks and all total marks first. Formula: overall percentage = (Σ obtained marks ÷ Σ total marks) × 100. Do not average subject percentages when their total marks differ. Example: 45/50 and 60/100 combine to 105/150 = 70%; averaging 90% and 60% would incorrectly give 75%. Use the grand totals printed on the result card when available.",
    "To measure a percentage change, subtract the starting value from the ending value, divide that difference by the starting value, and multiply by 100. A change from 80 to 92 is a 15 percent increase. A change from 80 to 68 is a 15 percent decrease. If the starting value is zero, percentage change is undefined. A negative starting value also needs careful interpretation because the sign can make a simple increase/decrease label misleading.",
],
"percentage-difference-calculator": [
    "Use percentage difference when two values have equal status and neither is a before or after value. Examples include two supplier quotes, two measurements of the same object, or two independent readings. Both inputs must use the same unit and measurement basis.",
    "Formula: percentage difference = |A - B| ÷ ((A + B) ÷ 2) × 100. For 40 and 60, the absolute difference is 20 and the average is 50. The calculation is 20 ÷ 50 × 100 = 40%.",
    "Worked example: for 80 and 100, the absolute difference is 20 and the average is 90. The percentage difference is 20 ÷ 90 × 100 = 22.2222%. Entering 100 first and 80 second gives the same result.",
    "Percentage difference and percentage change answer different questions. From 80 to 100, percentage change is 25% because 80 is the starting value. Percentage difference is 22.2222% because 90, the average, is the reference. Use the Percentage Calculator's change mode when one value is the baseline.",
    "If one value is zero and the other is positive, the standard formula returns 200%. If both values are zero, the average is zero and the result is undefined. This calculator accepts non-negative values and rejects negative values so the average-based comparison remains unambiguous.",
    "Compare like with like. Do not compare values in different units or measurement bases. Results are rounded to up to eight decimal places for readability. Percentage difference is not a measure of statistical significance, measurement uncertainty or percent error."
],
"ratio-calculator": [
    "A ratio compares two or more quantities in a specific order. A:B compares two quantities, while A:B:C compares three. Keep the order consistent and convert measurements to the same unit before comparing them.",
    "To simplify a two-term whole-number ratio, divide both terms by their greatest common divisor (GCD). For 10:15, the GCD is 5, so 10 ÷ 5 : 15 ÷ 5 = 2:3. The two ratios describe the same relationship.",
    "Simplify a three-term ratio by dividing all three terms by their greatest common divisor. For 100:200:400, the GCD is 100, so the simplified ratio is 1:2:4. The order of the three quantities remains important.",
    "The two-term and three-term simplify modes accept non-negative decimal terms with up to six decimal places. They scale all entered terms to a common six-decimal integer representation before finding the GCD. Examples: 1.5:2.5 becomes 3:5, and 1.5:3:4.5 becomes 1:2:3. Inputs with more than six decimal places are rejected rather than silently rounded.",
    "A proportion states that two ratios are equal: A:B = C:D. Enter exactly three positive values and leave one blank. The calculator uses cross multiplication, A × D = B × C, to solve the missing term. For example, 2:3 = 4:6 because 2 × 6 = 3 × 4.",
    "To scale a two-term ratio, multiply both terms by the same positive factor. Scale mode accepts non-negative terms and a positive factor with up to six decimal places, then calculates from exact scaled integers. For example, 2:3 scaled by 4 becomes 8:12, and 1.5:2.5 scaled by 0.1 becomes 0.15:0.25. Results can retain up to twelve decimal places.",
    "In two-term simplify and scale modes, one term can be zero but both cannot be zero. In three-term simplify mode, one or two terms can be zero, but not all three. Negative terms are not accepted. Proportion mode requires three positive known values so the missing term has a unique positive result. Scale mode also requires a positive factor. These modes compare pure numbers and do not perform unit conversions.",
    "Worked example: 10:15 simplifies to 2:3 because both terms divide exactly by 5. To check the result, multiply 2:3 by 5 and confirm that it returns 10:15. The same check works for a three-term ratio such as 100:200:400, which simplifies to 1:2:4.",
    "Method: simplify a ratio by dividing every term by the greatest common divisor. Solve a proportion by cross multiplication, and scale an equivalent ratio by multiplying both terms by the same positive factor. Each operation preserves the order of the quantities.",
    "Limits: ratios compare quantities only when their units are compatible. Convert both quantities to the same unit before comparing them. Decimal inputs are limited to six places, negative terms are rejected, and proportion mode requires three positive known values."
],
"fraction-calculator": [
    "A fraction has a numerator above a denominator. The denominator cannot be zero. A zero denominator is invalid because division by zero has no defined value. To add one half and one third, multiply each numerator by the other denominator, add the two products, and divide by the product of the denominators. The result is five sixths. Subtraction uses the same common denominator but subtracts the cross-products. The calculator then reduces the result to lowest terms using the greatest common divisor.",
    "For multiplication, multiply the numerators and multiply the denominators. Two thirds times three quarters is six twelfths, which simplifies to one half. For division, multiply the first fraction by the reciprocal of the second fraction. Dividing by a fraction with a zero numerator is undefined, so the tool rejects that operation. A negative sign is always placed in the numerator of the simplified result.",
    "You can enter improper fractions, such as seven fourths, as well as proper fractions. An improper fraction has a numerator whose absolute value is at least as large as the denominator. It may be written as a mixed number, but this calculator intentionally returns a single simplified fraction to keep the arithmetic unambiguous. Zero is represented as zero over one. Inputs must be whole numbers, not decimal approximations.",
    "The browser has a safe range for integer arithmetic. Extremely large numerators or denominators can exceed that range, and the calculator rejects results that are not safe integers rather than silently reporting a rounded fraction. For measurements that require decimal values, convert the quantity to a fraction using an appropriate exact scale first. For example, 0.5 is one half. Check units separately because adding fractions of different physical units does not produce a meaningful measurement.",
    "A useful check after adding or subtracting is to compare the result with the size of the inputs. One half plus one third must be greater than one half and less than one, and five sixths meets that check. For multiplication of positive proper fractions, the result is smaller than either factor. These reasonableness checks do not replace the arithmetic, but they can reveal a misplaced numerator or denominator.",
    "To compare fractions with different denominators, convert them to equivalent fractions with a common denominator. For example, three quarters and two thirds become nine twelfths and eight twelfths, so three quarters is larger by one twelfth. Equivalent fractions represent the same value even when their numerators and denominators differ. The calculator returns the reduced form so equivalent results are displayed consistently.",
],
"compound-interest-calculator": [
    "Compound interest adds each period's interest to the balance before calculating the next period's interest. This calculator models one starting principal, a fixed nominal annual rate, a fixed duration in years and a fixed compounding frequency. It does not model recurring deposits, withdrawals, changing rates, fees, tax or inflation. Enter the nominal annual rate, not an APY that already includes compounding.",
    "Worked example: with a principal of 1,000, a nominal annual rate of 10%, one year and semiannual compounding, the periodic rate is 10% ÷ 2 = 5%. First period: 1,000 × 1.05 = 1,050. Second period: 1,050 × 1.05 = 1,102.50. Total interest is 1,102.50 − 1,000 = 102.50. The same principal and rate with annual compounding produce 1,100, or 100 interest.",
    "Compare the result with simple interest only as a like-for-like illustration. At 10% for one year on 1,000, simple interest is 1,000 × 0.10 × 1 = 100 and the final amount is 1,100. Semiannual compound interest gives 1,102.50 because the second period also earns interest on the first period's 50. The comparison assumes the same nominal rate and term; real products can quote rates differently.",
    "The formula is A = P × (1 + r/n)^(n×t), where P is principal, r is the annual rate as a decimal, n is compounding periods per year and t is years. The tool permits fractional years as a mathematical estimate. Banks may use actual-day conventions, payment dates and rounding rules that differ from this model. The result is not a forecast or a recommendation to invest.",
    "Compare compounding frequency using the same principal, nominal annual rate and duration. With 1,000 at 10 percent for one year, annual compounding produces 1,100, while monthly compounding produces about 1,104.71 under the stated formula. The difference is caused by interest being added to the balance more frequently. It does not mean that a monthly product is automatically better, because fees, rate conditions, access restrictions and taxes can outweigh the small mathematical difference.",
    "Simple interest uses the original principal as the base for every period. At 1,000 and 10 percent for three years, simple interest adds 300 and gives 1,300 before costs. Annual compounding gives 1,331 because each year's interest becomes part of the next year's base. Use the calculator only when the provider's rate is a nominal annual rate and the stated compounding frequency matches the product terms. If the provider quotes APY or an effective annual rate, do not enter it as though it were a nominal rate without converting it correctly.",
],
"date-calculator": [
    "Choose Elapsed to count midnight boundaries from the start date to the end date. Choose Inclusive to count both endpoint dates. Inclusive adds one day for a forward interval and subtracts one for a reversed interval. Identical dates are 0 elapsed days or 1 inclusive day. The calculation uses date-only Gregorian values, not hours, time zones or daylight-saving clock changes.",
    "Worked example: 28 February 2024 to 1 March 2024 is 2 elapsed days because 29 February is a leap day. The same dates in 2025 are 1 elapsed day. From 31 January 2024 to 29 February 2024, the calculator shows 29 elapsed days, 30 inclusive days and 4.14 weeks.",
    "The calendar breakdown uses the largest complete years, then months, then remaining days. Months and years use month-end clamping: 31 January 2024 plus one month reaches 29 February, while 31 January 2023 plus one month reaches 28 February. Therefore 31 January to 1 March 2024 is 1 month and 1 day. Weeks are the elapsed day total divided by seven and are shown as a decimal.",
    "The Gregorian leap-year rule treats a year as a leap year when it is divisible by four, except century years unless they are also divisible by 400. Therefore 2024 and 2000 are leap years, while 1900 and 2025 are not. A leap year adds 29 February, which changes a date interval when it crosses that day. The U.S. Naval Observatory reference below explains this rule.",
    "This calculator counts calendar days, not working days. It does not exclude weekends or public holidays, or determine legal deadline rules. It also does not measure exact elapsed hours between timestamps. For a working-day deadline, use the official calendar for the relevant jurisdiction and confirm the applicable contract, court, travel or immigration rule. Invalid dates are rejected rather than silently adjusted.",
    "Before relying on a result, compare the entered dates with the source document and confirm whether it asks for elapsed days, inclusive calendar days or business days. Those counting methods answer different questions and can produce different totals.",
    "Results are signed. A later end date produces a positive result, an earlier end date produces a negative result, and identical dates produce 0 elapsed days or 1 inclusive day. Reversing the dates changes the sign but not the absolute duration. Inclusive mode counts both endpoint dates while preserving interval direction.",
]
}


CATEGORY = {
    "percentage-calculator": ("/math/", "Math and Converters"),
    "percentage-difference-calculator": ("/math/", "Math and Converters"),
    "ratio-calculator": ("/math/", "Math and Converters"),
    "fraction-calculator": ("/math/", "Math and Converters"),
    "compound-interest-calculator": ("/money/", "Money and Business"),
    "date-calculator": ("/time/", "Date and Time"),
}

RELATED_LINKS = {
    "percentage-calculator": [
        ("/discount-calculator/", "Discount Calculator"),
        ("/profit-loss-calculator/", "Profit and Loss Calculator"),
        ("/fraction-calculator/", "Fraction Calculator"),
        ("/percentage-difference-calculator/", "Percentage Difference Calculator"),
        ("/ratio-calculator/", "Ratio Calculator"),
    ],
    "percentage-difference-calculator": [
        ("/percentage-calculator/", "Percentage Calculator"),
        ("/standard-calculator/", "Standard & Scientific Calculator"),
        ("/fraction-calculator/", "Fraction Calculator"),
        ("/ratio-calculator/", "Ratio Calculator"),
    ],
    "fraction-calculator": [
        ("/percentage-calculator/", "Percentage Calculator"),
        ("/ratio-calculator/", "Ratio Calculator"),
        ("/standard-calculator/", "Standard & Scientific Calculator"),
        ("/unit-converter/", "Unit Converter"),
    ],
    "ratio-calculator": [
        ("/percentage-calculator/", "Percentage Calculator"),
        ("/percentage-difference-calculator/", "Percentage Difference Calculator"),
        ("/fraction-calculator/", "Fraction Calculator"),
    ],
"compound-interest-calculator": [
        ("/emi-calculator/", "EMI Calculator"),
        ("/profit-loss-calculator/", "Profit and Loss Calculator"),
        ("/discount-calculator/", "Discount Calculator"),
    ],
    "date-calculator": [
        ("/age-calculator/", "Age Calculator"),
        ("/years-to-days-calculator/", "Years to Days Calculator"),
        ("/query-calculator/", "Query Calculator"),
    ],
}

SECTION_HEADINGS = {
    "percentage-calculator": ["Worked percentage examples", "Discounts and tax", "Percentage increase and decrease", "Input limits and rounding", "Finding a percentage share", "How to calculate percentage of marks", "How to calculate percentage of marks for multiple subjects", "How percentage change is measured"],
    "percentage-difference-calculator": ["What percentage difference measures", "Formula and worked example", "Percentage difference vs percentage change", "Why the order does not matter", "Zero and negative values", "Rounding and limitations"],
    "ratio-calculator": ["What a ratio compares", "Simplify a ratio with the GCD", "Simplify a three-term ratio", "Ratios with decimal inputs", "Solve a proportion with one missing value", "Scale an equivalent ratio", "Input limits and units", "Worked example", "Method", "Limits"],
"fraction-calculator": ["Adding and subtracting fractions", "Multiplying and dividing fractions", "Improper fractions and zero denominators", "Large numbers and decimal inputs", "Check the result", "Compare equivalent fractions"],
    "compound-interest-calculator": ["What compound interest means", "Worked example: semiannual compounding", "Simple versus compound interest", "Formula and variables", "Compare compounding frequency", "Assumptions and limits"],
    "date-calculator": ["How elapsed days are counted", "Leap-year example", "Verify the result manually", "Gregorian leap-year rule", "Calendar-day counting limitations", "Check the required counting rule", "Date order and negative results"],
}

FAQS = {
    "percentage-calculator": [
        ("What is 25% of 200?", "50. Multiply 200 by 25 and divide by 100."),
        ("What percentage is 45 of 250?", "18%. Divide 45 by 250 and multiply by 100."),
        ("What percentage is 30 out of 120?", "25%. Divide 30 by 120 and multiply by 100."),
        ("How do I calculate percentage of marks?", "Divide the marks obtained by the total possible marks and multiply by 100. For example, 412 out of 500 is 82.4%. Use the percentage-share mode with obtained marks as Part and total marks as Whole. Grade and division scales vary by institution."),
        ("How do I calculate percentage of marks for multiple subjects?", "Add all marks obtained across subjects and add all the possible marks, then divide the first total by the second and multiply by 100. For example, 45/50 and 60/100 combine to 105/150 = 70%. Do not average the two subject percentages when their total marks differ."),
        ("What is the percentage change from 80 to 100?", "A 25% increase. The change is 20, and 20 divided by the starting value 80 is 0.25."),
        ("Why does a 20% rise followed by a 20% fall not return to the starting amount?", "Starting from 100, a 20% rise gives 120. A 20% fall from 120 is 24, leaving 96."),
        ("How do I find the whole when I know the part and percentage?", "Divide the part by the percentage written as a decimal. If 45 is 18% of the whole, calculate 45 ÷ 0.18 = 250. Formula: whole = part ÷ (percentage ÷ 100). Use the find-the-whole mode when the unknown is the original total."),
        ("What is the difference between percentage points and percentage change?", "If a rate rises from 20% to 25%, the increase is 5 percentage points. The relative percentage change is (25 − 20) ÷ 20 × 100 = 25%. Use percentage points to subtract two rates; use percentage change when measuring the change relative to the starting rate."),
    ],
    "percentage-difference-calculator": [
        ("What is the percentage difference between 80 and 100?", "22.2222%. The absolute difference is 20 and the average is 90, so 20 ÷ 90 × 100 = 22.2222%."),
        ("Is percentage difference the same as percentage change?", "No. Percentage difference uses the average of the two values. Percentage change uses the starting value as its reference."),
        ("Does the order of the two values matter?", "No. The absolute difference and average are unchanged when the two values are swapped."),
        ("What happens when one value is zero?", "If the other value is positive, the standard formula returns 200%."),
        ("What happens when both values are zero?", "The result is undefined because the average is zero, so the calculator reports that condition instead of a percentage."),
        ("Can I compare values with different units?", "No. Convert them to the same unit and measurement basis before comparing."),
    ],
    "ratio-calculator": [
        ("What is a ratio?", "A ratio compares two or more quantities in a stated order. A:B compares two quantities, while A:B:C compares three."),
        ("How do I simplify a ratio?", "Divide every term by the greatest common divisor. For example, 10:15 becomes 2:3, and 100:200:400 becomes 1:2:4."),
        ("Can a ratio have three terms?", "Yes. A:B:C compares three quantities in order. Choose the three-term mode and enter all three values. For example, 100:200:400 simplifies to 1:2:4."),
        ("How do I solve A:B = C:D?", "Enter exactly three positive values and leave the missing term blank. The calculator uses A × D = B × C to solve the fourth value."),
        ("Can I enter decimal values?", "The two-term and three-term simplify modes, and the two-term scale mode, accept non-negative decimal values with up to six decimal places. Scaling uses exact integer arithmetic and can return up to twelve decimal places. Inputs with more than six decimal places are rejected."),
        ("Can a ratio contain zero?", "In two-term simplify and scale modes, one term may be zero but both cannot be zero. In three-term simplify mode, one or two terms may be zero, but not all three. Proportion mode requires positive known values. Negative terms are not accepted."),
        ("Does scaling change a ratio?", "No. Multiplying both terms by the same positive factor creates an equivalent ratio. For example, 2:3 scaled by 4 becomes 8:12."),
        ("How do I split a total in a ratio?", "Add the ratio parts, divide the total by that sum, then multiply by each part. For 150 split in 2:3, there are 5 parts, so one part is 150 ÷ 5 = 30 and the shares are 60 and 90. This calculator simplifies and scales ratios and solves proportions; it does not have a dedicated total-allocation mode.")
    ],
"fraction-calculator": [
        ("What is 1/2 + 1/3?", "5/6. Convert to sixths: 3/6 + 2/6 = 5/6."),
        ("How do I divide two fractions?", "Multiply the first fraction by the reciprocal of the second. For example, 3/4 divided by 1/2 is 3/2."),
        ("Can a fraction have a zero denominator?", "No. A zero denominator is invalid because division by zero is undefined."),
        ("Can I enter decimal numerators or denominators?", "No. Enter whole-number numerators and denominators. Convert a decimal first, for example 0.75 is 3/4."),
        ("How do I convert an improper fraction to a mixed number?", "Divide the numerator by the denominator. For 7/4, 7 ÷ 4 gives a quotient of 1 and a remainder of 3, so 7/4 = 1 3/4. This calculator returns a simplified fraction and does not convert the result into a mixed-number display."),
    ],
    "compound-interest-calculator": [
        ("How much is 1,000 at 10% compounded semiannually for one year?", "1,102.50. Each six-month period earns 5%, so the balance is 1,000 × 1.05 × 1.05."),
        ("What is the difference between simple and compound interest?", "Simple interest is calculated on the starting principal. Compound interest also earns interest on interest already added to the balance."),
        ("What number should I enter for monthly compounding?", "Enter 12 for monthly, 4 for quarterly, 1 for annual and 365 for daily compounding."),
        ("Does this include fees, tax or additional deposits?", "No. The estimate assumes one starting amount, a constant nominal annual rate and no deposits, withdrawals, fees or tax."),
    ],
    "date-calculator": [
        ("How many days are there from 28 February 2024 to 1 March 2024?", "2 elapsed Gregorian calendar days because 29 February 2024 is a leap day. Select Inclusive to count 3 days."),
        ("How many days are there from 28 February 2025 to 1 March 2025?", "1 elapsed calendar day. 2025 is not a leap year. Select Inclusive to count 2 days."),
        ("Does the result include both the start date and end date?", "Elapsed is the default. Select Inclusive to count both endpoint dates. The same date is 0 elapsed days or 1 inclusive day."),
        ("Does this calculate business days?", "No. It counts calendar days and does not remove weekends or public holidays. Use a calendar for the relevant jurisdiction for business-day deadlines."),
    ],
}


# Evidence-led keyword-gap additions for the existing standalone calculator pages.
GUIDES["compound-interest-calculator"].append(
    "For a nominal annual rate compounded n times per year, the future-value formula is A = P × (1 + r/n)^(n×t). P is the starting principal, r is the annual rate as a decimal, n is the number of compounding periods per year, t is time in years, and A is the balance after compounding. Worked example: PKR 10,000 at 6% nominal annual interest compounded monthly for one year gives 10,000 × (1 + 0.06/12)^12 = approximately PKR 10,616.78. The estimated interest is PKR 616.78 before fees or taxes. This assumes one starting amount, a fixed rate and no deposits or withdrawals."
)
SECTION_HEADINGS["compound-interest-calculator"].append("Compound interest formula and worked example")

GUIDES["date-calculator"].append(
    "Elapsed days measure the time from the start date up to, but not including, the end date. Inclusive counting includes both endpoint dates. For example, 1 March to 2 March is 1 elapsed day or 2 inclusive calendar dates. Use elapsed counting for a duration between dates and check the applicable rule for contracts, leave, court filings or other official deadlines because some rules define endpoint, weekend, holiday and time-zone handling separately."
)
SECTION_HEADINGS["date-calculator"].append("Date difference: elapsed days and inclusive counting")
FAQS["date-calculator"].append(
    ("What is the difference between elapsed and inclusive days?", "Elapsed days exclude the start date and count the duration up to the end date. Inclusive counting includes both the start and end dates. For example, 1 March to 2 March is 1 elapsed day or 2 inclusive calendar dates.")
)


SOURCE_LINKS = {
    "percentage-calculator": [
        ("OpenStax: Percent applications and percent increase", "https://openstax.org/books/prealgebra-2e/pages/6-2-solve-general-applications-of-percent", "Textbook reference for percent applications, increase and decrease calculations."),
        ("IBCC: New Grading System of SSC and HSSC", "https://ibcc.edu.pk/faqs/new-grading-system-of-ssc-hssc-faqs/", "Official explanation of Pakistan's phased 10-point SSC/HSSC grading policy, 40% passing threshold and expected full-adoption timeline."),
    ],
    "percentage-difference-calculator": [
        ("Math Is Fun: Percentage Difference", "https://www.mathsisfun.org/percentage-difference", "Explains why the absolute difference is divided by the average when neither value is a starting point."),
        ("Cuemath: Percent Difference", "https://www.cuemath.com/commercial-math/percent-difference/", "Provides the symmetric average-based formula and worked examples."),
    ],
    "ratio-calculator": [
        ("OpenStax: Ratios and proportions", "https://openstax.org/books/contemporary-mathematics/pages/5-4-ratios-and-proportions", "Explains ratios as comparisons and proportions as equal ratios, including cross multiplication."),
        ("OpenStax: Ratios and rates", "https://openstax.org/books/prealgebra/pages/5-6-ratios-and-rate", "Covers writing, simplifying and interpreting ratios, including decimal ratios."),
        ("OpenStax: Solve proportions and their applications", "https://openstax.org/books/prealgebra-2e/pages/6-5-solve-proportions-and-their-applications", "Explains how to solve a proportion when three values are known.")
    ],
"fraction-calculator": [
        ("OpenStax: Add and subtract fractions with different denominators", "https://openstax.org/books/prealgebra/pages/4-5-add-and-subtract-fractions-with-different-denominators", "Explains common denominators and the worked 1/2 + 1/3 = 5/6 example."),
        ("OpenStax: Fraction operations", "https://openstax.org/books/prealgebra-2e/pages/4-key-concepts", "Summarizes fraction multiplication, division, addition and subtraction."),
    ],
    "compound-interest-calculator": [
        ("Investor.gov: Compound Interest Calculator", "https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator", "Official investor education reference for principal, annual rate, time and compounding frequency."),
        ("Investor.gov: What is compound interest?", "https://www.investor.gov/additional-resources/information/youth/teachers-classroom-resources/what-compound-interest", "Explains how interest can accrue on both principal and previously earned interest."),
    ],
    "date-calculator": [
        ("U.S. Naval Observatory: Leap Years", "https://aa.usno.navy.mil/faq/leap_years", "Authoritative explanation of the Gregorian leap-year rule, including century years and the 400-year exception."),
    ],
}

def build_extra_pages(head,shell,write):
    entries=[]
    site="https://calculateallinone.vercel.app"
    for slug,title,description,fields,explanation in PAGES:
        path="/"+slug+"/"
        category_path,category_name=CATEGORY[slug]
        compact_mobile = slug in ("fraction-calculator", "compound-interest-calculator", "percentage-difference-calculator", "ratio-calculator", "date-calculator")
        section_padding = "p-3 sm:p-6" if compact_mobile else "p-4 sm:p-6"
        form_margin = "mt-2" if compact_mobile else "mt-3"
        mobile_columns = "grid-cols-2" if compact_mobile and slug != "date-calculator" else "grid-cols-1"
        trust_markup = (
            '<p class="mt-2 text-sm text-stone-700 dark:text-stone-300">Maintained by <a class="text-sky-800 underline dark:text-sky-300" href="/about/">Muhammad Fayyaz Adeel</a>. See the method, references and limitations below.</p>'
            '<p class="mt-1 text-xs text-stone-600 dark:text-stone-400">Verification: representative results and invalid inputs are covered by automated tests. This is not an independent professional review.</p>'
        )
        body='<nav aria-label="Breadcrumb" class="mb-2 text-sm text-stone-700 dark:text-stone-200"><ol class="flex flex-wrap gap-2"><li><a class="underline text-sky-800 dark:text-sky-300" href="/">Home</a></li><li aria-hidden="true">/</li><li><a class="underline text-sky-800 dark:text-sky-300" href="'+category_path+'">'+html.escape(category_name)+'</a></li><li aria-hidden="true">/</li><li aria-current="page">'+html.escape(title)+'</li></ol></nav>'
        body+='<section class="rounded-xl border border-stone-300 dark:border-stone-700 bg-white dark:bg-stone-900 '+section_padding+'">'
        body+='<h1 class="'+('text-xl sm:text-2xl' if compact_mobile else 'text-2xl')+' font-bold text-stone-900 dark:text-white">'+html.escape(title)+'</h1>'
        body+='<p class="mt-2 text-base text-stone-700 dark:text-stone-200">'+html.escape(description)+'</p>'
        if not compact_mobile:
            body+=trust_markup
        body+='<form id="extra-calculator-form" data-calculator="'+slug.replace("-calculator","").replace("compound-interest","compound").replace("date","date")+'" class="'+form_margin+' grid '+mobile_columns+' sm:grid-cols-2 gap-x-3 gap-y-2 min-w-0'+(" ca-compact-calculator-form" if compact_mobile else "")+'">'
        if slug=="date-calculator":
            body+='<fieldset class="sm:col-span-2 mt-1 min-w-0"><legend class="block text-sm font-semibold text-stone-800 dark:text-stone-100">Day-count mode</legend><div class="mt-1 grid grid-cols-2 gap-2"><label class="flex min-h-[44px] min-w-0 items-center gap-2 rounded-lg border border-stone-400 bg-white p-2 text-sm text-stone-900 dark:bg-stone-800 dark:text-stone-100"><input id="date-count-elapsed" type="radio" name="date-count-mode" value="elapsed" checked class="h-4 w-4 shrink-0 accent-sky-700">Elapsed</label><label class="flex min-h-[44px] min-w-0 items-center gap-2 rounded-lg border border-stone-400 bg-white p-2 text-sm text-stone-900 dark:bg-stone-800 dark:text-stone-100"><input id="date-count-inclusive" type="radio" name="date-count-mode" value="inclusive" class="h-4 w-4 shrink-0 accent-sky-700">Inclusive</label></div></fieldset>'
        if slug=="percentage-calculator":
            body+="<div class='sm:col-span-2 mt-1'><label for='percentage-mode' class='block text-sm font-semibold text-stone-800 dark:text-stone-100'>Calculation type</label><select id='percentage-mode' class='w-full min-w-0 rounded-lg border border-stone-400 bg-white p-2 text-base text-stone-900 min-h-[44px]'><option value='of'>What is X% of a number?</option><option value='share'>What percentage is one number of another?</option><option value='change'>What is the percentage change?</option><option value='whole'>X is what % of what number?</option></select></div>"
        if slug=="ratio-calculator":
            body+="<div class='col-span-2 sm:col-span-2 mt-1'><label for='ratio-mode' class='block text-sm font-semibold text-stone-800 dark:text-stone-100'>Calculation type</label><select id='ratio-mode' class='w-full min-w-0 rounded-lg border border-stone-400 bg-white p-2 text-base text-stone-900 min-h-[44px]'><option value='simplify'>Simplify a two-term ratio</option><option value='three'>Simplify a three-term ratio</option><option value='proportion'>Solve a proportion</option><option value='scale'>Scale a ratio</option></select></div>"
        for key,label,kind in fields:
            wrapper_id = (' id="ratio-field-'+key+'"' if slug=="ratio-calculator" else '')
            hidden_attr = (' hidden' if slug=="ratio-calculator" and key in ("c","d","factor") else '')
            required_attr = '' if slug=="ratio-calculator" else 'required '
            input_type = 'text' if slug=="ratio-calculator" else kind
            if slug=="ratio-calculator":
                input_mode = 'inputmode="decimal" autocomplete="off" '
            elif slug=="date-calculator" and kind=="date":
                input_mode = 'autocomplete="off" '
            else:
                input_mode = ''
            min_attr = 'min="0" ' if slug=="percentage-difference-calculator" and kind=="number" else ''
            step_attr = '' if slug=="ratio-calculator" else ('step="1" ' if slug=="fraction-calculator" and kind=="number" else 'step="any" ' if kind=="number" else '')
            body+='<div'+wrapper_id+hidden_attr+' class="min-w-0"><label for="'+key+'" class="block text-sm font-semibold text-stone-800 dark:text-stone-100">'+html.escape(label)+'</label>'
            body+='<input '+required_attr+'id="'+key+'" type="'+input_type+'" '+input_mode+min_attr+step_attr+'class="w-full min-w-0 rounded-lg border border-stone-400 bg-white p-2 text-base text-stone-900 min-h-[44px]"></div>'
        if slug=="fraction-calculator":
            body+='<div class="sm:col-span-2 compact-form-full min-w-0"><label for="operation" class="block text-sm font-semibold">Operation</label><select id="operation" class="w-full min-w-0 rounded-lg border border-stone-400 p-2 text-base text-stone-900 bg-white min-h-[44px]"><option value="add">Add</option><option value="subtract">Subtract</option><option value="multiply">Multiply</option><option value="divide">Divide</option></select></div>'
        body+='<button type="submit" class="sm:col-span-2 compact-form-full rounded-lg bg-sky-700 text-white font-bold p-3 min-h-[44px]">Calculate</button></form>'
        body+='<p role="status" aria-live="polite" id="extra-result" class="mt-3 text-xl font-bold text-stone-900 dark:text-white"></p>'
        if compact_mobile:
            body+=trust_markup
        body+='</section>'
        body+='<section class="mt-6"><h2 class="text-xl font-semibold">How this calculation works</h2><p class="mt-3">'+html.escape(explanation)+'</p></section>'
        for heading,paragraph in zip(SECTION_HEADINGS[slug],GUIDES[slug]):
            body+='<section class="mt-6"><h2 class="text-xl font-semibold">'+html.escape(heading)+'</h2><p class="mt-3 leading-7 text-stone-800 dark:text-stone-200">'+html.escape(paragraph)+'</p></section>'
        faq_items=FAQS[slug]
        body+='<section class="mt-8"><h2 class="text-xl font-semibold">Common questions</h2><div class="mt-3">'
        for question,answer in faq_items:
            body+='<details class="border-b border-stone-300 dark:border-stone-700 py-4"><summary class="cursor-pointer font-medium text-stone-900 dark:text-stone-100 min-h-[44px] flex items-center">'+html.escape(question)+'</summary><p class="mt-2 text-base text-stone-800 dark:text-stone-200">'+html.escape(answer)+'</p></details>'
        body+='</div></section>'
        body+='<section class="mt-8"><h2 class="text-xl font-semibold">Sources and references</h2><ul class="mt-3 list-disc pl-6 space-y-2">'
        for source_title,source_url,source_note in SOURCE_LINKS[slug]:
            body+='<li><a class="text-sky-800 underline dark:text-sky-300" href="'+html.escape(source_url,quote=True)+'" target="_blank" rel="noopener noreferrer">'+html.escape(source_title)+'</a><p class="text-sm text-stone-700 dark:text-stone-300">'+html.escape(source_note)+'</p></li>'
        body+='</ul></section>'
        body+='<p class="mt-6 text-sm text-stone-700 dark:text-stone-300">Found a calculation or content issue? <a class="text-sky-800 underline dark:text-sky-300" href="/contact/">Report this calculator and include the values you entered.</a></p>'
        body+='<nav aria-label="Related calculators" class="mt-8"><h2 class="text-xl font-semibold">More free calculators</h2><ul>'
        for related_path,related_title in RELATED_LINKS[slug]:
            body+='<li class="mt-2"><a class="text-sky-800 underline dark:text-sky-300" href="'+related_path+'">'+html.escape(related_title)+'</a></li>'
        body+='<li class="mt-2"><a class="text-sky-800 underline dark:text-sky-300" href="'+category_path+'">All '+html.escape(category_name)+' tools</a></li></ul></nav>'
        updated_date = VERIFIED_PAGE_UPDATE_DATES.get(path)
        if updated_date:
            body+='<p class="mt-8 text-sm text-stone-800 dark:text-stone-200">Last updated: '+updated_date+'</p>'
        breadcrumb_items=[
            {"@type":"ListItem","position":1,"name":"Home","item":site+"/"},
            {"@type":"ListItem","position":2,"name":category_name,"item":site+category_path},
            {"@type":"ListItem","position":3,"name":title,"item":site+path},
        ]
        faq_entities=[{"@type":"Question","name":question,"acceptedAnswer":{"@type":"Answer","text":answer}} for question,answer in faq_items]
        schema=[
            {"@context":"https://schema.org","@type":"WebPage","name":title,"url":site+path,"description":description,"author":{"@id":site+"/#maintainer"},"citation":[source_url for source_title,source_url,source_note in SOURCE_LINKS[slug]],"inLanguage":"en"},
            {"@context":"https://schema.org","@type":"WebApplication","name":title,"url":site+path,"description":description,"applicationCategory":"FinanceApplication" if slug=="compound-interest-calculator" else "UtilitiesApplication","operatingSystem":"Any","browserRequirements":"Requires JavaScript","author":{"@id":site+"/#maintainer"},"publisher":{"@id":site+"/#organization"},"offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},"inLanguage":"en"},
            {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":breadcrumb_items},
            {"@context":"https://schema.org","@type":"FAQPage","mainEntity":faq_entities},
        ]
        page=head(title+" | CalculatesAll",description,path,schema)+shell(body,current_path=path)
        page=page.replace("</body>",'<script defer src="/assets/extra-calculators.js"></script><script defer src="/assets/extra-calculators-ui.js"></script></body>')
        write(path,page)
        entries.append((path,[]))
    return entries
