#!/usr/bin/env python3
"""Own calculation (run 20261213T1200): what does one panic sale cost a buy-and-hold investor
in the global index in CZK, compared with what a 10-month SMA overlay costs?

Standard library only. Raw MSCI data is not stored in the repository (MSCI terms). Fetch the
inputs with ../../20261212T1500_Trend-Overlay-Global-Index-EUR-CZK/data/fetch_data.sh <dir>,
then:  python3 -I panic_vs_overlay.py <dir>

Data: MSCI ACWI net total return in EUR (code 892400, spliced before 2000-12 with the price
index plus the average 2001-2005 net-dividend gap, same method as run 20261212T1500), converted
to CZK with the ECB month-end CZK/EUR rate; cash earns the Eurostat CZ 1-month money-market
rate. Costs: 0.17 % per switch side (0.15 % FX + 0.02 % half spread, CZK account), TER 0.14 %
a year while invested. No income tax (see README: tax makes every selling variant worse
relative to buy and hold, which keeps the 3-year exemption).

Variants (month-end decisions, position held during the next month):
  BH              always invested
  SMA10           invested if EUR index level > mean of its last 10 month-end levels
  PANIC<th>_<re>  invested until the CZK index is <th> % below its running peak (peak reset at
                  each re-entry), then cash; re-entry rule <re>:
                    6m    after 6 months in cash
                    12m   after 12 months in cash
                    sma   when the SMA10 signal turns positive again
                    peak  when the CZK index regains the level at which the investor sold
                          plus nothing more (i.e. waits for "safety", sells low, buys back higher)
                    never stays in cash to the end of the window
Reported: CAGR, maximum drawdown and difference to BH (points a year) over the full sample
(2000-02..2026-11) and after mid-2009, plus rolling 10-year windows (median and share of
windows in which the variant trails BH). Each panic variant panics at most once per window
in the rolling test ("one panic per decade"), and as often as its rule says in the full-sample
test.
"""
import csv, json, math, sys

def msci(path):
    L = json.load(open(path))["indexes"]["INDEX_LEVELS"]
    return {str(x["calc_date"])[:6]: x["level_eod"] for x in L}

def series(path, key="OBS_VALUE"):
    return {r["TIME_PERIOD"].replace("-", ""): float(r[key]) for r in csv.DictReader(open(path)) if r[key]}

def splice(netr, strd):
    months = sorted(strd)
    gaps = [(netr[b] / netr[a]) - (strd[b] / strd[a]) for a, b in zip(months, months[1:])
            if a in netr and b in netr and "200101" <= b <= "200512"]
    g = sum(gaps) / len(gaps)
    first = min(netr)
    out = {first: netr[first]}
    back = [m for m in months if m <= first][::-1]
    for later, earlier in zip(back, back[1:]):
        out[earlier] = out[later] / (1 + strd[later] / strd[earlier] - 1 + g)
    for m in months:
        if m > first and m in netr:
            out[m] = netr[m]
    return out

d = sys.argv[1]
eur = splice(msci(f"{d}/acwi_NETR_EUR.json"), msci(f"{d}/acwi_STRD_EUR.json"))
czk_rate = series(f"{d}/ecb_czk.csv")
cz1m = series(f"{d}/es_cz.csv")
months = [m for m in sorted(eur) if m in czk_rate and m in cz1m and m >= "199801"]
lvl_czk = {m: eur[m] * czk_rate[m] for m in months}
COST, TER = 0.0017, 0.0014

def sma_signal(i):
    if i < 9:
        return True
    w = [eur[months[j]] for j in range(i - 9, i + 1)]
    return eur[months[i]] > sum(w) / 10

def run(start, end, variant, max_panics=99):
    """Return monthly net returns for months in (start, end]."""
    idx = [i for i, m in enumerate(months) if start <= m <= end]
    rets, pos, peak, out_since, sold_at, panics = [], 1, lvl_czk[months[idx[0]]], None, None, 0
    for k in range(1, len(idx)):
        i_prev, i = idx[k - 1], idx[k]
        mp, m = months[i_prev], months[i]
        # decision at end of month mp
        new = pos
        if variant == "SMA10":
            new = 1 if sma_signal(i_prev) else 0
        elif variant.startswith("PANIC"):
            th, re = variant[5:].split("_")
            th = int(th) / 100
            L = lvl_czk[mp]
            if pos == 1:
                peak = max(peak, L)
                if panics < max_panics and L <= peak * (1 - th):
                    new, out_since, sold_at, panics = 0, k - 1, L, panics + 1
            else:
                months_out = (k - 1) - out_since
                if (re == "6m" and months_out >= 6) or (re == "12m" and months_out >= 12) \
                   or (re == "sma" and sma_signal(i_prev)) or (re == "peak" and L >= sold_at / (1 - th)):
                    new, peak = 1, L
        r_idx = lvl_czk[m] / lvl_czk[mp] - 1
        r_cash = cz1m[mp] / 100 / 12
        r = (r_idx - TER / 12) if new == 1 else r_cash
        if new != pos:
            r -= COST
        rets.append(r)
        pos = new
    return rets

def stats(rets):
    w, pk, mdd = 1.0, 1.0, 0.0
    for r in rets:
        w *= 1 + r; pk = max(pk, w); mdd = max(mdd, 1 - w / pk)
    return w ** (12 / len(rets)) - 1, mdd

VARIANTS = ["BH", "SMA10"] + [f"PANIC{t}_{r}" for t in (25, 35, 45) for r in ("6m", "12m", "sma", "peak", "never")]
print("MSCI ACWI net in CZK, 0.17 % per switch side, TER 0.14 %, cash = CZ 1M rate, no tax")
print(f"data months: {months[0]}..{months[-1]}")
for (s, e, label) in (("200001", "202611", "Full sample 2000-01..2026-11"), ("200906", "202611", "After mid-2009 (2009-06..2026-11)")):
    print(f"\n{label}")
    base = stats(run(s, e, "BH"))[0]
    print(f"{'variant':<16}{'CAGR':>8}{'maxDD':>8}{'vs BH':>8}")
    for v in VARIANTS:
        c, dd = stats(run(s, e, v))
        print(f"{v:<16}{c*100:>7.2f}%{dd*100:>7.1f}%{(c-base)*100:>+8.2f}")

print("\nRolling 10-year windows (monthly starts), at most one panic per window")
print(f"{'variant':<16}{'windows':>8}{'median vs BH':>14}{'p10':>8}{'p90':>8}{'share trailing BH':>19}{'panicked in':>13}{'median if panicked':>20}{'trailing if panicked':>22}")
starts = [m for m in months if "200001" <= m]
for v in VARIANTS[1:]:
    diffs, panicked, cond = [], 0, []
    for si, s in enumerate(starts):
        ei = months.index(s) + 120
        if ei >= len(months):
            break
        e = months[ei]
        rb = stats(run(s, e, "BH"))[0]
        rr = run(s, e, v, max_panics=1)
        if v.startswith("PANIC"):
            bh = run(s, e, "BH")
            hit = any(abs(a - b) > 1e-12 for a, b in zip(rr, bh))
            panicked += hit
            if hit:
                cond.append((stats(rr)[0] - rb) * 100)
        diffs.append((stats(rr)[0] - rb) * 100)
    ds = sorted(diffs); n = len(ds)
    tr = sum(1 for x in diffs if x < -1e-9) / n
    pn = f"{panicked}/{n}" if v.startswith("PANIC") else "-"
    if cond:
        cs = sorted(cond); cm = f"{cs[len(cs)//2]:+.2f}"; ct = f"{sum(1 for x in cond if x < -1e-9)/len(cond)*100:.0f}%"
    else:
        cm = ct = "-"
    print(f"{v:<16}{n:>8}{ds[n//2]:>+14.2f}{ds[int(n*0.1)]:>+8.2f}{ds[int(n*0.9)]:>+8.2f}{tr*100:>18.0f}%{pn:>13}{cm:>20}{ct:>22}")
