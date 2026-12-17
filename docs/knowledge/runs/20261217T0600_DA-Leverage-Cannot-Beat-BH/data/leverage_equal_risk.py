"""Run 20261217T0600: levered candidates vs buy and hold at equal volatility (pre-registered).
Usage: python3 -I leverage_equal_risk.py F-F_Research_Data_Factors.csv Developed_3_Factors.csv gs10.csv tsmom.xlsx [spread] [cash_penalty]
Inputs come from fetch_inputs.sh (not committed). Monthly data; returns are decimals per month."""
import sys, math, csv, statistics as st
from datetime import datetime
import openpyxl

sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__file__), '../../../tools/backtest'))
from harness import psr, dsr  # noqa: E402
ACTIVE = []

us_f, dev_f, gs_f, ts_f = sys.argv[1:5]
SPREAD = float(sys.argv[5]) if len(sys.argv) > 5 else 0.003      # financing spread over RF on notional above 1x, per year
CASH_PEN = float(sys.argv[6]) if len(sys.argv) > 6 else 0.0      # cash yield below RF, per year (IBKR < USD 100k NAV case: 0.02)
TC = 0.0003                                                       # 3 bps per unit of notional traded
ROLLS = 4                                                         # quarterly rolls a year
TS_SCALE = 3.84                                                   # TSMOM gross notional (run 20261216T0900)
TS_TURN = 0.5                                                     # ASSUMPTION: monthly turnover of TSMOM book per unit of notional
CAP = 3.0


def french(path):
    out = {}
    with open(path, newline='') as f:
        for row in csv.reader(f):
            if len(row) >= 5 and row[0].strip().isdigit() and len(row[0].strip()) == 6:
                k = row[0].strip()
                out[k] = (float(row[1]) / 100, float(row[-1]) / 100)
            elif out and (len(row) == 0 or not row[0].strip().isdigit()):
                if len(out) > 100:
                    break
    return out


us = french(us_f)
dev = french(dev_f)
gs = {}
with open(gs_f) as f:
    for r in csv.DictReader(f):
        try:
            gs[r['observation_date'][:4] + r['observation_date'][5:7]] = float(r['GS10']) / 100
        except ValueError:
            pass
ts = {}
wb = openpyxl.load_workbook(ts_f, read_only=True, data_only=True)
for r in wb['TSMOM Factors'].iter_rows(values_only=True):
    if isinstance(r[0], datetime) and isinstance(r[1], (int, float)):
        ts[r[0].strftime('%Y%m')] = r[1]


def bond_ret(y0, y1, T=10 - 1 / 12):
    """par 10y bond bought at yield y0 (coupon y0, semiannual), revalued after 1 month at y1"""
    n = 2 * T
    v = (1 + y1 / 2) ** (-n)
    price = (y0 / y1) * (1 - v) + v if y1 > 0 else 1.0
    return price - 1 + y0 / 12


def stats(r, ppy=12):
    n = len(r)
    w = 1.0
    peak, mdd = 1.0, 0.0
    for x in r:
        w *= 1 + x
        peak = max(peak, w)
        mdd = min(mdd, w / peak - 1)
    cagr = w ** (ppy / n) - 1
    vol = st.pstdev(r) * math.sqrt(ppy)
    return cagr, vol, mdd


def sharpe_m(ex):
    return st.mean(ex) / st.pstdev(ex)


def moments(x):
    m, s = st.mean(x), st.pstdev(x)
    sk = sum((v - m) ** 3 for v in x) / len(x) / s ** 3
    ku = sum((v - m) ** 4 for v in x) / len(x) / s ** 4
    return sk, ku


def build(months, eq_ex, legs, rf, mode):
    """returns dict month -> (account return, gross notional). legs: dict name -> excess series.
    mode L1/L2: scale base to trailing 36m equity vol; L3/L4: fixed notional."""
    out = {}
    prev_w = None
    for i, m in enumerate(months):
        if mode in ('L1', 'L2'):
            if i < 36:
                continue
            win = months[i - 36:i]
            ve = st.pstdev([eq_ex[k] for k in win])
            vb = st.pstdev([legs['bond'][k] for k in win])
            if mode == 'L1':
                base = {'eq': 0.6, 'bond': 0.4}
            else:
                a, b = 1 / ve, 1 / vb
                base = {'eq': a / (a + b), 'bond': b / (a + b)}
            vbase = st.pstdev([base['eq'] * eq_ex[k] + base['bond'] * legs['bond'][k] for k in win])
            k = min(CAP, ve / vbase)
            w = {x: base[x] * k for x in base}
            ex = w['eq'] * eq_ex[m] + w['bond'] * legs['bond'][m]
            gross = sum(w.values())
            turn = sum(abs(w[x] - (prev_w[x] if prev_w else 0)) for x in w)
            prev_w = w
        elif mode == 'L3':
            gross = 3.0
            ex = legs['ts'][m] * 3.0 / TS_SCALE
            turn = TS_TURN * gross
        elif mode in ('L4', 'L4b'):
            tsn = 1.0 if mode == 'L4' else 2.0
            gross = 1.0 + tsn
            ex = eq_ex[m] + legs['ts'][m] * tsn / TS_SCALE
            turn = TS_TURN * tsn
        cost = max(gross - 1, 0) * SPREAD / 12 + TC * turn + TC * ROLLS * gross / 12
        out[m] = rf[m] - CASH_PEN / 12 + ex - cost
    return out


def bh_equal_vol(months, eq_ex, rf, c):
    """buy and hold scaled to c x (ETF, no costs here); above 1x financed via futures at RF+SPREAD
    plus rolls, below 1x the rest in cash at RF (benchmark investor, no cash penalty)."""
    res = []
    for m in months:
        cost = max(c - 1, 0) * SPREAD / 12 + (TC * ROLLS * (c - 1) / 12 if c > 1 else 0)
        res.append(rf[m] + c * eq_ex[m] - cost)
    return res


def stop_r2c(months, r, rf, dd=0.20, sma=10, gap=60):
    """20 % stop from the account's peak at month-end, R2c restart on the strategy's own shadow equity."""
    acc, peak, shadow = 1.0, 1.0, [1.0]
    inv, last_restart, stops = True, None, 0
    out = []
    for i, m in enumerate(months):
        shadow.append(shadow[-1] * (1 + r[i]))
        if inv:
            acc *= 1 + r[i]
        else:
            acc *= 1 + rf[m] - CASH_PEN / 12
        out.append(acc)
        if inv:
            peak = max(peak, acc)
            if acc <= (1 - dd) * peak:
                inv = False
                stops += 1
                acc *= 1 - TC
        else:
            ok = len(shadow) > sma and shadow[-1] > st.mean(shadow[-sma:])
            if ok and (last_restart is None or i - last_restart >= gap):
                inv, last_restart, peak = True, i, acc
                acc *= 1 - TC
    rets = [out[0] - 1] + [out[j] / out[j - 1] - 1 for j in range(1, len(out))]
    return rets, stops


def window_hits(r, years=5, dd=0.20):
    n = years * 12
    hits = tot = 0
    for s in range(0, len(r) - n + 1):
        w = peak = 1.0
        hit = False
        for x in r[s:s + n]:
            w *= 1 + x
            peak = max(peak, w)
            if w <= (1 - dd) * peak:
                hit = True
                break
        hits += hit
        tot += 1
    return hits / tot if tot else float('nan')


def report(name, months, eq_ex, rf, strat, label):
    ms = [m for m in months if m in strat]
    r = [strat[m] for m in ms]
    ex = [strat[m] - rf[m] for m in ms]
    bh = [rf[m] + eq_ex[m] for m in ms]
    bhex = [eq_ex[m] for m in ms]
    c_ = stats(r)
    b_ = stats(bh)
    c = c_[1] / b_[1]
    bhe = bh_equal_vol(ms, eq_ex, rf, c)
    e_ = stats(bhe)
    diff = [a - b for a, b in zip(r, bhe)]
    t = st.mean(diff) / (st.pstdev(diff) / math.sqrt(len(diff)))
    sk, ku = moments(ex)
    p = psr(sharpe_m(ex), sharpe_m(bhex), len(ex), sk, ku)
    ask, aku = moments(diff)
    ACTIVE.append((name, label, st.mean(diff) / st.pstdev(diff), len(diff), ask, aku))
    sr, nst = stop_r2c(ms, r, rf)
    s_ = stats(sr)
    print(f"{name:5s} {label:9s} {ms[0]}-{ms[-1]} n={len(ms):4d} | CAGR {c_[0]*100:6.2f} vol {c_[1]*100:5.2f} "
          f"SR {sharpe_m(ex)*math.sqrt(12):5.2f} MDD {c_[2]*100:6.1f} | BH CAGR {b_[0]*100:6.2f} vol {b_[1]*100:5.2f} "
          f"SR {sharpe_m(bhex)*math.sqrt(12):5.2f} MDD {b_[2]*100:6.1f} | BH@eqvol x{c:4.2f} CAGR {e_[0]*100:6.2f} "
          f"MDD {e_[2]*100:6.1f} | edge {(c_[0]-e_[0])*100:+6.2f} pp t={t:+5.2f} PSR(vs BH SR) {p:4.2f} | "
          f"5y stop hit {window_hits(r)*100:5.1f}% (BH {window_hits(bh)*100:5.1f}%) | with stop+R2c CAGR {s_[0]*100:6.2f} "
          f"MDD {s_[2]*100:6.1f} stops {nst}")


print(f"Parameters: financing spread {SPREAD*100:.2f} %/yr on notional above 1x; cash penalty {CASH_PEN*100:.2f} %/yr; "
      f"trading {TC*1e4:.0f} bps per unit notional traded; {ROLLS} rolls/yr; TSMOM notional {TS_SCALE}x, turnover "
      f"{TS_TURN}/month (assumption); cap {CAP}x")
# L1, L2 on US equity + 10y bond
mb = sorted(m for m in us if m in gs and m >= '195305')
mb = [m for m in mb if (str(int(m[:4]) - (m[4:] == '01')) + ('12' if m[4:] == '01' else f"{int(m[4:])-1:02d}")) in gs]
eq_us = {m: us[m][0] for m in us}
rf_us = {m: us[m][1] for m in us}
bond = {}
for m in mb:
    pm = (str(int(m[:4]) - 1) + '12') if m[4:] == '01' else m[:4] + f"{int(m[4:])-1:02d}"
    bond[m] = bond_ret(gs[pm], gs[m]) - rf_us[m]
mb = [m for m in mb if m in bond]
print(f"Bond proxy check: mean excess {st.mean(bond.values())*1200:.2f} %/yr, vol {st.pstdev(bond.values())*math.sqrt(12)*100:.2f} %")
for mode in ('L1', 'L2'):
    s = build(mb, eq_us, {'bond': bond}, rf_us, mode)
    ks = sorted(s)
    for lab, rng in (('in-sample', [m for m in ks if m <= '200912']), ('hold-out', [m for m in ks if m >= '201001']),
                     ('full', ks), ('2022+', [m for m in ks if m >= '202201'])):
        report(mode, rng, eq_us, rf_us, {m: s[m] for m in rng}, lab)
# L3, L4 on developed equity + TSMOM
eq_dev = {m: dev[m][0] for m in dev}
rf_dev = {m: dev[m][1] for m in dev}
md = sorted(m for m in dev if m in ts)
for mode in ('L3', 'L4', 'L4b'):
    s = build(md, eq_dev, {'ts': ts}, rf_dev, mode)
    ks = sorted(s)
    for lab, rng in (('in-sample', [m for m in ks if m <= '200912']), ('hold-out', [m for m in ks if m >= '201001']),
                     ('full', ks), ('2016+', [m for m in ks if m >= '201601']), ('2022+', [m for m in ks if m >= '202201'])):
        report(mode, rng, eq_dev, rf_dev, {m: s[m] for m in rng}, lab)

# Deflated Sharpe ratio of the active return (candidate minus buy and hold at equal volatility),
# honest trial count: trials.md before this run (36) + 5 candidates of this run = 41.
N_TRIALS = 41
full = [a[2] for a in ACTIVE if a[1] == 'full']
var = st.pvariance(full)
print(f"\nActive-return Sharpe (vs BH at equal vol), DSR with {N_TRIALS} trials, variance of the {len(full)} full-sample active Sharpes {var:.5f} (monthly):")
for name, label, sr_, n, sk, ku in ACTIVE:
    if label in ('full', 'hold-out'):
        print(f"  {name:4s} {label:9s} active SR {sr_*math.sqrt(12):+5.2f}/yr  PSR(>0) {psr(sr_, 0, n, sk, ku):4.2f}  DSR {dsr(sr_, n, sk, ku, N_TRIALS, var):4.2f}")
