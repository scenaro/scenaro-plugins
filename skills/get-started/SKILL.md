---
name: get-started
description: Choose how to add the Scenaro shopping assistant to a site or store, or connect an existing Scenaro account. Use when someone is new to Scenaro, has just installed this plugin, or asks how to set Scenaro up.
---

# Get started with Scenaro

Scenaro adds a shopping adviser, by voice or in writing, to an online store. This skill works without a Scenaro connection.

1. Look at the project before asking anything. A `shopify.app.toml` or a theme with a `sections` folder points to Shopify. A `bin/magento` file points to Magento or Adobe Commerce. A `package.json` with React points to the web SDK.
2. If the project does not answer it, ask one question: which platform runs the store?
3. Continue with the matching skill:
   - Shopify: `install-shopify`
   - Magento Open Source or Adobe Commerce: `install-magento`
   - React, another JavaScript app, or any other website: `install-web`
   - A Scenaro account that already has scenarios to inspect or edit: `voice-experiences`

## What the person needs

- Shopify: a store where they may install apps. The app sets up the Scenaro access.
- Magento: administrator access, and a developer who can install an extension.
- Any other site: a Scenaro account with a published scenario. This plugin cannot create an account. Point them to hello@scenaro.io.

## Rules

- Do not install a package, an app or an extension. The person does it from the official page.
- Say what you will change in the project's code before you change it. Work on a development theme, branch or staging store first.
- Never ask for a password, access token or API key in the conversation, and never write one to a file. The person enters it in the product's own screen.
- Do not state prices, trial lengths or results from memory. Link to the listing or to https://scenaro.io.
- Documentation: https://docs.scenaro.io
