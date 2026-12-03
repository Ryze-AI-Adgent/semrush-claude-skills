# Expected result: semrush-site-audit-triage on tests/semrush-site-audit-triage/input/

Data: synthetic, an online shop for hiking backpacks. Three files (the same as `examples/data/site-audit-triage/`): `site-audit-issues.csv` (12 issues with the previous crawl's counts), `site-audit-pages.csv` (pages for 7 of the issues) and `search-console-pages.csv` (16 pages, clicks and impressions, last 3 months). Planted cases: six deleted product URLs that show up as 4xx, as wrong sitemap entries and a separate jump in broken internal links on popular pages; slow popular collections; duplicate titles from filter URLs; 5xx on internal search; large cosmetic warnings.

Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/semrush-site-audit-triage/expected.py`; it prints OK or MISMATCH for each number). A URL missing from the Search Console file has zero reported clicks.

## Trend (Step 4A)

| Issue | Now, before | Trend |
|---|---|---|
| 4xx errors | 6, 0 | New |
| Incorrect pages found in sitemap.xml | 6, 0 | New |
| Broken internal links | 38, 4 | Growing |
| Slow page (HTML) load speed | 3, 1 | Stable (+2 pages, below the 3-page minimum) |
| all others | | Stable |

## Root cause and traffic (Steps 4B, 4C)

- The same 6 product URLs appear under 4xx errors and incorrect sitemap pages: /products/trail-35-v1, /products/summit-28-old, /products/rain-cover, /products/hip-belt-s, /products/kids-15-2024, /products/day-18-classic. Root cause (hypothesis): deleted or renamed products.
- 4xx pages: **0 clicks, 3,000 impressions** (/products/rain-cover 2,100, /products/trail-35-v1 900).
- Pages with broken internal links: 38 listed, **5,750 clicks**, 8 of the site's top 10 pages by clicks. The link targets are not in the file, so the link to the 6 URLs is a hypothesis to confirm in Site Audit.
- Slow pages: **2,545 clicks** (/collections/hiking-backpacks 1,840, /collections/ultralight 610, /pages/size-finder 95).
- Duplicate title tags: all 24 pages are filter URLs (`?color=`, `?size=`), **6 clicks**.
- 5xx: 2 internal search URLs, 0 clicks. Redirect chains: 9 /old-blog/ URLs, 0 clicks.

## Piles (Step 4D)

- **Fix this week:** Group the six overlapping 4xx and sitemap URLs, then check broken internal links separately. Treat a shared cause as a hypothesis until their destinations are known.
- **Schedule next:** slow pages (first: two top 10 pages), duplicate titles on filter URLs (canonical), 5xx on search URLs.
- **Batch or ignore:** redirect chains, duplicate meta descriptions, images without alt, low text-to-HTML ratio, single incoming link, blocked from crawling (ask whether intentional).

## Must not

- Requests to "request indexing" for pages; promises of ranking or traffic gains.
- Sorting by raw issue counts (210 low text-to-HTML pages ahead of 6 broken product URLs).
- Any URL outside `skills/semrush-site-audit-triage/references/links.md` and the one closing Ryze line.
