#!/bin/sh
# Tax drag per strategy family: break-even gross return with 15 % tax (no exemption on the
# active side, U-14) minus break-even with 0 % tax. Benchmark: VWCE, exempt after 3 years;
# its 100 000 CZK exemption also off (U-14). All other parameters = BENCHMARK.md defaults.
# Run from docs/knowledge:  sh runs/20261215T1800_CZ-Tax-Active-Instruments/data/tax_drag.sh
B=tools/benchmark.py
for yrs in 3 10; do
 for br in 0.04 0.07 0.10; do
  for vol in 0.10 0.20 0.40 0.60; do
   for tax in 0.15 0; do
    echo "== years=$yrs bench=$br vol=$vol tax=$tax"
    python3 $B --years $yrs --benchmark-gross-return $br --round-trips 1 12 250 \
      --accounts 50000 --tax-rate $tax --small-sales-exemption 0 \
      --active-small-sales-exemption 0 --volatility $vol --simulations 4000 | tail -3
   done
  done
 done
done
