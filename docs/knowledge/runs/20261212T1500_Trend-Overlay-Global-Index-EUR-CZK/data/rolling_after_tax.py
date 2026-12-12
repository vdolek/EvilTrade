#!/usr/bin/env python3
"""Own calculation (run 20261212T1500): rolling-window comparison of the trend rules with buy and
hold for a CZK investor on a CZK Trading 212 account, after costs and Czech tax.

Uses the same data and rules as global_trend_backtest.py (signal on the EUR index, money-market
cash, cost 0.17 % per side, TER 0.14 % while invested).
Tax model (Act 586/1992, s. 4(1)(t), (u), s. 10, s. 16; simplified):
  - each entry buys the whole account as one lot, each exit sells it all;
  - a calendar year's sales are tax-free if their gross proceeds total <= 100 000 CZK, or for a lot
    held > 3 years; otherwise 15 % on the year's net gain of the taxable sales (no loss carry-forward);
  - cash interest is taxed at 15 % (conservative; whether Trading 212 pays interest on CZK cash is
    not modelled);
  - buy and hold sells once at the end: tax-free after > 3 years, or if proceeds <= 100 000 CZK.
Output: for each horizon and start size, the share of monthly start dates in which the rule ends
with more money than buy and hold, the median and 10th/90th percentile of the difference in
yearly net return, and the median of each side's max drawdown within the window.
"""
import sys, os, math, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from global_trend_backtest import msci, ecb, eurostat, spliced_total_return

def positions(rule, sig, sig_cash, months, i):
    p = months[i - 1]
    if rule == "BH":
        return 1
    if rule == "SMA10":
        return 1 if sig[p] > sum(sig[months[k]] for k in range(i - 10, i)) / 10 else 0
    past = sig[p] / sig[months[i - 13]] - 1
    c12 = 1.0
    for k in range(i - 12, i):
        c12 *= 1 + sig_cash[months[k]]
    return 1 if past > c12 - 1 else 0

def simulate(rule, start_i, n, size, months, sig, sig_cash, idx, cash, cost=0.0017, ter=0.0014,
             tax=0.15, exempt=100000.0):
    value, pos, basis, entry_i = size, 0, 0.0, None
    year, proceeds, gains, interest = None, 0.0, 0.0, 0.0
    peak, mdd = size, 0.0
    def settle():
        nonlocal value, proceeds, gains, interest
        t = 0.0
        if proceeds > exempt and gains > 0:
            t += tax * gains
        t += tax * max(interest, 0.0)
        value -= t
        proceeds, gains, interest = 0.0, 0.0, 0.0
    for i in range(start_i, start_i + n):
        m = months[i]
        y = m[:4]
        if year is not None and y != year:
            settle()
        year = y
        want = positions(rule, sig, sig_cash, months, i)
        if want != pos:
            if want == 1:
                value *= 1 - cost; basis, entry_i = value, i
            else:
                value *= 1 - cost
                held_years = (i - entry_i) / 12
                if held_years <= 3:
                    proceeds += value; gains += value - basis
            pos = want
        if pos:
            value *= idx[m] / idx[months[i - 1]] - ter / 12
        else:
            inc = value * cash[m]; value += inc; interest += inc
        peak = max(peak, value); mdd = max(mdd, 1 - value / peak)
    # liquidate at the end
    if pos:
        value *= 1 - cost
        held_years = (start_i + n - entry_i) / 12
        if held_years <= 3:
            proceeds += value; gains += value - basis
    settle()
    return value, mdd

def pct(xs, q):
    xs = sorted(xs); k = (len(xs) - 1) * q; f = math.floor(k); c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("d"); a = ap.parse_args()
    D = lambda f: os.path.join(a.d, f)
    tr_eur, _ = spliced_total_return(msci(D("acwi_NETR_EUR.json")), msci(D("acwi_STRD_EUR.json")))
    czk = ecb(D("ecb_czk.csv"))
    eur_cash = {k: v / 100 / 12 for k, v in ecb(D("euribor1m.csv")).items()}
    cz_cash = {k: v / 100 / 12 for k, v in eurostat(D("es_cz.csv")).items()}
    months = sorted(m for m in tr_eur if m in czk and m in eur_cash and m in cz_cash)
    idx = {m: tr_eur[m] * czk[m] for m in months}
    print(f"MSCI ACWI net, CZK investor, monthly start dates from {months[13]}; data to {months[-1]}")
    for H in (3, 5, 10):
        n = H * 12
        starts = list(range(13, len(months) - n + 1))
        print(f"\nHorizon {H} years: {len(starts)} start dates ({months[starts[0]]}..{months[starts[-1]]}), overlapping")
        print(f"{'rule':8} {'size CZK':>9} {'rule>BH':>8} {'median d':>9} {'p10 d':>7} {'p90 d':>7} {'medDD rule':>10} {'medDD BH':>9} {'worstDD rule':>12} {'worstDD BH':>10}")
        for rule in ("SMA10", "TSMOM12"):
            for size in (2000, 50000, 100000):
                wins, diffs, ddr, ddb = 0, [], [], []
                for s in starts:
                    vr, mr = simulate(rule, s, n, size, months, tr_eur, eur_cash, idx, cz_cash)
                    vb, mb = simulate("BH", s, n, size, months, tr_eur, eur_cash, idx, cz_cash)
                    wins += vr > vb
                    diffs.append(((vr / size) ** (1 / H) - (vb / size) ** (1 / H)) * 100)
                    ddr.append(mr); ddb.append(mb)
                print(f"{rule:8} {size:9d} {wins/len(starts)*100:7.0f}% {pct(diffs,.5):+8.2f} {pct(diffs,.1):+7.2f} {pct(diffs,.9):+7.2f} "
                      f"{pct(ddr,.5)*100:9.1f}% {pct(ddb,.5)*100:8.1f}% {max(ddr)*100:11.1f}% {max(ddb)*100:9.1f}%")

if __name__ == "__main__":
    main()
