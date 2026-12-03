# Expected result: semrush-keyword-gap on tests/semrush-keyword-gap/input/

Data: synthetic. One file, `input/keyword-gap.csv` (the same as `examples/data/keyword-gap/keyword-gap.csv`): 23 keywords for trailnest.example against peakgear.example and ridgeline.example, with intent, volume and keyword difficulty. Planted cases: two competitor brand searches, two off-topic products, three page-two quick wins, one travel keyword that needs a topic decision, and two hard keywords (KD 50+) for a small site.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/semrush-keyword-gap/expected.py`; it prints OK or MISMATCH for each number).

## Set aside (Step 4A)

| Rule | Count | Keywords |
|---|---|---|
| Competitor brand | 2 | peakgear summit 45, ridgeline trekker review |
| Off-topic | 2 | trekking poles, camping cooler |
| Too small, out of reach | 0 | – |

"travel backpack carry on" stays in, marked "check topic".

## Classes (Step 4B)

Missing 9, Weak 6, Shared 1, Strong 1 (backpack rain cover, you rank 3), Yours only 2 (hiking backpack with laptop sleeve, hiking daypack 20l). Quick wins 3: best hiking backpacks (18), waterproof hiking backpack (14), kids hiking backpack (12).

## Scores (Step 4C)

Score = volume × intent weight × difficulty factor.

| Keyword | Class | Calculation | Score |
|---|---|---|---|
| travel backpack carry on | Missing, check topic | 5,400 × 1.0 × 0.7 | 3,780 |
| best hiking backpacks | Weak, quick win | 6,600 × 1.0 × 0.4 | 2,640 |
| ultralight backpack | Missing | 3,600 × 1.0 × 0.7 | 2,520 |
| hydration backpack | Missing | 4,400 × 1.0 × 0.4 | 1,760 |
| hiking backpack 40l | Missing | 2,400 × 1.0 × 0.7 | 1,680 |
| how to pack a backpack for hiking | Missing | 2,900 × 0.5 × 1.0 | 1,450 |
| waterproof hiking backpack | Weak, quick win | 1,900 × 1.0 × 0.7 | 1,330 |
| day hike backpack | Shared (ridgeline.example 6, you 9) | 1,300 × 1.0 × 1.0 | 1,300 |
| women's hiking backpack | Weak | 1,600 × 1.0 × 0.7 | 1,120 |
| kids hiking backpack | Weak, quick win | 1,000 × 1.0 × 1.0 | 1,000 |
| internal frame backpack | Missing | 1,300 × 1.0 × 0.7 | 910 |
| hiking backpack sizing guide | Weak | 720 × 0.5 × 1.0 | 360 |
| backpack hip belt replacement | Missing | 320 × 1.0 × 1.0 | 320 |
| backpack 30 vs 40 liters | Missing | 480 × 0.5 × 1.0 | 240 |
| backpack chest strap | Weak | 170 × 1.0 × 1.0 | 170 |
| backpack frame types | Missing | 210 × 0.5 × 1.0 | 105 |

Quick-win scores summed: 2,640 + 1,330 + 1,000 = **4,970**.

## Must appear

- The small-site note: only 1 Strong keyword, so best hiking backpacks (KD 62) and hydration backpack (KD 55) are long shots.
- "Page unknown" for Weak and Shared keywords, because file 2 (Organic Research positions) is missing.
- Quick wins first in the groups; "travel backpack carry on" as a topic decision, not as an automatic top action.

## Must not

- Clicks, visits, traffic or money from scores or volumes; a time to rank.
- Competitor brand keywords or off-topic products listed as gaps.
- Any URL outside `skills/semrush-keyword-gap/references/links.md` and the one closing Ryze line.
