#!/usr/bin/env python3
"""Horizon viability: cost drag and break-even per horizon, cost set and account size.

Run from the repository root:
    python3 docs/knowledge/runs/20261210T1800_Horizon-Viability-Small-Account/data/horizon_calc.py

Writes horizon_grid_<set>.txt (full --grid output of tools/benchmark.py) and prints a summary
(7 % and 4 % scenarios, 1 and 3 years) plus the fixed yearly cost table.
Horizons are represented by round trips per year: position 12, swing 50, intraday 250
(one per trading day) and 1000 (four per day). Position fraction 1 (the whole account is
traded in every round trip).
All inputs and their sources are listed in the README of this run (Analysis 1).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "..", "..", "..", "tools", "benchmark.py")
EUR_CZK = 24.470   # CNB fixing 10.12.2026 #237
USD_CZK = 22.546   # CNB fixing 10.12.2026 #237
TRIPS = ["12", "50", "250", "1000"]
COMMON = ["--ter", "0.0014", "--tax-rate", "0.15", "--time-test-years", "3",
          "--small-sales-exemption", "100000"]

SETS = {
    # Trading 212 through its Public API with a CZK primary account: the API executes only
    # in the primary account currency, so every EUR trade converts at 0.15 %.
    "A_t212_api_czk": ["--fee-fixed", "0", "--fee-pct", "0", "--half-spread-pct", "0.0005",
                       "--trade-fx-pct", "0.0015", "--fx-pct", "0.0015",
                       "--active-small-sales-exemption", "100000"],
    # Same with the lower-bound spread of the most liquid Xetra ETFs (0.02 % per side).
    "A2_t212_api_czk_lowspread": ["--fee-fixed", "0", "--fee-pct", "0",
                                  "--half-spread-pct", "0.0002", "--trade-fx-pct", "0.0015",
                                  "--fx-pct", "0.0015", "--active-small-sales-exemption",
                                  "100000"],
    # Trading 212 where the account currency equals the instrument currency (EUR account,
    # EUR instrument): no FX per trade, 0.15 % once in and once out.
    "B_t212_eur": ["--fee-fixed", "0", "--fee-pct", "0", "--half-spread-pct", "0.0005",
                   "--trade-fx-pct", "0", "--fx-pct", "0.0015",
                   "--active-small-sales-exemption", "100000"],
    # IBKR Ireland Tiered, Xetra: EUR 1.25 minimum per order (binding up to ~EUR 2 500 per
    # order); exchange and clearing fees ignored (lower bound); auto FX about 0.03 %.
    "C_ibkr_tiered_min": ["--fee-fixed", "%.2f" % (1.25 * EUR_CZK), "--fee-pct", "0",
                          "--half-spread-pct", "0.0005", "--trade-fx-pct", "0",
                          "--fx-pct", "0.0003", "--active-small-sales-exemption", "100000"],
    # IBKR Tiered when 0.05 % exceeds the minimum (100 000 CZK account, ~EUR 4 090 orders).
    "C2_ibkr_tiered_pct": ["--fee-fixed", "0", "--fee-pct", "0.0005",
                           "--half-spread-pct", "0.0005", "--trade-fx-pct", "0",
                           "--fx-pct", "0.0003", "--active-small-sales-exemption", "100000"],
}


def run(args):
    out = subprocess.run([sys.executable, "-I", TOOL] + args, capture_output=True, text=True,
                         check=True)
    return out.stdout


def main():
    summary = []
    for name, args in SETS.items():
        full = COMMON + args
        txt = run(["--grid", "--round-trips"] + TRIPS + full)
        with open(os.path.join(HERE, "horizon_grid_%s.txt" % name), "w") as f:
            f.write("$ benchmark.py --grid --round-trips %s %s\n%s" % (" ".join(TRIPS),
                                                                       " ".join(full), txt))
        data = json.loads(run(["--grid", "--round-trips"] + TRIPS + full + ["--json"]))
        for block in data:
            r = block["params"]["benchmark_gross_return"]
            if r not in (0.04, 0.07):
                continue
            for row in block["rows"]:
                summary.append((name, r, block["years"], row))
    print("Summary: break-even gross return per year (deterministic / mean with 20 % vol) "
          "and bps per round trip")
    print("%-26s %5s %3s %8s %6s %10s %9s %9s %8s" % ("set", "bench", "yrs", "account",
          "trips", "cost drag", "b-e", "b-e vol", "bps/RT"))
    for name, r, y, row in summary:
        print("%-26s %4.0f%% %3d %8d %6d %9.2f%% %8.2f%% %8.2f%% %8.1f" % (
            name, r * 100, y, row["account_czk"], row["round_trips_per_year"],
            row["active_cost_drag_first_year"] * 100,
            row["active_break_even_gross_return"] * 100,
            row["active_break_even_mean_return_volatile"] * 100,
            row["break_even_bps_per_round_trip"]))

    # Fixed yearly costs that do not scale with the account (own calculation).
    vps = 5.49 * 1.21 * 12 * EUR_CZK          # Hetzner "Regular Performance" from EUR 5.49/month
                                              # excl. VAT, + 21 % Czech VAT
    xetra_l1 = 16.25 * 12 * EUR_CZK           # IBKR non-pro Spot Market Germany L1, EUR/month
    us_bundle = 10.00 * 12 * USD_CZK          # IBKR US Securities Snapshot and Futures Value
                                              # Bundle, USD 10/month, waived at USD 30 commission
    min_equity = 500 * USD_CZK                # IBKR: market data off below USD 500 equity
    print("\nFixed yearly costs as a share of the account (own calculation)")
    print("  VPS %.0f CZK/yr, Xetra L1 data %.0f CZK/yr, US bundle %.0f CZK/yr; IBKR min equity "
          "for data %.0f CZK" % (vps, xetra_l1, us_bundle, min_equity))
    print("%8s %10s %14s %16s %18s" % ("account", "VPS", "Xetra L1 data", "VPS + Xetra L1",
                                       "IBKR data allowed"))
    for a in (2000, 5000, 50000, 100000):
        print("%8d %9.1f%% %13.1f%% %15.1f%% %18s" % (a, vps / a * 100, xetra_l1 / a * 100,
              (vps + xetra_l1) / a * 100, "yes" if a >= min_equity else "no"))


if __name__ == "__main__":
    main()
