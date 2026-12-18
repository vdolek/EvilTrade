"""Own calculation (evidence type `own`, PROTOCOL 4.7), pre-registered in the start commit of run
20261218T0300_Futures-Cash-Restart-Split-Tax-Tools.

Part 1 (harness validation): R0 (no restart) and R2 (unlimited restarts on the 10-month SMA of
month-end closes) run through tools/backtest/harness.py with the conventions of run
20261217T0300 (1x long, cash earns RF while flat, 20 % stop from the peak, 10 bps per switch, no
tax; daily: decision at close t, fill at close t+1; monthly: fill at the same month-end close),
compared with that run's data/restart_results.txt.
Part 2 (trial R2-1, the user's rule U-23): R2 with at most ONE automatic restart per path; a
second stop stays flat ("waits for the user").

Inputs (not committed; provider licences): the four files of
runs/20261217T0300_Restart-Rule-After-DD-Stop/data/fetch_inputs.sh (sha256 identical to that run's
inputs.sha256, checked 2026-12-18).
Usage: python3 -I restart_harness.py <F-F daily csv> <Developed_3_Factors.csv> <acwi json> <ecb csv> [--windows]
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools" / "backtest"))
import harness as h  # noqa: E402

VENUE = h.Venue("10 bps per switch (run 20261217T0300)", fee_pct=0.001)


def french(path, daily):
    rows = []
    for line in open(path, encoding="latin-1"):
        p = [s.strip() for s in line.split(",")]
        n = 8 if daily else 6
        if len(p) >= 5 and len(p[0]) == n and p[0].isdigit():
            rows.append((p[0], float(p[1]) / 100, float(p[-1]) / 100))
        elif rows and not daily and not (len(p) >= 5 and p[0].isdigit()):
            break
    df = pd.DataFrame(rows, columns=["d", "XS", "RF"])
    df["d"] = pd.to_datetime(df["d"], format="%Y%m%d" if daily else "%Y%m")
    if not daily:
        df["d"] = df["d"] + pd.offsets.MonthEnd(0)
    df = df.set_index("d")
    df["R"] = df.XS + df.RF
    return df[["R", "RF"]]


def acwi_czk(pj, pf):
    lv = json.load(open(pj))["indexes"]["INDEX_LEVELS"]
    eur = pd.Series({pd.Timestamp(str(x["calc_date"])).to_period("M"): x["level_eod"] for x in lv})
    fx = pd.read_csv(pf)[["TIME_PERIOD", "OBS_VALUE"]]
    fx = pd.Series(fx.OBS_VALUE.values, index=pd.PeriodIndex(fx.TIME_PERIOD, freq="M"))
    czk = (eur * fx).dropna()
    r = czk.pct_change().dropna()
    return pd.DataFrame({"R": r.values, "RF": (1.0244) ** (1 / 12) - 1}, index=r.index.to_timestamp("M"))


def to_prices(df):
    """Close level with a base row one day before the first return, month-end flags from the
    calendar of the returns, and the cash rate aligned to the bar it is earned in."""
    base = df.index[0] - pd.Timedelta(days=1)
    close = pd.Series(np.r_[1.0, np.cumprod(1 + df.R.to_numpy())], index=df.index.insert(0, base))
    px = pd.DataFrame({"close": close})
    per = df.index.to_period("M")
    me = np.r_[per[1:] != per[:-1], True]
    px["month_end"] = np.r_[False, me]
    rf = pd.Series(np.r_[0.0, df.RF.to_numpy()], index=px.index)
    return px, rf


def cfg_for(daily, max_restarts):
    kw = dict(fill="next_close") if daily else dict(fill="same_close", allow_same_bar_close=True)
    return h.BacktestConfig(VENUE, initial=1.0, initial_weight=1.0, tax=False, dd_stop=0.20,
                            restart=h.sma_monthend_restart(10) if max_restarts != 0 else None,
                            max_restarts=max_restarts, periods_per_year=252 if daily else 12, **kw)


VARIANTS = {"R0": 0, "R2": None, "R2-1": 1}


def full(name, px, rf, daily):
    print(f"\n## Full period {name}: {px.index[1].date()} to {px.index[-1].date()}")
    print("  variant | CAGR | vol | max DD | stops | restarts | time out | end wealth vs no stop")
    bh = px.close.iloc[-1] / px.close.iloc[0]
    yrs = (len(px) - 1) / (252 if daily else 12)
    print(f"    BH   | {bh ** (1 / yrs) - 1:6.2%} |")
    for v, m in VARIANTS.items():
        r = h.run_backtest(px, lambda hist: 1.0, cfg_for(daily, m), cash_rate=rf)
        s = r.stats
        out = float((r.weights.iloc[1:] == 0).mean())
        print(f"    {v:4s} | {s['cagr']:6.2%} | {s['vol']:6.2%} | {-s['max_dd']:6.1%} | {s['stops']} | "
              f"{s['restarts']} | {out:5.1%} | {r.equity.iloc[-1] / bh:.3f}")


def windows(name, px, rf, daily, years=10, variants=("R2-1",)):
    ppy = 252 if daily else 12
    n = years * ppy
    me_pos = np.flatnonzero(np.r_[True, px.month_end.to_numpy()[1:-1]])  # window starts: first bar of each month
    print(f"\n## {years}-year windows {name}: variant | median, p10, mean ratio vs no stop | "
          f"share >= 1 | share with stop | mean stops | worst loss from start | n")
    for v in variants:
        ratios, stops, worst = [], [], []
        for s in me_pos:
            if s + n >= len(px):
                break
            w = px.iloc[s:s + n + 1]
            r = h.run_backtest(w, lambda hist: 1.0, cfg_for(daily, VARIANTS[v]), cash_rate=rf.iloc[s:s + n + 1])
            bh = w.close.iloc[-1] / w.close.iloc[0]
            ratios.append(r.equity.iloc[-1] / bh)
            stops.append(len(r.stops))
            worst.append(r.equity.min() - 1)
        ratios, stops = np.array(ratios), np.array(stops)
        print(f"    {v:5s}| {np.median(ratios):.3f} {np.percentile(ratios, 10):.3f} {ratios.mean():.3f} | "
              f"{np.mean(ratios >= 1):5.1%} | {np.mean(stops > 0):5.1%} | {stops.mean():.2f} | "
              f"{min(worst):6.1%} | n={len(ratios)}", flush=True)


def main():
    us = french(sys.argv[1], True)
    cut = int(np.searchsorted(us.index, pd.Timestamp("2010-01-01")))
    px_all, rf_all = to_prices(us)
    px_in, rf_in = px_all.iloc[:cut + 1], rf_all.iloc[:cut + 1]
    px_out, rf_out = px_all.iloc[cut:], rf_all.iloc[cut:]   # base bar = last in-sample day
    dev = french(sys.argv[2], False)
    px_dev, rf_dev = to_prices(dev)
    px_ac, rf_ac = to_prices(acwi_czk(sys.argv[3], sys.argv[4]))
    full("US daily in-sample", px_in, rf_in, True)
    full("US daily hold-out", px_out, rf_out, True)
    full("US daily whole sample", px_all, rf_all, True)
    full("Developed markets monthly", px_dev, rf_dev, False)
    full("MSCI ACWI net in CZK monthly (cash 2.44 %/yr)", px_ac, rf_ac, False)
    if "--windows" in sys.argv:
        windows("Developed markets monthly", px_dev, rf_dev, False, variants=("R0", "R2", "R2-1"))
        windows("MSCI ACWI net in CZK monthly", px_ac, rf_ac, False, variants=("R0", "R2", "R2-1"))
        windows("US daily hold-out", px_out, rf_out, True, variants=("R2-1",))
        windows("US daily in-sample", px_in, rf_in, True, variants=("R2-1",))


if __name__ == "__main__":
    main()
