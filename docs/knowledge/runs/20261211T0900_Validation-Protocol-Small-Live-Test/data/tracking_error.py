"""Tracking error of a 10-month SMA long/cash rule against buy and hold, US market.

Own calculation (run 20261211T0900). Input: Kenneth R. French data library,
F-F_Research_Data_Factors.csv (monthly Mkt-RF and RF in percent), from
https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip
(file created from the 202610 CRSP database). Download, unzip, pass the CSV path.
Rule: hold the market next month if the total-return index is above its 10-month simple
moving average at month end, else hold T-bills. 10 bps per switch. Before tax.
Output: yearly excess return (rule minus buy and hold) mean, standard deviation (tracking
error), information ratio and years needed for significance.
"""
import sys, math
from statistics import mean, stdev, NormalDist


def load(path):
    rows = []
    with open(path) as f:
        for line in f:
            p = [x.strip() for x in line.split(",")]
            if len(p) == 5 and p[0].isdigit() and len(p[0]) == 6:
                rows.append((int(p[0]), (float(p[1]) + float(p[4])) / 100, float(p[4]) / 100))
            elif rows and not (p[0].isdigit()):
                if len(rows) > 100:
                    break
    return rows


def run(rows, start, end, cost=0.001):
    idx = [1.0]
    for _, m, _ in rows:
        idx.append(idx[-1] * (1 + m))
    yearly = {}
    inv_prev = True
    for i, (ym, m, rf) in enumerate(rows):
        if i < 10:
            continue
        sma = sum(idx[i - 9:i + 1]) / 10
        inv = idx[i] > sma  # signal at end of month i-1 (idx[i] = level after month i-1)
        r = m if inv else rf
        if inv != inv_prev:
            r -= cost
        inv_prev = inv
        y = ym // 100
        if start <= y <= end:
            s, b = yearly.get(y, (1.0, 1.0))
            yearly[y] = (s * (1 + r), b * (1 + m))
    ex = [s - b for s, b in yearly.values()]
    return yearly, ex


def main():
    rows = load(sys.argv[1])
    z = NormalDist().inv_cdf(0.95) + NormalDist().inv_cdf(0.8)
    for a, b in [(1927, 2025), (1927, 2006), (2007, 2025), (2009, 2025)]:
        yearly, ex = run(rows, a, b)
        m, sd = mean(ex), stdev(ex)
        neg = sum(1 for e in ex if e < 0) / len(ex)
        print(f"{a}-{b}: {len(ex)} calendar years; mean yearly excess {m*100:+.2f} pp; "
              f"tracking error {sd*100:.1f} pp; IR {m/sd:+.2f}; share of years rule trails {neg*100:.0f} %; "
              f"t-stat {m/sd*math.sqrt(len(ex)):+.2f}")
        if m > 0:
            print(f"   years for alpha 5 % / power 80 % at this IR: {(z/(m/sd))**2:.0f}")
    print("Observed mean excess needed for significance after T years, TE of 1927-2025 (one-sided 5 %):")
    _, ex = run(rows, 1927, 2025)
    sd = stdev(ex)
    for T in (1, 3, 5, 10):
        print(f"   T={T:>2}: observed mean excess must exceed {1.645*sd/math.sqrt(T)*100:.1f} pp/yr")


if __name__ == "__main__":
    main()
