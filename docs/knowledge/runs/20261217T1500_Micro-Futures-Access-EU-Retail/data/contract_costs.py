"""Run 20261217T1500: notional, contracts per account and cost per round trip of micro/nano index futures.
Inputs (all from sources opened in this run, see ../README.md and sources.md):
- Eurex indicative Prisma margins 17/12/2026 (long initial margin cash and rate) -> implied notional = cash / rate.
- Eurex contract specs: FSXE EUR 1 x index, tick 0.5 pt; FDXS EUR 1 x index, tick 1 pt.
- Eurex transaction fee A-accounts: FSXE EUR 0.08, FDXS EUR 0.12 per contract.
- IBKR Ireland: Micro DAX / Micro ESTX50 tiered EUR 0.25 (<=1,000 contracts a month); German regulatory ~EUR 0.01 (IBKR worked example).
- IBKR Ireland: E-micro / E-nano USD 0.25 (<=1,000); CME exchange fee recovery Micro E-Mini and E-Nano USD 0.35; regulatory USD 0.01.
- CNB fixing 17 Dec 2026: EUR 24.490, USD 22.868 CZK.
- MES/NES notional: CQG news, Aug 2026 (S&P 500 at 7,652.86), from run 20261215T1500 (reviewed) -- STALE, for scale only.
"""
EURCZK, USDCZK = 24.490, 22.868
contracts = {
    # name: (notional in ccy, ccy rate, per-side fee in ccy, tick value in ccy)
    "FSXE": (421.476037 / 0.070852, EURCZK, 0.25 + 0.08 + 0.01, 0.50),
    "FDXS": (1832.237588 / 0.073811, EURCZK, 0.25 + 0.12 + 0.01, 1.00),
    "MES (stale notional)": (38264.30, USDCZK, 0.25 + 0.35 + 0.01, 1.25),
    "NES (stale notional)": (3826.43, USDCZK, 0.25 + 0.35 + 0.01, 0.25),
}
accounts = [250_000, 500_000, 1_000_000]
print(f"{'contract':22s} {'notional':>10s} {'CZK':>10s} {'fee/side bps':>12s} {'1 tick bps':>10s} {'RT bps (fees+1 tick)':>20s}  contracts@<=1x (exposure) for " + ", ".join(map(str, accounts)))
for k, (n, fx, fee, tick) in contracts.items():
    czk = n * fx
    fee_bps = fee / n * 1e4
    tick_bps = tick / n * 1e4
    rt = 2 * fee_bps + tick_bps  # half-spread on each side = one tick per round trip
    per = []
    for a in accounts:
        c = int(a // czk)
        per.append(f"{c} ({c*czk/a:.2f}x)")
    print(f"{k:22s} {n:10.1f} {czk:10.0f} {fee_bps:12.3f} {tick_bps:10.3f} {rt:20.2f}  " + ", ".join(per))
    print(f"   benchmark.py: --fee-pct {fee/n:.3e} --half-spread-pct {tick/n/2:.3e}")
