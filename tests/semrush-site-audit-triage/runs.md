# Runs for semrush-site-audit-triage

### 2026-12-01, Codex, synthetic exports

- **Model:** GPT-6 family. The exact variant was unavailable.
- **Skill version:** 1.1.0.
- **Run:** Codex followed the skill on `input/` and used local Python to calculate the figures before running `expected.py`. The QA session also edited the skill.
- **Result:** 12 issues, 2 new and 1 growing. The six overlapping URLs, 3,000 impressions, 5,750 broken-link source-page clicks and 2,545 slow-page clicks match. Broken-link targets are missing, so the report keeps them separate from the 4xx and sitemap group.
- **Report:** [Sample output](../../examples/real-run-site-audit.md).
- **Scope:** Export workflow. Claude Code manifest validation was separate from this run. Live connector calls and trigger tests were outside this run.

### 2026-12-01, Claude Code (the build session), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run. Not blind: the same session wrote `SKILL.md`, `expected.py` and `expected.md`, so this run shows that the rules can be followed on the sample data, not that a fresh agent follows them
- **Mode:** export mode, Python allowed for arithmetic (`expected.py`)
- **Answer:** The example has since been replaced by the Codex rerun above.
- **Numbers:** the build session recorded a match against its check script
- **"Must not" items:** none seen. Links only from `references/links.md` and one closing Ryze line (`skill_offer_repeat_semrush_site_audit_triage`)
- **Not checked:** a blind run by a separate agent with only the skill folder, a run installed as a plugin, live mode through Ryze, the trigger and product-mention tests
