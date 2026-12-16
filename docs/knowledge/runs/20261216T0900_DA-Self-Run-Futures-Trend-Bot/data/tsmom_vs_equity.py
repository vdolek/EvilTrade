"""Own calculation (evidence type `own`): AQR's public TSMOM factor returns (MOP 2012 method,
excess over cash, gross of transaction costs, about 3.8x gross notional per own estimate)
against the Fama-French market excess return (developed markets and US), before and after the
MOP 2012 publication, and scaled to a 1x gross-notional cap.

Inputs (not committed; licences of the providers; download with fetch_inputs.sh):
  argv[1] AQR "Time Series Momentum: Factors, Monthly" xlsx
  argv[2] Kenneth French Developed_3_Factors.csv
  argv[3] Kenneth French F-F_Research_Data_Factors.csv
Usage: python3 -I tsmom_vs_equity.py tsmom.xlsx Developed_3_Factors.csv F-F_Research_Data_Factors.csv
"""
import sys, math
import pandas as pd

LEV_ALL = 3.84   # notional_from_mop_table1.txt, all instruments
LEV_EQCM = 1.745 # 50/50 mix of the EQ (2.07x) and CM (1.42x) sub-factors

x = pd.read_excel(sys.argv[1], header=None)
hdr = x.index[x[1].astype(str).eq("TSMOM")][0]
t = x.iloc[hdr + 1:, :6].dropna(subset=[0])
t.columns = ["date", "ALL", "CM", "EQ", "FI", "FX"]
t["ym"] = pd.to_datetime(t["date"]).dt.strftime("%Y%m").astype(int)
t = t.set_index("ym").drop(columns="date").astype(float)

def ff(path):
    rows = []
    for line in open(path, encoding="latin-1"):
        p = [s.strip() for s in line.split(",")]
        if len(p) >= 5 and len(p[0]) == 6 and p[0].isdigit():
            rows.append((int(p[0]), float(p[1]) / 100, float(p[-1]) / 100))
        elif rows and len(p[0]) == 4:   # annual block starts
            break
    return pd.DataFrame(rows, columns=["ym", "MKT", "RF"]).set_index("ym")
dev = ff(sys.argv[2]).rename(columns={"MKT": "DEV_MKT", "RF": "RF"})
us = ff(sys.argv[3]).rename(columns={"MKT": "US_MKT", "RF": "RF_US"})
d = t.join(dev, how="inner").join(us, how="inner")
# Check (run log): an OLS fit of ALL on the four sub-factors gives weights 0.41 CM, 0.16 EQ, 0.19 FI,
# 0.23 FX (sum 1.00), close to instrument counts 24/9/13/9 of 55: ALL is an equal-weighted average over
# instruments, so its gross notional is mean(40%/sigma) over instruments (3.84x).
d["ALL_1x"] = d["ALL"] / LEV_ALL
d["EQCM"] = (d["EQ"] + d["CM"]) / 2         # simple 50/50 mix of the two sub-factors
d["EQCM_1x"] = d["EQCM"] / LEV_EQCM

def stats(r):
    n = len(r); ar = r.mean() * 12; vol = r.std() * math.sqrt(12)
    w = (1 + r).cumprod(); dd = (w / w.cummax() - 1).min()
    geo = w.iloc[-1] ** (12 / n) - 1
    return ar, geo, vol, ar / vol if vol else float("nan"), dd
cols = ["DEV_MKT", "US_MKT", "ALL", "ALL_1x", "EQ", "CM", "FI", "FX", "EQCM", "EQCM_1x"]
periods = {"1990-07 to 2026-05 (full overlap)": (199007, 202605),
           "1990-07 to 2009-12 (MOP sample end)": (199007, 200912),
           "2010-01 to 2026-05 (after MOP sample)": (201001, 202605),
           "2012-06 to 2026-05 (after JFE publication)": (201206, 202605),
           "2016-01 to 2026-05 (last ~10 years)": (201601, 202605)}
print("Monthly excess returns over cash (RF). ALL_1x = ALL / %.2f; EQCM = 0.5*(EQ+CM); EQCM_1x = EQCM / %.3f" % (LEV_ALL, LEV_EQCM))
print("Columns: arithmetic mean p.a., geometric p.a., volatility p.a., Sharpe, max drawdown (of the excess-return index)")
for name, (a, b) in periods.items():
    s = d.loc[a:b]
    print(f"\n{name}: {len(s)} months; mean RF (French) {s['RF'].mean()*12:.2%} p.a.")
    for c in cols:
        ar, geo, vol, sr, dd = stats(s[c])
        print(f"  {c:8s} arith {ar:7.2%}  geo {geo:7.2%}  vol {vol:6.2%}  Sharpe {sr:5.2f}  maxDD {dd:7.1%}")
    print(f"  corr(ALL, DEV_MKT) = {s['ALL'].corr(s['DEV_MKT']):.2f};  corr(EQCM, DEV_MKT) = {s['EQCM'].corr(s['DEV_MKT']):.2f}")
# calendar-year table after the MOP sample, developed market vs TSMOM (excess returns)
print("\nCalendar-year compounded excess returns (DEV_MKT, ALL, ALL_1x, EQCM_1x), 2010-2025:")
for y in range(2010, 2026):
    s = d.loc[y * 100 + 1:y * 100 + 12]
    f = lambda c: (1 + s[c]).prod() - 1
    print(f"  {y}: DEV {f('DEV_MKT'):7.1%}  TSMOM {f('ALL'):7.1%}  TSMOM_1x {f('ALL_1x'):6.1%}  EQCM_1x {f('EQCM_1x'):6.1%}")
yrs = [y for y in range(2010, 2026)]
beat = sum(1 for y in yrs if (1 + d.loc[y*100+1:y*100+12]['ALL']).prod() > (1 + d.loc[y*100+1:y*100+12]['DEV_MKT']).prod())
print(f"Years 2010-2025 in which unscaled TSMOM (≈3.8x notional) beat developed equities (excess): {beat} of {len(yrs)}")
