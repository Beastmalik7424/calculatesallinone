# Integration test on the built /tasbih-counter/ page.
# Every sentence checked here is tied to behaviour in static/app.js and the page template in build.py.
import html as html_lib
import re
import sys

PAGE = "public/tasbih-counter/index.html"
s = open(PAGE, encoding="utf-8").read()
text = html_lib.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", s, flags=re.S)))
text = re.sub(r"\s+", " ", text)

REQUIRED = [
    # How to count (keydown handler: Space or Enter when no button, field or link is focused)
    "Space or Enter",
    "Count one",
    # Phrases and targets (build.py t-phrase and t-target options; app.js activeTarget)
    "SubhanAllah",
    "La ilaha illallah",
    "33, 99 or 100",
    "1 to 10,000",
    "40 characters",
    # Progress messages (app.js tasbihLeft and tasbihReached)
    "confirms when the target is reached",
    # Undo and reset (app.js t-undo and t-reset handlers)
    "never goes below zero",
    "after you confirm",
    # Lifetime total (app.js increment adds one; undo and reset do not change it)
    "Lifetime counted total",
    "not reduced by undo or reset",
    # Storage and privacy (app.js writeStored and readStored, localStorage only)
    "stored in this browser",
    "not sent to our server",
    "stay in memory only",
    # Vibration (app.js paint(true) on a tap, first time the target is reached, if supported)
    "briefly",
    # Limits
    "does not send reminders",
    "does not play sounds",
]
FORBIDDEN = [
    # Claims the code does not support
    "per phrase",
    "syncs across devices",
    "cloud backup",
    "reminder notifications are sent",
]

fails = []
for phrase in REQUIRED:
    if phrase not in text:
        fails.append(f"missing: {phrase!r}")
for phrase in FORBIDDEN:
    if phrase.lower() in text.lower():
        fails.append(f"forbidden claim present: {phrase!r}")

meta = re.search(r'<meta name="description" content="([^"]*)"', s)
if not meta or not (120 <= len(html_lib.unescape(meta.group(1))) <= 160):
    fails.append("meta description length outside 120-160")
if 'name="robots" content="noindex' in s:
    fails.append("tasbih page must stay indexable")
if 'rel="canonical" href="https://calculateallinone.malikadeelbhatti.workers.dev/tasbih-counter/"' not in s:
    fails.append("canonical changed or missing")

print("FAILURES:", len(fails))
for f in fails:
    print(" ", f)
sys.exit(1 if fails else 0)
