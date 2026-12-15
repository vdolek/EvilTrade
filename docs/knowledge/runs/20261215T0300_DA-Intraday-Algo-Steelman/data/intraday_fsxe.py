"""Own calculation, run 20261215T0300. Intraday (last half-hour) index-futures rule on one
Eurex Micro-EURO STOXX 50 contract (FSXE) for a Czech natural person at IBKR Ireland.
Inputs (sources in README): FSXE EUR 1 per index point, tick 0.5 (Eurex spec); IBKR fixed
EUR 0.40 per contract per side (IBKR Ireland futures Europe page); SX5E 6075.15 on
14.12.2026 (STOXX); EUR/CZK 24.510 (CNB fixing 14.12.2026); Eurex Core L1 fee waived (IBKR).
Gross edge per daily round trip: Baltussen et al. (2021) Table 6 Panel A, equity index
futures 1974-2020 before costs: 4.21 %/yr (first half-hour signal) and 6.86 %/yr (return
until 30 min before close), divided by 252 days; post-publication haircut 58 % (McLean and
Pontiff 2016). Tax 15 % on a positive yearly net, no loss carry-forward, no exemption."""
EUR, SX = 24.510, 6075.15
notional = SX * 1 * EUR
tick_bps = 0.5 / SX * 1e4
fee_bps_rt = 2 * 0.40 / SX * 1e4
cost = {"base (1 tick)": fee_bps_rt + tick_bps, "pessimistic (2 ticks)": fee_bps_rt + 2 * tick_bps}
edges = {
    "rONFH in-sample": 4.21 / 252 * 100,
    "rROD in-sample": 6.86 / 252 * 100,
    "rONFH post-publication (x0.42)": 4.21 / 252 * 100 * 0.42,
    "rROD post-publication (x0.42)": 6.86 / 252 * 100 * 0.42,
    "disappeared (Rosa 2022 OOS)": 0.0,
}
print(f"FSXE notional {notional:,.0f} CZK; tick {tick_bps:.2f} bps; fee per round trip {fee_bps_rt:.2f} bps")
for k, v in cost.items():
    print(f"round-trip cost {k}: {v:.2f} bps of notional")
print()
print("Overlay on top of buy and hold (account holds the ETF; futures add 250 round trips a year):")
print("edge bps/rt | cost case | account | fraction | overlay net CZK/yr after tax | as % of account")
for ek, e in edges.items():
    for ck, c in cost.items():
        for acc in (50_000, 100_000):
            gross = 250 * (e - c) / 1e4 * notional
            net = gross * (0.85 if gross > 0 else 1.0)
            print(f"{ek:32s} {e:5.2f} | {ck:22s} | {acc:7d} | {notional/acc:4.2f} | {net:9,.0f} | {net/acc*100:6.2f} %")
print()
print("Standalone gross yearly return for --project (edge x 252 x fraction), and vol (3.95 % x fraction):")
for acc in (50_000, 100_000):
    f = notional / acc
    print(acc, {k: round(v / 1e4 * 252 * f * 100, 2) for k, v in edges.items()}, "vol", round(3.95 * f, 1))
print()
print("Account needed for 1x notional:", round(notional), "CZK; for 0.5x:", round(2 * notional))
