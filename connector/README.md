# Ryze AI connector

This plugin adds the Ryze AI remote MCP server, `https://connector.get-ryze.ai/mcp`, to Claude Code under the name `ryze`. The plugin stores the server address.

Ask Claude for Google Search Console data or for keyword volumes, search results and backlinks from DataForSEO. Ryze also connects to ad accounts and other platforms across 50+ integrations. One connection covers up to 20 workspaces. The available tools depend on your connected platforms.


## Install

After adding this repository's marketplace, run this in Claude Code:

```
/plugin install ryze-connector@semrush-claude-skills
```

Claude.ai and Claude Desktop use a custom connector instead (Customize > Connectors > Add custom connector, same URL); the steps are in the [Ryze guide for Claude](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-semrush-claude-skills&utm_content=connector_readme_claude). For your own agent or scripts, create an API key in Ryze (Workspace Settings > Profile > API keys) and pass it in the Authorization header. Keep the key out of chat.

After connecting, start a new chat. If you connect another platform in Ryze later, remove the connector, add it again and start a new chat, so the new tools show up.

## Permissions

Ryze splits its tools into read-only tools, which change nothing in your accounts, and write or delete tools, which can change live campaigns. The skills read data. The site audit skill can submit a sitemap in Search Console after you confirm the property and sitemap. The connector does not read your Semrush account. Keep tool approval on in your agent; in Claude, set the write and delete tools to Needs approval so Claude asks first ([Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-semrush-claude-skills&utm_content=connector_readme_permissions)). Disconnecting removes access to every workspace at once.

To remove the plugin: `/plugin uninstall ryze-connector@semrush-claude-skills`.
