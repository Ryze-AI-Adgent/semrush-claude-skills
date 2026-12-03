# Export guide: Semrush Site Audit

Menu names may vary. Use the report and columns below to find the right export. If a menu has moved, use the Platform changed issue form.

## File 1. Issues list with the previous crawl (needed)

1. In Semrush, open **Projects**, pick the project, then **Site Audit**.
2. Open the **Issues** tab (errors, warnings and notices).
3. Export the list of issues (CSV or XLSX), or copy the table: issue name, type, pages affected now and in the previous crawl. If the export has no previous-crawl column, open the **Compare crawls** view (or the Progress tab) and add the earlier count by hand.

| Column | Why |
|---|---|
| Issue | the row |
| Issue type (Error, Warning, Notice) | the piles |
| Pages affected | size |
| Pages affected in the previous crawl | New, Growing, Stable, Shrinking |

## File 2. Pages per issue (needed for the fix order)

1. In the Issues tab, open each **error** and each **warning** you want checked.
2. **Export** its list of affected pages (CSV). One file per issue is fine; or combine them into one table with two columns: issue, page URL.
3. For broken links, include the source page and link destination. You can also use a full crawl export with issue columns.

## File 3. Search Console pages (strongly advised)

1. Search Console > **Performance** > Search results, last 3 months.
2. Tab **Pages**, **Export**, CSV (page, clicks, impressions).

This file is what turns the issue list into a fix order: it shows which affected pages get search clicks. The interface export keeps at most 1,000 rows; a URL outside the export has zero reported clicks.

## After the fix

When the sitemap no longer lists deleted URLs, resubmit it in Search Console > **Sitemaps**. Help: https://support.google.com/webmasters/answer/7451001

## Sanity checks before the check

- Verify that the Search Console property covers the crawl URLs. Match full URLs by scheme, host, path and query string. Use paths only after confirming the site and scheme.
- Query strings are part of the URL (`/collections/daypacks?color=blue` is its own page).
- The sample data in this repository is synthetic and uses column names modelled on the Semrush export. If a real export names a column differently, map it by meaning and say so once.
