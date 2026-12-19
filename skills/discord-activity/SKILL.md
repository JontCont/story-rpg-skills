---
name: discord-activity
description: Embed a web story-scene RPG as a Discord Activity using the Embedded App SDK and URL mappings.
---

# Discord Activity

- Discord embedding uses Activities: a hosted HTTPS web app in an iframe with
  the Embedded App SDK. Do not paste arbitrary iframes into a channel.
- Configure URL mappings through Discord's proxy for the app and any APIs or
  asset hosts it must reach.
- Keep client secrets on a backend only. Never commit real application secrets,
  bot tokens, or private identifiers to a public repository; use placeholders
  in examples and environment variables at runtime.
- Unverified Activities have tester and small-server limits. Plan a small test
  server or DM test before expecting a large community launch; wider release
  requires Discord verification.
- Test narrow mobile sizes, autoplay restrictions for audio, and tap-to-advance
  inside the Activity frame, not only in a desktop browser.
