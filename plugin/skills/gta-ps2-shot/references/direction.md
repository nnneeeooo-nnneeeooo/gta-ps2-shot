# Scene direction

**Preserve the user's place, time, weather, action, number of subjects, exclusions and any chosen viewpoint.** A scene set in Taipei should still feel like Taipei. The era describes the renderer. It does not move the action to California or replace a requested modern object.

## Camera decisions

| Scene | Key | What to keep in frame |
| --- | --- | --- |
| Person moving on foot | `follow` | Shoes, ground shadow, clear walking path. |
| Active car, bike or scooter | `chase` | Rear silhouette, tires on the road and a readable turn. |
| Through someone's eyes | `first-person` | A near edge such as a dashboard or railing only when justified. |
| Empty place or stationary viewpoint | `fixed` | One near object to establish scale. No invented hero. |
| A custom angle, handheld reference or uncertain case | `auto` | Put the requested angle in the scene. The scene takes priority. |

- Keep the center of interest clear in the narrow frame. Let a lane line, shopfront or row of lamps carry the eye upward.
- Add at most a few concrete cues. For “after rain”, try dark patches of asphalt and blocky reflections below a stall. For fog, let distant buildings disappear in two or three flat layers.
- For cool, overcast or night scenes, keep the stated weather and palette. Put warmth into a small practical light, such as a bus lamp. Avoid forcing a sunset.
- For an uploaded reference, inspect it first. Preserve subject count, identity, colors, spatial relationships and distinctive silhouettes. Rebuild surfaces as simple geometry with painted textures. If the aspect differs, extend plausible surroundings while keeping the subject intact. Avoid flattening a photo under a pixel filter.
- Default to a clean view. If requested, use an original restrained HUD. Honor specific HUD choices, such as a map alone, by adjusting the overlay text.

## Repairs

| Symptom | Concrete change for the next render |
| --- | --- |
| Looks like a remaster | Turn wheel arches into visible facets. Paint door seams and small grilles into one diffuse texture. Remove fine surface reflections. |
| Looks like a loading screen | Put the camera behind the moving subject. Remove outlines, lettering, portrait poses and dramatic lens blur. |
| Looks like 2D pixel art | Ask for solid polygon meshes, consistent perspective and depth. Keep pixel steps at the edges only. |
| Frame feels crowded | Keep one action, one landmark and one path. Remove incidental details before touching required objects. |
| Wrong proportions | Request 3:4 by width and height in the generator's aspect control when present. Keep the focal subject inside the central area. |

For complete scene examples, read [the example data](../assets/scenes.json). Use them as composition studies. Do not add their cars, aircraft or characters to unrelated scenes.

## Special shots

Use `portrait` for a close interaction without losing the setting, `passenger` for a cabin view across to a driver, and `overhead` for a bridge, staircase or balcony. If the requested angle is more specific than a preset, use `auto` and describe the angle directly.

Separate the virtual renderer from the display signal. Start with clean output. Switch to `composite` for mild color bleed or `crt` for soft line structure only when requested. Keep both subtle. Heavy noise will not repair a smooth modern mesh.

## Interface choices

- `off` keeps the frame free of game UI. Interior displays and sign lettering remain part of the world.
- `map` places a small inset radar alone. Align roads and direction with the scene. Move it only if the user specifies another corner.
- `on` pairs a radar with a short status bar.
- `full` adds a clock and a cash counter. Keep numbers grouped and avoid overlap with the subject. Customize the exact values only on request.
