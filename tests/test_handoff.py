"""Files must preserve every prompt byte and must never replace user data."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def cli(*args, data=b""):
    return subprocess.run([sys.executable, str(ROOT / "shot.py"), *args], input=data,
                          capture_output=True, timeout=30)


class HandoffTests(unittest.TestCase):
    def test_single_batch_and_listing(self):
        cases = [
            ("雨夜的台北",), ("--classic", "一隻貓"), ("--example", "night-market", "--json"),
            ("--sign", "出口  B1", "--reference", "scene-style", "雨中兩位旅客"),
            ("--list",), ("--list", "--json"), ("--batch", str(ROOT / "examples/requests.jsonl")),
        ]
        with tempfile.TemporaryDirectory() as folder:
            for i, args in enumerate(cases):
                target = Path(folder) / f"成果 {i}.txt"
                baseline = cli(*args)
                result = cli(*args, "--output", str(target))
                self.assertEqual(baseline.returncode, 0)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), b"OK")
                self.assertEqual(target.read_bytes(), baseline.stdout.replace(b"\r\n", b"\n"))

    def test_failed_batch_and_existing_destination(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "output"
            row = b'{"scene":"a"}\n'
            args = ("--batch", "-", "--output", str(target))
            result = cli(*args, data=row + b"bad")
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            self.assertFalse(target.exists())
            target.write_bytes(b"keep")
            self.assertEqual(cli(*args, data=row).returncode, 2)
            self.assertEqual(target.read_bytes(), b"keep")
