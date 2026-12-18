"""Tests of the roll and carry module (run 20261218T0900).
Run: python3 -m unittest docs/knowledge/tools/backtest/test_futures_data.py"""
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import futures_data as fd  # noqa: E402


class TestCrudeExpiry(unittest.TestCase):
    def test_known_expiries(self):
        d = fd.crude_last_trade_dates("2024-04", "2024-04")
        # 25 April 2024 is a Thursday -> third business day before = Monday 22 April 2024
        self.assertEqual(d[0], pd.Timestamp("2024-04-22"))
        # 25 May 2025 is a Sunday -> business day before is Friday 23 May -> 3 before = 20 May
        d = fd.crude_last_trade_dates("2025-05", "2025-05")
        self.assertEqual(d[0], pd.Timestamp("2025-05-20"))

    def test_one_per_month(self):
        d = fd.crude_last_trade_dates("1990-01", "1999-12")
        self.assertEqual(len(d), 120)
        self.assertTrue((d.day >= 15).all() and (d.day <= 22).all())


class TestHeldContract(unittest.TestCase):
    def setUp(self):
        idx = pd.bdate_range("2024-01-01", periods=6)
        # contract A is front until day 2; B is next; on day 3 B becomes front, C next
        self.near = pd.Series([100, 101, 102, 104, 105, 106.0], index=idx)   # A A A B B B
        self.far = pd.Series([102, 103, 104, 107, 108, 109.0], index=idx)    # B B B C C C
        self.flags = pd.Series([False, False, False, True, False, False], index=idx)

    def test_roll_day_uses_old_far_contract(self):
        r = fd.held_contract_returns(self.near, self.far, self.flags)
        # day 3: held B at 104 yesterday, B is today's contract 1 at 104 -> 0 %
        self.assertAlmostEqual(r.iloc[2], 0.0)
        self.assertAlmostEqual(r.iloc[0], 103 / 102 - 1)
        self.assertAlmostEqual(r.iloc[3], 108 / 107 - 1)

    def test_naive_splice_would_show_a_jump(self):
        naive = self.far.pct_change().iloc[3]          # 104 -> 107 is a contract change
        self.assertAlmostEqual(naive, 107 / 104 - 1)

    def test_roll_cost(self):
        r = fd.held_contract_returns(self.near, self.far, self.flags, roll_cost=0.001)
        self.assertAlmostEqual(r.iloc[2], -0.001)

    def test_detect_roll_days(self):
        det = fd.detect_roll_days(self.near, self.far)
        self.assertTrue(det.iloc[3])
        self.assertFalse(det.iloc[[1, 2, 4, 5]].any())

    def test_back_adjust_ends_at_last_price(self):
        r = fd.held_contract_returns(self.near, self.far, self.flags)
        p = fd.back_adjust(r, last_price=109.0)
        self.assertAlmostEqual(p.iloc[-1], 109.0)
        self.assertTrue(np.allclose(p.pct_change().iloc[1:], r.iloc[1:]))


class TestCarry(unittest.TestCase):
    def test_fx_carry_sign(self):
        idx = pd.bdate_range("2024-01-01", periods=253)
        spot = pd.Series(1.10, index=idx)                 # flat EUR/USD
        carry = pd.Series(2.0 - 5.0, index=idx)           # EUR 2 %, USD 5 %
        ex = fd.synthetic_future_excess(spot, carry, ppy=252)
        self.assertAlmostEqual(ex.sum(), -0.03, places=3)  # long EUR future loses the differential

    def test_rate_is_lagged(self):
        idx = pd.bdate_range("2024-01-01", periods=3)
        spot = pd.Series([1.0, 1.0, 1.0], index=idx)
        carry = pd.Series([0.0, 252.0, 252.0], index=idx)  # jumps on day 2
        ex = fd.synthetic_future_excess(spot, carry, ppy=252)
        self.assertAlmostEqual(ex.iloc[0], 0.0)            # day 2 earns day-1 rate
        self.assertAlmostEqual(ex.iloc[1], 0.01)


class TestBond(unittest.TestCase):
    def test_duration_close_to_textbook(self):
        # 10-year par bond at 4 %: modified duration about 8.18
        self.assertAlmostEqual(fd.par_bond_duration(0.04, 10), 8.18, places=2)

    def test_unchanged_yield_earns_yield(self):
        idx = pd.bdate_range("2024-01-01", periods=253)
        y = pd.Series(4.0, index=idx)
        tr = fd.bond_total_return_from_yield(y, 10, ppy=252)
        self.assertAlmostEqual((1 + tr).prod() - 1, 0.04, places=4)

    def test_yield_rise_loses_about_duration(self):
        idx = pd.bdate_range("2024-01-01", periods=2)
        tr = fd.bond_total_return_from_yield(pd.Series([4.0, 5.0], index=idx), 10, ppy=252)
        self.assertTrue(-0.082 < tr.iloc[0] < -0.076)       # -D*dy + convexity

    def test_zero_and_negative_yields_finite(self):
        idx = pd.bdate_range("2020-01-01", periods=4)
        tr = fd.bond_total_return_from_yield(pd.Series([0.0, -0.1, 0.0, 0.05], index=idx), 10)
        self.assertTrue(np.isfinite(tr).all())
        self.assertTrue(0.009 < tr.iloc[0] < 0.011)          # -0.10 pp at duration ~10

    def test_excess_to_tr_roundtrip(self):
        idx = pd.bdate_range("2024-01-01", periods=10)
        ex = pd.Series(0.001, index=idx)
        cash = pd.Series(2.52, index=idx)
        tr = fd.excess_to_tr_index(ex, cash, ppy=252)
        self.assertAlmostEqual(tr.iloc[-1] / tr.iloc[0], (1.0011) ** 9, places=9)


class TestQuality(unittest.TestCase):
    def test_gap_count(self):
        idx = pd.bdate_range("2024-01-01", periods=10).delete([3, 4, 5])
        q = fd.quality_report(pd.Series(np.arange(7.0) + 1, index=idx))
        self.assertEqual(q["weekdays_missing"], 3)
        self.assertEqual(q["longest_gap_weekdays"], 3)


if __name__ == "__main__":
    unittest.main()
