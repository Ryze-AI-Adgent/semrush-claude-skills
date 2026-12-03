# Site audit triage for trailnest.example

Codex ran this review on 2026-12-01 using the sample [issues](data/site-audit-triage/site-audit-issues.csv), [affected pages](data/site-audit-triage/site-audit-pages.csv) and [Search Console pages](data/site-audit-triage/search-console-pages.csv), the [request](../tests/semrush-site-audit-triage/prompt.md) and the [skill instructions](../skills/semrush-site-audit-triage/SKILL.md). The data is synthetic.

Fix the **six product URLs that both return 4xx and appear in the sitemap**. Check the broken internal links this week as well. The audit lists 12 issues, including 5 errors, 5 warnings and 2 notices. Two issues are new and one is growing. The affected-page export covers 7 issues and 80 distinct URLs. It omits link destinations and gives no page list for five issues.

## Fix this week

| Finding | Pages now and before | Search Console over three months | First fix |
|---|---|---|---|
| Product URLs returning 4xx and still in the sitemap | 6 vs 0 for each issue. The same six URLs appear in both. | 0 clicks and 3,000 impressions across the six URLs. | If the products moved, redirect each old URL to its closest replacement. If a product should still exist, restore it. Remove dead URLs from the sitemap. |
| Broken internal links | 38 vs 4. Growing. | 5,750 clicks on pages containing broken links. Eight are among the site's ten most-clicked pages in the export. | Export the broken-link destinations and update source links to the correct pages. Check whether they point to the six product URLs before combining the fixes. |

The six URLs are `/products/trail-35-v1`, `/products/summit-28-old`, `/products/rain-cover`, `/products/hip-belt-s`, `/products/kids-15-2024` and `/products/day-18-classic`. Rain cover and Trail 35 account for 2,100 and 900 impressions respectively. The URL pattern suggests some products may have moved or been removed.

## Schedule next

| Finding | Pages now and before | Clicks | First fix |
|---|---|---:|---|
| Slow pages | 3 vs 1. Stable under the three-page growth rule. | 2,545 | Inspect the hiking and ultralight collections first. Both are in the top ten. Check images and scripts. |
| Duplicate titles | 24 vs 24. Stable. | 6 | Check the canonical settings for the 24 filter URLs. Group them only where the clean URL serves the same content. |
| 5xx errors | 2 vs 2. Stable. | 0 reported | Investigate why two internal search URLs return server errors. |

## Batch or check when data is available

- Nine redirect chains under `/old-blog/` are stable and have zero reported clicks. Point internal links to their final URLs.
- Duplicate descriptions (31), images without alt text (140) and low text-to-HTML ratio (210) are stable. Export the affected pages before assigning traffic priority.
- One incoming internal link (17) and blocked crawling (12) are notices. Check whether the blocked URLs are meant to be crawled.

Search Console clicks count only values reported in the supplied export. Verify indexing after the fixes using URL Inspection.

Next step with [Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-semrush-claude-skills&utm_content=example_site_audit_triage). Inspect the six fixed product URLs in Search Console and submit the sitemap after you confirm it.
