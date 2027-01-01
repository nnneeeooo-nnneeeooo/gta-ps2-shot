"""Exercise both human-readable and machine-readable output without an image API."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugin/skills/gta-ps2-shot"
sys.path.insert(0, str(SKILL / "scripts"))
from build_prompt import fill, render  # noqa: E402


def cli(*args, data=b"", cwd=None, status=0):
    result = subprocess.run(
        [sys.executable, str(ROOT / "shot.py"), *args],
        input=data, capture_output=True, cwd=cwd, timeout=15,
    )
    if result.returncode != status:
        raise AssertionError((result.returncode, result.stdout, result.stderr))
    if status:
        if result.stdout or b"Traceback" in result.stderr or b"error:" not in result.stderr:
            raise AssertionError((result.stdout, result.stderr))
        return result.stderr.decode("utf-8")
    return result.stdout.decode("utf-8").replace("\r\n", "\n")


class PromptTests(unittest.TestCase):
    def test_core_art_direction(self):
        for classic in (False, True):
            prompt = render("One yellow taxi.", classic=classic)
            for phrase in (
                "ONE vertical 3:4 image", "early-2000s PS2", "open-world gameplay screenshot",
                "GTA: San Andreas", "low-to-medium polygon 3D", "angular", "slightly blurry",
                "subtle pixelation", "retro game shadows", "warm, slightly saturated lighting",
                "photorealism", "modern AAA graphics", "cinematic lighting", "posters", "illustration",
            ):
                with self.subTest(classic=classic, phrase=phrase):
                    self.assertIn(phrase.casefold(), prompt.casefold())
            self.assertEqual(prompt.count("SCENE: One yellow taxi."), 1)
            self.assertNotRegex(prompt, r"\{(scene|camera|overlay)\}")

    def test_classic_three_lines(self):
        text = cli("--classic", "SCENE: 空無一人的球場").splitlines()
        self.assertEqual(len(text), 3)
        self.assertEqual(text[1], "SCENE: 空無一人的球場")
        self.assertNotIn("HUD", "".join(text))

    def test_text_is_inserted_once(self):
        scene = 'A sign says "{camera} $HOME & {overlay} {scene}" — 車站'
        self.assertIn("SCENE: " + scene, render(scene))

    def test_utf8_stdin_and_continuations(self):
        raw = "\ufeff  雨後的基隆\r\n  路燈下有一隻貓。\n".encode()
        self.assertIn("SCENE: 雨後的基隆 路燈下有一隻貓。\n", cli("-", data=raw))

    def test_all_camera_and_hud_combinations(self):
        options = json.loads((SKILL / "assets/options.json").read_text(encoding="utf-8"))
        self.assertEqual(set(options["cameras"]), {
            "auto", "follow", "fixed", "chase", "first-person", "passenger", "portrait", "overhead"
        })
        for key, camera in options["cameras"].items():
            for hud in (False, True):
                with self.subTest(camera=key, hud=hud):
                    prompt = render("A bus.", key, hud)
                    self.assertIn(camera, prompt)
                    self.assertIn(options["overlays"]["on" if hud else "off"], prompt)
                    self.assertNotIn(options["overlays"]["off" if hud else "on"], prompt)

    def test_json_matches_plain_text(self):
        args = ("--camera", "first-person", "--hud", "一輛巴士")
        data = json.loads(cli("--json", *args))
        self.assertEqual(data["prompt"], cli(*args).strip())
        self.assertEqual((data["count"], data["aspect_ratio"]), (1, "3:4"))
        self.assertEqual((data["mode"], data["camera"], data["hud"]), ("directed", "first-person", True))

    def test_classic_example_has_no_implicit_camera(self):
        data = json.loads(cli("--json", "--example", "last-bus", "--classic"))
        self.assertEqual(data["mode"], "classic")
        self.assertIsNone(data["camera"])
        self.assertIsNone(data["hud"])
        self.assertEqual(len(data["prompt"].splitlines()), 3)

    def test_builtin_examples_work_away_from_repo(self):
        with tempfile.TemporaryDirectory() as other:
            scenes = json.loads(cli("--list", "--json", cwd=other))
            listing = cli("--list", cwd=other)
            self.assertGreaterEqual(len(scenes), 6)
            for key, scene in scenes.items():
                with self.subTest(example=key):
                    self.assertIn(key, listing)
                    self.assertIn(scene["title"], listing)
                    data = json.loads(cli("--example", key, "--json", cwd=other))
                    self.assertIn(scene["scene"], data["prompt"])
                    self.assertEqual(data["camera"], scene["camera"])
                    self.assertFalse(data["hud"])

    def test_example_angle_override(self):
        result = json.loads(cli("--example", "short-final", "--camera", "fixed", "--json"))
        self.assertEqual(result["camera"], "fixed")
        self.assertIn("stationary in-world camera", result["prompt"])

    def test_no_placeholders_or_blank_scene(self):
        for scene in ("", "  ", "SCENE:", "{scene}", "[SCENE]", "[打入你想那幅圖片的提示字形容一下圖片的場景]"):
            with self.subTest(scene=scene), self.assertRaises(ValueError):
                render(scene)

    def test_unexpected_template_fields(self):
        with self.assertRaises(ValueError):
            fill("classic.txt", scene="A bus", typo="typo")

    def test_helpful_errors_without_partial_output(self):
        cases = [
            (), ("--example", "missing"), ("--camera", "bad", "a car"), ("--list", "a car"),
            ("--example", "short-final", "a car"), ("--hud", "--classic", "a car"),
            ("--classic", "--camera", "auto", "a car"), ("-",), ("--list", "--example", "a"),
        ]
        for args in cases:
            with self.subTest(args=args):
                cli(*args, status=2)
        cli("-", data=b"\xff", status=2)

    def test_original_v1_cover_retains_original_scene(self):
        recorded = (ROOT / "examples/short-final.txt").read_text(encoding="utf-8")
        self.assertEqual(recorded.splitlines()[1], cli("--example", "short-final").splitlines()[1])
        self.assertTrue(recorded.endswith("Use a portrait 1152 × 1536 canvas for this single still.\n"))


if __name__ == "__main__":
    unittest.main()
