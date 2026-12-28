"use strict";

const assert = require("node:assert/strict");
const { chromium } = require("playwright");

const BASE_URL = (process.env.BASE_URL || "http://127.0.0.1:4174").replace(/\/+$/, "");
const ROUTES = [
  "/",
  "/calorie-calculator/",
  "/zakat-calculator/",
  "/bmi-calculator/",
  "/emi-calculator/",
  "/contact/",
  "/accessibility/"
];
const WIDTHS = [320, 360, 390, 640, 768, 1280];
const FOCUSABLE = [
  "a[href]",
  "button:not([disabled])",
  'input:not([disabled]):not([type="hidden"]):not([type="radio"])',
  'input[type="radio"]:checked:not([disabled])',
  "select:not([disabled])",
  "textarea:not([disabled])",
  "summary",
  '[tabindex]:not([tabindex="-1"])'
].join(",");

(async () => {
  const browser = await chromium.launch({
    headless: true,
    executablePath: process.env.CHROME_BIN || undefined,
    args: ["--no-sandbox", "--disable-dev-shm-usage"]
  });
  const failures = [];

  try {
    for (const route of ROUTES) {
      const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
      const errors = [];
      const carouselAssetResponses = [];
      page.on("pageerror", error => errors.push(error.message));
      page.on("response", response => {
        if (response.url().includes("calculator-carousel-a11y.js")) {
          carouselAssetResponses.push({ status: response.status(), url: response.url() });
        }
      });

      const response = await page.goto(BASE_URL + route, { waitUntil: "domcontentloaded", timeout: 20000 });
      assert.equal(response && response.status(), 200, route + " must return HTTP 200");
      const navInit = await page.evaluate(() => {
        const nav = document.querySelector("nav.ca-site-nav");
        const carousel = nav && nav.querySelector(".ca-calculator-carousel");
        const track = carousel && carousel.querySelector(".ca-calculator-track");
        const duplicate = track && track.querySelector('.ca-calculator-group[data-tool-set="duplicate"]');
        return {
          scriptTag: [...document.scripts].some(script => script.src.includes("calculator-carousel-a11y.js")),
          navFound: !!nav,
          carouselFound: !!carousel,
          trackFound: !!track,
          duplicateFound: !!duplicate,
          initialAnimationName: track && getComputedStyle(track).animationName,
          duplicateAriaHidden: duplicate && duplicate.getAttribute("aria-hidden") === "true",
          duplicateInert: duplicate && duplicate.inert === true,
          primaryLinksInNav: nav ? nav.querySelectorAll('.ca-calculator-group[data-tool-set="primary"] a[href]').length : 0
        };
      });
      console.log("KEYBOARD_NAV_INIT " + JSON.stringify({ route, navInit, carouselAssetResponses }));
      if (navInit.navFound) {
        assert.equal(navInit.carouselFound, true, route + " site navigation must expose its calculator shortcut carousel");
        assert.equal(navInit.trackFound, true, route + " calculator shortcut carousel must expose its track");
        if (!navInit.duplicateFound) {
          assert.equal(navInit.initialAnimationName, "none", route + " single-group shortcut carousel must not run the duplicate-group marquee");
        }
        if (navInit.navFound) {
        assert.equal(navInit.primaryLinksInNav, 17, route + " pages with the calculator shortcut navigation must expose all 17 primary links");
      } else {
        assert.equal(navInit.carouselFound, false, route + " must not report a carousel when the shared navigation is absent");
      }
        if (navInit.duplicateFound) {
          assert.equal(navInit.duplicateAriaHidden, true, route + " decorative duplicate carousel group must be hidden from assistive technology");
          assert.equal(navInit.duplicateInert, true, route + " decorative duplicate carousel group must be removed from keyboard interaction");
        }
      }

      if (route === "/bmi-calculator/") {
        for (const groupName of ["bmi-weight-unit", "bmi-height-unit"]) {
          const checkedRadio = page.locator('input[type="radio"][name="' + groupName + '"]:checked');
          const initialValue = await checkedRadio.getAttribute("value");
          assert.ok(initialValue, groupName + " must have one initially selected radio option");
          await checkedRadio.focus();
          await page.keyboard.press("ArrowRight");
          const nextValue = await page.locator('input[type="radio"][name="' + groupName + '"]:checked').getAttribute("value");
          assert.notEqual(nextValue, initialValue, groupName + " must move selection with ArrowRight");
          await page.keyboard.press("ArrowLeft");
          const restoredValue = await page.locator('input[type="radio"][name="' + groupName + '"]:checked').getAttribute("value");
          assert.equal(restoredValue, initialValue, groupName + " must restore selection with ArrowLeft");
        }
        console.log("BMI_RADIO_KEYBOARD_PASS " + JSON.stringify({ route, groups: 2 }));
      }

      const focusable = await page.locator(FOCUSABLE).evaluateAll(elements => {
        let index = 0;
        return elements.filter(element => {
          const style = getComputedStyle(element);
          const hiddenAncestor = element.closest('[aria-hidden="true"],[inert]');
          const decorativeMarqueeClone = element.closest('.ca-calculator-group[data-tool-set="duplicate"]');
          const closedDetailsAncestor = element.closest("details:not([open])") && !element.matches("summary");
          const disabledByFieldset = element.closest("fieldset[disabled]");
          const visible = !hiddenAncestor && !decorativeMarqueeClone && !closedDetailsAncestor && !disabledByFieldset && element.tabIndex >= 0 &&
            element.getClientRects().length > 0 &&
            style.display !== "none" &&
            style.visibility !== "hidden" &&
            Number(style.opacity) > 0;
          if (!visible) return false;
          element.setAttribute("data-a11y-keyboard-index", String(index));
          index += 1;
          return true;
        }).map(element => element.getAttribute("data-a11y-keyboard-index"));
      });

      assert.ok(focusable.length > 0, route + " must expose keyboard-focusable navigation or controls");
      await page.evaluate(() => {
        if (document.activeElement && document.activeElement !== document.body) {
          document.activeElement.blur();
        }
        window.scrollTo(0, 0);
      });

      const reached = new Set();
      const navFocusStates = [];
      let firstFocusChecked = false;
      for (let step = 0; step < focusable.length + 2; step += 1) {
        await page.keyboard.press("Tab");
        const active = await page.evaluate(() => {
          const element = document.activeElement;
          if (!element) return null;
          const style = getComputedStyle(element);
          return {
            index: element.getAttribute("data-a11y-keyboard-index"),
            focusVisible: element.matches(":focus-visible"),
            outlineWidth: Number.parseFloat(style.outlineWidth) || 0,
            outlineStyle: style.outlineStyle,
            outlineColor: style.outlineColor,
            boxShadow: style.boxShadow
          };
        });
        if (!active || active.index === null) {
          const navState = await page.evaluate(() => {
            const nav = document.querySelector("nav.ca-site-nav");
            const carousel = nav && nav.querySelector(".ca-calculator-carousel");
            const track = carousel && carousel.querySelector(".ca-calculator-track");
            const duplicate = track && track.querySelector('.ca-calculator-group[data-tool-set="duplicate"]');
            return {
              focusInNav: !!nav && nav.contains(document.activeElement),
              inlineAnimation: track && track.style.animation,
              animationName: track && getComputedStyle(track).animationName,
              duplicateHidden: duplicate && duplicate.hidden,
              carouselOverflowX: carousel && getComputedStyle(carousel).overflowX,
              carouselScrollLeft: carousel && carousel.scrollLeft
            };
          });
          if (navState.focusInNav) navFocusStates.push(navState);
          continue;
        }
        reached.add(active.index);
        const navState = await page.evaluate(() => {
          const nav = document.querySelector("nav.ca-site-nav");
          const carousel = nav && nav.querySelector(".ca-calculator-carousel");
          const track = carousel && carousel.querySelector(".ca-calculator-track");
          const duplicate = track && track.querySelector('.ca-calculator-group[data-tool-set="duplicate"]');
          return {
            focusInNav: !!nav && nav.contains(document.activeElement),
            inlineAnimation: track && track.style.animation,
            animationName: track && getComputedStyle(track).animationName,
            duplicateHidden: duplicate && duplicate.hidden,
            carouselOverflowX: carousel && getComputedStyle(carousel).overflowX,
            carouselScrollLeft: carousel && carousel.scrollLeft
          };
        });
        if (navState.focusInNav) navFocusStates.push(navState);
        if (!firstFocusChecked) {
          firstFocusChecked = true;
          const outlineVisible = active.outlineWidth > 0 &&
            active.outlineStyle !== "none" &&
            active.outlineColor !== "rgba(0, 0, 0, 0)";
          const shadowVisible = active.boxShadow !== "none";
          assert.equal(active.focusVisible, true, route + " first keyboard stop must match :focus-visible");
          assert.ok(outlineVisible || shadowVisible, route + " first keyboard stop must have a visible focus indicator");
        }
      }

      if (navInit.navFound) {
        assert.ok(
          navFocusStates.some(state =>
            state.animationName === "none" &&
            state.carouselOverflowX === "auto" &&
            (!navInit.duplicateFound || state.duplicateHidden === true)
          ),
          route + " must pause the shortcut marquee and hide any decorative clone before keyboard navigation reaches its links: " +
            JSON.stringify(navFocusStates.slice(0, 3))
        );
      }
      console.log("KEYBOARD_NAV_FOCUS_STATE " + JSON.stringify({ route, navFocusStates: navFocusStates.slice(0, 3) }));

      // The homepage all-tools disclosure is collapsed by default. Its links
      // are intentionally absent from the default Tab order until opened.
      if (route === "/") {
        const detailsMenu = page.locator("#ca-all-tools-menu");
        const menuCount = await detailsMenu.count();
        const menuHrefs = await detailsMenu.locator("a[href]").evaluateAll(elements =>
          elements.map(element => element.getAttribute("href"))
        );
        console.log("ALL_TOOLS_MENU_DEBUG " + JSON.stringify({ route, menuCount, menuLinks: menuHrefs.length }));
        assert.equal(menuCount, 1, "Homepage all-tools disclosure must exist");
        assert.equal(menuHrefs.length, 17, "Homepage all-tools disclosure must contain all 17 calculator links");
        const menuSummary = detailsMenu.locator(":scope > summary");
        await menuSummary.focus();
        assert.equal(await menuSummary.evaluate(element => document.activeElement === element), true, "Homepage all-tools summary must receive keyboard focus");
        await menuSummary.press("Space");
        if (!(await detailsMenu.evaluate(element => element.open))) {
          await menuSummary.press("Enter");
        }
        assert.equal(await detailsMenu.evaluate(element => element.open), true, "Homepage all-tools disclosure must open from the keyboard");
        const reachedMenu = new Set();
        for (let step = 0; step < menuHrefs.length; step += 1) {
          await page.keyboard.press("Tab");
          const href = await page.evaluate(() => document.activeElement && document.activeElement.getAttribute("href"));
          if (href && menuHrefs.includes(href)) reachedMenu.add(href);
        }
        const missingMenu = menuHrefs.filter(href => !reachedMenu.has(href));
        assert.deepEqual(missingMenu, [], "Homepage all-tools disclosure links must be Tab reachable when opened");
        console.log("ALL_TOOLS_MENU_KEYBOARD_PASS " + JSON.stringify({ route, links: reachedMenu.size }));
        await detailsMenu.evaluate(element => { element.open = false; });
      }
      const missing = focusable.filter(index => !reached.has(index));
      if (missing.length) {
        const details = await page.evaluate(indices =>
          [...document.querySelectorAll("[data-a11y-keyboard-index]")]
            .filter(element => indices.includes(element.getAttribute("data-a11y-keyboard-index")))
            .map(element => ({
              index: element.getAttribute("data-a11y-keyboard-index"),
              tag: element.tagName.toLowerCase(),
              text: (element.innerText || element.getAttribute("aria-label") || element.getAttribute("placeholder") || "").trim().slice(0, 70),
              href: element.getAttribute("href"),
              tabIndex: element.tabIndex,
              role: element.getAttribute("role"),
              ariaHidden: element.getAttribute("aria-hidden")
            })), missing);
        assert.deepEqual(missing, [], route + " contains visible focusable elements unreachable by Tab: " + JSON.stringify(details));
      }

      for (const width of WIDTHS) {
        await page.setViewportSize({ width, height: 800 });
        const metrics = await page.evaluate(() => ({
          viewport: window.innerWidth,
          document: document.documentElement.scrollWidth,
          body: document.body.scrollWidth
        }));
        if (metrics.document > metrics.viewport + 1 || metrics.body > metrics.viewport + 1) {
          failures.push({ route, width, metrics });
        }
      }

      await page.locator("html").evaluate(element => {
        element.querySelectorAll("[data-a11y-keyboard-index]").forEach(node => {
          node.removeAttribute("data-a11y-keyboard-index");
        });
      });
      assert.deepEqual(errors, [], route + " must not produce uncaught browser errors");
      await page.close();
    }
  } finally {
    await browser.close();
  }

  assert.deepEqual(failures, [], "WCAG reflow widths must not introduce horizontal page overflow: " + JSON.stringify(failures));
  console.log(
    "PASS: keyboard Tab reachability and visible focus indicator checked on " +
    ROUTES.length + " production-equivalent routes; reflow checked at " +
    WIDTHS.join(", ") + " CSS-pixel widths."
  );
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
