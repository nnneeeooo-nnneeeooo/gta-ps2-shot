#!/usr/bin/env python3
"""Build the skill and plugin archives locally from an explicit list of files."""

import hashlib
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugin"
NAME = "gta-ps2-shot"
SKILL = PLUGIN / "skills" / NAME
FILES = (
    "LICENSE",
    "SKILL.md",
    "skill.yaml",
    "agents/openai.yaml",
    "assets/classic.txt",
    "assets/options.json",
    "assets/prompt.txt",
    "assets/scenes.json",
    "references/direction.md",
    "references/cli.md",
    "references/photos.md",
    "scripts/build_prompt.py",
)


def archive(target, entries):
    """Keep local paths, timestamps, environment files and editor backups out."""
    with ZipFile(target, "w") as out:
        for name, path in sorted(entries.items()):
            if path.resolve() != path or not path.is_file():
                raise ValueError(f"Expected a regular project file at {path}")
            entry = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = (0o100755 if name.endswith(".py") else 0o100644) << 16
            entry.compress_type = ZIP_DEFLATED
            out.writestr(entry, path.read_bytes())


def build(destination):
    manifest = PLUGIN / "plugin.json"
    config = json.loads(manifest.read_text(encoding="utf-8"))
    version = config["version"]
    if config["name"] != NAME or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Check the plugin name and three-part version")
    if (ROOT / "LICENSE").read_bytes() != (SKILL / "LICENSE").read_bytes():
        raise ValueError("Root and skill license files must match")
    skill_files = {f"{NAME}/{item}": SKILL / item for item in FILES}
    plugin_files = {f"skills/{key}": path for key, path in skill_files.items()}
    plugin_files["plugin.json"] = manifest
    plugin_files["LICENSE"] = ROOT / "LICENSE"
    destination.mkdir(parents=True, exist_ok=True)
    summary = []
    for kind, files in (("skill", skill_files), ("plugin", plugin_files)):
        output = destination / f"{NAME}-{kind}-v{version}.zip"
        archive(output, files)
        digest = hashlib.sha256(output.read_bytes()).hexdigest()
        summary.append(f"{digest}  {output.name}\n")
    (destination / "SHA256SUMS").write_bytes("".join(summary).encode("ascii"))
    return summary


if __name__ == "__main__":
    print("".join(build(ROOT / "dist")), end="")
