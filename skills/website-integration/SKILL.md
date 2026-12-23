---
name: website-integration
description: Write or debug the Scenaro voice or text assistant component in a React app that already has the Scenaro SDK, and choose the right integration for another website. Use for Scenaro in website code.
---

# Scenaro on a website

This skill covers the component code. The developer sets up the SDK or the widget first, with the official pages:

- [SDK for React and JavaScript](https://docs.scenaro.io/install/sdk/)
- [Ready-made widget](https://docs.scenaro.io/install/widget/)

If the project does not have them yet, point to the page and wait. Do not add them yourself.

## Before you start

- A publication ID (a UUID) from the person's Scenaro account at https://app.scenaro.io. If they have none, stop and point them to hello@scenaro.io. Never invent one.
- HTTPS, or localhost, for voice. Browsers block the microphone elsewhere.
- React 18 or later.

The publication ID is public. No API key belongs in the browser code.

## React component

This example was written for version 0.4 of the SDK:

```tsx
import { RoomAudioRenderer } from '@livekit/components-react';
import { ScenaroProvider, useScenaroSession } from '@scenaro/sdk/react';

function Assistant({ publicationId }: { publicationId: string }) {
  const { status, error, messages, start, end } = useScenaroSession({
    scenario: publicationId,
  });
  const live = status === 'connected' || status === 'reconnecting';

  return (
    <section>
      <button
        disabled={status === 'connecting'}
        onClick={() => (live ? end() : start().catch(() => {}))}
      >
        {live ? 'End' : 'Ask for advice'}
      </button>
      {error && <p role="alert">{error.message}</p>}
      {messages.map((message, index) => (
        <p key={index}>{message.content}</p>
      ))}
    </section>
  );
}

export function ShoppingAssistant({ publicationId }: { publicationId: string }) {
  return (
    <ScenaroProvider apiUrl="https://api.scenaro.io">
      <RoomAudioRenderer />
      <Assistant publicationId={publicationId} />
    </ScenaroProvider>
  );
}
```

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
