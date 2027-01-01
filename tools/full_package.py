"""Build a portable skill containing the whole staged Git tree, or verify an unpacked copy."""
import argparse
import hashlib
import subprocess
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZipInfo, ZIP_STORED

ROOT = Path(__file__).resolve().parents[1]
NAME = "gta-ps2-shot"
PREFIX = f"plugin/skills/{NAME}/"
CHECKS = "BUNDLE.sha256"


def sources():
    """Use the Git index, never a directory walk that could publish local files."""
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT)

    if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != ROOT:
        raise ValueError("Build from the project Git root")
    files = {}
    for record in git("ls-files", "--stage", "-z").split(b"\0"):
        if not record:
            continue
        metadata, path = record.decode().split("\t", 1)
        mode, oid, stage = metadata.split()
        if stage != "0" or mode not in ("100644", "100755") or any(c in path for c in "\r\n\\"):
            raise ValueError(f"Unsupported Git entry: {path!r}")
        files[path] = (int(mode, 8), git("cat-file", "blob", oid))
    return files


def bundle(files, target):
    entries = dict(files)
    for path, value in files.items():
        if path.startswith(PREFIX):
            short = path[len(PREFIX):]
            if short in entries and entries[short] != value:
                raise ValueError(f"Root path conflict: {short}")
            entries[short] = value
    if CHECKS in entries or "SKILL.md" not in entries:
        raise ValueError("Unexpected project layout")
    listing = "".join(f"{hashlib.sha256(data).hexdigest()}  {path}\n"
                      for path, (_, data) in sorted(entries.items()))
    entries[CHECKS] = (0o100644, listing.encode())
    target.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(target, "w") as out:
        for path, (mode, data) in sorted(entries.items()):
            info = ZipInfo(f"{NAME}/{path}", date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = mode << 16
            out.writestr(info, data, compress_type=ZIP_STORED)


def verify(root):
    root = root.resolve()
    seen, failures = set(), []
    for line in (root / CHECKS).read_text(encoding="utf-8").splitlines():
        digest, path = line.split("  ", 1)
        part = PurePosixPath(path)
        file = root / path
        if (path in seen or part.is_absolute() or ".." in part.parts
                or "\\" in path or file.resolve() != file or not file.is_file()
                or hashlib.sha256(file.read_bytes()).hexdigest() != digest):
            failures.append(path)
        seen.add(path)
    for required in ("SKILL.md", "skill.yaml", "assets/scenes.json", "scripts/build_prompt.py",
                     PREFIX + "SKILL.md", "studio.html", ".agents/plugins/marketplace.json",
                     "plugin/plugin.json", ".github/workflows/checks.yml", "README.md"):
        if required not in seen:
            failures.append(required)
    if failures:
        raise ValueError("Incomplete or changed files: " + ", ".join(failures))
    return len(seen)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verify", action="store_true", help="Check a fully unpacked release offline")
    if cli.parse_args().verify:
        print(f"Verified {verify(ROOT)} files")
    else:
        source = sources()
        output = ROOT / "dist" / f"{NAME}.zip"
        bundle(source, output)
        print(f"{output.name} includes all {len(source)} tracked files")
