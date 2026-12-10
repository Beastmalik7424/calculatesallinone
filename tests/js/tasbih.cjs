// Real production tasbih counter (public/assets/app.js) in jsdom.
const assert = require("assert");
const { load } = require("./harness.cjs");
let seed = 20261209;
const rnd = () => ((seed = (seed * 1103515245 + 12345) & 0x7fffffff) / 0x7fffffff);
let cases = 0, fails = [];
for (const goal of [33, 99, 100]) {
  const p = load("tasbih-counter");
  p.w.confirm = () => true;
  const $ = p.$;
  $("t-target").value = String(goal);
  $("t-target").dispatchEvent(new p.w.Event("change", { bubbles: true }));
  assert.strictEqual($("t-target-error").textContent, "", "valid target must show no error");
  let count = 0;
  const taps = goal + 5;
  for (let i = 0; i < taps; i++) {
    $("t-tap").click(); count += 1;
    const progress = $("t-progress").textContent;
    cases++;
    if (count < goal) {
      const want = `${goal - count} to go for a target of ${goal}.`;
      if (progress !== want) fails.push(`goal=${goal} count=${count} got="${progress}" want="${want}"`);
    } else if (progress.includes(" to go")) {
      fails.push(`goal=${goal} count=${count} still shows remaining taps: "${progress}"`);
    }
    if (+$("t-count").textContent !== count) fails.push(`goal=${goal} count display ${$("t-count").textContent} != ${count}`);
  }
  // Undo never goes below zero
  for (let i = 0; i < 3; i++) $("t-undo").click();
  cases++;
  if (+$("t-count").textContent !== Math.max(0, count - 3)) fails.push(`undo count wrong: ${$("t-count").textContent}`);
  // Random undo / tap sequence
  let c = Math.max(0, count - 3);
  for (let i = 0; i < 1000 / 3; i++) {
    if (rnd() < 0.5) { $("t-tap").click(); c += 1; } else { $("t-undo").click(); c = Math.max(0, c - 1); }
    cases++;
    if (+$("t-count").textContent !== c) fails.push(`goal=${goal} random step ${i}: display ${$("t-count").textContent} want ${c}`);
  }
  // Reset to zero
  $("t-reset").click(); cases++;
  if (+$("t-count").textContent !== 0) fails.push(`reset did not zero count`);
}
console.log(`tasbih cases: ${cases}`);
console.log(`tasbih failures: ${fails.length}`); fails.slice(0, 5).forEach((f) => console.log("  " + f));
process.exit(fails.length ? 1 : 0);
