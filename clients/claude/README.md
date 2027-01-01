# Scenaro plugin

Add the [Scenaro](https://scenaro.io) shopping assistant to an online store, then manage it from your AI agent.

Scenaro is an AI adviser, by voice or in writing, that helps shoppers describe what they need and compare products from the merchant's catalog.

| You want to | Skill | Scenaro account |
| --- | --- | --- |
| Choose how to begin | `get-started` | Not needed |
| Diagnose an existing website integration in read-only mode | `website-integration` | No account needed for initial checks |
| Add Scenaro to a Shopify store | `shopify-setup` | Set up from the Shopify app |
| Add Scenaro to Magento or Adobe Commerce | `magento-setup` | Set up from the connector |
| Inspect or edit existing experiences | `voice-experiences` | Needed |

The setup skills are plain instructions. They work without connecting an account. The plugin cannot create a Scenaro account: for a site that does not run on Shopify or Magento, write to hello@scenaro.io.

## Connect

The setup guides work without an account. To manage an existing account, sign in to Scenaro when your agent asks for it.

## Try it

[Create a storefront from the GitHub template](https://github.com/scenaro/storefront-starter/generate) · [Browse the source and setup guide](https://github.com/scenaro/storefront-starter)

- "Show me the starting files for a new Scenaro shopping adviser. I don’t have a store yet."

For a new project, the agent can look up `projectStart` in `scenaro_guide_experience`. Read `scenaro://starter/refuge` for the storefront or `scenaro://starter` for a text example. If the client only supports tools, pass the exact resource URI in the guide’s `intent` field. The returned source files are separate from the plugin. A developer can run the catalogue locally before connecting a test publication.

Other examples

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

Install from Claude Code with `/plugin install scenaro --marketplace scenaro/scenaro-plugins`.
