# GTA PS2 Shot

[繁體中文](README.md) · [Download v2.0.0](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/tag/v2.0.0) · [Install](#install) · [MIT](LICENSE)

Turn a scene or reference photo into **one vertical 3:4 gameplay still** inspired by the PS2 era of *GTA: San Andreas*. Generate an image in a compatible host or export a prompt to use elsewhere.

| Short final | Night market | Last token |
| :---: | :---: | :---: |
| [![A jet over a coastal road](examples/short-final.png)](examples/short-final.png) | [![A scooter in a wet market lane](examples/night-market.png)](examples/night-market.png) | [![A woman feeds a coin into a dryer while a cat watches](examples/wash-cycle.png)](examples/wash-cycle.png) |
| [Chase · sunset](examples/short-final.txt) | [Chase · radar only](examples/night-market.txt) | [Portrait · fluorescent](examples/wash-cycle.txt) |

Each image is an actual 1086 × 1448 generation. Click the captions for the exact prompts. The first is the v1 baseline. The other two use v2.

## Paste into Muse or ChatGPT

Copy this message into a chat. If an installation prompt appears, review the source and contents before confirming.

```text
Install GTA PS2 Shot v2.0.0 from this folder, keep all its files and check that you can find it.
https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/tree/v2.0.0/plugin/skills/gta-ps2-shot
If installation is unavailable, tell me and use the skill in this chat instead.
```

Then try “Use GTA PS2 Shot to draw Taipei on a rainy night.” A short idea, a detailed brief or an attached photo all work.

If the app cannot open GitHub, [download the skill ZIP](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/download/v2.0.0/gta-ps2-shot-skill-v2.0.0.zip) for an app that accepts skill imports. Saving skills and generating images depend on your account and app. Text-only chats return an image prompt.

[All downloads and examples](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/tag/v2.0.0) · [Plugin ZIP](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/download/v2.0.0/gta-ps2-shot-plugin-v2.0.0.zip) · [Standalone offline editor](https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/download/v2.0.0/gta-ps2-shot-studio.html)

## Try it

> @gta-ps2-shot Follow a white scooter down a narrow Taiwanese market lane after rain. Keep the sky dark blue. Add only a small radar at bottom left.

> @gta-ps2-shot Image 1 is a photo of two friends at the station. Borrow only the textures and shading of image 2. Keep their outfits, relative positions, fluorescent lighting and the sign “南京復興”. No extra passengers.

> @gta-ps2-shot Original three-line prompt only. Exactly two yellow taxis wait outside an airport at dusk, viewed from a footbridge. No people.

Your host supplies image generation and editing. A text-only host returns a prompt. For image edits, attach the photos to the editor in the specified order.

## Install

Select the installed skill with `@` in ChatGPT or `$gta-ps2-shot` in Codex CLI or your IDE. For a fresh installation, choose one method.

**GitHub** · Use a Codex CLI with plugin support.

```sh
codex plugin marketplace add nnneeeooo-nnneeeooo/gta-ps2-shot --ref main
codex plugin add gta-ps2-shot@ps2-shots
codex plugin list --marketplace ps2-shots
```

**Local plugin** · From the extracted project root use `codex plugin marketplace add .` in place of the first command. Keep that directory for later updates.

**Standalone skill** · Copy the entire [skill directory](plugin/skills/gta-ps2-shot/) into your project's `.agents/skills/` or your own `~/.agents/skills/`. Keep the folder name and included resources. Avoid duplicate installs.

## Offline studio

Download the repository, open [studio.html](studio.html) in a browser and select **English**. Choose a preset or type a scene. Tune the shot, copy the prompt or export it as text. The gallery shows three static samples. Nothing is uploaded and no API key is needed.

## Offline CLI

Run with Python 3.11 or later. The builder uses the standard library and keeps your input language.

```sh
python shot.py --list
python shot.py --example night-market --light night --weather after-rain --overlay map
python shot.py --example wash-cycle --light interior
python shot.py "Two taxis outside an airport at dusk." --classic
python shot.py "Two commuters at a station." --reference scene-style --sign "南京復興" --keep "Two people" --json
python shot.py --batch examples/requests.jsonl > prompts.jsonl
```

| Option | Values and use |
| --- | --- |
| `--classic` | Keep the [three-line brief](plugin/skills/gta-ps2-shot/assets/classic.txt). Put all directions in the scene. |
| `--camera` | auto, follow, chase, first-person, fixed, portrait, passenger, overhead |
| `--light` | scene, dawn, noon, sunset, blue-hour, night, interior |
| `--weather` | scene, clear, rain, after-rain, fog, dust |
| `--overlay` | off, map, on, full. The v1 `--hud` flag still means `--overlay on`. |
| `--capture` | clean, composite, crt |
| `--reference` | none, restyle, identity, scene-style, subject-scene. See [photo roles](plugin/skills/gta-ps2-shot/references/photos.md). |
| `--sign`, `--keep`, `--exclude` | Specify exact in-world lettering, invariants and exclusions independently of the HUD. |
| `--json`, `--batch` | Print one structured object or process a [JSON Lines file](examples/requests.jsonl). A bad row reports its line and stops the batch before printing any results. |

Use the default light and weather if the scene already specifies them. The preview and CLI only construct text. Supply any images in your editor according to the `reference_count` field. Use `-` for UTF-8 stdin with external input. See the [CLI guide](plugin/skills/gta-ps2-shot/references/cli.md) and [shot guide](plugin/skills/gta-ps2-shot/references/direction.md).

## Development

```sh
python -m unittest discover -s tests -v
python tools/studio.py --check
node tests/studio.mjs
python tools/package.py
python tools/studio.py --standalone
```

Only the parity test uses Node.js. The last two commands create a standalone skill, a plugin, SHA256SUMS for both archives and a self-contained studio with embedded images in `dist/`. See [contributing](CONTRIBUTING.md), [source notes](docs/research.md) and [evaluation cases](examples/evaluation.md). Text tests do not guarantee image quality.

Independent project under the [MIT license](LICENSE). All example images are AI generations. No extracted game assets are included. This project has no affiliation with Rockstar Games, Take-Two Interactive or Sony Interactive Entertainment. All trademarks belong to their respective owners.
