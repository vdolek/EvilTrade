"""Power of a forward paper test (run 20261220T1200). Own calculation, evidence type own (low).
Usage: python3 power.py  (run from repo root: imports docs/knowledge/tools/backtest/dsr_honest)"""
import math, random, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools/backtest"))
from dsr_honest import honest_dsr
from statistics import NormalDist
N01 = NormalDist()
Phi, Z = N01.cdf, N01.inv_cdf

print("== 1. Analytic power of the forward excess alone (active mean ~ N(delta, TE^2/T))")
for te in (9.4, 9.55):
    print(f"TE {te} pp/yr")
    print("delta  T(yrs)  P(excess>0)  P(t>1.645 one-sided)  SE of mean (pp/yr)")
    for d in (0, 1, 2, 3):
        for T in (1, 2, 3, 5, 10):
            se = te / math.sqrt(T)
            print(f"{d:5d}  {T:6d}  {Phi(d/se):11.3f}  {1-Phi(1.645 - d/se):20.3f}  {se:8.2f}")

print("\n== 2. Years needed for 80 % power at one-sided 5 % (T = ((z.95+z.80) TE/delta)^2)")
for te in (9.4, 9.55):
    for d in (1, 2, 3):
        print(f"TE {te} delta {d}: {((1.645+0.8416)*te/d)**2:6.1f} years")

print("\n== 3. Minimum track record length (Bailey & Lopez de Prado 2012, eq. for MinTRL),"
      " monthly, skew 0, kurt 3, target SR* = 0, 95 %")
for sr_a in (0.1, 0.2, 0.3, 0.4, 0.5):
    sr = sr_a / math.sqrt(12)
    mintrl = 1 + (1 - 0 * sr + (3 - 1) / 4 * sr ** 2) * (Z(0.95) / sr) ** 2
    print(f"active SR {sr_a:.1f}/yr -> MinTRL {mintrl:7.0f} months = {mintrl/12:5.1f} years")

print("\n== 4. Monte Carlo: honest DSR after appending forward months to the 202-month hold-out")
V, NF = 0.0838, 7
cands = {"M1 (SR 0.40, TE 9.4)": (0.3963, 9.4, 0.04, 2.74), "OV1 (SR 0.19, TE 9.55)": (0.19, 9.55, 0.0, 3.0)}
random.seed(20261220)
for name, (sr_h, te, sk, ku) in cands.items():
    base = honest_dsr(sr_h, 202, 12, sk, ku, NF, V)["dsr"]
    print(f"{name}: hold-out DSR {base:.3f}")
    mu_h = sr_h * te / 12  # monthly active mean pp implied by hold-out SR
    sd_m = te / math.sqrt(12)
    for d in (0, 1, 2, 3, sr_h * te):
        for Tm in (12, 24):
            hits, dsrs = 0, []
            for _ in range(4000):
                fw = [random.gauss(d / 12, sd_m) for _ in range(Tm)]
                mean = (mu_h * 202 + sum(fw)) / (202 + Tm)
                # combined SR: keep hold-out variance, approximate combined sd by te
                sr_c = mean / sd_m * math.sqrt(12)
                r = honest_dsr(sr_c, 202 + Tm, 12, sk, ku, NF, V)["dsr"]
                dsrs.append(r); hits += r >= 0.95
            dsrs.sort()
            print(f"  true delta {d:4.2f} pp, +{Tm} m: P(DSR>=0.95) {hits/4000:.3f}; median DSR {dsrs[2000]:.3f}; 90th pct {dsrs[3600]:.3f}")

print("\n== 5. Bayesian update (normal-normal) of the active mean after T forward years")
# prior for the true active SR: mean m0, sd tau (JKP-style, run 20261219T1200: tau^2 0.0234 -> tau 0.153;
# prior mean = posterior from history: M1 +0.11)
for m0, label in ((0.11, "M1 posterior after history"), (0.05, "OV1 posterior after history")):
    tau2 = 0.0234
    for T in (1, 2):
        se2 = 1 / T  # variance of annual SR estimate over T years
        k = tau2 / (tau2 + se2)
        for obs in (-0.5, 0.0, 0.5, 1.0):
            post = m0 + k * (obs - m0)
            print(f"{label}: T={T} observed active SR {obs:+.1f} -> posterior {post:+.3f} (weight on forward {k:.3f})")

print("\n== 6. Sequential probability ratio test (Wald), H0 delta=0 vs H1 delta=2 pp, alpha=beta=0.10")
for te in (9.4,):
    s2 = (te ** 2) / 12  # monthly variance pp^2
    d1 = 2 / 12
    A, B = math.log(0.9 / 0.1), math.log(0.1 / 0.9)
    # expected log-LR increment per month under H1 = d1^2/(2 s2); under H0 = -d1^2/(2 s2)
    inc = d1 ** 2 / (2 * s2)
    print(f"TE {te}: expected months to accept H1 if true ~ {A/inc:6.0f}; to accept H0 if true ~ {-B/inc:6.0f}")
