#!/usr/bin/env python3
"""Standard cost model: an active strategy against the buy-and-hold benchmark.

Python standard library only. See ../BENCHMARK.md for the model and for the status of every
parameter. The default parameter values are PLACEHOLDERS, not research findings. A run that
uses this script must state which values it used and where they come from.

Examples:
    python3 benchmark.py
    python3 benchmark.py --years 1 --round-trips 12 50 250 --fee-fixed 25 --fee-pct 0
    python3 benchmark.py --json > result.json
    python3 benchmark.py --selftest
"""

import argparse
import json
import sys
from dataclasses import asdict, dataclass

ACCOUNT_SIZES_CZK = [2_000, 5_000, 50_000, 100_000]


@dataclass
class Params:
    # Market scenario (not a forecast).
    benchmark_gross_return: float = 0.07  # per year, before fund costs
    ter: float = 0.002                    # fund cost per year (benchmark only)
    # Costs per trade side (one buy or one sell).
    fee_fixed: float = 0.0                # CZK per order
    fee_pct: float = 0.001                # share of order value
    half_spread_pct: float = 0.0005       # half of the bid-ask spread, share of order value
    trade_fx_pct: float = 0.0             # FX cost per trade side, if every trade converts
    # FX cost when money enters and leaves the account currency.
    fx_pct: float = 0.0025
    # Czech personal income tax (provisional, see BENCHMARK.md).
    tax_rate: float = 0.15
    time_test_years: float = 3.0          # holding period after which a gain is exempt
    small_sales_exemption: float = 100_000.0  # gross sale proceeds per year that stay exempt


def _side_cost(value: float, p: Params) -> float:
    """Cost of one order of the given value."""
    return p.fee_fixed + value * (p.fee_pct + p.half_spread_pct + p.trade_fx_pct)


def buy_and_hold(initial: float, years: int, p: Params) -> dict:
    """Buy once, hold, sell everything at the end, convert back."""
    invested = initial * (1 - p.fx_pct)
    value = invested - _side_cost(invested, p)
    for _ in range(years):
        value *= (1 + p.benchmark_gross_return) * (1 - p.ter)
    proceeds = value - _side_cost(value, p)
    gain = proceeds - initial
    exempt = years >= p.time_test_years or proceeds <= p.small_sales_exemption
    tax = 0.0 if exempt else p.tax_rate * max(gain, 0.0)
    final = (proceeds - tax) * (1 - p.fx_pct)
    return {"final": final, "tax": tax, "tax_exempt": exempt}


def active(initial: float, years: int, gross_return: float, round_trips: int, p: Params,
           position_fraction: float = 1.0) -> dict:
    """Active strategy with a given gross return per year before costs.

    Simplifications: each round trip trades `position_fraction` of the start-of-year account
    value; tax is paid yearly on a positive net gain; losses are not carried forward; no
    financing costs and no leverage.
    """
    value = initial * (1 - p.fx_pct)
    total_cost = 0.0
    total_tax = 0.0
    for _ in range(years):
        start = value
        position = start * position_fraction
        costs = round_trips * 2 * _side_cost(position, p)
        value = start * (1 + gross_return) - costs
        gross_sales = round_trips * position
        exempt = gross_sales <= p.small_sales_exemption
        tax = 0.0 if exempt else p.tax_rate * max(value - start, 0.0)
        value -= tax
        total_cost += costs
        total_tax += tax
        if value <= 0:
            value = 0.0
            break
    final = value * (1 - p.fx_pct)
    return {"final": final, "costs": total_cost, "tax": total_tax}


def break_even_gross_return(initial: float, years: int, round_trips: int, p: Params,
                            position_fraction: float = 1.0) -> float:
    """Gross yearly return the active strategy needs to match the benchmark's final value."""
    target = buy_and_hold(initial, years, p)["final"]
    lo, hi = -0.99, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if active(initial, years, mid, round_trips, p, position_fraction)["final"] < target:
            lo = mid
        else:
            hi = mid
    return hi


def table(years: int, round_trips_list: list, p: Params, position_fraction: float) -> list:
    rows = []
    for size in ACCOUNT_SIZES_CZK:
        bh = buy_and_hold(size, years, p)
        for n in round_trips_list:
            be = break_even_gross_return(size, years, n, p, position_fraction)
            cost_drag = n * 2 * _side_cost(size * position_fraction, p) / size
            rows.append({
                "account_czk": size,
                "years": years,
                "round_trips_per_year": n,
                "benchmark_final_czk": round(bh["final"], 2),
                "benchmark_net_cagr": round((bh["final"] / size) ** (1 / years) - 1, 4),
                "active_cost_drag_first_year": round(cost_drag, 4),
                "active_break_even_gross_return": round(be, 4),
            })
    return rows


def selftest() -> None:
    free = Params(ter=0, fee_fixed=0, fee_pct=0, half_spread_pct=0, trade_fx_pct=0, fx_pct=0,
                  tax_rate=0)
    bh = buy_and_hold(1000, 2, free)
    assert abs(bh["final"] - 1000 * 1.07 ** 2) < 1e-6, bh
    # Without costs and tax the break-even return equals the benchmark return.
    be = break_even_gross_return(1000, 2, 50, free)
    assert abs(be - 0.07) < 1e-6, be
    # A fixed fee hurts a small account more than a large one.
    fixed = Params(fee_fixed=25)
    small = break_even_gross_return(2_000, 1, 12, fixed)
    large = break_even_gross_return(100_000, 1, 12, fixed)
    assert small > large, (small, large)
    # More trades need a higher gross return.
    p = Params()
    assert break_even_gross_return(5_000, 1, 250, p) > break_even_gross_return(5_000, 1, 12, p)
    print("selftest ok")


def main() -> None:
    d = Params()
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--years", type=int, default=1)
    ap.add_argument("--round-trips", type=int, nargs="+", default=[12, 50, 250, 1000],
                    help="round trips per year to tabulate")
    ap.add_argument("--position-fraction", type=float, default=1.0,
                    help="share of the account traded per round trip")
    for name, value in asdict(d).items():
        ap.add_argument("--" + name.replace("_", "-"), type=float, default=value)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        return
    p = Params(**{name: getattr(a, name) for name in asdict(d)})
    rows = table(a.years, a.round_trips, p, a.position_fraction)
    if a.json:
        json.dump({"params": asdict(p), "rows": rows}, sys.stdout, indent=2)
        print()
        return
    print("Parameters:", asdict(p))
    head = ("account", "trips/yr", "bench final", "bench CAGR", "cost drag", "break-even gross")
    print("{:>9} {:>9} {:>12} {:>11} {:>10} {:>17}".format(*head))
    for r in rows:
        print("{:>9} {:>9} {:>12.2f} {:>10.2%} {:>10.2%} {:>17.2%}".format(
            r["account_czk"], r["round_trips_per_year"], r["benchmark_final_czk"],
            r["benchmark_net_cagr"], r["active_cost_drag_first_year"],
            r["active_break_even_gross_return"]))


if __name__ == "__main__":
    main()
