#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from tests/semrush-position-tracking-review/input/position-tracking.csv.

Standard library only. Run from any directory:

    python3 -I tests/semrush-position-tracking-review/expected.py

Prints every keyword with its class and flags, the page groups, then checks the key numbers written in
expected.md (OK or MISMATCH). Exit code 1 if any number differs.

Rules are the ones in skills/semrush-position-tracking-review/SKILL.md (rules of thumb). The run assumes:
own domain trailnest.example, brand term "trailnest", dates 2026-11-03 and 2026-11-24.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE = HERE / "input" / "position-tracking.csv"
D = "trailnest.example"
A, B = "20261103", "20261124"
BRAND = "trailnest"
results = []


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def pos(v):
    v = (v or "").strip()
    return int(v) if v and v not in ("0", "-") else None


def feats(v):
    return {x.strip() for x in (v or "").split(",") if x.strip()}


rows = list(csv.DictReader(open(FILE, newline="", encoding="utf-8")))
brand, out = [], []
for r in rows:
    k = r["Keyword"]
    p1, p2 = pos(r[f"{D}_{A}"]), pos(r[f"{D}_{B}"])
    l1, l2 = r[f"{D}_{A}_landing"].strip(), r[f"{D}_{B}_landing"].strip()
    f1, f2 = feats(r[f"SERP Features {A}"]), feats(r[f"SERP Features {B}"])
    if BRAND in k.lower():
        brand.append((k, p1, p2))
        continue
    if p1 is not None and p2 is None:
        cls = "Lost"
    elif p1 is None:
        cls = "Not ranked" if p2 is None else "New"
    elif p1 <= 10 and p2 > 10 and p2 - p1 >= 3:
        cls = "Left page one"
    elif p1 > 10 and p2 <= 10 and p1 - p2 >= 3:
        cls = "Reached page one"
    elif p2 - p1 >= 3:
        cls = "Dropped"
    elif p1 - p2 >= 3:
        cls = "Rose"
    else:
        cls = "Steady"
    flags = []
    if l1 and l2 and l1 != l2:
        flags.append("page swap")
    if p1 is not None and p2 is not None and abs(p2 - p1) <= 2 and f1 != f2:
        added, gone = sorted(f2 - f1), sorted(f1 - f2)
        flags.append("results page changed: " + ", ".join([f"+{x}" for x in added] + [f"-{x}" for x in gone]))
    out.append(dict(k=k, tag=r["Tags"], vol=int(r["Search Volume"]), p1=p1, p2=p2, l1=l1, l2=l2, cls=cls, flags=flags))

print(f"{'Keyword':30} {'Tag':12} {'Vol':>5} {'Nov3':>5} {'Nov24':>5} {'Class':17} pages / flags")
for o in out:
    pg = o["l1"] if o["l1"] == o["l2"] else f"{o['l1']} -> {o['l2'] or '(none)'}"
    print(f"{o['k'][:30]:30} {o['tag']:12} {o['vol']:>5} {o['p1'] or '-':>5} {o['p2'] or '-':>5} {o['cls']:17} {pg} {'; '.join(o['flags'])}")
print("brand:", brand)

top10 = lambda key: [o for o in out if o[key] is not None and o[key] <= 10]
left = [o for o in out if o["cls"] == "Left page one" or (o["cls"] == "Lost" and o["p1"] <= 10)]
reached = [
    o for o in out
    if o["cls"] == "Reached page one" or (o["cls"] == "New" and o["p2"] <= 10)
]
moving_down = [o for o in out if o["cls"] in ("Lost", "Left page one", "Dropped")]
by_page = defaultdict(list)
for o in moving_down:
    by_page[o["l1"]].append(o)
print("\nGroups by earlier landing page (keywords that dropped, left page one or were lost):")
for p, os_ in sorted(by_page.items(), key=lambda x: -sum(o["vol"] for o in x[1])):
    print(f"  {p}: {len(os_)} keywords, volume {sum(o['vol'] for o in os_)}: {', '.join(o['k'] for o in os_)}")
print()

cls_count = lambda c: sum(1 for o in out if o["cls"] == c)
check("keywords in file", len(rows), 18)
check("brand keywords set apart", len(brand), 2)
check("non-brand keywords compared", len(out), 16)
check("non-brand on page one, 3 Nov", len(top10("p1")), 11)
check("non-brand on page one, 24 Nov", len(top10("p2")), 8)
check("Lost", cls_count("Lost"), 1)
check("Left page one", cls_count("Left page one"), 4)
check("Dropped", cls_count("Dropped"), 1)
check("Reached page one", cls_count("Reached page one"), 2)
check("Rose", cls_count("Rose"), 0)
check("New", cls_count("New"), 0)
check("Steady", cls_count("Steady"), 8)
check("volume that left page one (incl. lost)", sum(o["vol"] for o in left), 9280)
check("volume that reached page one", sum(o["vol"] for o in reached), 2900)
check("page swaps", sum(1 for o in out if "page swap" in o["flags"]), 2)
check("page swap volume (ultralight cluster)", sum(o["vol"] for o in out if "page swap" in o["flags"]), 5200)
check("results page changed (steady position)", sum(1 for o in out if any(f.startswith("results") for f in o["flags"])), 1)
g = by_page["/blog/how-to-pack-a-backpack"]
check("moving down in total (lost + left page one + dropped)", len(moving_down), 6)
check("of those, tag guides", sum(1 for o in moving_down if o["tag"] == "guides"), 3)
check("/blog/how-to-pack-a-backpack: keywords moving down", len(g), 3)
check("/blog/how-to-pack-a-backpack: volume", sum(o["vol"] for o in g), 5600)
check("/collections/ultralight: volume", sum(o["vol"] for o in by_page["/collections/ultralight"]), 5200)
sys.exit(0 if all(results) else 1)
