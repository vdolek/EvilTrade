#!/usr/bin/env python3
"""Standard cost model: an active strategy against the buy-and-hold benchmark.

Python standard library only. See ../BENCHMARK.md for the model and for the status of every
parameter. The default parameter values are PLACEHOLDERS, not research findings. A run that
uses this script must state which values it used and where they come from.

Examples:
    python3 benchmark.py
    python3 benchmark.py --grid                    # standard scenario grid (PROTOCOL 6.6)
    python3 benchmark.py --active-small-sales-exemption 0   # derivatives / CFD strategy
    python3 benchmark.py --volatility 0.20         # break-even with volatile yearly returns
    python3 benchmark.py --years 1 --round-trips 12 50 250 --fee-fixed 25 --fee-pct 0
    python3 benchmark.py --json > result.json
    python3 benchmark.py --selftest
"""

import argparse
import json
import random
import sys
from dataclasses import asdict, dataclass

ACCOUNT_SIZES_CZK = [2_000, 5_000, 50_000, 100_000]
GRID_BENCHMARK_RETURNS = [0.0, 0.04, 0.07, 0.10]  # scenarios, not forecasts
GRID_VOLATILITY = 0.20  # yearly volatility of the active strategy in the grid's volatile check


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
    # Gross sale proceeds per year that stay exempt (CZ: 100 000 CZK for securities and,
    # separately, for crypto; 0 for derivatives and CFDs). The benchmark ETF is a security.
    small_sales_exemption: float = 100_000.0         # benchmark
    active_small_sales_exemption: float = 100_000.0  # active strategy; 0 for derivatives/CFDs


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


def active(initial: float, years: int, gross_return, round_trips: int, p: Params,
           position_fraction: float = 1.0) -> dict:
    """Active strategy with a given gross return per year before costs.

    `gross_return` is one number (the same every year) or a list with one return per year.
    Simplifications: each round trip trades `position_fraction` of the start-of-year account
    value; tax is paid yearly on a positive net gain; losses are not carried forward (as in
    Czech law for s. 10 income); no financing costs and no leverage.
    """
    returns = gross_return if isinstance(gross_return, list) else [gross_return] * years
    value = initial * (1 - p.fx_pct)
    total_cost = 0.0
    total_tax = 0.0
    for r in returns[:years]:
        start = value
        position = start * position_fraction
        costs = round_trips * 2 * _side_cost(position, p)
        value = start * (1 + r) - costs
        gross_sales = round_trips * position
        exempt = gross_sales <= p.active_small_sales_exemption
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


def break_even_volatile(initial: float, years: int, round_trips: int, p: Params,
                        volatility: float, simulations: int = 1000, seed: int = 1,
                        position_fraction: float = 1.0) -> float:
    """Mean gross yearly return needed so that the active strategy's AVERAGE final value
    matches the benchmark, when its yearly returns are normal(mean, volatility).

    Shows the cost of volatility under tax without loss carry-forward: a losing year pays no
    tax but its loss cannot offset a later gain. Common random numbers (fixed seed) make the
    result reproducible. The benchmark stays deterministic at the scenario return.
    """
    target = buy_and_hold(initial, years, p)["final"]
    rng = random.Random(seed)
    shocks = [[rng.gauss(0.0, 1.0) for _ in range(years)] for _ in range(simulations)]

    def mean_final(mu: float) -> float:
        total = 0.0
        for z in shocks:
            path = [max(mu + volatility * x, -0.99) for x in z]
            total += active(initial, years, path, round_trips, p, position_fraction)["final"]
        return total / simulations

    lo, hi = -0.99, 100.0
    for _ in range(45):
        mid = (lo + hi) / 2
        if mean_final(mid) < target:
            lo = mid
        else:
            hi = mid
    return hi


def table(years: int, round_trips_list: list, p: Params, position_fraction: float,
          volatility: float = 0.0, simulations: int = 1000) -> list:
    rows = []
    for size in ACCOUNT_SIZES_CZK:
        bh = buy_and_hold(size, years, p)
        for n in round_trips_list:
            be = break_even_gross_return(size, years, n, p, position_fraction)
            cost_drag = n * 2 * _side_cost(size * position_fraction, p) / size
            be_vol = (break_even_volatile(size, years, n, p, volatility, simulations,
                                          position_fraction=position_fraction)
                      if volatility > 0 else None)
            rows.append({
                "account_czk": size,
                "years": years,
                "round_trips_per_year": n,
                "benchmark_final_czk": round(bh["final"], 2),
                "benchmark_net_cagr": round((bh["final"] / size) ** (1 / years) - 1, 4),
                "active_cost_drag_first_year": round(cost_drag, 4),
                "active_break_even_gross_return": round(be, 4),
                # Gross return each round trip must earn, on the traded position, in basis
                # points. Comparable with per-trade edges reported in the literature.
                "break_even_bps_per_round_trip": (round(be / (n * position_fraction) * 1e4, 1)
                                                  if n > 0 else None),
                "volatility": volatility,
                "active_break_even_mean_return_volatile": (round(be_vol, 4)
                                                           if be_vol is not None else None),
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
    # A derivatives strategy (no exemption) needs more than a securities one on a small
    # account, and the benchmark keeps its own exemption.
    deriv = Params(active_small_sales_exemption=0)
    assert buy_and_hold(2_000, 1, deriv)["tax_exempt"]
    assert break_even_gross_return(2_000, 1, 12, deriv) > break_even_gross_return(2_000, 1, 12, p)
    # Zero volatility reproduces the deterministic break-even.
    assert abs(break_even_volatile(50_000, 3, 12, p, 0.0, 10)
               - break_even_gross_return(50_000, 3, 12, p)) < 1e-6
    # With tax and no loss carry-forward, volatility raises the break-even.
    taxed = Params(small_sales_exemption=0, active_small_sales_exemption=0)
    assert (break_even_volatile(50_000, 3, 12, taxed, 0.2, 300)
            > break_even_gross_return(50_000, 3, 12, taxed))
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
    ap.add_argument("--volatility", type=float, default=0.0,
                    help="yearly volatility of the active strategy's gross return; adds a "
                         "Monte Carlo break-even column (tax without loss carry-forward)")
    ap.add_argument("--simulations", type=int, default=1000)
    ap.add_argument("--grid", action="store_true",
                    help="standard scenario grid: benchmark returns %s, 1 and 3 years, "
                         "deterministic and volatility %.0f%%" % (
                             ", ".join("%.0f%%" % (r * 100) for r in GRID_BENCHMARK_RETURNS),
                             GRID_VOLATILITY * 100))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        return
    p = Params(**{name: getattr(a, name) for name in asdict(d)})
    if a.grid:
        runs = []
        for ret in GRID_BENCHMARK_RETURNS:
            for years in (1, 3):
                q = Params(**{**asdict(p), "benchmark_gross_return": ret})
                runs.append((q, years, table(years, a.round_trips, q, a.position_fraction,
                                             GRID_VOLATILITY, a.simulations)))
    else:
        runs = [(p, a.years, table(a.years, a.round_trips, p, a.position_fraction,
                                   a.volatility, a.simulations))]
    if a.json:
        json.dump([{"params": asdict(q), "years": y, "rows": rows} for q, y, rows in runs],
                  sys.stdout, indent=2)
        print()
        return
    for q, years, rows in runs:
        print("\nParameters:", asdict(q), "| years:", years)
        vol = rows[0]["volatility"] if rows else 0
        head = ("account", "trips/yr", "bench final", "bench CAGR", "cost drag",
                "break-even gross", "bps/round trip")
        if vol:
            head += ("b-e mean, vol %.0f%%" % (vol * 100),)
        print(("{:>9} {:>9} {:>12} {:>11} {:>10} {:>17} {:>15}" + (" {:>19}" if vol else ""))
              .format(*head))
        for r in rows:
            line = "{:>9} {:>9} {:>12.2f} {:>10.2%} {:>10.2%} {:>17.2%} {:>15}".format(
                r["account_czk"], r["round_trips_per_year"], r["benchmark_final_czk"],
                r["benchmark_net_cagr"], r["active_cost_drag_first_year"],
                r["active_break_even_gross_return"],
                "n/a" if r["break_even_bps_per_round_trip"] is None
                else r["break_even_bps_per_round_trip"])
            if vol:
                line += " {:>19.2%}".format(r["active_break_even_mean_return_volatile"])
            print(line)


if __name__ == "__main__":
    main()
