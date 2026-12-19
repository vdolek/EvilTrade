#!/bin/sh
# Measured-cost scenarios for a 25-name European small/mid momentum book at IBKR Ireland.
# Run from docs/knowledge. Parameters and their sources: see cost_table.md in this folder.
B="python3 tools/benchmark.py --active-small-sales-exemption 0 --trade-fx-pct 0"
# name rt half fee250 fee500 fee1m
for row in "OPT 2 0.0007 0.0031 0.0016 0.00086" \
           "BASE 3 0.0010 0.0041 0.0026 0.00186" \
           "PESS 4 0.0025 0.0041 0.0026 0.00186" \
           "ZERO 3 0 0 0 0"; do
  set -- $row
  for acc in 250000:$4 500000:$5 1000000:$6; do
    a=${acc%%:*}; f=${acc##*:}
    echo "### $1 account $a: round trips $2, half-spread $3, fee per side $f"
    $B --years 3 --round-trips $2 --half-spread-pct $3 --fee-pct $f --accounts $a --volatility 0.19 | tail -2
    $B --years 10 --round-trips $2 --half-spread-pct $3 --fee-pct $f --accounts $a --volatility 0.19 | tail -1
  done
done
