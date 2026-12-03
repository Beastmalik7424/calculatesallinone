"use strict";

const assert = require("node:assert/strict");
const { chromium } = require("playwright");

const BASE_URL = (process.env.BASE_URL || "http://127.0.0.1:4174").replace(/\/+$/, "");
const ROUTES = ["/ar/", "/es/", "/fr/", "/hi/", "/math/", "/money/", "/time/"];

(async () => {
  const browser = await chromium.launch({ headless: true, executablePath: process.env.CHROME_BIN || undefined, args: ["--no-sandbox", "--disable-dev-shm-usage"] });
  const failures = [];
  let checkedLinks = 0;
  try {
    for (const route of ROUTES) {
      const page = await browser.newPage({ viewport: { width: 1366, height: 900 } });
      const errors = [];
      page.on("pageerror", error => errors.push(error.message));
      const response = await page.goto(BASE_URL + route, { waitUntil: "load", timeout: 20000 });
      assert.equal(response && response.status(), 200, route + " must return HTTP 200");
      for (const theme of ["light", "dark"]) {
        await page.evaluate(dark => document.documentElement.classList.toggle("dark", dark), theme === "dark");
        const result = await page.evaluate(() => {
          const parse = value => {
            const match = value.match(/rgba?\(([^)]+)\)/);
            if (!match) return null;
            const parts = match[1].split(",").map(item => Number.parseFloat(item.trim()));
            return { r: parts[0], g: parts[1], b: parts[2], a: parts.length > 3 ? parts[3] : 1 };
          };
          const blend = (top, bottom) => {
            const a = top.a + bottom.a * (1 - top.a);
            if (!a) return { r: 0, g: 0, b: 0, a: 0 };
            return {
              r: (top.r * top.a + bottom.r * bottom.a * (1 - top.a)) / a,
              g: (top.g * top.a + bottom.g * bottom.a * (1 - top.a)) / a,
              b: (top.b * top.a + bottom.b * bottom.a * (1 - top.a)) / a,
              a
            };
          };
          const channel = value => {
            value /= 255;
            return value <= 0.04045 ? value / 12.92 : Math.pow((value + 0.055) / 1.055, 2.4);
          };
          const luminance = color => 0.2126 * channel(color.r) + 0.7152 * channel(color.g) + 0.0722 * channel(color.b);
          const contrast = (first, second) => {
            const a = luminance(first), b = luminance(second);
            return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
          };
          const visible = element => {
            const style = getComputedStyle(element);
            const rect = element.getBoundingClientRect();
            return rect.width > 0 && rect.height > 0 && style.display !== "none" &&
              style.visibility !== "hidden" && Number(style.opacity) > 0 &&
              !element.closest("[aria-hidden='true'],script,style,noscript,svg");
          };
          const results = [];
          for (const anchor of document.querySelectorAll("a[href]")) {
            if (!visible(anchor) || !(anchor.innerText || "").trim()) continue;
            const foreground = parse(getComputedStyle(anchor).color);
            if (!foreground || foreground.a < 0.999) continue;
            const ancestors = [];
            for (let current = anchor; current; current = current.parentElement) ancestors.unshift(current);
            let background = { r: 255, g: 255, b: 255, a: 0 };
            for (const ancestor of ancestors) {
              const layer = parse(getComputedStyle(ancestor).backgroundColor);
              if (layer && layer.a > 0) background = blend(layer, background);
            }
            if (background.a < 0.999) {
              results.push({ unresolved: true, text: anchor.innerText.trim().slice(0, 70), href: anchor.getAttribute("href") });
              continue;
            }
            const style = getComputedStyle(anchor);
            const large = Number.parseFloat(style.fontSize) >= 24 ||
              (Number.parseFloat(style.fontSize) >= 18.66 && Number.parseInt(style.fontWeight, 10) >= 700);
            const threshold = large ? 3 : 4.5;
            const ratio = contrast(foreground, background);
            results.push({
              ratio: Math.round(ratio * 100) / 100,
              threshold,
              text: anchor.innerText.trim().replace(/\s+/g, " ").slice(0, 70),
              href: anchor.getAttribute("href")
            });
          }
          const checked = results.filter(item => !item.unresolved);
          return {
            count: results.length,
            checked: checked.length,
            unresolved: results.filter(item => item.unresolved),
            lowest: checked.sort((a, b) => a.ratio - b.ratio).slice(0, 3),
            failures: checked.filter(item => item.ratio + 0.01 < item.threshold)
          };
        });
        checkedLinks += result.checked;
        console.log("LINK_CONTRAST " + route + " " + theme + " " + JSON.stringify(result));
        if (result.unresolved.length) failures.push({ route, theme, issue: "Anchor background unresolved", examples: result.unresolved });
        if (result.failures.length) failures.push({ route, theme, issue: "Anchor text below WCAG contrast threshold", examples: result.failures });
      }
      if (errors.length) failures.push({ route, issue: "Browser runtime errors", errors });
      await page.close();
    }
  } finally {
    await browser.close();
  }
  console.log("LINK_CONTRAST_TOTAL routes=" + ROUTES.length + " themes=2 checkedLinks=" + checkedLinks + " failures=" + failures.length);
  assert.deepEqual(failures, [], "Requested locale/category link contrast checks failed: " + JSON.stringify(failures, null, 2));
  console.log("PASS: all visible links on /ar/, /es/, /fr/, /hi/, /math/, /money/ and /time/ meet WCAG AA in light and dark themes.");
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
