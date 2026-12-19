#!/bin/sh
# Final synthesis calculations. Run from docs/knowledge. Parameters and their sources: README, Analysis.
set -e
B="python3 tools/benchmark.py --active-small-sales-exemption 0 --trade-fx-pct 0"
echo "### 1. Scenario grid, closest miss (EU mid-cap momentum book, 1 000 000 CZK, base costs of run 20261219T0600)"
$B --grid --round-trips 3 --half-spread-pct 0.0010 --fee-pct 0.00186 --accounts 1000000
echo
echo "### 2. Projection, closest miss, 250k/500k/1M at its own fee per side, gross 7.0/8.5/10.5 % (BENCHMARK row 2026-12-18; base 8.5 %)"
for acc in 250000:0.0041 500000:0.0026 1000000:0.00186; do
  a=${acc%%:*}; f=${acc##*:}
  $B --project --round-trips 3 --half-spread-pct 0.0010 --fee-pct $f --accounts $a --strategy-returns 0.07 0.085 0.105 --horizons 1 3 5 10 | tail -n +3
done
echo
echo "### 3. Learning bot: monthly 10-month-SMA trend overlay on the benchmark ETF (BENCHMARK row 'global index in CZK': 4.2/6.2/7.7 %, 1 round trip), 50 000 and 250 000 CZK, IBKR-like ETF costs"
$B --project --round-trips 1 --half-spread-pct 0.0001 --fee-pct 0.0005 --accounts 50000 250000 --strategy-returns 0.042 0.062 0.077 --horizons 1 3 5 10 | tail -n +3
