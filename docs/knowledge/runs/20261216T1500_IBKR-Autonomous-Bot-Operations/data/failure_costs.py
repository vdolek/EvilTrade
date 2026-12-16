"""Own illustrative calculations (evidence type `own`, low) for run 20261216T1500.

Inputs:
- CME L1 non-professional USD 1.55/month and Eurex Core L1 fee waived: run 20261215T1200 (reviewed), KF 3.
- CNB USD 22.789 CZK (14 Dec 2026): same run, source [16] there.
- FSXE notional about 149 000 CZK: same run, KF 13.
Nothing here is a market estimate; the move sizes are round illustrative numbers.
"""
USD_CZK = 22.789
ACCOUNTS = [250_000, 500_000, 1_000_000]

print("1) Market data subscription cost per year (non-professional, L1)")
for name, usd_m in [("Eurex Core L1 (fee waived)", 0.0), ("CME L1", 1.55), ("CME L1 + OPRA L1", 1.55 + 1.50)]:
    czk = usd_m * 12 * USD_CZK
    print(f"   {name:28s} {czk:8.1f} CZK/yr  " + "  ".join(f"{czk / a * 100:.3f}% of {a:,}" for a in ACCOUNTS))

print("\n2) Contracts needed for a 1x position in FSXE (notional ~149 000 CZK)")
for a in ACCOUNTS:
    print(f"   account {a:>9,} CZK -> {a / 149_000:.1f} contracts (round down to stay <= 1x: {int(a // 149_000)})")

print("\n3) Duplicate-order failure: a 1x book accidentally doubled to 2x for one adverse move")
for move in [0.02, 0.05, 0.10]:
    print(f"   adverse move {move:.0%}: extra loss {move:.0%} of equity (total {2 * move:.0%} instead of {move:.0%})")

print("\n4) Drawdown stop checked only at discrete times: realised drawdown can overshoot 20 %")
for gap in [0.03, 0.05, 0.10]:
    # equity at 81 % of peak (just above the stop), then a gap down of `gap` at 1x
    eq = 0.81 * (1 - gap)
    print(f"   at 81 % of peak, gap of {gap:.0%} at 1x -> stop executes at {1 - eq:.1%} drawdown")
