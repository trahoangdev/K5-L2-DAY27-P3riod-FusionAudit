"""Exercise both branch B rules without loading any camera images or lab data."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from fusion_checks_l2 import DEFAULTS, RULES


def check(rule, tracks, **settings):
    return RULES[rule]({"seq": "fixture", "tracks": tracks, "th": {**DEFAULTS, **settings}})


def path(*xy):
    return [{"x": x, "y": y, "frame": i} for i, (x, y) in enumerate(xy)]


class TestRules(unittest.TestCase):
    def test_ground_both_directions_and_gaps(self):
        rows = [{"frame": i, "h": 2, "z": -0.8 + dz}
                for i, dz in enumerate([.4, .4, .4, -.4, -.4, -.4, 0, .5, .5, .5, .5])]
        del rows[9]
        flags = check("ground_offset", {3: rows})
        self.assertEqual([(f["frame_from"], f["frame_to"]) for f in flags], [(0, 2), (3, 5)])
        self.assertFalse(check("ground_offset", {3: rows}, ground_tolerance_m=.6))

    def test_reciprocal_jump_once(self):
        tracks = {4: path((0, 0), (8, .1)), 6: path((8, 0), (0, -.1))}
        flags = check("id_swap", tracks)
        self.assertEqual(len(flags), 1)
        self.assertEqual(flags[0]["track_id"], 4)
        self.assertIn("peer=6", flags[0]["value"])
        self.assertFalse(check("id_swap", tracks, swap_radius_m=.05))
        tracks[6][1]["frame"] = 2
        self.assertFalse(check("id_swap", tracks))

    def test_parallel_or_unilateral_jump(self):
        for end in [(16, 0), (8, 0), (0, 3)]:
            self.assertFalse(check("id_swap", {1: path((0, 0), (8, 0)), 2: path((8, 0), end)}))


if __name__ == "__main__":
    unittest.main()
