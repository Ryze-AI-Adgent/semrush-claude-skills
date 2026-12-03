<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-semrush-claude-skills&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Semrush Claude skills for SEO exports | Semrush MCP alternative</h1>

<p align="center"><b>Use these <a href="https://www.get-ryze.ai/">Ryze AI</a> Claude skills to review Semrush exports in Claude Code, Claude.ai or Claude Desktop.</b><br /> You can also <a href="https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-semrush-claude-skills&utm_content=readme_intro">connect Ryze for free</a> to pull Search Console and DataForSEO data. These open-source skills use Semrush exports.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#install">Install</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-semrush-claude-skills&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Semrush Claude skills for SEO exports | Semrush MCP alternative workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Review Semrush keyword gaps, backlink reports and site-audit exports | ✅ | ✅ |
| Compare Semrush position changes from supplied reports | ✅ | ✅ |
| Pull current clicks and ranking pages directly from Search Console | ❌ | ✅ |
| Submit an exact sitemap from chat after separate approval and where permitted | ❌ | ✅ |

These skills analyze Semrush exports without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling Search Console data alongside your Semrush analysis.

## Install

To install from an unpacked copy, run `claude plugin marketplace add .` from the repository root, then run the plugin install command below.

**Claude Code.** At the Claude Code prompt, run:

```bash
/plugin marketplace add Ryze-AI-Adgent/ryze-ai-agent-semrush-claude-skills
/plugin install semrush-skills@semrush-claude-skills
```

**Claude.ai or Claude Desktop.**

1. Zip one folder under `skills/`. For example, the top level of the ZIP should contain `semrush-keyword-gap/SKILL.md` and that folder's `references/`.
2. Upload the ZIP as a custom skill in Claude's settings. Repeat for each skill you want to install.

**Try it.** Ask "Run a keyword gap review. What should I export from Semrush?" Upload the requested file. You should get a ranked list of keywords and the pages to build or improve.

<details>
<summary>Terminal install and updates</summary>

Run `npx skills add Ryze-AI-Adgent/ryze-ai-agent-semrush-claude-skills -a claude-code` in your terminal if you use the skills CLI. Update with `npx skills update`.

For the Claude Code plugin, run `/plugin marketplace update semrush-claude-skills`, then `claude plugin update semrush-skills@semrush-claude-skills` in your terminal. Use `/reload-plugins` in Claude Code to load the update. See the [changelog](.github/CHANGELOG.md).

</details>

## Demo

<!-- VIDEO: orchestrator uploads -->

## The four skills

| Skill | Ask Claude | What you get |
|---|---|---|
| [Keyword gap](skills/semrush-keyword-gap/SKILL.md) | "What keywords do my competitors rank for that I don't?" | A ranked list of missing and weak keywords, with pages to build or improve. |
| [Position tracking review](skills/semrush-position-tracking-review/SKILL.md) | "Which rankings fell, and what should I check first?" | Drops, gains and changes in which page ranks, grouped by the first check to make. |
| [Site audit triage](skills/semrush-site-audit-triage/SKILL.md) | "Which Site Audit issues should I fix first?" | A fix list grouped by likely cause and ranked by urgency and search clicks. |
| [Backlink gap](skills/semrush-backlink-gap/SKILL.md) | "Which sites link to competitors and might link to me?" | A shortlist of link prospects, with likely spam and sitewide links set aside. |

## What to export

| Skill | Semrush report | Add if available |
|---|---|---|
| Keyword gap | [Keyword Gap export](skills/semrush-keyword-gap/references/export-guide.md), your site and up to four competitors | Organic Research positions with ranking URLs |
| Position tracking | [Rankings Overview](skills/semrush-position-tracking-review/references/export-guide.md), two dates with landing pages | Search Console clicks for both periods |
| Site audit | [Issues and affected pages](skills/semrush-site-audit-triage/references/export-guide.md), with previous crawl counts | Search Console clicks by page |
| Backlink gap | [Backlink Gap export](skills/semrush-backlink-gap/references/export-guide.md), all referring domains | Backlink Analytics export with the linking pages |

Upload CSV or Excel files. Check the export guides for the columns each skill needs.

## On your own or with [Ryze AI](https://www.get-ryze.ai/)

| | On your own | With [Ryze AI](https://www.get-ryze.ai/) |
|---|---|---|
| Your queries, clicks and ranking pages | Export from Search Console | Claude pulls them from Search Console |
| Competitor keywords, volumes and backlinks | Upload Semrush exports | Claude pulls DataForSEO figures after you approve the requests |
| Current search results for a dropped keyword | Check Google by hand | Claude pulls the current results after you approve the requests |
| Site crawl | Upload a Semrush Site Audit | Upload the same crawl and Claude pulls Search Console clicks for affected pages |
| Sitemap after an audit fix | Submit it in Search Console | Claude submits it after you confirm the exact sitemap |
| Multiple sites or clients | Upload files for each site | Choose from up to 20 connected [Ryze](https://www.get-ryze.ai/) workspaces |

### Connect [Ryze AI](https://www.get-ryze.ai/)

In Claude.ai or Claude Desktop, add `https://connector.get-ryze.ai/mcp` as a custom connector. In Claude Code, run `/plugin install ryze-connector@semrush-claude-skills`. Then connect Search Console in [Ryze](https://www.get-ryze.ai/). See the [connector guide](connector/README.md).

## Built to be trusted

**No change on its own.** The skills read your files or connected data. The site audit skill can submit a sitemap once you confirm it. Claude reads uploaded exports. Connected requests can include the domains or keywords you approve.

## Limits

Search Console reports average positions. Semrush Position Tracking reports rankings for a specific location and device. DataForSEO reports its own keyword and backlink figures. The site audit always needs a Semrush crawl.

## FAQ

<a name="is-there-an-official-semrush-mcp-for-claude"></a>

<details>
<summary>Is there an official Semrush MCP for Claude?</summary>

Yes. Semrush offers its own connector for live Semrush data. This repository provides Claude skills for reviewing exports. The [Ryze](https://www.get-ryze.ai/) connector adds Search Console and DataForSEO data.

</details>

<a name="which-semrush-claude-skill-explains-a-ranking-drop"></a>

<details>
<summary>Which Semrush Claude skill explains a ranking drop?</summary>

Use [position tracking review](skills/semrush-position-tracking-review/SKILL.md). Provide reports from two dates that include landing pages. The skill groups ranking drops by page and flags keywords that stopped ranking or switched to a different page.

</details>

<a name="can-i-prioritize-site-audit-fixes-without-search-console"></a>

<details>
<summary>Can I prioritize Site Audit fixes without Search Console?</summary>

Yes. Use the issues and affected pages from Semrush. The skill ranks fixes by severity and growth. Adding Search Console clicks shows which fixes affect pages that already get search traffic.

</details>

<a name="how-do-i-report-a-wrong-result"></a>

<details>
<summary>How do I report a wrong result?</summary>

Open a [wrong result issue](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-semrush-claude-skills/issues/new?template=wrong-result.yml) with the skill name, the result and what you expected. Remove private data first.

</details>

## Sponsor [Ryze AI](https://www.get-ryze.ai/)

[Connect Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-semrush-claude-skills&utm_content=readme_sponsor_connect) to use these skills with live search data. You can also star the repo, share it or [contribute a fix](.github/CONTRIBUTING.md).

**Integration guides**  
[Google Search Console](https://help.get-ryze.ai/integrations/google-search-console)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - SEO Claude Skills for Google Search Console](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-seo-skills): Claude skills for Google Search Console audits, traffic drops, indexing, and keyword research, with optional [Ryze AI](https://www.get-ryze.ai/) access.
- [Ryze AI - Google Search Console MCP and Claude Skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-search-console-mcp): Claude skills to review Search Console traffic, queries and indexing, with an offline CSV path.
- [Ryze AI - Ahrefs export analysis skills for Claude](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-ahrefs-claude-skills): Ahrefs Claude skills by [Ryze AI](https://www.get-ryze.ai/) for content gaps, keyword triage, backlinks and traffic decay from CSV exports.

## License

[MIT](LICENSE)

Built and maintained by [Ryze AI](https://www.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-semrush-claude-skills&utm_content=readme_footer). See [NOTICE](NOTICE) for trademarks and asset credits.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
