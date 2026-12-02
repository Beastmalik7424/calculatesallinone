"use strict";
const assert = require("node:assert/strict");
const { chromium } = require("playwright");
(async () => {
  const browser = await chromium.launch({ headless: true, args: ["--no-sandbox"] });
  const failures = [];
  try {
    for (const viewport of [{ width: 320, height: 568 }, { width: 390, height: 844 }, { width: 1366, height: 768 }]) {
      const page = await browser.newPage({ viewport });
      const errors = [], nonGetRequests = [], measurementLeaks = [];
      page.on("pageerror", error => errors.push(error.message));
      page.on("console", message => { if (message.type() === "error") errors.push(message.text()); });
      page.on("request", request => {
        // Google's Preferred Sources publisher library emits this fixed
        // telemetry request. It is not a calculator API call. The sensitive
        // measurement-payload assertion below still checks every request.
        const googlePublisherTelemetry = request.method() === "POST" &&
          request.url() === "https://play.google.com/log?format=json&hasfast=true";
        if (request.method() !== "GET" && !googlePublisherTelemetry) {
          nonGetRequests.push(request.method() + " " + request.url());
        }
        const queryKeys = Array.from(new URL(request.url()).searchParams.keys());
        const postData = request.postData() || "";
        const sensitiveKeys = /(?:^|[?&,"'])(?:age|weight|height|coefficient|activity(?:Id|Level)?|pregnancyStatus|bodyFatPercent|bodyFat|leanMassKg|restingKcalPerDay|maintenanceKcalPerDay|calorieResult)["']?\s*[:=]/i;
        if (queryKeys.some(key => /^(age|weight|height|coefficient|activity(?:Id|Level)?|pregnancyStatus|bodyFatPercent|bodyFat|leanMassKg|restingKcalPerDay|maintenanceKcalPerDay|calorieResult)$/i.test(key)) || sensitiveKeys.test(postData)) {
          measurementLeaks.push(request.method() + " " + request.url());
        }
      });
      const response = await page.goto("http://127.0.0.1:4174/calorie-calculator/", { waitUntil: "domcontentloaded" });
      assert.equal(response && response.status(), 200);
      const calculatorScript = page.locator('script[src*="/assets/calorie-calculator.js"]');
      assert.equal(await calculatorScript.count(), 1, "The page must load exactly one calorie calculator script");
      const calculatorScriptUrl = await calculatorScript.getAttribute("src");
      assert.match(calculatorScriptUrl, /[?&]v=[a-f0-9]{12}$/i, "The calculator script URL must be content-versioned to prevent stale browser cache");
      const calculatorScriptResponse = await page.request.get(new URL(calculatorScriptUrl, page.url()).toString());
      assert.equal(calculatorScriptResponse.status(), 200, "The versioned calculator script must load successfully");
      assert.doesNotMatch(await calculatorScriptResponse.text(), /calculateLifeStageCalories|pregnan|breast.?feed|lifeStage|DRI_ACTIVITY/i, "The served script must expose only adult calorie calculations");
      assert.equal(await page.locator("#calorie-form").isVisible(), true);
      assert.equal(await page.locator("#calorie-form").evaluate(el => el.tagName), "FORM");
      assert.equal(await page.locator("#calorie-result").getAttribute("role"), "status");
      assert.equal(await page.locator("#calorie-error").getAttribute("role"), "alert");
      const eligibilityNotice = page.locator('aside[role="note"]');
      assert.match(await eligibilityNotice.innerText(), /For adults aged 18 or older only.*not intended for pregnancy or breastfeeding.*does not estimate energy needs for those life stages/);
      const noticeClasses = await eligibilityNotice.getAttribute("class");
      assert.match(noticeClasses, /border-sky-300/);
      assert.match(noticeClasses, /bg-sky-50/);
      assert.doesNotMatch(noticeClasses, /amber/);
      assert.equal((await page.locator("#calorie-error").innerText()).trim(), "", "Fresh page load must not show a validation error");
      assert.equal(await page.locator("#calorie-error").isVisible(), false, "Empty validation region must not occupy visible space on initial load");
      assert.equal(await page.getByLabel("Age (years)").count(), 1);
      assert.equal(await page.getByLabel("Calculation method").count(), 1);
      for (const id of ["cal-age", "cal-coefficient", "cal-weight", "cal-activity"]) {
        const label = page.locator("label[for=\"" + id + "\"]").first();
        assert.equal(await label.isVisible(), true, "Primary field label must be visible at " + viewport.width + "px: " + id);
      }
      assert.equal(await page.locator("#cal-eligibility-field, #cal-eligibility, #cal-life-stage-fields, #cal-pregnancy-fields, #cal-breastfeeding-fields, #cal-life-stage-activity-field").count(), 0, "Adult-only UI must not render pregnancy or breastfeeding controls");
      assert.equal(await page.locator("#cal-body-fat-field").isVisible(), false, "Body-fat input must be hidden until Katch–McArdle is selected");
      assert.equal(await page.locator("#cal-body-fat").isDisabled(), true, "Hidden body-fat input must be disabled");
      assert.equal(await page.locator("#cal-height-field").isVisible(), true, "Height must remain visible for Mifflin and Harris–Benedict");
      assert.equal(await page.locator("#cal-height-label").isVisible(), true, "Height label must be visible at " + viewport.width + "px");
      const weightElements = await page.locator("#cal-weight").evaluateAll(elements => elements.map(element => ({ tag: element.tagName, html: element.outerHTML, parent: element.parentElement && element.parentElement.outerHTML.slice(0, 700) })));
      assert.equal(weightElements.length, 1, "Expected exactly one weight input, found: " + JSON.stringify(weightElements));
      const associatedWeightLabels = await page.locator("#cal-weight").evaluate(el => Array.from(el.labels || []).map(label => label.textContent.trim()));
      assert.equal(associatedWeightLabels.filter(label => label === "Weight").length, 1, "Weight input must have exactly one explicit, correctly named associated label");
      assert.equal(await page.getByLabel("Weight unit").count(), 1);
      assert.equal(await page.locator("#cal-height-metric").isVisible(), true, "Metric height controls must be visible by default");
      assert.equal(await page.locator("#cal-height-imperial").isVisible(), false, "Imperial height controls must be hidden by default");
      await page.locator("#cal-height-unit").selectOption("ft-in");
      assert.equal(await page.locator("#cal-height-metric").isVisible(), false, "Metric height controls must hide when feet/inches is selected");
      assert.equal(await page.locator("#cal-height-imperial").isVisible(), true, "Feet/inches controls must appear when selected");
      await page.locator("#cal-height-unit").selectOption("cm");
      assert.equal(await page.locator("#cal-height-metric").isVisible(), true, "Metric height controls must return when centimetres are selected");
      assert.equal(await page.locator("#cal-height-imperial").isVisible(), false, "Feet/inches controls must hide when centimetres are selected");

      const layout = await page.evaluate(() => {
        const rect = selector => { const el = document.querySelector(selector); if (!el) return null; const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return { top: r.top, bottom: r.bottom, height: r.height, marginTop: s.marginTop, marginBottom: s.marginBottom, paddingTop: s.paddingTop, paddingBottom: s.paddingBottom, display: s.display }; };
        return { overflow: document.documentElement.scrollWidth > innerWidth + 2, buttonBottom: document.querySelector("#cal-calculate").getBoundingClientRect().bottom, viewportHeight: innerHeight, buttonTop: document.querySelector("#cal-calculate").getBoundingClientRect().top, pageHeight: document.documentElement.scrollHeight, mediaMatches: matchMedia("(max-width: 340px) and (max-height: 640px)").matches, bodyClass: document.body.className, mainClass: document.querySelector("main").className, body: rect("body"), main: rect("main"), carousel: rect(".ca-calculator-carousel"), breadcrumb: rect("main nav"), pageHeader: rect("main header"), eligibility: rect("main aside"), card: rect("main section"), form: rect("#calorie-form"), age: rect("#cal-age"), weight: rect("#cal-weight"), height: rect("#cal-height-cm"), activity: rect("#cal-activity"), eligible: rect("#cal-eligibility") };
      });
      console.log("CALORIE VIEWPORT", viewport.width, JSON.stringify(layout));
      const geometry = await page.evaluate(() => {
        const rect = selector => { const el = document.querySelector(selector); if (!el) return null; const r = el.getBoundingClientRect(); return { top:r.top, bottom:r.bottom, height:r.height, display:getComputedStyle(el).display }; };
        return { nav:rect("nav"), header:rect("header"), eligibility:rect('[role="note"]'), section:rect("#calorie-form").parentElement, form:rect("#calorie-form"), fields:Array.from(document.querySelector("#calorie-form").children).map(el=>({id:el.id,tag:el.tagName,top:el.getBoundingClientRect().top,bottom:el.getBoundingClientRect().bottom,height:el.getBoundingClientRect().height,display:getComputedStyle(el).display,grid:getComputedStyle(el).gridTemplateColumns})) };
      });
      console.log("CALORIE GEOMETRY", viewport.width, JSON.stringify(geometry));
      await page.screenshot({ path: "/tmp/calorie-calculator-" + viewport.width + ".png", fullPage: false });
      console.log("Calorie calculator first-screen geometry", viewport.width, layout);
      assert.equal(layout.overflow, false, "No horizontal overflow at " + viewport.width + "px");
      assert.ok(layout.buttonBottom <= layout.viewportHeight - 2, "Calculate action must be fully visible with a 2px viewport margin at " + viewport.width + "px");
      await page.locator("#cal-age").fill("30");
      await page.locator("#cal-coefficient").selectOption("mifflin-male");
      assert.equal(await page.locator("#cal-eligibility-field, #cal-eligibility").count(), 0);
      await page.locator("#cal-weight").fill("70");
      await page.locator("#cal-height-cm").fill("175");
      await page.locator("#cal-activity").selectOption("sedentary");
      await page.locator("#cal-age").focus();
      await page.keyboard.press("Enter");
      assert.match(await page.locator("#calorie-result").innerText(), /1,648\.8 kcal\/day/);
      assert.match(await page.locator("#calorie-result").innerText(), /1,978\.5 kcal\/day/);
      assert.match(await page.locator("#calorie-result").innerText(), /Equation: Mifflin–St Jeor \(1990\)/);
      assert.ok(await page.locator('#calorie-result a[href="https://pubmed.ncbi.nlm.nih.gov/2305711/"]').count() >= 1, "Result must cite the Mifflin–St Jeor source");
      await page.locator("#cal-coefficient").selectOption("harris-benedict-male");
      assert.equal(await page.locator("#cal-eligibility-field").isVisible(), false);
      await page.locator("#cal-calculate").click();
      const harrisMaleText = await page.locator("#calorie-result").innerText();
      assert.match(harrisMaleText, /1,695\.7 kcal\/day/);
      assert.match(harrisMaleText, /2,034\.8 kcal\/day/);
      assert.match(harrisMaleText, /Revised Harris–Benedict \(1984\)/);
      assert.equal(await page.locator('#calorie-result a[href="https://pubmed.ncbi.nlm.nih.gov/6741850/"]').count(), 1);

      await page.locator("#cal-coefficient").selectOption("katch-mcardle");
      assert.equal(await page.locator("#cal-body-fat-field").isVisible(), true);
      assert.equal(await page.locator("#cal-height-field").isVisible(), false, "Katch–McArdle must not request unused height data");
      const katchButtonBottom = await page.locator("#cal-calculate").evaluate(el => el.getBoundingClientRect().bottom);
      assert.ok(katchButtonBottom <= viewport.height - 2, "Calculate action must remain visible when the Katch body-fat field is active at " + viewport.width + "px");
      await page.locator("#cal-body-fat").fill("20");
      await page.locator("#cal-calculate").click();
      const katchText = await page.locator("#calorie-result").innerText();
      assert.match(katchText, /Katch–McArdle/);
      assert.match(katchText, /1,895\.5 kcal\/day/);
      assert.match(katchText, /Peer-reviewed Katch–McArdle equation comparison/);
      assert.equal(await page.locator('#calorie-result a[href="https://pmc.ncbi.nlm.nih.gov/articles/PMC5477436/"]').count(), 1);
      await page.locator("#cal-body-fat").fill("71");
      assert.equal(await page.locator("#calorie-result").isVisible(), false, "Editing body-fat input must clear the stale result");
      await page.locator("#cal-calculate").click();
      assert.match(await page.locator("#calorie-error").innerText(), /body-fat percentage/i);
      await page.locator("#cal-body-fat").fill("20");

      await page.locator("#cal-coefficient").selectOption("harris-benedict-female");
      await page.locator("#cal-height-cm").fill("175");
      await page.locator("#cal-calculate").click();
      assert.match(await page.locator("#calorie-result").innerText(), /1,507\.1 kcal\/day/);
      assert.match(await page.locator("#calorie-result").innerText(), /1,808\.6 kcal\/day/);
      assert.equal(await page.locator("#cal-eligibility-field, #cal-eligibility").count(), 0);

      await page.locator("#cal-coefficient").selectOption("mifflin-female");
      await page.locator("#cal-calculate").click();
      assert.match(await page.locator("#calorie-result").innerText(), /1,482\.8 kcal\/day/);
      assert.match(await page.locator("#calorie-result").innerText(), /1,779\.3 kcal\/day/);
      assert.equal(await page.locator("#cal-eligibility-field, #cal-eligibility").count(), 0);

      await page.locator("#cal-coefficient").selectOption("mifflin-male");
      await page.locator("#cal-age").fill("18");
      await page.locator("#cal-calculate").click();
      assert.match(await page.locator("#calorie-result").innerText(), /1,708\.8 kcal\/day/);
      assert.match(await page.locator("#calorie-result").innerText(), /2,050\.5 kcal\/day/);
      await page.locator("#cal-age").fill("17");
      await page.locator("#cal-calculate").click();
      assert.match(await page.locator("#calorie-error").innerText(), /18 or older/i);
      await page.locator("#cal-reset").focus();
      await page.keyboard.press("Enter");
      assert.equal(await page.locator("#cal-age").inputValue(), "");
      assert.equal(await page.locator("#cal-weight").inputValue(), "");
      assert.equal(await page.locator("#cal-height-unit").inputValue(), "cm");
      assert.equal(await page.locator("#cal-height-label").innerText(), "Height (cm)");
      assert.equal(await page.locator("#cal-height-label").getAttribute("for"), "cal-height-cm");
      assert.equal(await page.locator("#calorie-result").isVisible(), false);
      assert.equal(await page.locator("#cal-age").evaluate(el => el === document.activeElement), true, "Reset should return focus to age");
      await page.waitForTimeout(100);
      assert.deepEqual(nonGetRequests, [], "Calculations must not send network requests");
      assert.deepEqual(measurementLeaks, [], "Measurements and calculated results must not appear in analytics or other request payloads");
      const privacy = await page.evaluate(() => ({ query: location.search, hash: location.hash, keys: Object.keys(localStorage).filter(key => /calorie|weight|height|age/i.test(key)), sessionKeys: Object.keys(sessionStorage).filter(key => /calorie|weight|height|age/i.test(key)), cookie: document.cookie }));
      assert.equal(privacy.query, "");
      assert.equal(privacy.hash, "");
      assert.deepEqual(privacy.keys, []);
      assert.deepEqual(privacy.sessionKeys, []);
      assert.doesNotMatch(privacy.cookie, /calorie|weight|height|age/i);
      assert.deepEqual(errors, [], "No browser console or page errors at " + viewport.width + "px");
      console.log("Calorie calculator browser checks PASS at " + viewport.width + "x" + viewport.height);
      await page.close();
    }
  } catch (error) {
    failures.push(error.stack || error.message);
  } finally { await browser.close(); }
  if (failures.length) { failures.forEach(message => console.error(message)); process.exitCode = 1; }
  else console.log("Adult calorie calculator browser, privacy and responsive checks: PASS");
})();
