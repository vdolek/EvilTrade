"""Own calculation (type `own`): gross yearly return per account size for the futures candidates,
then tools/benchmark.py --project for each. Run from the repository root:
    python3 -I docs/knowledge/runs/20261216T1800_Account-Size-Returns-And-DD-Stop/data/size_projection.py

Account-size effects modelled (all other inputs are the candidates' published ranges):
 1. Granularity: one Micro-EURO STOXX 50 future (FSXE) = 6008.30 index points x EUR 1 x 24.520 CZK
    (STOXX close 15 Dec 2026; CNB rate 16 Dec 2026) = 147 323 CZK; contracts at <= 1x = floor(account / that).
 2. Cash yield on the account. A futures holder must earn the financing rate on the cash behind
    the position to match the index (Montreal Exchange guide, source [5]). IBKR pays EUR
    2.074 % (BM - 0.5 %, so BM = 2.574 %) only above the first EUR 10 000 and, below a NAV of
    USD 100 000, proportionally to NAV / USD 100 000 (IBKR interest page, 16 Dec 2026, source [1]).
    Variant A: all cash at IBKR. Variant B: idle cash (NAV minus a 10 % margin buffer) in an EUR
    overnight money-market UCITS ETF yielding BM - 0.10 % TER (TER from run 20261213T1500, reviewed).
 3. Implied financing inside the future taken as BM = 2.574 % (assumption, low).
Gross for --project = exposure x (index total return - financing + overlay) + cash yield.
"""
import subprocess, json, math
EURCZK, USDCZK = 24.520, 22.904
CONTRACT = 6008.30 * 1 * EURCZK
BM, IB_RATE, MMF_TER = 0.02574, 0.02074, 0.0010
SIZES = (250_000, 500_000, 1_000_000)

def exposure(acc):
    return math.floor(acc / CONTRACT) * CONTRACT / acc

def cash_yield(acc, variant):
    nav_eur, nav_usd = acc / EURCZK, acc / USDCZK
    if variant == "A":
        return max(nav_eur - 10_000, 0) * IB_RATE * min(1, nav_usd / 100_000) / nav_eur
    idle = 0.90
    margin_part = max(nav_eur * (1 - idle) - 10_000, 0) * IB_RATE * min(1, nav_usd / 100_000) / nav_eur
    return idle * (BM - MMF_TER) + margin_part

def bench(acc, gross, rts, pf, extra=()):
    cmd = ["python3", "docs/knowledge/tools/benchmark.py", "--project", "--json",
           "--strategy-returns", *[f"{g:.5f}" for g in gross], "--round-trips", str(rts),
           "--position-fraction", f"{pf:.4f}", "--horizons", "1", "3", "5", "10", "--accounts", str(acc),
           "--fee-fixed", "0", "--fee-pct", "0.0000666", "--half-spread-pct", "0.0000416",
           "--small-sales-exemption", "0", "--active-small-sales-exemption", "0", *extra]
    return json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)["rows"]

print(f"FSXE contract = {CONTRACT:,.0f} CZK")
for acc in SIZES:
    print(f"account {acc:>9,}: contracts {math.floor(acc/CONTRACT)}, exposure {exposure(acc):.3f}x, "
          f"cash yield A (IBKR cash) {cash_yield(acc,'A'):.2%}, B (money-market ETF) {cash_yield(acc,'B'):.2%}")

CANDS = [  # name, function(acc, variant) -> (pess, base, opt) gross, round trips, position fraction(acc)
    ("Index future held at <=1x (quarterly roll), index TR 4/7/10 %",
     lambda a, v: [exposure(a) * (g - BM) + cash_yield(a, v) for g in (0.04, 0.07, 0.10)], 4, exposure),
    ("Index future + last-half-hour long/flat overlay (overlay 0 / 1.35 / 3.21 %, index 7 %; run 20261216T0300, unreviewed)",
     lambda a, v: [exposure(a) * (0.07 - BM + o) + cash_yield(a, v) for o in (0.0, 0.0135, 0.0321)], 125, exposure),
    ("Diversified trend book at 1x (excess over cash 0 / 1.3 / 4.3 %; run 20261216T0900, unreviewed)",
     lambda a, v: [x + cash_yield(a, v) for x in (0.0, 0.013, 0.043)], 8, lambda a: 1.0),
]
out = []
for name, f, rts, pf in CANDS:
    print(f"\n## {name}\n  size       var  gross p/b/o           10y final p / b / o (CZK)             vs benchmark 10y   1y,3y,5y,10y net CAGR base vs bench")
    for acc in SIZES:
        for v in ("A", "B"):
            g = f(acc, v)
            rows = bench(acc, g, rts, pf(acc))
            r10 = [r for r in rows if r["years"] == 10]
            base = [r for r in rows if abs(r["strategy_gross_return"] - round(g[1], 5)) < 1e-9]
            bfin = r10[0]["benchmark_final_czk"]
            print(f"  {acc:>9,}  {v}  {g[0]:6.2%} {g[1]:6.2%} {g[2]:6.2%}   "
                  + " / ".join(f"{r['active_final_czk']:>10,.0f}" for r in r10)
                  + f"   {bfin:>10,.0f}   "
                  + ", ".join(f"{r['active_net_cagr']:.1%}/{r['benchmark_net_cagr']:.1%}" for r in base))
