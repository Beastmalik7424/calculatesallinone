"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");

const source = fs.readFileSync("static/app.js", "utf8");
const start = source.indexOf("function initYearsDays");
const end = source.indexOf("function initQueryTime", start);
assert.ok(start >= 0 && end > start, "Years-to-Days implementation must exist");
const implementation = source.slice(start, end);

// Keep the primary forward result answer-first and self-explanatory.
// The displayed day total must come before the input duration and selected method.
assert.match(
  implementation,
  /var readableResult = timeConversionUnit\(days, "day", "days"\) \+ " for "/,
  "Forward conversion must lead with the converted day total"
);
assert.match(
  implementation,
  /timeConversionUnit\(value, "year", "years"\)/,
  "The primary result must identify the input duration in years"
);
assert.match(
  implementation,
  /" \(" \+ factor \+ "-day year\)\."/,
  "The primary result must identify the selected year-length convention"
);
assert.match(
  implementation,
  /timeConversionDerivedUnitsFromDays\(days\)/,
  "The existing equivalent-unit detail must remain available"
);
assert.match(
  implementation,
  /Conversion method: " \+ factor \+ " days per year/,
  "The result must retain the explicit conversion method"
);

console.log("Years-to-Days answer-first result contract: PASS");
