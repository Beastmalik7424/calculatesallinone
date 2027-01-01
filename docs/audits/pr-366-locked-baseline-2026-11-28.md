# PR #366 locked baseline audit

- Baseline commit: `bed42dbb446742d5dc241da2e4de7d3b843e18a9`
- Initial audited branch head: `203353d56cf99e2f5cba8a04dc999337d8e5f636`
- Hash format: Git object blob SHA-1, computed over `blob <byte-length>\\0<UTF-8 content>`. Fragment hashes are computed over the exact extracted source fragment.
- Purpose: prove that the PR's content, test and consent changes do not modify locked calculator styling, calculator UI markup/positioning, or existing route declarations.

## Locked CSS and calculator UI

| Locked source | Baseline blob SHA-1 | Audited branch result |
|---|---|---|
| `static/site.css` | `38e0cf0d66aba5e12158ef7df3c20b9c99eb6a18` | Identical |
| `styles/input.css` | `3e9e0671373512c19c24af12b062712f2f6cd6b0` | Identical |
| `tailwind.config.js` (CSS generation config) | `1cc7ac939a68b9a6168d5a8d87e44d568d5aeefa` | Identical |
| EMI inline `<style>` block in `emi-calculator.html` | `313fa77c1f120bc2c6d205d6df7cac1bdeb7f360` | Identical |
| EMI `#loan-form` markup | `dff94086048c64abcb643c2d32654b578a4c95b6` | Identical |
| Tasbih `ui` source fragment containing `#t-count` | `be61d415a0ad7fb5d5c2a0515f3fdb2cb03b3301` | Identical |
| Years-to-Days `ui` source fragment containing `#yd-submit` | `62ebae0620e8c92fe97fc4d6e412f59b689673ef` | Identical |
| Zakat `ui` source fragment containing `#zakat-submit` | `1737b2d1c944fd99d6bb865ce8b94d2af2089774` | Identical |

The Years-to-Days, Tasbih and Zakat hashes cover the complete generator `ui` expression up to its `guide` property. This locks calculator controls, markup order, action/result placement and associated utility classes, not only the named element.

## Existing URL inventory

The following source-declared inventories were extracted from the baseline generator and are enforced by `tests/site-output-smoke.py`.

- Calculator slugs: `zakat-calculator`, `bmi-calculator`, `profit-loss-calculator`, `discount-calculator`, `age-calculator`, `unit-converter`, `standard-calculator`, `tasbih-counter`, `stopwatch`.
- Category slugs: `money`, `health`, `time`, `math`, `worship`.
- Static page paths: `/about/`, `/privacy/`, `/methodology/`, `/editorial-policy/`, `/terms/`, `/affiliate-disclosure/`, `/contact/`.
- Standalone EMI route remains `/emi-calculator/`.
- Additional route generators remain byte-identical: `extra_calculator_pages.py` = `96def97450e9a77e46b853fa07b4c77aba8f65c5`; `hub_page.py` = `73b734e6c58eee2c50d55b46bb918692d1dae4b9`.

| URL/deployment source | Baseline blob SHA-1 | Audited branch result |
|---|---|---|
| `hosting configuration` (including redirects and rewrites) | `3033a3dc2113a6b479d125e5ee4c0a0b34067196` | Identical to the locked baseline commit `bed42dbb446742d5dc241da2e4de7d3b843e18a9`; see the separate PR-base comparison below |

The generator's `TOOLS`, `CATEGORIES` and static-page path inventories are checked as exact ordered lists. The route-generation modules are locked by their blob hashes. Generated `public/` output is validated by the build and sitemap tests; it is never edited manually.

### `hosting configuration` comparison against the PR base

The PR base is `main` at `e3f548ad4670fbfae8372b12319d887c088b0ace`. Compared with that commit, the audited PR head `690f2ab24261436da409513cfb35943404fa8c42` makes exactly these two header-value changes:

- **Content-Security-Policy:** removes `https://news.google.com` from the `script-src` allowlist. No other CSP directive or origin changes.
- **Asset Cache-Control:** changes the `/assets/(.*)` response header from `public, max-age=3600` to `public, max-age=86400`.

The seven other security headers in the catch-all header rule are unchanged. The complete `routes` array is unchanged: all 11 route patterns, redirect destinations and 301/308 status codes match the PR base. Neither version defines a `rewrites` array, so no rewrite rule was added, removed or changed. The PR-head `hosting configuration` blob hash is `3033a3dc2113a6b479d125e5ee4c0a0b34067196`, identical to the separately locked baseline commit; it is the comparison with `main`, not the locked baseline, that contains the two changes above.

## Verification scope

The automated baseline gate fails if any locked CSS, inline EMI CSS, EMI form markup, Tasbih/Years-to-Days/Zakat UI fragment, previous hosting provider route configuration, calculator slug, category slug, static-page path, or additional route-generator source changes. Content and test changes remain outside these locked fragments.
