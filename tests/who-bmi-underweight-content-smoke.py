from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = (ROOT / "build.py").read_text(encoding="utf-8")
CONTENT = (ROOT / "content_v13.py").read_text(encoding="utf-8")

REQUIRED = (
    "severe thinness below 16.00",
    "moderate thinness from 16.00 to 16.99",
    "mild thinness from 17.00 to 18.49",
    "WHO SuRF Report 2, Table 3.1",
    "overweight begins at 25.00",
    "obesity begins at 30.00",
    "one broad underweight label",
    "not separate",
    "or a diagnosis",
)

for source_name, source in (("build.py", BUILD), ("content_v13.py", CONTENT)):
    for phrase in REQUIRED:
        assert phrase.casefold() in source.casefold(), f"{source_name} is missing WHO guidance: {phrase}"

assert "https://iris.who.int/bitstream/handle/10665/43190/9241593024_eng.pdf" in CONTENT, (
    "Health hub must link the primary WHO source"
)
assert "six ranges" not in CONTENT, "WHO Table 3.1 must not be summarized with an ambiguous range count"
assert "calculator continues to display one broad underweight label" in CONTENT, (
    "Health hub must distinguish reference categories from calculator output"
)
assert "The English calculator result continues to display one broad underweight label" in BUILD, (
    "Health FAQ must not imply the calculator outputs three separate thinness labels"
)

print("PASS: WHO adult BMI subcategories, exact ranges, primary source and calculator-output scope")
