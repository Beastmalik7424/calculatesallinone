"use strict";

const assert = require("node:assert/strict");
const { chromium } = require("playwright");
function isExpectedGooglePreferredSourceReportOnlyNotice(text) {
  return text.startsWith('Framing \'https://news.google.com/\' violates the following report-only Content Security Policy directive: "frame-ancestors \'self\'".') &&
    text.includes("The violation has been logged, but no further action has been taken.");
}


const base = (process.env.BASE_URL || "http://127.0.0.1:4174").replace(/\/$/, "");
const viewports = [
  { width: 320, height: 568 },
  { width: 390, height: 844 },
  { width: 1366, height: 768 }
];

(async () => {
  const browser = await chromium.launch({ headless: true, args: ["--no-sandbox"] });
  try {
    for (const viewport of viewports) {
      const page = await browser.newPage({ viewport, deviceScaleFactor: 1 });
      const errors = [];
      page.on("console", msg => {
        if (msg.type() === "error" && !isExpectedGooglePreferredSourceReportOnlyNotice(msg.text())) errors.push("console: " + msg.text());
      });
      page.on("pageerror", error => errors.push("pageerror: " + error.message));

      const response = await page.goto(base + "/years-to-days-calculator/", {
        waitUntil: "load",
        timeout: 30000
      });
      assert.equal(response && response.status(), 200, "Years-to-Days page must return HTTP 200");

      const layout = await page.evaluate(() => {
        const form = document.querySelector("#years-days-form");
        const input = document.querySelector("#yd-value");
        const submit = document.querySelector("#yd-submit");
        if (!form || !input || !submit) return { missing: true };
        const formBox = form.getBoundingClientRect();
        const inputBox = input.getBoundingClientRect();
        const submitBox = submit.getBoundingClientRect();
        return {
          missing: false,
          horizontalOverflow: document.documentElement.scrollWidth > window.innerWidth + 2,
          formFits: formBox.width <= window.innerWidth + 2,
          inputFits: inputBox.width <= window.innerWidth + 2,
          submitFits: submitBox.width <= window.innerWidth + 2,
          inputVisible: inputBox.width > 0 && inputBox.height > 0,
          submitVisible: submitBox.width > 0 && submitBox.height > 0
        };
      });
      assert.equal(layout.missing, false, "Years-to-Days controls must exist");
      assert.equal(layout.horizontalOverflow, false, "Page must not overflow horizontally at " + viewport.width + "px");
      assert.equal(layout.formFits, true, "Calculator form must fit the viewport at " + viewport.width + "px");
      assert.equal(layout.inputFits, true, "Value input must fit the viewport at " + viewport.width + "px");
      assert.equal(layout.submitFits, true, "Submit button must fit the viewport at " + viewport.width + "px");
      assert.equal(layout.inputVisible, true, "Value input must be visible");
      assert.equal(layout.submitVisible, true, "Submit button must be visible");

      const form = page.locator("#years-days-form");
      const direction = page.locator("#yd-direction");
      const method = page.locator("#yd-method");
      const value = page.locator("#yd-value");
      const result = page.locator("#yd-result");
      assert.equal(await value.getAttribute("type"), "text",
        "the generated input must be text-capable before focus");
      assert.equal(await value.getAttribute("inputmode"), "text",
        "the generated input must offer a text-capable mobile keyboard before focus");
      const submit = () => form.locator('button[type="submit"]').click();

      // Forward conversion: Gregorian average and fixed Julian year.
      await direction.selectOption("years-to-days");
      await method.selectOption("365.2425");
      // Plain numeric inputs remain supported for the common query quantities.
      for (const [years, expected] of [
        ["5", /1,826\.2125 days for 5 years/],
        ["10", /3,652\.425 days for 10 years/],
        ["13", /4,748\.1525 days for 13 years/]
      ]) {
        await value.fill(years);
        await submit();
        assert.match(await result.innerText(), expected, years + " years must use the Gregorian mean");
        if (years === "5") {
          for (const phrase of ["5 years", "How many days are in 5 years?"]) {
            await value.fill(phrase);
            await submit();
            assert.match(await result.innerText(), /1,826\.2125 days for 5 years/,
              "the same field must accept this natural-language input: " + phrase);
          }
          for (const ambiguous of ["5 years and 2 years", "5 years in 2026", "5 years and a half"]) {
            await value.fill(ambiguous);
            await submit();
            assert.match(await result.innerText(), /use one number and one years unit|Enter a valid years-to-days input/i,
              "ambiguous or mixed-unit input must be rejected: " + ambiguous);
          }
          await value.fill("5 years from today");
          await submit();
          assert.match(await result.innerText(), /date-based interval or a future\/past date/i,
            "date-relative input must be routed away from a fixed-duration conversion");
        }
      }
      await value.fill("2.5");
      await submit();
      assert.match(await result.innerText(), /913\.10625 days for 2\.5 years/, "fractional years must preserve the Gregorian mean");
      await value.fill("How many days are in 2.5 years?");
      await submit();
      assert.match(await result.innerText(), /913\.10625 days for 2\.5 years/,
        "the full GSC fractional-years question must be accepted");
      await method.selectOption("365");
      await value.fill("5");
      await submit();
      assert.ok((await result.innerText()).includes("1,825 days for 5 years (365-day year)"),
        "fixed-year result must include a readable sentence identifying the day total, input years and selected method");
      // Month-only and compound duration questions must be converted, not rejected
      // or silently reduced to the year component.
      await method.selectOption("365.2425");
      for (const phrase of [
        "24 months in days",
        "How many days are in 24 months?",
        "24 months mn kitnay days hoty hn",
        "24 mahine mein kitne din hote hain",
        "۲۴ مہینے میں کتنے دن ہوتے ہیں؟",
        "24 mo to days"
      ]) {
        await value.fill(phrase);
        await submit();
        assert.match(await result.innerText(), /24 months = 730\.485 days/,
          "month-to-day questions must use the selected Gregorian average: " + phrase);
        assert.match(await result.innerText(), /30-day-per-month estimate gives 720 days/i,
          "month conversion must disclose the alternative 30-day convention: " + phrase);
      }
      for (const phrase of [
        "2 years and 10 months in days",
        "2 years 10 months to days",
        "2 saal aur 10 mahine mn kitnay din hoty hn",
        "۲ سال اور ۱۰ مہینے میں کتنے دن ہوتے ہیں؟"
      ]) {
        await value.fill(phrase);
        await submit();
        assert.match(await result.innerText(), /2 years and 10 months = 1,034\.85375 days/,
          "compound year/month questions must include both quantities: " + phrase);
      }
      // Multi-target month and compound inputs must return every requested unit.
      await method.selectOption("365.2425");
      await value.fill("24 months in weeks and hours");
      await submit();
      assert.match(await result.innerText(), /730\.485 days/);
      assert.match(await result.innerText(), /104\.355 weeks/);
      assert.match(await result.innerText(), /17,531\.64 hours/,
        "month conversions must expose derived weeks and hours, not only days");
      await value.fill("2 years and 10 months in weeks and hours");
      await submit();
      assert.match(await result.innerText(), /1,034\.85375 days/);
      assert.match(await result.innerText(), /147\.83625 weeks/);
      assert.match(await result.innerText(), /24,836\.49 hours/,
        "compound conversions must expose derived weeks and hours, not only days");
      // Reverse-order compounds and unsafe signed/ambiguous inputs.
      await method.selectOption("365.2425");
      await value.fill("10 months and 2 years in days");
      await submit();
      assert.match(await result.innerText(), /2 years and 10 months = 1,034\.85375 days/,
        "reverse-order compound durations must preserve both source quantities");
      for (const phrase of ["-24 months in days", "minus 24 months in days"]) {
        await value.fill(phrase);
        await submit();
        assert.doesNotMatch(await result.innerText(), /24 months =/,
          "negative month inputs must never be converted as a positive duration: " + phrase);
      }
      await value.fill("2 years and 10 months and 5 days in days");
      await submit();
      assert.match(await result.innerText(), /2 years, 10 months and 5 days = 1,039\.85375 days/,
        "three-component durations must include years, months and days");
      await value.fill("13 months and 15 days to years and days");
      await submit();
      assert.match(await result.innerText(), /13 months and 15 days = 410\.679375 days.*1\.12440194 average years/,
        "month/day autocomplete intent must return a labeled average result");
      // Calendar mode must count real elapsed days from the visible start date.
      await method.selectOption("calendar");
      await page.locator("#yd-start-date").fill("2024-01-01");
      await value.fill("24 months in days");
      await submit();
      assert.match(await result.innerText(), /24 calendar months = 731 days/);
      assert.match(await result.innerText(), /Start: 2024-01-01/);
      await value.fill("2 years and 10 months in days");
      await submit();
      assert.match(await result.innerText(), /34 calendar months = 1,035 days/);
      // Fractional calendar months are not whole calendar intervals.
      await value.fill("2.5 months in days");
      await submit();
      assert.match(await result.innerText(), /whole number of months.*average method/i);
      await page.locator("#yd-start-date").fill("2024-01-31");
      await value.fill("1 month and 1 day in days");
      await submit();
      assert.match(await result.innerText(), /1 calendar month and 1 day = 30 calendar days.*End \(exclusive\): 2024-03-01/,
        "exact month-plus-day intervals must apply calendar month clipping and singular unit labels");
      await value.fill("1 day and 1 month in days");
      await submit();
      assert.match(await result.innerText(), /1 calendar month and 1 day = 30 calendar days.*End \(exclusive\): 2024-03-01/,
        "reverse-order month/day inputs must preserve exact calendar mode and both components");
      assert.equal(await page.locator("#yd-direction").inputValue(), "years-to-days",
        "a month/day compound must remain in forward mode even when its day component appears first");
      await page.locator("#yd-start-date").fill("2024-01-01");
      await value.fill("2 years and 10 months and 5 days in days");
      await submit();
      assert.match(await result.innerText(), /2 years, 10 months and 5 days = 1,040 calendar days.*End \(exclusive\): 2026-11-06/,
        "exact three-component durations must count actual Gregorian days from the start date");
      await value.fill("1 year and 1 month and 1 day in days");
      await submit();
      assert.match(await result.innerText(), /1 year, 1 month and 1 day = 398 calendar days/,
        "exact three-component results must use singular labels when each component equals one");
      await method.selectOption("365.2425");
      await value.fill("1 year and 1 month and 1 day in days");
      await submit();
      assert.match(await result.innerText(), /1 year, 1 month and 1 day = 396\.679375 days/,
        "average three-component results must use singular labels when each component equals one");
      await value.fill("1 month and 1 day in days");
      await submit();
      assert.match(await result.innerText(), /1 month and 1 day = 31\.436875 days/,
        "average month-plus-day results must use singular labels when each component equals one");
      // GSC question variants, Roman Urdu and Urdu-script inputs use the same field.
      await method.selectOption("365");
      for (const [phrase, expected] of [
        ["11years in days", /4,015 days for 11 years/],
        ["5 years is equal to how many days", /1,825 days for 5 years/],
        ["15 saal mn kitnay din hoty hn", /5,475 days for 15 years/],
        ["۱۵ سال میں کتنے دن ہوتے ہیں؟", /5,475 days for 15 years/]
      ]) {
        await value.fill(phrase);
        await submit();
        assert.match(await result.innerText(), expected, "supported question input must return a grounded conversion: " + phrase);
      }
      for (const [phrase, expected] of [
        ["15 year mn kitnay month hoty hn", /15 years = 180 months/],
        ["How many months are in 2.5 years?", /2.5 years = 30 months/],
        ["۱۵ سال میں کتنے مہینے ہوتے ہیں؟", /15 years = 180 months/]
      ]) {
        await value.fill(phrase);
        await submit();
        assert.match(await result.innerText(), expected, "years-to-months questions must use exact 12-month calendar arithmetic: " + phrase);
      }
      await value.fill("How many hours are in 5 years?");
      await submit();
      assert.match(await result.innerText(), /43,800 hours/, "hours questions must expose the calculated hours");
      await value.fill("How many weeks are in 5 years?");
      await submit();
      assert.match(await result.innerText(), /260\.71428571 weeks/, "weeks questions must expose the calculated weeks");
      for (const [phrase, expected] of [
        ["five years in days", /1,825 days for 5 years/],
        ["14 thousand days to years", /14,000 days = .* years/],
        ["21k days to years", /21,000 days = .* years/],
        ["1 million days to years", /1,000,000 days = .* years/]
      ]) {
        await value.fill(phrase);
        await submit();
        assert.match(await result.innerText(), expected, "spoken or scaled quantities must be normalized safely: " + phrase);
      }
      await value.fill("1.3 million days to years");
      await submit();
      assert.match(await result.innerText(), /Enter a number of days from 0 to 1,000,000/,
        "scaled values above the supported limit must be rejected");
      await method.selectOption("365.2425");
      await value.fill("2 years and 10 months in days");
      await submit();
      assert.match(await result.innerText(), /2 years and 10 months = 1,034\.85375 days/,
        "mixed years/months must include both quantities in the average conversion");
      await value.fill("How many years are in 4,745 days?");
      await submit();
      assert.equal(await direction.inputValue(), "days-to-years",
        "source-unit inference must switch the direction for a reverse question");
      assert.match(await result.innerText(), /4,745 days = .* years/,
        "reverse natural-language question must return years");
      await value.fill("How many hours are in 4,745 days?");
      await submit();
      assert.match(await result.innerText(), /113,880 hours/,
        "reverse derived-unit question must return exact hours from whole days");
      await direction.selectOption("years-to-days");
      await method.selectOption("365.2425");

      await method.selectOption("365");
      await value.fill("10");
      await submit();
      assert.match(await result.innerText(), /3,650 days for 10 years/, "fixed 365-day years must remain available");
      await method.selectOption("365.2425");
      await value.fill("0");
      await submit();
      assert.match(await result.innerText(), /0 days for 0 years/, "zero years must convert to zero days");
      await value.fill("0.5");
      await submit();
      assert.match(await result.innerText(), /182\.62125 days for 0\.5 years/, "decimal years must retain the selected Gregorian mean");
      await value.fill("1.000000001");
      await submit();
      assert.match(await result.innerText(), /365\.24250037 days for 1 year/,
        "singular labels must match a quantity rounded to one in the displayed result");
      await value.fill("1.000000006");
      await submit();
      assert.match(await result.innerText(), /365\.24250219 days for 1\.00000001 years/,
        "quantities displayed above one must retain plural labels");
      await value.fill("0.019165349046181647");
      await submit();
      assert.match(await result.innerText(), /1 week;/,
        "forward derived units must use the singular label when a near-one week count rounds to one");
      await value.fill("1000000");
      await submit();
      assert.match(await result.innerText(), /365,242,500 days for 1,000,000 years/, "maximum supported year input must remain finite and accurate");
      await value.fill("1000001");
      await submit();
      assert.match(await result.innerText(), /Enter a number from 0 to 1,000,000/, "values above the supported maximum must be rejected");
      for (const invalid of ["-1", "-5 years", "1000000000000", ""]) {
        await value.fill(invalid);
        await submit();
        assert.match(await result.innerText(), /Enter a number from 0 to 1,000,000/,
          "invalid, negative, empty and 1e12 year inputs must be rejected: " + invalid);
      }
      await value.fill("not-a-number");
      await submit();
      assert.match(await result.innerText(), /Enter a number from 0 to 1,000,000/,
        "non-numeric year input must be rejected without NaN or Infinity");
      await value.fill("10");
      await submit();
      assert.match(await result.innerText(), /3,652\.425 days for 10 years/,
        "calculator must recover cleanly after invalid input");
      await value.fill("80");
      await submit();
      assert.match(await result.innerText(), /29,219\.4 days for 80 years/);
      await value.fill("19");
      await submit();
      assert.match(await result.innerText(), /6,939\.6075 days for 19 years/);
      await value.fill("30");
      await submit();
      assert.match(await result.innerText(), /10,957\.275 days for 30 years/);

      await value.fill("80");
      await method.selectOption("365.25");
      await submit();
      assert.match(await result.innerText(), /29,220 days for 80 years/);

      // Reverse conversion: average months are explicitly estimates, not calendar months.
      await direction.selectOption("days-to-years");
      await method.selectOption("365.2425");
      await value.fill("0");
      await submit();
      assert.match(await result.innerText(), /0 days = 0 years/);
      await method.selectOption("365");
      for (const phrase of ["1,825 days", "How many years are in 1,825 days?"]) {
        await value.fill(phrase);
        await submit();
        assert.match(await result.innerText(), /1,825 days = 5 years/,
          "the same field must accept this reverse conversion phrase: " + phrase);
      }
      await method.selectOption("365.2425");
      await value.fill("1.000000001");
      await submit();
      assert.match(await result.innerText(), /^1 day =/,
        "reverse input labels must match the rounded displayed quantity");
      await value.fill("6.999999999");
      await submit();
      assert.match(await result.innerText(), /Equivalent to 1 week,/,
        "derived unit labels must match the rounded displayed quantity");
      await value.fill("4745 days to years");
      await submit();
      assert.match(await result.innerText(), /4,745 days = 12\.99136875 years/,
        "GSC reverse query must use the complete day count");
      await value.fill("1000000");
      await submit();
      assert.match(await result.innerText(), /1,000,000 days = 2,737\.907/);
      await value.fill("1188");
      await submit();
      assert.match(await result.innerText(), /Approximate breakdown: 3 years, 3 months and 0\.96 days/);
      assert.match(await result.innerText(), /Exact calendar months require a start date/);
      await value.fill("1009");
      await submit();
      assert.match(await result.innerText(), /Approximate breakdown: 2 years, 9 months and 4\.58 days/);

      await method.selectOption("365");
      await value.fill("1009");
      await submit();
      assert.match(await result.innerText(), /2\.76438356 years/);

      // Exact calendar mode counts real leap days and handles a February 29 anniversary.
      await direction.selectOption("years-to-days");
      await method.selectOption("calendar");
      const startDate = page.locator("#yd-start-date");
      await startDate.fill("2024-01-01");
      await value.fill("0");
      await submit();
      assert.match(await result.innerText(), /0 calendar years = 0 days/);
      await value.fill("1.5");
      await submit();
      assert.match(await result.innerText(), /Enter a whole number of years/, "exact calendar mode must reject decimal years");
      await value.fill("4");
      await submit();
      assert.match(await result.innerText(), /1,461 days/);
      assert.match(await result.innerText(), /Leap days included: 1/);

      await startDate.fill("2024-02-29");
      await value.fill("1");
      await submit();
      assert.match(await result.innerText(), /366 days/);
      assert.match(await result.innerText(), /End \(exclusive\): 2025-03-01/);

      // Reverse mode must disable exact calendar mode rather than silently treating it as fixed days.
      await direction.selectOption("days-to-years");
      assert.equal(await page.locator("#yd-calendar-option").isDisabled(), true);
      assert.equal(await page.locator("#yd-exact-fields").isHidden(), true);
      await value.fill("-1");
      await method.selectOption("365.2425");
      await submit();
      assert.match(await result.innerText(), /Enter a number of days from 0 to 1,000,000/);

      const propertyRuns = await page.evaluate(() => {
        const form = document.querySelector("#years-days-form");
        const direction = document.querySelector("#yd-direction");
        const method = document.querySelector("#yd-method");
        const value = document.querySelector("#yd-value");
        const startDate = document.querySelector("#yd-start-date");
        const result = document.querySelector("#yd-result");
        let seed = 20261114;
        const random = () => {
          seed ^= seed << 13; seed ^= seed >>> 17; seed ^= seed << 5;
          return (seed >>> 0) / 4294967296;
        };
        const factors = [365, 365.25, 365.2425];
        let count = 0;
        for (let i = 0; i < 1000; i++) {
          const mode = i % 3;
          let expected;
          let match;
          if (mode === 2) {
            const year = 1900 + Math.floor(random() * 100);
            const month = 1 + Math.floor(random() * 12);
            const lastDay = new Date(Date.UTC(year, month, 0)).getUTCDate();
            const day = 1 + Math.floor(random() * lastDay);
            const years = Math.floor(random() * 20);
            const start = new Date(Date.UTC(year, month - 1, day));
            const end = new Date(start.getTime());
            end.setUTCFullYear(year + years);
            expected = Math.round((end.getTime() - start.getTime()) / 86400000);
            direction.value = "years-to-days";
            direction.dispatchEvent(new Event("change", { bubbles: true }));
            method.value = "calendar";
            method.dispatchEvent(new Event("change", { bubbles: true }));
            startDate.value = String(year).padStart(4, "0") + "-" + String(month).padStart(2, "0") + "-" + String(day).padStart(2, "0");
            value.value = String(years);
            form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
            match = result.textContent.match(/calendar years? = ([\d,]+(?:\.\d+)?) days;/);
          } else {
            const factor = factors[Math.floor(random() * factors.length)];
            if (mode === 0) {
              const years = Math.round(random() * 100000000) / 100;
              direction.value = "years-to-days";
              direction.dispatchEvent(new Event("change", { bubbles: true }));
              method.value = String(factor);
              method.dispatchEvent(new Event("change", { bubbles: true }));
              value.value = String(years);
              expected = years * factor;
              form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
              match = result.textContent.match(/([\d,]+(?:\.\d+)?) days for /);
            } else {
              const days = Math.round(random() * 100000000) / 100;
              direction.value = "days-to-years";
              direction.dispatchEvent(new Event("change", { bubbles: true }));
              method.value = String(factor);
              method.dispatchEvent(new Event("change", { bubbles: true }));
              value.value = String(days);
              expected = days / factor;
              form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
              match = result.textContent.match(/ days = ([\d,]+(?:\.\d+)?) years\./);
            }
          }
          if (!match) throw new Error("Simulation " + i + " produced an unexpected result: " + result.textContent);
          const actual = Number(match[1].replace(/,/g, ""));
          const tolerance = 1e-7 * Math.max(1, Math.abs(expected));
          if (!Number.isFinite(actual) || Math.abs(actual - expected) > tolerance) {
            throw new Error("Simulation " + i + " mismatch: expected " + expected + ", got " + actual);
          }
          count++;
        }
        return count;
      });
      assert.equal(propertyRuns, 1000, "1,000 deterministic fixed-year and exact-calendar simulations must run");
      console.log("Years-to-Days property simulations PASS: " + propertyRuns + " at " + viewport.width + "px");

      if (errors.length) {
        throw new Error("Browser errors at " + viewport.width + "px: " + errors.join("; "));
      }
      console.log("Years-to-Days browser PASS at " + viewport.width + "px");
      await page.close();
    }
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exit(1);
});
