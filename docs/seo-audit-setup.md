# SEO and GEO audit setup

This repository uses the open-source [SEO Skill CLI](https://github.com/iannuttall/seo) for repeatable technical crawls. The workflow is separate from the Cloudflare Workers deployment configuration and does not write into `public/`.

## What runs

- Weekly production crawl of `https://calculators.malikadeelbhatti.workers.dev/` (Monday at 05:23 UTC).
- Manual runs through **Actions → SEO and GEO crawl → Run workflow**.
- On pull requests targeting `main`, a production crawl plus the repository's normal `npm ci` and `npm run build`, followed by a crawl of the generated `public/` output served locally.
- Crawl JSON is uploaded as a GitHub Actions artifact for 14 days.
- The SEO CLI is pinned to `seo@0.11.0` so workflow runs do not silently change package versions.

The production crawl is read-only. The pull-request build uses the existing production build command and does not deploy or publish to Cloudflare Workers.

## Run locally

Requirements: Node.js 22 or newer (the repository build currently requires Node.js 24), Python 3, and network access to the target site.

```bash
npm install --global seo@0.11.0
seo --help
bash scripts/run-seo-audit.sh https://calculators.malikadeelbhatti.workers.dev/
```

By default, the JSON report is written under `artifacts/seo-audit/`, which is outside `public/`. Override the destination with `SEO_AUDIT_OUTPUT_DIR`.

## Optional Google Search Console connection

A technical crawl does not require Google credentials. To enable the optional Search Console report in GitHub Actions:

1. In Google Cloud, create a service account and enable the Google Search Console API for its project.
2. Create a JSON key for that service account. Treat it as a password. Do not commit it or paste it into source files.
3. In Google Search Console, add the service-account email as a user with read-only access to the exact property you want to query.
4. In the GitHub repository, open **Settings → Secrets and variables → Actions**.
5. Under **Secrets**, create `SEO_GOOGLE_SERVICE_ACCOUNT_JSON` and paste the complete JSON key contents as its value.
6. Under **Variables**, create `SEO_GSC_SITE`. Use the exact Search Console property identifier, for example `sc-domain:example.com` for a Domain property or the exact URL-prefix property URL.
7. Run **Actions → SEO and GEO crawl → Run workflow**. The optional report step runs only when both values are configured.

The service-account secret is read-only and is not required for the technical crawl. Do not add DataForSEO, Semrush, Ahrefs or other paid-provider keys unless you separately choose to use those optional research features. No API key is required for the baseline crawl.

## Initial production baseline (8 December 2026)

The first successful production crawl used `seo@0.11.0` against `https://calculateallinone.vercel.app/`. Its full JSON output and the separate generated-build crawl are retained in GitHub Actions artifact `seo-audit-48046002103` for 14 days.

Observed production evidence:

- 48 of 48 discovered URLs returned HTTP 200; zero failed URLs, zero extraction failures and no page-limit truncation.
- 43 pages were indexable and 5 were non-indexable. The five are the intentionally noindex language home hubs: `/ar/`, `/es/`, `/fr/`, `/hi/` and `/ur/`. Do not remove those directives as a response to this audit.
- The sitemap returned 43 URLs, matching the repository's 43 indexable routes. The sitemap endpoint returned HTTP 200.
- The crawler observed 1,546 internal-link occurrences.
- The crawl reported zero high-severity issues and no high-priority fixes. Its five medium observations were the expected noindex language hubs. Its one low-severity observation was the absence of Markdown content negotiation/copies.
- All 48 pages had a title, meta description and single canonical URL in the crawl extraction. The generated-site build contract also confirmed unique page-specific titles/descriptions, valid JSON-LD, and exactly one non-empty H1 per page.
- The production crawl extracted JSON-LD on all 48 pages and reported zero invalid JSON-LD blocks. The build emitted 268 JSON-LD blocks.
- `robots.txt` and `llms.txt` both returned HTTP 200. The crawler found 43 URLs in `llms.txt`, checked 20 within its limit and found no broken links among those checked. OAI-SearchBot was allowed by the observed robots policy.
- External-link verification found zero confirmed-broken links. Ten destinations blocked automated checks, one returned a temporary 503, and one request timed out/was aborted. These are not proof of broken links; manually revisit those destinations before changing source links.
- Search Console and analytics were not connected, so the crawl contains no joined query, click, impression, ranking or session evidence.

No metadata, schema or internal-link change was justified by this first production crawl. In particular, the five noindex findings are intentional, and the optional Markdown-copy finding is low severity rather than a demonstrated Google indexing or ranking defect. Keep the existing page metadata, schema, internal links and language-hub noindex policy unchanged unless later Search Console evidence or a reproducible defect supports a targeted change.

### Interpreting the local-build crawl

The pull-request workflow also crawls the generated site through Python's temporary local HTTP server. That confirms the build output is crawlable, but it is not a production-host test: the simple local server does not provide Brotli/gzip compression, and generated pages correctly retain production canonicals rather than canonicalizing to `127.0.0.1`. Treat local-only compression and localhost canonical mismatch findings as harness artifacts. Use the production crawl as the source of truth for CDN compression, public canonical URLs and live robots behavior.

## Interpreting results and making fixes

A crawl reports observed technical evidence. It does not establish Google rankings, indexing, traffic growth, AdSense approval, or visibility in every generative search engine. Treat recommendations as candidates for review, not automatic edits.

Before changing page metadata, schema or internal links, verify each finding against the source generator and existing regression tests. Generated files under `public/` must only be produced by `npm run build`, never edited by hand. Preserve calculator formulas, UI structure, page positioning, CSS, URLs, canonical/hreflang directives, robots policy and sitemap coverage unless a separately reviewed change proves a specific correction is necessary.

The workflow does not deploy to Cloudflare Workers and has read-only repository permissions.
