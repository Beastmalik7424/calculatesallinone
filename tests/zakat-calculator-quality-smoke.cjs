#!/usr/bin/env node
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

function page(slug) {
  const file = path.join(__dirname, "..", "public", slug, "index.html");
  assert.ok(fs.existsSync(file), "Missing generated page: " + slug);
  return fs.readFileSync(file, "utf8");
}
function visibleText(html) {
  return html.replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;|&#160;/g, " ")
    .replace(/&amp;/g, "&").replace(/&quot;/g, '"')
    .replace(/&#39;|&apos;/g, "'").replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">").replace(/\s+/g, " ").trim();
}
const en = page("zakat-calculator");
const ur = page("ur/zakat-calculator");
const enText = visibleText(en);
const urText = visibleText(ur);
for (const id of [
  "z-currency", "z-school-of-thought", "z-nisab-method", "z-metal-price-unit",
  "z-jafari-nisab-method", "z-jafari-trade-value", "z-jafari-owner", "z-jafari-acquired",
  "z-jafari-hawl", "z-jafari-intent", "z-jafari-access", "z-jafari-market",
  "z-jafari-coins-used-as-money", "z-jafari-coin-inputs", "z-jafari-gold-coins-weight",
  "z-jafari-silver-coins-weight", "z-jafari-gold-coins-hawl", "z-jafari-silver-coins-hawl",
  "z-jafari-coins-access",
  "z-silverprice", "z-goldprice", "z-cash", "z-bank", "z-wallet", "z-savings",
  "z-gold", "z-silver", "z-jewellery", "z-businesscash", "z-stock", "z-recv",
  "z-property", "z-debts", "z-paid",
  "z-hawl", "zakat-result"
]) {
  assert.match(en, new RegExp('id="' + id + '"'), "English calculator missing " + id);
  assert.match(ur, new RegExp('id="' + id + '"'), "Urdu calculator missing " + id);
}
for (const term of [
  "ISO 4217", "silver Nisab", "gold Nisab", "612.36", "87.48", 
  "503,529", "1446–1447 AH", "1447 AH (2026)", "State Bank of Pakistan", "first day of Ramazan",
  "saving, profit and loss sharing", "2.5%", "personal Zakat Nisab",
  "PKR 1,837,080", "PKR 700,000", "PKR 2,000,000", "PKR 50,000",
  "bank deduction threshold changes yearly", "Which assets to include", "Which liabilities may be deducted", "How the calculation works", "Worked example with checkable arithmetic", "Personal-use property and other exclusions", "Pakistan bank deduction threshold is separate", "Worldwide currency support, privacy and limitations", "Worked example",
  "does not fetch a live metal price", "qualified scholar", "Sources",
  "Hanafi", "Sayyid Sistani",
  "obligatory precaution", "Khums", "69.12 g", "483.84 g",
  "11.6638", "trading goods", "personal-use gold/silver jewellery",
  "ordinary banknotes", "right of disposal", "capital cost", "contract of exchange",
  
  
  "Hawl checkbox is self-reported", "does not track balances throughout the lunar year",
   "not a complete Hanafi fiqh engine",
  "Do not enter the same jewellery value in both", "Enter each mobile wallet balance only once", "Pakistan Zakat calculator", "Muhammad Fayyaz Adeel"
]) {
  assert.ok(enText.toLowerCase().includes(term.toLowerCase()), "English page missing approved content: " + term);
}
for (const term of [
  "503,529", "612.36", "87.48", "1446–1447", "رمضان کے پہلے دن", "پاکستان", "نصاب",
  "اثاثے", "واجبات", "2.5", "رمضان کے پہلے دن", "ہر سال بدلتی ہے",
  "سیستانی", "جعفری", "احتیاطِ واجب", "خمس", "69.12", "483.84",
  "11.6638", "حنفی", "تجارتی مال",
  "محمد فیاض عدیل", "خود تصدیق", "پورے قمری سال", "ایک ہی زیور کی قیمت", "مکمل فقہی انجن", "موبائل والیٹ کی رقم صرف ایک بار درج کریں"
]) {
  assert.ok(urText.includes(term), "Urdu page missing approved localized content: " + term);
}
function faqSummaryCount(html) {
  return Array.from(html.matchAll(/<summary\b[^>]*>([\s\S]*?)<\/summary>/gi))
    .filter(match => !/Additional assets|اضافی اثاثے/i.test(match[1]))
    .length;
}
assert.equal(faqSummaryCount(en), 4, "English Zakat page must retain four concise page-specific FAQs");
assert.equal(faqSummaryCount(ur), 4, "Urdu Zakat page must retain four concise page-specific FAQs");
const enNisab = en.match(/<select id="z-nisab-method"[^>]*>([\s\S]*?)<\/select>/);
const urNisab = ur.match(/<select id="z-nisab-method"[^>]*>([\s\S]*?)<\/select>/);
assert.ok(enNisab && urNisab, "Both locales must expose the Nisab selector");
assert.equal((enNisab[1].match(/<option\b/g) || []).length, 2, "English UI must expose only the Hanafi gold and silver Nisab choices");
assert.equal((urNisab[1].match(/<option\b/g) || []).length, 2, "Urdu UI must expose the same two Hanafi Nisab choices");

const enSchool = en.match(/<select id="z-school-of-thought"[^>]*>([\s\S]*?)<\/select>/);
const urSchool = ur.match(/<select id="z-school-of-thought"[^>]*>([\s\S]*?)<\/select>/);
assert.ok(enSchool && urSchool, "Both locales must expose the school-of-thought selector");
assert.equal((enSchool[1].match(/<option\b/g) || []).length, 2, "English UI must expose only Hanafi and the named Ja'fari authority");
assert.equal((urSchool[1].match(/<option\b/g) || []).length, 2, "Urdu UI must expose the same two methods");
assert.match(en, /value="jafari-sistani"/, "Sistani calculation path must be explicitly named");
assert.match(en, /value="tola"/, "Sindh Government standard tola unit must be selectable");
assert.match(en, /value="ounce"/, "Troy ounce unit must be selectable");
assert.match(en, /31\.1034768 g/, "Troy ounce conversion must be visible");
assert.match(ur, /31\.1034768 گرام/, "Urdu page must explain the troy ounce conversion");
assert.match(en, /11\.6638 g/, "Sindh Government standard tola conversion must be visible");
assert.match(en, /Sindh Government standard tola/, "The 11.6638 g unit must be named as the Sindh Government standard, not a universal Pakistani market tola");
const enMetalUnits = en.match(/<select id="z-metal-price-unit"[^>]*>([\s\S]*?)<\/select>/);
const urMetalUnits = ur.match(/<select id="z-metal-price-unit"[^>]*>([\s\S]*?)<\/select>/);
assert.ok(enMetalUnits && urMetalUnits, "Both locales must expose the metal price unit selector");
assert.equal((enMetalUnits[1].match(/<option\b/g) || []).length, 3, "English UI must expose exactly gram, standard tola and troy ounce");
assert.equal((urMetalUnits[1].match(/<option\b/g) || []).length, 3, "Urdu UI must expose exactly the same three price units");
assert.match(en, /12\.5 g/, "The 12.5 g competing convention must be disclosed");
assert.match(ur, /12\.5 گرام/, "Urdu content must disclose the 12.5 g competing convention");
assert.match(en, /zakat-on-jewellery/, "English content must cite the scholar-reviewed jewellery and tola guidance");
assert.match(ur, /zakat-on-jewellery/, "Urdu content must cite the scholar-reviewed jewellery and tola guidance");
assert.doesNotMatch(en, /id="zakat-next"|id="zakat-back"|zakat-step-progress/, "English calculator must not expose wizard navigation");
assert.doesNotMatch(ur, /id="zakat-next"|id="zakat-back"|zakat-step-progress/, "Urdu calculator must not expose wizard navigation");
for (const id of ["z-investments","z-pension","z-crypto"]) {
  assert.doesNotMatch(en, new RegExp('id="' + id + '"'), "Unverified asset field must not be offered: " + id);
  assert.doesNotMatch(ur, new RegExp('id="' + id + '"'), "Unverified asset field must not be offered in Urdu: " + id);
}
assert.match(en, /id="z-sunni-fields"/, "Sunni fields must have a separate visibility container");
for (const [name, html] of [["English", en], ["Urdu", ur]]) {
  const wrapperAt = html.indexOf('id="z-sunni-asset-fields"');
  const jafariAt = html.indexOf('id="z-jafari-fields"');
  assert.ok(wrapperAt >= 0 && jafariAt > wrapperAt, name + " Sunni assets/liabilities wrapper must precede the Ja'fari section");
  for (const id of ["z-cash","z-bank","z-wallet","z-savings","z-gold","z-silver","z-jewellery","z-businesscash","z-stock","z-recv","z-property","z-debts","z-paid","z-hawl"]) {
    const fieldAt = html.indexOf('id="' + id + '"');
    assert.ok(fieldAt > wrapperAt && fieldAt < jafariAt, name + " Sunni-only field must be inside its visibility wrapper: " + id);
  }
}
assert.match(en, /id="z-jafari-fields"[^>]*hidden/, "Sistani fields must be separately hidden by default");
assert.match(en, /id="z-jafari-coin-inputs"[^>]*hidden/, "Sistani coin weights must remain hidden until the user confirms qualifying currency coins");
assert.match(ur, /id="z-jafari-coin-inputs"[^>]*hidden/, "Urdu Sistani coin weights must remain hidden until the user confirms qualifying currency coins");
assert.match(en, /id="z-jafari-coins-used-as-money"/, "Sistani coin currency-use eligibility must be explicit");
assert.match(en, /11 lunar months/, "Sistani coin ownership must disclose the 11-month condition");
assert.match(urText, /11 قمری مہینے/, "Urdu Sistani coin ownership must disclose the 11-month condition");
assert.match(en, /sistani\.org\/english\/book\/48\/8243/, "English content must cite Sistani's official mithqal conversion table");
assert.match(ur, /sistani\.org\/english\/book\/48\/8243/, "Urdu content must cite Sistani's official mithqal conversion table");
const appJs = fs.readFileSync(path.join(__dirname, "..", "static", "app.js"), "utf8");
assert.match(appJs, /troy ounce/i, "Metal-price validation guidance must include the supported troy-ounce unit");
assert.match(appJs, /jafariCoinsAccessContinuous/, "Sistani personal-coin disposal condition must reach the calculation engine");
assert.match(appJs, /z-jafari-coins-access/, "Sistani personal-coin disposal must have a dedicated UI control");
assert.match(en, /sistani\.org\/english\/book\/48\/2323/, "English content must cite Sistani's official trading-goods ruling");
assert.match(ur, /sistani\.org\/english\/book\/48\/2323/, "Urdu content must cite Sistani's official trading-goods ruling");
assert.match(en, /sindhlaws\.gov\.pk/, "English content must cite the Sindh Government conversion table");
assert.match(ur, /sindhlaws\.gov\.pk/, "Urdu content must cite the Sindh Government conversion table");
assert.match(en, /which-debts-affect-zakat-for-both-debtor-and-creditor/, "English content must cite scholarly debt-rule guidance");
assert.match(ur, /which-debts-affect-zakat-for-both-debtor-and-creditor/, "Urdu content must cite scholarly debt-rule guidance");
assert.match(ur, /answerstofatawa\/118729/, "Urdu content must cite the Hanafi gold and silver Nisab reference");
assert.doesNotMatch(ur, /zatca\.gov\.sa|aliftaa\.jo/, "The two-option calculator must not promote unrelated Nisab conversion systems as its own methods");

assert.match(enNisab[1], /value="gold-87"/);
assert.doesNotMatch(enNisab[1], /gold-85|silver-595|gold-96/);

assert.match(urNisab[1], /value="gold-87"/);
assert.doesNotMatch(urNisab[1], /gold-85|silver-595|gold-96/);



for (const term of [
  "503,529", "612.36", "87.48", "زکوٰۃ سال", "پاکستان", "نصاب",
  "اثاثے", "واجبات", "2.5"
]) {
  assert.ok(urText.includes(term), "Urdu page missing localized topic: " + term);
}
assert.ok(enText.length > 500, "English Zakat page must contain the requested substantive guidance");
assert.ok(urText.length > 300, "Urdu Zakat page must contain the translated guidance");
for (const [name, html] of [["English", en], ["Urdu", ur]]) {
  const submitAt = html.indexOf('id="zakat-submit"');
  const assetAt = html.indexOf('id="z-cash"');
  const lastPriceAt = html.indexOf('id="z-goldprice"');
  const resultAt = html.indexOf('id="zakat-result"');
  assert.ok(assetAt > 0 && lastPriceAt > assetAt, name + " asset and price inputs must be present");
  assert.ok(submitAt > lastPriceAt, name + " Calculate button must follow every input");
  assert.ok(resultAt > submitAt, name + " result must follow the Calculate button");
  assert.equal(html.indexOf('id="zakat-submit-bottom"'), -1, name + " must expose a single Calculate button");
  const beforeSubmit = html.slice(Math.max(0, submitAt - 260), submitAt);
  assert.match(beforeSubmit, /fixed inset-x-0 bottom-0/, name + " Calculate button must remain pinned to the viewport bottom on initial load");
  assert.doesNotMatch(beforeSubmit, /top-0|top-[0-9]/, name + " Calculate button must not be pinned to the top");
  for (const id of ["z-currency","z-school-of-thought","z-nisab-method","z-metal-price-unit","z-silverprice","z-goldprice",
    "z-cash","z-bank","z-wallet","z-savings","z-gold","z-silver","z-jewellery","z-businesscash","z-stock","z-recv","z-property","z-debts","z-paid","z-hawl"]) {
    assert.ok(html.indexOf('id="' + id + '"') < submitAt, name + " input must precede Calculate: " + id);
  }
  for (const match of html.matchAll(/id="(z-jafari-[^"]+)"/g)) {
    assert.ok(match.index < submitAt, name + " Ja'fari input must precede Calculate: " + match[1]);
  }
}
assert.match(en, /application\/ld\+json/, "English page must retain structured data");
assert.match(ur, /application\/ld\+json/, "Urdu page must retain structured data");
assert.match(en, /canonical/i, "English page must retain canonical metadata");
assert.match(ur, /canonical/i, "Urdu page must retain canonical metadata");
assert.ok(!en.includes("islamweb.net/en/fatwa/81355"), "English page must not cite the unsupported Islamweb reference for Nisab");
assert.ok(!ur.includes("islamweb.net/en/fatwa/81355"), "Urdu page must not cite the unsupported Islamweb reference for Nisab");
// Responsive layout regression: use compact two-column asset fields while preserving 44px controls.
const zakatCss = fs.readFileSync(path.join(__dirname, "..", "styles", "input.css"), "utf8");
assert.match(zakatCss, /body:has\(#zakat-form\) #zakat-form \.zakat-section \.grid\s*\{\s*grid-template-columns:\s*repeat\(2, minmax\(0, 1fr\)\)\s*!important;/,
  "Zakat asset steps must use a compact two-column field grid on mobile");
assert.match(zakatCss, /body:has\(#zakat-form\) #zakat-form \[data-zakat-step="setup"\] \.grid\s*\{\s*grid-template-columns:\s*repeat\(2, minmax\(0, 1fr\)\)\s*!important;/,
  "Zakat currency and school fields must sit side by side on standard mobile widths");
assert.match(zakatCss, /@media\s*\(min-width:\s*320px\)[\s\S]*?\[data-zakat-step="setup"\] \.grid > div > label\s*\{[\s\S]*?min-height:\s*3rem;/,
  "Zakat setup labels must remain aligned from 320px so the first-screen form fits compact phones");
assert.match(zakatCss, /\[data-zakat-step="setup"\] \.grid > div > label\s*\{[\s\S]*?min-height:\s*3rem;/,
  "Zakat setup labels must have equal height so paired controls align vertically");
assert.match(zakatCss, /#main \.ca-tool-zakat-calculator #zakat-form\s*\{[\s\S]*?max-width:\s*38rem;/,
  "Zakat calculator must be slightly wider than its previous 36rem width");
assert.match(zakatCss, /#main \.ca-tool-zakat-calculator #zakat-form > div\.fixed\s*\{[\s\S]*?justify-content:\s*center;/,
  "Zakat pinned action bar must centre its action on the first screen");
assert.match(zakatCss, /#main \.ca-tool-zakat-calculator #zakat-form > div\.fixed > #zakat-submit\s*\{[\s\S]*?max-width:\s*38rem;/,
  "Zakat pinned action must share the calculator column width");
assert.match(zakatCss, /#main \.ca-tool-zakat-calculator #zakat-form > div\.fixed\s*\{[\s\S]*?env\(safe-area-inset-bottom\)/,
  "Zakat pinned action must respect the device safe area on the first screen");
assert.match(zakatCss, /body:has\(#zakat-form\) #zakat-form :is\(input:not\(\[type="checkbox"\]\), select, textarea\)\s*\{\s*min-height:\s*44px\s*!important;/,
  "Zakat form controls must retain accessible 44px minimum height");

console.log("Zakat global calculator content and localization gates: PASS");

// Pure calculation-engine tests. These are independent of page rendering.
const { calculate, validateCurrency } = require("../static/zakat-calculator.js");
assert.equal(validateCurrency("pkr"), "PKR");
assert.equal(validateCurrency("usd"), "USD");
assert.throws(() => validateCurrency("PK"), /three-letter/);
assert.throws(() => validateCurrency("US1"), /three-letter/);
assert.throws(() => validateCurrency("ZZZ"), /not supported/);

const base = {
  currency: "PKR", nisabMethod: "silver", silverPricePerGram: 100,
  goldPricePerGram: 10000, hawlComplete: true, zakatPaid: 0,
  liabilities: 100, assets: { cash: 10000, bank: 20000 }
};
let result = calculate(base);
assert.equal(result.nisabThreshold, 61236);
assert.equal(result.totalAssets, 30000);
assert.equal(result.netAssets, 29900);
assert.equal(result.status, "below_nisab");
assert.equal(result.balanceDue, 0);

// Regression contract: mobile wallet balances are zakatable cash assets on the Sunni/Hanafi path.
assert.ok(require("../static/zakat-calculator.js").assetKeys.includes("wallet"), "Wallet must be a first-class Sunni asset key");
result = calculate({ ...base, assets: { cash: 10000, bank: 20000, wallet: 5000 } });
assert.equal(result.totalAssets, 35000, "Mobile wallet balance must be included exactly once in total assets");
assert.equal(result.netAssets, 34900, "Wallet balance must flow into net assets before liabilities");

result = calculate({ ...base, assets: { cash: 70000 } });
assert.equal(result.status, "payable");
assert.equal(result.zakatBeforePaid, 1747.5);
assert.equal(result.balanceDue, 1747.5);
result = calculate({ ...base, liabilities: 50000, assets: { cash: 500000, gold: 100000 } });
assert.equal(result.netAssets, 550000, "Cash and gold value less eligible short-term liabilities must produce 550,000 net wealth");
assert.equal(result.zakatBeforePaid, 13750, "Zakat at 2.5 percent of 550,000 must be 13,750 above Nisab");
result = calculate({ ...base, liabilities: 200, assets: { cash: 100 } });
assert.equal(result.netAssets, 0, "Net wealth must be floored at zero when liabilities exceed eligible assets");
assert.equal(result.balanceDue, 0, "No Zakat is payable when eligible net wealth is zero");
result = calculate({ ...base, assets: { cash: 61235.99 }, liabilities: 0 });
assert.equal(result.status, "below_nisab", "wealth one paisa below Nisab must not qualify");
result = calculate({ ...base, assets: { cash: 0 }, liabilities: 0 });
assert.equal(result.status, "below_nisab", "zero eligible assets must not produce payable Zakat");
assert.equal(result.balanceDue, 0);
result = calculate({ ...base, assets: { cash: 61236 }, liabilities: 0 });
assert.equal(result.status, "payable", "wealth exactly equal to Nisab must qualify");
result = calculate({ ...base, assets: { cash: 70000 }, hawlComplete: false });
assert.equal(result.status, "hawl_incomplete");
assert.equal(result.zakatBeforePaid, 0);
result = calculate({ ...base, assets: { cash: 70000 }, zakatPaid: 500 });
assert.equal(result.balanceDue, 1247.5);
assert.equal(result.overpayment, 0);
result = calculate({ ...base, assets: { cash: 70000 }, zakatPaid: 2000 });
assert.equal(result.balanceDue, 0);
assert.equal(result.overpayment, 252.5);

result = calculate({ ...base, nisabMethod: "gold-87", assets: { cash: 900000 }, goldPricePerGram: 10000 });
assert.equal(result.nisabThreshold, 874800);
assert.equal(result.nisabGrams, 87.48);
for (const [nisabMethod, grams, priceKey] of [["gold-87", 87.48, "goldPricePerGram"], ["silver", 612.36, "silverPricePerGram"]]) {
  const result = calculate({ ...base, nisabMethod, [priceKey]: 100, assets: { cash: grams * 100 }, hawlComplete: true });
  assert.equal(result.nisabGrams, grams, nisabMethod + " must remain a supported Nisab choice");
}

for (const bad of [-1, NaN, Infinity, -Infinity, "not-a-number"]) {
  assert.throws(() => calculate({ ...base, assets: { cash: bad } }));
  assert.throws(() => calculate({ ...base, assets: { wallet: bad } }), "Invalid wallet amounts must be rejected");
  assert.throws(() => calculate({ ...base, liabilities: bad }));
  assert.throws(() => calculate({ ...base, silverPricePerGram: bad }));
  assert.throws(() => calculate({ ...base, zakatPaid: bad }));
}
assert.throws(() => calculate({ ...base, nisabMethod: "unknown" }), /Nisab method/);
assert.throws(() => calculate({ ...base, metalPriceUnit: "unknown" }), /unit/i);
result = calculate({ ...base, metalPriceUnit: "ounce", silverPricePerGram: 100 * 31.1034768, assets: { cash: 70000 } });
assert.ok(Math.abs(result.metalPricePerGram - 100) < 1e-10);
assert.ok(Math.abs(result.nisabThreshold - 61236) < 1e-7);
assert.throws(() => calculate({ ...base, currency: "ZZZ" }), /not supported/);
assert.throws(() => calculate({ ...base, assets: { cash: Number.MAX_VALUE, bank: Number.MAX_VALUE } }), /supported calculation range/);

// Deterministic property simulation: 2,000 varied asset/liability combinations.
let seed = 20261115;
function random() { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; }
for (let i = 0; i < 2000; i++) {
  const assets = {};
  for (const key of ["cash","bank","savings","gold","silver","jewellery","businessCash","stock","receivables","property"]) {
    assets[key] = Math.floor(random() * 25000000) / 100;
  }
  const liabilities = Math.floor(random() * 10000000) / 100;
  const price = 10 + random() * 500;
  const paid = Math.floor(random() * 500000) / 100;
  const r = calculate({
    currency: "PKR", nisabMethod: i % 2 === 0 ? "gold-87" : "silver",
    silverPricePerGram: price, goldPricePerGram: price * 100,
    assets, liabilities, zakatPaid: paid, hawlComplete: i % 2 === 0
  });
  assert.ok(r.totalAssets >= 0 && r.totalLiabilities >= 0 && r.netAssets >= 0);
  assert.ok(r.balanceDue >= 0 && r.overpayment >= 0);
  assert.ok(r.balanceDue <= r.zakatBeforePaid);
  assert.ok(r.zakatBeforePaid === 0 || Math.abs(r.zakatBeforePaid - r.netAssets * 0.025) < 1e-7);
}
console.log("Zakat calculation engine: 2,000 deterministic scenarios passed");


// Regression coverage for the Urdu first-screen heading and the revised search snippet.
assert.ok(urText.includes("نصاب کے لیے دھاتوں کی قیمت"), "Urdu calculator must translate the metal-prices heading");
assert.ok(!urText.includes("Metal prices for Nisab"), "Urdu calculator must not expose the English metal-prices heading");
assert.ok(enText.includes("No sign-up is required"), "English first-screen copy must explain that no account is required");
assert.ok(urText.includes("اکاؤنٹ بنانے کی ضرورت نہیں"), "Urdu first-screen copy must explain that no account is required");
const enTitle = en.match(/<title>(.*?)<\/title>/i);
const urTitle = ur.match(/<title>(.*?)<\/title>/i);
const enDescription = en.match(/<meta name="description" content="([^"]*)"/i);
const decodeMeta = (value) => value.replace(/&#x27;|&#39;/gi, "'").replace(/&quot;/g, '"').replace(/&amp;/g, "&");
assert.ok(enTitle && decodeMeta(enTitle[1]) === "Pakistan Zakat Calculator | Hanafi & Sistani Ja'fari", "English title must target Pakistan search intent and the supported methods");
assert.ok(urTitle && decodeMeta(urTitle[1]).includes("آن لائن زکوٰۃ کیلکولیٹر"), "Urdu title must identify the online Zakat calculator");
assert.ok(enDescription && decodeMeta(enDescription[1]).includes("PKR or other currencies") && decodeMeta(enDescription[1]).includes("limited Ja'fari method"), "English description must disclose Pakistan and international scope and the limited Sistani method");
assert.ok(urText.includes("احتیاطِ واجب کی بنا پر"), "Urdu Sistani guidance must explicitly retain the obligatory-precaution qualification");
const deobandFatwaUrl = "https://darulifta-deoband.com/home/en/qa/47525";
assert.ok(enText.includes("Darul Uloom Deoband") && enText.includes("fatwa 1146/907/D=10/1434") && enText.includes("612 g silver Nisab"), "English Hanafi guide must describe the combined gold-and-cash example and identify the Deoband fatwa");
assert.ok(urText.includes("دارالعلوم دیوبند") && urText.includes("فتویٰ 1146/907/D=10/1434") && urText.includes("612 گرام چاندی"), "Urdu Hanafi guide must describe the combined gold-and-cash example and identify the Deoband fatwa");
assert.ok(en.includes(deobandFatwaUrl) && ur.includes(deobandFatwaUrl), "Both language pages must link directly to the official Darul Uloom Deoband source");
assert.ok(!en.includes("islamqa.org/hanafi/darulifta-deoband/109691") && !ur.includes("islamqa.org/hanafi/darulifta-deoband/109691"), "Both language pages must avoid the secondary mirror when the primary source is available");


// Zakat-only compact form and result-scroll regression contract.
const zakatCssSource = fs.readFileSync(path.join(__dirname, "..", "styles", "input.css"), "utf8");
const zakatAppSource = fs.readFileSync(path.join(__dirname, "..", "static", "app.js"), "utf8");
for (const [locale, html] of [["English", en], ["Urdu", ur]]) {
  assert.match(html, /class="zakat-section space-y-2" data-zakat-step="sunni-assets-a"/,
    locale + " Zakat asset sections must use compact vertical spacing");
  assert.doesNotMatch(html, /class="zakat-section space-y-3"/,
    locale + " Zakat sections must not retain the previous loose vertical spacing");
  assert.match(html, /<h2 class="text-base font-semibold/,
    locale + " Zakat section headings must use compact text-base sizing");
  assert.doesNotMatch(html, /<h2 class="text-lg font-semibold/,
    locale + " Zakat section headings must not retain text-lg sizing");
  assert.match(html, /class="grid sm:grid-cols-2 gap-2"/,
    locale + " Zakat asset grids must use tightened gaps");
}
assert.match(zakatCssSource, /#main \.ca-tool-zakat-calculator #zakat-result\s*\{[^}]*scroll-margin-top:\s*6rem/s,
  "Zakat result must reserve space below the sticky site header when scrolled into view");
assert.match(zakatAppSource, /scrollIntoView\(/,
  "Zakat calculation must scroll the result into view after it is rendered");
assert.match(zakatAppSource, /prefers-reduced-motion/,
  "Zakat result scrolling must respect the reduced-motion accessibility preference");

// The result must be highlighted and scannable: headline amount, then the arithmetic rows.
assert.match(zakatAppSource, /zakat-result-card/,
  "Zakat results must render the highlighted result card");
assert.match(zakatAppSource, /data-zakat-amount/,
  "Zakat results must expose the payable amount as the headline figure");
assert.match(zakatAppSource, /zakat-result-row/,
  "Zakat results must render one row per arithmetic step");
assert.match(zakatCssSource, /\.zakat-result-card\s*\{[^}]*background:\s*#f0fdfa/s,
  "Zakat payable results must use the highlighted teal surface");
assert.match(zakatCssSource, /\.zakat-result-amount\s*\{[^}]*font-size:\s*1\.9rem[^}]*font-weight:\s*800/s,
  "Zakat payable amounts must be large and bold");
assert.match(zakatCssSource, /\.zakat-result-card\[data-zakat-state="below"\][^{]*\{[^}]*background:\s*#fffbeb/s,
  "Zakat below-Nisab results must use the amber caution surface");
assert.match(zakatCssSource, /\.dark #main \.ca-tool-zakat-calculator \.zakat-result-card\s*\{[^}]*background:\s*#042f2e/s,
  "Zakat result cards must stay readable in dark mode");
assert.match(zakatCssSource, /#zakat-result\[data-zakat-state="error"\][^{]*\{[^}]*background:\s*#fef2f2/s,
  "Zakat validation errors must use the red error surface");

// Build-time rate snapshot: committed, dated, and published as a static asset.
const snapshotPath = path.join(__dirname, "..", "public", "assets", "zakat-rates.json");
assert.ok(fs.existsSync(snapshotPath), "The build must publish /assets/zakat-rates.json");
const snapshot = JSON.parse(fs.readFileSync(snapshotPath, "utf8"));
assert.match(snapshot.updated, /^\d{4}-\d{2}-\d{2}$/, "The rate snapshot must carry an ISO updated date");
assert.equal(snapshot.unit, "gram", "The rate snapshot must state its per-gram basis");
assert.ok(Array.isArray(snapshot.sources) && snapshot.sources.length > 0, "The rate snapshot must name its sources");
for (const code of ["PKR", "USD", "GBP", "SAR", "AED"]) {
  const entry = (snapshot.rates || {})[code];
  assert.ok(entry && entry.gold > 0 && entry.silver > 0, "The rate snapshot must include gold and silver for " + code);
}
const snapshotAgeDays = Math.floor((Date.now() - Date.parse(snapshot.updated)) / 86400000);
assert.ok(snapshotAgeDays <= 45, "The rate snapshot is " + snapshotAgeDays + " days old; refresh it with scripts/update_zakat_rates.py");

for (const [name, html] of [["English", en], ["Urdu", ur]]) {
  for (const id of ["z-quick-panel", "z-quick-cash", "z-quick-silver", "z-quick-hawl", "zakat-mode-quick", "zakat-mode-detailed", "zakat-rate-apply", "zakat-rate-note"]) {
    assert.match(html, new RegExp('id="' + id + '"'), name + " calculator missing " + id);
  }
  assert.equal((html.match(/data-zakat-rate="/g) || []).length, 10,
    name + " calculator must offer the five currency buttons in the quick panel and beside the metal prices");
  for (const code of ["PKR", "USD", "GBP", "SAR", "AED"]) {
    assert.ok(html.includes('data-zakat-rate="' + code + '"'), name + " calculator must offer a " + code + " rate button");
  }
  assert.match(html, /id="z-quick-panel"[^>]*hidden/, name + " calculator must open on the full form, not quick mode");
  const primaryStart = html.indexOf("data-zakat-primary");
  const quickAt = html.indexOf('id="z-quick-panel"');
  const detailsAt = html.indexOf("<details");
  assert.ok(primaryStart > 0 && quickAt > primaryStart && quickAt < detailsAt,
    name + " quick estimate inputs must sit inside the first-screen primary block, before the long asset list");
  for (const id of ["z-quick-cash", "z-quick-silver", "z-quick-hawl"]) {
    assert.ok(html.indexOf('id="' + id + '"') < html.indexOf('id="zakat-submit"'), name + " " + id + " must precede the Calculate action");
  }
  if (name === "English") {
    assert.match(html, /snapshot rate/i, "English calculator must label the baked rate as a snapshot");
  }
}
assert.match(ur, /فوری تخمینہ/, "Urdu calculator must label the quick estimate mode in Urdu");
assert.match(ur, /اسنیپ شاٹ/, "Urdu calculator must describe the rate snapshot in Urdu");
