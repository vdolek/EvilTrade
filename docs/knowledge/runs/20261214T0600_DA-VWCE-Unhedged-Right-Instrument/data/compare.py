"""Run 20261214T0600: all-world UCITS ETF comparison for a CZK holder at Trading 212.

All inputs are typed in from primary sources opened on 2026-12-14 (see sources.md):
TER from KID / factsheet / product page, realised tracking difference (fund net minus its
index, annualised) from the issuer's own performance table, XLM (Xetra Liquidity Measure,
bps per round trip of EUR 100 000, mean Jan-Oct 2026) from Deutsche Boerse monthly files
(xlm_2026.txt). Own calculation; evidence type `own`.
Usage: python3 compare.py
"""
FUNDS = [
    # name, TER %, realised TD % p.a. (fund minus index; None = not published), TD basis, XLM bps RT, Xetra AuM EUR m (Oct 2026)
    ("VWCE Vanguard FTSE All-World Acc",      0.14, 0.00, "5y to 31 Oct 2026: 10.10 vs 10.10", 2.74, 55790),
    ("WEBN Amundi Prime All Country World Acc", 0.07, None, "acc factsheet shows no index row; dist class: 2025 +0.01, since 21 Feb 2024 +0.36 cumulative", 6.22, 3392),
    ("SPYY SPDR MSCI ACWI Acc",               0.12, 0.07, "5y to 30 Sep 2026: 10.17 vs 10.10 (10y -0.07)", 4.81, 18295),
    ("SPYI SPDR MSCI ACWI IMI Acc",           0.17, 0.20, "5y to 30 Sep 2026: 9.86 vs 9.66 (10y -0.13)", 5.94, 8392),
    ("IUSQ iShares MSCI ACWI Acc",            0.20, -0.07, "mean of calendar 2016-2025 differences", 3.77, 31497),
    ("FWIA Invesco FTSE All-World Acc",       0.15, None, "not checked", 6.74, 4254),
]

def value_after(years, amount, drag_pct, half_spread_pct, gross=0.07):
    v = amount * (1 - half_spread_pct / 100)
    for _ in range(years):
        v *= (1 + gross) * (1 - drag_pct / 100)
    return v * (1 - half_spread_pct / 100)

print("Expected yearly drag versus own index: base = -TD where published, else TER; pessimistic = TER (+0.05 Amundi transaction costs)")
print("Half spread per side for a small order assumed = XLM/2 (XLM is for EUR 100 000, so this is conservative)\n")
ref = None
for horizon in (1, 3, 10):
    for amount in (2000, 5000, 50000, 100000):
        line = []
        for name, ter, td, basis, xlm, aum in FUNDS:
            base_drag = -td if td is not None else ter
            v = value_after(horizon, amount, base_drag, xlm / 200)
            if name.startswith("VWCE"):
                ref = v
            line.append((name.split()[0], v))
        print(f"{horizon:>2} y, {amount:>6} CZK: " + "; ".join(f"{n} {v - line[0][1]:+.0f}" for n, v in line) + f"   (VWCE final {line[0][1]:.0f}, others shown as CZK difference)")
print()
print("Pessimistic case for the cheaper funds (drag = TER, Amundi TER + 0.05 transaction costs), VWCE at its realised TD 0:")
for amount in (50000, 100000):
    vw = value_after(10, amount, 0.0, 2.74 / 200)
    am = value_after(10, amount, 0.12, 6.22 / 200)
    sp = value_after(10, amount, 0.12, 4.81 / 200)
    print(f"10 y, {amount} CZK: Amundi {am - vw:+.0f} CZK, SPYY {sp - vw:+.0f} CZK versus VWCE")
print()
print("Optimistic case for Amundi (drag = 0.07 TER and VWCE drag = its 0.14 OCF):")
for amount in (50000, 100000):
    vw = value_after(10, amount, 0.14, 2.74 / 200)
    am = value_after(10, amount, 0.07, 6.22 / 200)
    print(f"10 y, {amount} CZK: Amundi {am - vw:+.0f} CZK versus VWCE")
print()
# index noise: MSCI ACWI IMI vs MSCI ACWI (net USD, to 30 Nov 2026) and Solactive GBS GM L&M vs MSCI ACWI 2025
print("Index-level differences (net, USD): ACWI IMI minus ACWI 10y 11.64-11.95 = %.2f, 5y 9.59-9.95 = %.2f, 3y 17.28-17.52 = %.2f pts a year" % (11.64-11.95, 9.59-9.95, 17.28-17.52))
print("Calendar 2025: Solactive GBS GM L&M net (Amundi dist factsheet) 22.78, MSCI ACWI net 22.34, MSCI ACWI IMI net 22.06 -> spread of index returns %.2f pts in one year" % (22.78-22.06))
print()
# distributing vs accumulating: dividend yield 1.66 % (MSCI ACWI, 30 Nov 2026) taxed at 15 % (ZDP s. 8(1)(a), s. 16a)
dy = 1.66; t = 0.15
print("Distributing class: yearly tax drag about %.2f pts (dividend yield %.2f %% x 15 %%), before the deferral effect and filing work" % (dy * t, dy))
