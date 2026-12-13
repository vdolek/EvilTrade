"""Share of a VWCE holding that is fractional, by account size (own calculation).

Inputs (stated, not fitted):
- VWCE price EUR 165.00: largest late Xetra order-book trade on 2026-12-11,
  reviewed run 20261212T1800 (data/vwce_close_check.txt).
- EUR/CZK 24.495: ECB reference rate 2026-12-11
  (https://data-api.ecb.europa.eu/service/data/EXR/D.CZK.EUR.SP00.A).
- Account sizes: BENCHMARK.md standard sizes.
Assumes the whole account is in VWCE and bought as one block (worst case for the
fraction is a holding just below the next whole unit, shown as "max fraction share").
"""
PRICE_EUR, EURCZK = 165.00, 24.495
unit_czk = PRICE_EUR * EURCZK
print(f"VWCE unit = {unit_czk:,.0f} CZK")
print(f"{'account':>8} {'units':>7} {'whole':>5} {'fraction CZK':>12} {'fraction %':>10} {'max fraction % (any size near this)':>36}")
for acc in (2000, 5000, 50000, 100000):
    units = acc / unit_czk
    whole = int(units)
    frac_czk = (units - whole) * unit_czk
    max_share = min(1.0, unit_czk / acc)  # just below one more whole unit
    print(f"{acc:>8} {units:>7.2f} {whole:>5} {frac_czk:>12,.0f} {100*frac_czk/acc:>9.1f}% {100*max_share:>35.1f}%")
