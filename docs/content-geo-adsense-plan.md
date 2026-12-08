# Content, GEO and AdSense improvement plan

**Scope:** follow-on to PR #411. PR #411 owns repeatable technical crawling. This document covers page usefulness, search intent, content gaps, entity/schema quality and publisher readiness only.

**Evidence boundary:** the current PR #411 production crawl is the technical baseline. It does not include Search Console query data, keyword volumes, ranking positions, backlink metrics, analytics engagement or direct AI-engine response testing. Do not invent those metrics or claim an AdSense approval outcome.

## Competitor set and evidence

The tracked comparison set is Calculator.net, Omni Calculator, CalculatorSoup, GigaCalculator and math.tools. The ordering below reflects the strength of the percentage-calculator evidence inspected in this review, not measured traffic, domain authority or market share.

Observed content evidence this review:
- **Calculator.net percentage calculator:** covers percentage-of, reverse/whole, percentage difference and increase/decrease calculations, with formula explanations. Source: https://www.calculator.net/percent-calculator.html
- **Omni Calculator percentage calculator:** exposes percentage-of, share, reverse/whole and increase/decrease calculations, plus step-by-step guidance and editorial process context. Source: https://www.omnicalculator.com/math/percentage
- **CalculatorSoup percentage calculator:** covers several percentage problem forms, step-by-step examples, reverse percentage calculations and a dedicated percentage/decimal/fraction conversion explanation. Source: https://www.calculatorsoup.com/calculators/math/percentage.php
- **Math Tools percentage guide:** includes the mental-math identity x% of y = y% of x, percent/decimal conversions and examples for finding the part, percent and whole. Source: https://math.tools/blog/how-to-calculate-a-percentage
- **CalculatorSoup BMI calculator:** explains metric and imperial formulas, gives worked examples, and distinguishes adult BMI from child/teen BMI-for-age interpretation. Source: https://www.calculatorsoup.com/calculators/health/bmi-calculator.php
- **GigaCalculator percentage feature summary:** a third-party directory describes six percentage modes, worked examples and percentage-points explanations. This is secondary evidence, not a verified first-party crawl of GigaCalculator. Source: https://utilitycache.com/tools/gigacalculator-percentage-calculator
- **CalculateAll current math hub:** already describes percentage, percentage difference, ratios, fractions and worked arithmetic. Source: https://calculateallinone.vercel.app/math/

No competitor domain-rating, backlink, search-volume or keyword-difficulty comparison is asserted. Obtain those from connected Ahrefs/Semrush data or Search Console before using numerical opportunity estimates.

## Prioritized content and keyword gaps

| Priority | Existing page | Search-intent cluster | Evidence-based gap / counter-move |
|---|---|---|---|
| P1 | /percentage-calculator/ | percent to decimal, percent to fraction, decimal to percent, fraction to percent | Competitor CalculatorSoup explicitly explains all four conversions. Add a concise worked conversion guide to the existing canonical page. Do not create another thin URL or change calculator modes in this PR. |
| P1 | /percentage-calculator/ | increase a number by a percentage, decrease a number by a percentage | Calculator.net and Omni expose this as a separate calculation intent. This branch now explains the formula and worked example, but does not add a calculator mode. CalculateAll currently has four modes (of, share, change, whole); a dedicated mode needs a separately reviewed UI/logic change. |
| P2 | /percentage-calculator/ | mental math percentage shortcuts, x% of y = y% of x | Math Tools publishes the useful identity and mental calculation examples. This branch adds a concise worked shortcut without changing the calculator interface. |
| P2 | /percentage-calculator/ | marks percentage, percentage share, percentage change, find the whole | Retain the existing four calculation modes and marks examples. Improve snippets only if Search Console shows impressions for a specific missing question or poor CTR. |
| P2 | /fraction-calculator/ | add/subtract fractions, improper fractions, simplify fractions | Preserve exact-arithmetic explanations. A mixed-number display or decimal input is a product feature gap, not a content-only fix. Do not imply the current calculator supports either. |
| P2 | /ratio-calculator/ | simplify ratio, three-term ratio, solve proportion, scale ratio, split total in ratio | Keep the current clear mode limitations. A dedicated total-allocation mode would require separately specified UI and tested logic; do not describe it as supported now. |
| P3 | /date-calculator/ | days between dates, inclusive days, elapsed days, business days | Explain the distinction and current limitations. Business-day calculation needs holiday calendars and jurisdiction selection, so treat it as a future product feature, not a copy-only change. |
| P3 | /bmi-calculator/ | adult BMI formula, imperial BMI, South Asian BMI thresholds | Maintain the adult-only scope and clinical caveats. Do not copy competitor child-percentile features unless the product is deliberately expanded and clinically reviewed. |
| P3 | /compound-interest-calculator/ | compound interest formula, monthly compounding, simple vs compound interest | Preserve nominal-rate/APY distinction, no-deposit assumption and fees/tax/inflation limitations. Use Investor.gov as the primary educational reference. |

### Suggested query clusters to validate in Search Console

- percentage to fraction, percent to decimal, decimal to percentage, fraction to percent
- percentage of a number, what percentage is X of Y, find the whole from a percentage
- increase a number by a percentage, decrease a number by a percentage, percent of percent
- mental math percentage shortcuts, x percent of y equals y percent of x
- percentage change calculator, percentage difference vs percentage change, percentage points vs percent
- ratio simplifier, three term ratio calculator, solve proportion calculator
- days between dates, inclusive date calculator, elapsed days calculator, business days calculator
- compound interest monthly calculator, compound interest formula, nominal rate vs APY

These are intent hypotheses, not measured search-volume claims.

## Implemented in this branch

1. Added three user-facing percentage guide sections to the existing /percentage-calculator/ generated page: percent/decimal/fraction conversion, fixed-rate percentage increase/decrease with worked values, and the x% of y = y% of x mental-math shortcut. The conversion examples include **18% = 0.18 = 9/50** and **37.5% = 0.375 = 3/8**. The meta description now reflects the conversion intent: “Calculate percentages, marks and percentage change. Convert percentages to decimals or fractions with clear formulas and worked examples.”
2. Improved JSON-LD relationships on the six extra calculator pages: stable WebPage and BreadcrumbList @id values, publisher and website relationships, and a breadcrumb reference from the page entity.
3. dateModified is emitted only when the source has a verified page-specific update date. The percentage page uses the existing verified 2026-11-26 date.
4. Removed the throwaway WebApplication node from the extra-page generator. The finalizer already removed these nodes because the site has no genuine public app-review evidence for SoftwareApplication rich-result eligibility. The final pages retain WebPage, BreadcrumbList and visible-content-matched FAQ schema.
5. Added regression assertions for the new copy and JSON-LD graph relationships.

## Meta title and description policy

The existing metadata pipeline already enforces unique titles/descriptions, canonical URLs, OG/Twitter alignment and page-specific limits. PR #411's audit reported metadata coverage across all 48 discovered pages. Therefore this branch does not mass-rewrite metadata or risk title churn without Search Console evidence.

For /percentage-calculator/, keep the existing title intent around **Percentage Calculator: What Is X% of Y?**. The description has been updated to match the newly added conversion guide. Further snippet changes should wait for GSC evidence of a query mismatch or poor CTR.

The applied description is: “Calculate percentages, marks and percentage change. Convert percentages to decimals or fractions with clear formulas and worked examples.” The existing build checks enforce the page-specific description length and social metadata alignment. The verified dateModified value was not changed merely because the snippet was edited.

## GEO / AEO editorial rules

- Start each guide section with a direct answer, then show the formula and a fully worked example.
- Keep each section independently understandable. Avoid artificial keyword repetition and generic “AI optimized” filler.
- Add named authoritative sources beside claims they support. Never invent quotations, statistics, authors, reviewers, credentials or citations.
- Keep source dates and jurisdiction limits visible for policy-sensitive information (for example, the Pakistan bank Zakat deduction threshold is year-specific).
- Keep calculator result logic, units and guide text consistent. A guide must not imply a feature the calculator does not implement.
- Do not claim that schema or llms.txt guarantees AI citations. The latter is optional for non-Google AI crawlers; Google says it is not required for AI Overviews/AI Mode.
- Measure ChatGPT, Gemini, Perplexity and other AI visibility by recording actual prompts, dates, exact responses and cited URLs. A public-signal proxy must be labelled as a proxy, not a direct model measurement.

## JSON-LD rules

- Keep the main page entity a WebPage with canonical URL, stable @id, name, description, language, publisher, website relationship, breadcrumb relationship and citations where supported.
- Keep BreadcrumbList positions and URLs identical to the visible breadcrumb.
- Keep FAQ questions and answers identical to visible page content. FAQ markup is not a promise of Google FAQ rich results.
- Do not add AggregateRating, Review, author credentials, unsupported SoftwareApplication/WebApplication rich-result claims or invented dateModified.
- Validate generated JSON-LD with Google's Rich Results Test and Schema.org validator. Syntax validity does not guarantee rich-result display or ranking.

## AdSense readiness checklist

Google's own guidance emphasizes unique, original, useful content, clear navigation and a good user experience. Approval is a site-level review and cannot be guaranteed by a checklist.

### Required trust and policy pages

- [ ] **About:** identify the site and maintainer truthfully; explain the site's purpose, tool scope, editorial/verification approach and limits. Do not imply professional credentials that are not held.
- [ ] **Contact:** show a working contact method; explain what information helps reproduce an error; set realistic response expectations; warn users not to send sensitive data.
- [ ] **Privacy Policy:** accurately describe browser-processed calculator inputs, local storage, hosting logs, cookies, analytics and advertising. State the actual current ad/CMP state. Update it before enabling any new third-party ad or analytics script.
- [ ] **Terms:** explain permitted use, calculation limitations, availability, intellectual property and appropriate professional-advice disclaimers. Avoid claiming legal review or rights that do not exist.
- [ ] Keep these pages reachable from the global footer and test their links from calculator pages.
- [ ] Ensure the contact email is monitored and the About/Privacy/Terms statements match the actual live implementation.

### Current trust-page source review

| Page | Current source evidence | Remaining verification |
|---|---|---|
| About | The existing page identifies the maintainer, discloses that no regulated professional qualification is claimed, explains representative automated checks and their limits, and gives a reproducible correction-report path. | Review the rendered page for clarity and confirm the maintainer details remain accurate. |
| Contact | Existing copy provides the contact email, six details needed to reproduce a calculation issue, response-time expectations, sensitive-data warnings and links to related policy pages. | Email delivery and ongoing inbox monitoring cannot be proven from repository source; send a test message and confirm it is received. |
| Privacy Policy | Existing source describes browser-side calculator inputs, Tasbih/theme localStorage, Vercel request logs, no first-party analytics, no active AdSense script or ad units, no active CMP, and the certified-CMP/TCF prerequisite before regional ad requests. | Compare every statement against current Vercel runtime, scripts and third-party integrations before applying or enabling ads. |
| Terms | Existing source identifies the project operator, avoids claiming professional credentials or legal review, explains calculator limitations and states that advertising is not currently displayed. | Confirm the rendered page and legal wording remain appropriate for the jurisdictions in which the site operates. |

The current build checks require the About, Contact, Privacy and Terms footer links on four priority calculator pages. This is not proof that every page footer is correct; check the complete site in the preview.

### Content and user-experience readiness

- [ ] Every indexable calculator has a distinct purpose, a useful lead, accurate formula/method, worked example, limitations and relevant FAQs.
- [ ] Remove placeholder, duplicated, spun or unsubstantiated text. Do not publish pages solely to target near-duplicate keywords.
- [ ] Check the full site for broken navigation, empty pages, unfinished tools and misleading ads or buttons.
- [ ] Keep ads away from calculator inputs, calculate/reset buttons, result content and navigation. Never encourage accidental clicks.
- [ ] Keep ad serving disabled until account approval, the correct ad-unit configuration and any required certified consent-management integration are verified.
- [ ] Keep ads.txt accurate for the actual publisher account and verify it returns HTTP 200.
- [ ] Check Google Publisher Policies and AdSense Program Policies immediately before applying. Policy and consent requirements can change.
- [ ] Submit only after the whole site is complete, accessible and consistent with the actual privacy/ad implementation.

### Consent and current implementation

The current source deliberately fails closed: AdSense ad units remain disabled because no certified CMP/TCF runtime is integrated. Do not flip environment flags to enable ads. First select and integrate an appropriate Google-certified CMP, verify consent signals for affected regions, update the privacy disclosures and run the consent/ad-request tests. Then complete the AdSense site review. The AdSense review process can take days and sometimes 2–4 weeks; an automated build cannot approve the site.

## Sources

- Google AdSense: site readiness — https://support.google.com/adsense/answer/7299563
- Google AdSense: common approval issues — https://support.google.com/adsense/answer/81904
- Google AdSense: eligibility — https://support.google.com/adsense/answer/9724
- Google AdSense: site review and activation — https://support.google.com/adsense/answer/7584263
- Google Search Central: structured-data policies — https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Calculator.net percentage calculator — https://www.calculator.net/percent-calculator.html
- Omni Calculator percentage calculator — https://www.omnicalculator.com/math/percentage
- CalculatorSoup percentage examples — https://www.calculatorsoup.com/calculators/math/percentage.php
- Math Tools percentage guide — https://math.tools/blog/how-to-calculate-a-percentage
- CalculatorSoup BMI examples — https://www.calculatorsoup.com/calculators/health/bmi-calculator.php
- OpenStax percentage applications — https://openstax.org/books/prealgebra-2e/pages/6-2-solve-general-applications-of-percent
- Investor.gov compound-interest education — https://www.investor.gov/additional-resources/information/youth/teachers-classroom-resources/what-compound-interest
