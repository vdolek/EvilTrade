#!/usr/bin/env python3
"""Own calculation (run 20261213T0600): long-only relative-momentum rotation across five MSCI
regional equity indices, in CZK, against buy and hold of MSCI ACWI. Standard library only.
Raw data is NOT stored in the repository (MSCI terms); run fetch_data.sh first, then
    python3 -I rotation_backtest.py <data dir>

Universe (MSCI net total return, EUR, month-end): USA 984000, Europe 990500, Japan 939200,
Pacific ex Japan 991400, Emerging Markets 891800. Benchmark: ACWI 892400 (proxy for VWCE).
CZK returns = EUR index x ECB CZK/EUR end-of-period rate. Cash = Eurostat CZ 1-month rate.

Rule (signal at month end t from data up to t, held during month t+1):
  rank the five regions by past L-month return (L = 3, 6, 9, 12), hold the top N (1 or 2)
  in equal weight; with the absolute filter ("abs"), a selected region whose L-month return is
  below cash's L-month return is replaced by cash (dual-momentum style).
16 variants in total; all are reported (no selection), plus the median and the best.
Costs: one-way cost c on the traded share of the account at each rebalance (default 0.10 %:
0.05 % half spread for regional ETFs incl. EM/Pacific, no FX from an EUR balance; second run
0.20 % ~ 0.15 % FX on a CZK account + 0.05 %). Regional ETF TER 0.15 %/yr, ACWI/VWCE 0.14 %/yr.
Tax variants: "untaxed" (gross proceeds <= 100 000 CZK a year, small accounts) and "taxed":
15 % of every positive calendar-year return of the rotation (upper bound; the benchmark is held
> 3 years and untaxed). Losses are not carried forward (s. 10 ITA).
Periods: full 2002-01..2026-11 (first signal needs 12 months of NETR from 2000-12), 2002-2009,
2010-2026, 2014-2026 (after Asness-Moskowitz-Pedersen 2013 publication).
"""
import csv, json, math, sys, statistics as st

D = sys.argv[1] if len(sys.argv) > 1 else "raw"
REG = {"USA": "984000", "Europe": "990500", "Japan": "939200", "PacxJ": "991400", "EM": "891800"}
BM = "892400"

def msci(code, ccy="EUR"):
    L = json.load(open(f"{D}/{code}_{ccy}.json"))["indexes"]["INDEX_LEVELS"]
    return {str(x["calc_date"])[:6]: x["level_eod"] for x in L}

czk = {r["TIME_PERIOD"].replace("-", ""): float(r["OBS_VALUE"]) for r in csv.DictReader(open(f"{D}/ecb_czk.csv")) if r["OBS_VALUE"]}
cz1m = {r["TIME_PERIOD"].replace("-", ""): float(r["OBS_VALUE"]) for r in csv.DictReader(open(f"{D}/es_cz.csv")) if r["OBS_VALUE"]}

lv = {k: msci(c) for k, c in REG.items()}
bm = msci(BM)
months = sorted(set(bm) & set(czk) & set(cz1m) & set.intersection(*[set(v) for v in lv.values()]))

def r_czk(series, a, b):
    return series[b] * czk[b] / (series[a] * czk[a]) - 1

# identity check: calendar-year USD returns (compare with MSCI factsheets)
usd = {k: msci(c, "USD") for k, c in list(REG.items()) + [("ACWI", BM)]}
print("Identity check, calendar-year net USD returns (%):")
for y in ("2008", "2013", "2017", "2022"):
    p = str(int(y) - 1) + "12"; q = y + "12"
    print(" ", y, "  ".join(f"{k} {100*(v[q]/v[p]-1):6.1f}" for k, v in usd.items()))

def run(L, N, absf, cost, taxed, start, end):
    idx = [i for i, m in enumerate(months) if start <= m <= end]
    i0, i1 = idx[0], idx[-1]
    w_prev = {}
    val, bval = 1.0, 1.0
    path, bpath = [1.0], [1.0]
    rets, brets = [], []
    turnover = 0.0
    yr_start_val = 1.0
    for i in range(i0, i1):
        t, t1 = months[i], months[i + 1]
        if i - L < 0:
            raise SystemExit("not enough history")
        tl = months[i - L]
        mom = {k: lv[k][t] / lv[k][tl] - 1 for k in REG}  # EUR ranking = CZK ranking
        cash_l = 1.0
        for j in range(i - L, i):
            cash_l *= 1 + cz1m[months[j]] / 1200
        cash_l -= 1
        top = sorted(REG, key=lambda k: mom[k], reverse=True)[:N]
        w = {}
        for k in top:
            # absolute filter in CZK terms
            mk = lv[k][t] * czk[t] / (lv[k][tl] * czk[tl]) - 1
            key = "CASH" if (absf and mk < cash_l) else k
            w[key] = w.get(key, 0) + 1 / N
        keys = set(w) | set(w_prev)
        trade = sum(abs(w.get(k, 0) - w_prev.get(k, 0)) for k in keys) / 2  # one-way traded share
        if i == i0:
            trade = 1.0  # initial buy
        turnover += trade
        val *= 1 - cost * trade * (2 if i != i0 else 1)  # sell + buy legs (initial: buy only)
        g = 0.0
        for k, wk in w.items():
            g += wk * (cz1m[t] / 1200 if k == "CASH" else r_czk(lv[k], t, t1) - 0.0015 / 12)
        val *= 1 + g
        b = r_czk(bm, t, t1) - 0.0014 / 12
        bval *= 1 + b
        if i == i0:
            bval *= 1 - cost  # benchmark entry
        rets.append(g); brets.append(b)
        if taxed and t1.endswith("12"):
            gain = val / yr_start_val - 1
            if gain > 0:
                val -= 0.15 * gain * yr_start_val
            yr_start_val = val
        path.append(val); bpath.append(bval)
        w_prev = w
    val *= 1 - cost  # final sale
    bval *= 1 - cost
    if taxed:
        gain = val / yr_start_val - 1
        if gain > 0:
            val -= 0.15 * gain * yr_start_val
    yrs = (i1 - i0) / 12
    def mdd(p):
        pk, m = p[0], 0
        for x in p:
            pk = max(pk, x); m = min(m, x / pk - 1)
        return m
    return dict(cagr=val ** (1 / yrs) - 1, bcagr=bval ** (1 / yrs) - 1,
                vol=st.pstdev(rets) * math.sqrt(12), bvol=st.pstdev(brets) * math.sqrt(12),
                mdd=mdd(path), bmdd=mdd(bpath), switches=turnover / yrs, yrs=yrs, rets=rets, brets=brets)

PER = [("2002-2026", "200112", "202611"), ("2002-2009", "200112", "200912"),
       ("2010-2026", "200912", "202611"), ("2014-2026", "201312", "202611")]
VARS = [(L, N, a) for L in (3, 6, 9, 12) for N in (1, 2) for a in (False, True)]

for cost in (0.0010, 0.0020):
    for taxed in (False, True):
        print(f"\n=== one-way cost {cost*100:.2f} %, {'taxed 15 % of positive calendar-year return' if taxed else 'untaxed'} ===")
        print("variant            " + "".join(f"| {p:^30} " for p, _, _ in PER))
        print("                   " + "| CAGR  ACWI  diff  MDD   sw/y  " * len(PER))
        diffs = {p: [] for p, _, _ in PER}
        for L, N, a in VARS:
            row = f"L{L:<2} top{N} {'abs' if a else '   '}     "
            for p, s, e in PER:
                r = run(L, N, a, cost, taxed, s, e)
                d = r["cagr"] - r["bcagr"]; diffs[p].append(d)
                row += f"| {100*r['cagr']:5.1f} {100*r['bcagr']:5.1f} {100*d:+5.1f} {100*r['mdd']:5.0f} {r['switches']:4.1f}  "
            print(row)
        print("median diff        " + "".join(f"| {'':17}{100*st.median(diffs[p]):+5.1f}{'':8} " for p, _, _ in PER))
        print("variants ahead     " + "".join(f"| {'':17}{sum(d > 0 for d in diffs[p]):2d}/16{'':7} " for p, _, _ in PER))
        print("best / worst diff  " + "".join(f"| {'':11}{100*max(diffs[p]):+5.1f} / {100*min(diffs[p]):+5.1f}{'':6} " for p, _, _ in PER))

# benchmark stats and rolling 5-year windows for base cost, untaxed
r = run(12, 1, False, 0.001, False, "200112", "202611")
print(f"\nACWI 2002-2026 in CZK: CAGR {100*r['bcagr']:.1f} %, vol {100*r['bvol']:.1f} %, MDD {100*r['bmdd']:.0f} %")
print("\nRolling 60-month windows (cost 0.10 %, untaxed, gross of final sale): share of windows ahead of ACWI")
for L, N, a in VARS:
    rr = run(L, N, a, 0.001, False, "200112", "202611")
    g, b = rr["rets"], rr["brets"]
    ahead = n = 0
    for s in range(0, len(g) - 60 + 1):
        pg = math.prod(1 + x for x in g[s:s + 60]); pb = math.prod(1 + x for x in b[s:s + 60])
        ahead += pg > pb; n += 1
    print(f"L{L:<2} top{N} {'abs' if a else '   '}  {ahead}/{n} = {100*ahead/n:4.0f} %   vol {100*rr['vol']:.1f} %")

# Control: equal weight of the five regions, rebalanced monthly, no momentum (cost ignored).
# Separates "momentum" from "not holding the cap-weighted (US-heavy) index".
print("\nControl: equal-weight five regions (no momentum, no cost) vs ACWI, CAGR in CZK")
for p, s, e in PER:
    idx = [i for i, m in enumerate(months) if s <= m <= e]
    ew = bb = 1.0
    for i in range(idx[0], idx[-1]):
        t, t1 = months[i], months[i + 1]
        ew *= 1 + sum(r_czk(lv[k], t, t1) for k in REG) / 5 - 0.0015 / 12
        bb *= 1 + r_czk(bm, t, t1) - 0.0014 / 12
    y = (idx[-1] - idx[0]) / 12
    print(f"  {p}: equal-weight {100*(ew**(1/y)-1):5.1f} %, ACWI {100*(bb**(1/y)-1):5.1f} %")
