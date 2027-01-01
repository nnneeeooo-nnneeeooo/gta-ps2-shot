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

## Direct file handoff

Add `--output FILE` to any command to save exactly its normal output in a new UTF-8 file. Success prints only `OK`. Pass the reviewed file to a compatible tool or attach it to the response. If a renderer needs text, omit the flag and use the complete prompt instead. The builder never calls an image API.

For a ready JSONL input, run `python3 scripts/build_prompt.py --batch requests.jsonl --output prompts.jsonl` once. Do not paste the input or output back into the chat unless requested. Use a new destination. Existing files are never overwritten. Validation errors leave no new file.

Options include `--camera` auto/follow/chase/first-person/fixed/portrait/passenger/overhead, `--overlay` off/map/on/full, `--light` scene/dawn/noon/sunset/blue-hour/night/interior, `--weather` scene/clear/rain/after-rain/fog/dust, `--capture` clean/composite/crt, `--reference` none/restyle/identity/scene-style/subject-scene, `--sign`, `--keep`, `--exclude` and `--classic`. Use scene defaults for timing or weather already specified. Preserve non-English proper names and sign spacing.
