---
name: install-web
description: Add a Scenaro voice or text session to a React app, a JavaScript app, or any website, with the @scenaro/sdk package or the widget script. Use when installing, embedding or debugging Scenaro in website code.
---

# Install Scenaro on a website

## Before you start

- A publication ID (a UUID) from the person's Scenaro account at https://app.scenaro.io. If they have none, stop and point them to hello@scenaro.io. Never invent one.
- HTTPS, or localhost, for voice. Browsers block the microphone elsewhere.
- For the SDK: Node.js 18 or later. React 18 or later for the hooks.

The publication ID is public. No API key belongs in the browser code.

## Choose a path

- React app that needs its own interface: SDK hooks.
- Another JavaScript app: `ScenaroSession` from `@scenaro/sdk`.
- A site where the ready-made interface is enough: widget script.

## React

The developer adds the packages. Do not install them. Read `package.json` and check for `@scenaro/sdk` and its peer dependencies: `react`, `react-dom`, `livekit-client` and `@livekit/components-react`.

If one is missing, name it, point to https://docs.scenaro.io/install/sdk/ and wait until the developer has added it. `@scenaro/sdk` is Scenaro's own package (MIT, source at https://github.com/scenaro/sdk). This example was written for version 0.4.

Then write the component:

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
        <p key={message.id ?? index}>{message.content}</p>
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

## Other JavaScript

The developer adds `@scenaro/sdk` and `livekit-client` first, as above.

```ts
import { ScenaroSession } from '@scenaro/sdk';
import { RoomEvent, Track, type Room } from 'livekit-client';

const session = new ScenaroSession({ apiUrl: 'https://api.scenaro.io' });
const room = session.room as Room;

// The SDK does not play audio: attach the assistant's voice before the first start.
room.on(RoomEvent.TrackSubscribed, (track) => {
  if (track.kind === Track.Kind.Audio) document.body.appendChild(track.attach());
});
room.on(RoomEvent.TrackUnsubscribed, (track) => {
  track.detach().forEach((element) => element.remove());
});

session.on('message', (message) => console.log(message.role, message.content));
session.on('error', (error) => console.error(error.code, error.message));

export const startAssistant = (publicationId: string) =>
  session.start({ scenario: publicationId });
export const stopAssistant = () => session.end();
```

## Widget script

This tag loads Scenaro's script from `cdn.scenaro.io` on the site. Say so, and add it only once the person agrees.

```html
<script src="https://cdn.scenaro.io/widget.js" data-publication-id="PUBLICATION_ID"></script>
```

Replace `PUBLICATION_ID`. Open the assistant from your own button with `Scenaro.open()` and close it with `Scenaro.close()`.

If the site sends a Content Security Policy, allow these hosts on the page that loads the script:

- `script-src https://cdn.scenaro.io`
- `connect-src https://api.scenaro.io`
- `frame-src https://*.scenaro.io`

## Check the result

1. Build and type-check the project.
2. Open the page, start a session, ask for a product, check that you hear the answer, and end the session.
3. Refuse the microphone once and check that the page explains the problem.
4. Report what you tested and what you could not test. A successful build does not prove that a conversation works.

Documentation: https://docs.scenaro.io/introduction/quickstart/
