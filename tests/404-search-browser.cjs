"use strict";

const assert = require("node:assert/strict");
const { chromium } = require("playwright");
const axePath = require.resolve("axe-core/axe.min.js");
const base = (process.env.BASE_URL || "http://127.0.0.1:4174").replace(/\/$/, "");

(async () => {
  const browser = await chromium.launch({ headless: true, args: ["--no-sandbox"] });
  try {
    for (const viewport of [
      { width: 320, height: 568 },
      { width: 360, height: 800 },
      { width: 390, height: 844 },
      { width: 640, height: 800 },
      { width: 768, height: 1024 },
      { width: 1280, height: 800 },
    ]) {
      const page = await browser.newPage({ viewport });
      const pageErrors = [];
      const externalRequests = new Set();
      const externalScripts = new Set();
      let dataRequests = 0;
      const baseOrigin = new URL(base).origin;
      page.on("pageerror", error => pageErrors.push(error.message));
      page.on("request", request => {
        if (["fetch", "xhr"].includes(request.resourceType())) dataRequests += 1;
        if (new URL(request.url()).origin !== baseOrigin) {
          externalRequests.add(request.url());
          if (request.resourceType() === "script") externalScripts.add(request.url());
        }
      });

      await page.goto(base + "/", { waitUntil: "domcontentloaded", timeout: 30000 });
      const homepageExternalRequests = new Set(externalRequests);
      const homepageExternalScripts = new Set(externalScripts);
      externalRequests.clear();
      externalScripts.clear();
      dataRequests = 0;
      pageErrors.length = 0;

      await page.goto(base + "/404.html", { waitUntil: "domcontentloaded", timeout: 30000 });
      await page.locator("#calculator-search").waitFor({ state: "visible" });
      const addedThirdPartyRequests = [...externalRequests].filter(url => !homepageExternalRequests.has(url));
      const addedThirdPartyScripts = [...externalScripts].filter(url => !homepageExternalScripts.has(url));
      assert.deepEqual(addedThirdPartyRequests, [],
        "404 must not add third-party requests beyond the shared homepage shell");
      assert.deepEqual(addedThirdPartyScripts, [],
        "404 must not add third-party scripts beyond the shared homepage shell");
      assert.match(await page.locator("h1").first().innerText(), /Page Not Found/i);
      const search = page.locator("#calculator-search");
      assert.equal(await search.isVisible(), true);
      assert.equal(await search.getAttribute("aria-label"), "Search calculators");
      assert.equal(await page.locator('script[src*="404-search.js"]').count(), 1);
      assert.equal(await page.locator('script[src*="zakat-calculator.js"]').count(), 0);
      assert.equal(await page.locator('script[src*="calculator-carousel-a11y.js"]').count(), 0);
      assert.ok(await page.locator("#calculator-search-results li[data-calculator-item]").count() >= 15);
      assert.ok(await page.locator("#calculator-category-links a").count() >= 5);
      assert.equal(await page.locator('a[href="/"]').count() > 0, true);
      await page.keyboard.press("Tab");
      const skipLink = page.locator('a[href="#main"]').first();
      assert.equal(await skipLink.evaluate(el => document.activeElement === el), true,
        "first keyboard stop must be the visible skip link");
      assert.equal(await skipLink.isVisible(), true, "skip link must become visible on focus");
      assert.ok(await page.locator('a[href="/contact/"]').count() >= 1);

      await search.focus();
      await page.keyboard.type("ratio");
      assert.equal(await page.locator('#calculator-search-results li[data-calculator-item]:visible').count(), 1);
      assert.match(await page.locator('#calculator-search-results li[data-calculator-item]:visible').innerText(), /Ratio Calculator/i);
      assert.match(await page.locator("#calculator-search-status").innerText(), /1 matching calculator/i);
      await search.fill("no-such-calculator-name");
      assert.equal(await page.locator('#calculator-search-results li[data-calculator-item]:visible').count(), 0);
      assert.match(await page.locator("#calculator-search-status").innerText(), /No matching calculators/i);
      await search.fill("");
      assert.ok(await page.locator('#calculator-search-results li[data-calculator-item]:visible').count() >= 15);

      const overflow = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1);
      assert.equal(overflow, false, "404 must not overflow horizontally at " + viewport.width + "px");
      assert.equal(dataRequests, 0, "local calculator filtering must not issue fetch/XHR requests");
      assert.deepEqual(pageErrors, [], "404 must not emit uncaught browser errors");

      if (viewport.width === 390) {
        await page.addScriptTag({ path: axePath });
        const accessibility = await page.evaluate(async () => {
          const result = await window.axe.run(document, {
            runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"] },
          });
          return result.violations.map(v => ({ id: v.id, impact: v.impact, description: v.description }));
        });
        const serious = accessibility.filter(item => ["critical", "serious"].includes(item.impact));
        assert.deepEqual(serious, [], "404 must have zero critical/serious axe violations: " + JSON.stringify(serious));
      }

      await page.close();
    }
    console.log("PASS: 404 search, keyboard input, local-only filtering, six responsive viewports, zero horizontal overflow, no browser errors, and axe WCAG 2.2 AA critical/serious scan");
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exit(1);
});
