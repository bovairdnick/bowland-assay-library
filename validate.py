"""
Bowland Assay - Library validator.

Run it before any figure leaves this building:

    python validate.py

It does not check that the Library is interesting. It checks that it is
true to its sources, internally consistent, and that nothing has been
filled in from what the data probably meant.

Every check below exists because a real fault got through on 15 December
2026. The rule they enforce is the Library's first rule:

    If it is not printed on the page, it does not go in the file.
    "Probably" is not a source.

Exit code 0 = clean. 1 = at least one ERROR. WARNs never fail the run;
they are the "look again" list.
"""

import csv
import glob
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))

COLUMNS = [
    "observed", "source", "house", "sale_name", "sale_code", "sale_location",
    "sale_date", "lot", "no_reserve", "maker", "model", "variant", "reference",
    "year", "material", "estimate_low", "estimate_high", "estimate_basis",
    "currency", "sold_total", "price_basis", "outcome", "provenance", "note",
    "lot_url",
]

# Currency the house publishes in, by saleroom. A mismatch means a row was
# typed from the wrong sale.
CURRENCY_BY_LOCATION = {
    "new york": "USD",
    "hong kong": "HKD",
    "geneva": "CHF",
    "london": "GBP",
}

# Reference shapes we have actually observed, per maker. A reference that
# does not match is not necessarily wrong - it is worth a second look,
# because this is how model codes got filed as references the first time.
REFERENCE_SHAPE = {
    "A. Lange & Sohne": re.compile(r"^\d{3}\.\d{3}\s?[A-Z]{0,3}$"),
    "De Bethune": re.compile(r"^DB[0-9A-Z]+$"),
}

DOMAIN_BY_HOUSE = {
    "phillips.com": "phillips.com",
    "christies.com": "christies.com",
}

errors, warnings = [], []


def err(row_id, msg):
    errors.append(f"ERROR  {row_id}  {msg}")


def warn(row_id, msg):
    warnings.append(f"WARN   {row_id}  {msg}")


def as_int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def load(path):
    with open(path, encoding="utf-8") as f:
        raw = list(csv.reader(f))
    if not raw:
        err(os.path.basename(path), "file is empty")
        return []
    header = raw[0]
    if header != COLUMNS:
        err(os.path.basename(path), f"header does not match the agreed schema")
        return []
    out = []
    for i, r in enumerate(raw[1:], start=2):
        if len(r) != len(COLUMNS):
            err(f"{os.path.basename(path)}:{i}", f"{len(r)} fields, expected {len(COLUMNS)}")
            continue
        d = dict(zip(COLUMNS, r))
        d["_file"] = os.path.basename(path)
        d["_line"] = i
        out.append(d)
    return out


def check_row(r):
    rid = f"{r['_file']}:{r['_line']} lot {r['lot']}"

    # 1. The money has to be money.
    lo, hi, sold = as_int(r["estimate_low"]), as_int(r["estimate_high"]), as_int(r["sold_total"])
    if sold is None or sold <= 0:
        err(rid, f"sold_total is not a positive number: {r['sold_total']!r}")
    if r["estimate_basis"] == "range":
        if lo is None or hi is None:
            err(rid, "estimate_basis is 'range' but an estimate is missing")
        elif lo >= hi:
            err(rid, f"estimate_low {lo} is not below estimate_high {hi}")
    elif r["estimate_basis"] == "in excess of":
        if lo is None:
            err(rid, "estimate_basis is 'in excess of' but estimate_low is missing")
        if r["estimate_high"] != "unknown":
            err(rid, "'in excess of' must leave estimate_high as unknown")
    else:
        err(rid, f"estimate_basis not recognised: {r['estimate_basis']!r}")

    # 2. The currency must be the one that saleroom publishes in.
    want = CURRENCY_BY_LOCATION.get(r["sale_location"].strip().lower())
    if want and r["currency"] != want:
        err(rid, f"{r['sale_location']} publishes in {want}, row says {r['currency']}")

    # 3. A year has to be a year, or honestly unknown.
    if r["year"] != "unknown":
        y = as_int(r["year"])
        if y is None or not (1700 <= y <= 2027):
            err(rid, f"year is not plausible: {r['year']!r}")

    # 4. The citation must point at the house that sold it.
    dom = DOMAIN_BY_HOUSE.get(r["source"])
    if dom and dom not in r["lot_url"]:
        err(rid, f"lot_url does not point at {dom}: {r['lot_url']!r}")
    if r["lot_url"] in ("", "unknown"):
        err(rid, "no lot_url - the row is not citable")

    # 5. Nothing may be left blank. 'unknown' is a value; empty is an omission.
    for c in COLUMNS:
        if r[c].strip() == "":
            err(rid, f"column '{c}' is empty - write 'unknown' if it is unknown")

    # 6. A reference in an unexpected shape is how model codes got in.
    shape = REFERENCE_SHAPE.get(r["maker"])
    if shape and r["reference"] != "unknown" and not shape.match(r["reference"]):
        warn(rid, f"{r['maker']} reference {r['reference']!r} is not the usual shape - re-read the page")

    # 7. A multiple far outside the observed range is usually a typo, not a story.
    if r["estimate_basis"] == "range" and sold and hi:
        m = sold / hi
        if m > 8:
            warn(rid, f"{m:.2f}x high estimate - verify the figure before quoting it")
        if m < 0.5:
            warn(rid, f"{m:.2f}x high estimate - verify the figure before quoting it")


def check_corpus(rows):
    # 8. The same lot must not appear twice.
    seen = defaultdict(list)
    for r in rows:
        seen[(r["house"], r["sale_code"], r["lot"])].append(f"{r['_file']}:{r['_line']}")
    for k, v in seen.items():
        if len(v) > 1:
            err(" / ".join(v), f"lot {k[2]} of {k[1]} appears {len(v)} times")

    # 9. One reference should not carry two different model names. This is the
    #    check that would have caught lot 87 without anyone looking at a photo.
    by_ref = defaultdict(set)
    for r in rows:
        if r["reference"] not in ("unknown", "") and r["model"] != "unspecified":
            by_ref[(r["maker"], r["reference"])].add(r["model"])
    for (maker, ref), models in sorted(by_ref.items()):
        if len(models) > 1:
            warn(f"{maker} {ref}", "two model names for one reference: " + " | ".join(sorted(models)))

    # 10. A case or movement number should identify one watch. Twice means either
    #     the same watch sold twice - which is a finding - or a transcription fault.
    serial = defaultdict(list)
    for r in rows:
        for s in re.findall(r"(?:Case no|Movement)\s+([0-9]{4,})", r["note"]):
            serial[(r["maker"], s)].append(f"{r['_file']}:{r['_line']} lot {r['lot']}")
    for (maker, s), where in serial.items():
        if len(where) > 1:
            warn(" / ".join(where), f"{maker} serial {s} appears {len(where)} times - same watch, or a typo?")

    # 11. Multiples must never be pooled across houses. Report them apart, always.
    houses = sorted({r["house"] for r in rows})
    if len(houses) > 1:
        print(f"  note: {len(houses)} houses present - never pool multiples across them (R15)")


def main():
    files = sorted(glob.glob(os.path.join(HERE, "data", "results_*.csv")))
    if not files:
        files = sorted(glob.glob(os.path.join(HERE, "results_*.csv")))
    if not files:
        print("No results_*.csv found.")
        return 1
    rows = []
    for p in files:
        got = load(p)
        rows.extend(got)
        print(f"  {os.path.basename(p):28} {len(got):4} rows")
    for r in rows:
        check_row(r)
    check_corpus(rows)

    print()
    for line in errors:
        print(line)
    for line in warnings:
        print(line)
    print()
    print(f"{len(rows)} rows checked.  {len(errors)} errors, {len(warnings)} to look at again.")
    if errors:
        print("NOT FIT TO PUBLISH.")
        return 1
    print("Clean. Warnings are a re-read list, not a pass.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
