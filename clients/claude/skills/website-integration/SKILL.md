---
name: website-integration
description: Help a merchant diagnose an existing Scenaro shopping adviser on a website. Use when the adviser is missing, silent, or showing unexpected products in a browser.
---

# Checking a shopping adviser on a website

Ask which page the shopper visited and what they expected to happen. Keep the review read-only. The merchant controls the store and the browser. Do not request private credentials or customer conversations.

## Choosing an interface

The standard widget suits a merchant who wants a ready-made adviser. A custom interface suits a team that controls the shopping experience in React. For a new site, refer the merchant to the relevant section of the Scenaro documentation in the plugin listing.

## Diagnosing an existing adviser

- Missing button. Compare the selected publication with the one the merchant intended to show. A draft alone is not visible to shoppers. Never invent a publication identifier.
- Empty panel. Check whether the published adviser has a storefront interface. Describe any discrepancy and leave the publication unchanged.
- Silent voice. Ask whether the shopper started the session by clicking and allowed microphone access on a secure page. A custom React interface needs an audio renderer within the provider. A text conversation should work without microphone permission.
- Unexpected recommendations. Compare a product in stock with the same item in the linked collection. Check the price, currency and selected variant.
- Obstructed cart. Ask the merchant to check whether the purchase button remains usable on a phone when the adviser is open and when it is closed.

## Reporting the result

Separate what the merchant observed from possible explanations. Ask the merchant to try a sample request, lower the budget and compare the products still visible. Report any untested steps. A visible button alone does not establish that the adviser can answer.
