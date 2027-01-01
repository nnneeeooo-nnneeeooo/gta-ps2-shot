# Contributing

Use the [skill folder](plugin/skills/gta-ps2-shot/) as the source of truth. The root command runs the same builder as the installed skill.

1. Make a focused change. For a new preset, add a short unique ID, a Traditional Chinese title, an English title, one scene and a valid camera key to [scenes.json](plugin/skills/gta-ps2-shot/assets/scenes.json).
2. Keep classic mode faithful to the three-line brief. Check that a camera or overlay change preserves the user's scene and the portrait frame.
3. Add a regression case for behavior changes. If you add a runtime file, include it in the explicit list in [the packager](tools/package.py). Keep local secrets, screenshots of commercial games and ripped game assets out of the project.
4. Run the commands below from the root. Attach a minimal input and the observed result to your pull request. The [manual checks](examples/evaluation.md) cover behavior beyond string comparisons.

```sh
python tools/studio.py
python -m unittest discover -s tests -v
node tests/studio.mjs
python tools/package.py
```

The CLI and Python tests use the standard library. The studio parity test also needs Node.js. Regenerate the embedded catalog after changing a prompt, preset or option. Keep the option labels in studio.html in the same order as the option keys. Keep files UTF-8 with LF line endings. For user-visible changes, update the [Traditional Chinese](README.md) and [English](README.en.md) guides. Only include material that you can distribute under the [MIT license](LICENSE).
