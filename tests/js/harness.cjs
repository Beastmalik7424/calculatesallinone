// Loads a built calculator page into jsdom and runs the real production script (public/assets/app.js).
const fs = require("fs");
const path = require("path");
const { JSDOM } = require("jsdom");
const ROOT = path.resolve(__dirname, "..", "..");
const APP_JS = fs.readFileSync(path.join(ROOT, "public", "assets", "app.js"), "utf8");

function load(slug, opts = {}) {
  const html = fs.readFileSync(path.join(ROOT, "public", slug, "index.html"), "utf8");
  const dom = new JSDOM(html, {
    url: "https://calculateallinone.malikadeelbhatti.workers.dev/" + slug + "/",
    runScripts: "outside-only",
    pretendToBeVisual: true,
  });
  const w = dom.window;
  if (opts.clock) {
    // Deterministic clock for the production stopwatch code, which calls performance.now().
    Object.defineProperty(w.performance, "now", { value: () => opts.clock.now, configurable: true });
  }
  w.eval(APP_JS); // production script, unchanged
  // The production script initialises on DOMContentLoaded, which has already fired in this synchronous load.
  w.document.dispatchEvent(new w.Event("DOMContentLoaded", { bubbles: true }));
  return { dom, w, doc: w.document, $: (id) => w.document.getElementById(id) };
}

module.exports = { load, ROOT };
