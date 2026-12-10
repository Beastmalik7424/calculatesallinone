// Real production years-to-days form (public/assets/app.js) in jsdom. Fixed seed.
const assert = require("assert");
const { load } = require("./harness.cjs");
let seed = 20261209;
const rnd = () => ((seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
const p = load("years-to-days-calculator");
const $ = p.$;
function submit(value, method) {
  $("yd-direction").value = "years-to-days";
  $("yd-direction").dispatchEvent(new p.w.Event("change", { bubbles: true }));
  $("yd-method").value = method;
  $("yd-method").dispatchEvent(new p.w.Event("change", { bubbles: true }));
  $("yd-value").value = value;
  $("years-days-form").dispatchEvent(new p.w.Event("submit", { bubbles: true, cancelable: true }));
  return $("yd-result").textContent;
}
const FACTORS = { "365": 365, "365.25": 365.25, "365.2425": 365.2425 };
let cases = 0, fails = [];
// Worked example from the page (exact)
let r = submit("13", "365.2425");
assert.ok(r.startsWith("4,748.1525 days for 13 years"), "13 years at 365.2425: " + r);
cases++;
// Randomized: whole years 0 to 1000, three factors
for (let i = 0; i < 1000; i++) {
  const years = Math.floor(rnd() * 1001);
  const method = Object.keys(FACTORS)[Math.floor(rnd() * 3)];
  const out = submit(String(years), method);
  const m = /^([\d,]+(?:\.\d+)?) days for/.exec(out);
  cases++;
  if (!m) { fails.push(`years=${years} method=${method} no days result: ${out}`); continue; }
  const got = Number(m[1].replace(/,/g, ""));
  const want = years * FACTORS[method];
  if (Math.abs(got - want) > 1e-6) fails.push(`years=${years} method=${method} got=${got} want=${want}`);
}
// Edge cases: real behaviour, documented on the page as 0 to 1,000,000
const REJECT = "Enter a number from 0 to 1,000,000";
for (const v of ["-5", "", "1000001"]) {
  const out = submit(v, "365.2425");
  cases++;
  if (!out.startsWith(REJECT)) fails.push(`input "${v}" not rejected: ${out.slice(0, 80)}`);
}
// Decimal years are accepted
const dec = submit("8.5", "365.25");
cases++;
if (!/^3,104\.625 days/.test(dec)) fails.push(`8.5 years at 365.25 wrong: ${dec.slice(0, 80)}`);
console.log(`years-to-days cases: ${cases}`);
console.log(`years-to-days failures: ${fails.length}`); fails.slice(0, 5).forEach((f) => console.log("  " + f));
process.exit(fails.length ? 1 : 0);
