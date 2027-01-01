#!/usr/bin/env python3
"""Keep the offline studio in step with the skill. Optional single-file export."""

import argparse
import base64
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "plugin/skills/gta-ps2-shot/assets"
HTML = ROOT / "studio.html"
START = '<script id="library" type="application/json">'
END = "</script>"


def library(inline=False):
    records = {}
    for key in ("scenes", "options"):
        records[key] = json.loads((ASSETS / f"{key}.json").read_text(encoding="utf-8"))
    for key in ("prompt", "classic"):
        records[key] = (ASSETS / f"{key}.txt").read_text(encoding="utf-8").strip()
    records["covers"] = {}
    for key in ("short-final", "night-market", "wash-cycle"):
        path = ROOT / f"examples/{key}.png"
        uri = path.relative_to(ROOT).as_posix()
        if inline:
            uri = "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")
        records["covers"][key] = uri
    return json.dumps(records, ensure_ascii=False, indent=2).replace("<", r"\u003c")


def render(inline=False):
    before, remainder = HTML.read_text(encoding="utf-8").split(START)
    _, after = remainder.split(END, 1)
    return before + START + "\n" + library(inline) + "\n" + END + after


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--check", action="store_true")
    options.add_argument("--standalone", action="store_true")
    args = parser.parse_args()
    content = render(args.standalone)
    if args.check:
        if content != HTML.read_text(encoding="utf-8"):
            parser.error("Run python tools/studio.py to refresh the embedded catalog")
        return
    destination = ROOT / "dist/gta-ps2-shot-studio.html" if args.standalone else HTML
    destination.parent.mkdir(exist_ok=True)
    destination.write_text(content, encoding="utf-8", newline="\n")
    print(destination.name)


if __name__ == "__main__":
    main()
