# Examples

These files use synthetic data for a hiking backpack shop and two competitors. Each skill has its own sample.

| Skill | Request | Sample exports | Answer |
|---|---|---|---|
| `semrush-keyword-gap` | "Run a keyword gap review on my Semrush Keyword Gap export. What should we build or improve first?" ([full prompt](../tests/semrush-keyword-gap/prompt.md)) | [keyword gap](data/keyword-gap/keyword-gap.csv) | [real-run-keyword-gap.md](real-run-keyword-gap.md) |
| `semrush-position-tracking-review` | "Our visibility dropped this month. What dropped, why, and what should we check first?" ([full prompt](../tests/semrush-position-tracking-review/prompt.md)) | [rankings, 3 Nov and 24 Nov](data/position-tracking-review/position-tracking.csv) | [real-run-position-tracking.md](real-run-position-tracking.md) |
| `semrush-site-audit-triage` | "Our Site Audit shows lots of issues. What do we fix first?" ([full prompt](../tests/semrush-site-audit-triage/prompt.md)) | [issues](data/site-audit-triage/site-audit-issues.csv), [pages per issue](data/site-audit-triage/site-audit-pages.csv), [Search Console pages](data/site-audit-triage/search-console-pages.csv) | [real-run-site-audit.md](real-run-site-audit.md) |
| `semrush-backlink-gap` | "Which sites should we reach out to first?" ([full prompt](../tests/semrush-backlink-gap/prompt.md)) | [backlink gap](data/backlink-gap/backlink-gap.csv) | [real-run-backlink-gap.md](real-run-backlink-gap.md) |

Codex ran each skill on 2026-12-01 and checked the figures against the matching tests. See [run records](../tests/README.md).
