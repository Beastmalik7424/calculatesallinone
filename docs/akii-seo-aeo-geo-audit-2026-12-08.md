# Akii-aligned SEO, AEO, GEO and competitor audit

**Audit date:** 8 December 2026  
**Repository baseline:** `main` at `3061afe79413dc47530e02ef6f8ba46c4889f5ec`  
**Production URL:** https://calculateallinone.vercel.app/  
**Method:** Akii SEO Audit, Optimize Page, Schema Markup, Competitor Intel and llms.txt guidance, cross-checked against Google Search Central and AdSense Help.

## Evidence and limitations

### Signals actually inspected

- Live production pages fetched in this audit: homepage, adult BMI, Zakat, EMI, Years-to-Days and Percentage Calculator.
- GitHub source inspected on `main`: `build.py`, `seo_finalize.py`, `package.json`, `llms.txt`, `README.md`, `.gitignore`, `MONETIZATION_SETUP.md`, `vercel.json`, and the relevant SEO/schema regression tests.
- Existing PR #411 contains a recorded 8 December production crawl using `iannuttall/seo@0.11.0`. Its PR description reports 48/48 URLs HTTP 200, 43 indexable routes, 5 intentional noindex language hubs, 43 sitemap URLs, 48 unique title/description/canonical extractions, 268 valid JSON-LD blocks, zero high-severity findings and 1,546 internal-link occurrences. This is a reported result from PR #411, not a fresh rerun in this audit.
- Competitor public pages and documentation inspected: Calculator.net, Omni Calculator, CalculatorSoup, GIGAcalculator and Math Tools.
- The existing Search Console property was not connected to this audit run. No current clicks, impressions, CTR, average positions, query volumes or landing-page revenue were available.
- Ahrefs / DataForSEO / paid keyword data: not connected. No backlink counts, domain ratings, keyword overlap or competitor rankings are claimed.
- PageSpeed Insights / field Core Web Vitals: no fresh PSI or CrUX data retrieved in this audit. LCP, INP, CLS and TTFB are therefore **unmeasured**, not scored.
- Direct ChatGPT, Claude, Gemini, Perplexity or Copilot query testing was not run. No direct AI visibility score is claimed. Akii-style proxy estimates are not direct engine observations.

## Executive summary

The technical crawl and current source already provide a strong foundation. The sampled pages have specific titles, a single visible H1, clear calculator scope, worked examples, formula explanations, limitations, authoritative citations and relevant internal links. The homepage explains the main tool families, privacy model and methodology. The current source already emits Open Graph and Twitter metadata, canonical URLs, language alternates, a shared Organization/WebSite/Person identity graph, BreadcrumbList markup and page-level WebPage markup.

**No broad metadata rewrite, schema expansion, route change or calculator redesign is justified by the evidence reviewed.** Such changes would add regression risk without a demonstrated defect.

One focused schema graph improvement is implemented on this branch: the four existing retained WebApplication entities now receive stable IDs and reciprocal links to their canonical WebPage entity. This does not add new schema types, ratings, reviews or unsupported claims. It does not make a Google rich result or AI citation guaranteed.

## Findings by layer

| Layer | Evidence-based status | Recommended action |
|---|---|---|
| Crawlability and indexation | PR #411 reports 48/48 HTTP 200, sitemap parity and intended indexability | Preserve; continue scheduled crawl |
| Titles and descriptions | PR #411 reports unique titles/descriptions across 48 pages; source enforces uniqueness and length checks | Do not bulk rewrite; use GSC query/CTR data for targeted edits |
| Canonicals and hreflang | Crawl baseline reports one canonical per page; generator creates alternates | Preserve exact routes and language pairs; retain the five intentional noindex language hubs |
| Headings and content rendering | PR #411 reports one non-empty H1 on all 48 pages | Preserve semantic structure; don't change calculator positioning or DOM |
| Social metadata | Generator emits Open Graph and Twitter title, description, URL and image tags | Keep aligned with normalized title/description; verify image remains 1200×630 |
| Structured data | PR #411 reports 268 valid JSON-LD blocks; source emits WebSite, Organization, Person, WebPage, BreadcrumbList and visible FAQPage entities; WebApplication is intentionally limited to four priority pages | Keep markup truthful and page-matched; branch adds reciprocal page/application entity links |
| Internal linking | PR #411 reports 1,546 internal-link occurrences and no high-priority crawl finding | Prioritize contextual links in guide body, not duplicate global navigation links |
| AEO / GEO | Homepage and sampled tool pages expose direct explanations, formulas, examples and FAQs; root llms.txt exists | Improve answer-first wording only where it is clearer for people; keep llms.txt curated and accurate |
| Core Web Vitals | No current PSI/CrUX result in this audit | Obtain mobile PSI/CrUX data before making performance claims |
| Competitor keyword/backlink gap | Public competitor pages inspected; no Ahrefs/GSC metrics | Use qualitative positioning only until measurement access is available |

## Focused schema change on this branch

### Before

The four retained `WebApplication` nodes had no stable `@id` and no explicit relationship to the page-level `WebPage` entity. The generated `WebPage` entity likewise did not identify the calculator application as its `mainEntity`.

### Change

For only these existing pages:

- `/emi-calculator/`
- `/tasbih-counter/`
- `/years-to-days-calculator/`
- `/zakat-calculator/`

The SEO finalizer now emits:

- `WebPage @id = canonical URL + #webpage`
- `WebApplication @id = canonical URL + #application`
- `WebApplication.mainEntityOfPage` referencing the page entity
- `WebPage.mainEntity` referencing the calculator application

The new regression assertions also ensure each page has exactly one WebApplication and one page entity, and continue to prohibit fabricated ratings/reviews.

This is an entity-graph clarity improvement, not a ranking factor guarantee. Google explicitly says structured data is not required for generative AI search. It remains useful when it accurately describes visible content and supports eligible rich-result features.

## Page-level content guidance

The sampled content is already more useful than a generic calculator directory because it explains methods and limitations. Preserve the factual detail and improve only the first answer where the wording can be more direct.

### Adult BMI Calculator

Current page strengths:
- Adult-only scope and not-a-diagnosis caveat.
- Metric and imperial formulas.
- Worked example with unrounded and displayed values.
- WHO/CDC/NICE/NHS references and category-boundary explanation.

Candidate answer-first lead (editorial suggestion; not applied in this branch):

> Adult BMI is weight in kilograms divided by height in metres squared. This calculator also supports pounds, centimetres and feet-and-inches inputs, then shows the standard adult screening category.

Keep the existing note that BMI is a screening measure, not a diagnosis, and that the calculator does not automatically apply ethnicity-specific thresholds.

### EMI Calculator

Current page strengths:
- Monthly EMI, total interest, total payment and repayment schedule.
- Reducing-balance explanation, zero-rate case and rounding treatment.
- Pakistan-specific explanation distinguishing lender markup from the SBP policy rate.
- Prepayment, affordability and loan comparison tools.

Candidate answer-first lead (editorial suggestion; not applied in this branch):

> For a fixed-rate loan, EMI is the monthly payment that repays principal and interest over the selected term. This calculator also estimates total interest, the repayment schedule and prepayment effects.

Keep the caveat that fees and insurance are excluded unless included in the financed amount.

### Zakat Calculator

Current page strengths:
- Separates the stated Hanafi method from the limited Sayyid Sistani Ja'fari trading-goods method.
- Explains user-entered metal prices, currency handling, asset categories and Hawl conditions.
- Avoids claiming live market prices or presenting the output as a fatwa.

Recommendation: do not simplify away the method-specific scope. Any future copy edit must preserve scholarly-source citations and distinguish the selected method from other authorities.

### Years-to-Days Calculator

Current page strengths:
- Distinguishes fixed 365-day, Julian-average, Gregorian-average and exact calendar-date methods.
- Explains leap-day anniversary handling.
- Provides quick answers, reference examples and the reverse conversion.

Recommendation: retain the method distinction and avoid creating near-duplicate query pages. Use Search Console to select the next genuinely distinct query intent.

## Competitor intelligence

The five competitors below are the user's established comparison set. This is a qualitative public-page comparison, not a measured backlink or ranking scorecard.

| Competitor | Publicly observed strength | Actionable lesson for CalculatesAll |
|---|---|---|
| Calculator.net | Its About page describes roughly 200 calculators, individually developed tools, comprehensive testing and specialist review claims for financial and health content | Maintain visible formula verification, correction paths and clearly scoped references |
| Omni Calculator | Its homepage reports 3,938 calculators across 14 categories; documentation describes variable help, worked articles, authors, reviewers, share/embed/cite and feedback features | Improve author/reviewer transparency only when a real reviewer exists; consider feedback and result-sharing as later product work |
| CalculatorSoup | Broad math, finance and practical categories; many pages show work/equations and it invites tool requests | Keep worked examples checkable and use real user requests to prioritize new tools |
| GIGAcalculator | Its About page reports 250+ calculators, 150+ converters and 16 randomizers; its homepage emphasizes formula, assumption, limitation and contextual input help | Keep assumptions beside the relevant input and result, not only in a generic disclaimer |
| Math Tools | Public homepage describes 20 interactive curves, 44 API endpoints and an MCP server in addition to calculator/formula references | Differentiate with locally relevant calculators and verified bilingual guidance rather than copying its API/interactive-science scope |

### Where CalculatesAll can compete

- Pakistan-specific EMI context and transparent reducing-balance assumptions.
- Carefully scoped Zakat methods with primary-source references.
- English and Urdu calculator coverage.
- Browser-based calculation and clear privacy explanations.
- Visible formulas, worked examples, input limits and limitations.

### Structural moats not worth copying immediately

- Omni's thousands of tools and editorial operation.
- Calculator.net's long-established catalogue and specialist review network.
- GIGAcalculator's breadth of converters and randomizers.
- Math Tools' API/MCP infrastructure.

**Priority:** build defensible depth around the existing calculators before increasing page count. Do not mass-generate thin variants for every keyword permutation.

## AEO, GEO and llms.txt

- Keep direct answers near the relevant question and explain the method in normal reader-friendly sections.
- Keep each FAQ answer visible on the page if it is represented in FAQPage JSON-LD.
- Do not add FAQ schema solely to chase FAQ rich results. Google restricts FAQ rich-result display and does not guarantee display even for valid markup.
- Keep citations attached to important factual claims, particularly health, financial and religious guidance.
- The current llms.txt exists and the PR #411 crawl reports 43 links found, 20 checked and zero broken among those checked. Recheck all links in a full crawl before claiming all 43 are live.
- llms.txt is optional for non-Google AI systems. Google explicitly says it does not use llms.txt for Search or AI Overviews/AI Mode.
- Do not publish fake testimonials, ratings, expert quotes, statistics, or third-party mentions. No fabricated authority signals.

## AdSense readiness

### Existing positive signals in source

- Homepage, About, Contact, Privacy, Terms, Editorial Policy, Methodology, Advertising Disclosure and Accessibility routes exist.
- The homepage explains the calculator collection and browser-based privacy model.
- Calculator pages include original methods, examples, limitations and source links.
- `MONETIZATION_SETUP.md` documents safe activation.
- The generator does not invent a publisher ID. Ad-serving remains disabled unless real IDs are configured and the required consent integration is ready.

### Required before applying or enabling ads

1. Review every indexable page for original, useful content and accurate claims, especially health, finance and religious pages.
2. Confirm About, Contact, Privacy, Terms, Editorial Policy, Methodology and Advertising Disclosure are complete, linked and consistent with actual practices.
3. Keep the site fully functional and navigation clear on mobile and desktop.
4. Apply only with the real publisher account and follow Google's site-connection instructions. Approval is a Google review decision, not something a crawl can certify.
5. After approval, use the actual `ADSENSE_CLIENT` and `ADSENSE_SLOT` values in the intended Vercel project. Never use example IDs.
6. Generate `ads.txt` only from the real approved publisher ID.
7. If serving personalized ads to users in the EEA, UK or Switzerland, use a Google-certified CMP integrated with IAB TCF as required by Google's consent policy.
8. Re-test calculator usability, consent choices, privacy disclosures, layout stability and ad placement before enabling production ads.

**AdSense status:** readiness work is present in source, but approval is **NOT VERIFIED**. No AdSense account review result was available in this audit.

## Prioritized action plan

| Priority | Action | Evidence / acceptance condition |
|---|---|---|
| P0 | Preserve current technical SEO baseline and five intentional noindex locale hubs | Repeat crawl; exact indexable/noindex and sitemap parity |
| P1 | Complete the reciprocal schema entity links in this branch | JSON-LD parses; exactly one page entity and one WebApplication on each of the four retained pages; no fabricated ratings |
| P1 | Use the existing Search Console property to export 28- and 90-day query/page performance and compare date ranges | Report actual query, page, clicks, impressions, CTR and position; prioritize pages with impressions but weak CTR or positions near page one |
| P1 | Run fresh mobile PSI/CrUX for homepage and priority calculator pages | Report field/lab source, date, LCP, INP, CLS and TTFB; no guessed scores |
| P1 | Compare top pages against competitor pages for the same search intent | Record exact URLs and page features; separate observed facts from inferred gaps |
| P2 | Improve answer-first lead text only where a specific page's lead fails to answer its main query | Before/after copy, word-count and factual-source check |
| P2 | Add reviewer identity only after a real qualified person has reviewed the relevant page | Named reviewer, credentials, scope and review date supported by evidence |
| P2 | Expand internal links only where contextual relevance exists | Related-page links in body copy; no repeated keyword-stuffed anchors |
| P2 | Review AdSense application checklist and consent implementation | Policies, content, account status and CMP verified before ads are enabled |

## Protected scope

Do not change calculator formulas, input controls, buttons, results, DOM structure, layout, positioning, CSS, routes, canonical URLs, hreflang pairs, robots directives, sitemap coverage or generated `public/` files by hand. Preserve the intentional noindex status of `/ar/`, `/es/`, `/fr/`, `/hi/` and `/ur/`.

All generated output must come from `npm run build`. No merge or production deployment is authorized by this audit.

## Primary references

- Akii optimizer methodology: https://github.com/akii-technologies-ltd/akii-seo-ai-search-optimizer
- Akii authority matrix: https://github.com/akii-technologies-ltd/akii-seo-ai-search-optimizer/blob/main/AUTHORITIES.md
- Google Search Essentials: https://developers.google.com/search/docs/essentials
- Google AI Optimization Guide: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Google structured-data policies: https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- Google Breadcrumb structured data: https://developers.google.com/search/docs/appearance/structured-data/breadcrumb
- AdSense site readiness: https://support.google.com/adsense/answer/7299563
- AdSense site approval: https://support.google.com/adsense/answer/7584263
- AdSense certified CMP requirements: https://support.google.com/adsense/answer/13554116
- Calculator.net About: https://www.calculator.net/about-us.html
- Omni Calculator: https://www.omnicalculator.com/
- Omni Calculator documentation: https://www.omnicalculator.com/reports/documentation
- CalculatorSoup: https://www.calculatorsoup.com/
- GIGAcalculator About: https://www.gigacalculator.com/about.php
- Math Tools: https://math.tools/
