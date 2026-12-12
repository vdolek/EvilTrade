#!/bin/sh
# Run 20261212T1800: effect of the fixed yearly data cost on a once-a-month overlay at Trading 212
# (CZK account, orders pay 0.15 % FX per side = 0.0015, half spread 0.02 % = 0.0002; the tool takes fractions), 1 and 2 round trips a year,
# whole account traded per round trip. Fixed cost: 0 (free end-of-day data, this run) versus
# 4 772 CZK a year (IBKR real-time Xetra L1, run 20261210T1800, EUR 16.25 x 12 at ČNB 24.470).
# Usage: sh data_cost_grid.sh > data_cost_grid.txt   (run from the repository root)
for FC in 0 4772; do
  echo "=================== --fixed-cost-yearly $FC ==================="
  python3 docs/knowledge/tools/benchmark.py --grid --round-trips 1 2 --position-fraction 1 \
    --trade-fx-pct 0.0015 --half-spread-pct 0.0002 --fixed-cost-yearly $FC
done
