import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import gen_fnpack as G


class FluxDownIndexTests(unittest.TestCase):
    def test_fluxdown_spec_is_x86_only_and_selects_x64_fpk(self):
        spec = G.app_spec("fluxdown")
        self.assertEqual(spec["platform"], ["x86"])
        rel = {
            "tag_name": "v0.6.9",
            "assets": [
                {"name": "FluxDown-Server-0.6.9-fnos-arm64.fpk", "size": 20,
                 "digest": "sha256:" + "b" * 64,
                 "browser_download_url": "https://example.test/arm.fpk"},
                {"name": "FluxDown-Server-0.6.9-fnos-x64.fpk", "size": 10,
                 "digest": "sha256:" + "a" * 64,
                 "browser_download_url": "https://example.test/x86.fpk"},
            ],
        }
        picked = G.pick_packages(spec, rel)
        self.assertEqual(set(picked), {"x86"})
        self.assertEqual(picked["x86"]["size"], 10)
        self.assertTrue(picked["x86"]["download_url"].endswith("x86.fpk"))

    def test_fluxdown_index_metadata_is_valid(self):
        spec = G.app_spec("fluxdown")
        rel = {
            "version": "0.6.9",
            "changelog": "release notes",
            "updated_at": "2026-11-27T00:43:12Z",
            "packages": {"x86": {"download_url": "https://example.test/x86.fpk",
                                   "sha256": "a" * 64, "size": 10}},
        }
        doc = G.build([(spec, [rel])], "JaxSupero")
        errs, _ = G.validate(doc)
        self.assertEqual(errs, [])
        app = doc["apps"]["fluxdown"]
        self.assertEqual(app["platform"], ["x86"])
        self.assertEqual(app["service_port"], "17800")
        self.assertEqual(app["run_as"], "package")
        self.assertEqual(set(app["releases"]["0.6.9"]["packages"]), {"x86"})


if __name__ == "__main__":
    unittest.main()
