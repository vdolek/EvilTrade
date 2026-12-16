"""Data-quality check of Binance Vision 1-minute kline files (run 20261216T0600).

Usage: python3 -I check_binance_klines.py FILE.csv [FILE.csv ...]
Reads the CSV (no header; open time in ms before 2025, in microseconds from 2025),
reports rows, expected minutes, missing minutes, longest gap, duplicate timestamps,
zero-volume bars and OHLC consistency. Raw data is not committed (CC BY-NC-SA 4.0 terms).
"""
import csv
import sys
from datetime import datetime, timezone


def check(path):
    ts, bad_ohlc, zero_vol = [], 0, 0
    with open(path, newline="") as f:
        for row in csv.reader(f):
            t = int(row[0])
            if t > 10**14:          # microseconds (spot data from 2025-01-01)
                t //= 1000
            o, h, l, c, v = map(float, row[1:6])
            if not (l <= min(o, c) <= max(o, c) <= h):
                bad_ohlc += 1
            if v == 0:
                zero_vol += 1
            ts.append(t)
    ts.sort()
    dup = len(ts) - len(set(ts))
    first, last = ts[0], ts[-1]
    expected = (last - first) // 60000 + 1
    gaps = []
    for a, b in zip(ts, ts[1:]):
        d = (b - a) // 60000 - 1
        if d > 0:
            gaps.append((d, a))
    gaps.sort(reverse=True)
    fmt = lambda ms: datetime.fromtimestamp(ms / 1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    print(f"{path}: rows={len(ts)} expected={expected} missing={expected - len(set(ts))} "
          f"gaps={len(gaps)} duplicates={dup} zero_volume={zero_vol} bad_ohlc={bad_ohlc} "
          f"first={fmt(first)} last={fmt(last)}")
    for d, a in gaps[:3]:
        print(f"  gap of {d} minutes after {fmt(a)}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        check(p)
