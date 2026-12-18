"""Run 20261218T1800: deflated Sharpe of the hold-out active returns (variant minus Developed
market) and the live record of the SPDR MSCI Europe Small Cap Value Weighted UCITS ETF (ZPRX)
converted to USD and compared with the French Developed and Europe markets.
Usage: python3 -I dsr_and_live.py <dir with French CSVs and dexuseu.csv> <repo docs/knowledge>
"""
import math, sys, os, statistics as st
D, K = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(K, "tools"))
from backtest.harness import dsr, expected_max_sr, trial_count  # noqa: E402

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tilt_load.py")).read())

ho = [m for m in months if m >= 201001]
res = {}
for k in ("V1 small value", "V2 small profitab.", "V3 50/50 (primary)", "V4 small winners"):
    a = [series[k][m] - DEV[m] for m in ho]
    mu, sd = st.mean(a), st.stdev(a)
    n = len(a)
    sk = sum(((x - mu) / sd) ** 3 for x in a) / n
    ku = sum(((x - mu) / sd) ** 4 for x in a) / n
    res[k] = (mu / sd, sk, ku, n)
srs = [v[0] for v in res.values()]
var_trials = st.pvariance(srs)
n_trials = trial_count(os.path.join(K, "trials.md")) + 4
print(f"trials (register + this run's 4): {n_trials}; variance of the 4 monthly SRs: {var_trials:.5f}")
print(f"expected max SR (monthly) under the null: {expected_max_sr(n_trials, var_trials):.4f}")
for k, (sr, sk, ku, n) in res.items():
    print(f"{k:22s} monthly IR {sr:+.4f} (annual {sr*math.sqrt(12):+.2f}), skew {sk:+.2f}, kurt {ku:.2f}, T={n}, "
          f"PSR(0)={dsr(sr, n, sk, ku, 1, var_trials):.3f}, DSR={dsr(sr, n, sk, ku, n_trials, var_trials):.3f}")

# ZPRX live record: calendar-year net returns in EUR from the PRIIPs past-performance file (19 Feb 2026)
zprx = {2016: 4.0, 2017: 13.0, 2018: -18.2, 2019: 26.9, 2020: -3.5, 2021: 28.3, 2022: -14.3,
        2023: 16.2, 2024: 5.2, 2025: 25.3}
fx = {}
for line in open(os.path.join(D, "dexuseu.csv")):
    p = line.strip().split(",")
    if len(p) == 2 and p[1] not in ("", "."):
        try:
            fx[p[0]] = float(p[1])
        except ValueError:
            pass
def ye(y):  # last available EUR/USD fixing of the year
    return [v for d, v in sorted(fx.items()) if d.startswith(str(y))][-1]
print("\nZPRX (EUR, net) converted to USD vs French Developed and Europe market (USD), %")
g = {"zprx": 1.0, "dev": 1.0, "eur": 1.0}
for y, r in zprx.items():
    usd = (1 + r / 100) * ye(y) / ye(y - 1) - 1
    ms = [m for m in months if m // 100 == y]
    dv = math.prod(1 + DEV[m] for m in ms) - 1
    eu = math.prod(1 + EUR[m] for m in ms) - 1
    g["zprx"] *= 1 + usd; g["dev"] *= 1 + dv; g["eur"] *= 1 + eu
    print(y, f"ZPRX {usd*100:7.2f}  Developed {dv*100:7.2f}  Europe {eu*100:7.2f}")
for k, v in g.items():
    print(f"{k}: 2016-2025 CAGR {(v ** (1/10) - 1)*100:.2f} %")
