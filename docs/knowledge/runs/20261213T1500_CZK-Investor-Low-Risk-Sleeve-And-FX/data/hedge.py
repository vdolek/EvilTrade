"""CZK investor: unhedged vs approximate CZK-hedged vs EUR-hedged MSCI ACWI net, month end.
Inputs (directory given as argv[1]): MSCI ACWI NETR in CZK, EUR, USD, LOC (JSON from the MSCI
index service), Eurostat CZ 1-month money-market rate, ECB 1-month Euribor, FRED TB3MS.
Hedged return approximation (one-month rolling forward, covered interest parity, rate known at
start of month):  r_hedged_X = r_LOC + (i_X - i_foreign)/12, i_foreign = w_usd*i_USD + (1-w_usd)*i_EUR.
EUR-hedged held in CZK: (1 + r_LOC + (i_EUR - i_foreign)/12) * (EURCZK_t/EURCZK_t-1) - 1.
EURCZK and USDCZK month end implied by the ratio of the MSCI CZK and EUR / USD index levels.
Own calculation, no costs except a TER drag given on the command line."""
import json, csv, sys, math, statistics as st
D = sys.argv[1]; W_USD = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6
TER_U = 0.0014; TER_H = 0.0040   # VWCE OCF (run 20261210T1500) vs BSWC CZK-hedged TER 40 bps (HANetf page)
def msci(c):
    d = json.load(open(f"{D}/acwi_NETR_{c}.json"))["indexes"]["INDEX_LEVELS"]
    return {str(x["calc_date"])[:6]: x["level_eod"] for x in d}
L = {c: msci(c) for c in ["CZK", "EUR", "USD", "LOC"]}
def rates_es():
    r = {}
    for row in csv.DictReader(open(f"{D}/es_cz.csv")):
        if row["OBS_VALUE"]: r[row["TIME_PERIOD"].replace("-", "")] = float(row["OBS_VALUE"]) / 100
    return r
def rates_ecb():
    return {row["TIME_PERIOD"].replace("-", ""): float(row["OBS_VALUE"]) / 100
            for row in csv.DictReader(open(f"{D}/euribor1m.csv")) if row["OBS_VALUE"]}
def rates_fred():
    return {row["observation_date"][:7].replace("-", ""): float(row["TB3MS"]) / 100
            for row in csv.DictReader(open(f"{D}/tb3ms.csv")) if row["TB3MS"] not in ("", ".")}
iCZ, iEU, iUS = rates_es(), rates_ecb(), rates_fred()
months = sorted(set(L["CZK"]) & set(L["EUR"]) & set(L["USD"]) & set(L["LOC"]))
rows = []
for a, b in zip(months, months[1:]):
    if a not in iCZ or a not in iEU or a not in iUS: continue
    rl = L["LOC"][b] / L["LOC"][a] - 1
    ifor = W_USD * iUS[a] + (1 - W_USD) * iEU[a]
    eurczk = lambda m: L["CZK"][m] / L["EUR"][m]
    usdczk = lambda m: L["CZK"][m] / L["USD"][m]
    fx_e = eurczk(b) / eurczk(a) - 1; fx_u = usdczk(b) / usdczk(a) - 1
    rows.append(dict(m=b, unh=L["CZK"][b] / L["CZK"][a] - 1 - TER_U / 12,
                     hczk=rl + (iCZ[a] - ifor) / 12 - TER_H / 12,
                     heur=(1 + rl + (iEU[a] - ifor) / 12 - TER_H / 12) * (1 + fx_e) - 1,
                     loc=rl, fx_e=fx_e, fx_u=fx_u, cash=iCZ[a] / 12))
def stats(key, rs):
    v = [r[key] for r in rs]; n = len(v)
    wealth = 1; peak = 1; mdd = 0; path = []
    for x in v:
        wealth *= 1 + x; peak = max(peak, wealth); mdd = max(mdd, 1 - wealth / peak); path.append(wealth)
    cagr = wealth ** (12 / n) - 1; vol = st.pstdev(v) * math.sqrt(12)
    w12 = min(path[i + 11] / (path[i - 1] if i else 1) - 1 for i in range(n - 11))
    return cagr, vol, mdd, w12
def report(rs, title):
    print(f"\n{title}: {rs[0]['m']} to {rs[-1]['m']} ({len(rs)} months), w_usd={W_USD}")
    print(f"{'variant':34s} {'CAGR':>7s} {'vol':>7s} {'maxDD':>7s} {'worst12m':>9s}")
    for k, name in [("unh", "Unhedged (CZK, OCF 0.14%)"), ("hczk", "CZK-hedged approx (TER 0.40%)"),
                    ("heur", "EUR-hedged held in CZK (TER 0.40%)"), ("loc", "Local-currency index (no cost)")]:
        c, v, d, w = stats(k, rs); print(f"{name:34s} {c*100:7.2f} {v*100:7.2f} {d*100:7.2f} {w*100:9.2f}")
    loc = [r["loc"] for r in rs]
    for k, n in [("fx_u", "USD/CZK"), ("fx_e", "EUR/CZK")]:
        f = [r[k] for r in rs]
        print(f"corr(local equity, {n} change) = {st.correlation(loc, f):+.2f}; {n} vol {st.pstdev(f)*math.sqrt(12)*100:.2f} %")
    worst = sorted(rs, key=lambda r: r["loc"])[:12]
    print("12 worst local-equity months: mean USD/CZK change {:+.2f} %, mean EUR/CZK change {:+.2f} %".format(
        st.mean(r["fx_u"] for r in worst) * 100, st.mean(r["fx_e"] for r in worst) * 100))
def episode(rs, a, b, label):
    sub = [r for r in rs if a <= r["m"] <= b]
    out = []
    for k in ["unh", "hczk", "heur"]:
        w = 1; peak = 1; mdd = 0
        for r in sub: w *= 1 + r[k]; peak = max(peak, w); mdd = max(mdd, 1 - w / peak)
        out.append(mdd * 100)
    print(f"  {label:22s} unhedged {out[0]:5.1f}  CZK-hedged {out[1]:5.1f}  EUR-hedged {out[2]:5.1f}")
report(rows, "Full sample")
report([r for r in rows if r["m"] >= "200907"], "After mid-2009")
report([r for r in rows if r["m"] >= "201612"], "Last 10 years")
print("\nMaximum drawdown by episode (month end, %):")
for a, b, l in [("200101", "200303", "Dot-com 2001-03"), ("200711", "200902", "GFC 2007-09"), ("201105", "201109", "2011"),
                ("201506", "201602", "2015-16"), ("201810", "201812", "2018 Q4"), ("202001", "202003", "Covid 2020"),
                ("202201", "202209", "2022"), ("202501", "202504", "2025 tariffs")]:
    episode(rows, a, b, l)
