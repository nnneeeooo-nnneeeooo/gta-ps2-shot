"""Compare two trusted local checkouts. Optional token counts require tiktoken."""
import argparse
import importlib.util
import itertools
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parents[1]
SKILL = Path("plugin/skills/gta-ps2-shot")


def builder(root):
    path = root / SKILL / "scripts/build_prompt.py"
    spec = importlib.util.spec_from_file_location("builder", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def compare(old, new):
    previous, current = builder(old), builder(new)
    options = previous.read_object("options.json")
    scenes = list(previous.read_object("scenes.json"))
    fields = previous.GROUP
    count = 0

    def check(request):
        a = previous.compose(request)
        b = current.compose(request)
        if json.dumps(a, ensure_ascii=False) != json.dumps(b, ensure_ascii=False):
            raise SystemExit(f"Mismatch for {request!r}")

    for values in itertools.product(*(options[g] for g in fields.values())):
        check(dict(zip(fields, values), example=scenes[count % len(scenes)],
                   keep="兩位乘客", sign="南京復興  B1", exclude="New signs"))
        count += 1
    for key in scenes:
        check(dict(example=key, classic=True))
    print(f"Identical records: {count} option combinations + {len(scenes)} classic presets")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path, help="Reviewed v2.1.0 repository root")
    parser.add_argument("--tokens", action="store_true", help="Count text with o200k_base")
    args = parser.parse_args()
    old = args.previous.resolve()
    compare(old, HERE)

    def run(root, *params):
        return subprocess.check_output([sys.executable, "shot.py", *params],
                                       cwd=root).replace(b"\r\n", b"\n")

    def report(name, a, b):
        print(f"{name} (UTF-8 bytes): {len(a)} -> {len(b)}")
        if args.tokens:
            import tiktoken
            enc = tiktoken.get_encoding("o200k_base")
            print("  tokens:", len(enc.encode_ordinary(a.decode())), "->",
                  len(enc.encode_ordinary(b.decode())))

    report("SKILL.md", (old / SKILL / "SKILL.md").read_bytes(),
           (HERE / SKILL / "SKILL.md").read_bytes())
    cases = [("scene", "雨夜的台北"),
             ("preset", "--example", "night-market", "--weather", "after-rain", "--overlay", "map"),
             ("batch", "--batch", "examples/requests.jsonl")]
    with tempfile.TemporaryDirectory() as folder:
        for name, *params in cases:
            path = Path(folder) / name
            baseline = run(old, *params)
            response = run(HERE, *params, "--output", str(path))
            if baseline != path.read_bytes() or baseline != run(HERE, *params):
                raise SystemExit(f"{name}: content differs")
            report(name + " stdout only", baseline, response)
    print("Image generation, model decisions, subscriptions and billing are not measured.")


if __name__ == "__main__":
    main()
