# Keyword gap for trailnest.example

Codex ran this review on 2026-12-01 using the [sample exports](data/keyword-gap/keyword-gap.csv), [request](../tests/semrush-keyword-gap/prompt.md) and [skill instructions](../skills/semrush-keyword-gap/SKILL.md). The data is synthetic.

Start by finding the pages that rank for **best hiking backpacks**, **waterproof hiking backpack** and **kids hiking backpack**. Of 23 terms, 4 were set aside. The remaining terms include 9 missing, 6 weak and 1 shared keyword, plus 1 strong and 2 where only your site ranks in the top 20. The three quick wins already rank on page two.

I used the 100-search monthly floor and treated the export as one market. The country is unknown. Peakgear and Ridgeline are the competitor brand terms.

## Set aside

- Competitor brands (2). “peakgear summit 45” and “ridgeline trekker review.”
- Off-topic terms (2). “trekking poles” and “camping cooler.” Keep “travel backpack carry on” for a product-fit check.
- No terms fell below the volume floor or had every compared site outside the top 20.

## Top 15 terms by score

Score = monthly volume × intent weight × difficulty factor. For example, “waterproof hiking backpack” scores 1,900 × 1.0 × 0.7 = 1,330.

| Keyword | Class | Your rank | Best competitor | Volume | Difficulty | Intent | Score | Page |
|---|---|---:|---|---:|---:|---|---:|---|
| travel backpack carry on | Missing · check topic | - | ridgeline.example (4) | 5,400 | 49 | commercial | 3,780 | Check for a suitable page |
| best hiking backpacks | Weak · quick win | 18 | peakgear.example (3) | 6,600 | 62 | commercial | 2,640 | Page unknown |
| ultralight backpack | Missing | - | peakgear.example (6) | 3,600 | 44 | commercial | 2,520 | Check for a suitable page |
| hydration backpack | Missing | - | peakgear.example (7) | 4,400 | 55 | commercial | 1,760 | Check for a suitable page |
| hiking backpack 40l | Missing | - | peakgear.example (4) | 2,400 | 38 | commercial | 1,680 | Check for a suitable page |
| how to pack a backpack for hiking | Missing | - | peakgear.example (2) | 2,900 | 24 | informational | 1,450 | New or existing guide |
| waterproof hiking backpack | Weak · quick win | 14 | peakgear.example (8) | 1,900 | 31 | commercial, transactional | 1,330 | Page unknown |
| day hike backpack | Shared | 9 | ridgeline.example (6) | 1,300 | 27 | commercial | 1,300 | Page unknown |
| women's hiking backpack | Weak | 27 | peakgear.example (4) | 1,600 | 35 | commercial | 1,120 | Page unknown |
| kids hiking backpack | Weak · quick win | 12 | peakgear.example (6) | 1,000 | 22 | commercial | 1,000 | Page unknown |
| internal frame backpack | Missing | - | peakgear.example (9) | 1,300 | 33 | commercial | 910 | Check for a suitable page |
| hiking backpack sizing guide | Weak | 23 | peakgear.example (5) | 720 | 15 | informational | 360 | Page unknown |
| backpack hip belt replacement | Missing | - | peakgear.example (14) | 320 | 12 | transactional | 320 | Check for a suitable page |
| backpack 30 vs 40 liters | Missing | - | peakgear.example (8) | 480 | 11 | informational | 240 | New or existing guide |
| backpack chest strap | Weak | 31 | ridgeline.example (12) | 170 | 10 | transactional | 170 | Page unknown |

## What to build or improve

1. **Quick wins, total score 4,970.** Find the ranking pages in Organic Research. Compare “waterproof hiking backpack” and “kids hiking backpack” with competitor collections first. “Best hiking backpacks” has a high score and higher difficulty. With only one strong keyword in this file, treat it and “hydration backpack” (difficulty 55) as longer-term work.
2. **Check the travel topic, 3,780.** Proceed only if you sell carry-on hiking packs that fit the query.
3. **Product and category pages.** Check existing pages for ultralight (2,520), hydration (1,760), 40-liter (1,680) and internal-frame packs (910). Create a page where there is a distinct product range. “Women's hiking backpack” (1,120) already ranks, so find that page first.
4. **Guides grouped by wording.** Cover packing (1,450) and frame types (105). Check whether the sizing guide and the 30-vs-40-liter question belong on one page (360 + 240 = 600).
5. **Accessories, total score 490.** Check whether you need a hip belt replacement page (320) and improve the chest strap page if it fits the query (170). For the shared term “day hike backpack,” Ridgeline is three positions ahead. Review its page before making changes.

Organic Research positions would identify the ranking pages. Current search results would show whether the guide terms share results.

Next step with [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-semrush-claude-skills&utm_content=example_keyword_gap). Pull the Search Console pages for the three quick wins.
