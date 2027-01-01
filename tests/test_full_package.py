"""A shared link must deliver the repository and a functioning outer skill."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from full_package import CHECKS, NAME, PREFIX, bundle, sources, verify  # noqa: E402


class FullPackageTests(unittest.TestCase):
    def test_default_link(self):
        url = "https://github.com/nnneeeooo-nnneeeooo/gta-ps2-shot/releases/latest/download/gta-ps2-shot.zip"
        for doc in ("README.md", "README.en.md", "INSTALL.md"):
            self.assertIn(url, (ROOT / doc).read_text(encoding="utf-8")[:400])
        entry = (ROOT / PREFIX / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("/gta-ps2-shot.zip)", entry)

    @unittest.skipUnless((ROOT / ".git").exists(), "The full build uses a Git checkout")
    def test_portable_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            archive = Path(tmp) / "gta-ps2-shot.zip"
            files = sources()
            bundle(files, archive)
            tracked = set(subprocess.check_output(
                ["git", "ls-files"], cwd=ROOT, text=True).splitlines())
            self.assertEqual(tracked, set(files))
            expected = tracked | {p[len(PREFIX):] for p in tracked if p.startswith(PREFIX)} | {CHECKS}
            with ZipFile(archive) as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(sorted(z.namelist()), sorted(f"{NAME}/{p}" for p in expected))
                for p in tracked:
                    self.assertEqual(z.read(f"{NAME}/{p}"), (ROOT / p).read_bytes(), p)
                z.extractall(tmp)
            root = Path(tmp) / NAME
            self.assertEqual(verify(root), len(expected) - 1)
            for p in tracked:
                if p.startswith(PREFIX):
                    self.assertEqual((root / p).read_bytes(), (root / p[len(PREFIX):]).read_bytes())
            out = subprocess.check_output([sys.executable, str(root / "scripts/build_prompt.py"),
                                           "--example", "night-market"], cwd=tmp)
            self.assertIn(b"Taiwanese night market", out)
            (root / "assets/scenes.json").unlink()
            (root / "examples/night-market.png").write_bytes(b"broken")
            with self.assertRaisesRegex(ValueError, "scenes.json.*night-market.png"):
                verify(root)


if __name__ == "__main__":
    unittest.main()
