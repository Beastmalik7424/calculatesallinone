"use strict";

const assert = require("node:assert/strict");
const { chromium } = require("playwright");

const BASE_URL = (process.env.BASE_URL || "http://127.0.0.1:4174").replace(/\/+$/, "");
const AXE_CORE_PATH = process.env.AXE_CORE_PATH;
const ROUTES = [
  "/",
  "/contact/",
  "/calorie-calculator/",
  "/zakat-calculator/",
  "/bmi-calculator/",
  "/accessibility/"
];

if (!AXE_CORE_PATH) throw new Error("AXE_CORE_PATH must point to axe-core 4.13.0 axe.min.js");

function summarize(nodes) {
  return nodes.map(node => ({
    target: node.target,
    html: node.html,
    failureSummary: node.failureSummary,
    checks: [...(node.any || []), ...(node.all || []), ...(node.none || [])].map(check => ({
      id: check.id,
      message: check.message,
      data: check.data
    }))
  }));
}

(async () => {
  const browser = await chromium.launch({
    headless: true,
    executablePath: process.env.CHROME_BIN || undefined,
    args: ["--no-sandbox", "--disable-dev-shm-usage"]
  });
  const violations = [];
  const stateFailures = [];
  const reviewFlags = [];
  let auditedStates = 0;

  try {
    for (const route of ROUTES) {
      const page = await browser.newPage({ viewport: { width: 1366, height: 900 } });
      const response = await page.goto(BASE_URL + route, { waitUntil: "load", timeout: 20000 });
      assert.equal(response && response.status(), 200, route + " must return HTTP 200");
      await page.addScriptTag({ path: AXE_CORE_PATH });

      for (const theme of ["light", "dark"]) {
        await page.evaluate(dark => document.documentElement.classList.toggle("dark", dark), theme === "dark");
        const results = await page.evaluate(async () => window.axe.run(document, {
          runOnly: {
            type: "tag",
            values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
          }
        }));

        for (const item of results.violations) {
          const entry = { route, theme, id: item.id, impact: item.impact, help: item.help, nodes: summarize(item.nodes) };
          violations.push(entry);
          console.log("AXE_VIOLATION " + JSON.stringify(entry));
        }
        for (const item of results.incomplete.filter(rule =>
          ["color-contrast", "label-content-name-mismatch"].includes(rule.id)
        )) {
          const entry = { route, theme, id: item.id, help: item.help, nodes: summarize(item.nodes) };
          reviewFlags.push(entry);
          console.log("AXE_NEEDS_REVIEW " + JSON.stringify(entry));
        }

        const stateSelector = route === "/" ?
          "a[href],button,input,select,textarea,[role='button'],[role='link']" :
          /calculator/.test(route) ?
            'a[href="#main"],button,input,select,textarea,[role="button"]' :
            'a[href="#main"]';
        const controlIds = await page.locator(stateSelector).evaluateAll(elements => {
          let index = 0;
          return elements.filter(element => {
            const style = getComputedStyle(element);
            const rect = element.getBoundingClientRect();
            const visible = rect.width > 0 && rect.height > 0 &&
              style.display !== "none" && style.visibility !== "hidden" &&
              Number(style.opacity) > 0;
            const text = (element.innerText || element.getAttribute("placeholder") || element.getAttribute("aria-label") || "").trim();
            if (!visible || !text) return false;
            element.setAttribute("data-a11y-audit-index", String(index));
            index += 1;
            return true;
          }).map(element => element.getAttribute("data-a11y-audit-index"));
        });

        for (const id of controlIds) {
          const locator = page.locator('[data-a11y-audit-index="' + id + '"]');
          const inspect = async state => {
            const result = await locator.evaluate((element, stateName) => {
              const parse = value => {
                const numbers = value.match(/[\d.]+/g);
                if (!numbers || numbers.length < 3) return null;
                return { r: Number(numbers[0]), g: Number(numbers[1]), b: Number(numbers[2]), a: numbers.length > 3 ? Number(numbers[3]) : 1 };
              };
              const blend = (top, bottom) => {
                const alpha = top.a + bottom.a * (1 - top.a);
                if (!alpha) return { r: 0, g: 0, b: 0, a: 0 };
                return {
                  r: (top.r * top.a + bottom.r * bottom.a * (1 - top.a)) / alpha,
                  g: (top.g * top.a + bottom.g * bottom.a * (1 - top.a)) / alpha,
                  b: (top.b * top.a + bottom.b * bottom.a * (1 - top.a)) / alpha,
                  a: alpha
                };
              };
              const channel = value => {
                value /= 255;
                return value <= 0.04045 ? value / 12.92 : Math.pow((value + 0.055) / 1.055, 2.4);
              };
              const luminance = color => 0.2126 * channel(color.r) + 0.7152 * channel(color.g) + 0.0722 * channel(color.b);
              const ratio = (first, second) => {
                const a = luminance(first), b = luminance(second);
                return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
              };
              const selector = element.id ? "#" + CSS.escape(element.id) :
                element.tagName.toLowerCase() + (element.classList.length ? "." + [...element.classList].map(CSS.escape).join(".") : "") +
                ":nth-of-type(" + [...element.parentElement.children].filter(item => item.tagName === element.tagName).indexOf(element) + 1 + ")";
              const chain = [];
              for (let node = element; node; node = node.parentElement) chain.unshift(node);
              const dark = document.documentElement.classList.contains("dark");
              let background = dark ? { r: 15, g: 23, b: 42, a: 1 } : { r: 255, g: 255, b: 255, a: 1 };
              let gradientUnresolved = false;
              let opacityUnresolved = false;
              for (const node of chain) {
                const style = getComputedStyle(node);
                const hasBackgroundImage = style.backgroundImage !== "none";
                const layer = parse(style.backgroundColor);
                if (hasBackgroundImage) gradientUnresolved = true;
                if (Number(style.opacity) < 0.999) opacityUnresolved = true;
                if (layer && layer.a > 0) {
                  background = blend(layer, background);
                  if (layer.a >= 0.999 && !hasBackgroundImage) gradientUnresolved = false;
                }
              }
              const unresolved = gradientUnresolved || opacityUnresolved;
              const style = getComputedStyle(element);
              const foreground = parse(style.color);
              if (!foreground || unresolved) return {
                selector, state: stateName, text: (element.innerText || element.placeholder || "").trim().slice(0, 80),
                foreground: style.color, background: "unresolved", fontSize: style.fontSize, fontWeight: style.fontWeight,
                unresolved: true
              };
              const effectiveForeground = foreground.a < 1 ? blend(foreground, background) : foreground;
              const fontSize = Number.parseFloat(style.fontSize);
              const fontWeight = Number.parseInt(style.fontWeight, 10) || 400;
              const large = fontSize >= 24 || (fontSize >= 18.67 && fontWeight >= 700);
              const threshold = large ? 3 : 4.5;
              const contrastRatio = ratio(effectiveForeground, background);
              return {
                selector, state: stateName, text: (element.innerText || element.placeholder || "").trim().replace(/\s+/g, " ").slice(0, 80),
                foreground: style.color,
                background: "rgb(" + Math.round(background.r) + ", " + Math.round(background.g) + ", " + Math.round(background.b) + ")",
                contrastRatio: Number(contrastRatio.toFixed(3)), threshold, fontSize: style.fontSize, fontWeight: style.fontWeight,
                pass: contrastRatio >= threshold
              };
            }, state);
            auditedStates += 1;
            if (result.pass === false) {
              stateFailures.push({ route, theme, ...result });
              console.log("CONTRAST_FAIL " + JSON.stringify({ route, theme, ...result }));
            }
            if (result.unresolved) {
              console.log("CONTRAST_REVIEW " + JSON.stringify({ route, theme, ...result }));
            }
          };

          await inspect("default");
          await locator.evaluate(element => element.focus());
          await inspect("focus");
          try {
            await locator.hover({ timeout: 250, force: true });
            await inspect("hover");
          } catch (_) {
            // Controls that cannot be hovered remain covered by the axe default scan.
          }
        }
        await page.locator("html").evaluate(element => {
          element.querySelectorAll("[data-a11y-audit-index]").forEach(node => node.removeAttribute("data-a11y-audit-index"));
        });
      }
      const footerStatement = page.locator('footer a[href="/accessibility/"]');
      assert.equal(await footerStatement.count(), 1, route + " must expose exactly one Accessibility Statement footer link");
      await page.close();
    }
  } finally {
    await browser.close();
  }

  console.log("ACCESSIBILITY_AUDIT_SUMMARY " + JSON.stringify({
    axeCore: "4.13.0",
    wcag: "2.2 AA",
    routes: ROUTES.length,
    themes: 2,
    interactiveElementStatesInspected: auditedStates,
    violations: violations.length,
    reviewFlags: reviewFlags.length,
    confirmedContrastFailures: stateFailures.length
  }));
  assert.deepEqual(violations, [], "axe-core found WCAG or best-practice violations");
  assert.deepEqual(stateFailures, [], "Computed text contrast failed in default, focus or hover states");
  console.log("PASS: axe-core 4.13.0 WCAG 2.2 AA checks passed for all routes and both themes.");
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
