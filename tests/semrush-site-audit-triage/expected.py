#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the three files in tests/semrush-site-audit-triage/input/.

Standard library only. Run from any directory:

    python3 -I tests/semrush-site-audit-triage/expected.py

Prints the trend and the clicks on affected pages for every issue, the shared URLs between issues, then checks
the key numbers written in expected.md (OK or MISMATCH). Exit code 1 if any number differs.

Rules are the ones in skills/semrush-site-audit-triage/SKILL.md (rules of thumb). A page that is not in the
Search Console file counts as 0 clicks and 0 impressions.
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
IN = HERE / "input"
results = []


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


read = lambda n: list(csv.DictReader(open(IN / n, newline="", encoding="utf-8")))
issues = read("site-audit-issues.csv")
pages = read("site-audit-pages.csv")
gsc = {r["Page"]: (int(r["Clicks"]), int(r["Impressions"])) for r in read("search-console-pages.csv")}
per_issue = defaultdict(list)
for r in pages:
    per_issue[r["Issue"]].append(r["Page"])


def trend(now, before):
    if before == 0 and now > 0:
        return "New"
    if now >= 1.5 * before and now - before >= 3:
        return "Growing"
    if now < before:
        return "Shrinking"
    return "Stable"


info = {}
print(f"{'Issue':42} {'Type':8} {'Now':>4} {'Prev':>4} {'Trend':9} {'Listed':>6} {'Clicks':>6} {'Impr':>6}")
for r in issues:
    now, prev = int(r["Pages affected"]), int(r["Pages affected (previous crawl)"])
    ps = per_issue.get(r["Issue"], [])
    c = sum(gsc.get(p, (0, 0))[0] for p in ps)
    i = sum(gsc.get(p, (0, 0))[1] for p in ps)
    info[r["Issue"]] = dict(type=r["Issue type"], now=now, prev=prev, trend=trend(now, prev), listed=len(ps), clicks=c, impr=i)
    print(f"{r['Issue'][:42]:42} {r['Issue type']:8} {now:>4} {prev:>4} {trend(now, prev):9} {len(ps):>6} {c:>6} {i:>6}")

e4 = set(per_issue["4xx errors"])
sm = set(per_issue["Incorrect pages found in sitemap.xml"])
print("\n4xx URLs also in the sitemap issue:", sorted(e4 & sm))
print("4xx URLs with Search Console data:", {p: gsc[p] for p in sorted(e4) if p in gsc})
top10 = sorted(gsc, key=lambda p: -gsc[p][0])[:10]
print("Top 10 pages by clicks:", top10)
for name in ("Broken internal links", "Slow page (HTML) load speed"):
    hit = [p for p in per_issue[name] if p in top10]
    print(f"{name}: pages among the top 10 by clicks: {hit}")
dup = per_issue["Duplicate title tags"]
print("Duplicate titles, share of parameter URLs:", sum("?" in p for p in dup), "of", len(dup))
print()

check("issues in the audit", len(issues), 12)
check("errors", sum(1 for x in info.values() if x["type"] == "Error"), 5)
check("New issues", sorted(k for k, x in info.items() if x["trend"] == "New"), ["4xx errors", "Incorrect pages found in sitemap.xml"])
check("Growing issues", sorted(k for k, x in info.items() if x["trend"] == "Growing"), ["Broken internal links"])
check("slow pages 1 -> 3 is Stable (+2 pages, below the 3-page minimum)", info["Slow page (HTML) load speed"]["trend"], "Stable")
check("same 6 URLs under 4xx and sitemap", (len(e4), e4 == sm), (6, True))
check("4xx pages: impressions on /products/rain-cover + /products/trail-35-v1", info["4xx errors"]["impr"], 3000)
check("4xx pages: clicks", info["4xx errors"]["clicks"], 0)
check("broken internal links: pages listed", info["Broken internal links"]["listed"], 38)
check("broken internal links: clicks on those pages", info["Broken internal links"]["clicks"], 5750)
check("slow pages: clicks", info["Slow page (HTML) load speed"]["clicks"], 2545)
check("duplicate titles: all parameter URLs", (len(dup), all("?" in p for p in dup)), (24, True))
check("duplicate titles: clicks", info["Duplicate title tags"]["clicks"], 6)
check("5xx: clicks", info["Pages returned 5XX status code"]["clicks"], 0)
check("redirect chains: clicks", info["Redirect chains and loops"]["clicks"], 0)
sys.exit(0 if all(results) else 1)
