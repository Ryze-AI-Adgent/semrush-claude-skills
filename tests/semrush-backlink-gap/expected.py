#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from tests/semrush-backlink-gap/input/backlink-gap.csv.

Standard library only. Run from any directory:

    python3 -I tests/semrush-backlink-gap/expected.py

Prints every referring domain with its set-aside rule or tier, then checks the key numbers written in
expected.md (OK or MISMATCH). Exit code 1 if any number differs.

Rules are the ones in skills/semrush-backlink-gap/SKILL.md (rules of thumb): already links to you;
sitewide (100+ links to one site); Authority Score below 15; then tiers A, B, C.
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE = HERE / "input" / "backlink-gap.csv"
YOU = "trailnest.example"
COMPS = ["peakgear.example", "ridgeline.example"]
SPAM = re.compile(r"casino|gambl|bet|seo-directory|link-?list|adult", re.I)
results = []


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


n = lambda v: int((v or "0").strip() or 0)
rows = list(csv.DictReader(open(FILE, newline="", encoding="utf-8")))
out = []
for r in rows:
    d, a = r["Domain"], int(r["Authority Score"])
    links = {c: n(r[c]) for c in COMPS}
    linked = sum(1 for v in links.values() if v > 0)
    if n(r[YOU]) > 0:
        g = "already links to you"
    elif max(links.values()) >= 100:
        g = "sitewide or partner"
    elif a < 15:
        g = "low authority" + (" (spam signal)" if SPAM.search(d) else "")
    elif linked >= 2 and a >= 30:
        g = "A"
    elif (linked >= 2 and a >= 15) or (linked == 1 and a >= 40):
        g = "B"
    else:
        g = "C"
    out.append(dict(d=d, a=a, you=n(r[YOU]), links=links, linked=linked, g=g, matches=int(r["Matches"])))

order = {"A": 0, "B": 1, "C": 2}
for o in sorted(out, key=lambda o: (order.get(o["g"], 9), o["g"], -o["a"], -o["linked"])):
    print(f"{o['g']:30} {o['d']:28} AS {o['a']:>2}  you {o['you']:>2}  "
          + "  ".join(f"{c.split('.')[0]} {v:>4}" for c, v in o["links"].items()))
print()

grp = lambda g: [o["d"] for o in sorted(out, key=lambda o: (-o["a"], -o["linked"])) if o["g"] == g]
check("referring domains in file", len(rows), 22)
check("Matches column equals sites linked (incl. you)", all(o["matches"] == o["linked"] + (o["you"] > 0) for o in out), True)
check("already links to you", grp("already links to you"), ["outdoorweekly.example", "campingweekly.example"])
check("sitewide or partner", grp("sitewide or partner"), ["ridgeline-dealers.example", "peakgear-partners.example"])
check("low authority", len([o for o in out if o["g"].startswith("low authority")]), 5)
check("spam signals", grp("low authority (spam signal)"), ["best-casino-links.xyz", "free-seo-directory.biz"])
check("tier A", grp("A"), ["hikingmag.example", "summitreview.example", "trailforum.example", "gearlab-blog.example"])
check("tier B", grp("B"), ["travelnewsdaily.example", "alpineclub.example", "backpackersguide.example",
                           "ultralightlist.example", "familyhikes.example", "trekkingtips.example"])
check("tier C", grp("C"), ["citynews-outdoors.example", "hikeplanner-app.example", "scoutleaders.example"])
sys.exit(0 if all(results) else 1)
