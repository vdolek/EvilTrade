"""After-tax comparison of the split account (UCITS ETF leg + futures leg with the 5-market trend
overlay) with buy and hold, run 20261218T1500. Evidence type: own (low).

Usage: python3 -I after_tax.py overlay_test.txt > after_tax.txt

Model = tools/backtest/cz_tax.split_account_projection (run 20261218T0300, unreviewed), re-coded
here only so that the overlay excess can vary year by year (the tool takes a constant): a year
with an overlay loss pays no tax and the loss is not carried forward (s. 10 income, run
20261215T1800). Account geometry, cash yield and costs exactly as run 20261218T0300's
reproject.py, part C, buffer 10 %: e = ETF share, c = futures part holding margin + buffer for
(c + 2) notional; c's equity exposure is held as index futures. Difference to 0300: the overlay's
own trading/roll costs and financing spread are already inside the measured excess, so
`futures_cost` covers only the c leg's rolls (4 round trips on c).
"""
import json
import sys
from pathlib import Path

T = Path(__file__).resolve().parents[3] / "tools"
sys.path.insert(0, str(T))
sys.path.insert(0, str(T / "backtest"))
import benchmark as bm  # noqa: E402
import cz_tax  # noqa: E402
import futures_account as fa  # noqa: E402

d = json.load(open(sys.argv[1]))
RF = fa.ESTR
SIZES = (250_000, 500_000, 1_000_000)
SIDE = 0.0000666 + 0.0000416
P_FUT = bm.Params(fee_fixed=0, fee_pct=0.0000666, half_spread_pct=0.0000416,
                  small_sales_exemption=0, active_small_sales_exemption=0)
BH10 = {a: bm.buy_and_hold(a, 10, P_FUT)["final"] for a in SIZES}
mr = fa.FSXE_INITIAL_MARGIN / fa.FSXE_POINTS


def geometry(acc, buf=0.10, k=2.0):
    c = k * (mr + buf) / (1 - (mr + buf))
    e = 1 - c
    nav = acc / fa.EURCZK
    im = mr * (c + k) * nav
    cash = c * nav
    cy = fa.IBKRInterest().yearly_amount(cash - im, nav, fa.IBKR_EUR_BM) / cash
    return e, c, cy


def proj(acc, ov_path, spread=0.0, index_return=0.07, buf=0.10, ter=0.0014, half=0.0001,
         fx=0.0015, rate=0.15, k=2.0):
    e, c, cy = geometry(acc, buf, k)
    fcost = 4 * 2 * SIDE * c
    cash_in = acc * (1 - fx)
    etf_buy = cash_in * e
    basis = acc * e
    etf = etf_buy * (1 - half)
    fut = cash_in - etf_buy
    for ov in ov_path:
        acct = etf + fut
        etf *= (1 + index_return) * (1 - ter)
        res = c * acct * (index_return - RF - spread) + ov * acct - fcost * acct
        interest = cy * fut
        tax = rate * max(res, 0.0) + rate * max(interest, 0.0)
        fut = max(fut + res + interest - tax, 0.0)
    years = len(ov_path)
    proceeds = etf * (1 - half)
    etf_tax = 0.0 if years >= 3 else rate * max(proceeds - basis, 0.0)
    return (proceeds - etf_tax + fut) * (1 - fx)


def breakeven(acc, spread=0.0, k=2.0):
    lo, hi = -0.05, 0.15
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if proj(acc, [mid] * 10, spread, k=k) < BH10[acc] else (lo, mid)
    return hi


# consistency: constant path through the tool itself must match this re-code
e, c, cy = geometry(500_000)
tool = cz_tax.split_account_projection(500_000, 10, 0.07, e, c, RF, cy, overlay_excess=0.018,
                                       futures_cost=4 * 2 * SIDE * c)["final"]
print(f"check: tool {tool:,.0f} vs re-code {proj(500_000, [0.018] * 10):,.0f}")
print(f"geometry (buffer 10 %): e = {e:.3f}, c = {c:.3f}; benchmark 10y: "
      + ", ".join(f"{a:,}: {BH10[a]:,.0f}" for a in SIZES))

print("\n## Break-even overlay excess (share of equity a year, net of the overlay's own costs)")
for acc in SIZES:
    print(f"  {acc:>9,}: spread on c leg 0 %: {breakeven(acc):+.2%}   0.30 %: {breakeven(acc, 0.003):+.2%}"
          f"   0.65 %: {breakeven(acc, 0.0065):+.2%}"
          f"   | 1x overlay (V2), 0.30 %: {breakeven(acc, 0.003, k=1.0):+.2%}")

hold = {k: v for k, v in d["V1_base_yearly_net_pct"].items() if int(k) >= 2010}
cases = {
    "V1 base (hold-out mean)": d["V1_base"]["holdout"]["mean_pp"] / 100,
    "V1 pessimistic costs": d["V1_pessimistic"]["holdout"]["mean_pp"] / 100,
    "V1 spread 0": d["V1_spread0"]["holdout"]["mean_pp"] / 100,
    "V1 2016 onward": d["V1_base"]["2016_on"]["mean_pp"] / 100,
    "V3 with crude+gold (to 2024-03)": d["V3_base"]["holdout"]["mean_pp"] / 100,
}
print("\n## 10-year finals, constant overlay excess, index 7 %, c-leg spread 0.30 % (and 0 %)")
for name, ov in cases.items():
    row = " | ".join(f"{proj(a, [ov] * 10, 0.003):>11,.0f} ({proj(a, [ov] * 10):,.0f})" for a in SIZES)
    print(f"  {name:34s} {ov:+.2%}: {row}")
ov2 = d["V2_base"]["holdout"]["mean_pp"] / 100
print(f"  {'V2 (1x notional, own geometry)':34s} {ov2:+.2%}: " + " | ".join(
    f"{proj(a, [ov2] * 10, 0.003, k=1.0):>11,.0f} ({proj(a, [ov2] * 10, k=1.0):,.0f})" for a in SIZES))
print(f"  {'buy and hold':34s}        : " + " | ".join(f"{BH10[a]:>11,.0f}" for a in SIZES))

print("\n## 10-year finals on the actual hold-out yearly V1 base path (tax asymmetry), index 7 %, spread 0.30 %")
yrs = sorted(int(k) for k in hold if int(k) <= 2025)
wins = 0
for i in range(len(yrs) - 9):
    w = yrs[i:i + 10]
    path = [hold[str(y)] / 100 for y in w]
    f = proj(500_000, path, 0.003)
    mean = sum(path) / 10
    wins += f >= BH10[500_000]
    print(f"  {w[0]}-{w[-1]}: mean overlay {mean:+.2%}  500k final {f:,.0f}  vs {BH10[500_000]:,.0f}  "
          f"({f / BH10[500_000] - 1:+.1%})")
print(f"  windows at or above buy and hold: {wins} of {len(yrs) - 9}")
