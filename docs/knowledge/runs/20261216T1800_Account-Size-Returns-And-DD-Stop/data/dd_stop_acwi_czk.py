"""Own calculation (type `own`): the same 20 % drawdown-stop measurement as dd_stop_history.py on
the benchmark as a CZK investor sees it: MSCI ACWI net total return in EUR (end of month) times
the ECB monthly CZK/EUR rate (monthly AVERAGE, so turning points are smoothed a little).
After a stop the account earns a flat 2.44 % a year (2000 to 2026 Czech 1-month rate average,
BENCHMARK.md static-mix row). Exposure L financed at the same rate.
Inputs: argv[1] MSCI JSON (ACWI 892400, NETR, EUR, end of month), argv[2] ECB EXR M.CZK.EUR csv.
"""
import sys, json
import numpy as np
import pandas as pd
sys.path.insert(0, __import__("os").path.dirname(__file__))
lv = json.load(open(sys.argv[1]))["indexes"]["INDEX_LEVELS"]
eur = pd.Series({pd.Timestamp(str(r["calc_date"])).to_period("M"): r["level_eod"] for r in lv})
fx = pd.read_csv(sys.argv[2])[["TIME_PERIOD", "OBS_VALUE"]]
fx = pd.Series(fx.OBS_VALUE.values, index=pd.PeriodIndex(fx.TIME_PERIOD, freq="M"))
czk = (eur * fx).dropna()
r = czk.pct_change().dropna()
rf = (1.0244) ** (1 / 12) - 1
print(f"ACWI net TR in CZK, {r.index[0]} to {r.index[-1]}: geometric {((1+r).prod())**(12/len(r))-1:.2%}/yr, vol {r.std()*np.sqrt(12):.2%}")
w_all = np.cumprod(np.r_[1.0, 1 + r.values]); print(f"max drawdown (monthly) {np.min(w_all/np.maximum.accumulate(w_all)-1):.1%}")
for L in (1, 2, 3):
    rr = (L * (r.values - rf) + rf)
    out = []
    for years in (1, 3, 5, 10):
        n = 12 * years; hits = []; ratio = []
        for s in range(len(rr) - n + 1):
            w = np.cumprod(1 + rr[s:s + n]); peak = np.maximum.accumulate(np.r_[1.0, w])[1:]
            dd = w / peak - 1; hit = (dd <= -0.2).any(); hits.append(hit)
            if hit:
                i = np.argmax(dd <= -0.2); ratio.append(w[i] * (1 + rf) ** (n - 1 - i) / w[-1])
            else:
                ratio.append(1.0)
        ratio = np.array(ratio)
        out.append(f"{years}y: hit {np.mean(hits):5.1%}, stop/no-stop median {np.median(ratio):.3f} mean {ratio.mean():.3f} (n={len(hits)})")
    print(f"{L}x | " + " | ".join(out))
