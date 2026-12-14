#!/usr/bin/env python3
"""Own calculation (run 20261214T1200): what can a micro live test learn about the user's
missed-action rate? Events = real overlay switches (about 1.5 a year, switch_windows.txt) or
scheduled drills (synthetic 'act now' messages, e.g. 1 a month).
(a) 95 % upper bound on the miss rate after n events with zero misses: 1 - 0.05**(1/n).
(b) events needed to see at least one miss with 80 % probability if the true miss rate is p.
"""
import math
print("(a) zero misses observed in n events -> 95 % upper bound on miss rate")
for lab, n in (("1 year of real switches (1.5)", 1.5), ("2 years (3)", 3), ("3 years (4.5)", 4.5),
               ("6 monthly drills", 6), ("12 monthly drills", 12), ("24 monthly drills", 24)):
    print(f"  {lab:32} {(1 - 0.05 ** (1 / n)) * 100:5.1f} %")
print("(b) events needed to see >= 1 miss with 80 % probability")
for p in (0.1, 0.2, 0.33, 0.5):
    n = math.log(0.2) / math.log(1 - p)
    print(f"  true miss rate {p*100:4.0f} %: {math.ceil(n):3d} events = {n/1.5:4.1f} years of real switches or {math.ceil(n)} monthly drills")
