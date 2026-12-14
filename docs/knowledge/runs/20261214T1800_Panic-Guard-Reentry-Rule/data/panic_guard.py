#!/usr/bin/env python3
"""Own calculation (run 20261214T1800): what does a panic sale cost, and how much of that cost does a
pre-committed re-entry rule ("panic guard") remove? Long samples, before tax.

Standard library only. Raw third-party data is not stored in the repository. Get it with
../../20261214T0900_Partial-Overlay-Robustness-Long-Samples/data/fetch_data.sh <dir>, then
    python3 -I panic_guard.py <dir> > panic_guard.txt

Samples (monthly total returns in USD, cash = 1-month US T-bill from the French factors file):
  US    Kenneth French F-F_Research_Data_Factors, Mkt = Mkt-RF + RF, 1926-07..
  DEV   French Developed_3_Factors (developed markets incl. US), 1990-07..
  <country> French F-F_International_Countries, value-weight USD "Mkt" returns, 1975-01..,
        US T-bill as cash (a USD investor holding one foreign market with home cash).
Costs (same as runs 20261213T0300 and 20261214T0900): equity TER 0.14 %/yr, 0.17 % per equity trade
side, cash leg = T-bill minus 0.30 %/yr.

Episode design (independent events, not overlapping windows):
  Within each sample, an episode starts when the equity total-return index first closes a month at
  a drawdown >= T from its running all-time high; the next episode can start only after the index
  has made a new all-time high. The investor holds 100 % equity until that month-end, sells at that
  month-end close (the panic), and follows a re-entry rule. Outcome = annualised return over the
  H = 120 months after the sale (or to sample end if at least 60 months remain) minus buy and hold
  over the same months ("cost", points a year; negative = the panic sale hurt).
Re-entry rules (decided at a month-end on data up to that month-end, invested from next month):
  fixN    re-enter after N months out (N = 3, 6, 12, 24, 36)
  sma     re-enter at the first month-end at least 1 month after the sale when the index is at or
          above its 10-month simple moving average
  sma|12  SMA rule, but at the latest after 12 months (cap)
  peak    re-enter when the index regains its pre-panic all-time high ("wait for the old price")
  never   stay in cash for the whole horizon
"""
import sys, os, csv, statistics as st

TER, EQ_COST, MMF = 0.0014, 0.0017, 0.0030
H, HMIN = 120, 60
THRESH = (0.25, 0.35, 0.45)
RULES = ("fix3", "fix6", "fix12", "fix24", "fix36", "sma", "sma|12", "peak", "never")


def french_factors(path):
    out, hdr = {}, False
    for r in csv.reader(open(path)):
        r = [x.strip() for x in r]
        if len(r) >= 2 and r[1] == "Mkt-RF":
            hdr = True; continue
        if hdr and r and len(r[0]) == 6 and r[0].isdigit():
            out[r[0]] = ((float(r[1]) + float(r[-1])) / 100, float(r[-1]) / 100)
        elif hdr and out and r and r[0] and not r[0].isdigit():
            break
    return out


def french_country(path):
    out, started = {}, False
    for line in open(path, encoding="latin-1"):
        p = line.split()
        if p and len(p[0]) == 6 and p[0].isdigit():
            started = True
            v = float(p[1])
            if v > -99:
                out[p[0]] = v / 100
        elif started and not p:
            break
    return out


def run_rule(eq, rf, k, rule, peak_before):
    """Wealth path of the panicking investor over months k+1..k+h (sale at end of month k).
    Returns list of monthly returns of the strategy."""
    n = len(eq)
    # equity index level up to k for SMA and peak checks
    out, inv, months_out = [], False, 0
    lvl = [1.0]
    for r in eq:
        lvl.append(lvl[-1] * (1 + r))  # lvl[i+1] = level after month i
    first = True
    for t in range(k + 1, min(n, k + 1 + H)):
        # decision at end of month t-1 for month t
        if not inv:
            months_out += 1 if t > k + 1 else 0
            lv = lvl[t]  # level at end of month t-1
            sma = sum(lvl[t - 9:t + 1]) / 10 if t >= 9 else None
            go = False
            if rule.startswith("fix"):
                go = (t - 1 - k) >= int(rule[3:])
            elif rule == "sma":
                go = (t - 1 - k) >= 1 and sma is not None and lv >= sma
            elif rule == "sma|12":
                go = ((t - 1 - k) >= 1 and sma is not None and lv >= sma) or (t - 1 - k) >= 12
            elif rule == "peak":
                go = lv >= peak_before
            if go:
                inv = True
                out.append((1 + eq[t] - TER / 12) * (1 - EQ_COST) - 1)
                continue
            out.append(rf[t] - MMF / 12)
        else:
            out.append(eq[t] - TER / 12)
    return out


def months_out_sma(eq, k):
    lvl = [1.0]
    for r in eq:
        lvl.append(lvl[-1] * (1 + r))
    for t in range(k + 2, len(eq)):
        if t >= 9 and lvl[t] >= sum(lvl[t - 9:t + 1]) / 10:
            return t - 1 - k
    return len(eq) - k


def ann(rets):
    w = 1.0
    for r in rets:
        w *= 1 + r
    return w ** (12 / len(rets)) - 1, w


def episodes(months, eq, rf, name, T):
    lvl, peak, armed, res = 1.0, 1.0, True, []
    for k in range(len(eq)):
        lvl *= 1 + eq[k]
        if lvl >= peak:
            peak, armed = lvl, True
        dd = 1 - lvl / peak
        if armed and dd >= T:
            armed = False
            h = min(H, len(eq) - k - 1)
            if h < HMIN:
                continue
            bh = [eq[t] - TER / 12 for t in range(k + 1, k + 1 + h)]
            a_bh, _ = ann(bh)
            row = {"sample": name, "month": months[k], "h": h, "bh": a_bh}
            for rule in RULES:
                s = run_rule(eq, rf, k, rule, peak)
                # sale cost at the panic itself
                s[0] = (1 + s[0]) * (1 - EQ_COST) - 1
                a, _ = ann(s)
                row[rule] = a - a_bh
            row["sma_out"] = months_out_sma(eq, k)
            res.append(row)
    return res


def main(d):
    ff = french_factors(os.path.join(d, "F-F_Research_Data_Factors.csv"))
    dev = french_factors(os.path.join(d, "Developed_3_Factors.csv"))
    samples = {"US": ff, "DEV": {m: (dev[m][0], ff[m][1]) for m in dev if m in ff}}
    for f in sorted(os.listdir(d)):
        if f.endswith(".Dat"):
            c = french_country(os.path.join(d, f))
            samples[f[:-4]] = {m: (c[m], ff[m][1]) for m in c if m in ff}
    print("Panic sale at first month-end drawdown >= T from all-time high; cost = strategy minus buy and hold,")
    print("annualised over the next 120 months (min 60); points a year; before tax. Costs: TER 0.14 %, 0.17 %/side, cash = T-bill - 0.30 %.")
    print("Samples:", ", ".join(f"{k} {min(v)}-{max(v)}" for k, v in samples.items()))
    for T in THRESH:
        allrows = []
        for name, s in samples.items():
            months = sorted(s)
            eq = [s[m][0] for m in months]; rf = [s[m][1] for m in months]
            allrows += episodes(months, eq, rf, name, T)
        print(f"\n=== Threshold {int(T*100)} % : {len(allrows)} episodes in {len(set(r['sample'] for r in allrows))} samples ===")
        print(f"{'rule':8} {'median':>7} {'mean':>7} {'p10':>7} {'p90':>7} {'share<-1pt':>10} {'share>0':>8}  share of 'peak' cost removed (median-based)")
        medpeak = st.median(r["peak"] for r in allrows)
        mednev = st.median(r["never"] for r in allrows)
        for rule in RULES:
            v = sorted(r[rule] for r in allrows)
            n = len(v)
            med = st.median(v)
            rem_peak = 1 - med / medpeak if medpeak < 0 else float('nan')
            rem_nev = 1 - med / mednev if mednev < 0 else float('nan')
            print(f"{rule:8} {med*100:+7.2f} {st.mean(v)*100:+7.2f} {v[int(.1*n)]*100:+7.2f} {v[int(.9*n)-1 if n>1 else 0]*100:+7.2f} "
                  f"{sum(x < -0.01 for x in v)/n:10.0%} {sum(x > 0 for x in v)/n:8.0%}  vs peak {rem_peak:5.0%}  vs never {rem_nev:5.0%}")
        if T == 0.35:
            print("\nEpisode detail (T = 35 %), points a year vs buy and hold:")
            print(f"{'sample':9} {'sale':7} {'h':>4} {'BH':>7} " + " ".join(f"{r:>7}" for r in RULES))
            for r in sorted(allrows, key=lambda x: (x["month"], x["sample"])):
                print(f"{r['sample']:9} {r['month']:7} {r['h']:4d} {r['bh']*100:+7.2f} " + " ".join(f"{r[x]*100:+7.2f}" for x in RULES))
        # robustness: country episodes cluster in the same crises; median of per-sale-year medians
        years = sorted(set(r["month"][:4] for r in allrows))
        print(f"  clustered by sale year ({len(years)} distinct years): " + "; ".join(
            f"{x} {st.median(st.median(r[x] for r in allrows if r['month'][:4] == y) for y in years)*100:+.2f}" for x in RULES))
        mo = sorted(r["sma_out"] for r in allrows)
        print(f"  sma rule: months out median {st.median(mo)}, p90 {mo[int(.9*len(mo))-1]}, max {mo[-1]}")
        # US-only and DEV-only summary
        for nm in ("US", "DEV"):
            rr = [r for r in allrows if r["sample"] == nm]
            if rr:
                print(f"  {nm}: " + "; ".join(f"{x} {st.median(r[x] for r in rr)*100:+.2f}" for x in RULES) + f"  (n={len(rr)})")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "raw")
