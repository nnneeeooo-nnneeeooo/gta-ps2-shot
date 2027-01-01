#!/usr/bin/env python3
"""Run the skill's offline prompt builder from the repository root."""

from pathlib import Path
from runpy import run_path


if __name__ == "__main__":
    cli = Path(__file__).resolve().parent / "plugin/skills/gta-ps2-shot/scripts/build_prompt.py"
    run_path(str(cli), run_name="__main__")
