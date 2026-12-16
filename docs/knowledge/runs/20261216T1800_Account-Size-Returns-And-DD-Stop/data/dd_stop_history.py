"""Own calculation (evidence type `own`, PROTOCOL 4.7, pre-registered in the start commit).
How often would the user's rule "stop all trading at a 20 % drawdown from the account's peak"
have triggered, and what did "stop and stay in cash" cost against no stop?

Inputs (not committed; provider licences; fetch with fetch_inputs.sh, sha256 in inputs.sha256):
  argv[1] Kenneth French F-F_Research_Data_Factors_daily.csv   (US total market, daily, 1926-)
  argv[2] Kenneth French Developed_3_Factors.csv              (developed markets, monthly, 1990-)
  argv[3] AQR Time-Series-Momentum-Factors-Monthly.xlsx      (TSMOM factor, excess over cash)
Return of exposure L: r = L * (Mkt-RF) + RF (leverage financed at the T-bill rate, rebalanced
every period). Windows start at every month start; the peak is measured from the window start
(the live account's inception). After a stop the account earns RF until the window ends.
"""
import sys
import numpy as np
import pandas as pd

LEV_TSMOM = 3.84    # run 20261216T0900 (unreviewed): MOP 2012 gross notional
LEV_EQCM = 1.745

def french(path, daily):
    rows = []
    for line in open(path, encoding="latin-1"):
        p = [s.strip() for s in line.split(",")]
        n = 8 if daily else 6
        if len(p) >= 5 and len(p[0]) == n and p[0].isdigit():
            rows.append((p[0], float(p[1]) / 100, float(p[-1]) / 100))
        elif rows and not (len(p) >= 5 and p[0].isdigit()):
            if not daily:  # monthly file: stop at the annual block
                break
    df = pd.DataFrame(rows, columns=["d", "XS", "RF"])
    df["d"] = pd.to_datetime(df["d"], format="%Y%m%d" if daily else "%Y%m")
    return df.set_index("d")

def windows(xs, rf, L, years, ppy, starts):
    n = int(round(years * ppy))
    r = (L * xs + rf).to_numpy()
    rfv = rf.to_numpy()
    hit, ratio = [], []
    for s in starts:
        if s + n > len(r):
            break
        w = np.cumprod(1 + r[s:s + n])
        peak = np.maximum.accumulate(np.concatenate([[1.0], w]))[1:]
        dd = w / peak - 1
        idx = np.argmax(dd <= -0.20) if (dd <= -0.20).any() else -1
        hit.append(idx >= 0)
        if idx >= 0:
            stopped = w[idx] * np.prod(1 + rfv[s + idx + 1:s + n])
        else:
            stopped = w[-1]
        ratio.append(stopped / w[-1])
    return np.array(hit), np.array(ratio)

def month_starts(index):
    m = index.to_period("M")
    return list(np.flatnonzero(np.r_[True, m[1:] != m[:-1]]))

def report(name, xs, rf, ppy, levs=(1, 2, 3)):
    starts = month_starts(xs.index) if ppy > 12 else list(range(len(xs)))
    print(f"\n## {name}: {xs.index[0].date()} to {xs.index[-1].date()}, {'daily' if ppy > 12 else 'monthly'}")
    print("  L  | share of windows hitting -20 % within 1y / 3y / 5y | stop-and-flat vs no stop, 5y: median, mean ratio, share where stop better | 10y: median, mean")
    for L in levs:
        h = [windows(xs, rf, L, y, ppy, starts)[0].mean() for y in (1, 3, 5)]
        _, r5 = windows(xs, rf, L, 5, ppy, starts)
        _, r10 = windows(xs, rf, L, 10, ppy, starts)
        print(f"  {L}x | {h[0]:6.1%} {h[1]:6.1%} {h[2]:6.1%} | {np.median(r5):.3f} {r5.mean():.3f} {(r5 > 1).mean():5.1%} | {np.median(r10):.3f} {r10.mean():.3f}"
              f"  (windows 1y/5y/10y: {len(windows(xs, rf, L, 1, ppy, starts)[0])}/{len(r5)}/{len(r10)})")

us = french(sys.argv[1], daily=True)
report("US total market (French), full sample", us.XS, us.RF, 252)
u90 = us[us.index >= "1990-07-01"]
report("US total market (French), 1990-07 onward", u90.XS, u90.RF, 252)
dev = french(sys.argv[2], daily=False)
report("Developed markets (French), monthly", dev.XS, dev.RF, 12)
# US monthly from daily, same period as developed: shows how much monthly data understates
um = (1 + u90.XS + u90.RF).resample("MS").prod() - 1
urf = (1 + u90.RF).resample("MS").prod() - 1
report("US total market, monthly compounding of the daily data, 1990-07 onward", um - urf, urf, 12, levs=(1,))

x = pd.read_excel(sys.argv[3], header=None)
hdr = x.index[x[1].astype(str).eq("TSMOM")][0]
t = x.iloc[hdr + 1:, :6].dropna(subset=[0])
t.columns = ["date", "ALL", "CM", "EQ", "FI", "FX"]
t["d"] = pd.to_datetime(t["date"]).dt.to_period("M").dt.to_timestamp()
t = t.set_index("d").drop(columns="date").astype(float)
j = t.join(dev[["RF"]], how="inner")
report("AQR TSMOM all markets scaled to 1x (/3.84), monthly", j.ALL / LEV_TSMOM, j.RF, 12)
report("AQR TSMOM equity+commodity 50/50 scaled to 1x (/1.745), monthly", (j.EQ + j.CM) / 2 / LEV_EQCM, j.RF, 12)
report("AQR TSMOM all markets at published leverage (about 3.8x), monthly", j.ALL, j.RF, 12, levs=(1,))
for nm, s in [("TSMOM_ALL_1x", j.ALL / LEV_TSMOM), ("TSMOM_EQCM_1x", (j.EQ + j.CM) / 2 / LEV_EQCM), ("DEV_MKT", dev.XS)]:
    tot = s + (j.RF if nm != "DEV_MKT" else dev.RF)
    print(f"{nm}: {tot.index[0].date()}..{tot.index[-1].date()} geometric total {((1+tot).prod())**(12/len(tot))-1:.2%}/yr, vol {tot.std()*np.sqrt(12):.2%}")
