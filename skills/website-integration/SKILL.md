---
name: website-integration
description: Write or debug the Scenaro voice or text assistant component in a React app that already has the Scenaro SDK, and choose the right integration for another website. Use for Scenaro in website code.
---

# Scenaro on a website

This skill covers the component code in a project that already has the Scenaro SDK. If it does not, point the developer to the Scenaro documentation in the plugin listing and wait. Do not add it yourself.

For a site that only needs the ready-made interface, the documentation also describes a widget.

## Before you start

- A publication ID (a UUID) from the person's Scenaro account. If they have none, stop and refer them to Scenaro support. Never invent one.
- HTTPS, or localhost, for voice. Browsers block the microphone elsewhere.
- React 18 or later.

The publication ID is public. No API key belongs in the browser code.

## React component

Start from the example in the React integration guide in the Scenaro documentation and adapt it to the project's own design. Then check these points:

- The SDK does not play audio. Keep one `RoomAudioRenderer` inside `ScenaroProvider`: without it the session connects but stays silent.
- Start only from a click, so the browser can ask for the microphone.
- For text only, set both `inputMode` and `outputMode` to text and `microphone` to false, then use `sendText`.
- If the API URL already ends in `/v1`, pass an empty string as `apiPathPrefix` to the provider.
- In a project with server and client components, use a client component.

When the scenario declares frontend tools, pass handlers with the same names in `tools`. Return the real result, or an error. Never report success before the action has happened.

## Check the result

1. Build and type-check the project.
2. Open the page, start a session, ask for a product, check that you hear the answer, and end the session.
3. Refuse the microphone once and check that the page explains the problem.
4. Report what you tested and what you could not test. A successful build does not prove that a conversation works.
