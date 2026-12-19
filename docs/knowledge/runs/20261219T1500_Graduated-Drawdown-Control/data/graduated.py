"""Own calculation (evidence type `own`, PROTOCOL 4.7), pre-registered in the start commit of run
20261219T1500_Graduated-Drawdown-Control. Graduated drawdown control versus the 0/1 stop.

Rule G(m): target exposure w* = clip(m * (E - 0.8 * P) / E, 0, 1); E = account equity at the close,
P = its running peak; the rest earns the cash rate. Variants: m in {3, 5, 10}; resets 0 (pure
ratchet), 1 (one reset), inf (descriptive). Reset trigger: E <= 0.85 * P and a month-end close of
the index above its 10-month SMA of month-end closes; then P := E.
Daily data: decision at close t, applied to the return of bar t+2 (filled at close t+1), trade only
if |w* - w| >= 0.05. Monthly data: decision and fill at the month-end close, no band.
Costs: 10 bps per unit of exposure traded. Comparators: buy and hold (1x) and R2-1 (absolute 20 %
stop from the peak, one restart at the first month-end close above SMA10 with the peak reset, a
second stop stays flat), same code path.

Tax part: explicit FIFO lots (tools/backtest/cz_tax.py LotBook), 15 %, 3-year time test, no
100 000 CZK exemption; tax of year y paid from the account at the last bar of year y; final
liquidation taxed the same way (buy and hold: its lots pass the time test, so its tax is zero
unless the path is shorter than 3 years).

Inputs (not committed; licences): run ../../20261217T0300_Restart-Rule-After-DD-Stop/data/fetch_inputs.sh,
then: python3 -I graduated.py F-F_Research_Data_Factors_daily.csv Developed_3_Factors.csv acwi_NETR_EUR.json ecb_czk.csv
"""
import datetime as dt
import math
import sys

import numpy as np
import pandas as pd

HERE = __file__.rsplit("/", 1)[0]
sys.path.insert(0, HERE + "/../../20261217T0300_Restart-Rule-After-DD-Stop/data")
sys.path.insert(0, HERE + "/../../../tools/backtest")
from restart_rules import acwi_czk, french, prep  # noqa: E402  (repo code, run 20261217T0300)
from cz_tax import LotBook  # noqa: E402  (repo code, tools/backtest)

COST = 0.001
FLOOR = 0.80
RESET_DD = 0.15
BAND = 0.05
RULES = ["BH", "R2-1", "G3", "G3-1", "G5", "G5-1", "G10", "G10-1", "G5-inf"]


def parse(rule):
    if rule in ("BH", "R2-1"):
        return rule, None, None
    base, _, rs = rule.partition("-")
    m = int(base[1:])
    resets = 0 if rs == "" else (math.inf if rs == "inf" else int(rs))
    return "G", m, resets


def simulate(D, s, e, rule, record=False):
    """Simulate bars s..e-1. Returns stats; with record=True also the per-bar weight path."""
    r, rf, me, above, lag = D["r"], D["rf"], D["me"], D["above"], D["lag"]
    kind, m, max_resets = parse(rule)
    daily = lag == 1
    eq, peak = 1.0, 1.0
    w = 1.0 if kind in ("BH", "R2-1") else min(1.0, m * (1 - FLOOR))
    eq -= COST * w * eq  # initial purchase (same for every rule incl. BH; cancels in ratios)
    pend = None
    resets = 0
    stopped, waiting, restarts = False, False, 0
    traded = 0.0
    expo = 0.0
    gpeak, gdd = eq, 0.0
    wpath = np.empty(e - s) if record else None
    for k, t in enumerate(range(s, e)):
        if pend is not None and pend[1] == t:
            nw = pend[0]
            traded += abs(nw - w)
            eq -= COST * abs(nw - w) * eq
            w = nw
            pend = None
        eq *= 1 + w * r[t] + (1 - w) * rf[t]
        expo += w
        if record:
            wpath[k] = w
        gpeak = max(gpeak, eq)
        gdd = min(gdd, eq / gpeak - 1)
        peak = max(peak, eq)
        if t == e - 1:
            break
        apply_at = t + 1 + lag
        if apply_at >= e:
            continue
        if kind == "BH":
            continue
        if kind == "R2-1":
            if pend is not None:
                continue
            if not stopped and w > 0 and eq <= peak * FLOOR:
                stopped = True
                pend = (0.0, apply_at)
                if restarts >= 1:
                    waiting = True
            elif stopped and not waiting and me[t] and above[t]:
                stopped = False
                restarts += 1
                peak = eq
                pend = (1.0, apply_at)
            continue
        # graduated rule
        if resets < max_resets and eq <= peak * (1 - RESET_DD) and me[t] and above[t]:
            peak = eq
            resets += 1
        tgt = min(1.0, max(0.0, m * (eq - FLOOR * peak) / eq))
        cur = pend[0] if pend is not None else w
        if daily:
            if abs(tgt - cur) >= BAND:
                pend = (tgt, apply_at)
        else:
            if tgt != cur:
                pend = (tgt, apply_at)
    bh = np.prod(1 + r[s:e])
    out = dict(ratio=eq / bh, eq=eq, bh=bh, gdd=gdd, expo=expo / (e - s),
               turn=traded / ((e - s) / D["ppy"]), locked=w < 0.05, resets=resets + restarts)
    if record:
        out["w"] = wpath
    return out


def windows(D, years, rule):
    n = int(years * D["ppy"])
    me_idx = np.flatnonzero(np.r_[True, D["mnum"][1:] != D["mnum"][:-1]])
    return [simulate(D, s, s + n, rule) for s in me_idx if s + n <= len(D["r"])]


def report(name, D):
    print(f"\n## {name}: {D['idx'][0].date()} to {D['idx'][-1].date()} ({'daily' if D['lag'] else 'monthly'})")
    for years in (5, 10):
        print(f"  {years}-year windows | rule | median ratio vs BH | p10 | share >=1 | worst DD from peak | p5 DD | share DD<-20% | share DD<-25% | mean exposure | units traded/yr | share ending locked | n")
        for rule in RULES:
            W = windows(D, years, rule)
            ratio = np.array([x["ratio"] for x in W]); gdd = np.array([x["gdd"] for x in W])
            print(f"    {rule:6s} | {np.median(ratio):.3f} | {np.percentile(ratio, 10):.3f} | {np.mean(ratio >= 1):5.1%} | {gdd.min():6.1%} | {np.percentile(gdd, 5):6.1%} | {np.mean(gdd < -0.20):5.1%} | {np.mean(gdd < -0.25):5.1%} | {np.mean([x['expo'] for x in W]):.2f} | {np.mean([x['turn'] for x in W]):.2f} | {np.mean([x['locked'] for x in W]):5.1%} | {len(W)}")


def full(name, D, a, b=None):
    idx = D["idx"]
    s = int(np.searchsorted(idx, pd.Timestamp(a)))
    e = len(idx) if b is None else int(np.searchsorted(idx, pd.Timestamp(b), side="right"))
    yrs = (e - s) / D["ppy"]
    print(f"\n## Full path {name}: {idx[s].date()} to {idx[e-1].date()} ({yrs:.1f} years)")
    print("  rule | CAGR | max DD | mean exposure | units traded/yr | ends locked | end wealth vs BH")
    for rule in RULES:
        x = simulate(D, s, e, rule)
        print(f"    {rule:6s} | {x['eq'] ** (1 / yrs) - 1:6.2%} | {x['gdd']:6.1%} | {x['expo']:.2f} | {x['turn']:.2f} | {x['locked']} | {x['ratio']:.3f}")


def after_tax(name, D, a, rules=("BH", "R2-1", "G5-1", "G10-1"), rate=0.15):
    """Explicit units, cash and FIFO lots; tax paid at each year end; liquidation at the end."""
    idx, r, rf = D["idx"], D["r"], D["rf"]
    s = int(np.searchsorted(idx, pd.Timestamp(a)))
    e = len(idx)
    yrs = (e - s) / D["ppy"]
    print(f"\n## After Czech tax (15 %, FIFO, 3-year test, no exemption) {name}: {idx[s].date()} to {idx[e-1].date()}")
    print("  rule | pre-tax CAGR | after-tax CAGR (liquidated at end) | tax paid as share of start | after-tax end wealth vs BH")
    res = {}
    for rule in rules:
        wpath = simulate(D, s, e, rule, record=True)["w"]
        price = 1.0
        units, cash = 0.0, 1.0
        book = LotBook()
        taxpaid = 0.0
        for k, t in enumerate(range(s, e)):
            d = idx[t].date()
            # trade to the weight in force for this bar's return, at the previous close
            val = units * price + cash
            tgt_units = wpath[k] * val / price
            du = tgt_units - units
            if abs(du) > 1e-12:
                c = COST * abs(du) * price
                if du > 0:
                    book.buy("IDX", d, du, price, c)
                    cash -= du * price + c
                else:
                    book.sell("IDX", d, -du, price, c)
                    cash += -du * price - c
                units = tgt_units
            price *= 1 + r[t]
            cash *= 1 + rf[t]
            last_of_year = (t == e - 1) or idx[t + 1].year != idx[t].year
            if t == e - 1 and units > 0:
                c = COST * units * price
                book.sell("IDX", d, units, price, c)
                cash += units * price - c
                units = 0.0
            if last_of_year:
                tx = rate * max(0.0, book.taxable_securities_by_year().get(d.year, 0.0))
                cash -= tx
                taxpaid += tx
        end = units * price + cash
        res[rule] = end
        pre = simulate(D, s, e, rule)["eq"]
        print(f"    {rule:6s} | {pre ** (1 / yrs) - 1:6.2%} | {end ** (1 / yrs) - 1:6.2%} | {taxpaid:.3f} | {end / res['BH']:.3f}")
    return res


def main():
    us = french(sys.argv[1], True)
    cut = int(np.searchsorted(us.index, pd.Timestamp("2010-01-01")))
    Dus = prep(us, True)
    Din, Dout = prep(us.iloc[:cut], True), prep(us.iloc[cut:], True)
    Ddev = prep(french(sys.argv[2], False), False)
    Dac = prep(acwi_czk(sys.argv[3], sys.argv[4]), False)
    # monthly US (month-end compounding of the daily file) for the monthly-rebalancing check
    usm = us.groupby(us.index.to_period("M")).agg(lambda x: np.prod(1 + x) - 1)
    usm.index = usm.index.to_timestamp("M")
    Dusm = prep(usm, False)
    report("US daily, in-sample", Din)
    report("US daily, hold-out", Dout)
    report("Developed markets monthly", Ddev)
    report("MSCI ACWI net in CZK monthly (cash 2.44 %/yr)", Dac)
    report("US monthly (from daily), whole sample, monthly rebalancing check", Dusm)
    full("US daily", Dus, "2010-01-01")
    full("US daily", Dus, "2016-01-01")
    full("US daily 1926-2009", Dus, "1926-07-01", "2009-12-31")
    full("Developed monthly", Ddev, "1990-07-01")
    full("MSCI ACWI CZK monthly", Dac, "2001-01-01")
    after_tax("US daily (index units, no FX)", Dus, "2010-01-01")
    after_tax("MSCI ACWI net in CZK monthly", Dac, "2001-01-01")
    after_tax("MSCI ACWI net in CZK monthly", Dac, "2010-01-01")


if __name__ == "__main__":
    main()
