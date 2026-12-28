---
name: magento-setup
description: Explain how to connect the Scenaro extension on Magento Open Source or Adobe Commerce and check that it works. Use for Scenaro on Magento, its integration, catalog connection or storefront button.
---

# Scenaro on Magento

The merchant or their developer adds the extension with the Magento guide in the official Scenaro documentation, on a staging copy first. This skill explains the connection and helps read the result. Do not change the store's settings or files yourself.

## Connect the store

The merchant does this in the Magento admin, with the same guide:

1. Create an integration named `Scenaro`, limited to Scenaro API Access and Sales. Customers is not needed.
2. The guide asks to allow access tokens as standalone bearer tokens. Magento turns this off by default because these tokens do not expire. Explain that trade-off before the merchant decides.
3. In Content > Scenaro, enter the access token and save. It must never go in the conversation, a file or a log.
4. Choose the scenario and the button appearance, then save.

## Check the result

1. Open a product page, start the assistant and ask for a product that exists in the catalog.
2. Compare the name, price and stock with the store.
3. If the button is blocked, read the browser console. The guide lists the addresses that a Content Security Policy must allow.
4. If no product comes back, ask the person who runs the store's firewall whether it blocks Scenaro's requests.

For help, use Scenaro support in the plugin listing. Never send a token.
