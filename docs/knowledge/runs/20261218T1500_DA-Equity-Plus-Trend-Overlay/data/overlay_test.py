"""Pre-registered own test of an equity + 5-market trend overlay (run 20261218T1500, Q-147).
Evidence type of every result: own (low). Rules fixed in the README pre-registration (start commit).

Usage (cache filled by tools/backtest/futures_data.py fetch; raw data is never committed):
    python3 -I overlay_test.py ~/.cache/eviltrade > overlay_test.txt

Prints only derived statistics (no raw values), so the output may be committed.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

cache = Path(sys.argv[1]).expanduser()
TOOLS = Path(__file__).resolve().parents[3] / "tools"
sys.path.insert(0, str(TOOLS / "backtest"))
import futures_data as fd  # noqa: E402
import harness as hs  # noqa: E402

HOLDOUT = "2010-01"
PPY = 12


def me(s):
    """Month-end value of a daily/irregular series, indexed by month period."""
    s = s.dropna()
    return s.groupby(s.index.to_period("M")).last()


def mcomp(r):
    r = r.dropna()
    return (1 + r).groupby(r.index.to_period("M")).prod() - 1


# ----------------------------------------------------------------- data -----------------------
us = fd.read_french_daily(cache / "ff_us_daily.zip")
eu = fd.read_french_daily(cache / "ff_europe_daily.zip")
tb = me(fd.read_fred_csv(cache / "us3m.csv"))                  # % p.a., month end
us10 = me(fd.read_fred_csv(cache / "us10y.csv"))
bund_m = fd.read_bundesbank_csv(cache / "bund10y_m.csv")
bund_m.index = bund_m.index.to_period("M")
bund_d = me(fd.read_bundesbank_csv(cache / "bund10y_d.csv"))
eur3m = fd.read_ecb_csv(cache / "euribor3m.csv")
eur3m.index = eur3m.index.to_period("M")
eurusd = me(fd.read_fred_csv(cache / "eurusd_fed.csv"))        # USD per EUR from 1999
usddem = me(fd.read_bundesbank_csv(cache / "usddem.csv"))      # DEM per USD to 1998
pre = 1.95583 / usddem
fx = pd.concat([pre[pre.index < pd.Period("1999-01", "M")], eurusd]).sort_index()
fx = fx[~fx.index.duplicated(keep="last")]

us_ex = mcomp(us["Mkt-RF"])
us_rf = mcomp(us["RF"])
eu_usd_tr = mcomp(eu["Mkt-RF"] + eu["RF"].reindex(eu.index).fillna(0)) if "RF" in eu else None
if eu_usd_tr is None:   # Europe file carries RF (US T-bill)
    raise SystemExit("Europe file without RF")
fx_ret = fx.pct_change()
eu_eur_tr = (1 + eu_usd_tr) / (1 + fx_ret.reindex(eu_usd_tr.index)) - 1
eur_r = (eur3m / 100 / 12).shift(1)          # rate known at start of month earns over it
usd_r = (tb / 100 / 12).shift(1)
eu_ex = eu_eur_tr - eur_r.reindex(eu_eur_tr.index)


def bond_ex(y_pct, fund_monthly):
    y = (y_pct / 100.0).dropna()
    y0 = y.shift(1)
    dy = y - y0
    carry = (1 + y0) ** (1 / 12) - 1
    yd = y0.where(y0.abs() >= 1e-4, np.where(y0 < 0, -1e-4, 1e-4)).where(y0.notna())
    tr = carry - fd.par_bond_duration(yd, 10.0) * dy + 0.5 * fd.par_bond_convexity(yd, 10.0) * dy ** 2
    return (tr - fund_monthly.reindex(tr.index)).iloc[1:]


us10_ex = bond_ex(us10, usd_r)
bund_ex = bond_ex(bund_m, eur_r)
fx_ex = fx_ret + eur_r.reindex(fx_ret.index) - usd_r.reindex(fx_ret.index)

X5 = pd.concat({"us_eq": us_ex, "eu_eq": eu_ex, "us10": us10_ex, "bund": bund_ex, "eurusd": fx_ex},
               axis=1)
X5 = X5[X5.index >= pd.Period("1994-02", "M")].dropna()
RF = usd_r.reindex(X5.index)
EQ_TR = 0.7 * (us_ex + us_rf) + 0.3 * eu_usd_tr        # equity leg, USD total return
EQ_TR = EQ_TR.reindex(X5.index)

# bund monthly vs daily month-end check (data quality)
ov = pd.concat({"m": bund_m, "d": bund_d}, axis=1).dropna()
bund_check = {"months_overlap": int(len(ov)), "max_abs_diff_pp": round(float((ov.m - ov.d).abs().max()), 3),
              "mean_abs_diff_pp": round(float((ov.m - ov.d).abs().mean()), 3)}

# add-on markets (V3)
c1 = fd.read_eia_xls(cache / "eia_cl1.xls")
c2 = fd.read_eia_xls(cache / "eia_cl2.xls")
common = c1.index.intersection(c2.index)
cal = fd.roll_days_after(fd.crude_last_trade_dates("1985-01", "2024-04"), common)
crude_ex = mcomp(fd.held_contract_returns(c1[common], c2[common], cal))
crude_ex = crude_ex[crude_ex.index <= pd.Period("2024-03", "M")]
x = pd.read_excel(cache / "wb_cmo_monthly.xlsx", sheet_name="Monthly Prices", header=None)
hdr = x.iloc[4].tolist()
g = x.iloc[6:, [0, hdr.index("Gold")]].dropna()
g.index = pd.PeriodIndex([s.replace("M", "-") for s in g.iloc[:, 0]], freq="M")
gold = pd.to_numeric(g.iloc[:, 1], errors="coerce").dropna()
gold_ex = gold.pct_change() - usd_r.reindex(gold.index)


# ----------------------------------------------------------------- strategy -------------------
def weights(X, cap, lag_extra=None):
    sig = np.sign((1 + X).rolling(12).apply(np.prod, raw=True) - 1)
    vol = X.ewm(halflife=12, min_periods=24).std() * math.sqrt(12)
    raw = sig * (0.40 / vol) / X.shape[1]
    if lag_extra:
        for c in lag_extra:
            raw[c] = raw[c].shift(1)
    gross = raw.abs().sum(axis=1, min_count=X.shape[1])
    scale = np.minimum(1.0, cap / gross)
    return raw.mul(scale, axis=0)          # weight decided at month end t


def overlay(X, cap, tc=0.0003, roll=0.0002, spread=0.003, lag_extra=None):
    W = weights(X, cap, lag_extra)
    Wh = W.shift(1)                         # held over month t+1
    gross_ret = (Wh * X).sum(axis=1, min_count=1)
    trade = W.diff().abs().sum(axis=1).shift(1)
    cost = tc * trade + (4 / 12) * roll * Wh.abs().sum(axis=1)
    eq_net = Wh.get("us_eq", 0) + Wh.get("eu_eq", 0)
    fin = spread / 12 * eq_net
    net = gross_ret - cost - fin
    ok = Wh.notna().all(axis=1)
    return pd.DataFrame({"gross": gross_ret, "cost": cost, "fin": fin, "net": net,
                         "notional": Wh.abs().sum(axis=1), "eq_net": eq_net})[ok]


def ann(r):
    r = r.dropna()
    n = len(r)
    m = r.mean() * 12
    s = r.std() * math.sqrt(12)
    t = r.mean() / (r.std() / math.sqrt(n)) if n > 2 else float("nan")
    return {"n": n, "mean_pp": round(m * 100, 2), "vol_pp": round(s * 100, 2),
            "sharpe": round(m / s, 2) if s > 0 else None, "t": round(t, 2)}


def split(df, col="net"):
    a = df[df.index < pd.Period(HOLDOUT, "M")][col]
    b = df[df.index >= pd.Period(HOLDOUT, "M")][col]
    return {"in_sample": ann(a), "holdout": ann(b),
            "2016_on": ann(df[df.index >= pd.Period("2016-01", "M")][col]),
            "2022_on": ann(df[df.index >= pd.Period("2022-01", "M")][col])}


out = {"sample": [str(X5.index[0]), str(X5.index[-1])], "bund_monthly_vs_daily": bund_check}
COSTS = {"base": dict(tc=0.0003, roll=0.0002, spread=0.003),
         "spread0": dict(tc=0.0003, roll=0.0002, spread=0.0),
         "spread065": dict(tc=0.0003, roll=0.0002, spread=0.0065),
         "pessimistic": dict(tc=0.0006, roll=0.0004, spread=0.0065)}
res = {}
for name, cap in (("V1", 2.0), ("V2", 1.0)):
    res[name] = {}
    for cn, kw in COSTS.items():
        o = overlay(X5, cap, **kw)
        res[name][cn] = o
        out[f"{name}_{cn}"] = split(o)
    o = res[name]["base"]
    out[f"{name}_base_detail"] = {"gross": split(o, "gross"), "cost_pp_yr": round(o.cost.mean() * 1200, 2),
                                  "fin_pp_yr": round(o.fin.mean() * 1200, 2),
                                  "avg_notional": round(o.notional.mean(), 2),
                                  "avg_net_equity_notional": round(o.eq_net.mean(), 2),
                                  "corr_net_with_equity_leg": round(float(o.net.corr(EQ_TR.reindex(o.index))), 3),
                                  "corr_holdout": round(float(o.net[o.index >= pd.Period(HOLDOUT, 'M')].corr(
                                      EQ_TR.reindex(o.index)[o.index >= pd.Period(HOLDOUT, 'M')])), 3)}
    # yearly net excess (calendar years, sum of monthly), for tax path
    yr = o.net.groupby(o.index.year).apply(lambda r: (1 + r).prod() - 1)
    out[f"{name}_base_yearly_net_pct"] = {int(k): round(v * 100, 2) for k, v in yr.items()}

# per-market contribution (V1 base, held weights x returns)
W = weights(X5, 2.0).shift(1)
contrib = (W * X5).dropna()
out["V1_market_contribution_pp_yr"] = {
    "in_sample": {c: round(contrib[c][contrib.index < pd.Period(HOLDOUT, 'M')].mean() * 1200, 2) for c in X5},
    "holdout": {c: round(contrib[c][contrib.index >= pd.Period(HOLDOUT, 'M')].mean() * 1200, 2) for c in X5},
    "avg_abs_weight": {c: round(float(W[c].abs().mean()), 2) for c in X5}}

# V3: 7 markets incl. crude and gold, to 2024-03
X7 = pd.concat([X5, crude_ex.rename("crude"), gold_ex.rename("gold")], axis=1)
X7 = X7[(X7.index >= pd.Period("1994-02", "M")) & (X7.index <= pd.Period("2024-03", "M"))].dropna()
o7 = overlay(X7, 2.0, lag_extra=["gold"])
o5s = res["V1"]["base"]
o5s = o5s[o5s.index <= pd.Period("2024-03", "M")]
out["V3_base"] = split(o7)
out["V1_base_same_period_as_V3"] = split(o5s)


# ----------------------------------------------------------------- account + stop -------------
def account_path(ov_net, c=0.489, stop=True, max_restarts=1):
    idx = ov_net.index
    eq = EQ_TR.reindex(idx)
    rf = RF.reindex(idx).fillna(0)
    bh_level = (1 + eq).cumprod()
    A, peak, active, restarts, stops = 1.0, 1.0, True, 0, 0
    path = []
    hist = []
    events = []
    for i, p in enumerate(idx):
        hist.append(bh_level.iloc[i])
        if active:
            r = eq.iloc[i] + ov_net.iloc[i] - c * rf.iloc[i]
        else:
            r = rf.iloc[i]                   # flat: cash at the T-bill (optimistic for IBKR)
        A *= 1 + r
        path.append(A)
        if active:
            peak = max(peak, A)
            if stop and A <= 0.8 * peak:
                active = False
                stops += 1
                events.append(f"stop {p}")
        else:
            if restarts < max_restarts and len(hist) >= 10 and hist[-1] > np.mean(hist[-10:]):
                active = True
                restarts += 1
                peak = A
                events.append(f"restart {p}")
    path = pd.Series(path, index=idx)
    yrs = len(idx) / 12
    return {"cagr_pct": round((path.iloc[-1] ** (1 / yrs) - 1) * 100, 2),
            "maxdd_pct": round(hs.max_drawdown(pd.Series(path.values)) * 100, 1),
            "stops": stops, "restarts": restarts, "final_multiple": round(float(path.iloc[-1]), 3),
            "flat_at_end": not active, "events": events}


def bh_path(idx):
    eq = EQ_TR.reindex(idx)
    lvl = (1 + eq).cumprod()
    yrs = len(idx) / 12
    return {"cagr_pct": round((lvl.iloc[-1] ** (1 / yrs) - 1) * 100, 2),
            "maxdd_pct": round(hs.max_drawdown(pd.Series(lvl.values)) * 100, 1),
            "final_multiple": round(float(lvl.iloc[-1]), 3)}


acct = {}
for name in ("V1", "V2"):
    for cn in ("base", "pessimistic", "spread0"):
        o = res[name][cn].net
        for per, sel in (("in_sample", o.index < pd.Period(HOLDOUT, "M")),
                         ("holdout", o.index >= pd.Period(HOLDOUT, "M"))):
            s = o[sel]
            for cc in (0.489, 0.343):
                acct[f"{name}_{cn}_{per}_c{cc}_stop"] = account_path(s, c=cc, stop=True)
                acct[f"{name}_{cn}_{per}_c{cc}_nostop"] = account_path(s, c=cc, stop=False)
            acct[f"BH_{per}"] = bh_path(s.index)
            acct[f"BH_{per}_same_stop"] = account_path(s * 0, c=0.0, stop=True)
out["account"] = acct

# rolling 5-year windows in hold-out: share of windows where the stopped account beats BH
o = res["V1"]["base"].net
o = o[o.index >= pd.Period(HOLDOUT, "M")]
wins, n = 0, 0
for i in range(0, len(o) - 60 + 1, 1):
    s = o.iloc[i:i + 60]
    a = account_path(s, c=0.489, stop=True)["final_multiple"]
    b = bh_path(s.index)["final_multiple"]
    wins += a > b
    n += 1
out["V1_base_holdout_5y_windows_stopped_beats_bh"] = f"{wins} of {n}"

# deflated Sharpe ratio of V1 base hold-out net excess (monthly), honest trial count
trials = hs.trial_count(TOOLS.parent / "trials.md") + 3   # + V1, V2, V3 of this run
o = res["V1"]["base"].net
h = o[o.index >= pd.Period(HOLDOUT, "M")]
sr = h.mean() / h.std()
sk = float(((h - h.mean()) ** 3).mean() / h.std() ** 3)
ku = float(((h - h.mean()) ** 4).mean() / h.std() ** 4)
full = o
srf = full.mean() / full.std()
skf = float(((full - full.mean()) ** 3).mean() / full.std() ** 3)
kuf = float(((full - full.mean()) ** 4).mean() / full.std() ** 4)
var_trials = 0.5 ** 2 / 12           # assumed cross-trial variance of annual SR 0.5 (monthly units)
out["stats_V1_base"] = {
    "trials": trials,
    "holdout_sr_monthly": round(sr, 4), "holdout_psr_gt0": round(hs.psr(sr, 0.0, len(h), sk, ku), 3),
    "holdout_dsr": round(hs.dsr(sr, len(h), sk, ku, trials, var_trials), 3),
    "full_dsr": round(hs.dsr(srf, len(full), skf, kuf, trials, var_trials), 3),
    "holdout_dsr_var_sr_0.25": round(hs.dsr(sr, len(h), sk, ku, trials, 0.25 ** 2 / 12), 3),
    "full_dsr_var_sr_0.25": round(hs.dsr(srf, len(full), skf, kuf, trials, 0.25 ** 2 / 12), 3),
    "holdout_dsr_var_sr_0.1": round(hs.dsr(sr, len(h), sk, ku, trials, 0.1 ** 2 / 12), 3),
    "full_dsr_var_sr_0.1": round(hs.dsr(srf, len(full), skf, kuf, trials, 0.1 ** 2 / 12), 3),
    "var_trials_assumption": "annual SR std 0.5 across trials (own assumption)"}
print(json.dumps(out, indent=1, default=str))
