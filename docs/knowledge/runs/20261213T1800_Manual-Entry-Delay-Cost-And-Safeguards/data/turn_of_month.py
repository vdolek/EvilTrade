#!/usr/bin/env python3
"""Own calculation (run 20261213T1800): average daily MSCI ACWI net (EUR) return by trading-day
position relative to month end, 2001-01..2026-11. Day -1 = last trading day of the month,
+1 = first trading day of the next month. Explains why delayed ENTRIES miss return.
Usage: python3 -I turn_of_month.py <data dir>   (acwi_d_EUR.json from fetch_data.sh)"""
import json, sys, statistics as st, math
L = json.load(open(sys.argv[1] + "/acwi_d_EUR.json"))["indexes"]["INDEX_LEVELS"]
d = [(str(x["calc_date"]), x["level_eod"]) for x in L]
d = [(a, b) for a, b in d if a[4:8] != "0101" and a[4:8] != "1225"]  # drop near-flat holidays
r = [(d[i][0], d[i][1] / d[i - 1][1] - 1) for i in range(1, len(d))]
me = [i for i in range(len(r) - 1) if r[i][0][:6] != r[i + 1][0][:6]]
pos = {}
for k, i in enumerate(me):
    for off in range(-5, 6):
        j = i + off + (0 if off <= 0 else 0)
        # off<=0: day i+off is |off| days before the last day (off=0 -> last day, label -1)
        lab = off - 1 if off <= 0 else off
        if 0 <= j < len(r) and r[j][0] <= "20261130":
            pos.setdefault(lab, []).append(r[j][1])
allr = [x for _, x in r if _ <= "20261130"]
print(f"days {len(allr)}, mean daily return all days {st.mean(allr)*100:.4f} %")
print("pos   n    mean %   t")
for lab in sorted(pos):
    v = pos[lab]; m = st.mean(v); t = m / (st.stdev(v) / math.sqrt(len(v)))
    print(f"{lab:+3d} {len(v):4d}  {m*100:+.4f}  {t:+.2f}")
tom = pos[-1] + pos[1] + pos[2] + pos[3]
rest = [x for lab, v in pos.items() if lab not in (-1, 1, 2, 3) for x in v]
print(f"turn of month (-1..+3) mean {st.mean(tom)*100:+.4f} %/day; days -6..-2 and +4..+5 mean {st.mean(rest)*100:+.4f} %/day")
