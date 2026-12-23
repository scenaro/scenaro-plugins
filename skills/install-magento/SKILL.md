---
name: install-magento
description: Install and connect the Scenaro module (scenaro/module-connector) on Magento Open Source or Adobe Commerce. Use for Scenaro on Magento, its Composer installation, integration token, catalog connection or storefront button.
---

# Install Scenaro on Magento

Work on a staging copy first. Before changing anything, read the Magento, PHP and Composer versions, and confirm that there is a current backup of the database and files.

## Requirements

- The "AI Shopping Experience" extension acquired by the merchant on Adobe Commerce Marketplace. Check there that the current version supports their Magento version.
- Marketplace access keys already set up in Composer by the merchant. Never ask for them in the conversation.
- Magento's Multi-Source Inventory modules enabled.

## Install the module

Replace `VERSION` with the version shown on the merchant's Marketplace account. Show these commands and get approval before running them.

```sh
composer require scenaro/module-connector:VERSION --no-update
composer update scenaro/module-connector --with-dependencies --no-dev
bin/magento module:enable Scenaro_Connector
bin/magento setup:upgrade
bin/magento cache:flush
```

`--no-dev` removes development packages. Leave it out on a development copy.

In production mode, plan a maintenance window and continue with:

```sh
bin/magento cache:clean config
bin/magento setup:di:compile
bin/magento cache:clean config reflection compiled_config
bin/magento indexer:reindex
```

Do not also copy the module into `app/code` when Composer manages it.

## Connect the store

The merchant does this in the Magento admin:

1. In System > Extensions > Integrations, add an integration named `Scenaro`. Under API, choose Custom and grant only Scenaro API Access and Sales. Do not grant Customers.
2. Save, then activate it.
3. In Stores > Configuration > Services > OAuth > Consumer Settings, allow access tokens to be used as standalone bearer tokens. Magento turns this off by default because these tokens do not expire. Explain that trade-off and let the merchant decide.
4. In Content > Scenaro, paste the Access Token and save. It must never go in the conversation, a file or a log.
5. Choose the scenario and the button appearance, then save.

## Check the result

1. Open a product page, start the assistant and ask for a product that exists in the catalog.
2. Compare the name, price and stock with the store.
3. If the button is blocked, read the browser console. A custom Content Security Policy must allow `https://cdn.scenaro.io` for scripts, `https://api.scenaro.io` for connections and `https://*.scenaro.io` for frames.

## Remove it

Revoke the integration, then run `bin/magento module:disable Scenaro_Connector`, `bin/magento setup:upgrade` and `bin/magento cache:flush`.

Support: contact@scenaro.io. Never send a token.
