"""Check structured inputs, failure atomicity, presets, reference roles and real outputs."""

import itertools
import json
from pathlib import Path
import struct
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugin/skills/gta-ps2-shot"
sys.path.insert(0, str(SKILL / "scripts"))
from build_prompt import GROUP, batch, compose, read_object  # noqa: E402


class DirectedTests(unittest.TestCase):
    def test_all_dimensions_in_isolation(self):
        options = read_object("options.json")
        self.assertEqual(set(GROUP.values()), set(options))
        for field, group in GROUP.items():
            for name, phrase in options[group].items():
                with self.subTest(key=field, value=name):
                    result = compose({"scene": "Street corner.", field: name})
                    self.assertEqual(result[field], name)
                    if phrase:
                        self.assertIn(phrase, result["prompt"])
                    self.assertNotRegex(result["prompt"], r"\{[a-z]+\}")

    def test_camera_overlay_capture_matrix(self):
        opts = read_object("options.json")
        keys = ["cameras", "overlays", "captures"]
        for camera, overlay, capture in itertools.product(*(opts[k] for k in keys)):
            payload = compose(dict(camera=camera, overlay=overlay, capture=capture, scene="Test"))
            self.assertEqual(payload["hud"], overlay != "off")
            for key, chosen in zip(keys, (camera, overlay, capture)):
                for variant, phrase in opts[key].items():
                    self.assertEqual(phrase in payload["prompt"], variant == chosen)

    def test_two_image_order_changes_meaning(self):
        settings = {"scene": "A passenger on a bus."}
        result = compose({**settings, "reference": "subject-scene"})
        self.assertIn("image 1 for the subject", result["prompt"])
        self.assertIn("image 2", result["prompt"])
        self.assertEqual(result["reference_count"], 2)
        other = compose({**settings, "reference": "scene-style"})
        self.assertIn("image 2 only", other["prompt"])
        self.assertNotEqual(other["prompt"], result["prompt"])
        for key, count in (("identity", 1), ("restyle", 1), ("none", 0)):
            self.assertEqual(compose({**settings, "reference": key})["reference_count"], count)

    def test_text_is_literal_in_world(self):
        text = '南京復興  B1 "EXIT" {scene}'
        main = compose(dict(scene="A station.", sign=text, overlay="off", keep="Two people",
                            exclude="Additional passengers"))["prompt"]
        self.assertEqual(main.count(json.dumps(text, ensure_ascii=False)), 1)
        self.assertIn("SIGN:", main)
        self.assertIn("No HUD", main)
        self.assertIn("KEEP: Two people\nEXCLUDE: Additional passengers", main)

    def test_map_and_cold_night_do_not_force_sunset_or_clock(self):
        prompt = compose(dict(scene="A bus stop.", light="night", overlay="map",
                              weather="after-rain"))["prompt"]
        self.assertIn("No falling rain", prompt)
        self.assertIn("only a small circular", prompt)
        for unwanted in ("sunset", "clock", "money", "health bar", "saturated lighting"):
            self.assertNotIn(unwanted, prompt)

    def test_batch_examples_match_generation_inputs(self):
        results = [json.loads(line) for line in batch(
            (ROOT / "examples/requests.jsonl").read_text(encoding="utf-8")
        ).splitlines()]
        self.assertEqual(len(results), 5)
        for item, key in zip(results, ("night-market", "wash-cycle")):
            actual = ROOT / f"examples/{key}.txt"
            self.assertEqual(item["prompt"] + "\n", actual.read_text(encoding="utf-8"))
            with (ROOT / f"examples/{key}.png").open("rb") as stream:
                data = stream.read(24)
            self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
            width, height = struct.unpack(">II", data[16:24])
            self.assertEqual(width * 4, height * 3)
        self.assertEqual(results[-1]["mode"], "classic")

    def test_batch_rejects_bad_records(self):
        for data in ("", "   ", "[]", "null", '{"scene":"a","scene":"b"}',
                     '{"scene":1}', '{"example":"missing"}', '{"scene":"empty","bad":1}'):
            with self.subTest(data=data), self.assertRaises(ValueError):
                batch(data)

    def test_schema_refuses_ambiguous_input(self):
        for invalid in (dict(overlay="off", hud=True), dict(reference=None), dict(keep="\n"),
                        dict(sign="a\nb"), dict(exclude=7), dict(classic=1),
                        dict(light=[]), dict(weather="snow"), dict(classic=True, keep="A"),
                        dict(example="ridge"), dict(capture=""), dict(hud="yes")):
            with self.subTest(case=invalid), self.assertRaises(ValueError):
                compose(dict(scene="Road.", **invalid))

    def test_batch_stdin_is_atomic_and_numbered(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "shot.py"), "--batch", "-"],
            input=b'{"scene":"First"}\n\n{"camera":"invalid"}\n',
            capture_output=True, timeout=15,
        )
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"line 3:", result.stderr)

    def test_batch_preserves_order_bom_and_scene_braces(self):
        payload = '\ufeff{"scene":"街道 {keep}"}\r\n\n{"example":"ridge","classic":true}'
        result = subprocess.check_output(
            [sys.executable, str(ROOT / "shot.py"), "--batch", "-"],
            input=payload.encode(), timeout=15,
        )
        first, second = [json.loads(line) for line in result.splitlines()]
        self.assertIn("街道 {keep}", first["prompt"])
        self.assertEqual(second["mode"], "classic")

    def test_scene_catalog(self):
        catalog = read_object("scenes.json")
        self.assertGreaterEqual(len(catalog), 25)
        self.assertEqual(len({scene["scene"] for scene in catalog.values()}), len(catalog))
        for key, scene in catalog.items():
            with self.subTest(key=key):
                self.assertTrue(scene["en"] and scene["title"])
                self.assertRegex(key, r"^[a-z]+(-[a-z]+)*$")
                self.assertIn(scene["scene"], compose(dict(example=key))["prompt"])
                self.assertEqual(len(compose(dict(example=key, classic=True))["prompt"].splitlines()), 3)


if __name__ == "__main__":
    unittest.main()
