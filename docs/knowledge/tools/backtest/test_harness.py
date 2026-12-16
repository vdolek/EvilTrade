"""Tests of the backtest harness. Run: python3 -m unittest docs/knowledge/tools/backtest/test_harness.py
(or from this folder: python3 -m unittest test_harness)."""
import math
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harness as h  # noqa: E402

TRIALS_MD = Path(__file__).resolve().parents[2] / "trials.md"


def random_walk(n=2520, seed=1, vol=0.01, drift=0.0, start="2010-01-04"):
    rng = np.random.default_rng(seed)
    idx = pd.bdate_range(start, periods=n)
    gap = rng.normal(0, vol / 2, n)
    intraday = rng.normal(drift, vol, n)
    close = 100 * np.exp(np.cumsum(gap + intraday))
    opn = close / np.exp(intraday)
    return pd.DataFrame({"open": opn, "close": close}, index=idx)


class TestDeflatedSharpe(unittest.TestCase):
    """Numerical example of Bailey and Lopez de Prado (2014), 'The Deflated Sharpe Ratio',
    p. 9-10: annualised SR 2.5 over 5 years of daily data (T = 1250), N = 100 trials,
    V[SR] = 1/2 (annualised), skew -3, kurtosis 10 -> 'only a 90% chance'; N = 46 -> '0.9505';
    normal returns -> 95 % reached after 'N=88'. The PDF renders the inputs as images; they are
    confirmed by reproducing all three printed outputs."""
    sr = 2.5 / math.sqrt(250)
    V = 0.5 / 250

    def test_ninety_percent(self):
        self.assertAlmostEqual(h.dsr(self.sr, 1250, -3, 10, 100, self.V), 0.90, places=2)

    def test_n46(self):
        self.assertAlmostEqual(h.dsr(self.sr, 1250, -3, 10, 46, self.V), 0.9505, places=4)

    def test_normal_n88(self):
        self.assertGreaterEqual(h.dsr(self.sr, 1250, 0, 3, 88, self.V), 0.95)
        self.assertLess(h.dsr(self.sr, 1250, 0, 3, 89, self.V), 0.95)

    def test_min_track_record(self):
        # run 20261211T0900 Key finding 2: SR 0.5 annual, monthly, normal -> 11.02 years
        sr = 0.5 / math.sqrt(12)
        self.assertAlmostEqual(h.min_track_record(sr, 0.0) / 12, 11.02, delta=0.05)


class TestNoLookAhead(unittest.TestCase):
    def test_signal_sees_only_past(self):
        px = random_walk(300)
        seen = []

        def sig(hist):
            seen.append(hist.index[-1])
            return 1.0

        h.run_backtest(px, sig, h.BacktestConfig(h.VENUES["zero"], tax=False, dd_stop=None))
        self.assertEqual(seen, list(px.index[:-1]))

    def test_peeking_rule_has_no_edge(self):
        # The best a rule can do with data up to t: sign of bar t's own return. On a random
        # walk with independent bars this must not earn anything systematic at the next open.
        px = random_walk(5000, seed=7)

        def sig(hist):
            return 1.0 if len(hist) > 1 and hist["close"].iloc[-1] > hist["close"].iloc[-2] else 0.0

        r = h.run_backtest(px, sig, h.BacktestConfig(h.VENUES["zero"], tax=False, dd_stop=None))
        self.assertLess(abs(r.stats["sharpe_ann"]), 0.6)  # an oracle would show Sharpe >> 5

    def test_same_close_needs_flag(self):
        px = random_walk(50)
        with self.assertRaises(ValueError):
            h.run_backtest(px, lambda d: 1.0, h.BacktestConfig(h.VENUES["zero"], fill="same_close"))

    def test_next_open_matches_manual(self):
        px = random_walk(5, seed=3)
        r = h.run_backtest(px, lambda d: 1.0, h.BacktestConfig(h.VENUES["zero"], initial=100.0,
                                                                tax=False, dd_stop=None))
        # decision at bar 0, filled at open of bar 1, held to the last close
        expected = 100.0 * px["close"].iloc[-1] / px["open"].iloc[1]
        self.assertAlmostEqual(r.equity.iloc[-1], expected, places=9)


class TestCostsTaxRisk(unittest.TestCase):
    def test_round_trip_cost(self):
        idx = pd.bdate_range("2020-01-01", periods=4)
        px = pd.DataFrame({"open": [100.0] * 4, "close": [100.0] * 4}, index=idx)
        v = h.Venue("t", fee_pct=0.001, fee_fixed=1.0, half_spread_pct=0.0005)
        w = iter([1.0, 0.0, 0.0])
        r = h.run_backtest(px, lambda d: next(w), h.BacktestConfig(v, initial=10_000.0, tax=False,
                                                                     dd_stop=None))
        buy = 1.0 + 10_000 * 0.0015
        sell = 1.0 + (10_000 - buy) * 0.0015
        self.assertAlmostEqual(r.equity.iloc[-1], 10_000 - buy - sell, places=6)
        self.assertEqual(r.trades, 2)

    def test_tax_no_carry_forward(self):
        # +20 % in year 1, -20 % in year 2: tax on year 1 only (ITA s. 10, no carry-forward)
        idx = pd.DatetimeIndex(["2020-12-30", "2020-12-31", "2021-12-31"])
        px = pd.DataFrame({"close": [100.0, 120.0, 96.0]}, index=idx)
        cfg = h.BacktestConfig(h.VENUES["zero"], initial=100.0, fill="same_close",
                               allow_same_bar_close=True, dd_stop=None)
        r = h.run_backtest(px, lambda d: 1.0, cfg)
        self.assertAlmostEqual(r.taxes.iloc[1], 3.0, places=9)
        self.assertAlmostEqual(r.equity.iloc[-1], 117.0 * 0.8, places=9)

    def test_leverage_cap_and_lots(self):
        px = random_walk(10)
        cfg = h.BacktestConfig(h.VENUES["zero"], initial=250_000.0, lot_value=147_143.0,
                               tax=False, dd_stop=None)
        r = h.run_backtest(px, lambda d: 3.0, cfg)
        w = r.weights.iloc[2]
        self.assertLessEqual(w, 1.0)
        self.assertGreater(w, 0.5)  # one contract, about 0.59x (run 20261216T0300)

    def test_drawdown_stop(self):
        idx = pd.bdate_range("2020-01-01", periods=6)
        px = pd.DataFrame({"open": [100, 100, 90, 75, 75, 200.0], "close": [100, 95, 80, 75, 75, 200.0]},
                          index=idx)
        r = h.run_backtest(px, lambda d: 1.0, h.BacktestConfig(h.VENUES["zero"], tax=False))
        self.assertIsNotNone(r.stopped_at)
        self.assertEqual(r.weights.iloc[-1], 0.0)

    def test_tax_matches_benchmark_py(self):
        # same yearly-tax convention as tools/benchmark.py active() (no trades, no FX, no exemption)
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        import benchmark as bm
        idx = pd.DatetimeIndex([f"{y}-12-31" for y in range(2019, 2025)])
        px = pd.DataFrame({"close": [1.07 ** k for k in range(6)]}, index=idx)
        cfg = h.BacktestConfig(h.VENUES["zero"], initial=100_000.0, fill="same_close",
                               allow_same_bar_close=True, dd_stop=None)
        r = h.run_backtest(px, lambda d: 1.0, cfg)
        p = bm.Params(fx_pct=0.0, half_spread_pct=0.0, active_small_sales_exemption=-1.0)  # -1: tax even with no sales
        ref = bm.active(100_000.0, 5, 0.07, 0, p)["final"]
        self.assertAlmostEqual(r.equity.iloc[-1], ref, places=6)

    def test_trial_count(self):
        self.assertGreaterEqual(h.trial_count(TRIALS_MD), 26)


class TestSplits(unittest.TestCase):
    def test_walk_forward_no_overlap(self):
        idx = pd.bdate_range("2000-01-03", "2010-12-31")
        tests = [t for _, t in h.walk_forward(idx, 3, 1)]
        for a, b in zip(tests, tests[1:]):
            self.assertLess(a[-1], b[0])
        for tr, te in h.walk_forward(idx, 3, 1, anchored=False):
            self.assertLess(tr[-1], te[0])


if __name__ == "__main__":
    unittest.main()
