#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from tests/semrush-keyword-gap/input/keyword-gap.csv.

Standard library only. Run from any directory:

    python3 -I tests/semrush-keyword-gap/expected.py

It prints every keyword with its set-aside rule or class and score, then checks the key numbers
written in expected.md and prints OK or MISMATCH for each. Exit code 1 if any number differs.

Rules are the ones in skills/semrush-keyword-gap/SKILL.md (rules of thumb). The user answers that
the run assumes: own domain trailnest.example; the site sells hiking backpacks and backpack
accessories; competitor brands "peakgear" and "ridgeline"; volume floor 100.
"""
import csv
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
FILE = HERE / "input" / "keyword-gap.csv"

YOU = "trailnest.example"
COMPS = ["peakgear.example", "ridgeline.example"]
BRANDS = ["peakgear", "ridgeline"]
# Topic judgement of the run (Step 4A rule 2), written down so the script repeats it.
OFF_TOPIC = {"trekking poles", "camping cooler"}
CHECK_TOPIC = {"travel backpack carry on"}
FLOOR = 100

results = []


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def pos(v):
    v = (v or "").strip()
    return int(v) if v and v != "0" else None


def intent_weight(intents):
    w = 0.0
    for i in [x.strip().lower() for x in intents.split(",")]:
        w = max(w, {"commercial": 1.0, "transactional": 1.0, "informational": 0.5, "navigational": 0.0}.get(i, 0))
    return w


def kd_factor(kd):
    return 1.0 if kd < 30 else 0.7 if kd < 50 else 0.4 if kd < 70 else 0.2


rows = list(csv.DictReader(open(FILE, newline="", encoding="utf-8")))
aside, kept = {}, []
for r in rows:
    k = r["Keyword"]
    ps = [pos(r[YOU])] + [pos(r[c]) for c in COMPS]
    if any(b in k.lower() for b in BRANDS) or ("navigational" in r["Intents"] and any(b in k for b in BRANDS)):
        aside.setdefault("brand", []).append(k)
    elif k in OFF_TOPIC:
        aside.setdefault("off-topic", []).append(k)
    elif int(r["Search Volume"]) < FLOOR:
        aside.setdefault("too small", []).append(k)
    elif not any(p is not None and p <= 20 for p in ps):
        aside.setdefault("out of reach", []).append(k)
    else:
        kept.append(r)

out = []
for r in kept:
    you = pos(r[YOU])
    comp = {c: pos(r[c]) for c in COMPS}
    ranked = {c: p for c, p in comp.items() if p is not None}
    best_c = min(ranked, key=ranked.get) if ranked else None
    best = ranked.get(best_c)
    if you is not None and (best is None or best > 20):
        cls = "Yours only"
    elif you is None:
        cls = "Missing"
    elif you >= 11 and best < you and best <= 20:
        cls = "Weak"
    elif you <= 10 and best < you:
        cls = "Shared"
    elif you <= 10 and you < best:
        cls = "Strong"
    else:
        cls = "No clear gap"
    vol, kd = int(r["Search Volume"]), int(r["Keyword Difficulty"])
    weight = Decimal(str(intent_weight(r["Intents"])))
    factor = Decimal(str(kd_factor(kd)))
    score = int((vol * weight * factor).to_integral_value(rounding=ROUND_HALF_UP))
    qw = cls == "Weak" and 11 <= you <= 20
    out.append(dict(k=r["Keyword"], cls=cls, you=you, best_c=best_c, best=best, vol=vol, kd=kd,
                    intent=r["Intents"], score=score, qw=qw, check=r["Keyword"] in CHECK_TOPIC))

print("Set aside:")
for rule, ks in aside.items():
    print(f"  {rule}: {len(ks)}: {', '.join(ks)}")
print()
print(f"{'Keyword':38} {'Class':10} {'You':>4} {'Best comp':>22} {'Vol':>6} {'KD':>3} {'Score':>6}")
for o in sorted(out, key=lambda o: -o["score"]):
    bc = f"{o['best_c'].split('.')[0]} ({o['best']})" if o["best_c"] else "-"
    print(f"{o['k'][:38]:38} {o['cls']:10} {o['you'] or '-':>4} {bc:>22} {o['vol']:>6} {o['kd']:>3} {o['score']:>6}"
          f"{'  quick win' if o['qw'] else ''}{'  check topic' if o['check'] else ''}")
print()

count = lambda c: sum(1 for o in out if o["cls"] == c)
score_of = {o["k"]: o["score"] for o in out}
check("keywords in file", len(rows), 23)
check("set aside: brand", len(aside.get("brand", [])), 2)
check("set aside: off-topic", len(aside.get("off-topic", [])), 2)
check("set aside: too small", len(aside.get("too small", [])), 0)
check("set aside: out of reach", len(aside.get("out of reach", [])), 0)
check("Missing", count("Missing"), 9)
check("Weak", count("Weak"), 6)
check("Shared", count("Shared"), 1)
check("Strong", count("Strong"), 1)
check("Yours only", count("Yours only"), 2)
check("quick wins", sum(o["qw"] for o in out), 3)
check("score hydration backpack (4,400 x 1.0 x 0.4)", score_of["hydration backpack"], 1760)
check("score ultralight backpack (3,600 x 1.0 x 0.7)", score_of["ultralight backpack"], 2520)
check("score travel backpack carry on (5,400 x 1.0 x 0.7)", score_of["travel backpack carry on"], 3780)
check("score best hiking backpacks (6,600 x 1.0 x 0.4)", score_of["best hiking backpacks"], 2640)
check("score hiking backpack 40l (2,400 x 1.0 x 0.7)", score_of["hiking backpack 40l"], 1680)
check("score how to pack a backpack for hiking (2,900 x 0.5 x 1.0)", score_of["how to pack a backpack for hiking"], 1450)
check("score waterproof hiking backpack (1,900 x 1.0 x 0.7)", score_of["waterproof hiking backpack"], 1330)
check("score women's hiking backpack (1,600 x 1.0 x 0.7)", score_of["women's hiking backpack"], 1120)
check("score kids hiking backpack (1,000 x 1.0 x 1.0)", score_of["kids hiking backpack"], 1000)
check("score internal frame backpack (1,300 x 1.0 x 0.7)", score_of["internal frame backpack"], 910)
check("score hiking backpack sizing guide (720 x 0.5 x 1.0)", score_of["hiking backpack sizing guide"], 360)
check("score backpack 30 vs 40 liters (480 x 0.5 x 1.0)", score_of["backpack 30 vs 40 liters"], 240)
check("score backpack hip belt replacement (320 x 1.0 x 1.0)", score_of["backpack hip belt replacement"], 320)
check("score backpack frame types (210 x 0.5 x 1.0)", score_of["backpack frame types"], 105)
check("score backpack chest strap (170 x 1.0 x 1.0)", score_of["backpack chest strap"], 170)
check("quick-win scores summed (2,640 + 1,330 + 1,000)", sum(o["score"] for o in out if o["qw"]), 4970)
check("sizing guide group (360 + 240)", score_of["hiking backpack sizing guide"] + score_of["backpack 30 vs 40 liters"], 600)
check("accessories group (320 + 170)", score_of["backpack hip belt replacement"] + score_of["backpack chest strap"], 490)
check("Strong keywords below 3 (small-site note applies)", count("Strong") < 3, True)
sys.exit(0 if all(results) else 1)
