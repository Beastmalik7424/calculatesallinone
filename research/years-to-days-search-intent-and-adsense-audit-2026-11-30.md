# Years to Days Calculator: search-intent and AdSense readiness audit

- Audit date: 2026-11-30
- Target: https://calculateallinone.vercel.app/years-to-days-calculator/
- Production baseline before this PR: b195f4aab248c54068e2d515117be3a3069aa92a
- Scope: content, metadata and reference-data only. Calculator UI, DOM structure, inputs, formulas, button/result behavior, CSS, URL, canonical, hreflang and navigation are protected.

## Search Console evidence

Connected Search Console data is available only for 2026-11-24 through 2026-11-26 on the current connector tier:
- 126 impressions
- 0 clicks
- 0.00% CTR
- average position 52.62
- no previous-period comparison available

Observed queries include:
- 1 year to days
- 2.5 years in days
- 6 years in days
- how many days are in 17 years
- how many days are in 18 years
- how many days are in 21 years
- how many days are in 23 years
- how many days are in 80 years
- 4745 days to years

These are low-volume, short-window observations. They are not long-term rankings, search-volume estimates or evidence of trend direction. Google autocomplete returned suggestion strings, but no volume or trend values were available.

## Changes implemented

1. Added 1, 2.5, 6 and 17 years to the compact reference table because those exact year values appear in the observed GSC query set. The 2.5-year example is also present in the expanded reference, which now contains 65 rows.
2. Added a visible answer immediately after the existing calculator for the query “How many days in 5 years?” It gives the 365-day, 365.25-day and 365.2425-day answers and a 10-year Gregorian-average example.
3. Added a natural explanation that the existing form also works as a days-to-years calculator.
4. Shortened the meta description to 150 characters while retaining the primary query family, both directions and the three day-per-year conventions.
5. Added the GSC-observed 4,745-days-to-years query to the compact reverse-conversion reference and the visible answer, with results for all three year conventions.
6. Updated the verified content date to 2026-11-30.

No new controls, pages, CSS, layout containers, calculator formulas, result logic or URL changes were made. The generated public directory is not edited manually.

## Calculation fixtures

- 1 year: 365 / 365.25 / 365.2425 days
- 2.5 years: 912.5 / 913.125 / 913.10625 days
- 6 years: 2,190 / 2,191.5 / 2,191.455 days
- 17 years: 6,205 / 6,209.25 / 6,209.1225 days
- 5 years: 1,825 / 1,826.25 / 1,826.2125 days
- 10 years (Gregorian average): 3,652.425 days

Each fixture is checked with Decimal arithmetic against its stated factor. Exact calendar spans remain start-date dependent and are not conflated with fixed averages.

## Competitor benchmark

Current public search results and page reviews show these competing approaches:
- DQYDJ: two-way converter, 365/365.25 toggle, short common-year table and reverse examples. https://dqydj.com/years-to-days-calculator/
- Calculator Junction: Gregorian 365.2425 method, bidirectional conversion, formula, unit breakdown and date-calculator distinction. https://calculatorjunction.com/time-unit-converter/years-to-days
- Days.to: simple 365.25 converter and a broad conversion table. https://days.to/convert/years-to-days
- OmniCalc: instant 365.25 conversion, worked 5-year example and reference table. https://www.omnicalc.ge/en/convert/time/year-to-day
- pGento: Gregorian 365.2425 converter, reverse direction, quick examples and visible maintainer information. https://pgento.com/convert-years-to-days

This is a feature comparison from public pages and a search sample, not a verified fixed top-five ranking across all countries, devices or users. Earlier feature benchmarking also reviewed Calculator.net, CalculatorSoup, GigaCalculator and Math Tools. The target page's differentiation remains its selectable 365, 365.25 and 365.2425 methods, exact Gregorian anniversary mode, reverse conversion and explicit leap-day boundary explanations.

## Live analyzer evidence and caveats

- Page fetch: HTTP 200.
- Page-level crawler: one H1, one form, 76 KB HTML, viewport declaration present. Eight checks passed, one warning and one fail in a generic landing-page checklist.
- The generic checklist failed to recognize the calculator's existing “Convert Years” action as a CTA. This is not treated as a reason to alter the calculator button.
- The same checklist flagged the first image as lazy-loaded. The image is a small external launch badge, not a hero/LCP image; no change is made without measured performance evidence.
- AI crawler access check: Googlebot, OAI-SearchBot, GPTBot, ClaudeBot and PerplexityBot returned HTTP 200; robots.txt allows the page. The test is from the analyzer's network and does not prove every production crawler IP path.
- Quick AI visibility audit: score 46, provisional ceiling 63/100, 182 of 287 checks verified, 105 not run. It is not a complete page-quality score or a Google ranking metric. Some flags were broad site/entity/CRO checks or did not recognize calculator-specific UI. Only the directly relevant missing query wording and question-heading observations were used to shape the visible answer.
- Search snippet analyzer estimated that the 159-character description could truncate. The revised description is exactly 150 characters.

## AdSense readiness boundary

Google's own AdSense preparation guidance emphasizes original, useful content, clear navigation and a fully launched site:
https://support.google.com/adsense/answer/7299563

Google's disapproval guidance specifically identifies thin/low-value content, incomplete pages and difficult navigation:
https://support.google.com/adsense/answer/81904

The repository's site-wide policy safeguards keep ad serving disabled unless the real publisher/client, slot and verified consent integration settings are present. The existing policy test also checks site-wide ad placement safeguards and ads.txt formatting. This PR does not enable ads, invent an account approval, add ad units or claim that the AdSense account is approved.

A Google-certified TCF CMP is required when serving personalized ads to users in the EEA, UK and Switzerland:
https://support.google.com/adsense/answer/13554116

That CMP requirement is an ad-serving consent requirement for those regions, not proof or a guarantee of AdSense account approval. Any actual CMP must be selected and configured against the publisher's account and traffic.

## Verification gates

- Run the complete repository CI and browser test suite.
- Verify exact generated meta title/description, canonical, schema and sitemap.
- Verify the calculator form, fields, button, result and DOM order at mobile and desktop sizes.
- Re-run deterministic conversion and reverse-conversion tests.
- Re-run site-wide AdSense policy tests and confirm ads remain disabled.
- Verify the production page after deployment. Do not claim a live browser test if only a static HTTP fetch was performed.

## Outcome boundary

The changes target the observed search-intent gaps without changing the calculator interface. They do not guarantee first-page ranking, traffic growth, rich results or AdSense approval. Those outcomes require ongoing Search Console monitoring, Google's own review and sustained competitive authority.
