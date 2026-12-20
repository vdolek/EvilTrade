"""Own calculation (evidence type `own`, PROTOCOL 4.7), pre-registered in the start commit of run
20261220T0900_Crisis-Rebalancing-Sleeve (Q-157). Does a cash sleeve deployed into the index after
20 % / 30 % drawdowns ("buy when others must sell") beat 100 % buy and hold?

Rules (fixed a priori, see README pre-registration):
  BH     100 % index.
  S20    80/20 index/cash. Index month-end drawdown from its running month-end peak >= 20 %: move half
         of the sleeve's cash into the index; >= 30 %: move the rest. First month-end at a new high
         after a deployment: rebalance to 80/20. No other trading.
  S10    same with a 10 % sleeve.
  S20-Y  S20 plus a rebalance to 80/20 every January month-end when no deployment is outstanding.
  M80    static 80/20, rebalanced every January month-end, no triggers (control).
  DCA-BH / DCA-S20: one unit contributed every month-end; DCA-BH invests it at once; DCA-S20 sends
         80 % to the index and 20 % to cash, deploys all accumulated cash half at 20 % and the rest
         at 30 %; while deployed, contributions go 100 % to the index; after a new high the 80/20
         split resumes (no selling).
Signal and trade at the same month-end close (monthly data). Cost 10 bps per unit of index traded,
initial purchase included. Cash earns the sample's cash rate.

Inputs (not committed; licences): run ./fetch_inputs.sh in an empty directory, then
  python3 -I sleeve.py <that directory> > sleeve.txt
"""
import datetime as dt
import json
import os
import sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + "/../../../tools/backtest")
from cz_tax import LotBook  # noqa: E402  (repo code, run 20261218T0300)

COST = 0.001
RULES = ["BH", "S20", "S10", "S20-Y", "M80"]


# ---------------------------------------------------------------- loaders
def french_daily_to_monthly(path):
    rows = []
    for line in open(path, encoding="latin-1"):
        p = [s.strip() for s in line.split(",")]
        if len(p) >= 5 and len(p[0]) == 8 and p[0].isdigit():
            rows.append((p[0], float(p[1]) / 100, float(p[-1]) / 100))
    df = pd.DataFrame(rows, columns=["d", "XS", "RF"])
    df["d"] = pd.to_datetime(df["d"], format="%Y%m%d")
    df = df.set_index("d")
    df["R"] = df.XS + df.RF
    g = df.groupby(df.index.to_period("M"))
    m = pd.DataFrame({"R": g.R.apply(lambda x: (1 + x).prod() - 1),
                      "RF": g.RF.apply(lambda x: (1 + x).prod() - 1)})
    m.index = m.index.to_timestamp("M")
    return m


def french_monthly(path):
    rows = []
    for line in open(path, encoding="latin-1"):
        p = [s.strip() for s in line.split(",")]
        if len(p) >= 5 and len(p[0]) == 6 and p[0].isdigit():
            rows.append((p[0], float(p[1]) / 100, float(p[-1]) / 100))
        elif rows and not (len(p) >= 5 and p[0].isdigit()):
            break
    df = pd.DataFrame(rows, columns=["d", "XS", "RF"])
    df["d"] = pd.to_datetime(df["d"], format="%Y%m") + pd.offsets.MonthEnd(0)
    df = df.set_index("d")
    df["R"] = df.XS + df.RF
    return df[["R", "RF"]]


def cnb_repo(path):
    rows = []
    for line in open(path, encoding="utf-8-sig"):
        p = line.strip().split("|")
        if len(p) == 2 and p[0].isdigit():
            rows.append((pd.Timestamp(p[0]), float(p[1].replace(",", ".")) / 100))
    return pd.Series(dict(rows)).sort_index()


def acwi_czk(pj, prepo):
    lv = json.load(open(pj))["indexes"]["INDEX_LEVELS"]
    s = pd.Series({pd.Timestamp(str(x["calc_date"])): x["level_eod"] for x in lv}).sort_index()
    s.index = s.index + pd.offsets.MonthEnd(0)
    s = s[~s.index.duplicated(keep="last")]
    r = s.pct_change().dropna()
    repo = cnb_repo(prepo)
    # rate in force at the previous month-end, compounded over one month
    rate = repo.reindex(repo.index.union(s.index)).ffill().reindex(s.index).shift(1).reindex(r.index)
    rf = (1 + rate) ** (1 / 12) - 1
    return pd.DataFrame({"R": r, "RF": rf})


# ---------------------------------------------------------------- simulation
def simulate(R, RF, months, rule, contrib=False, record=False):
    """R, RF numpy arrays of monthly returns; months = month numbers (1-12) of each bar's close.
    Bar 0's close is the start (allocation at the start, before bar 0's return). Returns final
    wealth (lump sum 1, or contributions of 1 per month-end incl. the start) and stats."""
    sleeve = {"S20": 0.2, "S10": 0.1, "S20-Y": 0.2, "M80": 0.2, "BH": 0.0, "DCA-BH": 0.0, "DCA-S20": 0.2}[rule]
    trig = rule in ("S20", "S10", "S20-Y", "DCA-S20")
    lvl, peak = 1.0, 1.0
    E = (1 - sleeve) * (1 - COST)
    C = sleeve
    if contrib:
        E, C = (1 - sleeve) * (1 - COST), sleeve
    stage, deployments, turnover = 0, 0, 1 - sleeve
    path, maxdd, wpeak, eq_share = [], 0.0, 1.0, []
    for i in range(len(R)):
        E *= 1 + R[i]
        C *= 1 + RF[i]
        lvl *= 1 + R[i]
        newhigh = lvl >= peak
        peak = max(peak, lvl)
        dd = 1 - lvl / peak
        tot = E + C
        if trig:
            if stage < 2 and dd >= 0.30:
                amt = C
                stage = 2
                deployments += 1
            elif stage == 0 and dd >= 0.20:
                amt = C / 2
                stage = 1
                deployments += 1
            else:
                amt = 0.0
            if amt > 0:
                C -= amt
                E += amt * (1 - COST)
                turnover += amt
            if stage > 0 and newhigh:
                stage = 0
                if not contrib:
                    tgt = (1 - sleeve) * tot
                    d = E - tgt
                    if d > 0:
                        E -= d
                        C += d * (1 - COST)
                    else:
                        C -= -d
                        E += -d * (1 - COST)
                    turnover += abs(d)
        if rule in ("M80", "S20-Y") and months[i] == 1 and stage == 0:
            tgt = (1 - sleeve) * (E + C)
            d = E - tgt
            if d > 0:
                E -= d
                C += d * (1 - COST)
            else:
                C -= -d
                E += -d * (1 - COST)
            turnover += abs(d)
        if contrib:
            if rule == "DCA-BH" or stage > 0:
                E += 1 - COST
            else:
                E += (1 - sleeve) * (1 - COST)
                C += sleeve
        w = E + C
        wpeak = max(wpeak, w)
        maxdd = max(maxdd, 1 - w / wpeak)
        eq_share.append(E / w)
        if record:
            path.append((E, C))
    out = dict(W=E + C, deployments=deployments, maxdd=maxdd, eq=float(np.mean(eq_share)),
               turnover=turnover)
    if record:
        out["path"] = path
    return out


def cagr(w, n):
    return w ** (12 / n) - 1


def full(name, D, a=None, b=None):
    d = D.loc[a:b] if (a or b) else D
    R, RF, mo = d.R.to_numpy(), d.RF.to_numpy(), d.index.month.to_numpy()
    n = len(R)
    print(f"\n## Full period {name}: {d.index[0]:%Y-%m} to {d.index[-1]:%Y-%m} ({n} months)")
    print("  rule  | CAGR   | minus BH (pp/yr) | max DD (monthly) | avg equity share | deployments | cumulative amount traded (start wealth = 1, not scaled by growth)")
    res = {r: simulate(R, RF, mo, r) for r in RULES}
    bh = cagr(res["BH"]["W"], n)
    for r in RULES:
        x = res[r]
        c = cagr(x["W"], n)
        print(f"  {r:6s}| {c:6.2%} | {100 * (c - bh):+6.2f} | {x['maxdd']:6.1%} | {x['eq']:5.1%} | {x['deployments']:3d} | {x['turnover']:5.2f}")
    return res


def windows(name, D, years=10, contrib=False):
    R, RF, mo = D.R.to_numpy(), D.RF.to_numpy(), D.index.month.to_numpy()
    L = 12 * years
    rules = ["DCA-BH", "DCA-S20"] if contrib else RULES
    starts = range(0, len(R) - L + 1)
    W = {r: np.array([simulate(R[s:s + L], RF[s:s + L], mo[s:s + L], r, contrib=contrib)["W"] for s in starts])
         for r in rules}
    base = "DCA-BH" if contrib else "BH"
    print(f"\n## Rolling {years}-year windows {name}{' (monthly contributions)' if contrib else ''}: "
          f"{len(starts)} windows, starts {D.index[0]:%Y-%m} to {D.index[len(R) - L]:%Y-%m}")
    print("  rule vs " + base + " | median ratio | p10 | p90 | share > 1 | median vs M80 | share > M80")
    for r in rules:
        if r == base:
            continue
        q = W[r] / W[base]
        line = f"  {r:7s} | {np.median(q):.3f} | {np.percentile(q, 10):.3f} | {np.percentile(q, 90):.3f} | {np.mean(q > 1):5.1%}"
        if not contrib:
            m = W[r] / W["M80"]
            line += f" | {np.median(m):.3f} | {np.mean(m > 1):5.1%}"
        print(line)
    return W


def after_tax(name, D, rate=0.15):
    """Explicit units and FIFO lots on the CZK sample; tax at each year end: 15 % on the year's net
    non-exempt securities gain (3-year test, no exemption, U-14) and 15 % on cash interest."""
    R, RF, mo = D.R.to_numpy(), D.RF.to_numpy(), D.index.month.to_numpy()
    idx = D.index
    n = len(R)
    print(f"\n## After Czech tax {name}: {idx[0]:%Y-%m} to {idx[-1]:%Y-%m} (start allocation at the close before the first bar)")
    print("  rule  | pre-tax CAGR | after-tax CAGR (liquidated) | securities tax + interest tax (share of start) | after-tax wealth vs BH")
    res = {}
    for rule in RULES:
        p = simulate(R, RF, mo, rule, record=True)["path"]
        price, units, cash = 1.0, 0.0, 1.0
        book = LotBook()
        start = (idx[0] - pd.offsets.MonthEnd(1)).date()
        sleeve = 0.0 if rule == "BH" else (0.1 if rule == "S10" else 0.2)
        u = (1 - sleeve) * (1 - COST) / price
        book.buy("IDX", start, u, price, (1 - sleeve) * COST)
        units, cash = u, sleeve
        sec_tax = int_tax = 0.0
        interest_y = 0.0
        for k in range(n):
            d = idx[k].date()
            price *= 1 + R[k]
            it = cash * RF[k]
            cash += it
            interest_y += it
            # target index value after this bar's trades, from the pre-tax path (scaled by wealth)
            E_t, C_t = p[k]
            share = E_t / (E_t + C_t)
            val = units * price + cash
            tgt_units = share * val / price
            du = tgt_units - units
            if abs(du) * price > 1e-9 * val:
                c = COST * abs(du) * price
                if du > 0:
                    book.buy("IDX", d, du, price, c)
                    cash -= du * price + c
                else:
                    book.sell("IDX", d, -du, price, c)
                    cash += -du * price - c
                units = tgt_units
            last = k == n - 1
            if last and units > 0:
                c = COST * units * price
                book.sell("IDX", d, units, price, c)
                cash += units * price - c
                units = 0.0
            if last or idx[k + 1].year != idx[k].year:
                st = rate * max(0.0, book.taxable_securities_by_year().get(d.year, 0.0))
                ti = rate * max(0.0, interest_y)
                cash -= st + ti
                sec_tax += st
                int_tax += ti
                interest_y = 0.0
        res[rule] = cash
        pre = simulate(R, RF, mo, rule)["W"]
        print(f"  {rule:6s}| {cagr(pre, n):6.2%} | {cagr(cash, n):6.2%} | {sec_tax:.3f} + {int_tax:.3f} | {cash / res['BH']:.3f}")
    return res


def episodes(name, D):
    """Each deployment episode of S20: date of first deployment, stages, months to new high."""
    lvl = (1 + D.R).cumprod()
    peak = lvl.cummax()
    dd = 1 - lvl / peak
    print(f"\n## S20 deployment episodes {name}")
    print("  first deployment (20 %) | 30 % reached | trough DD | rebuild (new high) | months deployed")
    inep, t20, t30, trough = False, None, None, 0.0
    for t, x in dd.items():
        if not inep and x >= 0.20:
            inep, t20, t30, trough = True, t, (t if x >= 0.30 else None), x
        elif inep:
            trough = max(trough, x)
            if t30 is None and x >= 0.30:
                t30 = t
            if x == 0:
                months = (t.year - t20.year) * 12 + t.month - t20.month
                print(f"  {t20:%Y-%m} | {t30:%Y-%m}" if t30 is not None else f"  {t20:%Y-%m} | -", end="")
                print(f" | {trough:5.1%} | {t:%Y-%m} | {months}")
                inep = False
    if inep:
        print(f"  {t20:%Y-%m} | {t30:%Y-%m}" if t30 is not None else f"  {t20:%Y-%m} | -", end="")
        print(f" | {trough:5.1%} | open | -")


def main():
    d = sys.argv[1]
    us = french_daily_to_monthly(os.path.join(d, "F-F_Research_Data_Factors_daily.csv"))
    dev = french_monthly(os.path.join(d, "Developed_3_Factors.csv"))
    dev = dev.join(us.RF.rename("USRF"), how="inner")
    dev["RF"] = dev.USRF  # cash = US T-bill (the file's RF column is the same series)
    dev = dev[["R", "RF"]]
    cz = acwi_czk(os.path.join(d, "msci_892400_CZK_m.json"), os.path.join(d, "cnb_repo.txt"))
    print("# Crisis-rebalancing sleeve (run 20261220T0900), own calculation, monthly, 10 bps per unit traded")
    for name, D in [("US total market (French), USD", us), ("Developed (French), USD", dev),
                    ("MSCI ACWI net in CZK, CNB repo cash", cz)]:
        full(name, D)
        if name.startswith("US"):
            full(name + " in-sample", D, None, "2009-12-31")
            full(name + " hold-out", D, "2010-01-01", None)
        windows(name, D)
        windows(name, D, contrib=True)
        episodes(name, D)
    after_tax("MSCI ACWI net in CZK", cz)
    after_tax("MSCI ACWI net in CZK, hold-out 2010+", cz.loc["2010-01-01":])


if __name__ == "__main__":
    main()
