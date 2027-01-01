"""Validate the static studio, including the offline single-file export."""

from pathlib import Path
import json
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import studio  # noqa: E402


class StudioTests(unittest.TestCase):
    def test_embedded_options_match_source(self):
        self.assertEqual(studio.render(), studio.HTML.read_text(encoding="utf-8"))

    def test_offline_export_contains_all_three_images(self):
        payload = json.loads(studio.library(inline=True))
        self.assertEqual(len(payload["covers"]), 3)
        for key, cover in payload["covers"].items():
            self.assertIn(key, payload["scenes"])
            self.assertTrue(cover.startswith("data:image/png;base64,iVBOR"))

    def test_no_remote_assets_or_network_requests(self):
        source = studio.render()
        self.assertNotRegex(source, r'(?:src|href)=["\']https?://|fetch\(|XMLHttpRequest')
        ids = re.findall(r' id="([a-zA-Z-]+)"', source)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn("default-src 'none'", source)
