---
name: get-started
description: Start a new Scenaro project from a working frontend example or choose how to add the Scenaro shopping assistant to a site or store, or connect an existing Scenaro account. Use when someone is new to Scenaro, is trying this plugin for the first time, or asks how to set Scenaro up.
---

# Get started with Scenaro

Scenaro adds a shopping adviser, by voice or in writing, to an online store. This skill works without a Scenaro connection.

## New project or prototype

For a new experience, a blank folder or a request for a starting example, follow this path before asking about a store. A live store is optional.

1. With the connected Scenaro MCP, call `scenaro_guide_experience` with the user's brief in `intent`. Read `projectStart` first. Use the existing brief and ask about the visitor's desired outcome only if it is missing.
2. For a storefront, start from the public GitHub template https://github.com/scenaro/storefront-starter and read AGENTS.md. If the project already uses this template, work in that copy. For the smaller eight-item offline example through MCP, read `scenaro://starter/refuge`. If your client only supports tools, call `scenaro_guide_experience` with `{"intent":"scenaro://starter/refuge"}`. For a minimal text example use `scenaro://starter` in the same way. These are MCP resources, not web addresses.
3. For the MCP example, read the returned `files` map. Use a fresh folder for the source files. If you cannot create files, hand them to the developer. Follow README.md and package.json. The storefront supports local browsing before a conversation is connected.
4. Start with index.html and style.css. In the GitHub template read collection/README.md. Use collection/items.json (363 products), collection/sample.json (12 products) and collection/collection.json (schema). New accounts can choose one copy at https://app.scenaro.io/collections/new#refuge on explicit request. For local changes run `npm run catalog -- <trusted-export>` with the exported items file. Only the smaller MCP example uses products.json. Adapt the data, catalog.js and the find_gear contract in tool.json together. Check the handler in app.js, a matching product and an empty result. Keep sample prices separate from the merchant's verified data.
5. Connect a dedicated test publication only when requested. A local catalogue test does not prove that the adviser works. Do not publish, synchronize a store, change an existing project or request secrets as part of fetching the example.

## Existing store

1. Look at the project before asking anything. It may be a Shopify theme or app, a Magento store, or a React project.
2. If the project does not answer it, ask one question: which platform runs the store?
3. Continue with the matching skill:
   - Shopify: `shopify-setup`
   - Magento Open Source or Adobe Commerce: `magento-setup`
   - React, another JavaScript app, or any other website: `website-integration`
   - A Scenaro account that already has scenarios to inspect or edit: `voice-experiences`

## What the person needs

- Shopify: a store where they may add apps. The app sets up the Scenaro access.
- Magento: administrator access, and a developer who can add an extension.
- Any other site: a Scenaro account with a published scenario. This plugin cannot create an account. Refer them to Scenaro support through the plugin listing.

## Rules

- The person adds any package, app or extension from its official page. Do not do it for them.
- Say what you will change in the project's code before you change it. Work on a development theme, branch or staging store first.
- Never ask for a password, access token or API key in the conversation, and never write one to a file. The person enters it in the product's own screen.
- Do not state prices, trial lengths or results from memory. Ask the merchant to check the current listing or the pricing page on the Scenaro website.
