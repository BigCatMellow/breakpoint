import tempfile
import unittest
from pathlib import Path
from scan import scan


class ScanTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()

    def put(self, name, data=b"fixture"):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def test_candidate(self):
        p = self.put("A/Extracted/DataPC_patch_01.forge/2_-_Thing.data")
        before = p.read_bytes()
        report = scan([self.root / "A"])
        self.assertEqual(report["status"], "candidates_only")
        self.assertFalse(report["deployment_verified"])
        self.assertEqual(p.read_bytes(), before)
        self.assertEqual(report["packages"][0]["files"][0]["name_hint"], "thing")

    def test_same_name_different_ordinals_case(self):
        self.put("A/DataPC_patch_01.forge/1_-_Thing.data", b"a")
        self.put("B/DATAPC_PATCH_01.FORGE/9_-_THING.DATA", b"b")
        report = scan([self.root / "A", self.root / "B"])
        self.assertEqual(report["status"], "review_required")
        self.assertFalse(report["possible_name_collisions"][0]["same_bytes"])

    def test_identical_still_requires_review(self):
        self.put("A/DataPC_patch_01.forge/1_-_Thing.data")
        self.put("A/variant/DataPC_patch_01.forge/2_-_thing.data")
        report = scan([self.root / "A"])
        self.assertTrue(report["possible_name_collisions"][0]["same_bytes"])
        self.assertEqual(report["status"], "review_required")

    def test_no_cross_archive_name_collision(self):
        self.put("A/DataPC_patch_01.forge/1_-_Thing.data")
        self.put("A/DataPC_extra_patch_01.forge/1_-_Thing.data")
        self.assertFalse(scan([self.root / "A"])["possible_name_collisions"])

    def test_unhandled_payloads_visible(self):
        for path in ("DataPC_patch_01.forge/1_-_nested/2_-_item.data",
                     "DataPC_extra_patch_01.forge", "x.grbmod", "x.7z", "x.dll", "x.bin"):
            self.put("A/" + path)
        kinds = {x["reason"] for x in scan([self.root / "A"])["issues"]}
        self.assertEqual(kinds, {"nested_or_other_forge_payload", "whole_forge", "grbmod_package",
                                 "archive_not_extracted", "binary_manual_review", "unrecognized",
                                 "no_atk_entry_candidates"})

    def test_links_are_not_followed(self):
        self.put("outside/secret.data")
        mod = self.root / "A"
        mod.mkdir()
        try:
            (mod / "link").symlink_to(self.root / "outside", target_is_directory=True)
        except OSError:
            self.skipTest("symlink permission unavailable")
        report = scan([mod])
        self.assertEqual([f["kind"] for f in report["packages"][0]["files"]], ["linked_path"])
        with self.assertRaises(ValueError):
            scan([mod / "link"])

    def test_overlap_rejected(self):
        self.put("A/child/readme.txt")
        with self.assertRaises(ValueError):
            scan([self.root / "A", self.root / "A/child"])


if __name__ == "__main__":
    unittest.main()
