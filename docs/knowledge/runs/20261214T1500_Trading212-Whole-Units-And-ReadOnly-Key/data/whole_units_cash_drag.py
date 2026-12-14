"""Cash drag of buying whole VWCE units by hand instead of monthly AutoInvest fractions.

Own calculation (PROTOCOL 4.3 'own'). Inputs:
- unit price P = 4 042 CZK (run 20261213T0900, reviewed: EUR 165.00 x 24.495), held constant in real
  terms (price grows with the equity return, contributions grow equally -> ratio fixed; simplification)
- equity expected return 7 % a year (BENCHMARK.md central scenario), cash return 0 % or 2 %
  (assumption: whether Trading 212 pays interest on free CZK cash was not checked in this run)
- costs per buy identical in both routes (0.15 % FX, no commission; help centre 11471996799517),
  so only the time money sits uninvested differs.
Route A: invest each monthly contribution at once (AutoInvest, fractions).
Route B: each month add the contribution to cash and buy floor(cash / P) whole units.
"""
import math

P = 4042.0
YEARS = 10
def run(monthly, start, r_eq, r_cash):
    me = (1 + r_eq) ** (1 / 12) - 1
    mc = (1 + r_cash) ** (1 / 12) - 1
    # Route A
    a = start
    for _ in range(12 * YEARS):
        a = a * (1 + me) + monthly
    # Route B: start capital also bought in whole units
    units_val = math.floor(start / P) * P
    cash = start - units_val
    price = P
    idle = []
    for _ in range(12 * YEARS):
        units_val *= (1 + me)
        price *= (1 + me)
        cash = cash * (1 + mc) + monthly
        n = math.floor(cash / price)
        units_val += n * price
        cash -= n * price
        idle.append(cash)
    b = units_val + cash
    return a, b, sum(idle) / len(idle)

print("start  monthly  r_cash  A_final  B_final  diff_CZK  diff_%_of_A  avg_idle_cash  approx_drag_pp_per_year")
for start in (5000, 50000, 100000):
    for monthly in (1000, 2000, 5000):
        for rc in (0.0, 0.02):
            a, b, idle = run(monthly, start, 0.07, rc)
            drag = (1 - (b / a)) * 100 / YEARS
            print(f"{start:6d} {monthly:7d} {rc:6.2f} {a:9.0f} {b:9.0f} {a-b:8.0f} {100*(a-b)/a:10.2f} {idle:12.0f} {drag:10.3f}")
