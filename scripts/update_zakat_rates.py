#!/usr/bin/env python3
"""Refresh the build-time Zakat metal-price snapshot.

The site is static, so rates are baked into data/zakat-rates.json at build
time instead of being fetched in the browser. Run this script to refresh the
snapshot, commit the file, and rebuild. Visitors can always overwrite the
baked price with their own jeweller quote on the page itself.

Sources (both public, no API key):
  * https://api.gold-api.com/price/XAU and /XAG - spot gold and silver in USD/oz
  * https://open.er-api.com/v6/latest/USD      - USD foreign-exchange rates

Usage:
  python3 scripts/update_zakat_rates.py            # fetch and rewrite the snapshot
  python3 scripts/update_zakat_rates.py --check    # validate only, exit 1 if stale
  python3 scripts/update_zakat_rates.py --offline --set PKR:gold=34000 --set PKR:silver=390
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request

TROY_OUNCE_GRAMS = 31.1034768
CURRENCIES = ("PKR", "USD", "GBP", "SAR", "AED")
GOLD_URL = "https://api.gold-api.com/price/XAU"
SILVER_URL = "https://api.gold-api.com/price/XAG"
FX_URL = "https://open.er-api.com/v6/latest/USD"
SNAPSHOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "zakat-rates.json")
STALE_AFTER_DAYS = 45
USER_AGENT = "calculatesallinone-rate-snapshot/1.0 (+https://calculateallinone.vercel.app/)"


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=25) as response:
        return json.loads(response.read().decode("utf-8"))


def per_gram(usd_per_ounce: float, fx: float) -> float:
    return round(usd_per_ounce / TROY_OUNCE_GRAMS * fx, 4)


def build_snapshot() -> dict:
    gold = fetch_json(GOLD_URL)
    silver = fetch_json(SILVER_URL)
    fx_payload = fetch_json(FX_URL)
    if fx_payload.get("result") != "success":
        raise SystemExit("FX provider did not return a success payload")
    fx = fx_payload["rates"]
    missing = [code for code in CURRENCIES if code not in fx and code != "USD"]
    if missing:
        raise SystemExit("FX provider is missing rates for: " + ", ".join(missing))
    gold_oz = float(gold["price"])
    silver_oz = float(silver["price"])
    rates = {}
    for code in CURRENCIES:
        multiplier = 1.0 if code == "USD" else float(fx[code])
        rates[code] = {"gold": per_gram(gold_oz, multiplier), "silver": per_gram(silver_oz, multiplier)}
    fetched_at = str(gold.get("updatedAt") or silver.get("updatedAt") or "").strip()
    updated = (fetched_at[:10] if fetched_at else "") or dt.datetime.now(dt.timezone.utc).date().isoformat()
    return {
        "version": 1,
        "updated": updated,
        "fetchedAt": fetched_at or updated + "T00:00:00Z",
        "unit": "gram",
        "purity": {"gold": "24 karat (999)", "silver": "999 fine"},
        "basis": "International spot converted at market FX, per gram",
        "sources": [
            {"name": "gold-api.com spot gold", "url": GOLD_URL},
            {"name": "gold-api.com spot silver", "url": SILVER_URL},
            {"name": "exchangerate-api.com USD rates", "url": FX_URL},
        ],
        "rates": rates,
        "disclaimer": (
            "Spot reference for planning only. Pakistani Sarafa and jeweller quotes, making charges and "
            "local premiums differ. Confirm the rate you use with your own dealer before paying Zakat."
        ),
    }


def apply_overrides(snapshot: dict, overrides: list[str]) -> None:
    for entry in overrides:
        try:
            key, value = entry.split("=", 1)
            code, metal = key.split(":", 1)
            code = code.strip().upper()
            metal = metal.strip().lower()
            price = float(value)
        except ValueError:
            raise SystemExit("Use --set CODE:metal=price, for example --set PKR:gold=34000")
        if code not in CURRENCIES or metal not in ("gold", "silver") or price <= 0:
            raise SystemExit("Override must use a supported currency, metal and a positive price: " + entry)
        snapshot["rates"].setdefault(code, {})[metal] = round(price, 4)


def validate(snapshot: dict, today: dt.date | None = None) -> list[str]:
    problems = []
    if snapshot.get("unit") != "gram":
        problems.append("unit must be 'gram'")
    updated = str(snapshot.get("updated", ""))
    try:
        snapshot_date = dt.date.fromisoformat(updated)
    except ValueError:
        problems.append("updated must be an ISO date")
        snapshot_date = None
    for code in CURRENCIES:
        entry = (snapshot.get("rates") or {}).get(code) or {}
        for metal in ("gold", "silver"):
            value = entry.get(metal)
            if not isinstance(value, (int, float)) or value <= 0:
                problems.append(f"rates.{code}.{metal} must be a positive number")
    if not snapshot.get("sources"):
        problems.append("sources must list at least one provider")
    if snapshot_date and today:
        age = (today - snapshot_date).days
        if age > STALE_AFTER_DAYS:
            problems.append(f"snapshot is {age} days old; refresh it before release")
        if age < 0:
            problems.append("snapshot date is in the future")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="validate the committed snapshot without fetching")
    parser.add_argument("--offline", action="store_true", help="keep current prices and only apply --set overrides")
    parser.add_argument("--set", dest="overrides", action="append", default=[], metavar="CODE:metal=price")
    parser.add_argument("--out", default=SNAPSHOT)
    args = parser.parse_args()
    today = dt.datetime.now(dt.timezone.utc).date()

    if args.check:
        with open(args.out, encoding="utf-8") as handle:
            snapshot = json.load(handle)
        problems = validate(snapshot, today)
        for problem in problems:
            print("FAIL: " + problem)
        if problems:
            return 1
        print(f"OK: snapshot {snapshot['updated']} covers " + ", ".join(CURRENCIES))
        return 0

    if args.offline:
        with open(args.out, encoding="utf-8") as handle:
            snapshot = json.load(handle)
    else:
        try:
            snapshot = build_snapshot()
        except (urllib.error.URLError, TimeoutError, KeyError, ValueError) as error:
            print("Fetch failed, snapshot left unchanged: " + str(error), file=sys.stderr)
            return 1

    if args.overrides:
        apply_overrides(snapshot, args.overrides)
    snapshot["updated"] = today.isoformat()
    problems = validate(snapshot, today)
    if problems:
        for problem in problems:
            print("FAIL: " + problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as handle:
        json.dump(snapshot, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    print(f"Wrote {args.out} for {snapshot['updated']}")
    for code in CURRENCIES:
        entry = snapshot["rates"][code]
        print(f"  {code}: gold {entry['gold']} / g, silver {entry['silver']} / g")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
