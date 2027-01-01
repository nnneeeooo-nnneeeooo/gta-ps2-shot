# Reference roles

Inspect each supplied image before doing anything else. Record what is visible instead of assuming missing details. The following labels describe the **order** of the images passed to the editor.

| Option | Inputs | What should survive |
| --- | --- | --- |
| `none` | Text | Use one original scene. |
| `restyle` | One photo | Preserve the people, camera, clothing, position of props, depth and setting. Translate every visible material into the same game renderer. |
| `identity` | Subject photo | Use facial proportions, hair, complexion, body shape, accessories and outfit. Use the new location in the brief. |
| `scene-style` | Scene, then style guide | Get content and perspective from 1. Take only geometry, palette and texture treatment from 2. |
| `subject-scene` | Person, then setting | Place the subject from 1 into the described role in 2. Use perspective, light and contacts from 2. Avoid a second copy of the subject. |

## Lock only what matters

- A couple seated at a counter stays a pair in the same order. Keep each person's hair, eyewear, clothing color and pose tied to their own position. Do not describe them as interchangeable.
- For a vehicle, preserve paint, body profile, wheel count, markings, direction of travel and steering side. Represent grilles and door seams as painted details. Never add rims, engines or spoilers merely for period flavor.
- For an aircraft, keep the correct wing, engine, landing gear and tail arrangement. A jet seen broadside can occlude its far engine. Do not force both engines into view.
- A storefront sign belongs to the building. Use one short, verbatim string with a clear location and enough space. A no-HUD request leaves signage intact.
- With a landscape photo, extend compatible ground and sky to fit portrait unless the user requests a crop. Preserve the whole important object. Avoid duplicating edge subjects or squeezing a car.
- If only the prompt is requested for future uploads, describe the expected order without claiming to have inspected absent photos. If an actual edit depends on a photo that is missing, ask for that photo.

## Follow-up example

User asks for the same image with the rain stopped. Keep the latest successful composition, people, road markings, station sign and UI placement. Remove airborne streaks. Leave dark wet patches and localized reflections. Do not change the camera or introduce sunshine.
