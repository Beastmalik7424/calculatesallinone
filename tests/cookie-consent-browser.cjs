"use strict";

const assert = require("node:assert/strict");
const { chromium } = require("playwright");

const base = (process.env.BASE_URL || "http://127.0.0.1:4174").replace(/\/$/, "");

(async () => {
  const browser = await chromium.launch({ headless: true, args: ["--no-sandbox"] });
  try {
    // Inject consent after first paint and prove it does not move calculator geometry.
    const shiftPage = await browser.newPage({ viewport: { width: 390, height: 844 } });
    await shiftPage.route(base + "/years-to-days-calculator/", async route => {
      const response = await route.fetch();
      const html = await response.text();
      assert.match(html, /cookie-consent\.js/, "the Years-to-Days page must include the consent source");
      const withoutConsent = html.replace(
        /<script\b[^>]*src=["'][^"']*cookie-consent\.js[^"']*["'][^>]*>\s*<\/script>/i,
        ""
      );
      await route.fulfill({ response, body: withoutConsent });
    });
    await shiftPage.goto(base + "/years-to-days-calculator/", { waitUntil: "load", timeout: 30000 });
    const geometry = () => shiftPage.evaluate(() => Object.fromEntries(
      ["main h1", "#yd-value", "#yd-submit"].map(selector => {
        const rect = document.querySelector(selector).getBoundingClientRect();
        return [selector, [rect.x, rect.y, rect.width, rect.height]];
      })
    ));
    const beforeConsent = await geometry();
    await shiftPage.addScriptTag({ url: base + "/assets/cookie-consent.js" });
    await shiftPage.locator("#ca-cookie-consent").waitFor({ state: "visible" });
    const afterConsent = await geometry();
    for (const selector of Object.keys(beforeConsent)) {
      for (let i = 0; i < 4; i++) {
        assert.ok(Math.abs(beforeConsent[selector][i] - afterConsent[selector][i]) < 0.5,
          "consent banner must not shift " + selector + " geometry");
      }
    }
    await shiftPage.close();

    // Browser storage denial must be handled without breaking the banner or calculator page.
    const blockedStorage = await browser.newPage({ viewport: { width: 390, height: 844 } });
    const blockedErrors = [];
    blockedStorage.on("pageerror", error => blockedErrors.push(error.message));
    await blockedStorage.addInitScript(() => {
      const get = Storage.prototype.getItem;
      const set = Storage.prototype.setItem;
      Storage.prototype.getItem = function (key) {
        if (key === "cookie_consent") throw new Error("storage blocked");
        return get.call(this, key);
      };
      Storage.prototype.setItem = function (key, value) {
        if (key === "cookie_consent") throw new Error("storage blocked");
        return set.call(this, key, value);
      };
    });
    await blockedStorage.goto(base + "/years-to-days-calculator/", { waitUntil: "load", timeout: 30000 });
    await blockedStorage.locator("#ca-cookie-consent").waitFor({ state: "visible" });
    await blockedStorage.locator("#ca-cookie-reject").click();
    assert.equal(await blockedStorage.locator("#ca-cookie-consent").count(), 0,
      "the consent banner must remain usable when localStorage throws");
    assert.deepEqual(blockedErrors, [], "blocked localStorage must not produce uncaught page errors");
    await blockedStorage.close();

    const page = await browser.newPage({ viewport: { width: 320, height: 568 } });
    let adRequests = 0;
    await page.route(base + "/years-to-days-calculator/**", async route => {
      const response = await route.fetch();
      const html = await response.text();
      const consentMeta =
        '<meta name="ca-adsense-client" content="ca-pub-0000000000000000">' +
        '<meta name="ca-adsense-slot" content="1234567890">' +
        '<meta name="ca-adsense-consent-ready" content="true">';
      await route.fulfill({ response, body: html.replace(/<head>/i, "<head>" + consentMeta) });
    });
    await page.route("**/adsbygoogle.js*", async route => {
      adRequests += 1;
      await route.fulfill({
        status: 200,
        contentType: "application/javascript",
        body: "window.adsbygoogle = window.adsbygoogle || []; window.__testAdsScriptLoaded = true;"
      });
    });

    await page.goto(base + "/years-to-days-calculator/", { waitUntil: "load", timeout: 30000 });
    const banner = page.locator("#ca-cookie-consent");
    await banner.waitFor({ state: "visible" });
    const calculatorActionReachable = await page.locator("#yd-submit").evaluate(action => {
      const rect = action.getBoundingClientRect();
      const hit = document.elementFromPoint(rect.left + rect.width / 2, rect.top + rect.height / 2);
      return action === hit || action.contains(hit);
    });
    assert.equal(calculatorActionReachable, true,
      "the consent banner must not cover or intercept the Years-to-Days primary calculator action on a 320px viewport");
    assert.equal(await page.evaluate(() => localStorage.getItem("cookie_consent")), null,
      "unset consent must show the banner");
    assert.ok(await page.evaluate(() => parseFloat(document.body.style.paddingBottom) > 0),
      "bottom padding must be reserved while the banner is undecided");
    assert.equal(adRequests, 0, "the advertising script must not load before a choice");

    await page.locator("#ca-cookie-reject").click();
    assert.equal(await page.evaluate(() => localStorage.getItem("cookie_consent")), "rejected");
    await banner.waitFor({ state: "hidden" });
    assert.equal(await page.evaluate(() => document.body.style.paddingBottom), "",
      "body padding must be restored after rejection");
    assert.equal(adRequests, 0, "reject must block the advertising script");

    await page.reload({ waitUntil: "load" });
    assert.equal(await page.locator("#ca-cookie-consent").count(), 0,
      "a saved rejection must keep the banner hidden after reload");
    assert.equal(adRequests, 0, "a saved rejection must continue to block ads");

    await page.evaluate(() => localStorage.removeItem("cookie_consent"));
    await page.reload({ waitUntil: "load" });
    await page.locator("#ca-cookie-consent").waitFor({ state: "visible" });
    await page.locator("#ca-cookie-accept").click();
    assert.equal(await page.evaluate(() => localStorage.getItem("cookie_consent")), "accepted");
    await page.waitForFunction(
      () => document.querySelector('script[data-ca-adsense-loaded="true"]') !== null,
      null,
      { timeout: 5000 }
    );
    await page.waitForFunction(() => window.__testAdsScriptLoaded === true, null, { timeout: 5000 });
    assert.equal(adRequests, 1, "accept must load the advertising script exactly once");
    assert.equal(await page.locator("#ca-cookie-consent").count(), 0,
      "a saved acceptance must hide the banner");

    const tasbih = await browser.newPage({ viewport: { width: 390, height: 844 } });
    await tasbih.goto(base + "/tasbih-counter/", { waitUntil: "load", timeout: 30000 });
    const tasbihBanner = tasbih.locator("#ca-cookie-consent");
    if (await tasbihBanner.count()) await tasbih.locator("#ca-cookie-reject").click();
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

    console.log("PASS: consent unset/accepted/rejected persistence, ad-script gating, Tasbih presets, custom targets, Undo, Reset and keyboard single-fire.");
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
