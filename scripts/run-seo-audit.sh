#!/usr/bin/env bash
set -Eeuo pipefail

SITE_URL="${1:-https://calculateallinone.malikadeelbhatti.workers.dev/}"
OUTPUT_DIR="${SEO_AUDIT_OUTPUT_DIR:-artifacts/seo-audit}"
mkdir -p "$OUTPUT_DIR"

slug="$(printf '%s' "$SITE_URL" | sed -E 's#^[a-zA-Z]+://##; s#[^a-zA-Z0-9]+#-#g; s#-+$##')"
output_file="$OUTPUT_DIR/${slug:-site}.json"

if ! command -v seo >/dev/null 2>&1; then
  echo "ERROR: seo CLI is not installed. Install the pinned version documented in docs/seo-audit-setup.md." >&2
  exit 127
fi

echo "Running SEO Skill crawl for: $SITE_URL"
seo crawl "$SITE_URL" --json --output "$output_file"
test -s "$output_file"
echo "SEO crawl report saved to: $output_file"
