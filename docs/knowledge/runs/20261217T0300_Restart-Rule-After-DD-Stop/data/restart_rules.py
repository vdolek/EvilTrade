"""Own calculation (evidence type `own`, PROTOCOL 4.7), pre-registered in the start commit of run
20261217T0300_Restart-Rule-After-DD-Stop. Restart rules after the user's 20 % drawdown stop.

Strategy before the stop: 1x long the index; cash earns RF while flat. Stop: account equity at
or below 80 % of its running peak at a close. Daily data: a decision taken at close t is filled at
close t+1 (one bar of execution lag). Monthly data: filled at the same month-end close (the
convention of run 20261216T1800; optimistic by at most one day). 10 bps per switch on the traded
value. After a restart the peak resets to the equity at the restart. No tax (same for all).

Variants: R0 never restart; R1 100 % after 6 months; R2 100 % at the first month-end close with the
index above its 10-month SMA of month-end closes; R3 50 % after 3 months, 100 % after 12 months;
R4 100 % when the index is 20 % above its lowest close since the stop; R2c = R2 with at most one
automatic restart per 5 years. Relative stop (U-19): 10-month SMA timing rule S, stop when S/BH
falls 20 % below its running peak (descriptive hit rate).

Inputs (not committed; provider licences; see fetch_inputs.sh and inputs.sha256):
  argv[1] F-F_Research_Data_Factors_daily.csv, argv[2] Developed_3_Factors.csv,
  argv[3] MSCI ACWI NETR EUR JSON, argv[4] ECB EXR M.CZK.EUR csv
"""
import json
import sys

import numpy as np
import pandas as pd

COST = 0.001
STOP = 0.20
VARIANTS = ["R0", "R1", "R2", "R3", "R4", "R2c"]


def french(path, daily):
    rows = []
    for line in open(path, encoding="latin-1"):
        p = [s.strip() for s in line.split(",")]
        n = 8 if daily else 6
        if len(p) >= 5 and len(p[0]) == n and p[0].isdigit():
            rows.append((p[0], float(p[1]) / 100, float(p[-1]) / 100))
        elif rows and not daily and not (len(p) >= 5 and p[0].isdigit()):
            break
    df = pd.DataFrame(rows, columns=["d", "XS", "RF"])
    df["d"] = pd.to_datetime(df["d"], format="%Y%m%d" if daily else "%Y%m")
    if not daily:
        df["d"] = df["d"] + pd.offsets.MonthEnd(0)
    df = df.set_index("d")
    df["R"] = df.XS + df.RF
    return df[["R", "RF"]]


def prep(df, daily):
    """Add index level, month-end flag, SMA10 signal (known at month-end close) and month count."""
    lvl = (1 + df.R).cumprod()
    per = df.index.to_period("M")
    if daily:
        me = np.r_[per[1:] != per[:-1], True]
    else:
        me = np.ones(len(df), bool)
    me_lvl = lvl[me]
    sma = me_lvl.rolling(10).mean()
    above_me = (me_lvl > sma) & sma.notna()
    above = pd.Series(False, index=df.index)
    above[me] = above_me.values
    mnum = (per.year * 12 + per.month).to_numpy()
    return dict(r=df.R.to_numpy(), rf=df.RF.to_numpy(), lvl=lvl.to_numpy(), me=me,
                above=above.to_numpy(), mnum=mnum, idx=df.index, lag=1 if daily else 0,
                ppy=252 if daily else 12)


def simulate(D, s, e, variant):
    """Simulate one path over bars s..e-1 (returns of those bars). Returns dict of path stats."""
    r, rf, lvl, me, above, mnum, lag = D["r"], D["rf"], D["lvl"], D["me"], D["above"], D["mnum"], D["lag"]
    eq = 1.0
    peak = 1.0
    w = 1.0
    pend = None  # (weight, bar at which it applies)
    stopped = False
    stop_m = None
    low = None
    stops = []
    restarts = []
    out_bars = 0
    minv = 1.0
    gpeak = 1.0
    gdd = 0.0
    path = np.empty(e - s)
    for k, t in enumerate(range(s, e)):
        if pend is not None and pend[1] == t:
            nw = pend[0]
            eq -= COST * abs(nw - w) * eq
            w = nw
            pend = None
        eq *= 1 + w * r[t] + (1 - w) * rf[t]
        path[k] = eq
        if w == 0:
            out_bars += 1
        minv = min(minv, eq)
        gpeak = max(gpeak, eq)
        gdd = min(gdd, eq / gpeak - 1)
        peak = max(peak, eq)
        if t == e - 1:
            break
        apply_at = t + 1 + lag  # weight decided at close t applies to the return of bar t+1+lag
        if pend is not None:
            continue
        if w > 0 and eq <= peak * (1 - STOP):
            stops.append(t)
            stopped, stop_m, low = True, mnum[t], lvl[t]
            if apply_at < e:
                pend = (0.0, apply_at)
            continue
        if stopped or (variant == "R3" and w == 0.5):
            if variant == "R0":
                continue
            low = min(low, lvl[t]) if low is not None else lvl[t]
            months = mnum[t] - stop_m
            nw = None
            if variant == "R1" and months >= 6:
                nw = 1.0
            elif variant == "R2" and me[t] and above[t]:
                nw = 1.0
            elif variant == "R2c" and me[t] and above[t]:
                prev = [x for x in stops[:-1] if mnum[stops[-1]] - mnum[x] < 60]
                if not prev or mnum[t] - mnum[prev[-1]] >= 60:
                    nw = 1.0
            elif variant == "R3":
                if w == 0 and months >= 3:
                    nw = 0.5
                elif w == 0.5 and months >= 12:
                    nw = 1.0
            elif variant == "R4" and lvl[t] >= low * 1.2:
                nw = 1.0
            if nw is not None and apply_at < e:
                pend = (nw, apply_at)
                restarts.append(t)
                if nw == 1.0:
                    stopped = False
                # peak resets at the restart (fresh 20 % budget); for R3 at 50 % and again at 100 %
                peak = eq
    bh = np.prod(1 + r[s:e])
    return dict(eq=eq, bh=bh, stops=len(stops), out=out_bars / (e - s), minv=minv - 1, gdd=gdd, path=path)


def windows(D, years, variant):
    n = years * D["ppy"]
    me_idx = np.flatnonzero(np.r_[True, D["mnum"][1:] != D["mnum"][:-1]])
    res = []
    for s in me_idx:
        if s + n > len(D["r"]):
            break
        res.append(simulate(D, s, s + n, variant))
    return res


def summarize_windows(name, D):
    print(f"\n## {name}: {D['idx'][0].date()} to {D['idx'][-1].date()}")
    for years in (5, 10):
        print(f"  {years}-year windows: variant | median, p10, mean ratio vs no stop | share ratio>=1 | share with stop | mean stops | time out | worst loss from start | worst DD from peak | p95 of DD from peak")
        for v in VARIANTS:
            W = windows(D, years, v)
            ratio = np.array([x["eq"] / x["bh"] for x in W])
            st = np.array([x["stops"] for x in W])
            out = np.array([x["out"] for x in W])
            minv = np.array([x["minv"] for x in W])
            gdd = np.array([x["gdd"] for x in W])
            print(f"    {v:4s} | {np.median(ratio):.3f} {np.percentile(ratio, 10):.3f} {ratio.mean():.3f} | {np.mean(ratio >= 1):5.1%} | {np.mean(st > 0):5.1%} | {st.mean():.2f} | {out.mean():5.1%} | {minv.min():6.1%} | {gdd.min():6.1%} | {np.percentile(gdd, 5):6.1%}   (n={len(W)})")


def full_stats(name, D, s, e):
    ppy = D["ppy"]
    print(f"\n## Full period {name}: {D['idx'][s].date()} to {D['idx'][e-1].date()}")
    print("  variant | CAGR | vol | Sharpe (excess over RF) | max DD | stops | time out | end wealth vs no stop")
    rf = D["rf"][s:e]
    for v in ["BH"] + VARIANTS:
        if v == "BH":
            path = np.cumprod(1 + D["r"][s:e]); stops = 0; out = 0.0
        else:
            x = simulate(D, s, e, v); path = x["path"]; stops = x["stops"]; out = x["out"]
        rets = np.diff(np.r_[1.0, path]) / np.r_[1.0, path[:-1]]
        yrs = (e - s) / ppy
        cagr = path[-1] ** (1 / yrs) - 1
        vol = rets.std() * np.sqrt(ppy)
        sh = (rets - rf).mean() / (rets - rf).std() * np.sqrt(ppy)
        mdd = (path / np.maximum.accumulate(np.r_[1.0, path])[1:] - 1).min()
        bh = np.prod(1 + D["r"][s:e])
        print(f"    {v:4s} | {cagr:6.2%} | {vol:6.2%} | {sh:5.2f} | {mdd:6.1%} | {stops} | {out:5.1%} | {path[-1]/bh:.3f}")


def relative_stop(name, D):
    """SMA10 timing rule S (month-end decision, filled after the lag); absolute and relative 20 % stop hit rates."""
    r, rf, me, above, lag = D["r"], D["rf"], D["me"], D["above"], D["lag"]
    n = len(r)
    # rebuild weights respecting the lag: weight in force at bar t is decided at the last month-end before t-lag
    wt = np.ones(n)
    state = 1.0
    sched = {}
    for t in range(n):
        if me[t] and t + 1 + lag < n:
            sched[t + 1 + lag] = 1.0 if above[t] else 0.0
    for t in range(n):
        if t in sched:
            state = sched[t]
        wt[t] = state
    cost = np.r_[0.0, np.abs(np.diff(wt))] * COST
    rs = wt * r + (1 - wt) * rf - cost
    me_idx = np.flatnonzero(np.r_[True, D["mnum"][1:] != D["mnum"][:-1]])
    print(f"\n## Relative stop (U-19), SMA10 timing rule, {name}")
    yrs_all = n / D["ppy"]
    S = np.cumprod(1 + rs)
    B = np.cumprod(1 + r)
    print(f"  SMA10 rule full sample: CAGR {S[-1]**(1/yrs_all)-1:.2%}, max DD {(S/np.maximum.accumulate(S)-1).min():.1%}; buy and hold CAGR {B[-1]**(1/yrs_all)-1:.2%}, max DD {(B/np.maximum.accumulate(B)-1).min():.1%}; switches {int((np.abs(np.diff(wt))>0).sum())}")
    for years in (5, 10):
        m = years * D["ppy"]
        ha, hr, hb = [], [], []
        for s in me_idx:
            if s + m > n:
                break
            sp = np.cumprod(1 + rs[s:s + m]); bp = np.cumprod(1 + r[s:s + m])
            ha.append((sp / np.maximum.accumulate(np.r_[1.0, sp])[1:] <= 1 - STOP).any())
            hb.append((bp / np.maximum.accumulate(np.r_[1.0, bp])[1:] <= 1 - STOP).any())
            q = sp / bp
            hr.append((q / np.maximum.accumulate(np.r_[1.0, q])[1:] <= 1 - STOP).any())
        print(f"  {years}-year windows (n={len(ha)}): absolute stop hits SMA10 rule {np.mean(ha):5.1%}, buy and hold {np.mean(hb):5.1%}; relative stop (SMA10 vs B&H) {np.mean(hr):5.1%}")


def acwi_czk(pj, pf):
    lv = json.load(open(pj))["indexes"]["INDEX_LEVELS"]
    eur = pd.Series({pd.Timestamp(str(x["calc_date"])).to_period("M"): x["level_eod"] for x in lv})
    fx = pd.read_csv(pf)[["TIME_PERIOD", "OBS_VALUE"]]
    fx = pd.Series(fx.OBS_VALUE.values, index=pd.PeriodIndex(fx.TIME_PERIOD, freq="M"))
    czk = (eur * fx).dropna()
    r = czk.pct_change().dropna()
    df = pd.DataFrame({"R": r.values, "RF": (1.0244) ** (1 / 12) - 1}, index=r.index.to_timestamp("M"))
    return df


def main():
    us = french(sys.argv[1], True)
    Dus = prep(us, True)
    cut = int(np.searchsorted(us.index, pd.Timestamp("2010-01-01")))
    Din = prep(us.iloc[:cut], True)
    Dout = prep(us.iloc[cut:], True)
    summarize_windows("US daily, in-sample 1926-07 to 2009-12", Din)
    summarize_windows("US daily, hold-out 2010-01 onward", Dout)
    full_stats("US daily in-sample", Dus, 0, cut)
    full_stats("US daily hold-out", Dus, cut, len(us))
    full_stats("US daily whole sample", Dus, 0, len(us))
    dev = french(sys.argv[2], False)
    Ddev = prep(dev, False)
    summarize_windows("Developed markets monthly", Ddev)
    full_stats("Developed markets monthly", Ddev, 0, len(dev))
    ac = acwi_czk(sys.argv[3], sys.argv[4])
    Dac = prep(ac, False)
    summarize_windows("MSCI ACWI net in CZK monthly (cash 2.44 %/yr)", Dac)
    full_stats("MSCI ACWI net in CZK monthly", Dac, 0, len(ac))
    relative_stop("US daily whole sample", Dus)
    relative_stop("Developed markets monthly", Ddev)
    relative_stop("MSCI ACWI in CZK monthly", Dac)


if __name__ == "__main__":
    main()
