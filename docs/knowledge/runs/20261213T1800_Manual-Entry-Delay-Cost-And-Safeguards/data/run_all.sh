#!/bin/sh
# Reproduces every output file of run 20261213T1800 (needs ./raw from fetch_data.sh).
set -e
python3 -I delay_backtest.py raw > delay_acwi_eur.txt
python3 -I delay_backtest.py raw --ccy CZK > delay_acwi_czk.txt
python3 -I delay_backtest.py raw --index world > delay_world_eur.txt
python3 -I turn_of_month.py raw > turn_of_month.txt
cd ../../.. && D=runs/20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards/data
python3 tools/benchmark.py --grid --round-trips 1 2 --trade-fx-pct 0 > $D/grid_overlay_app_orders.txt
python3 tools/benchmark.py --project --round-trips 1 --trade-fx-pct 0 --strategy-returns 0.034 0.060 0.077 --volatility 0.10 --horizons 1 3 5 10 > $D/projection_overlay_manual_delay.txt
