# Phase 1 Design: CI, Build, and Deployment Stability

Date: 2026-12-27
Repository: Beastmalik7424/calculatesallinone
Base: main at 08b5909573f2f6ed58ae68107b82ee1a85f8ca0a

## Goal
Restore a deterministic, verifiable build and safe deployment path before broader SEO and content work. Preserve the existing static Python-generator architecture and current production properties.

## Scope
1. Reproduce the current main-branch build failure and inspect the exact failing assertion and generated output.
2. Review open PRs for overlap, stale bases, contradictory test contracts, and independent defects. Prioritize PRs #484 and #485 because they directly affect the current Zakat build gate and legacy-host redirect.
3. Establish one authoritative contract for each generated page's title and metadata. Keep SEO title, social metadata, and structured-data names consistent unless a documented page-specific requirement proves otherwise. Preserve AEO H1, explanatory content, and headings independently of metadata ownership.
4. Fix the underlying defect and regression tests together. Do not weaken tests merely to obtain green CI.
5. Verify redirect behavior for root, nested paths, and query strings on preview hosts before recommending any redirect change.
6. Re-run build, calculator regression, SEO/output, accessibility, security, and deployment checks relevant to touched files.

## Safety constraints
- Do not change calculator formulas, input/output behavior, routes, UI, or existing production project/account identifiers.
- Do not hand-edit generated files under public/.
- Do not push to main, merge PRs, or deploy production.
- Do not delete files or close unrelated PRs without proof and explicit scope.
- Do not expose or modify secrets. If Cloudflare credentials are rejected, report the exact error and the owner-side remediation required; never ask the user to paste a token into chat.
- Preserve local Termux changes; this work is performed on isolated GitHub branches only.

## Acceptance criteria
- Reproduced failure is fixed at its source, not hidden by loosening assertions.
- Full npm build and required CI checks pass on the fix branch.
- Existing calculator behavior and page output contracts remain intact.
- PR preview deployment is READY where supported.
- Root, path, and query redirect behavior is verified before PR #485 is considered complete.
- No production merge or deployment is performed without a separate explicit instruction.

## Out of scope for Phase 1
Full competitor content expansion, broad SEO copy changes, AdSense policy review, GSC property migration, and repository-wide formatting/deletion. These are separate phases after build/deployment stability is restored.
