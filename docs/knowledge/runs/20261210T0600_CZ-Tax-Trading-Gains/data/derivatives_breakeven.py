"""Break-even for a derivatives/CFD strategy (no small-sales exemption) against an ETF benchmark
that keeps the securities exemption (100 000 CZK) and the 3-year time test.

Extends tools/benchmark.py without changing it (see tax_scenarios.txt, section D).
Run from the repository root: python3 docs/knowledge/runs/20261210T0600_CZ-Tax-Trading-Gains/data/derivatives_breakeven.py
"""
import dataclasses
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
import benchmark as b  # noqa: E402


def break_even(initial, years, trips, p_bench, p_active):
    target = b.buy_and_hold(initial, years, p_bench)["final"]
    lo, hi = -0.99, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if b.active(initial, years, mid, trips, p_active)["final"] < target:
            lo = mid
        else:
            hi = mid
    return hi


p_bench = b.Params()  # placeholders of BENCHMARK.md, exemption 100 000 CZK
p_deriv = dataclasses.replace(p_bench, small_sales_exemption=0.0)
print("Derivatives strategy (taxed every year) vs ETF benchmark (securities rules); other params = BENCHMARK.md placeholders")
for years in (1, 3):
    print(f"\nyears={years}")
    print("  account  trips/yr  break-even gross (securities strategy)  break-even gross (derivatives strategy)")
    for acc in (2000, 5000, 50000, 100000):
        for trips in (12, 50, 250):
            sec = break_even(acc, years, trips, p_bench, p_bench)
            der = break_even(acc, years, trips, p_bench, p_deriv)
            print(f"  {acc:>7}  {trips:>8}  {sec*100:>10.2f}%  {der*100:>10.2f}%")
