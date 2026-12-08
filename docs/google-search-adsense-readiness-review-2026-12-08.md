# Google Search, AI Search and AdSense Readiness Review

**Review date:** 8 December 2026  
**Repository baseline:** `main` at `b0e54cd33c3507cad98cb74e45539fc72961d1bf`  
**Production project:** `calculatesall`  
**Scope:** policy and quality guidance for calculator pages, hubs, structured data and monetization. This is not a ranking prediction or an AdSense approval guarantee.

## Executive findings

1. Google's current guidance continues to prioritize useful, reliable, people-first content. There is no preferred word count. Each calculator page should solve a real task, explain its method and assumptions, and provide enough original value to stand on its own.
2. Google's generative AI search features use its core Search ranking and quality systems. Google does not require special GEO markup or special schema for AI Overviews or AI Mode. SEO fundamentals remain relevant.
3. Structured data must describe visible, accurate page content. Valid JSON-LD does not guarantee a rich result and should not be treated as a ranking shortcut.
4. AdSense readiness depends on unique, relevant publisher content, clear navigation and a good user experience. Google-served ads are not allowed on screens without publisher content or with low-value content, including dead-end and navigation-only screens.
5. For health and finance topics, accuracy, transparent assumptions, source quality and clear limitations deserve particular care.

## Current Google Search guidance

### People-first content and YMYL

Google's helpful-content guidance asks whether a page provides original information, a complete explanation, meaningful analysis, accurate facts and a satisfying user experience. It explicitly says there is no preferred word count. Avoid adding paragraphs only to reach a target length or changing dates without substantive updates.

Google describes E-E-A-T as a set of concepts used to assess helpfulness and trust. E-E-A-T itself is not a single ranking factor. Trust is the most important component, and Google says its systems give stronger consideration to strong E-E-A-T for topics that can affect health, financial stability or safety.

Project application:
- BMI and calorie pages should state adult scope, limitations and the source of each clinical threshold or formula.
- Zakat and finance pages should show the selected method, assumptions, units, calculation steps and any jurisdiction or school-specific limits.
- Do not imply medical diagnosis, guaranteed investment outcomes, religious rulings or professional advice.
- Use real authorship and reviewer details only when those claims are accurate. Do not invent credentials or expert reviews.

### AI Overviews, AI Mode and GEO/AEO

Google's current AI optimization guide says generative AI features are rooted in core Search ranking and quality systems. It specifically warns against over-focusing on structured data and says no special schema.org markup is required for generative AI search.

Google's spam policies define scaled content abuse by its purpose and value, not by whether a human or AI produced it. They also identify doorway abuse, keyword stuffing and stitched or lightly rewritten pages with little added value as prohibited patterns.

Project application:
- Prioritize original calculator functionality, verified methods, worked examples, clear limitations and authoritative citations.
- Structure explanations so a reader can identify the answer, method, assumptions and source without searching again.
- Use natural question headings only where they match real user questions.
- Do not create mass-produced near-duplicate pages or repeat keyword variations across pages.
- Treat third-party GEO visibility scores as diagnostic signals, not Google ranking factors.

### Structured data

Google's general structured-data guidelines require markup to represent visible page content accurately. Misleading or hidden markup can make a page ineligible for rich results or lead to a manual action. Google does not guarantee rich-result display even when markup is valid. A structured-data manual action affects rich-result eligibility, not ordinary web ranking.

Project application:
- Keep WebPage, BreadcrumbList, Organization and WebApplication entities consistent with the visible page and canonical URL.
- Use stable entity IDs and valid references, but preserve existing page-specific schema contracts.
- Do not add aggregate ratings, reviews, author credentials or claims without evidence.
- FAQ content may remain useful to readers, but Google discontinued FAQ rich results from general Search on 7 May 2026. Do not promise FAQ rich-result visibility or treat FAQPage markup as a ranking lever.
- Validate generated JSON-LD and test that entity references resolve to actual emitted nodes.

### Page experience and Core Web Vitals

Google's current Core Web Vitals good thresholds are:
- LCP: 2.5 seconds or less
- INP: below 200 milliseconds
- CLS: below 0.1

Google recommends assessing field data at the 75th percentile, segmented by mobile and desktop where possible. Lighthouse lab results are useful diagnostics but are not a substitute for field data from CrUX or Search Console.

Project application:
- Preserve first-screen calculator visibility and stable result placement.
- Avoid layout shifts when validation messages or results appear.
- Keep inputs, labels, keyboard access and result announcements usable on mobile and desktop.
- Do not claim a Core Web Vitals pass from Lighthouse lab data alone.

## Current AdSense publisher guidance

Google's AdSense site-readiness documentation asks whether pages have unique content relevant to visitors, clear navigation and a good user experience. Google's approval guidance identifies insufficient content, low-quality or unoriginal content, navigation problems and policy violations as common reasons a site may not be ready. It advises that pages provide sufficient high-quality content, not just headlines, and that the site be fully built. Google may review all pages, not only the signup URL.

Google Publisher Policies do not allow Google-served ads on screens without publisher content or with low-value content, including screens that are under construction or used for alerts, navigation or other behavioral purposes. The policy guidance also warns against ad formats that severely interfere with content consumption.

Project application:
- Treat the calculator or converter as the primary page purpose. Its interactive functionality is part of the main content, but supporting editorial content should explain what the tool does, how it calculates, its assumptions and its limits.
- Keep ads away from input groups, submit controls, validation messages and result areas. Never style ads to resemble calculator controls.
- Do not place ads on 404, error, empty, under-construction or navigation-only screens.
- Do not rely on repeated boilerplate, scraped text, auto-generated pages without manual review, or thin pages whose only purpose is an ad impression.
- Maintain clear About, Contact, Privacy, Terms, Editorial/Methodology and disclosure pages.
- Recheck the full site before requesting AdSense review. Passing automated tests does not guarantee approval.

## Repository evidence reviewed

The following evidence was available for this review:
- Current `main` SHA: `b0e54cd33c3507cad98cb74e45539fc72961d1bf`.
- Vercel's latest production deployment for this SHA was `READY`.
- PR #422's current head passed all 11 GitHub check-runs.
- Its build reported 43 indexable pages, 5 noindex pages and 43 sitemap URLs. It also reported unique page titles and descriptions and valid JSON-LD serialization.
- Lighthouse 12.8.2 on the PR #422 built output reported SEO 100/100 for the homepage, BMI, Zakat, calorie and Years-to-Days pages.
- The mobile 404 page scored 97/100 performance and 100/100 accessibility. Its SEO score was 63/100, which is expected because the page is intentionally noindex.
- A scoped 10-page Lighthouse SEO audit passed. The only expected crawlability findings were on intentionally noindex `/ar/`, `/es/` and `/fr/`.
- The Lighthouse network-requests audit was unavailable in that Lighthouse build; the workflow used its Playwright 404-versus-home third-party request comparison as the alternative check.

## Verification boundaries

- The direct public-page fetch through the web research browser was unavailable in this session. Production availability was checked through Vercel deployment records and the CI production crawl instead.
- Vercel preview SSO protection prevents unauthenticated manual browser inspection of preview URLs. CI browser tests ran against the local built output.
- No current Google Search Console performance export was retrieved in this review. Search traffic, AI-feature impressions and query-level opportunity claims are therefore not newly verified here.
- No AdSense account review status or Policy Center data was accessed. This review assesses public documentation and repository checks only.
- No pixel-by-pixel manual screenshot comparison of every calculator route was completed. Source diffs and automated viewport/browser checks are the available evidence.

## Recommended ongoing acceptance criteria

1. Every indexable calculator page has a clear task-focused purpose and useful original explanation, not just repeated boilerplate.
2. Formulas, thresholds, conversion constants and examples are checked against primary sources or deterministic calculations.
3. Health and finance pages include visible assumptions, scope and limitations.
4. Internal links are contextual and help the next user task. Avoid repeated sitewide keyword lists.
5. Titles, descriptions, canonicals, hreflang, robots directives and sitemap entries remain consistent.
6. JSON-LD matches visible content and entity references resolve correctly. Do not add unsupported reviews or ratings.
7. Ads do not obstruct calculator inputs, results or navigation, and are absent from empty, error and dead-end screens.
8. Run build, formula/property, content, schema, internal-link, viewport and browser regression tests before release.
9. Review field Core Web Vitals and Search Console data separately from Lighthouse lab scores.
10. Keep all changes on dedicated branches and require explicit approval before merging or deploying to production.

## Official sources

- [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [Spam policies for Google Web Search](https://developers.google.com/search/docs/essentials/spam-policies)
- [Google's guide to optimizing for generative AI features on Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
- [Google Search documentation updates](https://developers.google.com/search/updates)
- [General structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [Understanding Core Web Vitals and Google Search](https://developers.google.com/search/docs/appearance/core-web-vitals)
- [Make sure your site's pages are ready for AdSense](https://support.google.com/adsense/answer/7299563)
- [Your AdSense site is not ready to show ads](https://support.google.com/adsense/answer/12176698)
- [Your AdSense account wasn't approved](https://support.google.com/adsense/answer/81904)
- [Google Publisher Policies](https://support.google.com/publisherpolicies/answer/10502938)
- [WHO SuRF Report 2, Table 3.1](https://iris.who.int/bitstream/handle/10665/43190/9241593024_eng.pdf#page=24)
