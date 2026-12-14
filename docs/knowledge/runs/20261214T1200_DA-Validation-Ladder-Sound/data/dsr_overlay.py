#!/usr/bin/env python3
"""Own calculation (run 20261214T1200): probabilistic and deflated Sharpe ratio (Bailey and
Lopez de Prado 2014) of the MONTHLY EXCESS RETURN of the 50/50 partial SMA10 overlay over the
static equity/cash mix matched on volatility or on worst drawdown, using the simulation code and
data of run 20261214T0900 (Kenneth French data, USD, T-bill cash, before tax).

Usage: sh ../../20261214T0900_Partial-Overlay-Robustness-Long-Samples/data/fetch_data.sh <dir>
       python3 -I dsr_overlay.py <dir> > dsr_overlay.txt

Method:
  d_t = r_P50,t - r_static(w),t  (monthly); SR = mean/sd (monthly), annualised x sqrt(12).
  PSR(SR*) = Phi( (SR - SR*) sqrt(T-1) / sqrt(1 - g3 SR + (g4-1)/4 SR^2) )   [DSR paper, eq. for PSR]
  DSR = PSR(SR0) with SR0 = sqrt(V) * ((1-gamma) Z^-1(1-1/N) + gamma Z^-1(1-1/(N e)))
  V = variance of the Sharpe estimates across trials. Not observable here (most trials of the
  project were never logged); we use the null variance of the estimator, V = 1/T (monthly units),
  i.e. what N skill-less, independent trials would scatter like. Trials of the project are
  correlated, so N_eff < N_raw; we show N = 1, 5, 10, 20, 50, 100, 200.
"""
import sys, os, math
from statistics import NormalDist
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "20261214T0900_Partial-Overlay-Robustness-Long-Samples", "data"))
import long_sample_overlay as L  # noqa: E402

Z = NormalDist()
EG = 0.5772156649


def rets(v):
    return [v[0] - 1] + [v[k] / v[k - 1] - 1 for k in range(1, len(v))]


def moments(x):
    n = len(x); m = sum(x) / n
    s = math.sqrt(sum((a - m) ** 2 for a in x) / (n - 1))
    g3 = sum((a - m) ** 3 for a in x) / n / s ** 3
    g4 = sum((a - m) ** 4 for a in x) / n / s ** 4
    return n, m, s, g3, g4


def psr(sr, sr0, T, g3, g4):
    den = math.sqrt(max(1e-12, 1 - g3 * sr + (g4 - 1) / 4 * sr ** 2))
    return Z.cdf((sr - sr0) * math.sqrt(T - 1) / den)


def sr0(N, T):
    if N <= 1:
        return 0.0
    return math.sqrt(1 / T) * ((1 - EG) * Z.inv_cdf(1 - 1 / N) + EG * Z.inv_cdf(1 - 1 / (N * math.e)))


def interp_static(months, req, rf, w):
    lo, hi = math.floor(w * 100) / 100, math.ceil(w * 100) / 100
    a = rets(L.simulate(months, req, rf, "static", lo)[0])
    if hi == lo:
        return a
    b = rets(L.simulate(months, req, rf, "static", hi)[0]); f = (w - lo) / (hi - lo)
    return [x + f * (y - x) for x, y in zip(a, b)]


def analyse(name, months, req, rf, pooled):
    p = L.simulate(months, req, rf, "p50")[0]
    st = L.stats(p)
    out = []
    for lab, key in (("vol-matched", 1), ("DD-matched", 2)):
        w = L.match(months, req, rf, st[key], key)
        d = [a - b for a, b in zip(rets(p), interp_static(months, req, rf, w))]
        pooled[lab].append(d)
        T, m, s, g3, g4 = moments(d)
        sr = m / s
        row = f"{name:10} {lab:11} w={w*100:5.1f}% T={T:4d} mean={m*1200:+5.2f}pp/yr SRann={sr*math.sqrt(12):+.3f} t={sr*math.sqrt(T):+.2f} skew={g3:+.2f} kurt={g4:5.1f} | PSR(0)={psr(sr,0,T,g3,g4):.3f}"
        row += " | DSR N=" + " ".join(f"{N}:{psr(sr, sr0(N, T), T, g3, g4):.2f}" for N in (5, 10, 20, 50, 100, 200))
        out.append(row)
    return out


def main():
    d = sys.argv[1]
    pooled = {"vol-matched": [], "DD-matched": []}
    ff = L.french_factors(os.path.join(d, "F-F_Research_Data_Factors.csv"))
    rf = {m: ff[m][1] for m in ff}
    m = sorted(ff); lines = analyse("US", m, {k: ff[k][0] for k in m}, rf, pooled)
    # post-publication only (Faber 2007): 2007-01 onward
    m2 = [k for k in m if k >= "200512"]
    lines += analyse("US 2007+", m2, {k: ff[k][0] for k in m2}, rf, {"vol-matched": [], "DD-matched": []})
    dev = L.french_factors(os.path.join(d, "Developed_3_Factors.csv"))
    md = sorted(dev); lines += analyse("DEV", md, {k: dev[k][0] for k in md}, {k: dev[k][1] for k in md}, pooled)
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".Dat"):
            c = L.french_country(os.path.join(d, fn))
            mc = L.longest_run(sorted(k for k in c if k in rf))
            if len(mc) < 300:
                continue
            lines += analyse(fn[:-4], mc, c, rf, pooled)
    print("Excess of P50-SMA10 over matched static mix; monthly series; before tax. DSR uses V=1/T (null).")
    for l in lines:
        print(l)
    for lab, ds in pooled.items():
        # equal-weight average of the per-sample excess t-stats (not independent: countries correlate)
        ts = [ (sum(x)/len(x)) / math.sqrt(sum((a - sum(x)/len(x))**2 for a in x)/(len(x)-1)) * math.sqrt(len(x)) for x in ds]
        print(f"\n{lab}: samples {len(ts)}, t-stats > 2: {sum(t > 2 for t in ts)}, > 1: {sum(t > 1 for t in ts)}, < 0: {sum(t < 0 for t in ts)}, median t {sorted(ts)[len(ts)//2]:+.2f}")


if __name__ == "__main__":
    main()
