"""Pre-registered own test (run 20261218T1800): European small-cap value / profitability /
momentum tilts against the Developed-market and European-market total returns.

Data: Ken French Data Library CSVs (free; not committed). Usage:
    python3 -I tilt_test.py /path/to/dir/with/csvs
Checksums of the files used: data/inputs.sha256.
"""
import math
import sys
import os

D = sys.argv[1]


def read_block(fname, header_contains="Value Weighted Returns -- Monthly", first=None):
    lines = open(os.path.join(D, fname), encoding="latin-1").read().splitlines()
    out = {}
    i = 0
    if first is None:
        while header_contains not in lines[i]:
            i += 1
        i += 1
    else:
        while not lines[i].startswith(first):
            i += 1
    cols = [c.strip() for c in lines[i].split(",")[1:]]
    i += 1
    while i < len(lines):
        p = [x.strip() for x in lines[i].split(",")]
        if len(p) < 2 or not p[0].isdigit() or len(p[0]) != 6:
            break
        out[int(p[0])] = dict(zip(cols, [float(x) / 100 for x in p[1:]]))
        i += 1
    return out


bm = read_block("Europe_6_Portfolios_ME_BE-ME.csv")
op = read_block("Europe_6_Portfolios_ME_OP.csv")
mo = read_block("Europe_6_Portfolios_ME_Prior_12_2.csv")
eu = read_block("Europe_3_Factors.csv", first=",Mkt-RF")
dv = read_block("Developed_3_Factors.csv", first=",Mkt-RF")

print("columns BM:", list(next(iter(bm.values())).keys()))
print("columns OP:", list(next(iter(op.values())).keys()))
print("columns MO:", list(next(iter(mo.values())).keys()))

months = sorted(set(bm) & set(op) & set(mo) & set(eu) & set(dv))
print("sample", months[0], "to", months[-1], len(months), "months")


def col(d, name):
    return {m: d[m][name] for m in months}


V1 = col(bm, "SMALL HiBM")
op_cols = list(next(iter(op.values())).keys())
V2 = col(op, [c for c in op_cols if c.upper().startswith("SMALL") and "HI" in c.upper()][0])
mo_cols = list(next(iter(mo.values())).keys())
V4 = col(mo, [c for c in mo_cols if c.upper().startswith("SMALL") and "HI" in c.upper()][0])
RF = {m: dv[m]["RF"] for m in months}
DEV = {m: dv[m]["Mkt-RF"] + dv[m]["RF"] for m in months}
EUR = {m: eu[m]["Mkt-RF"] + eu[m]["RF"] for m in months}
SMALLMKT = {m: (bm[m]["SMALL LoBM"] + bm[m]["ME1 BM2"] + bm[m]["SMALL HiBM"]) / 3 for m in months}

# V3: 50/50 of V1 and V2, rebalanced at end of June (start of each July)
V3 = {}
w1 = w2 = 0.5
for m in months:
    if m % 100 == 7:
        tot = w1 + w2
        w1, w2 = 0.5 * tot, 0.5 * tot
    tot = w1 + w2
    r = (w1 * (1 + V1[m]) + w2 * (1 + V2[m])) / tot - 1
    w1 *= 1 + V1[m]
    w2 *= 1 + V2[m]
    V3[m] = r

series = {"V1 small value": V1, "V2 small profitab.": V2, "V3 50/50 (primary)": V3,
          "V4 small winners": V4, "Small 1/3 each BM": SMALLMKT,
          "Europe market": EUR, "Developed market": DEV}


def stats(s, ms):
    g = 1.0
    peak = 1.0
    mdd = 0.0
    for m in ms:
        g *= 1 + s[m]
        peak = max(peak, g)
        mdd = min(mdd, g / peak - 1)
    n = len(ms)
    cagr = g ** (12 / n) - 1
    rs = [s[m] for m in ms]
    mu = sum(rs) / n
    sd = math.sqrt(sum((x - mu) ** 2 for x in rs) / (n - 1))
    ex = [s[m] - RF[m] for m in ms]
    mue = sum(ex) / n
    sharpe = mue / sd * math.sqrt(12)
    return cagr, sd * math.sqrt(12), mdd, sharpe


def diff_t(a, b, ms):
    d = [math.log1p(a[m]) - math.log1p(b[m]) for m in ms]
    n = len(d)
    mu = sum(d) / n
    sd = math.sqrt(sum((x - mu) ** 2 for x in d) / (n - 1))
    return mu * 12, mu / (sd / math.sqrt(n)), sd * math.sqrt(12)


def rolling_share(a, b, ms, win=60):
    pos = tot = 0
    for i in range(0, len(ms) - win + 1):
        w = ms[i:i + win]
        ga = math.prod(1 + a[m] for m in w)
        gb = math.prod(1 + b[m] for m in w)
        tot += 1
        pos += ga > gb
    return pos, tot


periods = {
    "Full": months,
    "In-sample 1990-07..2009-12": [m for m in months if m <= 200912],
    "Hold-out 2010-01..": [m for m in months if m >= 201001],
    "Hold-out sub 2010-2016": [m for m in months if 201001 <= m <= 201612],
    "Hold-out sub 2017..": [m for m in months if m >= 201701],
}
for pname, ms in periods.items():
    print(f"\n=== {pname}: {ms[0]} to {ms[-1]} ({len(ms)} months) ===")
    print(f"{'series':22s} {'CAGR':>7s} {'vol':>6s} {'maxDD':>7s} {'Sharpe':>6s}")
    for k, s in series.items():
        c, v, dd, sh = stats(s, ms)
        print(f"{k:22s} {c*100:7.2f} {v*100:6.2f} {dd*100:7.1f} {sh:6.2f}")
    for ref in ("Developed market", "Europe market"):
        print(f"-- difference against {ref} (log, per year; t of monthly diff; tracking error; rolling 5y wins)")
        for k in ("V1 small value", "V2 small profitab.", "V3 50/50 (primary)", "V4 small winners", "Small 1/3 each BM"):
            mu, t, te = diff_t(series[k], series[ref], ms)
            pos, tot = rolling_share(series[k], series[ref], ms)
            print(f"   {k:22s} {mu*100:+6.2f} pp  t={t:+5.2f}  TE={te*100:5.2f}  5y wins {pos}/{tot}")

# calendar years of hold-out for V3 vs DEV
print("\nCalendar-year returns, hold-out (V3, Developed, Europe), %")
for y in range(2010, months[-1] // 100 + 1):
    ms = [m for m in months if m // 100 == y]
    f = lambda s: (math.prod(1 + s[m] for m in ms) - 1) * 100
    print(y, f"{f(V3):7.2f} {f(DEV):7.2f} {f(EUR):7.2f}", "(partial)" if len(ms) < 12 else "")
