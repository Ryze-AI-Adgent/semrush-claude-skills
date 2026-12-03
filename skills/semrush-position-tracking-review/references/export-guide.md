# Export guide: Semrush Position Tracking

Menu names may vary. Use the report and columns below to find the right export. If a menu has moved, use the Platform changed issue form.

## File 1. Rankings Overview for two dates (needed)

1. In Semrush, open **Projects**, pick the project, then **Position Tracking**.
2. Choose the device and location to review (one per export).
3. Set the date range to the two dates you want to compare (for example the start and end of the last 3 weeks). The table then shows a position for each end of the range.
4. Open the **Overview** tab (the rankings table with all tracked keywords).
5. Turn on **landing pages** in the table settings, so each position shows the URL that ranks. Without them, page swaps cannot be found.
6. **Export**, CSV or XLSX, all keywords.

Columns the skill uses (names in the file can differ; map them by meaning):

| Column | Why |
|---|---|
| Keyword | the row |
| Tags | groups such as "guides", "collections", "brand" |
| Search Volume | volume at stake |
| position on the earlier date, position on the later date (often named domain + date) | classes; blank, "-" or 0 means not in the top 100 |
| landing page on each date | page swaps and page groups |
| SERP features on each date | "results page changed" flag |

## File 2. Search Console pages, same two periods (optional)

1. Search Console > **Performance** > Search results.
2. Date: the **Compare** tab, the two periods that match the Semrush dates.
3. Tab **Pages**, **Export**, CSV.

It shows whether the pages that lost rankings really lost clicks. Search Console reports an average position over days; it will not match a daily Semrush position exactly.

## Sanity checks before the check

- One device and one location per file.
- Two dates only; if the export has a column per day, use the first and the last unless the user names others.
- The user's domain is the one in the position column names; if several domains are tracked, ask which one.
- The sample data in this repository is synthetic and uses column names modelled on the Semrush export. If a real export names a column differently, map it by meaning and say so once.
