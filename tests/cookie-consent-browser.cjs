"use strict";

const assert = require("node:assert/strict");
const { chromium } = require("playwright");

const base = (process.env.BASE_URL || "http://127.0.0.1:4174").replace(/\/$/, "");

(async () => {
  const browser = await chromium.launch({ headless: true, args: ["--no-sandbox"] });
  try {
    // No ad units or ad-serving code are deployed. A home-grown Accept/Reject
    // banner is not a certified CMP and must not be presented as advertising consent.
    const page = await browser.newPage({ viewport: { width: 320, height: 568 } });
    const pageErrors = [];
    let adRequests = 0;
    page.on("pageerror", error => pageErrors.push(error.message));
    await page.addInitScript(() => {
      try { localStorage.setItem("cookie_consent", "accepted"); } catch (_) {}
    });
    await page.route("**/adsbygoogle.js*", async route => {
      adRequests += 1;
      await route.fulfill({ status: 200, contentType: "application/javascript", body: "" });
    });
    await page.goto(base + "/years-to-days-calculator/", { waitUntil: "load", timeout: 30000 });
    assert.equal(await page.locator("#ca-cookie-consent").count(), 0,
      "no non-certified first-party advertising consent banner may be shown");
    assert.equal(await page.locator('script[src*="cookie-consent.js"]').count(), 0,
      "the removed home-grown consent script must not be included");
    assert.equal(await page.evaluate(() => localStorage.getItem("cookie_consent")), "accepted",
      "legacy preference data may remain but must not act as a consent signal");
    assert.equal(adRequests, 0,
      "a legacy accepted flag must never load AdSense without a real CMP integration");
    const action = page.locator("#yd-submit");
    assert.equal(await action.isVisible(), true,
      "the Years-to-Days calculator action must remain visible at 320x568");
    const reachable = await action.evaluate(element => {
      const rect = element.getBoundingClientRect();
      const hit = document.elementFromPoint(rect.left + rect.width / 2, rect.top + rect.height / 2);
      return element === hit || element.contains(hit);
    });
    assert.equal(reachable, true, "the calculator action must remain unobstructed");
    assert.deepEqual(pageErrors, [], "the page must not emit uncaught errors");
    await page.close();

    const tasbih = await browser.newPage({ viewport: { width: 390, height: 844 } });
    await tasbih.goto(base + "/tasbih-counter/", { waitUntil: "load", timeout: 30000 });
    const count = tasbih.locator("#t-count");
    const target = tasbih.locator("#t-target");
    const custom = tasbih.locator("#t-custom-target");
    const tap = tasbih.locator("#t-tap");
    const undo = tasbih.locator("#t-undo");
    const reset = tasbih.locator("#t-reset");
    const presetValues = await target.locator("option").evaluateAll(options => options.map(option => option.value));
    for (const preset of ["33", "99", "100"]) {
      assert.ok(presetValues.includes(preset), "preset target must be available: " + preset);
      await target.selectOption(preset);
      assert.equal(await target.inputValue(), preset, "preset target must be selectable: " + preset);
    }
    await target.selectOption("33");
    for (let i = 0; i < 33; i++) await tap.click();
    assert.equal(await count.innerText(), "33", "33 taps must produce a count of 33");
    assert.match(await tasbih.locator("#t-progress").innerText(), /reached/i,
      "the 33-count preset must report completion");
    assert.match(await tasbih.locator("#t-progress").innerText(), /33 of 33/,
      "the 33-count completion state must explicitly show 33 of 33");

    await undo.click();
    assert.equal(await count.innerText(), "32", "Undo must reverse one tap");
    for (let i = 0; i < 40; i++) await undo.click();
    assert.equal(await count.innerText(), "0", "Undo must floor at zero");

    await target.selectOption("custom");
    for (const invalid of ["0", "-1", "1.5", "10001", "1e12", ""]) {
      await custom.fill(invalid);
      await tap.click();
      assert.equal(await count.innerText(), "0", "invalid custom target must not increment: " + invalid);
      assert.match(await tasbih.locator("#t-target-error").innerText(), /whole number from 1 to 10,000/);
    }
    await custom.evaluate(element => { element.type = "text"; });
    await custom.fill("abc");
    await tap.click();
    assert.equal(await count.innerText(), "0", "non-numeric custom target must not increment");
    assert.match(await tasbih.locator("#t-target-error").innerText(), /whole number from 1 to 10,000/);
    await custom.evaluate(element => { element.type = "number"; });
    await custom.fill("10000");
    await tap.click();
    assert.equal(await count.innerText(), "1", "custom target 10,000 must be accepted");

    await custom.fill("1");
    await tap.click();
    assert.equal(await count.innerText(), "2", "custom target 1 must be accepted as the lower boundary");

    tasbih.once("dialog", dialog => dialog.accept());
    await reset.click();
    assert.equal(await count.innerText(), "0", "Reset must clear the current count");
    await undo.click();
    assert.equal(await count.innerText(), "0", "Undo must not reverse a Reset");

    await tasbih.locator("body").click({ position: { x: 8, y: 700 } });
    await tasbih.keyboard.press("Space");
    assert.equal(await count.innerText(), "1", "Space must add exactly one count");
    await tasbih.keyboard.press("Enter");
    assert.equal(await count.innerText(), "2", "Enter must add exactly one count");
    await tap.focus();
    await tasbih.keyboard.press("Space");
    assert.equal(await count.innerText(), "3", "Space on the count button must not double-fire");
    await tasbih.keyboard.press("Enter");
    assert.equal(await count.innerText(), "4", "Enter on the count button must not double-fire");

    // Reset the keyboard and custom-target checks before measuring each preset from zero.
    tasbih.once("dialog", dialog => dialog.accept());
    await reset.click();
    assert.equal(await count.innerText(), "0", "preset completion checks must start from zero");

    // Exercise completion, not only selection, for every published preset.
    for (const preset of ["99", "100"]) {
      await target.selectOption(preset);
      for (let i = 0; i < Number(preset); i++) await tap.click();
      assert.equal(await count.innerText(), preset, preset + " taps must complete the matching preset");
      assert.match(await tasbih.locator("#t-progress").innerText(), new RegExp(preset + " of " + preset));
      tasbih.once("dialog", dialog => dialog.accept());
      await reset.click();
      assert.equal(await count.innerText(), "0", "Reset after preset " + preset + " must clear the count");
    }

    // Check every requested page over HTTP and validate the four core pages' schemas against page text.
    for (const path of [
      "/emi-calculator/", "/tasbih-counter/", "/years-to-days-calculator/", "/zakat-calculator/",
      "/privacy/", "/terms/", "/about/", "/contact/"
    ]) {
      const auditPage = await browser.newPage({ viewport: { width: 390, height: 844 } });
      const response = await auditPage.goto(base + path, { waitUntil: "load", timeout: 30000 });
      assert.equal(response && response.status(), 200, path + " must return HTTP 200");
      assert.equal(await auditPage.locator("h1").count(), 1, path + " must contain exactly one H1");
      const footer = auditPage.locator("footer");
      for (const required of ["/privacy/", "/terms/", "/about/", "/contact/"]) {
        assert.ok(await footer.locator('a[href="' + required + '"]').count(),
          path + " footer must link to " + required);
      }
      if (["/emi-calculator/", "/tasbih-counter/", "/years-to-days-calculator/", "/zakat-calculator/"].includes(path)) {
        const schemas = await auditPage.locator('script[type="application/ld+json"]').evaluateAll(nodes =>
          nodes.flatMap(node => {
            const parsed = JSON.parse(node.textContent);
            return Array.isArray(parsed) ? parsed : [parsed];
          })
        );
        const apps = schemas.filter(node => node["@type"] === "WebApplication");
        const faqs = schemas.filter(node => node["@type"] === "FAQPage");
        assert.equal(apps.length, 1, path + " must publish exactly one WebApplication schema");
        assert.equal(faqs.length, 1, path + " must publish exactly one FAQPage schema");
        const bodyText = await auditPage.locator("body").evaluate(node => node.textContent.replace(/\s+/g, " "));
        for (const question of faqs[0].mainEntity) {
          assert.ok(bodyText.includes(question.name), path + " must visibly include FAQ: " + question.name);
          assert.ok(bodyText.includes(question.acceptedAnswer.text),
            path + " FAQ answer must match visible content: " + question.name);
        }
      }
      await auditPage.close();
    }

    console.log("PASS: no uncertified consent UI or ad-loader, calculator action remains unobstructed, and Tasbih presets, custom targets, Undo, Reset and keyboard single-fire.");
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
