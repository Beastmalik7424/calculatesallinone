# SEO, GEO and AdSense content-gap plan

## Scope and evidence
This plan continues the technical crawl in PR #411 rather than repeating it. PR #411's baseline had no connected Search Console or analytics data, so the keyword priorities below are competitor-informed hypotheses, not measured search-volume or ranking claims.

The comparison set is Calculator.net, Omni Calculator, CalculatorSoup, GigaCalculator and Math.tools. Public research inspected the CalculatorSoup calculator index, Omni's math index and percentage/ratio material, GigaCalculator's math index, and Math.tools' percentage guide. CalculatorSoup presents dedicated percentage, fraction, ratio, compound-interest and date tools. Omni separates percentage increase/decrease, percentage points, fraction conversion and ratio/proportion tasks. GigaCalculator similarly lists percentage increase/decrease, ratio/proportion and fraction-conversion tools. Math.tools explains the three core percentage intents: percent of a number, what percent one value is of another, and finding the whole.

References:
- https://www.calculatorsoup.com/
- https://www.omnicalculator.com/math
- https://www.omnicalculator.com/percents-and-ratios
- https://www.gigacalculator.com/calculators/mathematics/
- https://math.tools/blog/how-to-calculate-a-percentage

## Priority gaps

| Priority | Page | Query cluster | Competitor gap | Recommended next step |
|---|---|---|---|---|
| P1 | /percentage-calculator/ | percentage calculator, percentage of a number, marks percentage, percentage change, find the whole | Competitors split increase/decrease, percentage points, average percentage and percent-of-percent into separate tools. This page already covers core modes and Pakistan marks context. | Keep current modes. Expand only when Search Console confirms demand. Preserve distinction between percentage change and percentage difference. |
| P1 | /ratio-calculator/ | ratio calculator, simplify ratio, 3 term ratio, solve proportion, split amount in a ratio | Omni/Giga expose related proportion, equivalent-ratio and ratio-to-percentage tasks. Current page has simplify, proportion and scale modes, but no dedicated total-allocation mode. | Explain manual allocation with a worked 2:3 example. Never imply the UI calculates a total split. |
| P1 | /fraction-calculator/ | fraction calculator, add/subtract/multiply/divide, simplify fractions, mixed number | Competitors list mixed-number, comparison, decimal/fraction conversion and simplification as separate tasks. Current page supports four operations and simplified output. | State mixed-number display is unsupported. Add distinct tools only if they provide real tested functionality. |
| P1 | /compound-interest-calculator/ | compound interest, monthly compounding, formula, simple vs compound | Competitors expose simple-interest and future-value tasks separately. Current page models one principal, fixed nominal rate and frequency. | Clarify nominal rate vs APY, frequency, fees and taxes. Distinguish investment growth from EMI amortization. |
| P2 | /date-calculator/ | days between dates, date difference, inclusive days, leap year, business days | Competitor catalogs distinguish date difference, business-day count and date arithmetic. Current page counts elapsed/inclusive calendar days only. | Clarify limitations. Do not label it a business-day calculator or promise legal deadline handling. |
| P2 | /percentage-difference-calculator/ | percentage difference formula, percent difference vs change | Omni separates directionless percentage difference from directional change. | Keep absolute gap divided by average and explain when a starting baseline means percentage change is appropriate. |

Do not create near-duplicate pages for spelling, location or keyword variants. Create new URLs only for genuinely distinct tools. Google warns against scaled content made primarily to manipulate search results.

## Changes implemented on this branch
- Added one visible, answer-first Quick answer block to each of six existing calculator pages.
- Each block includes a checked numeric example and a relevant limitation or distinction.
- SEO finalization copies the visible answer into Schema.org WebPage abstract and connects the visible H1 through WebPage about/Thing.
- No fake reviews, ratings, credentials, unverified update dates or unearned rich-result claims were added.
- FAQPage markup continues to be generated from visible FAQs. It is not a promise of a Google FAQ rich result.

## Metadata and JSON-LD policy
- Preserve existing page-specific title and description overrides unless Search Console query data supports a measured revision.
- Preserve one canonical, hreflang, current indexability and 43-URL sitemap.
- Keep WebPage, BreadcrumbList and visible-FAQ-derived FAQPage nodes.
- WebPage abstract must exactly reflect visible page content. about must describe the visible H1.
- Do not add aggregateRating, reviewCount, fake authors or SoftwareApplication rich-result nodes without genuine evidence and eligibility.
- Validate JSON-LD locally, then use Google's Rich Results Test and Search Console URL Inspection after approval. Valid JSON-LD does not guarantee rich results or rankings.

## AdSense readiness checklist

Google's guidance emphasizes original, useful content, clear navigation and a complete live site. It does not prescribe a minimum word count and does not guarantee approval.

### About
- Explain the site's purpose and intended audience.
- Identify the real maintainer/operator and provide a working contact route.
- Explain how calculations are developed, checked and corrected.
- Distinguish automated tests from independent professional review.
- Do not claim unverified qualifications.

### Contact
- Provide a working contact method and clear reasons to contact.
- Test form or mail link on mobile and desktop.
- Explain what information to include when reporting a calculator issue.
- Avoid unnecessary exposure of private personal data.

### Privacy Policy
- Identify the operator and use an effective/update date only when accurate.
- Describe actual collection and processing, including server logs, analytics, cookies and contact submissions where applicable.
- Disclose advertising, Google AdSense cookies/personalized ads and consent choices when applicable.
- Explain retention, security, user rights and contact route based on actual practices and applicable law.
- Keep the policy synchronized with deployed scripts, consent platform and ad configuration. Do not claim no data is collected unless verified.

### Terms
- Explain permitted use and prohibited misuse.
- State that results are informational estimates and include relevant finance, health, religious or legal limitations.
- Explain assumptions, rounding and source-data responsibility.
- Provide a correction/contact route and jurisdiction-appropriate terms reviewed by the operator.

### Site-wide
- Ensure all public pages are complete, useful and reachable. Remove placeholders and under-construction copy.
- Keep About, Contact, Privacy and Terms links visible and working.
- Ensure the site owner can access HTML and verify the AdSense site.
- Publish accurate ads.txt only with the publisher record supplied by AdSense.
- Place ads only after approval. Keep ads away from calculator inputs, Calculate buttons, results, navigation and other controls to prevent accidental clicks.
- Configure consent where required for relevant visitor jurisdictions.
- Recheck current Publisher Policies and account notices before applying. Approval remains Google's decision.

## Review and release gates
1. Compare this branch against PR #411. Confirm only source generators, finalizer, regression test, package script and this plan changed.
2. Run npm ci and npm run build in the supported Node 24 environment.
3. Confirm generated public/ output is produced only by the build and no manual generated-file edits are committed.
4. Run GEO answer/schema smoke test plus existing content, calculator, metadata, schema, internal-link and accessibility checks.
5. Compare mobile and desktop screenshots. Calculator forms, buttons, results, positioning, DOM contract and CSS must remain unchanged apart from the new text section after existing guides.
6. Confirm canonicals, hreflang, robots, sitemap and route counts remain unchanged. Preserve noindex on /ar/, /es/, /fr/, /hi/ and /ur/ hubs.
7. Wait for GitHub CI and Vercel Preview Ready. Test all six preview calculator URLs, representative calculations, console/network errors and rendered JSON-LD.
8. Run Rich Results Test and URL Inspection where preview access permits. Preview indexing restrictions are not production indexing defects.
9. Do not merge or deploy production until the user reviews the PR and approves it.

## Official guidance
- AdSense eligibility: https://support.google.com/adsense/answer/9724
- AdSense page readiness: https://support.google.com/adsense/answer/7299563
- AdSense disapproval reasons: https://support.google.com/adsense/answer/81904
- People-first content: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- Search spam policies: https://developers.google.com/search/docs/essentials/spam-policies
- Structured data overview: https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- SoftwareApplication eligibility: https://developers.google.com/search/docs/appearance/structured-data/software-app
