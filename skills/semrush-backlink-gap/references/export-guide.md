# Export guide: Semrush Backlink Gap

Menu names may vary. Use the report and columns below to find the right export. If a menu has moved, use the Platform changed issue form.

## File 1. Backlink Gap (needed)

1. In Semrush, open **Link Building > Backlink Gap** (in some accounts under SEO > Link Building).
2. Enter your domain first, then 1 to 4 competitors. Compare root domains unless you want one subfolder.
3. Click **Find prospects**.
4. Choose the **All** tab so the file shows who already links to you as well. "Best" alone hides domains that link to only one competitor.
5. **Export**, CSV or XLSX, all rows.

Columns the skill uses (names in the file can differ; map them by meaning):

| Column | Why |
|---|---|
| Domain (referring domain) | the row |
| Authority Score | low-authority filter and tiers (Semrush's own 0 to 100 metric) |
| Matches | how many of the compared sites it links to (cross-check only) |
| one column per compared site with the number of backlinks from that domain | already links to you, sitewide rule, competitors linked |

## File 2. Which page links (optional, top prospects only)

1. **Backlink Analytics**, enter the competitor's domain.
2. Tab **Backlinks**, filter by the prospect's referring domain.
3. Export or copy the source URL and anchor text. Do this for the top 5 prospects only.

## Sanity checks before the check

- Your own domain is one of the columns; otherwise "already links to you" cannot be built.
- Link counts are numbers (0 or blank means none). If the file only has ticks, the sitewide rule is skipped.
- The sample data in this repository is synthetic and uses column names modelled on the Semrush export. If a real export names a column differently, map it by meaning and say so once.
