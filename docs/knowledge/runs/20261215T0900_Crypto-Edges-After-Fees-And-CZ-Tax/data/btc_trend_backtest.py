"""Own calculation (evidence type `own`, low confidence): low-turnover trend rules on BTC/EUR
weekly closes from Kraken, versus buy and hold BTC, after venue fees and a simplified Czech tax.

Input: btc_eur_weekly_kraken.csv (Kraken public OHLC, interval 10080 min, pair XBTEUR,
fetched 2026-12-15; the last, incomplete week is dropped).

Rules (all long-or-cash, decided on the weekly close, traded at that close, cash earns 0):
  SMA-N : long when close > simple moving average of the last N weekly closes
  MOM-N : long when the N-week return is > 0 (time-series momentum, Liu-Tsyvinski style horizons)
Trial count: 5 SMA lengths + 4 momentum lengths = 9 rules (report all, no picking).

Costs per side: fee + half spread. Base: Kraken Pro tier 1 maker 0.40 % + 0.05 % half spread.
Pessimistic: taker 0.80 % + 0.05 %. Optimistic: 0.25 % + 0.02 % (Kraken EU marketing figure).

Tax (simplified CZ s. 10, 15 %, no loss carry-forward, no exemption: U-14 yes and an active
strategy's proceeds exceed 100 000 CZK at scaled size): each calendar year, tax 15 % of the
positive sum of realised trade P&L in EUR (gain on each long spell closed in that year,
proportional to the account). Buy and hold BTC: held > 3 years, tax 0 (time test), which
favours buy and hold only when the holding period exceeds 3 years.
"""
import csv, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "btc_eur_weekly_kraken.csv"))))[:-1]
dates = [r["week_start_utc"] for r in rows]
close = [float(r["close"]) for r in rows]

COSTS = {"optimistic": 0.0027, "base": 0.0045, "pessimistic": 0.0085}
TAX = 0.15


def signals(rule, n):
    s = [0] * len(close)
    for t in range(len(close)):
        if t < n:
            continue
        if rule == "SMA":
            s[t] = 1 if close[t] > sum(close[t - n + 1:t + 1]) / n else 0
        else:
            s[t] = 1 if close[t] / close[t - n] - 1 > 0 else 0
    return s


def run(sig, start, end, cost, tax=True):
    """Simulate from index start to end (inclusive). Returns stats dict."""
    eq = 1.0
    pos = 0
    entry_eq = None
    curve = [eq]
    trips = 0
    year_pnl = {}
    taxes = 0.0
    for t in range(start, end):
        # trade at close t to target sig[t]
        tgt = sig[t]
        if tgt != pos:
            eq *= (1 - cost)
            if tgt == 1:
                entry_eq = eq
            else:
                y = dates[t][:4]
                year_pnl[y] = year_pnl.get(y, 0.0) + (eq - entry_eq)
                trips += 1
            pos = tgt
        # tax at year end (on realised pnl of that year), paid from equity
        if dates[t + 1][:4] != dates[t][:4] and tax:
            y = dates[t][:4]
            p = year_pnl.get(y, 0.0)
            if p > 0:
                taxes += TAX * p
                eq -= TAX * p
                if pos == 1:
                    entry_eq -= TAX * p  # keep the open lot's basis consistent
        if pos == 1:
            eq *= close[t + 1] / close[t]
        curve.append(eq)
    # close at the end, tax the final year's realised + open gain
    if pos == 1:
        eq *= (1 - cost)
        y = dates[end][:4]
        year_pnl[y] = year_pnl.get(y, 0.0) + (eq - entry_eq)
        trips += 1
    if tax:
        p = year_pnl.get(dates[end][:4], 0.0)
        if p > 0:
            eq -= TAX * p
    yrs = (end - start) / 52.18
    peak, mdd = curve[0], 0.0
    for v in curve:
        peak = max(peak, v)
        mdd = min(mdd, v / peak - 1)
    rets = [curve[i + 1] / curve[i] - 1 for i in range(len(curve) - 1)]
    m = sum(rets) / len(rets)
    sd = math.sqrt(sum((r - m) ** 2 for r in rets) / (len(rets) - 1))
    return {"cagr": eq ** (1 / yrs) - 1, "vol": sd * math.sqrt(52.18), "mdd": mdd,
            "trips_per_yr": trips / yrs, "final": eq}


def bh(start, end, cost):
    eq = (1 - cost) * close[end] / close[start] * (1 - cost)
    yrs = (end - start) / 52.18
    peak, mdd = close[start], 0.0
    for v in close[start:end + 1]:
        peak = max(peak, v)
        mdd = min(mdd, v / peak - 1)
    return {"cagr": eq ** (1 / yrs) - 1, "mdd": mdd, "final": eq}


def idx(d):
    return next(i for i, x in enumerate(dates) if x >= d)


PERIODS = [("2015-01-01", dates[-1], "full 2015-2026"),
           ("2015-01-01", "2019-12-31", "in-sample era 2015-2019"),
           ("2020-01-01", dates[-1], "post-publication 2020-2026"),
           ("2022-01-01", dates[-1], "recent 2022-2026")]
RULES = [("SMA", n) for n in (10, 20, 30, 40, 50)] + [("MOM", n) for n in (1, 4, 12, 26)]

out = []
for p0, p1, label in PERIODS:
    s, e = idx(p0), (idx(p1) if p1 != dates[-1] else len(dates) - 1)
    b = bh(s, e, COSTS["base"])
    out.append(f"\n## {label} ({dates[s]} to {dates[e]})\n")
    out.append(f"Buy and hold BTC: CAGR {b['cagr']*100:.1f} %, max drawdown {b['mdd']*100:.1f} % "
               f"(no tax: held > 3 years only if the period is > 3 years)\n")
    out.append("| Rule | Cost case | CAGR after cost and tax | CAGR after cost, before tax | Vol | Max DD | Round trips / yr | Beats BTC B&H? |")
    out.append("|---|---|---|---|---|---|---|---|")
    for rule, n in RULES:
        sig = signals(rule, n)
        for cname in ("base", "pessimistic"):
            r = run(sig, s, e, COSTS[cname])
            r0 = run(sig, s, e, COSTS[cname], tax=False)
            out.append(f"| {rule}-{n} | {cname} | {r['cagr']*100:.1f} % | {r0['cagr']*100:.1f} % | "
                       f"{r['vol']*100:.0f} % | {r['mdd']*100:.0f} % | {r['trips_per_yr']:.1f} | "
                       f"{'yes' if r['cagr'] > b['cagr'] else 'no'} |")
text = "\n".join(out)
print(text)
open(os.path.join(HERE, "btc_trend_backtest_output.md"), "w").write(
    "# Output of btc_trend_backtest.py (own calculation, low confidence)\n" + text + "\n")
