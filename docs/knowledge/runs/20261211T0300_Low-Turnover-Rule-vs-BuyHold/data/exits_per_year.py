#!/usr/bin/env python3
"""Own calculation (run 20261211T0300): how many exits (sells) per calendar year the SMA10 and
TSMOM12 long/cash rules make on the US market (Ken French Mkt-RF + RF), and how long each
position is held. Relevant for the Czech 100 000 CZK gross-proceeds exemption and the 3-year
time test. Usage: python3 exits_per_year.py F-F_Research_Data_Factors.csv"""
import sys, collections
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from timing_backtest import load
rows = load(sys.argv[1])
tr, idx = [], 1.0
for ym, mx, rf in rows:
    idx *= 1 + mx + rf; tr.append(idx)
for name in ("SMA10", "TSMOM12"):
    exits = collections.Counter(); prev = None; entry = None; holds = []
    for i in range(12, len(rows)):
        ym = rows[i][0]
        if name == "SMA10":
            pos = 1 if tr[i-1] > sum(tr[i-10:i]) / 10 else 0
        else:
            p = 1.0
            for k in range(i-12, i): p *= 1 + rows[k][1]
            pos = 1 if p > 1 else 0
        if prev == 0 and pos == 1: entry = i
        if prev == 1 and pos == 0:
            exits[ym // 100] += 1
            if entry is not None: holds.append(i - entry)
        if prev is None and pos == 1: entry = i
        prev = pos
    years = range(rows[12][0] // 100, rows[-1][0] // 100 + 1)
    dist = collections.Counter(exits.get(y, 0) for y in years)
    post = collections.Counter(exits.get(y, 0) for y in years if y >= 2007)
    holds.sort()
    over36 = sum(1 for h in holds if h > 36)
    print(f"{name}: years with 0/1/2/3+ exits, all years: {[dist.get(k,0) for k in (0,1,2)] + [sum(v for k,v in dist.items() if k>=3)]}; "
          f"2007+: {[post.get(k,0) for k in (0,1,2)] + [sum(v for k,v in post.items() if k>=3)]}; "
          f"holding periods (months) median {holds[len(holds)//2]}, share > 36 months {over36/len(holds):.0%} of {len(holds)} positions")
