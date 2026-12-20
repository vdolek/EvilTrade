"""Own calculation (evidence type `own`, low): how much Czech tax a monthly-DCA ETF holder pays
on a sale under three lot-matching readings of the 3-year time test (ZDP s. 4(1)(u)).

FIFO      : oldest units sold first (KS Ostrava 25 Af 16/2025 reasoning for real estate shares).
QTY_AVG   : every sold unit is a pro-rata mix of all lots by quantity (weighted-average reading).
COST_RATIO: GFR position in KV KDP 558B/29.01.20 for company shares (s. 4(1)(s)): proceeds and
            expenses split in the ratio of acquisition cost of the 'exempt' and 'non-exempt' parts.
Assumptions (stated, not sourced): 5 000 CZK a month, gross 7 % a year less TER 0.14 % (VWCE,
BENCHMARK.md), deterministic monthly compounding, no fees, 15 % tax, gain taxed only if > 0,
no 100 000 CZK limit (user U-14), no other s. 10 income in the year.
"""
MONTHLY = 5000.0
R = (1.07 * (1 - 0.0014)) ** (1 / 12) - 1
TAX = 0.15

def lots(years):
    n = years * 12
    out = []  # (age_months, cost, units) with price path p_t = (1+R)^t
    for t in range(n):
        price = (1 + R) ** t
        out.append((n - t, MONTHLY, MONTHLY / price))
    p_now = (1 + R) ** n
    return out, p_now

def tax(years, frac):
    L, p = lots(years)
    units_total = sum(u for _, _, u in L)
    sell_units = frac * units_total
    proceeds = sell_units * p
    old = [(a, c, u) for a, c, u in L if a > 36]
    young = [(a, c, u) for a, c, u in L if a <= 36]
    # FIFO
    rem, tax_fifo = sell_units, 0.0
    for a, c, u in sorted(L, key=lambda x: -x[0]):
        if rem <= 0: break
        take = min(u, rem); rem -= take
        if a <= 36:
            tax_fifo += max(0.0, take * p - c * take / u) * TAX
    # quantity-weighted average
    uy = sum(u for _, _, u in young); cy = sum(c for _, c, _ in young)
    share_y_qty = uy / units_total
    tax_qty = max(0.0, proceeds * share_y_qty - frac * cy) * TAX
    # cost ratio (GFR 558B)
    ctot = sum(c for _, c, _ in L)
    share_y_cost = cy / ctot
    tax_cost = max(0.0, proceeds * share_y_cost - frac * cy) * TAX
    return proceeds, tax_fifo, tax_qty, tax_cost

print("years sold_frac proceeds_CZK tax_FIFO tax_QTY_AVG tax_COST_RATIO (CZK; % of proceeds)")
for y in (5, 10, 15, 20):
    for f in (0.2, 0.5, 1.0):
        pr, a, b, c = tax(y, f)
        print(f"{y:>5} {f:>4.1f} {pr:>12,.0f} {a:>9,.0f} ({a/pr:5.2%}) {b:>9,.0f} ({b/pr:5.2%}) {c:>9,.0f} ({c/pr:5.2%})")
