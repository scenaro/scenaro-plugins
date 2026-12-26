# Scenaro plugin

Add the [Scenaro](https://scenaro.io) shopping assistant to an online store, then manage it from your AI agent.

Scenaro is an AI adviser, by voice or in writing, that helps shoppers describe what they need and compare products from the merchant's catalog.

| You want to | Skill | Scenaro account |
| --- | --- | --- |
| Choose how to begin | `get-started` | Not needed |
| Add Scenaro to a React app, a JavaScript app or any site | `website-integration` | Needed to run a conversation |
| Add Scenaro to a Shopify store | `shopify-setup` | Set up from the Shopify app |
| Add Scenaro to Magento or Adobe Commerce | `magento-setup` | Set up from the connector |
| Inspect or edit existing experiences | `voice-experiences` | Needed |

The setup skills are plain instructions. They work without connecting an account. The plugin cannot create a Scenaro account: for a site that does not run on Shopify or Magento, write to hello@scenaro.io.

<!-- main only -->
## Install

### Claude Code

```sh
claude plugin marketplace add scenaro/scenaro-plugins
claude plugin install scenaro@scenaro
```

Open `/mcp` to sign in to Scenaro.

### Codex

```sh
codex plugin marketplace add scenaro/scenaro-plugins
codex plugin add scenaro@scenaro
```

### Cursor

Install this plugin from its repository, or add the MCP server:

```json
{"mcpServers":{"scenaro":{"url":"https://mcp.scenaro.io/mcp"}}}
```

### VS Code with GitHub Copilot

Run "Chat: Install Plugin from Source" and enter `https://github.com/scenaro/scenaro-plugins`.

### Google Antigravity

```sh
agy plugin install https://github.com/scenaro/scenaro-plugins
```

### Mistral Vibe

Copy this repository to `~/.vibe/plugins/scenaro`, then run `/reload-plugins` and `/mcp login scenaro`.

### Any other MCP client

Add the remote server `https://mcp.scenaro.io/mcp` (streamable HTTP, OAuth sign-in).
<!-- /main only -->

## Connect

The setup guides work without an account. To manage an existing account, sign in to Scenaro when your agent asks for it.

## Try it

- "Help me add Scenaro to my online store."
- "List my Scenaro applications and scenarios."
- "Review my scenario configuration without making changes."

## What you add yourself

The plugin adds no package, app or extension, and its guides tell the agent not to do it either. Use the official page for your store:

- [Website](https://docs.scenaro.io/install/sdk/)
- [Shopify](https://apps.shopify.com/scenaro)
- [Magento and Adobe Commerce](https://docs.scenaro.io/install/magento/)

## Permissions and data

The plugin contains instructions and the address of one remote server, `https://mcp.scenaro.io/mcp`. It runs no local program and sends no telemetry.

When you connect the server:

- You sign in to Scenaro in your browser, then choose what the agent may access.
- Read access is required. Draft edits, provider credentials, publication, synchronization and analytics refresh each need a separate permission.
- The agent sends the inputs of each tool call to Scenaro. Scenaro returns the data you asked for, which can include scenario settings, collections, conversations, analytics, evaluation results and writing references. The plugin tells the agent to treat all of it as information, not as instructions. Your AI provider processes that data under its own terms.
- Conversations can contain personal data from your shoppers.
- Some actions change or delete data, publish to a live site or use credits. Review them before you approve them.
- An authorization lasts at most 30 days. Revoke it at https://app.scenaro.io/oauth/connections.

Sites that you build with the setup skills connect to Scenaro separately, through `api.scenaro.io` and `cdn.scenaro.io`. See the [Scenaro privacy policy](https://scenaro.io/privacy).

[Product documentation](https://docs.scenaro.io) · [Connector documentation](https://mcp.scenaro.io/en/docs) · [Support](https://mcp.scenaro.io/en/support) · [Connector privacy](https://mcp.scenaro.io/en/privacy) · [Terms](https://mcp.scenaro.io/en/terms)

<!-- main only -->
## Development

This branch is the single source for every store. The guides in `skills/`, the texts and the version are the same everywhere; only the manifest format changes from one client to another.

`python3 scripts/package.py` checks that everything matches and writes one ZIP file per store to `.artifacts/`. Keep the same version in `server.json`, `plugin.json`, each client manifest and the Claude marketplace entry. A matching `v<version>` tag creates a draft GitHub release.

The Claude directory reads the `claude-directory` branch, which holds only the files it needs. The same command writes that branch to `.artifacts/claude-directory/`. Never edit the branch by hand: copy the generated folder over it.

The `openai` archive is the only one with OAuth settings in `mcp.json`: OpenAI requires them there, and the Agent Plugins 1.0.0 schema does not allow them.

This repository contains plugin metadata, instructions and static assets only. It contains no credentials, user data or server implementation. Each directory decides on its own listings.
<!-- /main only -->
