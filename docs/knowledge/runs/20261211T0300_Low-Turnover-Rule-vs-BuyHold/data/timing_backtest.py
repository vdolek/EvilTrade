#!/usr/bin/env python3
"""Own calculation (run 20261211T0300): long/cash timing rules on the US stock market,
before and after the publication of the rules. Standard library only.

Data: Kenneth R. French Data Library, "Fama/French 3 Factors" monthly CSV
(Mkt-RF and RF, in percent), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip
Download, unzip, and pass the CSV path as the first argument. The raw data is not stored in the
repository.

Rules (signal at month end t, position held during month t+1, no look-ahead):
  SMA10  : invested if total-return index > its 10-month simple moving average (Faber 2007), else T-bills
  TSMOM12: invested if the past 12-month excess return > 0 (long/cash version of Moskowitz-Ooi-Pedersen 2012), else T-bills
Costs: --cost is charged per switch (one side), as a fraction of the account.
This is US market (CRSP value-weighted), USD, before tax. It is not the VWCE benchmark.
"""
import csv, math, sys, argparse

def load(path):
    rows = []
    with open(path, newline="") as f:
        for r in csv.reader(f):
            if len(r) >= 5 and r[0].strip().isdigit() and len(r[0].strip()) == 6:
                rows.append((int(r[0]), float(r[1]) / 100, float(r[4]) / 100))
            elif rows and r and r[0].strip().startswith("Annual"):
                break
            elif rows and (not r or not r[0].strip()):
                break
    return rows  # (yyyymm, mkt_excess, rf)

def stats(rets, months_per_year=12):
    n = len(rets)
    wealth, peak, mdd = 1.0, 1.0, 0.0
    for r in rets:
        wealth *= 1 + r
        peak = max(peak, wealth)
        mdd = max(mdd, 1 - wealth / peak)
    cagr = wealth ** (months_per_year / n) - 1
    mean = sum(rets) / n
    sd = math.sqrt(sum((r - mean) ** 2 for r in rets) / (n - 1))
    return cagr, sd * math.sqrt(12), mdd

def run(rows, start, end, cost):
    # total-return index from the full history (signals need past data before start)
    tr, idx = [], 1.0
    for ym, mx, rf in rows:
        idx *= 1 + mx + rf
        tr.append(idx)
    out = {}
    for name in ("BH", "SMA10", "TSMOM12"):
        rets, ex_rets, switches, prev, months = [], [], 0, None, 0
        for i in range(12, len(rows)):
            ym, mx, rf = rows[i]
            if ym < start or ym > end:
                continue
            if name == "BH":
                pos = 1
            elif name == "SMA10":
                sma = sum(tr[i - 10:i]) / 10
                pos = 1 if tr[i - 1] > sma else 0
            else:
                past = 1.0
                for k in range(i - 12, i):
                    past *= 1 + rows[k][1]
                pos = 1 if past - 1 > 0 else 0
            r = (mx + rf) if pos else rf
            if prev is not None and pos != prev:
                switches += 1
                r -= cost
            prev = pos
            months += 1
            rets.append(r)
            ex_rets.append(r - rf)
        cagr, vol, mdd = stats(rets)
        exm = sum(ex_rets) / len(ex_rets)
        exsd = math.sqrt(sum((e - exm) ** 2 for e in ex_rets) / (len(ex_rets) - 1))
        sharpe = exm / exsd * math.sqrt(12)
        out[name] = dict(cagr=cagr, vol=vol, mdd=mdd, sharpe=sharpe,
                         switches_per_year=switches / (months / 12),
                         invested=None)
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--cost", type=float, default=0.0)
    a = ap.parse_args()
    rows = load(a.csv)
    print(f"data {rows[0][0]}..{rows[-1][0]}, months {len(rows)}, cost per switch {a.cost:.4f}")
    periods = [("Full 1927-01..2026-10", 192701, 209912),
               ("Pre-publication 1927-01..2006-12", 192701, 200612),
               ("Post-publication 2007-01..2026-10", 200701, 209912),
               ("Post-2009 2009-07..2026-10", 200907, 209912),
               ("Last 10 years 2016-11..2026-10", 201611, 209912)]
    for label, s, e in periods:
        res = run(rows, s, e, a.cost)
        print(f"\n{label}")
        print(f"{'rule':8} {'CAGR':>7} {'vol':>6} {'Sharpe':>7} {'maxDD':>6} {'switch/yr':>9}  CAGR-BH")
        for k, v in res.items():
            print(f"{k:8} {v['cagr']*100:6.2f}% {v['vol']*100:5.1f}% {v['sharpe']:7.2f} {v['mdd']*100:5.1f}% {v['switches_per_year']:9.2f}  {(v['cagr']-res['BH']['cagr'])*100:+6.2f}")
