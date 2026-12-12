#!/usr/bin/env python3
"""Own calculation (run 20261212T1500): long/cash trend rules on MSCI ACWI in EUR and CZK.
Standard library only. Raw data is NOT stored in the repository (MSCI data licence); run
fetch_data.sh first, then:  python3 -I global_trend_backtest.py <data dir> [--tax]

Inputs (all month-end unless stated):
  acwi_NETR_EUR.json, acwi_STRD_EUR.json, acwi_NETR_USD.json, world_NETR_EUR.json, world_STRD_EUR.json
      MSCI end-of-day index levels (app2.msci.com indexmaster service), code 892400 (ACWI),
      990100 (World); NETR = net total return, STRD = price.
  ecb_czk.csv   ECB reference rate CZK per EUR, end of period (EXR M.CZK.EUR.SP00.E)
  ecb_usd.csv   ECB reference rate USD per EUR, end of period (EXR M.USD.EUR.SP00.E)
  euribor1m.csv ECB, Euribor 1-month, monthly average (FM M.U2.EUR.RT.MM.EURIBOR1MD_.HSTA)
  es_cz.csv     Eurostat irt_st_m, CZ 1-month money market rate, monthly (IRT_M1)

Rules (signal at month end t from data up to t, position held during month t+1):
  SMA10   invested if index level > mean of the last 10 month-end levels (Faber), else cash
  TSMOM12 invested if the index's past 12-month return > past 12-month cash return, else cash
Signal series: the EUR index (what VWCE trades in) unless --signal-ccy says otherwise.
Returns: index return in the investor's currency (EUR, or EUR index x CZK/EUR for CZK), minus
TER/12 while invested (VWCE OCF 0.14 %); cash earns the money-market rate of the investor's
currency (Euribor 1M for EUR, CZ 1M for CZK) or 0 with --cash-zero.
Costs per switch (one side): CZK account 0.15 % FX + 0.02 % half spread; EUR account 0.02 %.
Buy and hold pays the same entry and exit cost once.
"""
import csv, json, math, os, sys, argparse

def msci(path):
    L = json.load(open(path))["indexes"]["INDEX_LEVELS"]
    return {str(x["calc_date"])[:6]: x["level_eod"] for x in L}

def ecb(path):
    return {r["TIME_PERIOD"].replace("-", ""): float(r["OBS_VALUE"]) for r in csv.DictReader(open(path)) if r["OBS_VALUE"]}

def eurostat(path):
    return {r["TIME_PERIOD"].replace("-", ""): float(r["OBS_VALUE"]) for r in csv.DictReader(open(path)) if r["OBS_VALUE"]}

def spliced_total_return(netr, strd):
    """NETR from 2000-12; before that the price index plus the average monthly NETR-STRD
    return gap of 2001-01..2005-12 (own approximation of reinvested net dividends)."""
    months = sorted(strd)
    gaps = []
    for i in range(1, len(months)):
        a, b = months[i - 1], months[i]
        if a in netr and b in netr and "200101" <= b <= "200512":
            gaps.append((netr[b] / netr[a]) - (strd[b] / strd[a]))
    g = sum(gaps) / len(gaps)
    first = min(netr)
    out, lvl = {}, None
    back = [m for m in months if m <= first][::-1]  # first, then earlier months
    out[first] = netr[first]
    for i in range(1, len(back)):
        later, earlier = back[i - 1], back[i]
        r = strd[later] / strd[earlier] - 1 + g
        out[earlier] = out[later] / (1 + r)
    for m in months:
        if m > first and m in netr:
            out[m] = netr[m]
    return out, g

def stats(rets, cash):
    n = len(rets)
    w, peak, mdd = 1.0, 1.0, 0.0
    for r in rets:
        w *= 1 + r; peak = max(peak, w); mdd = max(mdd, 1 - w / peak)
    cagr = w ** (12 / n) - 1
    m = sum(rets) / n
    sd = math.sqrt(sum((r - m) ** 2 for r in rets) / (n - 1)) * math.sqrt(12)
    ex = [r - c for r, c in zip(rets, cash)]
    em = sum(ex) / n
    esd = math.sqrt(sum((e - em) ** 2 for e in ex) / (n - 1))
    return cagr, sd, mdd, em / esd * math.sqrt(12), w

def backtest(sig_idx, sig_cash, ret_idx, cash_m, months, start, end, rule, cost, ter, cash_zero):
    rets, cash_r, pos_list, prev, switches = [], [], [], None, 0
    for i, m in enumerate(months):
        if m < start or m > end or i < 13:
            continue
        p = months[i - 1]
        if rule == "BH":
            pos = 1
        elif rule == "SMA10":
            pos = 1 if sig_idx[p] > sum(sig_idx[months[k]] for k in range(i - 10, i)) / 10 else 0
        else:
            past = sig_idx[p] / sig_idx[months[i - 13]] - 1
            c12 = 1.0
            for k in range(i - 12, i):
                c12 *= 1 + sig_cash[months[k]]
            pos = 1 if past > c12 - 1 else 0
        c = 0.0 if cash_zero else cash_m[m]
        r = (ret_idx[m] / ret_idx[p] - 1 - ter / 12) if pos else c
        if prev is None:
            r -= cost  # entry
        elif pos != prev:
            switches += 1; r -= cost
        prev = pos
        rets.append(r); cash_r.append(cash_m[m]); pos_list.append((m, pos))
    rets[-1] -= cost if prev == 1 else 0  # exit at the end if invested
    return rets, cash_r, pos_list, switches

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("d")
    ap.add_argument("--cash-zero", action="store_true")
    ap.add_argument("--signal-ccy", choices=["EUR", "INV"], default="EUR")
    ap.add_argument("--index", choices=["ACWI", "WORLD"], default="ACWI")
    ap.add_argument("--positions", action="store_true", help="print monthly positions (CZK, full period)")
    a = ap.parse_args()
    D = lambda f: os.path.join(a.d, f)
    pre = "acwi" if a.index == "ACWI" else "world"
    tr_eur, gap = spliced_total_return(msci(D(f"{pre}_NETR_EUR.json")), msci(D(f"{pre}_STRD_EUR.json")))
    czk, usd = ecb(D("ecb_czk.csv")), ecb(D("ecb_usd.csv"))
    eur_cash = {k: v / 100 / 12 for k, v in ecb(D("euribor1m.csv")).items()}
    cz_cash = {k: v / 100 / 12 for k, v in eurostat(D("es_cz.csv")).items()}
    months = sorted(m for m in tr_eur if m in czk and m in eur_cash and m in cz_cash)
    tr_czk = {m: tr_eur[m] * czk[m] for m in months}
    print(f"index {a.index}; months {months[0]}..{months[-1]} ({len(months)}); pre-2001 dividend gap added {gap*100:.3f} %/month; "
          f"cash {'0' if a.cash_zero else 'money-market'}; signal on {'EUR index' if a.signal_ccy=='EUR' else 'investor-currency index'}")
    periods = [("Full 2000-02..2026-11 (spliced before 2001)", "200001", "209912"),
               ("NETR only 2002-01..2026-11", "200201", "209912"),
               ("Post-2009 2009-07..2026-11", "200907", "209912"),
               ("Last 10 years 2016-12..2026-11", "201612", "209912"),
               ("2000-02..2009-06 (two bear markets)", "200001", "200906")]
    ter = 0.0014
    for inv, ret_idx, cash_m, cost in (("EUR investor, EUR account", tr_eur, eur_cash, 0.0002),
                                        ("CZK investor, CZK account", tr_czk, cz_cash, 0.0017)):
        sig = tr_eur if a.signal_ccy == "EUR" else ret_idx
        sig_cash = eur_cash if a.signal_ccy == "EUR" else cash_m
        print(f"\n=== {inv} (cost per switch {cost*100:.2f} %, TER {ter*100:.2f} % while invested) ===")
        for label, s, e in periods:
            print(f"\n{label}")
            print(f"{'rule':8} {'CAGR':>7} {'vol':>6} {'Sharpe':>6} {'maxDD':>6} {'sw/yr':>6} {'inv%':>5}  CAGR-BH  t(mean diff)")
            res, bh_rets = {}, None
            for rule in ("BH", "SMA10", "TSMOM12"):
                rets, cr, pl, sw = backtest(sig, sig_cash, ret_idx, cash_m, months, s, e, rule, cost, ter, a.cash_zero)
                st = stats(rets, cr)
                res[rule] = st
                if rule == "BH":
                    bh_rets = rets
                d = [x - y for x, y in zip(rets, bh_rets)]
                dm = sum(d) / len(d)
                dsd = math.sqrt(sum((x - dm) ** 2 for x in d) / (len(d) - 1)) if rule != "BH" else 1
                tstat = dm / (dsd / math.sqrt(len(d))) if rule != "BH" else 0.0
                inv_share = sum(p for _, p in pl) / len(pl)
                print(f"{rule:8} {st[0]*100:6.2f}% {st[1]*100:5.1f}% {st[3]:6.2f} {st[2]*100:5.1f}% {sw/(len(pl)/12):6.2f} {inv_share*100:4.0f}%  {(st[0]-res['BH'][0])*100:+6.2f}  {tstat:+5.2f}")
                if a.positions and rule != "BH" and s == "200001" and e == "209912" and inv.startswith("CZK"):
                    print("  positions:", "".join(str(p) for _, p in pl))

if __name__ == "__main__":
    main()
