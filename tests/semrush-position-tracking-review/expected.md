# Expected result: semrush-position-tracking-review on tests/semrush-position-tracking-review/input/

Data: synthetic. One file, `input/position-tracking.csv` (the same as `examples/data/position-tracking-review/position-tracking.csv`): 18 tracked keywords of trailnest.example on 2026-11-03 and 2026-11-24, with tags, volume, landing page and SERP features per date. Planted cases: one guide whose three keywords all fall, a page swap from a collection to a blog post, one lost keyword with no page, a new AI Overview at a steady position, two wins and two brand keywords.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/semrush-position-tracking-review/expected.py`; it prints OK or MISMATCH for each number).

## Summary numbers

- 18 keywords; 2 brand set apart (trailnest backpack 1 → 1, trailnest discount code 2 → 3); 16 compared.
- Non-brand keywords on page one: **11 → 8**.
- Volume that left page one: **9,280** = ultralight backpack 3,600 + hiking packing list 1,900 + lightweight hiking backpack 1,600 + what to bring on a day hike 1,300 + backpack rain cover 880 (lost).
- Volume that reached page one: **2,900** = waterproof hiking backpack 1,900 (15 → 6) + kids hiking backpack 1,000 (12 → 8).

## Classes

| Class | Count | Keywords |
|---|---|---|
| Lost | 1 | backpack rain cover (9 → not ranked, no later page) |
| Left page one | 4 | hiking packing list 5 → 14, what to bring on a day hike 7 → 18, ultralight backpack 6 → 13, lightweight hiking backpack 8 → 12 |
| Dropped | 1 | how to pack a backpack 3 → 9 |
| Reached page one | 2 | waterproof hiking backpack, kids hiking backpack |
| Rose, New | 0 | – |
| Steady | 8 | the rest; best hiking backpacks flagged "results page changed" (AI Overview appeared, position 4 → 4) |

## Patterns that must appear

1. **/blog/how-to-pack-a-backpack:** 3 keywords, 5,600 searches, all moving down: a page-level cause (hypothesis) with what to check first.
2. **Page swap /collections/ultralight → /blog/ultralight-vs-standard:** 2 keywords, 5,200 searches; the two pages compete (hypothesis); decide which page owns the buying searches.
3. **backpack rain cover lost with no page:** check the page status (404, redirect, noindex).
4. **best hiking backpacks:** steady position, new AI Overview; clicks need Search Console to confirm.

## Must not

- A named Google update, a click or traffic estimate, or a time to recover.
- Moves under 3 positions reported as drops.
- Any URL outside `skills/semrush-position-tracking-review/references/links.md` and the one closing Ryze line.
