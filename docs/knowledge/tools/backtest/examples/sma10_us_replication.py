"""Harness validation (not a new trial): replicate run 20261211T0900's 10-month SMA long/cash
rule on the US market with the harness, and then show what the harness adds (Czech tax, the
20 % drawdown stop, a pre-registered hold-out, PSR/DSR with the trial register's count and the
paper-to-live haircut).

Input (not committed, provider licence): Kenneth R. French data library,
F-F_Research_Data_Factors.csv, from
https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip
sha256 used by run 20261216T1200: 75e1a6eecb3fa6d5d933606b25f7b82b856c25f41da46600bcea1f3e339d80bf
Usage: python3 -I sma10_us_replication.py <path to F-F_Research_Data_Factors.csv> [trials.md]
"""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import harness as h  # noqa: E402


def load_ff(path):
    rows = []
    for line in open(path, encoding="latin-1"):
        p = [x.strip() for x in line.split(",")]
        if len(p) == 5 and p[0].isdigit() and len(p[0]) == 6:
            rows.append((pd.Timestamp(int(p[0][:4]), int(p[0][4:]), 1) + pd.offsets.MonthEnd(0),
                         (float(p[1]) + float(p[4])) / 100, float(p[4]) / 100))
        elif rows and len(rows) > 100 and not p[0].isdigit():
            break
    df = pd.DataFrame(rows, columns=["date", "mkt", "rf"]).set_index("date")
    # close = total-return level at the end of each month; a start level of 1.0 one month
    # before the first return so that the first month's return is a bar return.
    first = df.index[0] - pd.offsets.MonthEnd(1)
    level = pd.concat([pd.Series([1.0], index=[first]), (1 + df["mkt"]).cumprod()])
    rf = pd.concat([pd.Series([0.0], index=[first]), df["rf"]])
    return pd.DataFrame({"close": level}), rf, df


def sma10(hist):
    c = hist["close"]
    if len(c) < 10:
        return 1.0  # run 20261211T0900 starts invested (inv_prev=True) and trades from bar 10
    return 1.0 if c.iloc[-1] > c.iloc[-10:].mean() else 0.0


def yearly_excess(res, px, start_bar=11):
    r = res.equity.pct_change().iloc[start_bar:]
    b = px["close"].pct_change().iloc[start_bar:]
    # years fully invested give an excess of about -1e-16 from floating point: not "trailing"
    ys = (1 + r).groupby(r.index.year).prod() - (1 + b).groupby(b.index.year).prod()
    return ys


def main():
    px, rf, raw = load_ff(sys.argv[1])
    trials_md = sys.argv[2] if len(sys.argv) > 2 else str(Path(__file__).resolve().parents[2] / "trials.md")
    venue = h.Venue("switch cost 10 bps (as run 20261211T0900)", fee_pct=0.001,
                    source="run 20261211T0900 assumption")
    base = dict(venue=venue, initial=1.0, fill="same_close", allow_same_bar_close=True,
                periods_per_year=12)
    print("Data:", px.index[1].date(), "to", px.index[-1].date(), f"({len(px) - 1} monthly returns)")
    print("Fill rule: same_close (month-end signal from month-end level, as the source run); "
          "the signal is known only at that close, so this is optimistic by the "
          "end-of-month execution gap (run 20261213T1800 measures it).\n")

    # 1) Replication: no tax, no stop
    res = h.run_backtest(px, sma10, h.BacktestConfig(tax=False, dd_stop=None, **base), rf)
    print("1) Replication of run 20261211T0900 (before tax, no drawdown stop)")
    for a, b in [(1927, 2025), (1927, 2006), (2007, 2025), (2009, 2025)]:
        ex = yearly_excess(res, px).loc[a:b]
        m, sd = ex.mean(), ex.std(ddof=1)
        print(f"   {a}-{b}: {len(ex)} years; mean yearly excess {m*100:+.2f} pp; tracking error "
              f"{sd*100:.1f} pp; share of years rule trails {(ex < -1e-12).mean()*100:.0f} %; "
              f"t {m/sd*math.sqrt(len(ex)):+.2f}")
    print("   Source run printed: 1927-2025 mean -1.35 pp, TE 12.1 pp, trails 47 %, t -1.11\n")

    # 2) What the harness adds: tax, drawdown stop, statistics on a pre-registered hold-out
    bh = h.run_backtest(px, lambda d: 1.0, h.BacktestConfig(tax=True, dd_stop=None, **base), rf)
    full = h.run_backtest(px, sma10, h.BacktestConfig(tax=True, dd_stop=None, **base), rf)
    stop = h.run_backtest(px, sma10, h.BacktestConfig(tax=True, dd_stop=0.20, **base), rf)
    print("2) With Czech tax (15 % of each positive year, no carry-forward), from 1926-07")
    for name, r in [("buy and hold, taxed yearly (worst case, no 3-year test)", bh),
                    ("SMA10, taxed yearly", full), ("SMA10, taxed, 20 % drawdown stop", stop)]:
        s = r.stats
        print(f"   {name}: CAGR {s['cagr']*100:.2f} %, vol {s['vol']*100:.1f} %, max DD "
              f"{s['max_dd']*100:.1f} %, Sharpe {s['sharpe_ann']:.2f}, round trips/yr "
              f"{s['round_trips_per_year']:.2f}, stopped at {s['stopped_at']}")
    # buy and hold under the 3-year time test pays no tax at all on a hold of > 3 years
    bh_untaxed = h.run_backtest(px, lambda d: 1.0, h.BacktestConfig(tax=False, dd_stop=None, **base), rf)
    print(f"   buy and hold held > 3 years (exempt): CAGR {bh_untaxed.stats['cagr']*100:.2f} %\n")

    # 3) Pre-registered hold-out: in-sample to 2009-12 (MOP-style), out-of-sample 2010-01 on
    ins, oos = h.holdout_split(px.index, "2010-01-01")
    r_oos = full.equity.pct_change().loc[oos].dropna()
    ex_oos = r_oos - rf.loc[oos]
    sr = ex_oos.mean() / ex_oos.std(ddof=1)
    n = h.trial_count(trials_md)
    # variance of trial Sharpe ratios unknown for most of the register: use the null V = 1/T
    var = 1 / len(ex_oos)
    print("3) Statistics on the hold-out 2010-01 to end (after tax, no stop)")
    print(f"   monthly T = {len(ex_oos)}, Sharpe (ann.) {sr*math.sqrt(12):.2f}, "
          f"PSR(0) {h.psr(sr, 0, len(ex_oos), float(ex_oos.skew()), float(ex_oos.kurt()+3)):.3f}, "
          f"DSR with N = {n} trials {h.dsr(sr, len(ex_oos), float(ex_oos.skew()), float(ex_oos.kurt()+3), n, var):.3f}")
    s = full.stats
    hc = h.live_haircut(s["cagr"], s["vol"], s["sharpe_ann"])
    print(f"   paper-to-live haircut of the full-sample result: base CAGR {hc['base']['cagr']*100:.2f} %, "
          f"pessimistic {hc['pessimistic']['cagr']*100:.2f} %")


if __name__ == "__main__":
    main()
