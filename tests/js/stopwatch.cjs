// Real production stopwatch (public/assets/app.js) driven in jsdom with a controlled clock. Fixed seed.
const assert = require("assert");
const { load } = require("./harness.cjs");
let seed = 20261209;
const rnd = () => ((seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
const clock = { now: 0 };
const p = load("stopwatch", { clock });
const $ = p.$;
const pad = (n) => String(n).padStart(2, "0");
// Independent reference for the documented display: HH:MM:SS.cs with cs = hundredths, truncated.
function expected(ms) {
  const cs = Math.floor(ms / 10);
  const h = Math.floor(cs / 360000), m = Math.floor(cs / 6000) % 60, s = Math.floor(cs / 100) % 60, c = cs % 100;
  return pad(h) + ":" + pad(m) + ":" + pad(s) + "." + pad(c);
}
let cases = 0, fails = [];
function run(ms) {
  $("sw-reset").click();
  clock.now = 1000; $("sw-start").click();
  clock.now = 1000 + ms; $("sw-stop").click();
  const got = $("sw-display").textContent, want = expected(ms);
  cases++;
  if (got !== want) fails.push(`ms=${ms} got=${got} want=${want}`);
}
// Worked examples from the page
run(83000); assert.strictEqual($("sw-display").textContent, "00:01:23.00");
run(3725000); assert.strictEqual($("sw-display").textContent, "01:02:05.00");
run(0); assert.strictEqual($("sw-display").textContent, "00:00:00.00");
// Stop without start must not change the display
$("sw-reset").click(); clock.now = 5000; $("sw-stop").click();
assert.strictEqual($("sw-display").textContent, "00:00:00.00", "stop without start changed display");
cases++;
// Randomized: 1000 cases up to 100 hours
for (let i = 0; i < 1000; i++) run(Math.floor(rnd() * 100 * 3600 * 1000));
console.log(`stopwatch cases: ${cases}`);
console.log(`stopwatch failures: ${fails.length}`); fails.slice(0, 5).forEach((f) => console.log("  " + f));
process.exit(fails.length ? 1 : 0);
