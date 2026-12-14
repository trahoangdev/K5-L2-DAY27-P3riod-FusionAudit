import io
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_reviews import before_holdout, plan_view, review


class ReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        self.log = self.out / "audit_log.csv"
        self.header = (ROOT / "templates/audit_log.csv").read_text().strip() + "\n"
        self.visit = "sequence_01,8,4,cam03,P1,calib_step,offset\n"
        self.log.write_text(self.header + self.visit)
        flags = (ROOT / "templates/flags.csv").read_text().strip() + "\n"
        for n in range(1, 5):
            (self.out / f"flags_{n:02}.csv").write_text(flags)
        self.flags = self.out / "flags_01.csv"
        self.flags.write_text(flags + "sequence_01,calib,cam03,,8,19,calib_step,1 deg,yes,no\n")

    def check(self):
        output = io.StringIO()
        before = {p: p.read_bytes() for p in self.out.iterdir()}
        with redirect_stdout(output):
            issues = review(self.out)
        self.assertEqual(before, {p: p.read_bytes() for p in self.out.iterdir()})
        return issues, output.getvalue()

    def test_camera_flag_false_positive(self):
        issues, output = self.check()
        self.assertEqual(issues, [])
        self.assertIn("precision 0/1", output)

    def test_view_budget_counts_images_not_flags(self):
        self.log.write_text(self.header + "".join(
            f"sequence_03,{f},2,cam01,P3,yaw_flip,observed\n" for f in (5, 6, 9)))
        before = self.log.read_bytes()
        with redirect_stdout(io.StringIO()):
            self.assertFalse(plan_view(self.out, "sequence_03", "cam01", "09", "2"))
            self.assertFalse(plan_view(self.out, "sequence_03", "cam01", "09", "4"))
            for cam, frame in (("cam01", "10"), ("cam03", "9")):
                issues = plan_view(self.out, "sequence_03", cam, frame, "02")
                self.assertIn("4/3", issues[0])
            self.assertFalse(plan_view(self.out, "sequence_04", "cam01", "10", "2"))
        self.assertEqual(before, self.log.read_bytes())

    def test_sequence_and_group_budgets_are_independent(self):
        self.log.write_text(self.header + "".join(
            f"sequence_0{s},{f},{f},cam01,P1,check,observed\n"
            for s in (1, 2, 3) for f in range(10)))
        with redirect_stdout(io.StringIO()):
            issues = plan_view(self.out, "sequence_03", "cam01", "10", "10")
            self.assertIn("11/10", issues[0])
            self.assertIn("31/30", issues[1])
            self.assertEqual(len(plan_view(self.out, "sequence_04", "cam01", "10", "10")), 1)

    @patch("check_reviews.check_submission", return_value=[])
    @patch("check_reviews.subprocess.run")
    def test_before_holdout_reports_history_even_without_local_csv(self, run, check):
        run.side_effect = [subprocess.CompletedProcess([], 0, b"abc123\n"),
                           subprocess.CompletedProcess([], 1)]
        issues = before_holdout(self.out)
        self.assertIn("flags_holdout.csv", issues[0])
        self.assertIn("lock-d27", issues[1])
        check.assert_called_once_with(self.out / "ket-qua", "flags", root=self.out)

    @patch("check_reviews.check_submission", return_value=[])
    @patch("check_reviews.subprocess.run")
    def test_before_holdout_detects_changed_files(self, run, check):
        run.side_effect = [subprocess.CompletedProcess([], code, b"") for code in (0, 0, 0, 0, 1)]
        self.assertIn("chưa khớp", before_holdout(self.out)[0])

    def test_missing_mismatched_and_duplicate_visit(self):
        for line in ("", self.visit.replace("cam03", "cam05"), self.visit.replace(",8,", ",7,"),
                     self.visit + self.visit, self.visit.replace("offset", "")):
            self.log.write_text(self.header + line)
            self.assertTrue(self.check()[0])

    def test_track_flags_need_matching_id_and_explicit_result(self):
        self.flags.write_text(self.flags.read_text().splitlines()[0] +
                              "\nsequence_01,label,,4,8,9,size_drift,25%,yes,yes\n")
        self.assertFalse(self.check()[0])
        self.log.write_text(self.header + self.visit.replace(",4,", ",6,"))
        self.assertTrue(self.check()[0])
        self.log.write_text(self.header + self.visit)
        self.flags.write_text(self.flags.read_text().replace("yes,yes", ",yes"))
        self.assertTrue(self.check()[0])

    def test_secondary_track_uses_existing_visit_without_extra_budget(self):
        self.flags.write_text(self.flags.read_text().splitlines()[0] +
                              "\nsequence_01,label,,6,8,9,implied_speed,84 m/s,yes,yes\n")
        link = self.out / "review_links.csv"
        header = "seq,frame,cam,primary_track_id,track_id,rule,finding\n"
        good = "sequence_01,8,cam03,4,6,implied_speed,both IDs exchanged\n"
        link.write_text(header + good)
        issues, output = self.check()
        self.assertFalse(issues)
        self.assertIn("1/30", output)
        self.assertIn("track 6 dùng lượt cam03 F8 của track 4", output)
        for bad in (good.replace("cam03", "cam01"),
                    good.replace(",4,6,", ",9,6,"),
                    good.replace("implied_speed", "id_swap"),
                    good.replace(",8,", ",11,"),
                    good.replace("sequence_01", "sequence_03"),
                    good + good,
                    good.replace("both IDs exchanged", "")):
            link.write_text(header + bad)
            self.assertTrue(self.check()[0])

    def test_links_do_not_set_verdict_or_create_visits(self):
        self.flags.write_text(self.flags.read_text().splitlines()[0] +
                              "\nsequence_01,label,,6,8,9,implied_speed,84 m/s,,\n")
        link = self.out / "review_links.csv"
        header = "seq,frame,cam,primary_track_id,track_id,rule,finding\n"
        good = "sequence_01,8,cam03,4,6,implied_speed,both IDs exchanged\n"
        link.write_text(header + good)
        issues, output = self.check()
        self.assertEqual(len(issues), 1)
        self.assertIn("0/1", output)
        self.assertIn("1/30", output)
        self.assertIn("precision chưa tính", output)

    def test_invalid_link_is_reported_even_with_direct_evidence(self):
        link = self.out / "review_links.csv"
        header = "seq,frame,cam,primary_track_id,track_id,rule,finding\n"
        for row in ("4,4,calib_step,self", "4,6,calib_step,camera only",
                    "4,6,implied_speed,missing flag", "4,6,implied_speed"):
            link.write_text(header + "sequence_01,8,cam03," + row + "\n")
            self.assertTrue(any("review_links.csv" in problem for problem in self.check()[0]))


if __name__ == "__main__":
    unittest.main()
