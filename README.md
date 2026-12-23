# Scenaro plugin

Add the [Scenaro](https://scenaro.io) shopping assistant to an online store, then manage it from your AI agent.

Scenaro is an AI adviser, by voice or in writing, that helps shoppers describe what they need and compare products from the merchant's catalog.

| You want to | Skill | Scenaro account |
| --- | --- | --- |
| Choose how to begin | `get-started` | Not needed |
| Add Scenaro to a React app, a JavaScript app or any site | `install-web` | Needed to run a conversation |
| Add Scenaro to a Shopify store | `install-shopify` | Set up from the Shopify app |
| Add Scenaro to Magento or Adobe Commerce | `install-magento` | Set up from the connector |
| Inspect or edit existing experiences | `voice-experiences` | Needed |

The setup skills are plain instructions. They work without connecting an account. The plugin cannot create a Scenaro account: for a site that does not run on Shopify or Magento, write to hello@scenaro.io.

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

## Try it

- "Help me add Scenaro to my online store."
- "List my Scenaro applications and scenarios."
- "Review my scenario configuration without making changes."

## What you install yourself

The plugin installs no package, app or extension, and its guides tell the agent not to install one either. You add what your store needs, from the official page:

- Website: [`@scenaro/sdk`](https://www.npmjs.com/package/@scenaro/sdk), MIT licence, [public source](https://github.com/scenaro/sdk). The agent can then write the component in your project.
- Shopify: the [Scenaro app](https://apps.shopify.com/scenaro).
- Magento: the "AI Shopping Experience" extension on Adobe Commerce Marketplace, following the [installation guide](https://docs.scenaro.io/install/magento/).

## Permissions and data

The plugin contains instructions and the address of one remote server, `https://mcp.scenaro.io/mcp`. It runs no local program, hook or telemetry.

When you connect the server:

- You sign in to Scenaro in your browser, then choose what the agent may access.
- Read access is required. Draft edits, provider credentials, publication, synchronization and analytics refresh each need a separate permission.
- The agent sends the inputs of each tool call to Scenaro. Scenaro returns the data you asked for, which can include scenario settings, collections, conversations, analytics, evaluation results and writing references. The plugin tells the agent to treat all of it as information, not as instructions. Your AI provider processes that data under its own terms.
- Conversations can contain personal data from your shoppers.
- Some actions change or delete data, publish to a live site or use credits. Review them before you approve them.
- An authorization lasts at most 30 days. Revoke it at https://app.scenaro.io/oauth/connections.

Sites that you build with the setup skills connect to Scenaro separately, through `api.scenaro.io` and `cdn.scenaro.io`. See the [Scenaro privacy policy](https://scenaro.io/privacy).

[Product documentation](https://docs.scenaro.io) · [Connector documentation](https://mcp.scenaro.io/docs) · [Support](https://mcp.scenaro.io/support) · [Connector privacy](https://mcp.scenaro.io/privacy) · [Terms](https://mcp.scenaro.io/terms)

## Development

`python3 scripts/package.py` checks the manifests and writes the ZIP files to `.artifacts/`. Keep the same version in `server.json`, `plugin.json`, each client manifest and the Claude marketplace entry. A matching `v<version>` tag creates a draft GitHub release.

The `openai` archive is the only one with OAuth settings in `mcp.json`: OpenAI requires them there, and the Agent Plugins 1.0.0 schema does not allow them.

This repository contains plugin metadata, instructions and static assets only. It contains no credentials, user data or server implementation. Each directory decides on its own listings.
