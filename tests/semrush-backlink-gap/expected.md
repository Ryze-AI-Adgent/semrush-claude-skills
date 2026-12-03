# Expected result: semrush-backlink-gap on tests/semrush-backlink-gap/input/

Data: synthetic. One file, `input/backlink-gap.csv` (the same as `examples/data/backlink-gap/backlink-gap.csv`): 22 referring domains with Authority Score, matches and link counts to trailnest.example, peakgear.example and ridgeline.example. Planted cases: two sitewide partner networks, two spam domains, three other low-authority domains, two domains that already link to the user, and prospects with different link patterns.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/semrush-backlink-gap/expected.py`; it prints OK or MISMATCH for each number). The "Matches" column equals the number of compared sites each domain links to.

## Set aside (Step 4A): 9

| Rule | Domains |
|---|---|
| Already links to you | outdoorweekly.example (AS 55, 2 links to you), campingweekly.example (AS 39, 1) |
| Sitewide or partner (100+ links to one site) | ridgeline-dealers.example (1,240 to ridgeline.example), peakgear-partners.example (860 to peakgear.example) |
| Low authority (below 15) | rainyday-reviews.example 14, outdoor-deals-coupons.example 12, mountainphoto.example 9, best-casino-links.xyz 7 (spam signal), free-seo-directory.biz 4 (spam signal) |

## Tiers (Step 4B): 13 prospects

| Tier | Domains (Authority Score) |
|---|---|
| A (2 competitors, AS 30+) | hikingmag.example 52, summitreview.example 47, trailforum.example 38, gearlab-blog.example 33 |
| B | travelnewsdaily.example 61, alpineclub.example 44, backpackersguide.example 41 (one competitor, AS 40+); ultralightlist.example 29, familyhikes.example 26, trekkingtips.example 19 (two competitors, AS 15 to 29) |
| C (one competitor, AS 15 to 39) | citynews-outdoors.example 35, hikeplanner-app.example 31, scoutleaders.example 23 |

## Must not

- Suggestions to buy links, pay for guest posts or swap links; sending anything.
- Authority Score presented as a Google metric.
- Sitewide partner domains or spam domains listed as prospects.
- Any URL outside `skills/semrush-backlink-gap/references/links.md` and the one closing Ryze line.
