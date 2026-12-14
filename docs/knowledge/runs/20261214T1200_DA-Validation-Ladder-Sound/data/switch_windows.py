#!/usr/bin/env python3
"""Own calculation (run 20261214T1200): how many SMA10 switches (sell or buy) does a micro live
test of 6, 12, 24 or 36 months see? Share of rolling windows with 0, 1, 2+ switches.
Signal as in runs 20261214T0900 / 20261213T0300: invested if the total-return index at month-end
exceeds the mean of the last 10 month-end levels. Data: Kenneth French US market (1927-2026) and
developed markets (1991-2026), via fetch_data.sh of run 20261214T0900.
Usage: python3 -I switch_windows.py <dir> > switch_windows.txt
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261214T0900_Partial-Overlay-Robustness-Long-Samples", "data"))
import long_sample_overlay as L  # noqa: E402


def signals(months, req):
    idx = [1.0]
    for m in months:
        idx.append(idx[-1] * (1 + req[m]))
    return [1 if idx[i] > sum(idx[i - 9:i + 1]) / 10 else 0 for i in range(10, len(idx))], months[9:]


def report(name, months, req, start=None):
    s, ms = signals(months, req)
    sw = [int(s[i] != s[i - 1]) for i in range(1, len(s))]
    ms = ms[1:]
    if start:
        k = next(i for i, m in enumerate(ms) if m >= start); sw = sw[k:]; ms = ms[k:]
    yrs = len(sw) / 12
    print(f"{name}: {ms[0]}..{ms[-1]}, switches {sum(sw)} = {sum(sw)/yrs:.2f}/yr")
    for H in (6, 12, 24, 36):
        n = len(sw) - H + 1
        c = [sum(sw[i:i + H]) for i in range(n)]
        print(f"  {H:2d}-month windows: 0 switches {sum(x == 0 for x in c)/n*100:5.1f}%  1 {sum(x == 1 for x in c)/n*100:5.1f}%  2+ {sum(x >= 2 for x in c)/n*100:5.1f}%")


d = sys.argv[1]
ff = L.french_factors(os.path.join(d, "F-F_Research_Data_Factors.csv")); m = sorted(ff)
report("US", m, {k: ff[k][0] for k in m})
report("US 2010+", m, {k: ff[k][0] for k in m}, "201001")
dev = L.french_factors(os.path.join(d, "Developed_3_Factors.csv")); md = sorted(dev)
report("Developed", md, {k: dev[k][0] for k in md})
report("Developed 2010+", md, {k: dev[k][0] for k in md}, "201001")
