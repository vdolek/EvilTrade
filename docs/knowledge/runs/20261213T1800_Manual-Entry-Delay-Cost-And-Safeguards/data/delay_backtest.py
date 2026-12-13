#!/usr/bin/env python3
"""Own calculation (run 20261213T1800): cost of executing a month-end trend signal k trading days
late, and a daily-checked 200-day rule (Q-062, Q-071). Standard library only.

Raw data is NOT stored in the repository (MSCI licence). Run fetch_data.sh first, then:
    python3 -I delay_backtest.py <data dir> [--index acwi|world] [--ccy EUR|CZK]

Inputs (from fetch_data.sh):
  acwi_d_EUR.json       MSCI ACWI (892400) net total return, EUR, daily, from 2000-12-29
  acwi_d_STRD_EUR.json  MSCI ACWI price index, EUR, daily, from 1998-12-31 (splice before 2001)
  world_d_EUR.json      MSCI World (990100) net total return, EUR, daily, from 2000-12-29
  ecb_czk_d.csv         ECB reference rate CZK per EUR, daily
  euribor1m.csv         Euribor 1M monthly average (cash leg for EUR)
  es_cz.csv             Eurostat CZ 1M money-market rate, monthly (cash leg for CZK)

Method
  * Trading days = MSCI calculation days (weekdays; holidays appear as near-flat days).
  * Before 2000-12-29 the ACWI total return is the price index plus the average daily NETR-STRD
    gap of 2001-2005 (own approximation, same idea as run 20261212T1500).
  * Signal at each month end from month-end levels of the EUR net index:
      SMA10   invested if level > mean of the last 10 month-end levels
      TSMOM12 invested if 12-month index return > 12-month cash (Euribor) return
  * Execution lag k: the position chosen at month end m becomes effective at the close of the
    k-th trading day after month end (k=0: at the month-end close, as in run 20261212T1500).
    Until then the old position is held. k=21 approximates "missed, executed next month end".
  * Daily return = pos * index return (investor currency, minus TER/252) + (1-pos) * cash/252.
  * Cost per switch (one side): 0.02 % (EUR balance, app order, half spread; run 20261211T1500);
    with --ccy CZK 0.17 % (0.15 % FX + 0.02 %), the conservative CZK-balance case.
  * Daily-checked rule (Q-071): 200-day SMA of the daily level, with band b (enter above
    SMA*(1+b), exit below SMA*(1-b)); signal at close t, executed at close t+1.
"""
import csv, json, math, sys, argparse, random, statistics as st

ap = argparse.ArgumentParser()
ap.add_argument("d")
ap.add_argument("--index", default="acwi")
ap.add_argument("--ccy", default="EUR")
a = ap.parse_args()
TER = 0.0014
COST = 0.0002 if a.ccy == "EUR" else 0.0017

def msci(p):
    return {str(x["calc_date"]): x["level_eod"] for x in json.load(open(p))["indexes"]["INDEX_LEVELS"]}

net = msci(f"{a.d}/{a.index}_d_EUR.json")
if a.index == "acwi":
    strd = msci(f"{a.d}/acwi_d_STRD_EUR.json")
    ds = sorted(strd)
    gaps = [(net[b] / net[x]) - (strd[b] / strd[x]) for x, b in zip(ds, ds[1:])
            if x in net and b in net and "20010101" <= b <= "20051231"]
    g = sum(gaps) / len(gaps)
    first = min(net)
    lvl = {first: net[first]}
    back = [x for x in ds if x <= first][::-1]
    for later, earlier in zip(back, back[1:]):
        lvl[earlier] = lvl[later] / (1 + strd[later] / strd[earlier] - 1 + g)
    for x in ds:
        if x > first and x in net:
            lvl[x] = net[x]
else:
    g = 0.0
    lvl = dict(net)
days = sorted(lvl)

def ecb_d(p):
    return {r["TIME_PERIOD"].replace("-", ""): float(r["OBS_VALUE"]) for r in csv.DictReader(open(p)) if r["OBS_VALUE"]}
def monthly(p):
    return {r["TIME_PERIOD"].replace("-", "")[:6]: float(r["OBS_VALUE"]) / 100 for r in csv.DictReader(open(p)) if r["OBS_VALUE"]}

fx = ecb_d(f"{a.d}/ecb_czk_d.csv")
eur_cash = monthly(f"{a.d}/euribor1m.csv")
cz_cash = monthly(f"{a.d}/es_cz.csv")
cash_m = eur_cash if a.ccy == "EUR" else cz_cash

# investor-currency level
last_fx, inv = None, {}
for d in days:
    last_fx = fx.get(d, last_fx)
    if a.ccy == "CZK" and last_fx is None:
        continue
    inv[d] = lvl[d] * (last_fx if a.ccy == "CZK" else 1.0)
days = [d for d in days if d in inv]

def cash_daily(d, table):
    return table.get(d[:6], table.get(max(k for k in table if k <= d[:6]), 0.0)) / 252

# month ends
me_idx = [i for i in range(len(days) - 1) if days[i][:6] != days[i + 1][:6]]
me_dates = [days[i] for i in me_idx]

def month_signals(rule):
    sig = {}
    lv = [lvl[d] for d in me_dates]
    for j, i in enumerate(me_idx):
        if rule == "SMA10" and j >= 9:
            sig[i] = 1 if lv[j] > sum(lv[j - 9:j + 1]) / 10 else 0
        if rule == "TSMOM12" and j >= 12:
            c = 1.0
            for mm in me_dates[j - 11:j + 1]:
                c *= 1 + eur_cash.get(mm[:6], 0) / 12
            sig[i] = 1 if lv[j] / lv[j - 12] - 1 > c - 1 else 0
    return sig

def run(target_by_day, start, end):
    """target_by_day: dict day-index -> position effective from the close of that day."""
    pos, w, peak, mdd, sw, rets, yr = 1, 1.0, 1.0, 0.0, 0, [], {}
    for i in range(1, len(days)):
        d = days[i]
        if d < start or d > end:
            if i in target_by_day and d < start:
                pos = target_by_day[i]
            continue
        r_idx = inv[d] / inv[days[i - 1]] - 1 - TER / 252
        r = pos * r_idx + (1 - pos) * cash_daily(d, cash_m)
        if i in target_by_day and target_by_day[i] != pos:
            r -= COST
            sw += 1
            pos = target_by_day[i]
        w *= 1 + r
        peak = max(peak, w); mdd = max(mdd, 1 - w / peak)
        rets.append(r)
        yr.setdefault(d[:4], 1.0)
        yr[d[:4]] *= 1 + r
    n = len(rets)
    cagr = w ** (252 / n) - 1
    vol = st.pstdev(rets) * math.sqrt(252)
    return dict(cagr=cagr, vol=vol, mdd=mdd, sw=sw * 252 / n, yr=yr, w=w)

def lagged_targets(sig, k):
    t = {}
    for i, s in sig.items():
        j = i + k
        if j < len(days):
            t[j] = s
    return t

def daily_sma_targets(band, n=200):
    t, pos = {}, None
    lv = [lvl[d] for d in days]
    s = sum(lv[:n])
    for i in range(n - 1, len(days) - 1):
        if i >= n:
            s += lv[i] - lv[i - n]
        sma = s / n
        if pos is None:
            pos = 1 if lv[i] > sma else 0
        elif pos == 1 and lv[i] < sma * (1 - band):
            pos = 0
        elif pos == 0 and lv[i] > sma * (1 + band):
            pos = 1
        t[i + 1] = pos
    return t

periods = [("Full", "20000101", "20261130"), ("2002-2026", "20020101", "20261130"),
           ("Post-2009", "20090701", "20261130"), ("Last 10y", "20161201", "20261130"),
           ("2000-2009H1", "20000101", "20090630")]
if a.index == "world":
    periods = periods[1:]
LAGS = [0, 1, 2, 3, 5, 10, 21]
print(f"index {a.index.upper()} net, investor ccy {a.ccy}, cost/switch {COST*100:.2f} %, TER {TER*100:.2f} %, "
      f"pre-2001 daily dividend gap {g*100:.4f} %, days {days[0]}..{days[-1]} ({len(days)})")
for rule in ["SMA10", "TSMOM12"]:
    sig = month_signals(rule)
    for name, s, e in periods:
        print(f"\n{rule}  {name} {s}..{e}")
        print("lag   CAGR    vol   maxDD  sw/yr  dCAGR(vs lag0)  mean dYear  sd dYear  worst dYear  best dYear  t      worst/best year")
        base = run(lagged_targets(sig, 0), s, e)
        bh = run({}, s, e)
        for k in LAGS:
            r = run(lagged_targets(sig, k), s, e)
            ys = sorted(set(base["yr"]) & set(r["yr"]))
            dy = [(r["yr"][y] - base["yr"][y]) * 100 for y in ys]
            m = sum(dy) / len(dy)
            sd = st.stdev(dy) if len(dy) > 1 else 0
            t = m / (sd / math.sqrt(len(dy))) if sd else 0
            print(f"{k:>3} {r['cagr']*100:6.2f}% {r['vol']*100:5.1f}% {r['mdd']*100:5.1f}%  {r['sw']:5.2f}   {100*(r['cagr']-base['cagr']):+6.2f}         "
                  f"{m:+6.2f}    {sd:6.2f}     {min(dy):+6.2f}      {max(dy):+6.2f}  {t:+5.2f}   {ys[dy.index(min(dy))]}/{ys[dy.index(max(dy))]}")
        print(f" BH {bh['cagr']*100:6.2f}% {bh['vol']*100:5.1f}% {bh['mdd']*100:5.1f}%")
    # per-switch delay effect, full sample: (pos_old - pos_new) * (R_k - C_k)
    print(f"\n{rule} per-switch effect of delay k (lag-k minus lag-0 return over the delay days, %), full sample")
    print("k   n   mean    median   sd     share>0  exits:mean  entries:mean")
    items = sorted(sig.items())
    prev = None
    sw_ev = []
    for i, s in items:
        if prev is not None and s != prev:
            sw_ev.append((i, prev, s))
        prev = s
    for k in [1, 2, 3, 5, 10, 21]:
        eff, ex, en = [], [], []
        for i, old, new in sw_ev:
            if i + k >= len(days) or days[i] < "20000101":
                continue
            R = inv[days[i + k]] / inv[days[i]] - 1
            C = sum(cash_daily(days[j], cash_m) for j in range(i + 1, i + k + 1))
            v = (old - new) * (R - C) * 100
            eff.append(v); (ex if new == 0 else en).append(v)
        print(f"{k:>2} {len(eff):>3} {st.mean(eff):+6.2f}  {st.median(eff):+6.2f}  {st.stdev(eff):5.2f}   {sum(1 for x in eff if x>0)/len(eff):4.0%}"
              f"    {st.mean(ex):+6.2f}      {st.mean(en):+6.2f}")

print("\nDaily-checked 200-day SMA (Q-071), executed next close, vs month-end SMA10 lag 0")
print("variant              period       CAGR    vol   maxDD  sw/yr")
sig = month_signals("SMA10")
for name, s, e in periods:
    for lab, t in [("SMA10 month-end", lagged_targets(sig, 0)), ("SMA200d band 0%", daily_sma_targets(0.0)),
                   ("SMA200d band 1%", daily_sma_targets(0.01)), ("SMA200d band 2%", daily_sma_targets(0.02))]:
        r = run(t, s, e)
        print(f"{lab:20s} {name:12s} {r['cagr']*100:6.2f}% {r['vol']*100:5.1f}% {r['mdd']*100:5.1f}%  {r['sw']:5.2f}")
