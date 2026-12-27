const assert = require("node:assert/strict");
const fs = require("node:fs");
const { JSDOM } = require("jsdom");

const html = fs.readFileSync("public/free-online-calculators/index.html", "utf8");
const dom = new JSDOM(html, { runScripts: "outside-only" });
const { document, Event } = dom.window;

const input = document.getElementById("calculator-directory-search");
const results = document.getElementById("calculator-directory-search-status");
const tbody = document.getElementById("calculator-directory-results");

assert.ok(input, "directory must expose a labeled calculator search input");
assert.equal(document.querySelector('label[for="calculator-directory-search"]')?.textContent.trim(), "Search calculators");
assert.match(html, /<script src="\\/assets\\/calculator-directory-search\\.js" defer><\\/script>/);
assert.ok(results, "directory must expose a live result count");
assert.ok(tbody, "directory must expose a stable results table body");
assert.equal(input.getAttribute("type"), "search");
assert.equal(input.getAttribute("aria-controls"), "calculator-directory-results");
assert.equal(results.getAttribute("aria-live"), "polite");

const rows = Array.from(tbody.querySelectorAll("tr"));
assert.equal(rows.length, 19, "search must start with every calculator row present");
const script = fs.readFileSync("static/calculator-directory-search.js", "utf8");
dom.window.eval(script);

function search(query) {
  input.value = query;
  input.dispatchEvent(new Event("input", { bubbles: true }));
  return rows.filter((row) => !row.hidden);
}

let visible = search("percentage");
assert.equal(visible.length, 4, "percentage search should find every tool whose directory text mentions percentages");
assert.ok(visible.every((row) => /percentage/i.test(row.textContent)));

visible = search("HEALTH");
assert.equal(visible.length, 2, "search should match category names case-insensitively");
assert.ok(visible.every((row) => /health/i.test(row.textContent)));

visible = search("zakat");
assert.equal(visible.length, 1, "search should find the Zakat calculator");
assert.match(visible[0].textContent, /Zakat Calculator/);

visible = search("no-such-calculator");
assert.equal(visible.length, 0, "unmatched searches should hide all rows");
assert.match(results.textContent, /No calculators match/i);

visible = search("");
assert.equal(visible.length, 19, "clearing search should restore all calculator rows");
assert.match(results.textContent, /19 calculators available/i);
assert.ok(rows.every((row) => row.querySelector("a[href]")), "filtering must preserve crawlable calculator links");

console.log("PASS: calculator directory search filters all 19 tools accessibly without removing links");
