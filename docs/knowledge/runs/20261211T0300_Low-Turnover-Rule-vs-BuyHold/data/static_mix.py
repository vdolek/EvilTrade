#!/usr/bin/env python3
"""Own calculation (run 20261211T0300): a static mix of w equity + (1-w) T-bills, rebalanced
monthly, with w chosen to match the volatility of the SMA10 rule in each period. Shows whether
the timing rule beats plain de-risking. Usage: python3 static_mix.py F-F_Research_Data_Factors.csv"""
import sys, math
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from timing_backtest import load, stats, run
rows = load(sys.argv[1])
for label, s, e in [("Full 1927-01..2026-10", 192701, 209912), ("Post-publication 2007-01..2026-10", 200701, 209912),
                    ("Post-2009 2009-07..2026-10", 200907, 209912)]:
    target = run(rows, s, e, 0.001)["SMA10"]
    best = None
    for k in range(20, 101):
        w = k / 100
        rets = [w * (mx + rf) + (1 - w) * rf for ym, mx, rf in rows[12:] if s <= ym <= e]
        exr = [w * mx for ym, mx, rf in rows[12:] if s <= ym <= e]
        cagr, vol, mdd = stats(rets)
        if best is None or abs(vol - target["vol"]) < abs(best[1] - target["vol"]):
            m = sum(exr) / len(exr); sd = math.sqrt(sum((x - m) ** 2 for x in exr) / (len(exr) - 1))
            best = (w, vol, cagr, mdd, m / sd * math.sqrt(12))
    w, vol, cagr, mdd, sh = best
    print(f"{label}: SMA10 CAGR {target['cagr']*100:.2f}% vol {target['vol']*100:.1f}% maxDD {target['mdd']*100:.1f}% | "
          f"static {w:.2f} equity: CAGR {cagr*100:.2f}% vol {vol*100:.1f}% maxDD {mdd*100:.1f}% Sharpe {sh:.2f}")
