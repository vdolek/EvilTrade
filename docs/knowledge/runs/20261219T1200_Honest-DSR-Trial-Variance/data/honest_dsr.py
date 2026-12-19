"""Run 20261219T1200: honest DSR grid for the best candidates. Own calculation (low).
Usage: python3 -I honest_dsr.py <repo docs/knowledge>"""
import sys, os, math, statistics as st
K = sys.argv[1]
sys.path.insert(0, os.path.join(K, "tools"))
from backtest.dsr_honest import (classify_register, honest_v_annual, honest_dsr, effective_n,
                                 load_trials_csv, null_var_annual)
from backtest.harness import trial_count, min_track_record, expected_max_sr
here = os.path.dirname(os.path.abspath(__file__))

reg = classify_register(os.path.join(K, "trials.md"))
print("== Register (trials.md)")
print(f"trial_count() of harness: {trial_count(os.path.join(K, 'trials.md'))}")
for k in ("pre_2026_12_15",):
    print(f"{k}: {reg[k]}")
for k in ("candidate", "validation", "descriptive", "not_run", "result_of_registered"):
    print(f"{k}: {len(reg[k])}")
print(f"honest candidate trials M = {reg['n_candidate_total']}")
families = {"F1 index timing / drawdown control (pre-12-15: SMA10, TSMOM12, vol target, P50-SMA10, P50-TSMOM12, S60band, SMA200d x3, P50r; R1-R4, R2c, R2-1)": 16,
            "F2 regional rotation (16 variants, run 20261213T0600)": 16,
            "F3 managed futures standalone (TSMOM 1x, 50/50 sub-factors, L3)": 3,
            "F4 levered balanced (L1, L2)": 2,
            "F5 equity + trend overlay (L4, L4b, OV1-OV3)": 5,
            "F6 small-cap value/quality tilt (EU V1-V3)": 3,
            "F7 small-cap momentum (V4, M1)": 2}
print(f"families: {len(families)}, members {sum(families.values())} (check = M)")
for f, n in families.items():
    print(f"   {n:2d}  {f}")

rows = load_trials_csv(os.path.join(here, "trial_active_srs.csv"))
srs = [float(r["active_sr_annual"]) for r in rows]
yrs = [float(r["years"]) for r in rows]
va = honest_v_annual(srs, yrs)
fam = {}
for r in rows:
    fam.setdefault(r["family"], []).append(float(r["active_sr_annual"]))
fam_means = [st.mean(v) for v in fam.values()]
vf = honest_v_annual(fam_means, [16.8] * len(fam_means))
print("\n== Cross-trial variance of hold-out ACTIVE annual Sharpe ratios")
print(f"{len(rows)} trials with a hold-out active SR; mean {st.mean(srs):+.3f}, sd {st.pstdev(srs):.3f}")
print(f"V_emp (all trials) {va['v_emp']:.4f}/yr  | null 1/years {va['v_null']:.4f}/yr  | tau^2 (true dispersion) {va['tau2']:.4f}")
print(f"{len(fam_means)} family means {', '.join(f'{m:+.2f}' for m in fam_means)}; V_emp {vf['v_emp']:.4f}/yr")
print("legacy choices in annual units: 0.0055/month x12 = 0.066; 0.00978/month x12 = 0.117; 0.5^2 = 0.25; 0.25^2 = 0.0625; 0.1^2 = 0.01; null 1/T(=202 months) x12 = 0.0594")

V = {"null 1/yrs": va["v_null"], "emp all 14": va["v_emp"], "emp families": vf["v_emp"],
     "legacy 0.0055/m": 0.0055 * 12, "legacy 0.5^2": 0.25}
Nn = {"N=1": 1, "N=7 fam": 7, "N=14": 14, "N=47": reg["n_candidate_total"], "N=54": 54}
cands = [r for r in rows if r["trial"].split()[0] in ("L4", "L4b", "OV1") or "V4" in r["trial"] or "M1" in r["trial"]]
print("\n== DSR grid (hold-out active return; V in annual units converted to months)")
print(f"{'candidate':28s} {'SR/yr':>6s} " + " ".join(f"{n:>8s}" for n in Nn))
for vname, v in V.items():
    print(f"-- V = {vname} ({v:.4f}/yr); SR0/yr at N=7: {math.sqrt(12)*expected_max_sr(7, v/12):.3f}, N=47: {math.sqrt(12)*expected_max_sr(47, v/12):.3f}")
    for r in cands:
        sk = float(r["skew"]) if r["skew"] else 0.0
        ku = float(r["kurt"]) if r["kurt"] else 3.0
        T = int(round(float(r["years"]) * 12))
        out = [honest_dsr(float(r["active_sr_annual"]), T, 12, sk, ku, n, v)["dsr"] for n in Nn.values()]
        print(f"{r['trial'][:28]:28s} {float(r['active_sr_annual']):+6.2f} " + " ".join(f"{x:8.3f}" for x in out))

print("\n== Recommended convention: V = max(emp all, null) =", f"{va['v_used']:.4f}/yr, N = 7 families (sensitivity N = 47)")
v = va["v_used"]
for n in (7, 47):
    sr0 = math.sqrt(12) * expected_max_sr(n, v / 12)
    # hold-out active SR needed for DSR 0.95 over 16.83 years (normal returns)
    T = 202
    lo, hi = 0.0, 3.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if honest_dsr(mid, T, 12, 0, 3, n, v)["dsr"] < 0.95: lo = mid
        else: hi = mid
    mtr = min_track_record(0.3963 / math.sqrt(12), sr0 / math.sqrt(12), 0.04, 2.74) / 12
    print(f"N={n}: SR0 {sr0:.3f}/yr; active SR needed for DSR>=0.95 over 202 months {hi:.2f}/yr; "
          f"years M1 (SR 0.40) would need if its SR held: {mtr:.0f}")
print("\n== Eq. (9) effective N for M = 47 at average correlation rho")
for rho in (0.0, 0.3, 0.5, 0.7, 0.85):
    print(f"rho {rho:.2f}: N_eff {effective_n(47, rho):.1f}")
print("\n== JKP-style shrinkage of the hold-out active SR (posterior mean = kappa x estimate)")
tau2 = va["tau2"]
for r in cands:
    noise = null_var_annual(float(r["years"]))
    kappa = tau2 / (tau2 + noise) if tau2 > 0 else 0.0
    print(f"{r['trial'][:28]:28s} SR {float(r['active_sr_annual']):+.2f} -> kappa {kappa:.2f}, posterior {kappa*float(r['active_sr_annual']):+.2f}/yr")
