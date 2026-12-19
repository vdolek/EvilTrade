"""M1: long-only European small/mid winners (French Europe 25 ME x Prior 12-2, ME2 PRIOR5 + ME3 PRIOR5,
equal mix rebalanced monthly), gross, vs Developed market (VWCE proxy). Pre-registered in run
20261219T0600 and trials.md. Usage: python3 -I m1_test.py <dir with French CSVs>"""
import sys, os, math
D = sys.argv[1]

def read_block(fname, header_contains="Average Value Weighted Returns -- Monthly", first=None):
    lines = open(os.path.join(D, fname), encoding="latin-1").read().splitlines()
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
    out = {}
    while i < len(lines):
        p = [x.strip() for x in lines[i].split(",")]
        if len(p) < 2 or not p[0].isdigit() or len(p[0]) != 6:
            break
        out[int(p[0])] = dict(zip(cols, [float(x) / 100 for x in p[1:]]))
        i += 1
    return out

p25 = read_block("Europe_25_Portfolios_ME_Prior_12_2.csv")
p6 = read_block("Europe_6_Portfolios_ME_Prior_12_2.csv", header_contains="Value Weighted Returns -- Monthly")
eu = read_block("Europe_3_Factors.csv", first=",Mkt-RF")
dv = read_block("Developed_3_Factors.csv", first=",Mkt-RF")
months = sorted(set(p25) & set(p6) & set(eu) & set(dv))
assert all(p25[m]["ME2 PRIOR5"] > -0.99 and p25[m]["ME3 PRIOR5"] > -0.99 for m in months)
M1 = {m: 0.5 * (p25[m]["ME2 PRIOR5"] + p25[m]["ME3 PRIOR5"]) for m in months}
ME2W = {m: p25[m]["ME2 PRIOR5"] for m in months}
ME3W = {m: p25[m]["ME3 PRIOR5"] for m in months}
V4 = {m: p6[m]["SMALL HiPRIOR"] for m in months}
RF = {m: dv[m]["RF"] for m in months}
DEV = {m: dv[m]["Mkt-RF"] + dv[m]["RF"] for m in months}
EUR = {m: eu[m]["Mkt-RF"] + eu[m]["RF"] for m in months}

def stats(s, ms):
    g = peak = 1.0; mdd = 0.0
    for m in ms:
        g *= 1 + s[m]; peak = max(peak, g); mdd = min(mdd, g / peak - 1)
    n = len(ms); rs = [s[m] for m in ms]; mu = sum(rs) / n
    sd = math.sqrt(sum((x - mu) ** 2 for x in rs) / (n - 1))
    ex = [s[m] - RF[m] for m in ms]
    return g ** (12 / n) - 1, sd * math.sqrt(12), mdd, sum(ex) / n / sd * math.sqrt(12)

def diff_t(a, b, ms):
    d = [math.log1p(a[m]) - math.log1p(b[m]) for m in ms]
    n = len(d); mu = sum(d) / n
    sd = math.sqrt(sum((x - mu) ** 2 for x in d) / (n - 1))
    return mu * 12, mu / (sd / math.sqrt(n)), sd * math.sqrt(12), mu / sd * math.sqrt(12)

def rolling(a, b, ms, win):
    pos = tot = 0
    for i in range(len(ms) - win + 1):
        w = ms[i:i + win]
        tot += 1
        pos += math.prod(1 + a[m] for m in w) > math.prod(1 + b[m] for m in w)
    return pos, tot

series = {"M1 ME2+ME3 winners": M1, "ME2 winners": ME2W, "ME3 winners": ME3W,
          "V4 small winners (2x3)": V4, "Europe market": EUR, "Developed market": DEV}
periods = {"In-sample": [m for m in months if m <= 200912],
           "Hold-out": [m for m in months if m >= 201001],
           "Hold-out 2010-2016": [m for m in months if 201001 <= m <= 201612],
           "Hold-out 2017-": [m for m in months if m >= 201701],
           "Hold-out 2020-": [m for m in months if m >= 202001]}
print("sample", months[0], "to", months[-1])
for pn, ms in periods.items():
    print(f"\n=== {pn}: {ms[0]}..{ms[-1]} ({len(ms)} months) ===")
    for k, s in series.items():
        c, v, dd, sh = stats(s, ms)
        print(f"{k:24s} CAGR {c*100:6.2f}  vol {v*100:5.2f}  maxDD {dd*100:6.1f}  Sharpe {sh:5.2f}")
    for k in ("M1 ME2+ME3 winners", "ME2 winners", "ME3 winners", "V4 small winners (2x3)"):
        mu, t, te, ir = diff_t(series[k], DEV, ms)
        p5, t5 = rolling(series[k], DEV, ms, 60)
        p10, t10 = rolling(series[k], DEV, ms, 120) if len(ms) >= 120 else (0, 0)
        print(f"  vs Developed: {k:24s} {mu*100:+6.2f} pp/yr (log) t={t:+5.2f} TE={te*100:5.2f} IR={ir:+.2f} 5y wins {p5}/{t5} 10y wins {p10}/{t10}")
    mu, t, te, ir = diff_t(M1, EUR, ms)
    print(f"  vs Europe:    M1 {mu*100:+6.2f} pp/yr t={t:+5.2f}")
# worst calendar-year relative and absolute for M1 in hold-out
print("\nCalendar years (hold-out): M1, Developed, difference")
for y in range(2010, 2027):
    ms = [m for m in months if m // 100 == y]
    if not ms: continue
    a = math.prod(1 + M1[m] for m in ms) - 1; b = math.prod(1 + DEV[m] for m in ms) - 1
    print(f"{y} {a*100:7.2f} {b*100:7.2f} {(a-b)*100:+7.2f}" + ("  (partial)" if len(ms) < 12 else ""))
