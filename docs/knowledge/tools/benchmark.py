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
    python3 benchmark.py --project --strategy-returns -0.02 0.03 0.08 --round-trips 50 \
        --horizons 1 3 5 10 --accounts 3000 20000 --volatility 0.20   # return over time
    python3 benchmark.py --selftest
    # futures account (Q-128, U-21): --strategy-returns are then INDEX total returns, and the
    # gross return per account size = exposure x (index - rf - spread) + the cash yield the
    # broker pays (futures_account.FuturesCashModel: flat / ibkr / split)
    python3 benchmark.py --project --futures-exposure 1.0 --contract-czk 147172 \
        --cash-model split --strategy-returns 0.04 0.07 0.10 --round-trips 4 \
        --active-small-sales-exemption 0 --accounts 250000 500000 1000000
"""

import argparse
import json
import random
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "backtest"))
import futures_account as fa  # noqa: E402  (standard library only)

ACCOUNT_SIZES_CZK = [2_000, 5_000, 50_000, 100_000, 250_000, 500_000, 1_000_000]  # 250k+ added 2026-12-15 (user)
GRID_BENCHMARK_RETURNS = [0.0, 0.04, 0.07, 0.10]  # scenarios, not forecasts
GRID_VOLATILITY = 0.20  # yearly volatility of the active strategy in the grid's volatile check


@dataclass
class Params:
    # Market scenario (not a forecast).
    benchmark_gross_return: float = 0.07  # per year, before fund costs
    ter: float = 0.0014                   # fund cost per year (benchmark only)
    # Costs per trade side (one buy or one sell).
    fee_fixed: float = 0.0                # CZK per order
    fee_pct: float = 0.0                  # share of order value
    half_spread_pct: float = 0.0002       # half of the bid-ask spread, share of order value
                                          # (review 2026-12-11, run 20261211T1500: base 0.02 %,
                                          # pessimistic 0.05 % for smaller ETFs or open/close)
    trade_fx_pct: float = 0.0             # FX cost per trade side, if every trade converts
    # Costs per trade side of the benchmark ETF (separate from the strategy's, user decision
    # 2026-12-11). Verified: VWCE at Trading 212 in EUR; Xetra Liquidity Measure for VWCE
    # 2.14 to 3.58 bps per round trip in 2026, i.e. about 0.01 % per side (run 20261211T1500).
    bench_fee_fixed: float = 0.0          # CZK per order
    bench_fee_pct: float = 0.0            # share of order value
    bench_half_spread_pct: float = 0.0001 # half of the bid-ask spread
    bench_trade_fx_pct: float = 0.0       # FX cost per trade side
    # Fixed yearly costs of running the active strategy (server, market data, subscriptions),
    # in CZK, charged at the end of each year. 0 = none; see BENCHMARK.md for typical values.
    fixed_cost_yearly: float = 0.0
    # FX cost when money enters and leaves the account currency.
    fx_pct: float = 0.0015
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


def _bench_side_cost(value: float, p: Params) -> float:
    """Cost of one benchmark order of the given value."""
    return p.bench_fee_fixed + value * (p.bench_fee_pct + p.bench_half_spread_pct
                                        + p.bench_trade_fx_pct)


def buy_and_hold(initial: float, years: int, p: Params) -> dict:
    """Buy once, hold, sell everything at the end, convert back."""
    invested = initial * (1 - p.fx_pct)
    value = invested - _bench_side_cost(invested, p)
    for _ in range(years):
        value *= (1 + p.benchmark_gross_return) * (1 - p.ter)
    proceeds = value - _bench_side_cost(value, p)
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
        costs += p.fixed_cost_yearly
        value = start * (1 + r) - costs
        gross_sales = round_trips * position
        # with no exemption (derivatives) the yearly result is taxed even without round trips
        # (fixed 2026-12-18, run 20261218T0300: 0 round trips used to count as exempt)
        exempt = p.active_small_sales_exemption > 0 and gross_sales <= p.active_small_sales_exemption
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


def projection(accounts: list, horizons: list, strategy_returns: list, round_trips_list: list,
               p: Params, position_fraction: float = 1.0, volatility: float = 0.0,
               simulations: int = 1000, seed: int = 1) -> list:
    """Return over time: final value of the active strategy and of the benchmark, after all
    costs and tax, for each starting account size, horizon and assumed gross return.

    `strategy_returns` are assumed gross yearly returns before costs (for example the
    pessimistic, base and optimistic estimates in BENCHMARK.md), not forecasts. With
    `volatility` > 0 the yearly returns are normal(mean, volatility) and the rows add the
    10th, 50th and 90th percentile of the final value and the share of paths that end above
    the benchmark.
    """
    rows = []
    for size in accounts:
        for years in horizons:
            bh = buy_and_hold(size, years, p)
            rng = random.Random(seed)
            shocks = ([[rng.gauss(0.0, 1.0) for _ in range(years)]
                       for _ in range(simulations)] if volatility > 0 else [])
            for gr in strategy_returns:
                for n in round_trips_list:
                    act = active(size, years, gr, n, p, position_fraction)
                    row = {
                        "account_czk": size,
                        "years": years,
                        "strategy_gross_return": gr,
                        "round_trips_per_year": n,
                        "active_final_czk": round(act["final"], 2),
                        "active_net_cagr": round(_cagr(act["final"], size, years), 4),
                        "active_costs_czk": round(act["costs"], 2),
                        "active_tax_czk": round(act["tax"], 2),
                        "benchmark_final_czk": round(bh["final"], 2),
                        "benchmark_net_cagr": round(_cagr(bh["final"], size, years), 4),
                        "active_minus_benchmark_czk": round(act["final"] - bh["final"], 2),
                        "volatility": volatility,
                    }
                    if volatility > 0:
                        finals = sorted(
                            active(size, years, [max(gr + volatility * x, -0.99) for x in z],
                                   n, p, position_fraction)["final"] for z in shocks)
                        k = len(finals)
                        row.update({
                            "active_final_p10_czk": round(finals[int(0.1 * (k - 1))], 2),
                            "active_final_p50_czk": round(finals[int(0.5 * (k - 1))], 2),
                            "active_final_p90_czk": round(finals[int(0.9 * (k - 1))], 2),
                            "share_paths_above_benchmark": round(
                                sum(f > bh["final"] for f in finals) / k, 3),
                        })
                    rows.append(row)
    return rows


def futures_gross_returns(account: float, index_returns: list, target_exposure: float,
                          cash: "fa.FuturesCashModel", rf: float, financing_spread: float = 0.0,
                          contract_czk: float = 0.0, overlay_excess: float = 0.0) -> tuple:
    """Gross yearly returns of a futures account for each assumed index total return
    (Q-128, user approval U-21): exposure x (index - rf - spread) + overlay + cash yield.
    With `contract_czk` the exposure is rounded down to whole contracts for this account.
    Returns (list of gross returns, exposure used)."""
    exp = (fa.whole_contract_exposure(account, target_exposure, contract_czk)
           if contract_czk else target_exposure)
    return ([fa.futures_gross_return(account, r, exp, rf, cash, financing_spread, overlay_excess)
             for r in index_returns], exp)


def _cagr(final: float, initial: float, years: int) -> float:
    return (final / initial) ** (1 / years) - 1 if final > 0 else -1.0


def table(years: int, round_trips_list: list, p: Params, position_fraction: float,
          volatility: float = 0.0, simulations: int = 1000, accounts: list = None) -> list:
    rows = []
    for size in accounts or ACCOUNT_SIZES_CZK:
        bh = buy_and_hold(size, years, p)
        for n in round_trips_list:
            be = break_even_gross_return(size, years, n, p, position_fraction)
            cost_drag = (n * 2 * _side_cost(size * position_fraction, p)
                         + p.fixed_cost_yearly) / size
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
                  tax_rate=0, bench_half_spread_pct=0)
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
    # Projection: a strategy with the break-even gross return ends level with the benchmark,
    # and a higher return ends above it.
    be = break_even_gross_return(5_000, 3, 50, p)
    rows = projection([5_000], [3], [be, be + 0.05], [50], p)
    assert abs(rows[0]["active_minus_benchmark_czk"]) < 0.05, rows[0]
    assert rows[1]["active_minus_benchmark_czk"] > 0, rows[1]
    vol = projection([5_000], [3], [0.05], [12], p, volatility=0.2, simulations=200)[0]
    assert (vol["active_final_p10_czk"] <= vol["active_final_p50_czk"]
            <= vol["active_final_p90_czk"]), vol
    # Strategy costs do not change the benchmark; fixed yearly costs hurt small accounts more.
    assert (buy_and_hold(5_000, 1, Params(half_spread_pct=0.01))["final"]
            == buy_and_hold(5_000, 1, p)["final"])
    fc = Params(fixed_cost_yearly=1_000)
    assert (break_even_gross_return(2_000, 1, 12, fc) - break_even_gross_return(2_000, 1, 12, p)
            > break_even_gross_return(100_000, 1, 12, fc)
            - break_even_gross_return(100_000, 1, 12, p))
    # Futures cash model (Q-128) reproduces run 20261217T1200 (cash_model.txt): EURCZK 24.520,
    # USDCZK 22.904, IBKR EUR 2.074 % (BM 2.574), ESTR 2.443, FSXE 6008.30, margin 579.146.
    cm = dict(account_per_eur=24.520, usd_per_eur=24.520 / 22.904,
              margin_rate=579.146 / 6008.30, bm_over_rf=0.02574 - 0.02443)
    for acc, n, a_exp, b10 in ((250_000, 1, 0.0000, 0.0210), (500_000, 3, 0.0019, 0.0198),
                               (1_000_000, 6, 0.0061, 0.0199)):
        e = n * 6008.30 * 24.520 / acc
        a = fa.FuturesCashModel("ibkr", **cm).yearly_yield(acc, e, 0.02443)
        b = fa.FuturesCashModel("split", buffer=0.10, **cm).yearly_yield(acc, e, 0.02443)
        assert abs(a - a_exp) < 0.0002 and abs(b - b10) < 0.0002, (acc, a, b)
    g, _ = futures_gross_returns(250_000, [0.07], 0.59, fa.FuturesCashModel("ibkr", **cm), 0.02443)
    assert abs(g[0] - 0.02689) < 0.0001, g
    flat = fa.FuturesCashModel("flat")
    g, _ = futures_gross_returns(500_000, [0.07], 1.0, flat, 0.02443)
    assert abs(g[0] - 0.07) < 1e-12, g   # flat cash at rf, no spread: the index return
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
                    help=("standard scenario grid: benchmark returns %s, 1 and 3 years, "
                         "deterministic and volatility %.0f%%" % (
                             ", ".join("%.0f%%" % (r * 100) for r in GRID_BENCHMARK_RETURNS),
                             GRID_VOLATILITY * 100)).replace("%", "%%"))
    ap.add_argument("--accounts", type=float, nargs="+", default=ACCOUNT_SIZES_CZK,
                    help="starting account sizes in CZK (default: the standard sizes)")
    ap.add_argument("--project", action="store_true",
                    help="return over time: final value and net CAGR of the strategy and the "
                         "benchmark for each account size, horizon and --strategy-returns")
    ap.add_argument("--strategy-returns", type=float, nargs="+", default=[0.0, 0.04, 0.08],
                    help="assumed gross yearly returns of the strategy for --project")
    ap.add_argument("--horizons", type=int, nargs="+", default=[1, 3, 5, 10],
                    help="horizons in years for --project")
    ap.add_argument("--futures-exposure", type=float, default=None,
                    help="futures account (Q-128): --strategy-returns become index total "
                         "returns; gross per account = exposure x (index - rf - spread) + cash yield")
    ap.add_argument("--cash-model", choices=("flat", "ibkr", "split"), default="split")
    ap.add_argument("--rf", type=float, default=fa.ESTR, help="overnight rate (ESTR) per year")
    ap.add_argument("--financing-spread", type=float, default=0.0,
                    help="financing priced into the future above rf, per year (Q-149)")
    ap.add_argument("--overlay-excess", type=float, default=0.0,
                    help="extra yearly return of the futures account, share of equity")
    ap.add_argument("--contract-czk", type=float, default=0.0,
                    help="value of one contract in CZK; rounds exposure down to whole contracts")
    ap.add_argument("--margin-rate", type=float, default=fa.FSXE_INITIAL_MARGIN / fa.FSXE_POINTS)
    ap.add_argument("--buffer", type=float, default=0.10, help="split: cash buffer, share of notional")
    ap.add_argument("--eur-czk", type=float, default=fa.EURCZK)
    ap.add_argument("--usd-per-eur", type=float, default=fa.EURUSD)
    ap.add_argument("--bm-over-rf", type=float, default=fa.IBKR_EUR_BM - fa.ESTR)
    ap.add_argument("--match-benchmark", action="store_true",
                    help="futures mode: the benchmark earns the same index return as each row "
                         "(otherwise --benchmark-gross-return for every row, as runs before 2026-12-18)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        return
    p = Params(**{name: getattr(a, name) for name in asdict(d)})
    if a.project and a.futures_exposure is not None:
        cash = fa.FuturesCashModel(a.cash_model, account_per_eur=a.eur_czk,
                                   usd_per_eur=a.usd_per_eur, margin_rate=a.margin_rate,
                                   buffer=a.buffer, bm_over_rf=a.bm_over_rf)
        rows = []
        for acc in a.accounts:
            gross, exp = futures_gross_returns(acc, a.strategy_returns, a.futures_exposure, cash,
                                               a.rf, a.financing_spread, a.contract_czk,
                                               a.overlay_excess)
            # --position-fraction counts per unit of notional: traded value = fraction x exposure
            for idx_r, g in zip(a.strategy_returns, gross):
                q = (Params(**{**asdict(p), "benchmark_gross_return": idx_r})
                     if a.match_benchmark else p)
                sub = projection([acc], a.horizons, [g], a.round_trips, q,
                                 a.position_fraction * abs(exp), a.volatility, a.simulations)
                for r in sub:
                    r["futures_exposure"] = round(exp, 4)
                    r["index_return"] = idx_r
                rows += sub
        if not a.json:
            print("Futures account:", {"exposure_target": a.futures_exposure,
                                       "cash_model": a.cash_model, "rf": a.rf,
                                       "financing_spread": a.financing_spread,
                                       "overlay_excess": a.overlay_excess,
                                       "contract_czk": a.contract_czk, "margin_rate": a.margin_rate,
                                       "buffer": a.buffer, "eur_czk": a.eur_czk,
                                       "usd_per_eur": a.usd_per_eur, "bm_over_rf": a.bm_over_rf,
                                       "match_benchmark": a.match_benchmark})
            print("gross/yr below = per-account gross from the index return (index return, exposure)")
    elif a.project:
        rows = projection(a.accounts, a.horizons, a.strategy_returns, a.round_trips, p,
                          a.position_fraction, a.volatility, a.simulations)
    if a.project:
        if a.json:
            json.dump({"params": asdict(p), "rows": rows}, sys.stdout, indent=2)
            print()
            return
        print("\nParameters:", asdict(p))
        head = ("account", "years", "gross/yr", "trips/yr", "active final", "active CAGR",
                "bench final", "bench CAGR", "active-bench")
        fmt = "{:>9} {:>6} {:>9} {:>9} {:>13} {:>12} {:>12} {:>11} {:>13}"
        if a.volatility:
            head += ("p10", "p50", "p90", "P(>bench)")
            fmt += " {:>11} {:>11} {:>11} {:>10}"
        print(fmt.format(*head))
        for r in rows:
            vals = ["%.0f" % r["account_czk"], r["years"], "%.1f%%" % (r["strategy_gross_return"] * 100),
                    r["round_trips_per_year"], "%.0f" % r["active_final_czk"],
                    "%.2f%%" % (r["active_net_cagr"] * 100), "%.0f" % r["benchmark_final_czk"],
                    "%.2f%%" % (r["benchmark_net_cagr"] * 100),
                    "%.0f" % r["active_minus_benchmark_czk"]]
            if a.volatility:
                vals += ["%.0f" % r["active_final_p10_czk"], "%.0f" % r["active_final_p50_czk"],
                         "%.0f" % r["active_final_p90_czk"],
                         "%.0f%%" % (r["share_paths_above_benchmark"] * 100)]
            if "index_return" in r:
                vals[2] += " (idx %.1f%%, %.2fx)" % (r["index_return"] * 100, r["futures_exposure"])
            print(fmt.format(*vals))
        return
    if a.grid:
        runs = []
        for ret in GRID_BENCHMARK_RETURNS:
            for years in (1, 3):
                q = Params(**{**asdict(p), "benchmark_gross_return": ret})
                runs.append((q, years, table(years, a.round_trips, q, a.position_fraction,
                                             GRID_VOLATILITY, a.simulations, a.accounts)))
    else:
        runs = [(p, a.years, table(a.years, a.round_trips, p, a.position_fraction,
                                   a.volatility, a.simulations, a.accounts))]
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
