"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");

const source = fs.readFileSync("static/app.js", "utf8");
const start = source.indexOf("  function initYearsDays () {");
const end = source.indexOf("\n  function initQueryTime () {", start);
assert.ok(start >= 0 && end > start, "Years-to-Days implementation must exist");
const implementation = source.slice(start, end);

// The primary result must state the converted day total first, then identify
// the input duration and the selected convention in ordinary readable text.
assert.match(
  implementation,
  /timeConversionFormat\(days\)\s*\+\s*" days for "\s*\+\s*timeConversionFormat\(value\)\s*\+\s*" years \("/,
  "Forward conversion must lead with readable text such as '1,825 days for 5 years (365-day year)'"
);
assert.match(implementation, /365-day year/, "The fixed-year convention must be named");
assert.match(implementation, /Julian average/, "The Julian convention must remain named");
assert.match(implementation, /Gregorian average/, "The Gregorian convention must remain named");
assert.match(implementation, /years = /, "Keep the existing calculation detail for compatibility");
console.log("Years-to-Days readable result contract: PASS");
