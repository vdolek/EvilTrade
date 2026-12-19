"""Own calculation (evidence type `own`, PROTOCOL 4.7), pre-registered in the start commit of run
20261219T0300_Stop-Form-Absolute-vs-Relative.

Part A  Monte Carlo calibration of relative kill rules. Log wealth of the bot relative to buy and
        hold X_t = mu*t + sigma*W_t, monthly steps, 10 years, 200 000 paths per sigma (common random
        numbers across mu). K1: kill when the ratio is d below its running peak (1 - exp(-(max X - X)) >= d).
        K2: kill when the ratio is b below its start (1 - exp(-min X) ... i.e. exp(X) <= 1 - b).
        Threshold = smallest value on a 0.5-point grid with kill rate <= 10 % at mu = +1 (and +2).
        K2 is checked against the closed-form first-passage probability of Brownian motion.
Part A2 Block bootstrap (12-month blocks) of the real monthly log active returns of the 10-month SMA
        timing rule vs US buy and hold (French monthly, 10 bps a switch), demeaned, shifted to mu.
Part B  Stop forms on history (same inputs and sha256 as runs 20261217T0300 / 20261218T0300):
        designs D-core (1x index) and D-sma (SMA10 timing); forms F0 none, F1 absolute 20 % with one
        R2 restart (second stop stays flat), F2 relative K1 on the strategy's shadow equity vs buy and
        hold at the Part A threshold for mu = +1 and the design's sigma (on kill: fall back to 1x index
        for good), F3 = F1 and F2 together (F2 watches the unstopped shadow strategy, F1 the account).

Inputs (not committed): argv[1] F-F_Research_Data_Factors_daily.csv, argv[2] Developed_3_Factors.csv,
argv[3] F-F_Research_Data_Factors.csv (monthly). Run with python3 -I.
"""
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 3)[0] + "/20261217T0300_Restart-Rule-After-DD-Stop/data")
from restart_rules import french, prep  # noqa: E402  (repo code, run 20261217T0300)

COST = 0.001
STOP = 0.20
RNG = np.random.default_rng(20261219)
MUS = [0.02, 0.01, 0.0, -0.01, -0.02, -0.04]
SIGMAS = [0.02, 0.04, 0.06, 0.08, 0.10, 0.12]
N_PATHS = 200_000
MONTHS = 120
GRID = np.arange(0.005, 0.95, 0.005)


def paths_stats(mu, sigma, Z):
    """Return per-path max drawdown of the ratio (K1), max shortfall from start (K2), and first-hit helpers."""
    X = np.cumsum(mu / 12 + sigma / math.sqrt(12) * Z, axis=1)
    X = np.concatenate([np.zeros((X.shape[0], 1)), X], axis=1)
    peak = np.maximum.accumulate(X, axis=1)
    dd_log = peak - X  # >= 0
    return X, dd_log


def calibrate(stat, target=0.10):
    """Smallest grid threshold d (ratio terms) with P(stat_ratio >= d) <= target."""
    for d in GRID:
        if np.mean(stat >= d - 1e-12) <= target:
            return d
    return float("nan")


def first_hit_month(dd_ratio_path_bool):
    hit = dd_ratio_path_bool.any(axis=1)
    t = np.where(hit, dd_ratio_path_bool.argmax(axis=1), -1)
    return hit, t


def closed_form_k2(mu, sigma, T, b):
    """P(min_{t<=T} X_t <= -a), X = mu t + sigma W, a = -log(1-b)."""
    a = -math.log(1 - b)
    from math import erf, exp, sqrt
    Phi = lambda x: 0.5 * (1 + erf(x / sqrt(2)))
    s = sigma * sqrt(T)
    return Phi((-a - mu * T) / s) + exp(-2 * mu * a / sigma ** 2) * Phi((-a + mu * T) / s)


def part_a(extra_sigmas=()):
    print("# Part A: Monte Carlo calibration (Brownian log relative wealth, monthly, 10 years, 200 000 paths)")
    print("Thresholds are falls of the bot/buy-and-hold ratio in percent; kill rates in percent of 10-year windows.")
    out = {}
    for sigma in list(SIGMAS) + list(extra_sigmas):
        Z = RNG.standard_normal((N_PATHS, MONTHS))
        stats = {}
        for mu in MUS:
            X, dd_log = paths_stats(mu, sigma, Z)
            k1 = 1 - np.exp(-dd_log.max(axis=1))
            k2 = 1 - np.exp(np.minimum(X.min(axis=1), 0))
            stats[mu] = (k1, k2, dd_log, X)
        res = {}
        for rule, j in (("K1", 0), ("K2", 1)):
            for cal_mu in (0.01, 0.02):
                d = calibrate(stats[cal_mu][j])
                rates = {mu: np.mean(stats[mu][j] >= d - 1e-12) for mu in MUS}
                # median month of the kill among killed paths
                med = {}
                for mu in MUS:
                    if j == 0:
                        hitmat = (1 - np.exp(-stats[mu][2])) >= d - 1e-12
                    else:
                        hitmat = (1 - np.exp(np.minimum(stats[mu][3], 0))) >= d - 1e-12
                    hit, t = first_hit_month(hitmat)
                    med[mu] = np.median(t[hit]) / 12 if hit.any() else float("nan")
                res[(rule, cal_mu)] = (d, rates, med)
        out[sigma] = res
        print(f"\n## tracking error sigma = {sigma:.1%}  (sigma*sqrt(10) = {sigma*math.sqrt(10):.1%})")
        print("rule  calibrated at | threshold | threshold / (sigma sqrt10) | kill rate for mu = " + " / ".join(f"{m:+.0%}" for m in MUS) + " | median years to kill (same mu order)")
        for (rule, cal_mu), (d, rates, med) in res.items():
            print(f"{rule}   mu={cal_mu:+.0%}      | {d:6.1%}    | {(-math.log(1-d))/(sigma*math.sqrt(10)):5.2f} (log) | "
                  + " / ".join(f"{100*rates[m]:5.1f}" for m in MUS) + " | "
                  + " / ".join(f"{med[m]:4.1f}" for m in MUS))
        d = res[("K2", 0.01)][0]
        print("K2 closed-form check at that threshold: " + " / ".join(
            f"{100*closed_form_k2(m, sigma, 10, d):5.1f}" for m in MUS) + "  (continuous monitoring; MC is monthly, so slightly lower)")
    return out


def calibrate_k1_for(sigma, mu=0.01):
    Z = RNG.standard_normal((N_PATHS, MONTHS))
    X, dd_log = paths_stats(mu, sigma, Z)
    return calibrate(1 - np.exp(-dd_log.max(axis=1)))


def sma_monthly_active(path_monthly):
    D = prep(french(path_monthly, daily=False), daily=False)
    r, rf, above = D["r"], D["rf"], D["above"]
    w = np.r_[np.nan, above[:-1].astype(float)]  # decided at month-end t-1, same-close fill (monthly convention)
    valid = ~np.isnan(w)
    w = w[valid]; r = r[valid]; rf = rf[valid]
    sw = np.abs(np.diff(np.r_[w[0], w]))
    rs = w * r + (1 - w) * rf - COST * sw
    a = np.log1p(rs) - np.log1p(r)
    return a, D["idx"][valid]


def part_a2(a, thresholds):
    print("\n# Part A2: block bootstrap of SMA10 active returns (US monthly), 12-month blocks, 50 000 paths")
    sig = a.std(ddof=1) * math.sqrt(12)
    print(f"real active log return: mean {a.mean()*12:+.2%} a year, tracking error {sig:.2%}, skew {((a-a.mean())**3).mean()/a.std()**3:+.2f}, n={len(a)} months")
    base = a - a.mean()
    nb = MONTHS // 12
    starts = np.arange(len(base) - 12)
    for mu in (0.01, 0.0, -0.02):
        idx = RNG.choice(starts, size=(50_000, nb))
        blocks = (idx[:, :, None] + np.arange(12)[None, None, :]).reshape(50_000, -1)
        X = np.cumsum(base[blocks] + mu / 12, axis=1)
        X = np.concatenate([np.zeros((X.shape[0], 1)), X], axis=1)
        k1 = 1 - np.exp(-(np.maximum.accumulate(X, axis=1) - X).max(axis=1))
        print(f"mu = {mu:+.0%}: K1 kill rate at Brownian threshold {thresholds['K1']:.1%}: {np.mean(k1 >= thresholds['K1']):.1%}; "
              f"bootstrap's own 10 % threshold {calibrate(k1) if mu == 0.01 else float('nan'):.1%}")
    return sig


def make_weights(D, design):
    n = len(D["r"])
    if design == "core":
        return np.ones(n)
    wt = np.ones(n); state = 1.0; sched = {}
    for t in range(n):
        if D["me"][t] and t + 1 + D["lag"] < n:
            sched[t + 1 + D["lag"]] = 1.0 if D["above"][t] else 0.0
    for t in range(n):
        if t in sched:
            state = sched[t]
        wt[t] = state
    return wt


def sim(D, s, e, wstrat, form, d_rel):
    r, rf, lag, me, above = D["r"], D["rf"], D["lag"], D["me"], D["above"]
    eq = 1.0; peak = 1.0; w = wstrat[s]
    sh = 1.0; bh = 1.0; rpeak = 1.0; wsh = wstrat[s]  # shadow strategy (unstopped) and buy and hold
    killed = False; kill_pend = None
    stopped = False; restarts = 0; waiting = False
    pend = None
    events = 0; abs_stops = 0
    minv = 1.0
    for t in range(s, e):
        # shadow strategy and fallback
        tgt_sh = 1.0 if killed else wstrat[t]
        if tgt_sh != wsh:
            sh -= COST * abs(tgt_sh - wsh) * sh; wsh = tgt_sh
        sh *= 1 + wsh * r[t] + (1 - wsh) * rf[t]
        bh *= 1 + r[t]
        # account
        if pend is not None and pend[1] == t:
            stopped = pend[0]; pend = None
        tgt = 0.0 if stopped else tgt_sh
        if tgt != w:
            eq -= COST * abs(tgt - w) * eq; w = tgt
        eq *= 1 + w * r[t] + (1 - w) * rf[t]
        minv = min(minv, eq)
        peak = max(peak, eq)
        if kill_pend is not None and kill_pend == t:
            killed = True; kill_pend = None
        if t == e - 1:
            break
        apply_at = t + 1 + lag
        if form in ("F2", "F3") and not killed and kill_pend is None:
            ratio = sh / bh
            rpeak = max(rpeak, ratio)
            if ratio <= rpeak * (1 - d_rel) and apply_at < e:
                kill_pend = apply_at; events += 1
        if form in ("F1", "F3") and pend is None:
            if not stopped and w > 0 and eq <= peak * (1 - STOP):
                abs_stops += 1
                if apply_at < e:
                    pend = (True, apply_at)
                if restarts >= 1:
                    waiting = True; events += 1
            elif stopped and not waiting and me[t] and above[t] and apply_at < e:
                pend = (False, apply_at); restarts += 1; peak = eq
    return eq / bh, abs_stops, events, minv - 1


def part_b(D, name, design, d_rel):
    wstrat = make_weights(D, design)
    me_idx = np.flatnonzero(np.r_[True, D["mnum"][1:] != D["mnum"][:-1]])
    print(f"\n## {name}, design D-{design}, relative threshold K1 = {d_rel:.1%}")
    print("form | 10y median ratio vs plain BH | 10y p10 | share 10y with abs stop | share 10y with rel kill/user event | mean user events per 10y | worst loss from start in 5y")
    for form in ("F0", "F1", "F2", "F3"):
        rows = {}
        for years in (5, 10):
            n = years * D["ppy"]
            R = [sim(D, s, s + n, wstrat, form, d_rel) for s in me_idx if s + n <= len(D["r"])]
            rows[years] = np.array(R)
        R10, R5 = rows[10], rows[5]
        print(f"{form} | {np.median(R10[:,0]):.3f} | {np.percentile(R10[:,0],10):.3f} | {np.mean(R10[:,1]>0):5.1%} | {np.mean(R10[:,2]>0):5.1%} | {R10[:,2].mean():.2f} | {R5[:,3].min():6.1%}   (n10={len(R10)})")


def subset(D, a, b):
    m = (D["idx"] >= a) & (D["idx"] <= b)
    out = {k: (v[m] if hasattr(v, "__len__") and len(v) == len(m) and k != "lag" else v) for k, v in D.items()}
    return out


if __name__ == "__main__":
    daily, dev, monthly = sys.argv[1:4]
    a, _ = sma_monthly_active(monthly)
    sig_sma = a.std(ddof=1) * math.sqrt(12)
    resA = part_a(extra_sigmas=())
    th_sma = calibrate_k1_for(sig_sma)
    print(f"\nK1 threshold at mu=+1 for the SMA10 rule's own tracking error {sig_sma:.2%}: {th_sma:.1%}")
    part_a2(a, {"K1": th_sma})
    Dd = prep(french(daily, daily=True), daily=True)
    Dm = prep(french(dev, daily=False), daily=False)
    import pandas as pd
    for nm, D in (("US daily 1926-07 to 2009-12 (in-sample)", subset(Dd, pd.Timestamp("1926-07-01"), pd.Timestamp("2009-12-31"))),
                  ("US daily 2010-01 to latest (hold-out)", subset(Dd, pd.Timestamp("2010-01-01"), pd.Timestamp("2100-01-01"))),
                  ("Developed monthly 1990-07 to latest", Dm)):
        for design in ("core", "sma"):
            part_b(D, nm, design, th_sma)
