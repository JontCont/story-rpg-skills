---
name: map-blocking
description: Block top-down rooms, elevators, corridors, camera movement, and character paths for story scenes.
---

# Map Blocking

- Build maps from data on a tile grid so scenes can be revised without
  redrawing the whole image.
- Mark doors, elevator thresholds, light sources, camera limits, and subtitle
  safe areas before character movement.
- Keep paths wide enough for the sprite and shadow; test every turn.
- Use repeated architecture to make spatial changes noticeable: a corridor that
  becomes too long reads as wrong only if the normal layout was established.
- Lighting is part of blocking. Note which areas are safe, cold, dark, or lit
  by a prop such as a flashlight.
