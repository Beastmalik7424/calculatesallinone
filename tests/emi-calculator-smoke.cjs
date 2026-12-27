const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

// Exercise the exact calculation engine shipped in the standalone EMI page,
// without a DOM, network, or third-party runtime.
const html = fs.readFileSync("emi-calculator.html", "utf8");

const footerMatch = html.match(/<footer\b[\s\S]*?<\/footer>/i);
assert.ok(footerMatch, "EMI page must retain its footer");
assert.match(footerMatch[0], /aria-label="Related calculators"/, "EMI footer navigation must identify both site policies and related tools");
for (const path of ["/privacy/", "/terms/", "/about/", "/contact/"]) {
  assert.ok(footerMatch[0].includes('href="' + path + '"'), "EMI footer must link to " + path);
}
// Guard the standalone page metadata because it bypasses the shared page-head builder.
assert.match(html, /<html lang="en" dir="ltr">/, "EMI page must declare its language and text direction");
assert.match(html, /name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"/, "EMI viewport must match the site safe-area behavior");
const scheduleRegion = html.match(/<div class="table-wrap"([^>]*)>/);
assert.ok(scheduleRegion, "EMI repayment schedule must have a scrollable table region");
assert.match(scheduleRegion[1], /\btabindex="0"/, "Scrollable EMI schedule must be keyboard focusable");
assert.match(scheduleRegion[1], /\brole="region"/, "Scrollable EMI schedule must expose a named region landmark");
assert.match(scheduleRegion[1], /\baria-label="Repayment schedule"/, "Scrollable EMI schedule must have an accessible name");
assert.ok(html.includes('property="og:image" content="https://calculateallinone.malikadeelbhatti.workers.dev/assets/og-image.png"'), "EMI page must use the generated canonical social preview image");
assert.ok(html.includes('name="twitter:card" content="summary_large_image"'), "EMI page must expose a large social preview");
assert.ok(html.includes("For a 5 lakh loan EMI estimate, enter 500,000 as the loan amount"), "EMI page must answer the observed 5 lakh loan EMI query without assuming a rate or term");
assert.match(html, /<summary>How do I estimate the EMI for a 5 lakh loan\?<\/summary>/, "EMI FAQ must answer the observed 5 lakh loan query");
assert.ok(html.includes('name="description" content="EMI calculator Pakistan: estimate PKR payments, interest and repayment schedules. Compare loans and test prepayments before a lender quote."'), "EMI meta description should describe the calculator outputs without promotional filler");
assert.ok(html.includes('property="og:description" content="EMI calculator Pakistan: estimate PKR payments, interest and repayment schedules. Compare loans and test prepayments before a lender quote."'), "EMI Open Graph description must match the search snippet");
assert.ok(html.includes('name="twitter:description" content="EMI calculator Pakistan: estimate PKR payments, interest and repayment schedules. Compare loans and test prepayments before a lender quote."'), "EMI Twitter description must match the search snippet");
assert.match(html, /The loan amount alone is not enough to calculate EMI; enter the annual rate and repayment term too\./, "EMI 5-lakh FAQ must not invent an installment without a rate and term");
assert.ok(html.includes("Pakistan loan EMI calculator") && html.includes("monthly instalment"), "EMI guide must use relevant Pakistan loan and monthly instalment search language");
assert.ok(html.includes("reducing-balance") && html.includes("flat-rate markup"), "EMI guide must distinguish reducing-balance EMI from flat-rate markup");
const shareLinkStart = html.indexOf("function shareLink(){");
const readParamsStart = html.indexOf("function readParams(){");
const selectTabStart = html.indexOf("function selectTab(");
assert.ok(shareLinkStart >= 0 && readParamsStart > shareLinkStart, "EMI page must keep a testable share-link handler");
const shareLinkSource = html.slice(shareLinkStart, readParamsStart);
assert.ok(shareLinkSource.includes("location.pathname+'#'+params.toString()"), "Share links must put loan values in the URL fragment, not the request query");
assert.ok(!shareLinkSource.includes("location.pathname+'?'+params.toString()"), "New share links must not expose loan values in the HTTP query string");
assert.ok(selectTabStart > readParamsStart, "EMI page must keep a testable shared-link reader");
const readParamsSource = html.slice(readParamsStart, selectTabStart);
assert.ok(readParamsSource.includes("location.hash?location.hash.slice(1):location.search"), "EMI page must read fragment links and preserve legacy query links");
assert.ok(shareLinkSource.includes("Anyone with the link can view those settings."), "Share action must disclose which loan settings are exposed to recipients");
const schemaBlocks = [...html.matchAll(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/g)]
  .map(([, raw]) => JSON.parse(raw));
const schemas = schemaBlocks.flatMap(schema => Array.isArray(schema) ? schema : [schema]);
const byType = type => schemas.filter(schema => schema["@type"] === type);
assert.ok(html.includes("How do I estimate the EMI for a 5 lakh loan?"), "EMI 5-lakh FAQ must remain visible to visitors");
assert.ok(html.includes("The loan amount alone is not enough"), "EMI 5-lakh answer must remain visible without structured data");
assert.equal(byType("WebApplication").length, 1, "EMI page must describe the real web calculator without claiming ratings");
const emiApplication = byType("WebApplication")[0];
assert.equal(emiApplication.url, "https://calculateallinone.malikadeelbhatti.workers.dev/emi-calculator/");
assert.equal(emiApplication.offers.price, "0");
assert.equal("aggregateRating" in emiApplication, false);
assert.equal("review" in emiApplication, false);
assert.equal(byType("WebSite").length, 1, "EMI page must link to the canonical WebSite entity");
assert.equal(byType("Organization").length, 1, "EMI page must link to the canonical Organization entity");
assert.equal(byType("Person").length, 1, "EMI page must link to the named maintainer entity");
assert.equal(byType("WebPage").length, 1, "EMI page must declare exactly one WebPage entity");
assert.equal(byType("BreadcrumbList").length, 1, "EMI page must describe its visible breadcrumb trail");
const siteSchema = byType("WebSite")[0];
assert.equal(siteSchema["@id"], "https://calculateallinone.malikadeelbhatti.workers.dev/#website");
assert.equal(siteSchema.url, "https://calculateallinone.malikadeelbhatti.workers.dev/");
assert.equal(siteSchema.publisher["@id"], "https://calculateallinone.malikadeelbhatti.workers.dev/#organization");
const organizationSchema = byType("Organization")[0];
assert.equal(organizationSchema["@id"], "https://calculateallinone.malikadeelbhatti.workers.dev/#organization");
assert.equal(organizationSchema.url, "https://calculateallinone.malikadeelbhatti.workers.dev/");
assert.ok(organizationSchema.sameAs.includes("https://github.com/Beastmalik7424/calculatesallinone"));
const personSchema = byType("Person")[0];
assert.equal(personSchema["@id"], "https://calculateallinone.malikadeelbhatti.workers.dev/#maintainer");
assert.equal(personSchema.worksFor["@id"], organizationSchema["@id"]);
const pageSchema = byType("WebPage")[0];
assert.equal(pageSchema.url, "https://calculateallinone.malikadeelbhatti.workers.dev/emi-calculator/");
assert.equal(pageSchema.author["@id"], personSchema["@id"]);
assert.equal(pageSchema.publisher["@id"], organizationSchema["@id"]);
assert.equal(pageSchema.isPartOf["@id"], siteSchema["@id"]);
assert.equal(pageSchema.breadcrumb["@id"], "https://calculateallinone.malikadeelbhatti.workers.dev/emi-calculator/#breadcrumb");
const breadcrumbSchema = byType("BreadcrumbList")[0];
assert.equal(breadcrumbSchema["@id"], "https://calculateallinone.malikadeelbhatti.workers.dev/emi-calculator/#breadcrumb");
assert.deepEqual(
  breadcrumbSchema.itemListElement.map(item => [item.position, item.name, item.item]),
  [
    [1, "Browse all free calculators", "https://calculateallinone.malikadeelbhatti.workers.dev/"],
    [2, "Money and Business", "https://calculateallinone.malikadeelbhatti.workers.dev/money/"],
    [3, "EMI Calculator", "https://calculateallinone.malikadeelbhatti.workers.dev/emi-calculator/"]
  ],
  "Breadcrumb JSON-LD must match the visible Home > Money and Business > EMI Calculator trail"
);
const generatedEmiPath = "public/emi-calculator/index.html";
if (fs.existsSync(generatedEmiPath)) {
  const generatedHtml = fs.readFileSync(generatedEmiPath, "utf8");
  const generatedSchemas = [...generatedHtml.matchAll(/<script\b[^>]*type="application\/ld\+json"[^>]*>([\s\S]*?)<\/script>/g)]
    .map(([, raw]) => JSON.parse(raw)).flatMap(schema => Array.isArray(schema) ? schema : [schema]);
  const generatedTypes = type => generatedSchemas.filter(schema => schema["@type"] === type);
  for (const type of ["WebSite", "Organization", "Person", "WebPage", "BreadcrumbList"]) {
    assert.equal(generatedTypes(type).length, 1, "Generated EMI page must retain exactly one " + type + " entity");
  }
  assert.equal(generatedTypes("FAQPage").length, 0, "Generated EMI page must omit FAQPage rich-result markup");
  assert.equal(generatedTypes("HowTo").length, 0, "Generated EMI page must omit HowTo rich-result markup");
  assert.equal(generatedTypes("WebApplication").length, 1, "Generated EMI page must retain its truthful WebApplication entity");
  assert.equal(generatedTypes("WebApplication")[0].url, "https://calculateallinone.malikadeelbhatti.workers.dev/emi-calculator/");
}

// Regression guard: the standalone EMI page must retain global site navigation and a centered, responsive calculator column.
assert.match(html, /<nav aria-label="Main" class="site-nav">[\s\S]*?class="ca-calculator-carousel"[\s\S]*?data-tool-shortcut="emi-calculator"[\s\S]*?aria-current="page"[\s\S]*?<\/nav>/, "EMI page must expose the active calculator carousel in its existing navigation row");
assert.match(html, /<a href="\/money\/">Money and Business<\/a>/, "EMI page must retain its Money and Business navigation link");
assert.match(html, /<a href="\/standard-calculator\/">Standard Calculator<\/a>/, "EMI page must retain its Standard Calculator navigation link");
assert.match(html, /<main id="main" class="emi-page-main">/, "EMI calculator must use the shared-width main content wrapper and stable main landmark ID");
assert.match(html, /\.emi-page-main\s*\{[^}]*max-width:\s*960px/s, "EMI main content must be capped to the intended centered tool width");

const match = html.match(/const Engine=\(\(\)=>\{[\s\S]*?\n\}\)\(\);/);
assert.ok(match, "EMI calculation engine must remain extractable from the standalone page");
const sandbox = { module: { exports: {} }, Number, Math, String, Error, URLSearchParams };
vm.runInNewContext(match[0] + "\nmodule.exports = Engine;", sandbox, { filename: "emi-calculator.html" });
const Engine = sandbox.module.exports;
assert.ok(Engine && typeof Engine.buildSchedule === "function", "EMI engine exports required calculation functions");

const tests = [];
function test(name, fn) {
  try {
    assert.ok(fn(), name);
    tests.push(name);
  } catch (error) {
    console.error("FAIL " + name + ": " + error.message);
    process.exitCode = 1;
  }
}
function throws(fn) {
  try { fn(); return false; } catch { return true; }
}

test("1,000,000 at 12% over 60 months gives a 22,244.45 monthly EMI", () =>
  Engine.emiCents(100000000, 12, 60) === 2224445);
test("0% annual interest uses principal divided by 60 months", () =>
  Engine.emiCents(100000000, 0, 60) === 1666667);
test("EMI form validation rejects zero, negative, empty, non-numeric and 1e12 principal inputs", () =>
  ["0", "-1", "", "abc", "1e12", "1000000000000"].every(value =>
    !Engine.validateInputs(value, "12", "60").ok));
test("EMI form validation accepts a positive fractional principal and zero annual rate", () =>
  Engine.validateInputs("1.5", "0", "60").ok);
test("amount parser accepts grouped decimals exactly", () =>
  Engine.parseAmount("1,000,000.50", { min: 1, max: 1000000000 }).value === 100000050);
test("amount parser rejects negative, blank, exponent, malformed commas, excess decimals and injection", () =>
  ["-5", "", "abc", "1e5", "1e12", "1000000000000", "1,00", "12.345", "<img onerror=alert(1)>"].every(
    value => !Engine.parseAmount(value, { min: 1, max: 1000000000 }).ok
  ));
test("amount parser enforces configured bounds", () =>
  Engine.parseAmount("1000000000", { min: 1, max: 1000000000 }).ok &&
  !Engine.parseAmount("1000000001", { min: 1, max: 1000000000 }).ok);
test("rate parser accepts zero, fractional and 100 percent", () =>
  [ "0", "12.5", "100" ].every(value => Engine.parseRate(value).ok));
test("rate parser rejects negative, over-100, exponent and excess precision", () =>
  [ "-1", "100.01", "1e2", "1.234" ].every(value => !Engine.parseRate(value).ok));
test("tenure parser enforces whole-month bounds", () =>
  Engine.parseTenure("1").ok && Engine.parseTenure("600").ok &&
  [ "0", "601", "1.5", "-1", "1e2" ].every(value => !Engine.parseTenure(value).ok));

const golden = Engine.buildSchedule(100000000, 12, 12);
test("golden EMI equals 88,848.79", () => Engine.emiCents(100000000, 12, 12) === 8884879);
test("golden schedule interest and payment totals reconcile", () =>
  golden.totalInterestCents === 6618545 &&
  golden.totalPaymentCents === 106618545 &&
  golden.totalPrincipalCents === 100000000 &&
  golden.rows.at(-1).closingCents === 0);
const zeroRate = Engine.buildSchedule(12000000, 0, 12);
test("zero-interest loan has no interest and equal principal installments", () =>
  Engine.emiCents(12000000, 0, 12) === 1000000 &&
  zeroRate.totalInterestCents === 0 &&
  zeroRate.totalPaymentCents === 12000000);
const fiveYear = Engine.buildSchedule(100000000, 12, 60);
test("five-year 1,000,000 loan at 12 percent has the exact reducing-balance EMI and reconciled totals", () =>
  Engine.emiCents(100000000, 12, 60) === 2224445 &&
  fiveYear.totalInterestCents === 33466680 &&
  fiveYear.totalPaymentCents === 133466680 &&
  fiveYear.totalPaymentCents - 100000000 === fiveYear.totalInterestCents);
const oneMonth = Engine.buildSchedule(10000000, 12, 1);
test("one-month loan pays principal plus one month's interest", () =>
  Engine.emiCents(10000000, 12, 1) === 10100000 &&
  oneMonth.totalInterestCents === 100000 &&
  oneMonth.rows.length === 1 &&
  oneMonth.rows[0].closingCents === 0);
test("invalid engine inputs are rejected", () =>
  throws(() => Engine.emiCents(-1, 12, 12)) &&
  throws(() => Engine.emiCents(100000, 101, 12)) &&
  throws(() => Engine.emiCents(100000, 12, 0)) &&
  throws(() => Engine.buildSchedule(-1, 12, 12)));

const base = Engine.buildSchedule(100000000, 12, 12);
const shorter = Engine.applyPrepayment(100000000, 12, 12,
  { amountCents: 1000000, kind: "once", month: 1, mode: "tenure" });
test("one-time prepayment reduces interest and closes the balance", () =>
  shorter.totalInterestCents < base.totalInterestCents &&
  shorter.rows.at(-1).closingCents === 0 &&
  shorter.rows.every(row => row.closingCents >= 0));
const lowerEmi = Engine.applyPrepayment(100000000, 12, 12,
  { amountCents: 1000000, kind: "once", month: 1, mode: "emi" });
test("EMI-reduction prepayment lowers installments and closes the balance", () =>
  lowerEmi.rows.at(-1).closingCents === 0 && lowerEmi.emiCents < 8884879);
test("oversized prepayment is capped at the remaining balance", () =>
  Engine.applyPrepayment(100000000, 12, 12,
    { amountCents: 99999999999, kind: "once", month: 1, mode: "tenure" }).rows.at(-1).closingCents === 0);
test("prepayment month beyond the term is rejected", () =>
  throws(() => Engine.applyPrepayment(100000000, 12, 12,
    { amountCents: 10000, kind: "once", month: 13, mode: "tenure" })));

let seed = 42;
const random = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
let schedulesReconcile = true;
for (let i = 0; i < 2000; i++) {
  const principal = Math.floor(random() * 10000000000) + 1;
  const months = Math.floor(random() * 600) + 1;
  const rate = random() * 100;
  const schedule = Engine.buildSchedule(principal, rate, months);
  if (schedule.rows.at(-1).closingCents !== 0 ||
      schedule.rows.some(row => row.closingCents < 0) ||
      schedule.totalPrincipalCents !== principal ||
      schedule.totalPaymentCents !== principal + schedule.totalInterestCents) {
    schedulesReconcile = false;
    break;
  }
}
test("2,000 seeded loan schedules reconcile principal, interest, payment and closing balance", () => schedulesReconcile);
test("higher interest rate does not reduce EMI", () =>
  Engine.emiCents(100000000, 13, 120) >= Engine.emiCents(100000000, 12, 120));
const maxSchedule = Engine.buildSchedule(100000000000, 100, 600);
test("maximum supported rate and tenure close without non-finite totals", () =>
  maxSchedule.rows.at(-1).closingCents === 0 && Number.isFinite(maxSchedule.totalInterestCents));
const affordability = Engine.affordability(10000000, 1000000, 50, 12, 60);
test("affordability subtracts existing EMI correctly", () => affordability.ok && affordability.maxEmiCents === 4000000);
test("affordability estimate round-trips under its EMI cap", () =>
  Engine.emiCents(affordability.maxLoanCents, 12, 60) <= affordability.maxEmiCents);
test("month arithmetic handles year boundaries", () =>
  Engine.monthAt("2026-01", 12) === "2027-01");
test("currency formatting preserves cents and locale grouping", () =>
  Engine.formatMoney(123456750, "USD", { symbol: false }) === "1,234,567.50" &&
  Engine.formatMoney(123456750, "PKR", { symbol: false }) === "12,34,567.50" &&
  Engine.formatMoney(123456750, "INR", { symbol: false }) === "12,34,567.50" &&
  Engine.formatMoney(100000, "USD", { symbol: false }) === "1,000.00");
test("CSV export has UTF-8 BOM, header, and decimal amounts", () => {
  const csv = Engine.formatCsv(golden.rows, "PKR");
  return csv.charCodeAt(0) === 0xfeff &&
    csv.includes("Month,Date,Opening,EMI,Principal,Interest,Closing") &&
    csv.includes("88848.79");
});
test("calendar month arithmetic and URL value validation reject malformed values", () => {
  const params = new URLSearchParams("?amount=abc&tenure=99999");
  return !Engine.parseAmount(params.get("amount"), { min: 1, max: 1000000000 }).ok &&
    !Engine.parseTenure(params.get("tenure"), { min: 1, max: 50 }).ok;
});

if (!process.exitCode) console.log("PASS: " + tests.length + " EMI engine tests, including 2,000 seeded schedule checks.");
