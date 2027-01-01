# Content, GEO and AdSense improvement plan

**Scope:** follow-on to PR #411 and PR #415, both merged to current `main` on 8 December 2026. This document covers page usefulness, search intent, content gaps, entity/schema quality and publisher readiness. Current repository baseline for this reapplication: `main` at `1ec3484e496603136ef460768f574b015e67bc35`.

**Evidence boundary:** PR #411's production crawl is a historical technical baseline; PR #415's Years-to-Days content update is now in production. The latest PR-specific build and crawl checks are recorded in the relevant PRs. This review does not include live Search Console query data, keyword volumes, ranking positions, backlink metrics, analytics engagement or direct AI-engine response testing. Do not invent those metrics or claim an AdSense approval outcome.

## Competitor set and evidence

The tracked comparison set is Calculator.net, Omni Calculator, CalculatorSoup, GigaCalculator and math.tools. The ordering below reflects the strength of the percentage-calculator evidence inspected in this review, not measured traffic, domain authority or market share.

Observed content evidence this review:
- **Calculator.net percentage calculator:** covers percentage-of, reverse/whole, percentage difference and percentage change. Its visible guide explains the multiplier method and works through **500 × (1 + 0.1) = 550** and **500 × (1 − 0.1) = 450**. Source: https://www.calculator.net/percent-calculator.html
- **Omni Calculator percentage calculator:** exposes percentage-of, share, reverse/whole and increase/decrease calculations, plus step-by-step guidance and editorial process context. Source: https://www.omnicalculator.com/math/percentage
- **CalculatorSoup percentage calculator:** covers several percentage problem forms, step-by-step examples, reverse percentage calculations and a dedicated percentage/decimal/fraction conversion explanation. Source: https://www.calculatorsoup.com/calculators/math/percentage.php
- **math.tools:** the exact `math.tools` domain and its percentage guide could not be retrieved in this review. Do not treat similarly named `maths.tools` or third-party directory pages as evidence about `math.tools`. The link in the source list is an unverified lead only. This competitor is NOT VERIFIED.
- **CalculatorSoup BMI calculator:** explains metric and imperial formulas, gives worked examples, and distinguishes adult BMI from child/teen BMI-for-age interpretation. Source: https://www.calculatorsoup.com/calculators/health/bmi-calculator.php
- **GigaCalculator percentage feature summary:** a third-party directory describes six percentage modes, worked examples and percentage-points explanations. This is secondary evidence, not a verified first-party crawl of GigaCalculator. Source: https://utilitycache.com/tools/gigacalculator-percentage-calculator
- **CalculateAll current math hub:** already describes percentage, percentage difference, ratios, fractions and worked arithmetic. Source: https://calculators.malikadeelbhatti.workers.dev/math/

No competitor domain-rating, backlink, search-volume or keyword-difficulty comparison is asserted. Obtain those from connected Ahrefs/Semrush data or Search Console before using numerical opportunity estimates.

## Current official Google guidance (checked 8 December 2026)

- **Search Essentials and people-first content:** publish useful, original material for visitors; keep crawlability, accurate titles, clear navigation and accessible page content. E-E-A-T is a quality concept, not a standalone score or a guaranteed ranking factor.
- **Who / How / Why:** make authorship and site ownership clear, describe how formulas and examples are checked, and explain the purpose and limitations of each tool. Do not invent credentials, reviewers, first-hand experience or independent audits.
- **Spam policies:** avoid scaled low-value pages, doorway-like near-duplicates, query-stuffed boilerplate and content created primarily to manipulate rankings. Similar calculator routes need distinct functionality or meaningful information, not just rewritten text.
- **AI features / GEO:** Google's AI optimization guide says core SEO practices remain relevant for AI Overviews and AI Mode. Google Search ignores `llms.txt` and other special AI text files, which neither help nor harm Google Search visibility or rankings; keep them only if another service uses them. No special schema.org markup is required for generative AI search. Structured data should still describe visible page content accurately for eligible Search features, but valid markup does not guarantee display, citations or rankings. Google discontinued FAQ rich results in general Search on 7 May 2026, so FAQPage markup should only describe useful visible FAQs, not be added to promise a rich result.
- **Core Web Vitals:** Google's current good thresholds are LCP at or below 2.5 seconds, INP below 200 milliseconds and CLS below 0.1. Assess field data at the 75th percentile and segment mobile/desktop. Lighthouse lab results are diagnostics, not a substitute for CrUX or Search Console field data.
- **AdSense / publisher policies:** the official program policies prohibit ads on non-content-based pages, pages published primarily to show ads, and screens where private communication is the primary focus. Ads must not imitate navigation or controls or encourage accidental clicks. Site review also expects original, useful publisher content; low-value and repetitive pages remain an approval risk. Account-level approval is a separate review.
- **Consent:** where personalized advertising is served to users in the EEA, UK or Switzerland, Google requires a Google-certified CMP integrated with the IAB TCF. The site's current source deliberately keeps ad serving disabled until the required consent integration and signals are verified.
- **Sensitive calculator inputs:** Google Publisher Policies restrict personalized advertising based on sensitive information, including health or medical history, negative financial status and religious beliefs. Treat BMI/calorie inputs, debt or asset values and Zakat-related usage as potentially sensitive. Do not pass raw calculator inputs into ad requests, remarketing lists or personalized audience signals. Keep calculation values client-side and ensure analytics events do not transmit them.

Official references:
- Search Essentials: https://developers.google.com/search/docs/essentials
- Google Search documentation updates: https://developers.google.com/search/updates
- Creating helpful, reliable, people-first content: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Google Search spam policies: https://developers.google.com/search/docs/essentials/spam-policies
- Google's AI optimization guide: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Structured data general guidelines: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Core Web Vitals: https://developers.google.com/search/docs/appearance/core-web-vitals
- AdSense Program policies: https://support.google.com/publisherpolicies/answer/48182?hl=en
- Google Publisher Policies and Restrictions: https://support.google.com/adsense/answer/10008391
- Current consolidated Google Publisher Policies: https://support.google.com/publisherpolicies/answer/10502938
- AdSense ad placement policies: https://support.google.com/adsense/answer/1346295
- More ads or paid promotional material than publisher-content: https://support.google.com/adsense/answer/2660562
- AdSense site readiness: https://support.google.com/adsense/answer/7299563
- AdSense eligibility: https://support.google.com/adsense/answer/9724
- Google-certified CMP requirement: https://support.google.com/adsense/answer/13554116

## Prioritized content and keyword gaps

| Priority | Existing page | Search-intent cluster | Evidence-based gap / counter-move |
|---|---|---|---|
| P1 | /percentage-calculator/ | percent to decimal, percent to fraction, decimal to percent, fraction to percent | Competitor CalculatorSoup explicitly explains all four conversions. Add a concise worked conversion guide to the existing canonical page. Do not create another thin URL or change calculator modes in this PR. |
| P1 | /percentage-calculator/ | increase a number by a percentage, decrease a number by a percentage | Calculator.net and Omni expose this as a distinct calculation intent and show the multiplier formula. PR #420 adds a worked formula explanation only; it does not add or change a calculator mode, input, result or UI. |
| P2 | /percentage-calculator/ | mental math percentage shortcuts, x% of y = y% of x | PR #420 adds this as an original teaching note derived from the commutativity of multiplication. It is not presented as a verified competitor feature and does not change the calculator interface. |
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

1. PR #420 adds three user-facing percentage guide sections to the existing /percentage-calculator/ generated page: percent/decimal/fraction conversion, fixed-rate percentage increase/decrease with worked values, and the x% of y = y% of x mental-math shortcut. The conversion examples include **18% = 0.18 = 9/50** and **37.5% = 0.375 = 3/8**. The meta description now reflects the conversion intent: “Calculate percentages, marks and percentage change. Convert percentages to decimals or fractions with clear formulas and worked examples.”
2. PR #420 links the six generated extra-calculator WebPage and BreadcrumbList entities using stable `@id` values, publisher and website relationships, and a breadcrumb reference from the page entity. It also updates the visible Percentage Calculator last-updated date and its WebPage `dateModified` to **2026-12-08**, matching the substantive content change.
3. `dateModified` is emitted only when the source has a verified page-specific update date. The Percentage Calculator uses the verified 2026-12-08 date, matching the substantive content update in this branch.
4. The SEO finalizer removes WebApplication nodes from non-priority extra pages because there is no public app-review evidence to support SoftwareApplication rich-result eligibility there. The four approved priority tools retain truthful WebApplication markup without fabricated ratings or reviews. Extra pages retain WebPage, BreadcrumbList and visible-content-matched FAQ schema.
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
| Contact | Pending PR #418 proposes aligning the Contact page with the Privacy Policy: calculator inputs are processed in the browser, Cloudflare may process standard request logs, and voluntary email messages are processed by the maintainer and the sender's email provider. The page retains six reproducibility details, response-time expectations and sensitive-data warnings. | Email delivery and ongoing inbox monitoring remain NOT VERIFIED; send a test message and confirm it is received. |
| Privacy Policy | Existing source describes browser-side calculator inputs, Tasbih/theme localStorage, Cloudflare request logs, no first-party analytics, no active AdSense script or ad units, no active CMP, and the certified-CMP/TCF prerequisite before regional ad requests. | Compare every statement against current Cloudflare runtime, scripts and third-party integrations before applying or enabling ads. |
| Terms | Existing source identifies the project operator, avoids claiming professional credentials or legal review, explains calculator limitations and states that advertising is not currently displayed. | Confirm the rendered page and legal wording remain appropriate for the jurisdictions in which the site operates. |

Pending PR #418 proposes generated-page regression checks for About, Contact, Privacy and Terms: one H1, one self-canonical, indexable robots policy, and shared footer links to all four pages. It also checks that Contact and Privacy describe hosting logs and browser-side calculator processing consistently. These checks are not part of main until PR #418 is approved and merged. Source/build checks do not verify email delivery, live inbox monitoring, or the legal adequacy of the policy wording in every jurisdiction.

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

## Verification evidence and boundaries

- Historical repository baseline (2026-11): `main` at `b0e54cd33c3507cad98cb74e45539fc72961d1bf`; the production host at that time was previous hosting provider. Current hosting is Cloudflare Workers.
- PR #422 passed all 11 GitHub check-runs. Its built output reported 43 indexable pages, 5 noindex pages, 43 sitemap URLs, 48 generated HTML pages and 268 JSON-LD blocks.
- Lighthouse 12.8.2 reported SEO 100/100 for the homepage, BMI, Zakat, calorie and Years-to-Days pages. The mobile 404 scored 97/100 performance and 100/100 accessibility. Its SEO score was 63/100, expected for the intentionally noindex recovery page.
- The scoped 10-page Lighthouse SEO audit passed. The only expected crawlability findings were on intentionally noindex language hubs. The Lighthouse network-requests audit was unavailable in that build, so the workflow used a Playwright comparison of third-party requests on the 404 and homepage as an alternative.
- No fresh Search Console export, keyword-volume dataset, ranking report, backlink analysis, analytics engagement report or AI-engine response test was retrieved. Treat query clusters and competitor opportunities above as hypotheses, not measured demand. Google's current AI optimization guide recommends using the Generative AI performance report in Search Console to monitor AI-feature visibility when it is available for the property; that report was not accessed in this review. It also cautions that third-party tools do not have access to Google's internal ranking or AI systems.
- No AdSense account or Policy Center review was accessed. Automated publisher-policy checks do not guarantee account approval.
- Direct manual inspection of SSO-protected previous hosting provider previews was not available. The CI browser and viewport tests ran against the local built output. The production crawl check passed.

## Sources

- Google AdSense: site readiness — https://support.google.com/adsense/answer/7299563
- Google AdSense: common approval issues — https://support.google.com/adsense/answer/81904
- Google AdSense: eligibility — https://support.google.com/adsense/answer/9724
- Google AdSense: site review and activation — https://support.google.com/adsense/answer/7584263
- Google Search Central: structured-data policies — https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Calculator.net percentage calculator — https://www.calculator.net/percent-calculator.html
- Omni Calculator percentage calculator — https://www.omnicalculator.com/math/percentage
- CalculatorSoup percentage examples — https://www.calculatorsoup.com/calculators/math/percentage.php
- Math Tools percentage guide (NOT VERIFIED in this review; unverified lead only) — https://math.tools/blog/how-to-calculate-a-percentage
- CalculatorSoup BMI examples — https://www.calculatorsoup.com/calculators/health/bmi-calculator.php
- OpenStax percentage applications — https://openstax.org/books/prealgebra-2e/pages/6-2-solve-general-applications-of-percent
- Investor.gov compound-interest education — https://www.investor.gov/additional-resources/information/youth/teachers-classroom-resources/what-compound-interest