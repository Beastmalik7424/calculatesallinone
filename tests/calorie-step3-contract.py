#!/usr/bin/env python3
"""Step 3 contract: adult-only calorie calculator source, UI, SEO and build wiring."""
import ast,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
page_source=(ROOT/"calorie_calculator.py").read_text(encoding="utf-8")
calculator_js=(ROOT/"static/calorie-calculator.js").read_text(encoding="utf-8")
smoke_test=(ROOT/"tests/calorie-calculator-smoke.cjs").read_text(encoding="utf-8")
seo_source=(ROOT/"seo_finalize.py").read_text(encoding="utf-8")
package=json.loads((ROOT/"package.json").read_text(encoding="utf-8"))
ast.parse(page_source,filename="calorie_calculator.py");ast.parse(seo_source,filename="seo_finalize.py")
assert "python3 tests/calorie-step3-contract.py" in package["scripts"]["build"]
assert "node tests/calorie-calculator-smoke.cjs" in package["scripts"]["build"]
assert all(t in calculator_js for t in ("mifflin","harris-benedict","katch-mcardle"))
assert "calculateLifeStageCalories" not in calculator_js and "pregnancyStatus" not in calculator_js
assert not re.search(r"pregnan|breast.?feed|lifeStage|DRI_ACTIVITY",calculator_js,re.I)
assert "if(age<18)" in calculator_js and "age>120" in calculator_js
assert not re.search(r'id="cal-(?:eligibility|pregnancy|breastfeeding|life-stage)',page_source,re.I)
assert "National Academies DRI 2023" not in page_source
assert "cal-pregnancy-weeks" not in page_source and "cal-breastfeeding-stage" not in page_source
assert "not intended for pregnancy or breastfeeding" in page_source.lower()
assert "adults aged 18 or older" in page_source.lower()
assert all(t in page_source for t in ("Mifflin–St Jeor","Revised Harris–Benedict","Katch–McArdle"))
assert "Results are estimates, not measurements or prescriptions." in page_source
assert "not a measured metabolic rate" in calculator_js
assert "has not been medically reviewed" in page_source.lower()
assert "No qualified medical professional has reviewed this calculator or its implementation" in page_source
assert "does not constitute medical or dietary advice" in page_source
assert "financial, tax" not in page_source
assert page_source.count("500 + 22 × fat-free mass") == 1
assert "No. This calculator is for adults aged 18 or older and does not estimate energy needs during pregnancy or breastfeeding." in page_source
assert '"/calorie-calculator/": "Adult Calorie Calculator | TDEE | CalculatesAll"' in seo_source
assert '"/calorie-calculator/": "Estimate adult maintenance calories and TDEE with three formulas.' in seo_source
assert "/calorie-calculator/" in page_source and "calorie-calculator.js" in page_source
assert "not intended for pregnancy or breastfeeding" in smoke_test.lower()
print("Step 3 adult-only source, formula, UI, SEO and build contract: PASS")
