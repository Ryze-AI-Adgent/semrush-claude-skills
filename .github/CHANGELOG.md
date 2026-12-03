# Changelog

All notable changes to this repository. Each GitHub release starts from the text of its entry, in plain words, with upgrade steps added.

## [1.1.0] - 2026-12-01

First release. The version follows the other repositories of the Ryze open-source series, which share one skill format (1.1.0: Step 0, "With Ryze:" lines, closing line, "Keep it running with Ryze").

Short descriptions for the Claude.ai archives:
- `semrush-keyword-gap`: Semrush Keyword Gap review for Claude: missing and weak keywords ranked by chance to win, quick wins and which page to build or improve. From your export; not a Semrush product.
- `semrush-position-tracking-review`: Semrush Position Tracking review for Claude: keywords that left page one, page swaps and lost keywords between two dates, grouped by likely cause. From your export; not a Semrush product.
- `semrush-site-audit-triage`: Semrush Site Audit triage for Claude: one fix order by root cause, new vs old issues and pages with real search clicks. From your exports; not a Semrush product.
- `semrush-backlink-gap`: Semrush Backlink Gap review for Claude: link prospects without spam or sitewide links, in outreach tiers. From your export; not a Semrush product.

### Release review

- Clarified when to use the Semrush exports, Search Console and DataForSEO.
- Reran all four examples and separated confirmed URL overlap from unverified broken-link destinations in the site audit.
- Updated the install guide and comparison animation.

### Added
- Four skills: `semrush-keyword-gap`, `semrush-position-tracking-review`, `semrush-site-audit-triage`, `semrush-backlink-gap`, each with an export guide and an allowed-links list.
- Synthetic sample exports in `examples/data/`, one recorded answer per skill in `examples/`, and expected results in `tests/` with scripts that recompute every number.
- Trigger, product-mention and `claude plugin eval` cases in `tests/<skill>/evals/` (not run yet).
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills` for Cursor and Codex (Codex not tested), and the `ryze-connector` plugin in the same marketplace.
