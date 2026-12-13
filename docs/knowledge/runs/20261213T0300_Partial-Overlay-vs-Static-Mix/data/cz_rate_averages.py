#!/usr/bin/env python3
"""Own calculation: averages of the Eurostat CZ 1-month money-market rate (irt_st_m, IRT_M1).
Usage: python3 -I cz_rate_averages.py <dir with es_cz.csv>"""
import csv, os, sys
r = {x["TIME_PERIOD"]: float(x["OBS_VALUE"]) for x in csv.DictReader(open(os.path.join(sys.argv[1], "es_cz.csv"))) if x["OBS_VALUE"]}
for a, b in (("2000-02", "2026-11"), ("2009-07", "2026-11"), ("2013-01", "2017-12"), ("2016-12", "2026-11"), ("2026-01", "2026-11")):
    v = [r[k] for k in r if a <= k <= b]
    print(f"{a}..{b}: mean {sum(v)/len(v):.2f} %, min {min(v):.2f} %, max {max(v):.2f} %")
print(f"last {max(r)}: {r[max(r)]:.2f} %")
