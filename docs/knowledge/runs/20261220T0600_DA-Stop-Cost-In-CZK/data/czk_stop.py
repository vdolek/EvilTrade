"""Own calculation (evidence type `own`, PROTOCOL 4.7), pre-registered in the start commit of run
20261220T0600_DA-Stop-Cost-In-CZK. What the absolute 20 % stop with one restart (R2-1) costs an
unhedged equity-index core measured in Czech crowns, with daily and month-end checks.

Rules (no new rule; the reviewed rules of runs 20261217T0300 / 20261218T0300 / 20261219T1500):
  BH    buy and hold, 1x.
  R0    absolute stop at equity <= 0.80 x running peak, then flat (waits for the user).
  R2-1  same stop; one restart at the first month-end close with the index above its 10-month
        average of month-end closes, peak reset to equity; a second stop stays flat.
Checks: "all" = every bar of the data (daily or month-end); "me" = only at month-end closes
(daily data, isolates the check frequency). Daily data: decision at close t, filled at close t+1
(return of bar t+2 onward), the convention of the earlier runs; monthly: same month-end.
Costs 10 bps per unit traded (initial purchase charged to every rule, also BH).
Cash: CNB two-week repo rate (step function from 1995-12-08; 11.30 % back-filled before), or flat
2.44 % a year as a sensitivity. USD controls use the French daily RF.

Inputs (not committed; licences): run ./fetch_inputs.sh in an empty directory, then
  python3 -I czk_stop.py <that directory> > czk_stop.txt
"""
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + "/../../20261217T0300_Restart-Rule-After-DD-Stop/data")
sys.path.insert(0, HERE + "/../../20261219T1500_Graduated-Drawdown-Control/data")
sys.path.insert(0, HERE + "/../../../tools/backtest")
from restart_rules import french, prep  # noqa: E402  (repo code, run 20261217T0300)
import graduated  # noqa: E402  (repo code, run 20261219T1500: after_tax with FIFO 3-year test)

COST = 0.001
STOP = 0.20
RULES = ["BH", "R0", "R2-1"]


# ---------------------------------------------------------------- loaders
def cnb_usd(path):
    out, col = {}, None
    for line in open(path, encoding="utf-8-sig", errors="replace"):
        p = line.strip().split("|")
        if not p or not p[0]:
            continue
        if p[0].startswith("Datum"):
            col = p.index("1 USD") if "1 USD" in p else None
            continue
        if col is None or len(p) <= col:
            continue
        try:
            out[pd.Timestamp(p[0][6:10] + "-" + p[0][3:5] + "-" + p[0][0:2])] = float(p[col].replace(",", "."))
        except ValueError:
            pass
    return pd.Series(out).sort_index()


def cnb_repo(path):
    rows = []
    for line in open(path, encoding="utf-8-sig"):
        p = line.strip().split("|")
        if len(p) == 2 and p[0].isdigit():
            rows.append((pd.Timestamp(p[0]), float(p[1].replace(",", ".")) / 100))
    s = pd.Series(dict(rows)).sort_index()
    return s


def rate_on(dates, repo, flat=None):
    if flat is not None:
        return pd.Series(flat, index=dates)
    r = repo.reindex(repo.index.union(dates)).ffill().reindex(dates)
    return r.fillna(repo.iloc[0])  # back-fill 11.30 % before 1995-12-08 (labelled in README)


def msci(path):
    lv = json.load(open(path))["indexes"]["INDEX_LEVELS"]
    return pd.Series({pd.Timestamp(str(x["calc_date"])): x["level_eod"] for x in lv}).sort_index()


def frame(level_or_ret, rates, ppy, is_ret=False):
    r = level_or_ret if is_ret else level_or_ret.pct_change().dropna()
    rf = (1 + rates.reindex(r.index).ffill().bfill()) ** (1 / ppy) - 1
    return pd.DataFrame({"R": r.values, "RF": rf.values}, index=r.index)


def mk(df, daily):
    D = prep(df, daily)
    yrs = (df.index[-1] - df.index[0]).days / 365.25
    D["ppy"] = len(df) / yrs if daily else 12
    return D


# ---------------------------------------------------------------- simulation
def sim(D, s, e, rule, check="all", events=False):
    r, rf, me, above, lag = D["r"], D["rf"], D["me"], D["above"], D["lag"]
    eq = 1.0 - COST
    w = 1.0
    peak = eq
    pend = None
    stopped = waiting = False
    restarts = fires = 0
    gpeak, gdd, minstart = eq, 0.0, eq
    ev = []
    for t in range(s, e):
        if pend is not None and pend[1] == t:
            eq -= COST * abs(pend[0] - w) * eq
            w = pend[0]
            pend = None
        eq *= 1 + w * r[t] + (1 - w) * rf[t]
        gpeak = max(gpeak, eq)
        gdd = min(gdd, eq / gpeak - 1)
        minstart = min(minstart, eq)
        peak = max(peak, eq)
        if rule == "BH" or t == e - 1 or pend is not None:
            continue
        apply_at = t + 1 + lag
        if apply_at >= e:
            continue
        can_check = check == "all" or me[t]
        if not stopped and w > 0 and can_check and eq <= peak * (1 - STOP):
            stopped = True
            fires += 1
            pend = (0.0, apply_at)
            if rule == "R0" or restarts >= 1:
                waiting = True
            ev.append(("stop", D["idx"][t].date()))
        elif stopped and not waiting and rule == "R2-1" and me[t] and above[t]:
            stopped = False
            restarts += 1
            peak = eq
            pend = (1.0, apply_at)
            ev.append(("restart", D["idx"][t].date()))
    out = dict(eq=eq, gdd=gdd, fires=fires, waiting=waiting, minstart=minstart - 1)
    if events:
        out["ev"] = ev
    return out


def window_starts(D, years):
    n = int(round(years * D["ppy"]))
    me_idx = np.flatnonzero(np.r_[True, D["mnum"][1:] != D["mnum"][:-1]])
    return [(s, s + n) for s in me_idx if s + n <= len(D["r"])], n


def report(name, D, checks=("all",)):
    print(f"\n## {name}: {D['idx'][0].date()} to {D['idx'][-1].date()} "
          f"({'daily' if D['lag'] else 'monthly'}, {D['ppy']:.0f} bars/yr)")
    res = {}
    for years in (5, 10):
        W, n = window_starts(D, years)
        bh = [sim(D, s, e, "BH") for s, e in W]
        bhe = np.array([x["eq"] for x in bh])
        print(f"  {years}-year windows (n={len(W)}, first start {D['idx'][W[0][0]].date()}, last start {D['idx'][W[-1][0]].date()}); "
              f"BH: share with DD from peak <= -20 % {np.mean([x['gdd'] <= -0.2 for x in bh]):5.1%}, worst DD {min(x['gdd'] for x in bh):6.1%}, worst from start {min(x['minstart'] for x in bh):6.1%}")
        print("    rule | check | median ratio vs BH | p10 | p25 | share >= 0.99 | share stop fired | share waiting for user at end | worst DD from peak | worst loss from start")
        for rule in ("R0", "R2-1"):
            for chk in checks:
                X = [sim(D, s, e, rule, chk) for s, e in W]
                ratio = np.array([x["eq"] for x in X]) / bhe
                res[(years, rule, chk)] = ratio
                print(f"    {rule:5s} | {chk:3s} | {np.median(ratio):.3f} | {np.percentile(ratio, 10):.3f} | {np.percentile(ratio, 25):.3f} | "
                      f"{np.mean(ratio >= 0.99):5.1%} | {np.mean([x['fires'] > 0 for x in X]):5.1%} | {np.mean([x['waiting'] for x in X]):5.1%} | "
                      f"{min(x['gdd'] for x in X):6.1%} | {min(x['minstart'] for x in X):6.1%}")
    return res


def by_start_year(name, D, rule="R2-1", chk="all", years=10):
    W, _ = window_starts(D, years)
    rows = {}
    for s, e in W:
        y = D["idx"][s].year
        rows.setdefault(y, []).append(sim(D, s, e, rule, chk)["eq"] / sim(D, s, e, "BH")["eq"])
    print(f"\n## {name}: median {years}-year ratio {rule} ({chk}) by start year")
    print("  " + "; ".join(f"{y}: {np.median(v):.3f}" for y, v in sorted(rows.items())))


def full(name, D, a, checks=("all",)):
    idx = D["idx"]
    s = int(np.searchsorted(idx, pd.Timestamp(a)))
    e = len(idx)
    yrs = (e - s) / D["ppy"]
    bh = sim(D, s, e, "BH")
    print(f"\n## Full path {name}: {idx[s].date()} to {idx[e-1].date()} ({yrs:.1f} years)")
    print(f"    BH    |     | CAGR {bh['eq'] ** (1 / yrs) - 1:6.2%} | max DD {bh['gdd']:6.1%}")
    for rule in ("R0", "R2-1"):
        for chk in checks:
            x = sim(D, s, e, rule, chk, events=True)
            evs = ", ".join(f"{k} {d}" for k, d in x["ev"]) or "none"
            print(f"    {rule:5s} | {chk:3s} | CAGR {x['eq'] ** (1 / yrs) - 1:6.2%} | max DD {x['gdd']:6.1%} | end vs BH {x['eq'] / bh['eq']:.3f} | events: {evs}")


def episode_dd(label, series_by_cur, periods):
    print(f"\n## Drawdown from the running peak inside each episode, {label} (same index, only the currency differs)")
    for a, b in periods:
        parts = []
        for cur, lvl in series_by_cur.items():
            x = lvl[(lvl.index >= a) & (lvl.index <= b)]
            if len(x) < 2:
                continue
            dd = (x / x.cummax() - 1).min()
            parts.append(f"{cur} {dd:6.1%}")
        print(f"  {a} to {b}: " + " | ".join(parts))


def main():
    d = sys.argv[1]
    repo = cnb_repo(f"{d}/cnb_repo.txt")
    fx = cnb_usd(f"{d}/cnb_fx.txt")
    print(f"# CNB USD/CZK daily fixings: {fx.index[0].date()} to {fx.index[-1].date()}, n={len(fx)}")
    print(f"# CNB repo: {repo.index[0].date()} {repo.iloc[0]:.4f} ... {repo.index[-1].date()} {repo.iloc[-1]:.4f}")

    # S1/S3 MSCI daily in CZK (computed by MSCI) and USD controls
    lv = {k: msci(f"{d}/msci_{k}_d.json") for k in ("892400_CZK", "892400_USD", "990100_CZK", "990100_USD")}
    us = french(f"{d}/F-F_Research_Data_Factors_daily.csv", True)
    us_rf_ann = (1 + us.RF) ** 252 - 1

    def daily_D(level, cur, flat=None):
        r = level.pct_change().dropna()
        if cur == "CZK":
            rates = rate_on(r.index, repo, flat)
        else:
            rates = us_rf_ann.reindex(us_rf_ann.index.union(r.index)).ffill().reindex(r.index).bfill()
        ppy = len(r) / ((r.index[-1] - r.index[0]).days / 365.25)
        return mk(frame(r, rates, ppy, True), True)

    S1 = daily_D(lv["892400_CZK"], "CZK")
    S1f = daily_D(lv["892400_CZK"], "CZK", 0.0244)
    S1u = daily_D(lv["892400_USD"], "USD")
    S3 = daily_D(lv["990100_CZK"], "CZK")
    S3u = daily_D(lv["990100_USD"], "USD")

    # S2 MSCI ACWI net CZK month-end (MSCI's own monthly series)
    m = msci(f"{d}/msci_892400_CZK_m.json")
    m.index = m.index + pd.offsets.MonthEnd(0)
    rm = m.pct_change().dropna()
    S2 = mk(frame(rm, rate_on(rm.index, repo), 12, True), False)
    S2f = mk(frame(rm, rate_on(rm.index, repo, 0.0244), 12, True), False)

    # S4 US total market in CZK, daily, 1993+ (CNB fixing carried to the US date)
    fxu = fx.reindex(fx.index.union(us.index)).ffill().reindex(us.index)
    u = us[us.index >= "1993-01-04"].copy()
    fxa = fxu.reindex(u.index)
    r4 = ((1 + u.R) * (fxa / fxa.shift(1)) - 1).dropna()
    S4 = mk(frame(r4, rate_on(r4.index, repo), 252, True), True)
    S4f = mk(frame(r4, rate_on(r4.index, repo, 0.0244), 252, True), True)
    u4 = u.loc[r4.index]
    S4u = mk(pd.DataFrame({"R": u4.R.values, "RF": u4.RF.values}, index=u4.index), True)

    # S5 developed markets monthly in CZK, 1993+
    dev = french(f"{d}/Developed_3_Factors.csv", False)
    fxm = fx.groupby(fx.index.to_period("M")).last()
    fxm.index = fxm.index.to_timestamp("M")
    dv = dev[dev.index >= "1993-01-31"].copy()
    f5 = fxm.reindex(dv.index)
    r5 = ((1 + dv.R) * (f5 / f5.shift(1)) - 1).dropna()
    S5 = mk(frame(r5, rate_on(r5.index, repo), 12, True), False)
    dv5 = dv.loc[r5.index]
    S5u = mk(pd.DataFrame({"R": dv5.R.values, "RF": dv5.RF.values}, index=dv5.index), False)

    both = ("all", "me")
    report("S1 MSCI ACWI net in CZK, daily, cash CNB repo", S1, both)
    report("S1f same, cash flat 2.44 %", S1f, ("all",))
    report("S1u control: MSCI ACWI net in USD, daily, cash US T-bill", S1u, both)
    report("S2 MSCI ACWI net in CZK, month-end, cash CNB repo", S2)
    report("S2f same, cash flat 2.44 % (run 20261219T1500 convention)", S2f)
    report("S3 MSCI World net in CZK, daily, cash CNB repo", S3, both)
    report("S3u control: MSCI World net in USD, daily", S3u, both)
    report("S4 US total market in CZK, daily 1993+, cash CNB repo", S4, both)
    report("S4f same, cash flat 2.44 %", S4f, ("all",))
    report("S4u control: US total market in USD, daily 1993+", S4u, both)
    report("S5 Developed markets in CZK, monthly 1993+, cash CNB repo", S5)
    report("S5u control: Developed markets in USD, monthly 1993+", S5u)

    by_start_year("S4 US in CZK daily", S4)
    by_start_year("S4u US in USD daily", S4u)
    by_start_year("S1 ACWI in CZK daily", S1)
    by_start_year("S5 Developed in CZK monthly", S5)

    full("S1 ACWI CZK daily", S1, "2001-01-01", both)
    full("S1u ACWI USD daily", S1u, "2001-01-01", both)
    full("S2 ACWI CZK month-end", S2, "2001-01-01")
    full("S4 US CZK daily", S4, "1993-01-01", both)
    full("S4u US USD daily", S4u, "1993-01-01", both)
    full("S4 US CZK daily", S4, "2010-01-01", both)
    full("S5 Developed CZK monthly", S5, "1993-01-01")

    periods = [("2000-01-01", "2003-12-31"), ("2007-06-01", "2009-12-31"), ("2011-04-01", "2011-12-31"),
               ("2015-05-01", "2016-06-30"), ("2018-09-01", "2018-12-31"), ("2020-01-01", "2020-12-31"),
               ("2022-01-01", "2022-12-31"), ("2025-01-01", "2025-06-30")]
    episode_dd("MSCI ACWI net (daily)", {"CZK": lv["892400_CZK"], "USD": lv["892400_USD"]}, periods)
    lvl4 = (1 + r4).cumprod()
    lvl4u = (1 + u4.R).cumprod()
    episode_dd("US total market (daily, French)", {"CZK": lvl4, "USD": lvl4u}, periods)
    fx_ep = {"USD/CZK": fx}
    print("\n## USD/CZK in each episode (first, min, max, last fixing)")
    for a, b in periods:
        x = fx[(fx.index >= a) & (fx.index <= b)]
        print(f"  {a} to {b}: {x.iloc[0]:.3f} / {x.min():.3f} / {x.max():.3f} / {x.iloc[-1]:.3f}")
    # correlation of daily-sampled monthly USD/CZK changes with world equity (USD) returns
    wm = lv["990100_USD"].groupby(lv["990100_USD"].index.to_period("M")).last().pct_change()
    fm = fx.groupby(fx.index.to_period("M")).last().pct_change()
    j = pd.concat([wm, fm], axis=1, keys=["w", "fx"]).dropna()
    print(f"\n## Monthly correlation, MSCI World USD return vs USD/CZK change, {j.index[0]} to {j.index[-1]}: {j.corr().iloc[0, 1]:.3f} (n={len(j)})")
    for a, b in (("2001-01", "2009-12"), ("2010-01", "2026-12")):
        jj = j[(j.index >= a) & (j.index <= b)]
        print(f"  {a} to {b}: {jj.corr().iloc[0, 1]:.3f}; months with world <= -5 %: mean USD/CZK change {jj.fx[jj.w <= -0.05].mean():+.2%} (n={int((jj.w <= -0.05).sum())})")

    # Czech tax on the full path (FIFO, 3-year test, 15 %, no exemption)
    graduated.after_tax("S1 ACWI net CZK daily", S1, "2001-01-01", rules=("BH", "R2-1"))
    graduated.after_tax("S1 ACWI net CZK daily", S1, "2010-01-01", rules=("BH", "R2-1"))
    graduated.after_tax("S4 US in CZK daily", S4, "1993-01-04", rules=("BH", "R2-1"))
    graduated.after_tax("S4 US in CZK daily", S4, "2010-01-01", rules=("BH", "R2-1"))


if __name__ == "__main__":
    main()
