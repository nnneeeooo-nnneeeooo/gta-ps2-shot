# Offline builder

Run from the skill folder with Python 3.11 or later. The builder prints text and never sends an image or request to a service. Use a renderer separately.

```sh
python3 scripts/build_prompt.py --list
python3 scripts/build_prompt.py "An empty arcade after closing." --camera fixed --light night
python3 scripts/build_prompt.py --example night-market --weather after-rain --light night --overlay map
python3 scripts/build_prompt.py "An empty bus at the depot." --classic
python3 scripts/build_prompt.py --reference scene-style --sign "南京復興" --keep "Two people" --exclude "Other passengers" --json "A pair of commuters at the gate."
```

Use `-` for one scene via UTF-8 standard input. Use `--help` to see all allowed options. `--capture` changes the signal treatment without changing geometry. `--hud` is shorthand for `--overlay on`. Do not combine the two. `--classic` accepts only a scene or example with optional JSON output. Keep image references in the editor. The CLI only describes their roles.

## Batch

Pass `--batch FILE` or `--batch -` to read UTF-8 JSON Lines. Supply one object per nonempty line. Each one must have exactly one of `scene` or `example`. Optional keys follow command-line names without leading dashes. Use booleans for `classic` and `hud`. Do not mix batch and single-run options.

```jsonl
{"example":"night-market","light":"night","weather":"after-rain","overlay":"map"}
{"scene":"A quiet hotel lobby.","camera":"fixed","light":"interior"}
{"scene":"A lone taxi at the ferry pier.","classic":true}
```

Output is one JSON object per scene in order. Each object describes a separate single frame. `reference_count` tells the caller how many images to supply to an editor. The entire batch is validated before anything is printed. Invalid input produces a message on standard error and exit status 2.
