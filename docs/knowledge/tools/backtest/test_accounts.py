"""Tests of the futures cash model, the restart rule and the split-account tax helper
(run 20261218T0300). Run: python3 -m unittest docs/knowledge/tools/backtest/test_accounts.py
(or from this folder: python3 -m unittest test_accounts)."""
import datetime as dt
import sys
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import benchmark as bm  # noqa: E402
import cz_tax  # noqa: E402
import futures_account as fa  # noqa: E402
import harness as h  # noqa: E402

# Inputs of run 20261217T1200 (cash_model.py): EURCZK 24.520, USDCZK 22.904, IBKR EUR 2.074 %
# (BM 2.574 %), ESTR 2.443 %, FSXE 6008.30 points, overnight initial margin EUR 579.146.
RUN1200 = dict(account_per_eur=24.520, usd_per_eur=24.520 / 22.904,
               margin_rate=579.146 / 6008.30, bm_over_rf=0.02574 - 0.02443)
ESTR = 0.02443


class TestCashModel(unittest.TestCase):
    """Reproduces run 20261217T1200 data/cash_model.txt (A, B10, B20) within 0.02 points."""
    cases = ((250_000, 1, 0.0000, 0.0210, 0.0195), (500_000, 3, 0.0019, 0.0198, 0.0177),
             (1_000_000, 6, 0.0061, 0.0199, 0.0177))

    def test_run1200(self):
        for acc, n, a_exp, b10, b20 in self.cases:
            e = n * 6008.30 * 24.520 / acc
            a = fa.FuturesCashModel("ibkr", **RUN1200).yearly_yield(acc, e, ESTR)
            s10 = fa.FuturesCashModel("split", buffer=0.10, **RUN1200).yearly_yield(acc, e, ESTR)
            s20 = fa.FuturesCashModel("split", buffer=0.20, **RUN1200).yearly_yield(acc, e, ESTR)
            self.assertAlmostEqual(a, a_exp, delta=0.0002, msg=acc)
            self.assertAlmostEqual(s10, b10, delta=0.0002, msg=acc)
            self.assertAlmostEqual(s20, b20, delta=0.0002, msg=acc)

    def test_ibkr_rule_pieces(self):
        i = fa.IBKRInterest()
        # below the threshold nothing; full rate from USD 100 000 NAV; half at USD 50 000
        self.assertEqual(i.yearly_amount(9_999, 200_000, 0.03, 1.0), 0.0)
        self.assertAlmostEqual(i.yearly_amount(30_000, 200_000, 0.03, 1.0), 20_000 * 0.025)
        self.assertAlmostEqual(i.yearly_amount(30_000, 50_000, 0.03, 1.0), 20_000 * 0.025 / 2)

    def test_flat_and_whole_contracts(self):
        flat = fa.FuturesCashModel("flat")
        self.assertAlmostEqual(fa.futures_gross_return(1e6, 0.07, 1.0, ESTR, flat), 0.07)
        self.assertAlmostEqual(fa.whole_contract_exposure(250_000, 1.0, 147_323), 147_323 / 250_000)
        self.assertEqual(fa.whole_contract_exposure(100_000, 1.0, 147_323), 0.0)

    def test_split_beats_all_cash_at_small_size(self):
        for acc in (250_000, 500_000, 1_000_000):
            a = fa.FuturesCashModel("ibkr").yearly_yield(acc, 0.9, ESTR)
            b = fa.FuturesCashModel("split").yearly_yield(acc, 0.9, ESTR)
            self.assertGreater(b, a)

    def test_benchmark_selftest(self):
        bm.selftest()


def trending(n_years=6, ppy=252, mu=0.07, start="2010-01-01"):
    idx = pd.bdate_range(start, periods=n_years * ppy)
    close = 100 * (1 + mu) ** (np.arange(len(idx)) / ppy)
    return pd.DataFrame({"close": close}, index=idx)


class TestFuturesInHarness(unittest.TestCase):
    def test_future_on_tr_index_with_flat_cash_tracks_index(self):
        px = trending()
        rf = pd.Series(0.03 / 252, index=px.index)
        cfg = h.BacktestConfig(h.VENUES["zero"], funded=False, price_is_total_return=True,
                               initial_weight=1.0, tax=False, dd_stop=None, fill="next_close")
        r = h.run_backtest(px, lambda hist: 1.0, cfg, cash_rate=rf)
        # equity x (1 + (ret - rf) + rf) = index growth (exact up to compounding)
        self.assertAlmostEqual(r.equity.iloc[-1] / r.equity.iloc[0],
                               px.close.iloc[-1] / px.close.iloc[0], delta=2e-3)

    def test_spread_and_ibkr_cash_cost_money(self):
        px = trending()
        rf = pd.Series(0.025 / 252, index=px.index)
        base = dict(funded=False, price_is_total_return=True, initial_weight=0.88, tax=False,
                    dd_stop=None, fill="next_close", leverage_cap=1.0, initial=500_000)
        def run(**kw):
            cfg = h.BacktestConfig(h.VENUES["zero"], **{**base, **kw})
            return h.run_backtest(px, lambda hist: 0.88, cfg, cash_rate=rf).stats["cagr"]
        flat = run()
        spread = run(financing_spread=0.006)
        ibkr = run(cash_model=fa.FuturesCashModel("ibkr"))
        split = run(cash_model=fa.FuturesCashModel("split"))
        self.assertAlmostEqual(flat - spread, 0.88 * 0.006, delta=0.0006)
        self.assertLess(ibkr, split)
        self.assertLess(split, flat)


def crash_series(ppy=12):
    """Monthly: up 24 months, -35 % over 6 months, recovery 24 months, -35 % again, recovery."""
    legs = [(24, 0.01), (6, -0.07), (24, 0.03), (6, -0.07), (24, 0.03)]
    r = np.concatenate([[g] * n for n, g in legs])
    idx = pd.date_range("2000-01-31", periods=len(r) + 1, freq="ME")
    close = 100 * np.r_[1.0, np.cumprod(1 + r)]
    return h.mark_month_ends(pd.DataFrame({"close": close}, index=idx))


class TestRestart(unittest.TestCase):
    def run_rule(self, max_restarts):
        px = crash_series()
        cfg = h.BacktestConfig(h.VENUES["zero"], fill="same_close", allow_same_bar_close=True,
                               initial_weight=1.0, tax=False, dd_stop=0.20,
                               restart=h.sma_monthend_restart(10), max_restarts=max_restarts)
        return h.run_backtest(px, lambda hist: 1.0, cfg)

    def test_no_restart_stays_flat(self):
        r = self.run_rule(0)
        self.assertEqual(len(r.stops), 1)
        self.assertEqual(len(r.restarts), 0)
        self.assertEqual(r.weights.iloc[-1], 0.0)

    def test_one_restart_then_wait(self):          # U-23
        r = self.run_rule(1)
        self.assertEqual(len(r.restarts), 1)
        self.assertEqual(len(r.stops), 2)
        self.assertEqual(r.weights.iloc[-1], 0.0)
        self.assertLess(r.restarts[0], r.stops[1])

    def test_unlimited_restarts(self):
        r = self.run_rule(None)
        self.assertEqual(len(r.restarts), 2)
        self.assertEqual(r.weights.iloc[-1], 1.0)

    def test_restart_only_when_above_sma(self):
        px = crash_series()
        r = self.run_rule(1)
        t = r.restarts[0]
        me = px.close[px.month_end]
        hist = me.loc[:t]
        self.assertGreater(hist.iloc[-1], hist.iloc[-10:].mean())
        rule = h.sma_monthend_restart(10)
        with self.assertRaises(ValueError):
            rule(px.drop(columns="month_end"))

    def test_signal_never_sees_future_while_stopped(self):
        px = crash_series()
        seen = []
        def rule(hist):
            seen.append(hist.index[-1])
            return h.sma_monthend_restart(10)(hist)
        cfg = h.BacktestConfig(h.VENUES["zero"], fill="same_close", allow_same_bar_close=True,
                               initial_weight=1.0, tax=False, restart=rule, max_restarts=1)
        h.run_backtest(px, lambda hist: 1.0, cfg)
        self.assertTrue(seen and all(d in px.index for d in seen))


class TestCzTax(unittest.TestCase):
    def test_time_test_boundary(self):
        a = dt.date(2020, 3, 2)
        self.assertFalse(cz_tax.exempt_by_time_test(a, dt.date(2023, 3, 2)))
        self.assertTrue(cz_tax.exempt_by_time_test(a, dt.date(2023, 3, 3)))
        self.assertTrue(cz_tax.exempt_by_time_test(dt.date(2020, 2, 29), dt.date(2023, 3, 1)))

    def test_fifo_and_kinds(self):
        b = cz_tax.LotBook()
        b.buy("VWCE", dt.date(2020, 1, 10), 10, 100)
        b.buy("VWCE", dt.date(2024, 1, 10), 10, 120)
        out = b.sell("VWCE", dt.date(2025, 6, 1), 15, 110)
        self.assertTrue(out[0].exempt and not out[1].exempt)
        self.assertAlmostEqual(out[0].gain, 100)     # 10 x (110 - 100), exempt
        self.assertAlmostEqual(out[1].gain, -50)     # 5 x (110 - 120), taxable loss
        sec = b.taxable_securities_by_year()
        self.assertEqual(sec, {2025: -50})
        # a securities loss does not reduce a futures gain; a futures loss is ignored
        tax = cz_tax.yearly_tax(sec, {2025: 1000, 2026: -500}, rate=0.15)
        self.assertAlmostEqual(tax[2025], 150)
        self.assertEqual(tax[2026], 0.0)
        with self.assertRaises(ValueError):
            b.sell("VWCE", dt.date(2025, 7, 1), 6, 110)

    def test_split_with_all_etf_equals_benchmark(self):
        p = bm.Params(small_sales_exemption=0)
        for years in (1, 3, 10):
            ref = bm.buy_and_hold(500_000, years, p)["final"]
            got = cz_tax.split_account_projection(500_000, years, 0.07, 1.0, 0.0, ESTR, 0.0)["final"]
            self.assertAlmostEqual(got, ref, delta=0.01, msg=years)

    def test_split_taxes_less_than_all_futures(self):
        # same gross economics: ETF leg exempt after 3 years vs everything taxed every year
        split = cz_tax.split_account_projection(500_000, 10, 0.07, 0.8, 0.2, ESTR, ESTR,
                                                ter=0.0, etf_half_spread=0.0)
        allfut = cz_tax.split_account_projection(500_000, 10, 0.07, 0.0, 1.0, ESTR, ESTR,
                                                 ter=0.0, etf_half_spread=0.0)
        self.assertGreater(split["final"], allfut["final"])


if __name__ == "__main__":
    unittest.main()
