# Search intent and semantic coverage map: BERT and MUM

**Repository:** `Beastmalik7424/calculatesallinone`  
**Production URL:** https://calculators.malikadeelbhatti.workers.dev  
**Prepared:** 24 December 2026  
**Base commit reviewed:** `1550641adb30ab26d23ece92590415c64f3fe88d`  
**Branch:** `seo/bert-mum-intent-map`

## 1. What Google actually says

- **BERT:** Google describes BERT as a language-understanding system that helps Search understand how words in a query relate to one another and what the query means in context. The practical content implication is to answer the user's actual task, preserve important distinctions, and use natural terminology. Repeating exact-match phrases is not a BERT optimization.
- **MUM:** Google says MUM is a multitask, multilingual and multimodal model, but it is **not currently used for general ranking in Google Search**. It has been applied to specific Search experiences. There is no supported MUM ranking checklist, MUM score or special MUM keyword syntax.
- **Practical boundary:** This map is a content and query-intent specification, not a claim that BERT or MUM directly ranks a page. Helpful, accurate content, clear page purpose, crawlability and relevant internal links remain the actionable work.

Official Google references:
- https://developers.google.com/search/docs/appearance/ranking-systems-guide
- https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

## 2. Evidence and limits

### Verified repository evidence

The current source already contains substantial intent-focused material:
- `extra_calculator_pages.py` defines the percentage, percentage-difference, ratio, fraction, compound-interest and date calculator page content and guides.
- `video_aeo_finalize.py` adds question-led H1s, concise direct answers and question-based section headings to five existing calculator pages.
- `tests/keyword-gap-content-contract.py` protects detailed Zakat, compound-interest, date, calorie, Standard Calculator and BMI content, including Roman Urdu FAQ coverage for Zakat and BMI.
- `tests/video-aeo-contract.py` protects the five question-led calculator pages, their title/social/schema alignment and crawler policy.
- `hub_page.py` lists the site's calculators, explains their use cases and links to the category hubs and individual tools.
- `package.json` runs these content and page contracts in the full build.

### Search Console evidence boundary

The connected Search Console access available for this review exposed only **19–21 December 2026** (three days). The observed page samples were very small: homepage 9 impressions, Stopwatch 9, Calorie Calculator 8, Tasbih Counter 7, and several priority calculators only 1 impression each. These samples are not sufficient to infer stable query demand, rewrite titles, or select winning keywords. A 90-day Queries and Pages export is required before making data-led title or page-priority decisions.

No keyword volume, keyword difficulty, ranking guarantee, backlink metric or MUM ranking benefit is claimed in this document.

## 3. Page-to-intent map

The phrases below are **query-intent hypotheses** derived from each tool's verified purpose and current page content. They are not measured search volumes. Keep each cluster on its existing canonical page; do not create near-duplicate URLs.

| Existing page | Primary intent | Related natural-language queries to cover where genuinely useful | Important distinction / do not claim |
|---|---|---|---|
| `/zakat-calculator/` | Estimate Zakat under the method selected on the page | how to calculate Zakat; Zakat on cash and gold; silver or gold Nisab; Zakat calculator Pakistan; eligible assets and debts | Keep Hanafi and the specifically documented Ja'fari method separate. Do not present the Pakistan bank-deduction threshold as universal personal Nisab. |
| `/emi-calculator/` | Estimate a periodic loan instalment | EMI calculator; monthly loan payment; loan repayment schedule; principal interest tenure; reducing-balance EMI | State rate convention and exclusions. Do not present an estimate as a lender quote or approval. |
| `/profit-loss-calculator/` | Calculate product profit/loss and supported business operating-profit measures | profit and loss calculator; gross profit; operating profit; markup; profit margin; selling price from cost | Markup uses cost as its base; margin uses selling price/revenue. Do not claim net profit after unentered interest or tax, or break-even analysis. |
| `/discount-calculator/` | Find a discount amount and reduced price | discount calculator; percentage off; sale price after discount; how much do I save; original price and discount rate | Keep tax, delivery and coupon order explicit. |
| `/compound-interest-calculator/` | Estimate growth of one starting balance | compound interest calculator; monthly compounding; compound interest formula; simple vs compound interest | Fixed-rate, single-principal assumptions; no unentered recurring deposits, withdrawals, fees or taxes. Distinguish nominal rate from APY. |
| `/calorie-calculator/` | Estimate adult energy needs | adult calorie calculator; maintenance calories; TDEE; BMR; calories to maintain weight | Adult estimate only. Do not imply diagnosis, guaranteed weight change or a clinical meal plan. |
| `/bmi-calculator/` | Calculate adult BMI from weight and height | BMI calculator; BMI formula; BMI kg/m²; BMI in pounds and feet; adult BMI range | BMI is a screening measure, not a diagnosis or direct body-fat measurement. Keep adult scope clear. |
| `/percentage-calculator/` | Solve common percentage relationships | what is X percent of Y; what percent is X of Y; find the whole from a percentage; marks percentage; percentage increase or decrease; percent to decimal; percent to fraction | Distinguish percentage-of, percentage-share, reverse percentage and percentage change. Do not confuse percentage difference with percentage change. |
| `/percentage-difference-calculator/` | Compare two values with equal status | percentage difference between two numbers; percentage difference formula; compare two measurements | Use the average as the denominator. If one value is a baseline, direct the user to percentage change instead. |
| `/ratio-calculator/` | Simplify or solve supported ratios | simplify ratio; reduce a ratio; three-term ratio; equivalent ratio; solve a proportion; missing value in a ratio | Do not claim unsupported ratio allocation or arbitrary multi-term modes. Preserve input limits and order. |
| `/fraction-calculator/` | Perform exact fraction arithmetic | add fractions; subtract fractions; multiply fractions; divide fractions; simplify fraction; lowest terms | Do not imply mixed-number or decimal-input support unless the product actually implements it. |
| `/standard-calculator/` | Perform everyday arithmetic and supported scientific operations | online standard calculator; scientific calculator; order of operations; calculator with parentheses; square root; logarithm; degrees and radians; calculator memory | Explain mode-specific percent behavior, supported functions, precision and unsupported expression syntax accurately. |
| `/unit-converter/` | Convert supported measurement units | kg to lb; lb to kg; cm to inches; km to miles; Celsius to Fahrenheit; temperature converter; weight converter; length converter | Keep dimension categories separate. Never imply length converts to mass. Preserve negative-temperature support and absolute-zero limits. |
| `/age-calculator/` | Calculate age from date of birth and a reference date | age calculator; exact age in years months days; age by date of birth; how old am I | Explain reference date and calendar boundary handling. Do not infer legal eligibility from age alone. |
| `/date-calculator/` | Count days or calendar intervals between dates | days between dates; date difference calculator; elapsed days; inclusive days; leap-year date calculation | Distinguish elapsed from inclusive counting. Do not claim business-day or time-zone-hour calculations unless implemented. |
| `/years-to-days-calculator/` | Convert years to estimated or exact day counts | how many days in a year; days in 5 years; years to days; days to years; leap-year day count | Distinguish fixed-year averages from exact Gregorian date intervals. Do not call an average exact. |
| `/query-calculator/` | Answer the limited natural-language conversions the tool supports | plain-language time conversion; hours to minutes; date arithmetic; age from birth date; simple arithmetic query | Document supported examples and rejection behavior. Do not imply a general-purpose AI or unrestricted natural-language solver. |
| `/stopwatch/` | Measure elapsed time and laps in a browser | online stopwatch; browser stopwatch; start stop reset stopwatch; lap timer | Device/browser scheduling affects displayed precision. Do not claim certified timing accuracy. |
| `/tasbih-counter/` | Count dhikr or tasbih repetitions | tasbih counter online; digital tasbeeh counter; dhikr counter; zikr counter; 33 or 99 count | Explain device-local persistence, target behavior and that the tool does not listen to recitation. |

## 4. Implementation rules

1. **Intent first:** Every page must answer the task its calculator actually performs. Use the user's likely wording naturally in the H1, opening explanation, relevant subheadings and examples only where it improves clarity.
2. **One canonical page per intent:** Strengthen existing pages instead of creating doorway pages or near-duplicate keyword URLs.
3. **No keyword stuffing:** Do not repeat variants in hidden text, footer blocks, title lists or boilerplate. A phrase belongs only where it describes a real supported use case.
4. **Answer adjacent questions accurately:** Explain differences such as percentage change vs percentage difference, markup vs margin, elapsed vs inclusive days, and nominal rate vs APY. These distinctions improve semantic clarity.
5. **Examples must be reproducible:** Check every arithmetic example against the stated formula. Label currency examples as illustrative; do not imply live rates.
6. **Internal links must be contextual:** Link to a related tool when it solves the next logical task. Do not add sitewide lists of keyword anchors.
7. **Localization:** Keep English and Urdu pages aligned with the same actual functionality. Roman Urdu phrases may be used where they help Urdu-speaking visitors; do not add machine-translated language pages or index unreviewed language hubs to chase MUM.
8. **Metadata stability:** Do not mass-rewrite titles/descriptions on the basis of three days of sparse impressions. Use a 90-day query/page export and page-level CTR/position patterns first.
9. **No unsupported ranking tactics:** Do not add special “BERT” or “MUM” schema, keyword density targets, fake expertise, fabricated reviews, or claims that an AI model prefers a page.
10. **Preserve product contracts:** Do not change formulas, inputs, result IDs, buttons, calculator UI, CSS, canonical/hreflang, robots, sitemap or ad/consent behavior as part of a copy-only semantic pass.

## 5. Recommended execution order

1. Obtain a 90-day Search Console export for the currently configured Search Console property; verify its exact hostname in GSC before exporting, including Queries and Pages, with clicks, impressions, CTR and average position.
2. Group observed queries by existing canonical page and classify each as exact match, partial match, irrelevant or unsupported.
3. Prioritize only pages with meaningful impressions and a clear query-to-page mismatch. Treat one-off or nonsensical query strings as noise until repeated.
4. For each selected page, make the smallest useful source-generator change, add a focused regression assertion, run the complete build, and inspect generated HTML for duplication, metadata alignment, canonical/hreflang preservation and formula accuracy.
5. Recheck Search Console after enough time and impressions accrue. Do not promise rankings or AdSense approval from a content change.

## 6. Current decision

**No additional keyword copy has been inserted into production source in this change.** Repository inspection shows that many of the high-value intent clusters above are already covered by the existing generator content and regression contracts. Repeating those phrases would add duplication rather than useful coverage. The next defensible content edits depend on a 90-day Search Console query export; without it, broad title churn or mass keyword insertion would be guesswork.

This file is an editorial implementation map. It does not claim that Google uses MUM as a general ranking system, that the site has received a ranking boost, or that AdSense approval is assured.
