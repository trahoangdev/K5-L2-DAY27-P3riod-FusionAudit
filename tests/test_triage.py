"""Check the numeric comparison view without using camera data."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ket-qua" / "tinh-nang"))
from fusion_triage import boundary_pair, comparison


class TriageTests(unittest.TestCase):
    def test_compare_entry_or_exit(self):
        self.assertEqual(boundary_pair(range(20), 8, 19), (7, 8))
        self.assertEqual(boundary_pair(range(20), 0, 9), (9, 10))
        self.assertEqual(boundary_pair(range(20), 2, 7), (1, 2))

    def test_no_invented_frame(self):
        self.assertEqual(boundary_pair(range(20), 0, 19), ())
        self.assertEqual(boundary_pair([0, 1, 4, 5], 4, 5), ())

    def test_pair_preserves_sign_and_missing_group(self):
        rows = {
            ("cam03", 7): [{"moving": False, "px": 5}, {"moving": True, "px": 3}],
            ("cam03", 8): [{"moving": True, "px": 10}],
        }
        flag = {"kind": "calib", "frame_from": 8, "frame_to": 19}
        html = comparison("sequence_01", "cam03", flag, range(20), rows)
        self.assertIn('href="#sequence_01-cam03-7"', html)
        self.assertIn('href="#sequence_01-cam03-8"', html)
        self.assertIn("<td>-2.00</td>", html)
        self.assertIn("<td>—</td><td>10.00</td><td>—</td>", html)
