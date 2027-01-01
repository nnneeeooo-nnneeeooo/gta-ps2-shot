#!/usr/bin/env python3
"""Build one 3:4 PS2 gameplay prompt, or validate a JSON Lines batch. Offline."""

import argparse
import json
import sys
from pathlib import Path
from string import Formatter

ASSETS = Path(__file__).resolve().parents[1] / "assets"
DEFAULTS = {
    "camera": "auto", "overlay": "off", "light": "scene", "weather": "scene",
    "capture": "clean", "reference": "none",
}
GROUP = {
    "camera": "cameras", "overlay": "overlays", "light": "lights",
    "weather": "weather", "capture": "captures", "reference": "references",
}
TEXT = ("sign", "keep", "exclude")
REF_COUNT = {"none": 0, "restyle": 1, "identity": 1, "scene-style": 2, "subject-scene": 2}
PLACEHOLDERS = {"{scene}", "[scene]", "[打入你想那幅圖片的提示字形容一下圖片的場景]"}


def read_object(filename):
    data = json.loads((ASSETS / filename).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not data:
        raise ValueError(f"{filename} must contain a non-empty JSON object")
    return data


def fill(filename, **values):
    """Interpolate each plain, validated slot once. Never evaluate user text."""
    template = (ASSETS / filename).read_text(encoding="utf-8").strip()
    keys = []
    for _, key, spec, conv in Formatter().parse(template):
        if key is not None:
            if spec or conv:
                raise ValueError(f"{filename} requires plain fields")
            keys.append(key)
    if sorted(keys) != sorted(values):
        raise ValueError(f"{filename} must contain each field once: {', '.join(values)}")
    return template.format(**values)


def normalized(value, field):
    if not isinstance(value, str):
        raise ValueError(f"{field} must be text")
    if any(ord(char) < 32 and char not in "\n\t\r" for char in value):
        raise ValueError(f"{field} contains an invalid control character")
    value.encode("utf-8")
    # Exact sign lettering may contain intentional spaces.
    if field == "sign":
        if "\n" in value or "\r" in value or "\t" in value:
            raise ValueError("sign must fit on one line")
        return value.strip()
    return " ".join(value.split())


def compose(request):
    """Accept one structured request. Return a host-neutral result, never an API call."""
    if not isinstance(request, dict):
        raise ValueError("expected one JSON object per line")
    unknown = request.keys() - set(DEFAULTS) - set(TEXT) - {"scene", "example", "classic", "hud"}
    if unknown:
        raise ValueError(f"unknown fields: {', '.join(sorted(unknown))}")
    if ("scene" in request) == ("example" in request):
        raise ValueError("supply exactly one scene or example")
    classic = request.get("classic", False)
    hud = request.get("hud", False)
    if type(classic) is not bool or type(hud) is not bool:
        raise ValueError("classic and hud must be booleans")
    if classic and (hud or request.keys() & (set(DEFAULTS) | set(TEXT))):
        raise ValueError("classic uses the scene alone. Remove direction options")
    if hud and "overlay" in request:
        raise ValueError("choose either --hud or --overlay")

    if "example" in request:
        presets = read_object("scenes.json")
        key = normalized(request["example"], "example")
        if key not in presets:
            raise ValueError("unknown example. Run --list for available IDs")
        preset = presets[key]
    else:
        preset = {"scene": request["scene"], "camera": "auto"}
    scene = normalized(preset["scene"], "scene")
    if scene.casefold().startswith("scene:"):
        scene = scene[6:].strip()
    if not scene or scene.casefold() in PLACEHOLDERS:
        raise ValueError("provide a scene description")

    result = {"count": 1, "aspect_ratio": "3:4", "mode": "classic" if classic else "directed"}
    if classic:
        return {**result, "camera": None, "hud": None, "reference_count": 0,
                "prompt": fill("classic.txt", scene=scene)}

    choice = {**DEFAULTS, "camera": preset["camera"]}
    choice.update({key: request[key] for key in DEFAULTS if key in request})
    if hud:
        choice["overlay"] = "on"
    options = read_object("options.json")
    fragments = {}
    for key, value in choice.items():
        values = options[GROUP[key]]
        if not isinstance(value, str) or value not in values:
            raise ValueError(f"unknown {key}. Choose one of {', '.join(values)}")
        fragments[key] = values[value]
    if fragments["reference"]:
        fragments["reference"] = "REFERENCE: " + fragments["reference"] + "\n"
    lines = []
    for key in TEXT:
        if key not in request:
            continue
        value = normalized(request[key], key)
        if not value:
            raise ValueError(f"{key} cannot be blank")
        if key == "sign":
            quoted = json.dumps(value, ensure_ascii=False)
            lines.append(f"SIGN: Render {quoted} exactly once as physical lettering in the scene. "
                         "Preserve script and spacing. Never display it as a subtitle.")
        else:
            lines.append(f"{key.upper()}: {value}")
    constraints = "".join(line + "\n" for line in lines)
    prompt = fill("prompt.txt", scene=scene, constraints=constraints, **fragments)
    return {**result, **choice, "hud": choice["overlay"] != "off",
            "reference_count": REF_COUNT[choice["reference"]], "prompt": prompt}


def render(scene, camera="auto", hud=False, classic=False, **kwargs):
    """Compatibility helper for callers that only need the prompt string."""
    request = dict(scene=scene, classic=classic, hud=hud, **kwargs)
    if not classic or camera != "auto":
        request["camera"] = camera
    return compose(request)["prompt"]


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"repeated field {key!r}")
        result[key] = value
    return result


def batch(source):
    """Validate all rows before printing. Preserve input order, skip blank lines."""
    results = []
    for number, line in enumerate(source.splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line, object_pairs_hook=unique_pairs)
            result = compose(item)
        except (ValueError, RecursionError) as exc:
            raise ValueError(f"line {number}: {exc}") from exc
        results.append(json.dumps(result, ensure_ascii=False))
    if not results:
        raise ValueError("empty batch")
    return "\n".join(results)


def arguments():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     argument_default=argparse.SUPPRESS)
    parser.add_argument("scene", nargs="?", help="scene in any language, or - for UTF-8 stdin")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--example", metavar="ID", help="choose a preset")
    source.add_argument("--list", action="store_true", help="show all presets")
    source.add_argument("--batch", metavar="FILE", help="JSON Lines input file, or - for stdin")
    parser.add_argument("--classic", action="store_true", help="original three-line prompt")
    parser.add_argument("--hud", action="store_true", help="alias for --overlay on")
    parser.add_argument("--json", action="store_true", help="print metadata with the prompt")
    options = read_object("options.json")
    for key, group in GROUP.items():
        parser.add_argument("--" + key, choices=options[group].keys())
    parser.add_argument("--sign", help="literal in-world lettering")
    parser.add_argument("--keep", help="details or counts to preserve")
    parser.add_argument("--exclude", help="unwanted details")
    return parser


def main(argv=None):
    try:
        parser = arguments()
        request = vars(parser.parse_args(argv))
        as_json = request.pop("json", False)
        if request.pop("list", False):
            if request:
                raise ValueError("--list accepts only --json")
            scenes = read_object("scenes.json")
            if as_json:
                print(json.dumps(scenes, ensure_ascii=False, indent=2))
            else:
                for key, item in scenes.items():
                    print(f"{key:16} {item['camera']:13} {item['title']} / {item['en']}")
            return 0
        if "batch" in request:
            path = request.pop("batch")
            if request or as_json:
                raise ValueError("--batch takes its own options per row and always emits JSON Lines")
            data = sys.stdin.buffer.read() if path == "-" else Path(path).read_bytes()
            print(batch(data.decode("utf-8-sig")))
            return 0
        if request.get("scene") == "-":
            request["scene"] = sys.stdin.buffer.read().decode("utf-8-sig")
        result = compose(request)
        print(json.dumps(result, ensure_ascii=False, indent=2) if as_json else result["prompt"])
        return 0
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    raise SystemExit(main())
