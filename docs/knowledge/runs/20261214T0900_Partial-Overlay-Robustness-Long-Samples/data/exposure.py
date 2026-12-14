#!/usr/bin/env python3
"""Own calculation (run 20261214T0900): share of months the SMA10 signal is invested, per sample,
so the average equity exposure of the 50/50 partial overlay is about 0.5 + 0.5 x this share.
Usage: python3 -I exposure.py <raw dir>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from long_sample_overlay import french_factors, french_country, longest_run  # noqa: E402
d = sys.argv[1]
ff = french_factors(os.path.join(d, "F-F_Research_Data_Factors.csv"))
series = {"US": {m: v[0] for m, v in ff.items()}}
dev = french_factors(os.path.join(d, "Developed_3_Factors.csv")); series["DEV"] = {m: v[0] for m, v in dev.items()}
for fn in sorted(os.listdir(d)):
    if fn.endswith(".Dat"):
        c = french_country(os.path.join(d, fn)); ms = longest_run(sorted(m for m in c if m in ff))
        if len(ms) >= 300:
            series[fn[:-4]] = {m: c[m] for m in ms}
for k, s in series.items():
    ms = sorted(s); idx = [1.0]
    for m in ms:
        idx.append(idx[-1] * (1 + s[m]))
    ins = [idx[i] > sum(idx[i - 9:i + 1]) / 10 for i in range(13, len(ms))]
    print(f"{k:10} invested {sum(ins)/len(ins)*100:5.1f}% of months -> P50 average equity about {50+50*sum(ins)/len(ins):4.1f}%")
