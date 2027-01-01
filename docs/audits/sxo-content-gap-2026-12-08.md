# SXO, content-gap and trust review — 8 December 2026

## Scope

This follow-on review starts from PR #411's head and does not repeat its technical crawl. PR #411's production baseline already recorded 48/48 discovered URLs returning HTTP 200, 43 indexable pages, five intentionally noindex locale home hubs, valid extracted metadata and JSON-LD, and no high-severity crawl issue.

This review focuses on query intent, helpful content, competitor feature gaps, entity clarity and publisher-policy readiness. It does not claim a Google ranking, traffic increase, AI citation, AdSense approval or guaranteed policy outcome.

## Evidence-led priority

The most specific available first-party evidence for the Years-to-Days page is the Search Console snapshot from 24–26 November 2026:

- 126 impressions, 0 clicks, 0.00% CTR and average position 52.62.
- Returned query rows included questions about 2, 3, 5, 10, 12, 19 and 30 years, plus the reverse query `4745 days to years`.
- This is a three-day reporting window, not a 28-day or lifetime trend. Search Console can omit low-volume queries for privacy.
- Google autocomplete returned query suggestions only. No search volume, CPC, difficulty or trend is inferred from suggestion strings.

Existing coverage was already substantial: three fixed-year conventions (365, 365.25 and 365.2425), exact Gregorian anniversary mode, leap-year explanations, a 65-value reference table, reverse conversion, worked examples and related calculator links.

### Changes made

1. Added dedicated visible FAQ answers for the observed 2-year, 3-year and 12-year questions. Each answer distinguishes the 365-day, Julian-average and Gregorian-average results and states that exact calendar intervals depend on the start date and leap days crossed.
2. Added regression checks for the visible FAQ questions, their FAQPage JSON-LD answers and the exact arithmetic.
3. Improved the truthful WebApplication entity with a stable page-specific `@id`, `isAccessibleForFree: true`, `mainEntityOfPage` and a four-item `featureList` that describes capabilities already visible in the calculator.
4. Updated the visible page freshness date and verified `dateModified` to 8 December 2026 because substantive content changed.

No ratings, testimonials, professional endorsements or unsupported accuracy claims were added.

## Competitor comparison

The named competitor set is used as a product/content benchmark, not a claimed Google ranking order:

| Competitor | Relevant observed strength | Response |
|---|---|---|
| Calculator.net | Date calculations and calendar arithmetic | Keep fixed-duration conversion distinct from exact anniversary/date calculations |
| Omni Calculator | Broad time-unit conversion and explanatory examples | Preserve selectable year conventions and explain that averages are not exact date spans |
| CalculatorSoup | Date difference, business-day and leap-year handling | Do not mislabel this page as a business-day or holiday calculator |
| GigaCalculator | Date spans, leap years, working days and birthday calculations | Keep age/date-difference journeys in their dedicated calculators |
| Math.tools | Broad year-to-day and reverse-conversion reference tables | Retain the 65-value compact/expanded table and explicit convention labels rather than adding a very large repetitive table without evidence of user benefit |

The existing page already differentiates itself with selectable year conventions and exact Gregorian anniversary counting. No competitor feature was copied where it would create a separate intent or require new controls.

## UX and calculator safety

The calculator's form, controls, initial value, result placement, formulas, JavaScript, CSS and page structure were not changed. Existing first-screen and calculator-order regression tests remain in place. The additional work is explanatory content and structured metadata only.

The new FAQ content sits in the existing FAQ section. It does not add new URLs, query-string pages or thin keyword variants.

## E-E-A-T and trust pages

The existing source includes About, Contact, Privacy, Terms, Editorial Policy and Methodology pages. Existing content identifies the independent maintainer and correction route, explains browser-side calculation behavior and limitations, and explicitly avoids claiming expert review that has not occurred. These pages were preserved rather than rewritten without a demonstrated content defect.

The existing AdSense policy test checks, among other things, that:
- About, Contact, Privacy and Terms links remain in the priority calculator footers.
- Contact details and the current inactive-ad state are disclosed.
- The privacy and affiliate disclosures do not claim that AdSense ads or a certified consent platform are already active.
- Ad-serving code remains disabled until the certified CMP/TCF integration is actually implemented and verified.
- The four designated calculator pages retain original explanatory content outside the calculator form and do not invent ratings or reviews.

A source-level test cannot verify account-side AdSense status, publisher review decisions, consent-platform certification or regional legal compliance. Those remain NOT VERIFIED by repository tests.

## Structured data and AEO/GEO boundaries

- WebApplication is retained only on the four pages already designated for truthful application descriptions. No fake AggregateRating or review data is added.
- The Years-to-Days application entity now describes its actual free access, page URL and visible feature set.
- Existing FAQPage markup remains aligned with visible questions and answers. Google stopped showing FAQ rich results in Search from 7 May 2026 and removed its FAQ rich-result documentation/report support in June 2026. Retaining the markup may still be useful to other consumers, but no Google FAQ rich-result display is promised.
- BreadcrumbList, Person and Organization entities remain generated by the existing source pipeline. No speculative entity aliases or unsupported third-party endorsements are introduced.

## Authoritative policy references

- Google people-first content and E-E-A-T guidance: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Google guidance for generative AI features in Search: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Google structured-data quality guidelines: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Google Search documentation update noting FAQ rich-result removal: https://developers.google.com/search/updates
- Google Publisher Policies: https://support.google.com/adsense/answer/10502938
- Google policy on ads on screens without publisher content: https://support.google.com/publisherpolicies/answer/11112688

Google states that trust is central to E-E-A-T and that main content can include interactive tools. Publisher policies require the content to be valuable and focal; ads are not permitted on low-value or no-content screens. These are evaluation principles, not a guarantee of AdSense approval.

## Verification required before merge

Run the repository's full `npm ci` and `npm run build` workflow on this exact branch head. Review all changed files and the previous hosting provider Preview deployment. Confirm the existing calculator controls, layout, formulas, routes, canonical/hreflang, robots policy and sitemap remain unchanged. Verify About, Contact, Privacy and Terms on the preview, and compare the priority calculator first screen with Production.

The previous hosting provider Preview's `X-Robots-Tag: noindex` is expected. Do not merge or deploy to Production as part of this branch.
