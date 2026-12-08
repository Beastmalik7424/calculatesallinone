# SEO and GEO audit setup

This repository uses the open-source [SEO Skill CLI](https://github.com/iannuttall/seo) for repeatable technical crawls. The workflow is separate from the Vercel build configuration and does not write into `public/`.

## What runs

- Weekly production crawl of `https://calculateallinone.vercel.app/` (Monday at 05:23 UTC).
- Manual runs through **Actions → SEO and GEO crawl → Run workflow**.
- On pull requests targeting `main`, a production crawl plus the repository's normal `npm ci` and `npm run build`, followed by a crawl of the generated `public/` output served locally.
- Crawl JSON is uploaded as a GitHub Actions artifact for 14 days.
- The SEO CLI is pinned to `seo@0.11.0` so workflow runs do not silently change package versions.

The production crawl is read-only. The pull-request build uses the existing production build command and does not deploy or publish to Vercel.

## Run locally

Requirements: Node.js 22 or newer (the repository build currently requires Node.js 24), Python 3, and network access to the target site.

```bash
npm install --global seo@0.11.0
seo --help
bash scripts/run-seo-audit.sh https://calculateallinone.vercel.app/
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

## Interpreting results and making fixes

A crawl reports observed technical evidence. It does not establish Google rankings, indexing, traffic growth, AdSense approval, or visibility in every generative search engine. Treat recommendations as candidates for review, not automatic edits.

Before changing page metadata, schema or internal links, verify each finding against the source generator and existing regression tests. Generated files under `public/` must only be produced by `npm run build`, never edited by hand. Preserve calculator formulas, UI structure, page positioning, CSS, URLs, canonical/hreflang directives, robots policy and sitemap coverage unless a separately reviewed change proves a specific correction is necessary.

The workflow does not deploy to Vercel and has read-only repository permissions.
