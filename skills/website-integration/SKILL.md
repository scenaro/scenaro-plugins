---
name: website-integration
description: Write or debug the Scenaro voice or text assistant component in a React app that already has the Scenaro SDK, and choose the right integration for another website. Use for Scenaro in website code.
---

# Scenaro on a website

For a new standalone project or a storefront prototype, use the new project path in `get-started` before applying the existing-site requirements below. The local sample does not need a publication.

This skill covers the component code in a project that already has the Scenaro SDK. If it does not, point the developer to the [documentation](https://docs.scenaro.io) and wait. Do not add it yourself.

For a site that only needs the ready-made interface, the documentation also describes a widget.

## Before you start

- A publication ID (a UUID) from the person's Scenaro account at https://app.scenaro.io. If they have none, stop and point them to hello@scenaro.io. Never invent one.
- HTTPS, or localhost, for voice. Browsers block the microphone elsewhere.
- React 18 or later.

The publication ID is public. No API key belongs in the browser code.

## React component

Start from the example in the [React guide](https://docs.scenaro.io/build/react-integration/) and adapt it to the project's own design. Then check these points:

- The SDK does not play audio. Keep one `<RoomAudioRenderer />` inside `ScenaroProvider`: without it the session connects but stays silent.
- Start only from a click, so the browser can ask for the microphone.
- For text only, pass `inputMode: 'text'`, `outputMode: 'text'` and `microphone: false`, then use `sendText`.
- If the API URL already ends in `/v1`, pass `apiPathPrefix=""` to the provider.
- In Next.js, put this in a client component.

When the scenario declares frontend tools, pass handlers with the same names in `tools`. Return the real result, or an error. Never report success before the action has happened.

## Check the result

1. Build and type-check the project.
2. Open the page, start a session, ask for a product, check that you hear the answer, and end the session.
3. Refuse the microphone once and check that the page explains the problem.
4. Report what you tested and what you could not test. A successful build does not prove that a conversation works.
