#!/usr/bin/env python3
"""Own calculation (run 20261212T1500): exits (sells) per calendar year and holding periods of
the trend rules on MSCI ACWI (signal on the EUR index), 2000-02..2026-11. Usage: exits_per_year.py <data dir>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from global_trend_backtest import msci, ecb, eurostat, spliced_total_return
from rolling_after_tax import positions
d = sys.argv[1]; D = lambda f: os.path.join(d, f)
tr, _ = spliced_total_return(msci(D("acwi_NETR_EUR.json")), msci(D("acwi_STRD_EUR.json")))
czk = ecb(D("ecb_czk.csv")); eur_cash = {k: v/1200 for k, v in ecb(D("euribor1m.csv")).items()}
cz = eurostat(D("es_cz.csv"))
months = sorted(m for m in tr if m in czk and m in eur_cash and m in cz)
for rule in ("SMA10", "TSMOM12"):
    prev, start, holds, exits = None, None, [], {}
    for i in range(13, len(months)):
        p = positions(rule, tr, eur_cash, months, i)
        if p == 1 and prev != 1: start = i
        if p == 0 and prev == 1:
            holds.append(i - start); y = months[i][:4]; exits[y] = exits.get(y, 0) + 1
        prev = p
    holds.sort()
    multi = {y: n for y, n in exits.items() if n >= 2}
    print(f"{rule}: {len(holds)} exits; holding months median {holds[len(holds)//2]}, max {holds[-1]}, "
          f"share > 36 months {sum(h > 36 for h in holds)/len(holds)*100:.0f} %; years with 2+ exits: {multi}; years with 0 exits: "
          f"{sum(1 for y in range(2000, 2027) if str(y) not in exits)} of 27")
