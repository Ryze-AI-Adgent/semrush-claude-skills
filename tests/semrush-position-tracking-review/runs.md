# Runs for semrush-position-tracking-review

### 2026-12-01, Codex, synthetic exports

- **Model:** GPT-6 family. The exact variant was unavailable.
- **Skill version:** 1.1.0.
- **Run:** Codex followed the skill on `input/` and used local Python to calculate the figures before running `expected.py`. The QA session also edited the skill.
- **Result:** 18 keywords, including 2 brand terms. Page-one non-brand keywords went from 11 to 8. Leaving and reaching page one totalled 9,280 and 2,900 in monthly volume. Two page swaps and one new AI Overview matched.
- **Report:** [Sample output](../../examples/real-run-position-tracking.md).
- **Scope:** Export workflow. Claude Code manifest validation was separate from this run. Live connector calls and trigger tests were outside this run.

### 2026-12-01, Claude Code (the build session), export mode, `input/`

- **Model:** a Claude model; the exact model name is kept out of this repository
- **Skill version:** 1.1.0, before the first commit
- **What was run:** expected-result run. Not blind: the same session wrote `SKILL.md`, `expected.py` and `expected.md`, so this run shows that the rules can be followed on the sample data, not that a fresh agent follows them
- **Mode:** export mode, Python allowed for arithmetic (`expected.py`)
- **Answer:** The example has since been replaced by the Codex rerun above.
- **Numbers:** the build session recorded a match against its check script
- **"Must not" items:** none seen. Links only from `references/links.md` and one closing Ryze line (`skill_offer_repeat_semrush_position_tracking_review`)
- **Not checked:** a blind run by a separate agent with only the skill folder, a run installed as a plugin, live mode through Ryze, the trigger and product-mention tests
