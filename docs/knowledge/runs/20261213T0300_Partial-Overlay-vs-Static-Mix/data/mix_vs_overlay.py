#!/usr/bin/env python3
"""Own calculation (run 20261213T0300): ways to cut the drawdown of the benchmark for a CZK investor
on a CZK Trading 212 account. Compares buy and hold, static equity / safe mixes, a 50/50 partial
trend overlay and the full trend overlay (10-month SMA, 12-month momentum), on MSCI ACWI net in CZK,
2000-02 to 2026-11, before tax (full sample, episodes) and after Czech tax (rolling windows).

Standard library only. Raw data is NOT stored in the repository (MSCI data licence). Get it with
../../20261212T1500_Trend-Overlay-Global-Index-EUR-CZK/data/fetch_data.sh <dir>, plus for the bond
variant: curl -o <dir>/cz10y.csv "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_lt_mcby_m/M.MCBY.CZ?format=SDMX-CSV"
Then:  python3 -I mix_vs_overlay.py <dir> [--safe mmf|cash|bond] [--section all|full|rolling|tax]

Model (all CZK, month-end):
  equity  = MSCI ACWI net EUR x ECB CZK/EUR (same series as run 20261212T1500), minus TER 0.14 %/yr
  safe    = mmf : a CZK money-market fund (a security): CZ 1-month rate (Eurostat) minus 0.30 %/yr
                  (assumed fund cost); gains taxed only on sale like the ETF
            cash: broker cash interest at the CZ 1-month rate minus 0.50 %/yr (assumption), interest
                  taxed at 15 % every year (s. 8, no exemption)
            bond: approximate CZK government bond fund, modified duration 5, from the Eurostat CZ
                  10-year Maastricht yield: r = y(t-1)/12 - 5*(y(t)-y(t-1)), minus 0.20 %/yr; before
                  2000-05 the money-market rate. A crude proxy, labelled as such.
  costs   = equity trade 0.17 % per side (0.15 % FX + 0.02 % half spread, as run 20261212T1500,
            conservative for orders paid from an EUR balance); safe-asset trade 0.02 % per side.
  signals = month t-1 values of the EUR index (no look-ahead), as run 20261212T1500.
Strategies:
  BH             100 % equity, never traded
  S80..S30       static equity share, rebalanced every January to target
  S60band        60 % target, rebalanced at any month end when the weight is off by > 10 points
  P50-SMA10      half the account buy and hold, half switched equity <-> safe by SMA10 (no
  P50-TSMOM12    rebalancing between the halves)
  SMA10, TSMOM12 whole account switched equity <-> safe
Tax (Act 586/1992 Sb., version 157, s. 4(1)(t), (u), s. 8, s. 10, s. 16): lots FIFO; a lot held
  more than 36 months is exempt; otherwise gains of the year's sales are taxed at 15 % (losses
  offset within the year, never carried forward) unless the year's gross proceeds of all security
  sales total <= 100 000 CZK. Conservative reading: time-test-exempt proceeds are counted in the
  100 000 CZK sum. Tax is paid from the safe holding if possible, else from equity (no second-round
  tax). Everything is sold at the end of each window and taxed by the same rules.
"""
import sys, os, math, argparse, csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "20261212T1500_Trend-Overlay-Global-Index-EUR-CZK", "data"))
from global_trend_backtest import msci, ecb, eurostat, spliced_total_return  # noqa: E402

EQ_COST, SAFE_COST, TER, TAX, EXEMPT = 0.0017, 0.0002, 0.0014, 0.15, 100000.0


def load(d, safe_kind):
    D = lambda f: os.path.join(d, f)
    tr_eur, _ = spliced_total_return(msci(D("acwi_NETR_EUR.json")), msci(D("acwi_STRD_EUR.json")))
    czk = ecb(D("ecb_czk.csv"))
    eur_cash = {k: v / 100 / 12 for k, v in ecb(D("euribor1m.csv")).items()}
    cz_mm = {k: v / 100 / 12 for k, v in eurostat(D("es_cz.csv")).items()}
    months = sorted(m for m in tr_eur if m in czk and m in eur_cash and m in cz_mm)
    eq = {m: tr_eur[m] * czk[m] for m in months}
    safe_r = {}
    y10 = eurostat(D("cz10y.csv")) if safe_kind == "bond" else {}
    for i, m in enumerate(months):
        if safe_kind == "mmf":
            safe_r[m] = cz_mm[m] - 0.0030 / 12
        elif safe_kind == "cash":
            safe_r[m] = max(cz_mm[m] - 0.0050 / 12, 0.0)
        else:
            p = months[i - 1] if i else None
            if p and m in y10 and p in y10:
                safe_r[m] = y10[p] / 100 / 12 - 5 * (y10[m] - y10[p]) / 100 - 0.0020 / 12
            else:
                safe_r[m] = cz_mm[m] - 0.0020 / 12
    return months, tr_eur, eur_cash, eq, safe_r


def signal(rule, sig, sig_cash, months, i):
    p = months[i - 1]
    if rule == "SMA10":
        return 1 if sig[p] > sum(sig[months[k]] for k in range(i - 10, i)) / 10 else 0
    past = sig[p] / sig[months[i - 13]] - 1
    c12 = 1.0
    for k in range(i - 12, i):
        c12 *= 1 + sig_cash[months[k]]
    return 1 if past > c12 - 1 else 0


class Sleeve:
    """Holds equity lots and safe lots (each lot: [units, basis CZK, month index])."""
    def __init__(s):
        s.eq, s.sf, s.cash = [], [], 0.0


class Sim:
    def __init__(s, months, eq, safe_r, safe_kind, tax=True):
        s.months, s.eqp, s.safe_kind, s.tax_on = months, eq, safe_kind, tax
        # safe price index
        s.sfp, lvl = {}, 1.0
        for i, m in enumerate(months):
            if i:
                lvl *= 1 + safe_r[m]
            s.sfp[m] = lvl
        s.safe_r = safe_r
        s.eqn = {}
        lvl = 1.0
        for i, m in enumerate(months):  # equity price net of TER
            if i:
                lvl *= eq[m] / eq[months[i - 1]] - TER / 12
            s.eqn[m] = lvl
        s.reset()

    def reset(s):
        s.proceeds = s.gains = s.interest = 0.0
        s.taxes_paid, s.max_proc = 0.0, 0.0

    def val(s, sl, m):
        return (sum(l[0] for l in sl.eq) * s.eqn[m] + sum(l[0] for l in sl.sf) * s.sfp[m] + sl.cash)

    def eqval(s, sl, m):
        return sum(l[0] for l in sl.eq) * s.eqn[m]

    def buy(s, sl, kind, czk, i):
        m = s.months[i]
        if czk <= 0:
            return
        if kind == "eq":
            sl.eq.append([czk * (1 - EQ_COST) / s.eqn[m], czk, i])
        elif s.safe_kind == "cash":
            sl.cash += czk
        else:
            sl.sf.append([czk * (1 - SAFE_COST) / s.sfp[m], czk, i])

    def sell(s, sl, kind, czk, i):
        """Sell gross market value czk of kind (FIFO). Returns net cash."""
        m = s.months[i]
        if kind == "sf" and s.safe_kind == "cash":
            x = min(czk, sl.cash); sl.cash -= x; return x
        lots, price, cost = (sl.eq, s.eqn[m], EQ_COST) if kind == "eq" else (sl.sf, s.sfp[m], SAFE_COST)
        need, net = czk / price, 0.0
        while need > 1e-12 and lots:
            l = lots[0]
            if l[0] <= 1e-12:
                lots.pop(0); continue
            u = min(need, l[0]); frac = u / l[0]
            proc = u * price * (1 - cost); basis = l[1] * frac
            s.proceeds += proc
            if i - l[2] <= 36:
                s.gains += proc - basis
            l[0] -= u; l[1] -= basis; need -= u; net += proc
            if l[0] <= 1e-12:
                lots.pop(0)
        return net

    def move(s, sl, frm, to, czk, i):
        s.buy(sl, to, s.sell(sl, frm, czk, i), i)

    def settle(s, sleeves, i):
        t = 0.0
        if s.tax_on:
            if s.proceeds > EXEMPT and s.gains > 0:
                t += TAX * s.gains
            t += TAX * max(s.interest, 0.0)
        s.max_proc = max(s.max_proc, s.proceeds)
        s.proceeds = s.gains = s.interest = 0.0
        if t <= 0:
            return
        s.taxes_paid += t
        m = s.months[i]
        rem = t  # pay from the safe holding first, then from equity
        for sl in sleeves:
            avail = (sl.cash if s.safe_kind == "cash" else sum(l[0] for l in sl.sf) * s.sfp[m])
            x = min(rem, avail)
            if x > 0:
                s._shrink(sl, "sf", x, m); rem -= x
        for sl in sleeves:
            if rem <= 0:
                break
            x = min(rem, s.eqval(sl, m))
            if x > 0:
                s._shrink(sl, "eq", x, m); rem -= x

    def _shrink(s, sl, kind, czk, m):
        if kind == "sf" and s.safe_kind == "cash":
            sl.cash -= czk; return
        lots, price = (sl.eq, s.eqn[m]) if kind == "eq" else (sl.sf, s.sfp[m])
        tot = sum(l[0] for l in lots) * price
        if tot <= 0:
            return
        f = max(0.0, 1 - czk / tot)
        for l in lots:
            l[0] *= f; l[1] *= f

    def run(s, strat, start_i, n, size, sigs):
        """Returns (final net value, max drawdown at month end, list of month-end values, taxes)."""
        s.reset()
        months = s.months
        kind, w = strat
        sleeves = [Sleeve(), Sleeve()] if kind == "partial" else [Sleeve()]
        # initial allocation at the start month's prices (month start_i-1 close)
        i0 = start_i - 1
        if kind == "bh":
            s.buy(sleeves[0], "eq", size, i0)
        elif kind in ("static", "band"):
            s.buy(sleeves[0], "eq", size * w, i0); s.buy(sleeves[0], "sf", size * (1 - w), i0)
        elif kind == "overlay":
            pos = sigs[w][start_i]
            s.buy(sleeves[0], "eq" if pos else "sf", size, i0)
        elif kind == "partial":
            pos = sigs[w][start_i]
            s.buy(sleeves[0], "eq", size / 2, i0)
            s.buy(sleeves[1], "eq" if pos else "sf", size / 2, i0)
        state = sigs[w][start_i] if kind in ("overlay", "partial") else None
        year = months[i0][:4]
        vals, peak, mdd = [], size, 0.0
        for i in range(start_i, start_i + n):
            m = months[i]
            # cash interest for the month
            if s.safe_kind == "cash":
                for sl in sleeves:
                    inc = sl.cash * s.safe_r[m]; sl.cash += inc; s.interest += inc
            v = sum(s.val(sl, m) for sl in sleeves)
            vals.append(v); peak = max(peak, v); mdd = max(mdd, 1 - v / peak)
            last = i == start_i + n - 1
            if last:
                break
            # decisions at month end m for next month
            nxt = months[i + 1]
            if nxt[:4] != m[:4]:
                if kind == "static":
                    sl = sleeves[0]; tv = s.val(sl, m); e = s.eqval(sl, m); tgt = tv * w
                    if e > tgt:
                        s.move(sl, "eq", "sf", e - tgt, i)
                    elif tgt > e:
                        s.move(sl, "sf", "eq", tgt - e, i)
            if kind == "band":
                sl = sleeves[0]; tv = s.val(sl, m); e = s.eqval(sl, m)
                if abs(e / tv - w) > 0.10:
                    tgt = tv * w
                    if e > tgt:
                        s.move(sl, "eq", "sf", e - tgt, i)
                    else:
                        s.move(sl, "sf", "eq", tgt - e, i)
            if kind in ("overlay", "partial"):
                new = sigs[w][i + 1]
                sl = sleeves[-1]
                if new != state:
                    if new == 1:
                        s.move(sl, "sf", "eq", s.val(sl, m) - s.eqval(sl, m), i)
                    else:
                        s.move(sl, "eq", "sf", s.eqval(sl, m), i)
                    state = new
            if nxt[:4] != m[:4]:
                s.settle(sleeves, i)
        s.max_inwin = s.max_proc  # largest yearly gross proceeds before the final liquidation year
        # liquidate at the end month
        iL = start_i + n - 1; mL = months[iL]
        net = 0.0
        for sl in sleeves:
            net += s.sell(sl, "eq", s.eqval(sl, mL), iL)
            if s.safe_kind == "cash":
                net += sl.cash; sl.cash = 0
            else:
                net += s.sell(sl, "sf", sum(l[0] for l in sl.sf) * s.sfp[mL], iL)
        # final tax
        t = 0.0
        if s.tax_on:
            if s.proceeds > EXEMPT and s.gains > 0:
                t += TAX * s.gains
            t += TAX * max(s.interest, 0.0)
        s.max_proc = max(s.max_proc, s.proceeds)
        s.taxes_paid += t
        return net - t, mdd, vals


STRATS = [("BH", ("bh", None)), ("S80", ("static", 0.8)), ("S70", ("static", 0.7)),
          ("S60", ("static", 0.6)), ("S50", ("static", 0.5)), ("S40", ("static", 0.4)),
          ("S30", ("static", 0.3)), ("S60band", ("band", 0.6)),
          ("P50-SMA10", ("partial", "SMA10")), ("P50-TSMOM12", ("partial", "TSMOM12")),
          ("SMA10", ("overlay", "SMA10")), ("TSMOM12", ("overlay", "TSMOM12"))]

EPISODES = [("2000-03 dot-com", "200002", "200312"), ("2007-09 GFC", "200706", "200912"),
            ("2011 euro", "201104", "201212"), ("2015-16", "201505", "201606"),
            ("2018 Q4", "201809", "201906"), ("2020 Covid", "202001", "202012"),
            ("2022", "202112", "202306")]


def pct(xs, q):
    xs = sorted(xs); k = (len(xs) - 1) * q; f = math.floor(k); c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("d")
    ap.add_argument("--safe", choices=["mmf", "cash", "bond"], default="mmf")
    ap.add_argument("--section", choices=["all", "full", "rolling", "tax"], default="all")
    a = ap.parse_args()
    months, tr_eur, eur_cash, eq, safe_r = load(a.d, a.safe)
    sigs = {r: {i: signal(r, tr_eur, eur_cash, months, i) for i in range(13, len(months))}
            for r in ("SMA10", "TSMOM12")}
    print(f"MSCI ACWI net in CZK, {months[13]}..{months[-1]}; safe asset: {a.safe}")
    if a.section in ("all", "full"):
        sim = Sim(months, eq, safe_r, a.safe, tax=False)
        for label, s0, e0 in (("Full 2000-02..2026-11", "200002", "209912"),
                              ("Post-2009 2009-07..2026-11", "200907", "209912"),
                              ("Last 10 years 2016-12..2026-11", "201612", "209912")):
            si = max(13, next(k for k, m in enumerate(months) if m >= s0))
            n = len(months) - si
            print(f"\n{label}: before tax, after trading costs and TER ({n} months)")
            print(f"{'strategy':12} {'CAGR':>7} {'vol':>6} {'maxDD':>6} {'CAGR-BH':>8}")
            base = None
            for name, st in STRATS:
                v, mdd, vals = sim.run(st, si, n, 100.0, sigs)
                rets = [vals[0] / 100 - 1] + [vals[k] / vals[k - 1] - 1 for k in range(1, len(vals))]
                cagr = (v / 100) ** (12 / n) - 1
                mu = sum(rets) / n; sd = math.sqrt(sum((r - mu) ** 2 for r in rets) / (n - 1)) * math.sqrt(12)
                base = cagr if name == "BH" else base
                print(f"{name:12} {cagr*100:6.2f}% {sd*100:5.1f}% {mdd*100:5.1f}% {(cagr-base)*100:+7.2f}")
        print("\nDrawdown within episodes (month end, peak to trough inside the window, before tax)")
        print(f"{'strategy':12} " + " ".join(f"{e[0][:10]:>10}" for e in EPISODES))
        for name, st in STRATS:
            row = []
            for _, s0, e0 in EPISODES:
                si = max(13, next(k for k, m in enumerate(months) if m >= s0))
                ei = next(k for k, m in enumerate(months) if m >= e0)
                _, mdd, _ = sim.run(st, si, ei - si + 1, 100.0, sigs)
                row.append(mdd)
            print(f"{name:12} " + " ".join(f"{x*100:9.1f}%" for x in row))
    if a.section in ("all", "rolling"):
        sim = Sim(months, eq, safe_r, a.safe, tax=True)
        for H in (3, 5, 10):
            n = H * 12
            starts = list(range(14, len(months) - n + 1))
            print(f"\nRolling {H}-year windows after costs and Czech tax: {len(starts)} monthly starts "
                  f"({months[starts[0]]}..{months[starts[-1]]}), overlapping")
            print(f"{'strategy':12} {'size':>7} {'>BH':>5} {'>SMA10':>6} {'med d/yr':>8} {'p10 d':>6} {'p90 d':>6} "
                  f"{'med net/yr':>10} {'medDD':>6} {'p90DD':>6} {'worstDD':>7}")
            for size in (2000, 50000, 100000):
                res = {}
                for name, st in STRATS:
                    res[name] = [sim.run(st, s, n, float(size), sigs)[:2] for s in starts]
                for name, _ in STRATS:
                    r = res[name]; b = res["BH"]; o = res["SMA10"]
                    d = [((x[0] / size) ** (1 / H) - (y[0] / size) ** (1 / H)) * 100 for x, y in zip(r, b)]
                    net = [((x[0] / size) ** (1 / H) - 1) * 100 for x in r]
                    dd = [x[1] for x in r]
                    gtb = sum(x[0] > y[0] for x, y in zip(r, b)) / len(r)
                    gto = sum(x[0] > y[0] for x, y in zip(r, o)) / len(r)
                    print(f"{name:12} {size:7d} {gtb*100:4.0f}% {gto*100:5.0f}% {pct(d,.5):+8.2f} {pct(d,.1):+6.2f} {pct(d,.9):+6.2f} "
                          f"{pct(net,.5):9.2f}% {pct(dd,.5)*100:5.1f}% {pct(dd,.9)*100:5.1f}% {max(dd)*100:6.1f}%")
                print()
    if a.section in ("all", "tax"):
        sim = Sim(months, eq, safe_r, a.safe, tax=True)
        print("\nTax diagnostics, whole sample from 2000-02, start 50 000 and 100 000 CZK:")
        print(f"{'strategy':12} {'size':>7} {'final net':>10} {'taxes paid':>10} {'max yearly proceeds (excl. final sale)':>38}")
        for size in (50000, 100000):
            for name, st in STRATS:
                v, mdd, vals = sim.run(st, 14, len(months) - 14, float(size), sigs)
                print(f"{name:12} {size:7d} {v:10.0f} {sim.taxes_paid:10.0f} {sim.max_inwin:38.0f}")


if __name__ == "__main__":
    main()
