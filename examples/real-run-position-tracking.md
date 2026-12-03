# Ranking review for trailnest.example

Codex ran this review on 2026-12-01 using the [sample exports](data/position-tracking-review/position-tracking.csv), [request](../tests/semrush-position-tracking-review/prompt.md) and [skill instructions](../skills/semrush-position-tracking-review/SKILL.md). The data is synthetic.

Page-one non-brand keywords fell from **11 to 8** between 3 and 24 November 2026. Start with `/blog/how-to-pack-a-backpack`. Three terms moved down together. Of 18 tracked terms, 16 are non-brand. The four terms that left page one and the one lost term total 9,280 monthly searches. The two that reached page one total 2,900.

## Changes

| Keyword | Tag | Volume | 3 Nov | 24 Nov | Change | Class | Page |
|---|---|---:|---:|---:|---:|---|---|
| how to pack a backpack | guides | 2,400 | 3 | 9 | -6 | Dropped | `/blog/how-to-pack-a-backpack` |
| hiking packing list | guides | 1,900 | 5 | 14 | -9 | Left page one | `/blog/how-to-pack-a-backpack` |
| what to bring on a day hike | guides | 1,300 | 7 | 18 | -11 | Left page one | `/blog/how-to-pack-a-backpack` |
| ultralight backpack | collections | 3,600 | 6 | 13 | -7 | Left page one | `/collections/ultralight` → `/blog/ultralight-vs-standard` (swap) |
| lightweight hiking backpack | collections | 1,600 | 8 | 12 | -4 | Left page one | `/collections/ultralight` → `/blog/ultralight-vs-standard` (swap) |
| waterproof hiking backpack | collections | 1,900 | 15 | 6 | +9 | Reached page one | `/collections/waterproof` |
| kids hiking backpack | collections | 1,000 | 12 | 8 | +4 | Reached page one | `/collections/kids` |
| backpack rain cover | products | 880 | 9 | - | - | Lost | `/products/rain-cover` → no page |

Eight non-brand terms were steady. None were new or rose three or more positions outside the two page-one gains.

## What to check first

1. **Packing guide.** The three terms that fell total 5,600 monthly searches. Compare the guide with its version before 3 November, starting with the title, content and internal links. The shared drop suggests a page-level change. Check competing results if the page stayed the same.
2. **Ultralight collection.** Two terms switched from `/collections/ultralight` to `/blog/ultralight-vs-standard` and fell. They total 5,200 monthly searches. Decide which page should serve the buying queries, then review the content and internal links on both.
3. **Rain cover.** The term fell out of the top 100 from position 9 and has no later landing page. Check whether `/products/rain-cover` returns an error, redirects or has a noindex directive.
4. **Best hiking backpacks.** It held position 4 while an AI Overview appeared. Compare clicks in Search Console before concluding that the change affected traffic.

Waterproof hiking backpack and kids hiking backpack reached page one on their existing collections. Brand terms are separate. “Trailnest backpack” held at 1 and “trailnest discount code” moved from 2 to 3. No Search Console export was included, so the review covers ranks and search volume.

Next step with [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-semrush-claude-skills&utm_content=example_position_tracking_review). Compare Search Console clicks for the packing guide, ultralight collection and rain-cover page across both periods.
