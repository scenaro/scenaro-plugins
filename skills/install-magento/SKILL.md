---
name: install-magento
description: Guide a merchant or developer through installing and connecting the Scenaro extension on Magento Open Source or Adobe Commerce. Use for Scenaro on Magento, its requirements, integration, catalog connection or storefront button.
---

# Install Scenaro on Magento

The merchant or their developer performs the installation. Do not run Composer or `bin/magento` commands, change the store's settings or edit its files. Explain each step, answer questions and help read the result.

## Before starting

Ask the person to confirm:

- They work on a staging copy first, with a current backup of the database and files.
- They acquired the "AI Shopping Experience" extension on Adobe Commerce Marketplace, and its current version supports their Magento version.
- Magento's Multi-Source Inventory modules are enabled.

## Install the extension

The person follows the official guide: https://docs.scenaro.io/install/magento/

In production mode, they plan a maintenance window.

## Connect the store

The merchant does this in the Magento admin, with the same guide:

1. Create an integration named `Scenaro`, limited to Scenaro API Access and Sales. Customers is not needed.
2. The guide asks to allow access tokens as standalone bearer tokens. Magento turns this off by default because these tokens do not expire. Explain that trade-off before the merchant decides.
3. In Content > Scenaro, enter the access token and save. It must never go in the conversation, a file or a log.
4. Choose the scenario and the button appearance, then save.

## Check the result

1. Open a product page, start the assistant and ask for a product that exists in the catalog.
2. Compare the name, price and stock with the store.
3. If the button is blocked, read the browser console. A custom Content Security Policy must allow `https://cdn.scenaro.io` for scripts, `https://api.scenaro.io` for connections and `https://*.scenaro.io` for frames.
4. If no product comes back, ask the person who runs the store's firewall whether it blocks Scenaro's requests.

To remove the extension, follow the last section of the same guide.

Support: hello@scenaro.io. Never send a token.
