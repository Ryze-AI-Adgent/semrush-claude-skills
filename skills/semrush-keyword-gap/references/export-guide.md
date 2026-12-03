# Export guide: Semrush Keyword Gap

Menu names may vary. Use the report and columns below to find the right export. If a menu has moved, use the Platform changed issue form.

## File 1. Keyword Gap (needed)

1. In Semrush, open **Competitive Research > Keyword Gap** (in some accounts it sits under SEO > Competitive Research).
2. Enter your domain first, then 1 to 4 competitors. Keep the type **Organic keywords** and pick **one country** (database) and one device.
3. Click **Compare**.
4. Below the overlap chart, choose the **All keywords** tab, so every class (missing, weak, shared, strong, yours only) can be built. If the user only wants gaps, the "Missing" and "Weak" tabs are enough, but say which classes are then missing.
5. **Export** (top right of the table), CSV or XLSX, all rows.

Columns the skill uses (names in the file can differ slightly; map them by meaning):

| Column | Why |
|---|---|
| Keyword | the row |
| Intents (or Intent) | intent weight in the score |
| one position column per domain (named after the domain) | the classes; blank or 0 means not in the top 100 |
| Search Volume | volume floor and score |
| Keyword Difficulty (KD %) | difficulty factor in the score |
| CPC, Competition, Results | not used for the score; may be shown |

## File 2. Organic Research positions (optional)

1. **Organic Research**, enter your own domain, the same country.
2. Tab **Positions**. Export, CSV or XLSX.
3. The skill uses the keyword, your position and the **URL** column: the page that ranks for each weak keyword.

Without file 2 the report says "page unknown" for Weak keywords. A Search Console query + page export answers the same question for your own site.

## Sanity checks before the check

- One country (database) in the file. If the file mixes databases, ask which one to use.
- Your domain is one of the position columns; if not, ask which column is the user's.
- Position columns hold numbers, blanks or 0; text such as "-" is read as "not in the top 100".
- The sample data in this repository is synthetic and uses column names modelled on the Semrush export. If a real export names a column differently, map it by meaning and say so once.
