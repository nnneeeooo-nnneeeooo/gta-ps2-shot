"""Check the portable skill, marketplace, documentation and zipped releases."""

import hashlib
import json
import re
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from package import FILES, NAME, PLUGIN, SKILL, build  # noqa: E402


class RepositoryTests(unittest.TestCase):
    def test_muse_discovery_metadata(self):
        fields = dict(line.split(": ", 1) for line in
                      (SKILL / "skill.yaml").read_text(encoding="utf-8").splitlines())
        self.assertEqual(fields["name"], NAME)
        self.assertEqual(json.loads(fields["title"]), "GTA PS2 Shot")
        self.assertIn("PS2", json.loads(fields["description"]))
        self.assertEqual(fields["include_in_prompt"], "false")
        self.assertIn("skill.yaml", FILES)

    def test_frontmatter_and_interface(self):
        md = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        front = md.split("---\n", 2)[1]
        values = dict(line.split(": ", 1) for line in front.splitlines())
        self.assertEqual(set(values), {"name", "description"})
        self.assertEqual(values["name"], SKILL.name)
        self.assertRegex(NAME, r"^[a-z0-9]+(-[a-z0-9]+)*$")
        self.assertTrue(1 <= len(json.loads(values["description"])) <= 1024)
        ui = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn("$" + NAME, ui)
        self.assertNotIn("TODO", md + ui)

    def test_marketplace_resolves_to_plugin(self):
        meta = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["name"], "ps2-shots")
        entry, = meta["plugins"]
        self.assertEqual(entry["source"]["source"], "local")
        directory = ROOT / entry["source"]["path"]
        self.assertEqual(directory, PLUGIN)
        plugin = json.loads((directory / "plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(entry["name"], plugin["name"])
        self.assertEqual(plugin["name"], NAME)
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (SKILL / "LICENSE").read_bytes())

    def test_document_links(self):
        for path in ROOT.rglob("*.md"):
            if set(path.relative_to(ROOT).parts) & {".venv", ".git", "dist"}:
                continue
            text = path.read_text(encoding="utf-8")
            for href in re.findall(r'\]\(([^) ]+)\)|src="([^"]+)"', text):
                target = (href[0] or href[1]).split("#", 1)[0]
                if not target or "://" in target:
                    continue
                resolved = (path.parent / target).resolve()
                with self.subTest(path=path, href=target):
                    self.assertTrue(resolved.is_relative_to(ROOT))
                    self.assertTrue(resolved.exists())

    def test_actual_preview_ratio(self):
        with (ROOT / "examples/short-final.png").open("rb") as file:
            header = file.read(24)
        self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack(">II", header[16:24])
        self.assertGreater(width, 0)
        self.assertEqual(width * 4, height * 3)

    def test_release_has_all_runtime_resources(self):
        resources = {item.relative_to(SKILL).as_posix() for item in SKILL.rglob("*")
                     if item.is_file() and "__pycache__" not in item.parts
                     and not item.name.startswith(".") and not item.name.endswith("~")}
        self.assertEqual(set(FILES), resources)

    def test_packaged_files_run_independently(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            manifest = build(output)
            self.assertEqual(manifest, build(output))
            self.assertEqual(len(manifest), 2)
            for line in manifest:
                checksum, filename = line.strip().split("  ")
                package = output / filename
                self.assertEqual(hashlib.sha256(package.read_bytes()).hexdigest(), checksum)
                standalone = "-skill-" in filename
                prefix = NAME if standalone else f"skills/{NAME}"
                expected = {f"{prefix}/{path}" for path in FILES}
                if not standalone:
                    expected.update({"plugin.json", "LICENSE"})
                folder = output / package.stem
                with ZipFile(package) as archive:
                    self.assertIsNone(archive.testzip())
                    self.assertEqual(set(archive.namelist()), expected)
                    for resource in FILES:
                        self.assertEqual(archive.read(f"{prefix}/{resource}"),
                                         (SKILL / resource).read_bytes())
                    archive.extractall(folder)
                script = folder / prefix / "scripts/build_prompt.py"
                out = subprocess.check_output(
                    [sys.executable, str(script), "--example", "night-market"],
                    cwd=output, timeout=15,
                )
                self.assertIn(b"Taiwanese night market", out)


if __name__ == "__main__":
    unittest.main()
