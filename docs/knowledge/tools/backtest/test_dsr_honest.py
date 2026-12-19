"""Tests for dsr_honest.py (run 20261219T1200)."""
import math, os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from backtest.dsr_honest import null_var_annual, effective_n, honest_v_annual, honest_dsr  # noqa: E402
from backtest.harness import dsr  # noqa: E402


class T(unittest.TestCase):
    def test_null_variance_is_frequency_free(self):
        # 1/years in annual units, whether the data are monthly or daily
        self.assertAlmostEqual(null_var_annual(16.83), 1 / 16.83, places=6)
        self.assertAlmostEqual(null_var_annual(10, 0.0, 252), 0.1, places=6)

    def test_eq9_limits(self):
        self.assertEqual(effective_n(47, 0.0), 47)
        self.assertEqual(effective_n(47, 1.0), 1)

    def test_floor(self):
        v = honest_v_annual([0.1, 0.1001], [16.8, 16.8])
        self.assertAlmostEqual(v["v_used"], 1 / 16.8, places=6)

    def test_matches_harness_in_period_units(self):
        sr_a, v_a = 0.4, 0.0838
        got = honest_dsr(sr_a, 202, 12, 0.04, 2.74, 7, v_a)["dsr"]
        ref = dsr(sr_a / math.sqrt(12), 202, 0.04, 2.74, 7, v_a / 12)
        self.assertAlmostEqual(got, ref, places=12)

    def test_bailey_example_in_annual_units(self):
        # paper example: annual SR 2.5, V = 1/2 annual, T = 1250 daily, N = 100, skew -3, kurt 10
        self.assertAlmostEqual(honest_dsr(2.5, 1250, 250, -3, 10, 100, 0.5)["dsr"], 0.9004, places=3)


if __name__ == "__main__":
    unittest.main()
