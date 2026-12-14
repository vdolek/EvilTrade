#!/usr/bin/env python3
"""Own calculation (run 20261214T0900): is the drawdown-matched advantage of a 50/50 partial
10-month SMA overlay over a static equity/cash mix robust on long and independent samples?

Standard library only. Raw data is not stored in the repository (third-party data). Get it with
fetch_data.sh <dir>, then:  python3 -I long_sample_overlay.py <dir> > results.txt

Samples (monthly total returns, investor's currency = USD; cash = 1-month US T-bill):
  US       Kenneth French Data Library, F-F_Research_Data_Factors: Mkt = Mkt-RF + RF, 1926-07..
  DEV      French Developed_3_Factors (developed markets incl. US, USD): Mkt-RF + RF, 1990-07..
  countries French F-F_International_Countries, value-weight USD returns "Mkt", 1975-01..,
           with the US T-bill (French RF) as cash: a USD investor holding one foreign market with
           home-currency cash, the same structure as a CZK investor holding world equity with CZK
           cash. Independent equity paths (Japan 1990-2003 etc.).
  SHILLER  Shiller ie_data.xls, S&P composite, total return from monthly AVERAGE prices plus
           dividends, 1871..2023, cash proxy = long-term rate GS10/12 (crude; overstates cash).
           Cross-check only (monthly averages smooth the series and flatter timing rules).

Model (same parameters as run 20261213T0300, before tax):
  equity TER 0.14 %/yr; cash leg = T-bill minus 0.30 %/yr (money-market fund cost);
  costs 0.17 % per equity trade side, 0.02 % per cash trade side;
  signals use month t-1 values of the equity total-return index (no look-ahead).
Strategies:
  BH         100 % equity
  Sxx        static equity share xx %, rebalanced to target every January (grid 0..100 step 1)
  P50        half buy and hold, half switched equity <-> cash by SMA10, halves not rebalanced
             (as run 20261213T0300); P50r = halves rebalanced to 50/50 every January
  P50-TS     as P50 with 12-month time-series momentum (12-m return vs 12-m cash)
  SMA10      whole account switched
Matching: for each sample the static share w_dd whose full-sample worst month-end drawdown equals
  that of P50 (interpolated on the 1-point grid), and w_vol matching P50's volatility.
"""
import sys, os, math, csv, zipfile

EQ_COST, CASH_COST, TER, MMF = 0.0017, 0.0002, 0.0014, 0.0030


def french_factors(path):
    out = {}
    with open(path) as f:
        rows = list(csv.reader(f))
    hdr = None
    for r in rows:
        r = [x.strip() for x in r]
        if len(r) >= 2 and r[1] == "Mkt-RF":
            hdr = r; continue
        if hdr and r and len(r[0]) == 6 and r[0].isdigit():
            out[r[0]] = ((float(r[1]) + float(r[-1])) / 100, float(r[-1]) / 100)
        elif hdr and r and r[0] and not r[0].isdigit():
            if out:
                break
    return out  # month -> (equity return, rf)


def french_country(path):
    """First block: value-weight dollar returns, column Mkt."""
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


def shiller(path):
    import importlib
    pd = importlib.import_module("pandas")
    df = pd.read_excel(path, sheet_name="Data", header=7)
    df = df[pd.to_numeric(df["P"], errors="coerce").notna()]
    out, prev = {}, None
    for _, r in df.iterrows():
        d = f"{float(r['Date']):.2f}"; m = d[:4] + d[5:7]
        P, D, g = float(r["P"]), float(r["D"]) if r["D"] == r["D"] else None, float(r["Rate GS10"])
        if prev and D is not None:
            out[m] = ((P + D / 12) / prev - 1, g / 100 / 12)
        prev = P
    return out


def simulate(months, req, rf, kind, w=None, rule="SMA10"):
    """Returns list of month-end values (start 1.0 before months[13]) and number of switches."""
    n = len(months)
    idx = [1.0]
    for m in months:
        idx.append(idx[-1] * (1 + req[m]))  # idx[i+1] = level at end of months[i]

    def sig(i):  # position for month i decided at end of month i-1
        if rule == "SMA10":
            return 1 if idx[i] > sum(idx[i - 9:i + 1]) / 10 else 0
        c = 1.0
        for k in range(i - 12, i):
            c *= 1 + rf[months[k]]
        return 1 if idx[i] / idx[i - 12] > c else 0

    s0 = 13
    e = c = 0.0  # sleeve A (static / BH half / whole)
    e2 = c2 = 0.0  # sleeve B (switched half)
    if kind == "bh":
        e = 1.0
    elif kind == "static":
        e, c = w, 1 - w
    elif kind == "overlay":
        p = sig(s0); e, c = (1.0, 0.0) if p else (0.0, 1.0)
    else:
        p = sig(s0); e = 0.5; e2, c2 = (0.5, 0.0) if p else (0.0, 0.5)
    state = sig(s0) if kind in ("overlay", "p50", "p50r") else None
    vals, sw = [], 0
    for i in range(s0, n):
        m = months[i]
        g = 1 + req[m] - TER / 12; gc = 1 + rf[m] - MMF / 12
        e *= g; c *= gc; e2 *= g; c2 *= gc
        vals.append(e + c + e2 + c2)
        if i == n - 1:
            break
        jan = months[i + 1][4:] == "01"
        if kind == "static" and jan:
            tv = e + c; tgt = tv * w; d = e - tgt
            if d > 0:
                e -= d; c += d * (1 - EQ_COST) * (1 - CASH_COST)
            else:
                c += d; e += -d * (1 - CASH_COST) * (1 - EQ_COST)
        if kind in ("overlay", "p50", "p50r"):
            new = sig(i + 1)
            if kind == "overlay":
                if new != state:
                    sw += 1
                    if new:
                        e, c = c * (1 - CASH_COST) * (1 - EQ_COST), 0.0
                    else:
                        e, c = 0.0, e * (1 - EQ_COST) * (1 - CASH_COST)
            else:
                if new != state:
                    sw += 1
                    if new:
                        e2, c2 = c2 * (1 - CASH_COST) * (1 - EQ_COST), 0.0
                    else:
                        e2, c2 = 0.0, e2 * (1 - EQ_COST) * (1 - CASH_COST)
                if kind == "p50r" and jan:
                    tot = e + e2 + c2; a = e - tot / 2  # move a from BH half to switched half
                    cost = abs(a) * EQ_COST
                    e -= a
                    if new:
                        e2 += a - cost
                    else:
                        c2 += a - cost
            state = new
    return vals, sw


def stats(vals, a=0, b=None):
    v = vals[a:b]
    base = vals[a - 1] if a > 0 else 1.0
    n = len(v)
    cagr = (v[-1] / base) ** (12 / n) - 1
    rets = [v[0] / base - 1] + [v[k] / v[k - 1] - 1 for k in range(1, n)]
    mu = sum(rets) / n
    vol = math.sqrt(sum((r - mu) ** 2 for r in rets) / (n - 1) * 12)
    pk, mdd = base, 0.0
    for x in v:
        pk = max(pk, x); mdd = max(mdd, 1 - x / pk)
    return cagr, vol, mdd


def match(months, req, rf, target, key, a=0, b=None):
    """Static share (0..1) whose stat[key] equals target, linear interpolation on 1-point grid."""
    prev = None
    for k in range(0, 101):
        w = k / 100
        st = stats(simulate(months, req, rf, "static", w)[0], a, b)[key]
        if prev is not None and (prev[1] - target) * (st - target) <= 0:
            w0, s0 = prev
            f = 0 if st == s0 else (target - s0) / (st - s0)
            return w0 + f * (w - w0)
        prev = (w, st)
    return 1.0


def static_cagr(months, req, rf, w, a=0, b=None):
    lo, hi = math.floor(w * 100) / 100, math.ceil(w * 100) / 100
    clo = stats(simulate(months, req, rf, "static", lo)[0], a, b)
    if hi == lo:
        return clo
    chi = stats(simulate(months, req, rf, "static", hi)[0], a, b)
    f = (w - lo) / (hi - lo)
    return tuple(x + f * (y - x) for x, y in zip(clo, chi))


def nxt(m):
    y, mo = int(m[:4]), int(m[4:])
    return f"{y + mo // 12}{mo % 12 + 1:02d}"


def longest_run(ms):
    best, cur = [], []
    for m in ms:
        cur = cur + [m] if cur and nxt(cur[-1]) == m else [m]
        if len(cur) > len(best):
            best = cur
    return best


def pct(xs, q):
    xs = sorted(xs); k = (len(xs) - 1) * q; f = math.floor(k); c = min(f + 1, len(xs) - 1)
    return xs[f] + (xs[c] - xs[f]) * (k - f)


def rolling(months, req, rf, w_dd, H, kinds=("p50", "p50r", "p50ts")):
    """Share of rolling H-year windows where partial beats static w_dd (fixed full-sample match)."""
    sims = {"p50": simulate(months, req, rf, "p50")[0], "p50r": simulate(months, req, rf, "p50r")[0],
            "p50ts": simulate(months, req, rf, "p50", rule="TSMOM12")[0],
            "bh": simulate(months, req, rf, "bh")[0]}
    lo, hi = math.floor(w_dd * 100) / 100, math.ceil(w_dd * 100) / 100
    slo = simulate(months, req, rf, "static", lo)[0]; shi = simulate(months, req, rf, "static", hi)[0]
    f = 0 if hi == lo else (w_dd - lo) / (hi - lo)
    n = H * 12; L = len(sims["bh"])
    out = {}
    for k in kinds:
        d, ddp, dds, win = [], [], [], 0
        for s in range(1, L - n + 1):
            def cg(v):
                return (v[s + n - 1] / v[s - 1]) ** (1 / H) - 1
            cs = (1 - f) * cg(slo) + f * cg(shi)
            cp = cg(sims[k])
            d.append((cp - cs) * 100); win += cp > cs
            ddp.append(stats(sims[k], s, s + n)[2]); dds.append(stats(slo, s, s + n)[2])
        out[k] = (len(d), win / len(d), pct(d, .5), pct(d, .1), pct(d, .9), pct(ddp, .5), pct(dds, .5),
                  max(ddp), max(dds), d)
    return out


def report(name, months, req, rf, subperiods=()):
    print(f"\n=== {name}: {months[13]}..{months[-1]} ({len(months)-13} months after the 13-month warm-up)")
    res = {}
    for lab, kind, rule in (("BH", "bh", None), ("P50-SMA10", "p50", "SMA10"), ("P50r-SMA10", "p50r", "SMA10"),
                            ("P50-TSMOM12", "p50", "TSMOM12"), ("SMA10", "overlay", "SMA10")):
        v, sw = simulate(months, req, rf, kind, rule=rule or "SMA10")
        res[lab] = (stats(v), sw)
    yrs = (len(months) - 13) / 12
    bh = res["BH"][0]
    print(f"{'strategy':14} {'CAGR':>7} {'vol':>6} {'maxDD':>6} {'sw/yr':>6}")
    for lab, (st, sw) in res.items():
        print(f"{lab:14} {st[0]*100:6.2f}% {st[1]*100:5.1f}% {st[2]*100:5.1f}% {sw/yrs:6.2f}")
    p = res["P50-SMA10"][0]
    w_dd = match(months, req, rf, p[2], 2); w_vol = match(months, req, rf, p[1], 1)
    sdd = static_cagr(months, req, rf, w_dd); svol = static_cagr(months, req, rf, w_vol)
    print(f"static matched on worst DD: equity {w_dd*100:5.1f}%  CAGR {sdd[0]*100:6.2f}% vol {sdd[1]*100:5.1f}% maxDD {sdd[2]*100:5.1f}%"
          f"  -> P50 minus static: {(p[0]-sdd[0])*100:+.2f} pts/yr")
    print(f"static matched on vol:      equity {w_vol*100:5.1f}%  CAGR {svol[0]*100:6.2f}% vol {svol[1]*100:5.1f}% maxDD {svol[2]*100:5.1f}%"
          f"  -> P50 minus static: {(p[0]-svol[0])*100:+.2f} pts/yr")
    for lab, s0, e0 in subperiods:
        a = next(k for k, m in enumerate(months[13:]) if m >= s0)
        b = next((k for k, m in enumerate(months[13:]) if m > e0), None)
        pv = stats(simulate(months, req, rf, "p50")[0], a, b)
        bv = stats(simulate(months, req, rf, "bh")[0], a, b)
        sv = static_cagr(months, req, rf, w_dd, a, b)
        print(f"  sub {lab:22} BH {bv[0]*100:6.2f}%/{bv[2]*100:4.1f}%  P50 {pv[0]*100:6.2f}%/{pv[2]*100:4.1f}%  "
              f"S{w_dd*100:.0f} {sv[0]*100:6.2f}%/{sv[2]*100:4.1f}%  P50-S {(pv[0]-sv[0])*100:+.2f}")
    roll = {}
    for H in (10, 20):
        r = rolling(months, req, rf, w_dd, H)
        roll[H] = r
        for k, lab in (("p50", "P50"), ("p50r", "P50r"), ("p50ts", "P50-TS")):
            x = r[k]
            print(f"  rolling {H:2d}y {lab:7} windows {x[0]:5d}  P50>static {x[1]*100:5.1f}%  median diff {x[2]:+5.2f}  "
                  f"p10 {x[3]:+5.2f}  p90 {x[4]:+5.2f}  medDD P {x[5]*100:4.1f}% S {x[6]*100:4.1f}%  worstDD P {x[7]*100:4.1f}% S {x[8]*100:4.1f}%")
    rv = rolling(months, req, rf, w_vol, 10, kinds=("p50",))["p50"]
    print(f"  rolling 10y P50 vs VOL-matched static S{w_vol*100:.0f}: P50>static {rv[1]*100:5.1f}%  median diff {rv[2]:+5.2f}  "
          f"p10 {rv[3]:+5.2f}  p90 {rv[4]:+5.2f}  medDD P {rv[5]*100:4.1f}% S {rv[6]*100:4.1f}%")
    return {"w_dd": w_dd, "diff_dd": p[0] - sdd[0], "diff_vol": p[0] - svol[0], "roll": roll, "p": p, "bh": bh,
            "rv": rv}


def main():
    d = sys.argv[1]
    summary = {}
    ff = french_factors(os.path.join(d, "F-F_Research_Data_Factors.csv"))
    months = sorted(ff); req = {m: ff[m][0] for m in months}; rf = {m: ff[m][1] for m in months}
    summary["US"] = report("US market (French), USD, T-bill cash", months, req, rf, (
        ("1927-1949", "192708", "194912"), ("1950-1972", "195001", "197212"), ("1973-1981", "197301", "198112"),
        ("1982-1999", "198201", "199912"), ("2000-2009", "200001", "200912"), ("2010-2026", "201001", "202612"),
        ("1950-1999", "195001", "199912"), ("excl. 1929-32: 1933-2026", "193301", "202612")))
    dev = french_factors(os.path.join(d, "Developed_3_Factors.csv"))
    mdev = sorted(m for m in dev)
    summary["DEV"] = report("Developed markets (French), USD, T-bill cash", mdev, {m: dev[m][0] for m in mdev},
                            {m: dev[m][1] for m in mdev}, (("1991-1999", "199101", "199912"), ("2000-2009", "200001", "200912"),
                                                             ("2010-2026", "201001", "202612")))
    for fn in sorted(os.listdir(d)):
        if fn.endswith(".Dat"):
            c = french_country(os.path.join(d, fn))
            mc = longest_run(sorted(m for m in c if m in rf))
            if len(mc) < 300:  # need 25 years for 20-year windows
                print(f"\n=== {fn[:-4]}: skipped, longest contiguous series only {len(mc)} months"); continue
            summary[fn[:-4]] = report(f"{fn[:-4]} (French, USD returns), US T-bill cash", mc, c, rf,
                                      (("2010-2026", "201001", "202612"),))
    sp = os.path.join(d, "ie_data.xls")
    if os.path.exists(sp):
        sh = shiller(sp); ms = sorted(sh)
        summary["SHILLER"] = report("US S&P composite (Shiller, monthly averages), GS10/12 cash proxy",
                                    ms, {m: sh[m][0] for m in ms}, {m: sh[m][1] for m in ms},
                                    (("1872-1926", "187202", "192612"), ("1927-2023", "192701", "202312")))
    print("\n=== Summary: P50-SMA10 minus drawdown-matched static mix, full sample, and rolling 10-year windows")
    print(f"{'sample':10} {'w_dd':>5} {'full d/yr':>9} {'vol-match':>9} {'10y win%':>8} {'10y med':>7} {'20y win%':>8} {'20y med':>7} {'10y vol-m win%':>14} {'med':>6}")
    pooled10, pooledv = [], []
    for k, s in summary.items():
        r10, r20 = s["roll"][10]["p50"], s["roll"][20]["p50"]
        print(f"{k:10} {s['w_dd']*100:4.0f}% {s['diff_dd']*100:+8.2f} {s['diff_vol']*100:+8.2f} {r10[1]*100:7.1f}% {r10[2]:+7.2f} "
              f"{r20[1]*100:7.1f}% {r20[2]:+7.2f} {s['rv'][1]*100:13.1f}% {s['rv'][2]:+6.2f}")
        if k not in ("US", "DEV", "SHILLER"):
            pooled10 += r10[9]; pooledv += s["rv"][9]
    wins = sum(1 for k, s in summary.items() if s["diff_dd"] > 0)
    cn = [k for k in summary if k not in ("US", "DEV", "SHILLER")]
    print(f"\nSamples where P50 beats the DD-matched static mix over the full sample: {wins} of {len(summary)}")
    print(f"Countries: {sum(summary[k]['diff_dd'] > 0 for k in cn)} of {len(cn)}; pooled country 10-y windows: "
          f"{len(pooled10)}, P50 ahead in {sum(x > 0 for x in pooled10)/len(pooled10)*100:.1f}%, median {pct(pooled10,.5):+.2f}; vol-matched: ahead in {sum(x > 0 for x in pooledv)/len(pooledv)*100:.1f}%, median {pct(pooledv,.5):+.2f}")
    print(f"Countries where P50 beats the VOL-matched static mix over the full sample: {sum(summary[k]['diff_vol'] > 0 for k in cn)} of {len(cn)}")
    print("Trial count of this run (Q-055): 5 strategies + 101 static shares per sample, "
          f"{len(summary)} samples; no parameter chosen on results (SMA10, TSMOM12 fixed; 50/50 fixed).")


if __name__ == "__main__":
    main()
