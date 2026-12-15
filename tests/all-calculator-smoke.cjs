const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

const handlers = {};
const elements = {};
const observers = [];
const insertedShareButtons = [];
function createNode(tag) {
  const node = {
    tag, className: "", attributes: {}, children: [], options: [], style: {}, _text: "", _handlers: {},
    addEventListener(type, fn) { this._handlers[type] = fn; },
    appendChild(child) { this.children.push(child); child.parentNode = this; return child; },
    removeChild(child) {
      const index = this.children.indexOf(child);
      if (index >= 0) this.children.splice(index, 1);
      child.parentNode = null;
      return child;
    },
    setAttribute(name, value) { this.attributes[name] = String(value); },
    removeAttribute(name) { delete this.attributes[name]; },
    getAttribute(name) { return Object.prototype.hasOwnProperty.call(this.attributes, name) ? this.attributes[name] : null; },
    select() {},
    querySelector(selector) { return this.querySelectorAll(selector)[0] || null; },
    querySelectorAll(selector) {
      const matches = selector.startsWith(".")
        ? (el) => String(el.className || "").split(/\s+/).includes(selector.slice(1))
        : (el) => el.getAttribute(selector.slice(1, -1)) !== null;
      const found = [];
      const visit = (el) => el.children.forEach((child) => { if (matches(child)) found.push(child); visit(child); });
      visit(this);
      return found;
    }
  };
  Object.defineProperties(node, {
    textContent: {
      get() { return this._text + this.children.map((child) => child.textContent).join(""); },
      set(value) { this._text = String(value); this.children = []; }
    },
    firstChild: { get() { return this.children[0] || null; } },
    innerHTML: { get() { return ""; }, set() { this.options = []; this.children = []; } }
  });
  return node;
}
function element(id, value = "") {
  const el = createNode("input");
  el.id = id;
  el.value = value;
  el.type = "number";
  el.inputMode = "decimal";
  el.checked = false;
  el.disabled = false;
  el.hidden = false;
  el.selectedIndex = 0;
  el.parentNode = { insertBefore(node) { insertedShareButtons.push(node); node.parentNode = this; }, appendChild(node) { insertedShareButtons.push(node); node.parentNode = this; } };
  el.classList = {
    _set: new Set(),
    toggle(name, force) { if (force === undefined ? !this._set.has(name) : force) this._set.add(name); else this._set.delete(name); },
    contains(name) { return this._set.has(name); }
  };
  return elements[id] = el;
}
[
  "zakat-form","z-currency","z-nisab-method","z-cash","z-bank","z-wallet","z-savings","z-gold","z-silver","z-businesscash","z-stock","z-recv","z-property","z-debts","z-paid","z-silverprice","z-goldprice","z-hawl","zakat-result",
  "bmi-form","bmi-unit","bmi-height-cm","bmi-height-ftin","bmi-metric","bmi-imperial",
  "b-kg","b-kg-error","b-lb","b-lb-error","bmi-weight-kg","bmi-weight-lb","bmi-weight-kg-group","bmi-weight-lb-group","b-cm","b-cm-error","b-ft","b-ft-error","b-in","b-in-error","bmi-result",
  "pl-form","p-cost","p-sell","pl-result","age-form","a-dob","age-result","disc-form","d-price","d-pct","disc-result",
  "conv-form","u-cat","u-val","u-from","u-to","conv-result","t-count","t-target","t-progress","t-tap","t-reset",
  "sw-display","sw-start","sw-stop","sw-reset",
  "years-days-form","yd-direction","yd-value","yd-value-label","yd-method","yd-calendar-option","yd-exact-fields","yd-start-date","yd-submit","yd-result","extra-result","calorie-result","qt-result","calc-display"
].forEach(id => element(id));
elements["z-currency"].value = "PKR";
elements["z-nisab-method"].value = "silver";
elements["u-cat"].value = "weight";
elements["bmi-unit"].value = "metric";
elements["bmi-height-cm"].checked = true;
elements["bmi-height-ftin"].checked = false;
elements["bmi-weight-kg"].checked = true;
elements["bmi-weight-lb"].checked = false;
elements["yd-direction"].value = "years-to-days";
elements["yd-value"].value = "80";
elements["yd-method"].value = "365";
elements["yd-calendar-option"].value = "calendar";
const storage = new Map();
let clock = 0;
const NativeDate = Date;
let fixedNow = "2026-10-18T12:00:00Z";
class FixedDate extends NativeDate {
  constructor(...args) { super(...(args.length ? args : [fixedNow])); }
  static UTC(...args) { return NativeDate.UTC(...args); }
}
const document = {
  documentElement: { lang: "en", classList: { contains: () => false, toggle() {} } },
  addEventListener(type, fn) { if (type === "DOMContentLoaded") handlers.ready = fn; },
  getElementById(id) { return elements[id] || null; },
  querySelectorAll(selector) { return selector && selector.includes("-result") ? Object.values(elements).filter(el => el.id && el.id.endsWith("-result")) : []; },
  querySelector(selector) { return selector === "#tool-calculator #calc-display" ? elements["calc-display"] : null; },
  title: "CalculatesAll Test",
  createElement(tag) { return createNode(tag); },
  body: { appendChild(node) { node.parentNode = this; }, removeChild(node) { node.parentNode = null; } },
  execCommand(command) { window.legacyCopied = command === "copy"; return window.legacyCopied; }
};
class FakeMutationObserver { constructor(callback) { this.callback = callback; observers.push(this); } observe(target) { this.target = target; } disconnect() {} }
const window = { location: { href: "https://calculateallinone.vercel.app/bmi-calculator/" }, navigator: { async share(data) { window.sharedData = data; } , clipboard: { async writeText(text) { window.copiedText = text; } } }, localStorage: { getItem(k) { return storage.has(k) ? storage.get(k) : null; }, setItem(k,v) { storage.set(k,String(v)); } } };
elements["calc-display"].textContent = "0";
const context = {
  document, window, console, isFinite, Number, String, Math, Date: FixedDate, MutationObserver: FakeMutationObserver,
  setInterval(fn) { handlers.interval = fn; return 1; },
  clearInterval() {},
  performance: { now: () => clock }
};
vm.runInNewContext(fs.readFileSync("static/zakat-calculator.js", "utf8"), context, { filename: "static/zakat-calculator.js" });
vm.runInNewContext(fs.readFileSync("static/app.js", "utf8"), context, { filename: "static/app.js" });
handlers.ready();
function submit(form) {
  let prevented = false;
  elements[form]._handlers.submit({ preventDefault() { prevented = true; } });
  return prevented;
}
function setValues(values) { for (const [id, value] of Object.entries(values)) elements[id].value = String(value); }

// Years to days and days to years: both directions, method switching and validation.
assert.equal(elements["yd-value-label"].textContent, "Number of years");
assert.equal(elements["yd-submit"].textContent, "Convert Years");
assert.equal(elements["yd-exact-fields"].hidden, true);
assert.equal(elements["yd-start-date"].disabled, true);
setValues({"yd-value":80,"yd-method":365}); submit("years-days-form");
assert.match(elements["yd-result"].textContent, /29,200 days for 80 years \(365-day year\)/);
elements["yd-value"].value = "15 year mn kitnay month hoty hn";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /15 years = 180 months/, "Roman Urdu year-to-month question must return an exact month count");
elements["yd-value"].value = "How many months are in 2.5 years?";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2.5 years = 30 months/, "English question phrasing must return an exact month count");
elements["yd-value"].value = "2.5 years in how many months";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2.5 years = 30 months/, "source-first question phrasing must return an exact month count");
elements["yd-value"].value = "15 saal mn kitnay din hoty hn";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /5,475 days for 15 years/, "Roman Urdu years-to-days question must use selected 365-day method");
elements["yd-value"].value = "۱۵ سال میں کتنے دن ہوتے ہیں؟";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /5,475 days for 15 years/, "Urdu-script years-to-days question must normalize digits and units");
elements["yd-value"].value = "۱۵ سال میں کتنے مہینے ہوتے ہیں؟";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /15 years = 180 months/, "Urdu-script years-to-months question must return exact months");
elements["yd-value"].value = "How many days are in 2.5 years?";
elements["yd-method"].value = "365.2425";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /913\.10625 days for 2.5 years/, "GSC decimal question query must use the selected Gregorian mean");
elements["yd-value"].value = "How many hours are in 5 years?";
elements["yd-method"].value = "365";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /43,800 hours/, "derived-hour questions must return the hours already calculated by the page");
elements["yd-value"].value = "How many weeks are in 5 years?";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /260\.71428571 weeks/, "derived-week questions must return the weeks already calculated by the page");
elements["yd-value"].value = "five years in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /1,825 days for 5 years/, "spoken single-number questions must be parsed");
elements["yd-value"].value = "14 thousand days to years";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /14,000 days = .* years/, "thousand magnitude must scale the input before conversion");
elements["yd-value"].value = "21k days to years";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /21,000 days = .* years/, "k suffix must scale the input before conversion");
elements["yd-value"].value = "1 million days to years";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /1,000,000 days = .* years/, "million magnitude at the supported limit must be accepted");
elements["yd-value"].value = "1.3 million days to years";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /Enter a number of days from 0 to 1,000,000/, "scaled quantities above the supported maximum must be rejected");
elements["yd-value"].value = "one billion years in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /Enter a number from 0 to 1,000,000/, "unsupported large spoken magnitudes must be rejected rather than truncated to one year");
elements["yd-value"].value = "11years in days";
elements["yd-method"].value = "365";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /4,015 days for 11 years/, "GSC compact no-space query must be accepted");
elements["yd-value"].value = "5 years is equal to how many days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /1,825 days for 5 years/, "GSC equal-to phrasing must preserve the full year quantity");
elements["yd-method"].value = "365.2425";
elements["yd-value"].value = "4745 days to years";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /4,745 days = 12\.99136875 years/, "GSC reverse-conversion query must parse the complete day quantity");
elements["yd-value"].value = "How many days are in 2 years and 10 months?";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2 years and 10 months = 1,034\.85375 days/, "compound durations must include both years and months under the selected 365-day convention");
elements["yd-value"].value = "How many years are in 4,745 days?";
submit("years-days-form");
assert.equal(elements["yd-direction"].value, "days-to-years", "question source units must select the matching conversion direction");
assert.match(elements["yd-result"].textContent, /4,745 days = .* years/, "GSC reverse-conversion question must return a years result");
elements["yd-value"].value = "How many hours are in 4,745 days?";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /113,880 hours/, "reverse direction must expose exact hours from whole days");
elements["yd-value"].value = "2 years and 10 months in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2 years and 10 months = 1,034\.85375 days/, "compound durations must include both components under the selected Gregorian convention");

elements["yd-value"].value = "24 months mn kitnay days hoty hn";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 months = 730\.485 days.*30-day-per-month estimate gives 720 days/, "Roman Urdu month questions must show the selected Gregorian average and separate accounting convention");
elements["yd-value"].value = "۲۴ مہینے میں کتنے دن ہوتے ہیں؟";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 months = 730\.485 days/, "Urdu-script month questions must normalize digits and units");
elements["yd-value"].value = "24 شهر في كم يوم";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 months = 730\.485 days/, "Arabic month-to-day questions must normalize Arabic units and question words");
elements["yd-value"].value = "२४ महीने में कितने दिन होते हैं";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 months = 730\.485 days/, "Hindi Devanagari month-to-day questions must normalize digits and units");
elements["yd-value"].value = "24 mo to days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 months = 730\.485 days/, "abbreviated month units must be normalized");
elements["yd-value"].value = "24 months in years and days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 months = 2 years and 730\.485 days/, "month input with multiple targets must return both years and days");
elements["yd-value"].value = "24 mahine mn kitnay saal aur din hoty hn";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 months = 2 years and 730\.485 days/, "Roman Urdu multiple-target month questions must return both requested units");
elements["yd-value"].value = "۲۴ مہینے میں کتنے سال اور دن ہوتے ہیں؟";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 months = 2 years and 730\.485 days/, "Urdu-script multiple-target month questions must return both requested units");
elements["yd-value"].value = "5 years in days and months";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /5 years = 1,826\.2125 days and 60 months/, "years input with multiple targets must return days and months");
elements["yd-value"].value = "5 years to months";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /5 years = 60 months/, "years-to-months phrasing with 'to' must be recognized");
elements["yd-value"].value = "twenty five years in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /9,131\.0625 days for 25 years/, "compound spoken tens must be combined rather than partially parsed");
elements["yd-value"].value = "one hundred years in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /36,524\.25 days for 100 years/, "spoken hundreds must be parsed as the full quantity");
elements["yd-value"].value = "fourteen thousand days to years";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /14,000 days = 38\.3306981 years/, "spoken magnitude phrases must not be truncated to their leading number");
elements["yd-value"].value = "twenty five years and ten months in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /25 years and 10 months = 9,435\.43125 days/, "spoken compound durations must preserve both complete quantities");
elements["yd-value"].value = "5 years in months and weeks";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /5 years = .*60 months.*260\.8875 weeks/, "years-to-months plus derived week targets must return both requested units");
elements["yd-value"].value = "24 months in years and weeks";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 months = 2 years.*104\.355 weeks/, "month input with years and weeks targets must return both requested units");
elements["yd-value"].value = "2 years and 10 months in years";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2 years and 10 months = 1,034\.85375 days.*34 months.*2\.83333333 average years/, "compound duration must expose its total months and equivalent average years");
elements["yd-value"].value = "How many months and days are in 5 years?";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /5 years = 1,826\.2125 days and 60 months/, "target-first multiple-unit questions must return the same complete result");
elements["yd-value"].value = "2 saal aur 10 mahine mn kitnay din hoty hn";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2 years and 10 months = 1,034\.85375 days/, "Roman Urdu compound durations must include both source quantities");
elements["yd-value"].value = "۲ سال اور ۱۰ مہینے میں کتنے دن ہوتے ہیں؟";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2 years and 10 months = 1,034\.85375 days/, "Urdu-script compound durations must include both source quantities");
elements["yd-value"].value = "2 years 10 months to days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2 years and 10 months = 1,034\.85375 days/, "compound duration phrasing without 'and' must be parsed safely");
elements["yd-method"].value = "calendar";
elements["yd-start-date"].value = "2024-01-01";
elements["yd-method"]._handlers.change();
elements["yd-value"].value = "24 months in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /24 calendar months = 731 days/, "exact month conversion must count the leap day in a real date interval");
elements["yd-start-date"].value = "2024-01-31";
elements["yd-value"].value = "1 month in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /1 calendar month = 29 days.*End \(exclusive\): 2024-02-29/, "calendar month addition must clip to the target month's last valid day and use a singular unit label");
elements["yd-value"].value = "2.5 months in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /whole number of months.*average method/i, "fractional calendar months must be rejected rather than rounded");
elements["yd-direction"].value = "years-to-days";
elements["yd-direction"]._handlers.change();
elements["yd-method"].value = "365.2425";
elements["yd-method"]._handlers.change();

setValues({"yd-value":80,"yd-method":365.2425}); submit("years-days-form");
assert.match(elements["yd-result"].textContent, /29,219\.4 days/);
setValues({"yd-value":80,"yd-method":365.25}); submit("years-days-form");
assert.match(elements["yd-result"].textContent, /29,220 days for 80 years \(365.25-day year\)/);
elements["yd-value"].value = "4";
elements["yd-method"].value = "calendar";
elements["yd-start-date"].value = "2024-01-01";
elements["yd-method"]._handlers.change();
assert.equal(elements["yd-exact-fields"].hidden, false);
assert.equal(elements["yd-start-date"].disabled, false);
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /1,461 days/);
elements["yd-direction"].value = "days-to-years";
elements["yd-direction"]._handlers.change();
assert.equal(elements["yd-method"].value, "365.2425", "reverse mode must replace the exact calendar-only method");
assert.equal(elements["yd-calendar-option"].disabled, true);
assert.equal(elements["yd-exact-fields"].hidden, true);
assert.equal(elements["yd-start-date"].disabled, true);
assert.equal(elements["yd-value-label"].textContent, "Number of days");
assert.equal(elements["yd-submit"].textContent, "Convert Days");
setValues({"yd-value":1009}); submit("years-days-form");
assert.match(elements["yd-result"].textContent, /1,009 days = 2\.76254817 years/);
elements["yd-method"].value = "365";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2\.76438356 years/);
elements["yd-method"].value = "365.25";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2\.76249144 years/);
setValues({"yd-value":1188,"yd-method":365.2425});
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /Approximate breakdown: 3 years, 3 months and 0\.96 days/);
assert.match(elements["yd-result"].textContent, /average month: 30\.436875 days/);
setValues({"yd-value":1009,"yd-method":365.2425}); submit("years-days-form");
assert.match(elements["yd-result"].textContent, /Approximate breakdown: 2 years, 9 months and 4\.58 days/);
setValues({"yd-value":-1}); submit("years-days-form");
assert.match(elements["yd-result"].textContent, /Enter a number of days from 0 to 1,000,000/);
elements["yd-method"].value = "calendar";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /choose a 365-day year, 365\.25-day Julian average or Gregorian-average year/i);
elements["yd-direction"].value = "years-to-days";
elements["yd-direction"]._handlers.change();
assert.equal(elements["yd-calendar-option"].disabled, false);
assert.equal(elements["yd-value-label"].textContent, "Number of years");
assert.equal(elements["yd-submit"].textContent, "Convert Years");

// GSC and autocomplete query coverage: exact intent, date/age routing, large grouped values and mixed calendar durations.
elements["yd-direction"].value = "years-to-days";
elements["yd-direction"]._handlers.change();
elements["yd-method"].value = "365.2425";
elements["yd-method"]._handlers.change();
elements["yd-value"].value = "How many days are in 80 years?";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /29,219\.4 days for 80 years/, "verified GSC 80-year question must return the Gregorian average");
elements["yd-value"].value = "365.2425";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /365\.2425 days is the Gregorian mean length of a year/, "GSC year-length query must explain the Gregorian mean rather than treat it as a duration");
elements["yd-value"].value = "5 years = how many days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /1,826\.2125 days for 5 years/, "autocomplete equals-style query must be parsed without losing the source quantity");
elements["yd-direction"].value = "days-to-years";
elements["yd-direction"]._handlers.change();
elements["yd-value"].value = "19 912 days to years";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /19,912 days = .* years/, "space-grouped thousands from autocomplete must be normalized as one quantity");
elements["yd-direction"].value = "years-to-days";
elements["yd-direction"]._handlers.change();
elements["yd-value"].value = "13 months and 15 days to years and days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /13 months and 15 days = 410\.679375 days.*1\.12440194 average years/, "month-plus-day autocomplete duration must include both quantities and state its average basis");
elements["yd-value"].value = "2 years and 10 months and 5 days in days";
submit("years-days-form");
assert.match(elements["yd-result"].textContent, /2 years, 10 months and 5 days = 1,039\.85375 days/, "three-part year/month/day durations must not drop the final day component");
for (const [phrase, expected] of [
  ["How many days are in exactly 5 years?", /exact calendar-day answer depends on the start date/i],
  ["How many days are in 5 years leap year?", /exact calendar-day answer depends on the start date/i],
  ["5 years from today in days", /date-based interval or a future\/past date/i],
  ["1995 se 2026 kitne saal hue", /date-based interval or a future\/past date/i],
  ["How many days have I been alive?", /Age Calculator/i],
  ["When will I be 10,000 days old?", /Age Calculator/i],
  ["How many leap years in 80 years?", /defined start year and end year/i],
  ["2 light years in days", /light-year is a unit of distance/i],
  ["hours to years months days calculator", /Query Calculator/i],
  ["800000/365", /arithmetic expression.*Query Calculator/i],
  ["years to days excel", /Excel or spreadsheet-formula/i],
  ["years to days equation", /conversion formula is days = years/i],
  ["year month day addition calculator", /date-based interval or a future\/past date/i],
  ["years to bc calculator", /historical year-numbering systems/i],
  ["year to day salary calculator", /salary, work-year or zodiac query/i],
  ["zodiac years calculator", /salary, work-year or zodiac query/i],
  ["5 years + 10 days", /arithmetic expression/i]
]) {
  elements["yd-value"].value = phrase;
  submit("years-days-form");
  assert.match(elements["yd-result"].textContent, expected, "unsupported or distinct intent must be routed safely: " + phrase);
}
// Zakat: reject invalid negative input before the representative outcomes.
setValues({"z-cash":-1,"z-silverprice":1}); submit("zakat-form");
assert.match(elements["zakat-result"].textContent, /zero or greater/i, "negative zakatable amounts must be rejected");
setValues({"z-cash":500,"z-silverprice":1}); submit("zakat-form");
assert.match(elements["zakat-result"].textContent, /below the threshold/i);
assert.equal(elements["zakat-result"].querySelector(".zakat-result-card").getAttribute("data-zakat-state"), "below",
  "below-Nisab results must use the amber result state");
assert.equal(elements["zakat-result"].querySelector("[data-zakat-amount]"), null,
  "below-Nisab results must not headline a payable amount");
setValues({"z-cash":1000,"z-silverprice":1}); elements["z-hawl"].checked = false; submit("zakat-form");
assert.match(elements["zakat-result"].textContent, /lunar Zakat year/i);
elements["z-hawl"].checked = true; submit("zakat-form");
assert.match(elements["zakat-result"].textContent, /2\.5 percent.*25/i);

// Global currency, gold Nisab, expanded assets, prior payment and transparent result breakdown.
setValues({
  "z-cash": 100000, "z-bank": 50000, "z-wallet": 5000, "z-savings": 0, "z-debts": 10000,
  "z-goldprice": 1000, "z-paid": 1000
});
elements["z-currency"].value = "USD";
elements["z-nisab-method"].value = "gold-87";
elements["z-hawl"].checked = true;
submit("zakat-form");
assert.match(elements["zakat-result"].textContent, /2\.5 percent/i);
assert.match(elements["zakat-result"].textContent, /Assets:/i);
assert.match(elements["zakat-result"].textContent, /Eligible liabilities:/i);
assert.match(elements["zakat-result"].textContent, /Remaining balance:/i);
assert.match(elements["zakat-result"].textContent, /2,625/);
const zakatCard = elements["zakat-result"].querySelector(".zakat-result-card");
assert.ok(zakatCard, "payable Zakat results must render the highlighted result card");
assert.equal(zakatCard.getAttribute("data-zakat-state"), "due", "payable Zakat results must use the highlighted due state");
assert.match(zakatCard.querySelector("[data-zakat-amount]").textContent, /2,625/,
  "the payable amount must be exposed as the headline figure");
assert.equal(zakatCard.querySelectorAll(".zakat-result-row").length, 6,
  "the payable result must list every arithmetic step: assets, liabilities, net, Nisab, gross and paid");
assert.equal(zakatCard.querySelector(".zakat-result-kicker").textContent.includes("2.5 percent"), true,
  "the highlighted result must state the 2.5 percent basis");
elements["z-currency"].value = "ZZZ";
submit("zakat-form");
assert.match(elements["zakat-result"].textContent, /three-letter ISO currency code/i);


// BMI: kg/lb weight units, cm/ft-in height, category boundaries, invalid input and hidden fields.
assert.equal(elements["b-cm"].disabled, false);
assert.equal(elements["b-ft"].disabled, true);
assert.equal(elements["b-in"].disabled, true);
assert.equal(elements["b-lb"].disabled, true);
setValues({"b-kg":70,"b-cm":170,"b-ft":"5abc","b-in":"12"});
assert.equal(submit("bmi-form"), true, "form submit must prevent browser navigation/reload");
assert.match(elements["bmi-result"].textContent, /24\.2.*normal weight/i);
assert.match(elements["bmi-result"].textContent, /BMI is a general screening tool/i);
assert.match(elements["bmi-result"].textContent, /category is based on the unrounded BMI value/i, "BMI result must explain that category uses the unrounded value");
assert.equal(elements["b-ft-error"].textContent, "", "disabled hidden feet field must not be validated");
for (const [kg, cm, expected, label] of [
  [63.25,170,"21.9","normal weight"],[70,170,"24.2","normal weight"],
  [53.4,170,"18.5","underweight"], // 18.4775 rounds to 18.5 but remains below the exact 18.5 threshold.
  [72.2,170,"25.0","normal weight"], // 24.9827 rounds to 25.0 but remains below the exact 25 threshold.
  [86.6,170,"30.0","overweight"], // 29.9654 rounds to 30.0 but remains below the exact 30 threshold.
  [72.25,170,"25.0","overweight"],[86.7,170,"30.0","obesity"]
]) {
  setValues({"b-kg":kg,"b-cm":cm}); submit("bmi-form");
  assert.match(elements["bmi-result"].textContent, new RegExp(expected.replace(".","\\.") + ".*" + label, "i"));
}
elements["bmi-height-ftin"].checked = true;
elements["bmi-height-cm"].checked = false;
elements["bmi-height-ftin"]._handlers.change();
assert.equal(elements["bmi-result"].textContent, "", "changing height unit clears result");
assert.equal(elements["b-cm"].disabled, true);
assert.equal(elements["b-ft"].disabled, false);
assert.equal(elements["b-in"].disabled, false);
setValues({"b-kg":70,"b-ft":5,"b-in":7}); submit("bmi-form");
assert.match(elements["bmi-result"].textContent, /24\.2.*normal weight/i);
elements["bmi-weight-lb"].checked = true;
elements["bmi-weight-kg"].checked = false;
elements["bmi-weight-lb"]._handlers.change();
assert.equal(elements["bmi-result"].textContent, "", "changing weight unit clears result");
assert.equal(elements["b-kg"].disabled, true);
assert.equal(elements["b-lb"].disabled, false);
setValues({"b-lb":154.324,"b-ft":5,"b-in":7}); submit("bmi-form");
assert.match(elements["bmi-result"].textContent, /24\.2.*normal weight/i, "pounds input should calculate equivalent BMI");
setValues({"b-lb":"5abc","b-ft":5,"b-in":7}); submit("bmi-form");
assert.notEqual(elements["b-lb-error"].textContent, "", "malformed pounds input must be rejected");
setValues({"b-lb":154.324,"b-ft":5,"b-in":7}); submit("bmi-form");
assert.match(elements["bmi-result"].textContent, /24\.2.*normal weight/i);
elements["bmi-weight-kg"].checked = true;
elements["bmi-weight-lb"].checked = false;
elements["bmi-weight-kg"]._handlers.change();
assert.equal(elements["b-lb"].disabled, true);
assert.equal(elements["b-kg"].disabled, false);
setValues({"b-kg":90,"b-ft":6,"b-in":0}); submit("bmi-form");
assert.match(elements["bmi-result"].textContent, /26\.9.*overweight/i);
setValues({"b-kg":70,"b-ft":5,"b-in":11.99}); submit("bmi-form");
assert.match(elements["bmi-result"].textContent, /20\.9.*normal weight/i);
for (const [ft, inches, expectedField] of [
  [0,5,"b-ft-error"],[9,0,"b-ft-error"],["5abc",7,"b-ft-error"],["0x5",7,"b-ft-error"],["1e1",7,"b-ft-error"],[5,12,"b-in-error"]
]) {
  setValues({"b-kg":70,"b-ft":ft,"b-in":inches}); submit("bmi-form");
  assert.notEqual(elements[expectedField].textContent, "", "invalid height must show a field-specific error: " + ft + " ft " + inches + " in");
  assert.doesNotMatch(elements["bmi-result"].textContent, /NaN|Infinity/);
}
for (const weight of [19.9,300.1,""]) {
  setValues({"b-kg":weight,"b-ft":5,"b-in":7}); submit("bmi-form");
  assert.notEqual(elements["b-kg-error"].textContent, "", "invalid weight must show a weight-specific error");
}
setValues({"b-kg":70,"b-ft":"","b-in":7}); submit("bmi-form");
assert.notEqual(elements["b-ft-error"].textContent, "", "empty feet must be rejected");
setValues({"b-kg":70,"b-ft":5,"b-in":""}); submit("bmi-form");
assert.notEqual(elements["b-in-error"].textContent, "", "empty inches must be rejected");

// Profit/loss: profit, loss and zero-cost edge case.
for (const [cost, sell, expected] of [[100,150,/Profit: 50/],[100,80,/Loss: 20/],[0,10,/N\/A/]]) {
  setValues({"p-cost":cost,"p-sell":sell}); submit("pl-form");
  assert.match(elements["pl-result"].textContent, expected);
}

// Product profit now shows margin (selling-price denominator) separately from markup (cost denominator).
for (const [cost, sell, margin] of [
  [100, 150, /Margin on selling price: 33\.33%/],
  [100, 80, /Margin on selling price: -25\.00%/],
  [0, 10, /Margin on selling price: 100\.00%/],
  [10, 0, /Margin on selling price: N\/A/]
]) {
  setValues({"p-cost":cost,"p-sell":sell}); submit("pl-form");
  assert.match(elements["pl-result"].textContent, margin);
}
setValues({"p-cost":0,"p-sell":10}); submit("pl-form");
assert.match(elements["pl-result"].textContent, /Markup is N\/A because cost price is zero\./, "zero cost must identify markup as unavailable");
setValues({"p-cost":100,"p-sell":150}); submit("pl-form");
assert.match(elements["pl-result"].textContent, /50\.00 percent of cost price/, "markup remains on cost base");

setValues({"p-cost":-1,"p-sell":100}); submit("pl-form");
assert.match(elements["pl-result"].textContent, /cost price.*zero or more/i, "negative cost must be rejected");

// Age: three fixed-calendar examples and future-date rejection.
for (const [dob, expected] of [
  ["2000-01-01",/26 years, 9 months and 17 days/],
  ["2020-02-29",/6 years, 7 months and 19 days/],
  ["1980-12-31",/45 years, 9 months and 18 days/]
]) {
  elements["a-dob"].value = dob; submit("age-form");
  assert.match(elements["age-result"].textContent, expected);
}
fixedNow = "2025-02-27T12:00:00Z";
elements["a-dob"].value = "2000-02-29"; submit("age-form");
assert.match(elements["age-result"].textContent, /24 years, 11 months and 29 days/, "29 February birth stays one day short of the 28 February anniversary");
fixedNow = "2025-02-28T12:00:00Z";
submit("age-form");
assert.match(elements["age-result"].textContent, /25 years, 0 months and 0 days/, "This calculator uses 28 February as the non-leap-year anniversary");
fixedNow = "2025-03-01T12:00:00Z";
submit("age-form");
assert.match(elements["age-result"].textContent, /25 years, 0 months and 1 day/, "Age remains one day past the calculator anniversary on 1 March");
fixedNow = "2026-10-18T12:00:00Z";
elements["a-dob"].value = "2027-01-01"; submit("age-form");
assert.match(elements["age-result"].textContent, /future/i);

// Discount: standard, zero discount and full discount.
for (const [price, pct, saved, final] of [[1000,20,"200","800"],[50,0,"0","50"],[100,100,"100","0"]]) {
  setValues({"d-price":price,"d-pct":pct}); submit("disc-form");
  assert.match(elements["disc-result"].textContent, new RegExp("save " + saved.replace(".","\\.") + "\\."));
  assert.match(elements["disc-result"].textContent, new RegExp("Final price: " + final.replace(".","\\.") + "\\."));
}

setValues({"d-price":100,"d-pct":101}); submit("disc-form");
assert.match(elements["disc-result"].textContent, /discount from 0 to 100 percent/i, "discounts above 100 percent must be rejected");

// Unit conversion: mass, length and temperature.
for (const [cat, value, from, to, expected] of [
  ["weight",1,"kg","lb",/2\.20462/],
  ["length",1,"km","mi",/0\.621371/],
  ["temp",32,"F","C",/0\.00 Celsius/]
]) {
  elements["u-cat"].value = cat;
  elements["u-val"].value = String(value);
  elements["u-from"].value = from;
  elements["u-to"].value = to;
  submit("conv-form");
  assert.match(elements["conv-result"].textContent, expected);
}

elements["u-cat"].value = "weight"; elements["u-val"].value = "-1"; elements["u-from"].value = "kg"; elements["u-to"].value = "lb"; submit("conv-form");
assert.match(elements["conv-result"].textContent, /cannot be negative/i, "negative mass must be rejected");
elements["u-cat"].value = "temp"; elements["u-val"].value = "-300"; elements["u-from"].value = "C"; elements["u-to"].value = "F"; submit("conv-form");
assert.match(elements["conv-result"].textContent, /below absolute zero/i, "temperature below absolute zero must be rejected");

// Tasbih: three increments, target reached, reset.
elements["t-target"].value = "3";
elements["t-tap"]._handlers.click(); elements["t-tap"]._handlers.click(); elements["t-tap"]._handlers.click();
assert.equal(elements["t-count"].textContent, "3");
assert.match(elements["t-progress"].textContent, /reached/i);
elements["t-reset"]._handlers.click();
assert.equal(elements["t-count"].textContent, "0");

// Stopwatch: start, elapsed tick, stop and reset.
elements["sw-start"]._handlers.click();
clock = 1000;
elements["sw-stop"]._handlers.click();
assert.equal(elements["sw-display"].textContent, "00:00:01.00");
elements["sw-reset"]._handlers.click();
assert.equal(elements["sw-display"].textContent, "00:00:00.00");

console.log("PASS: 3+ input examples each for Zakat, BMI, profit/loss, age, discount and unit conversion; plus Tasbih, stopwatch and fixed-date validation.");


// Exact Gregorian-calendar years: leap days, century exceptions, validation and generated controls.
{
  const source = fs.readFileSync("static/app.js", "utf8");
  const start = source.indexOf("  function exactCalendarYearDays (");
  const end = source.indexOf("  function initYearsDays ()", start);
  assert.ok(start !== -1 && end > start, "Exact calendar engine must exist");
  const testContext = { Date, Math, Number, String };
  vm.runInNewContext(source.slice(start, end) + "\nthis.calculateExact = exactCalendarYearDays;", testContext);
  const exact = testContext.calculateExact;
  for (const [date,years,days,endDate,leaps] of [
    ["2024-01-01",4,1461,"2028-01-01",1],
    ["2020-02-29",1,366,"2021-03-01",1],
    ["1896-03-01",4,1460,"1900-03-01",0],
    ["1999-03-01",1,366,"2000-03-01",1],
    ["2099-03-01",1,365,"2100-03-01",0],
    ["0001-01-01",1,365,"0002-01-01",0],
    ["2024-01-01",0,0,"2024-01-01",0]
  ]) {
    const got = exact(date, years);
    assert.ok(got, "Valid calendar scenario must calculate: " + date);
    assert.equal(got.days, days, date + " days");
    assert.equal(got.endDate, endDate, date + " end date");
    assert.equal(got.leapDays, leaps, date + " leap count");
  }
  for (const [date,years] of [["2023-02-29",1],["2024-02-30",1],
    ["2024-01-01",1.5],["2024-01-01",-1],["9999-01-01",1],["",2]]) {
    assert.equal(exact(date, years), null, "Reject invalid calendar input: " + date);
  }
  const generated = fs.readFileSync("public/years-to-days-calculator/index.html", "utf8");
  assert.match(generated, /id="yd-direction"/);
  assert.match(generated, /option value="days-to-years"/);
  assert.match(generated, /id="yd-calendar-option"/);
  assert.match(generated, /Can exact calendar mode use decimal years\?/);
  assert.match(generated, /id="yd-exact-fields"/);
  assert.match(generated, /id="yd-start-date"/);
  assert.match(generated, /id="yd-calendar-option" value="calendar"/);
  assert.match(generated, /href="https:\/\/calculateallinone\.vercel\.app\/years-to-days-calculator\/"/);
  assert.match(generated, /\/assets\/zakat-calculator\.js\?v=[a-f0-9]{16}/);
  assert.match(generated, /\/assets\/app\.js\?v=[a-f0-9]{16}/);
  console.log("PASS: exact calendar day count, leap years, invalid dates and generated controls");
}


// Result sharing: buttons appear only when a result exists and use native share or clipboard fallback.
(async function testResultSharing() {
  const bmiShare = insertedShareButtons.find(button => button.attributes["data-share-result-for"] === "bmi-result");
  const zakatShare = insertedShareButtons.find(button => button.attributes["data-share-result-for"] === "zakat-result");
  assert.ok(bmiShare, "BMI result must have a share button");
  assert.ok(zakatShare, "Zakat result must have a share button");
  assert.ok(insertedShareButtons.some(button => button.attributes["data-share-result-for"] === "extra-result"), "Extra calculator result must have a share button");
  assert.ok(insertedShareButtons.some(button => button.attributes["data-share-result-for"] === "calorie-result"), "Calorie calculator result must have a share button");
  assert.ok(insertedShareButtons.some(button => button.attributes["data-share-result-for"] === "qt-result"), "Query calculator result must have a share button");
  const standardShare = insertedShareButtons.find(button => button.attributes["data-share-result-for"] === "calc-display");
  assert.ok(standardShare, "Standard calculator display must have a share button");
  assert.equal(standardShare.hidden, true, "Standard calculator share stays hidden at the initial zero display");
  assert.equal(bmiShare.hidden, true, "Share button stays hidden before a result exists");
  const standardObserver = observers.find(observer => observer.target === elements["calc-display"]);
  elements["calc-display"].textContent = "12";
  standardObserver.callback();
  assert.equal(standardShare.hidden, false, "Standard calculator share appears after a value is entered");
  const bmiObserver = observers.find(observer => observer.target === elements["bmi-result"]);
  assert.ok(bmiObserver, "BMI result must be observed for result changes");
  elements["bmi-result"].textContent = "BMI result: 24.2 normal weight";
  bmiObserver.callback();
  assert.equal(bmiShare.hidden, false, "Share button appears after a result is available");
  await bmiShare._handlers.click();
  assert.equal(window.sharedData.title, "CalculatesAll Test");
  assert.match(window.sharedData.text, /BMI result: 24.2 normal weight/);
  assert.equal(window.sharedData.url, "https://calculateallinone.vercel.app/bmi-calculator/");

  const zakatObserver = observers.find(observer => observer.target === elements["zakat-result"]);
  assert.ok(zakatObserver, "Zakat result must be observed for result changes");
  elements["zakat-result"].textContent = "Zakat payable: 25";
  zakatObserver.callback();
  window.navigator.share = undefined;
  await zakatShare._handlers.click();
  assert.match(window.copiedText, /Zakat payable: 25/);
  assert.match(window.copiedText, /https:\/\/calculateallinone\.vercel\.app\/bmi-calculator\//);
  window.navigator.clipboard.writeText = async function () { throw new Error("Clipboard API rejected"); };
  await zakatShare._handlers.click();
  assert.equal(window.legacyCopied, true, "legacy copy fallback must run when the Clipboard API rejects");
  console.log("PASS: result share button visibility, native share payload, Clipboard API and legacy copy fallback");
})().catch(error => { console.error(error); process.exitCode = 1; });
