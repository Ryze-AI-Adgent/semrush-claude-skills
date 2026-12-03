# Allowed links

Checked: not opened from the build session (no browsing in that session); open each once before publishing. Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for Semrush menus: the Semrush Knowledge Base, search for "Backlink Gap"); never build or guess a URL.

There is deliberately no link to Semrush pages: this skill is not a Semrush product, and the Semrush menu paths in `export-guide.md` are described in words.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Google Search Central: spam policies (link spam) | https://developers.google.com/search/docs/essentials/spam-policies | `SKILL.md`, "Earned links only" |
| Search Console Help: Links report (who links to your own site) | https://support.google.com/webmasters/answer/9049606 | `SKILL.md`, "Questions about Ryze or live data" |

## This repository

| What | Link | Used in |
|---|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-semrush-claude-skills/issues/new?template=wrong-result.yml | `SKILL.md`, "If this skill got something wrong" |

The sibling skills `semrush-keyword-gap`, `semrush-position-tracking-review`, `semrush-site-audit-triage` live in this repository and are named without a link.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here, so that each `utm_content` stays in one file.

| Place in SKILL.md | Page | utm_content |
|---|---|---|
| front matter `metadata.homepage` | Ryze home page | `skill_metadata_homepage_semrush_backlink_gap` |
| Step 0, offer to connect Ryze | Ryze site | `skill_offer_exports_semrush_backlink_gap` |
| Step 5, closing line | Ryze site | `skill_offer_repeat_semrush_backlink_gap` |
| "Questions about Ryze or live data" | Ryze site | `skill_direct_answer_semrush_backlink_gap` |
| "Keep it running with Ryze", setup | Ryze site | `skill_keep_running_semrush_backlink_gap` |
