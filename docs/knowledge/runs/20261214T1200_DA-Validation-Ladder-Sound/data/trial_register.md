# Trial register reconstructed from the code (run 20261214T1200)

Own reconstruction, low confidence. Counts distinct **candidate rules** (strategies that could be
chosen for the account), not scenarios (execution delays, panic sales) or cost and tax sensitivity
runs. Each rule was also re-run on several samples, currencies and sub-periods (forking paths that
a plain count misses).

| Run | File | Candidate rules tried | Count | Samples / looks |
|-----|------|-----------------------|-------|-----------------|
| 20261211T0300 | `timing_backtest.py`, `static_mix.py` | SMA10, TSMOM12, volatility targeting (README); static mix matched on volatility | 3 | US 1927-2026; full and post-publication |
| 20261212T1500 | `global_trend_backtest.py`, `rolling_after_tax.py` | SMA10, TSMOM12 (same rules) | 0 new | MSCI ACWI EUR and CZK, 2000-2026; rolling 3/5/10 y; 3 account sizes |
| 20261213T0300 | `mix_vs_overlay.py` | P50-SMA10, P50-TSMOM12, S60band (static mixes S30..S80 are the comparison, not timing rules) | 3 | ACWI CZK; safe asset mmf / cash / bond; 7 episodes; rolling |
| 20261213T0600 | `rotation_backtest.py` | regional rotation: lookback 3/6/9/12 x top 1/2 x absolute filter on/off | 16 | 5 MSCI regions CZK; full, 2009+, 2013+ |
| 20261213T1800 | `delay_backtest.py` | SMA200d with band 0 %, 1 %, 2 % (delays 1-21 days are scenarios) | 3 | ACWI and World, EUR and CZK |
| 20261214T0900 | `long_sample_overlay.py` | P50r-SMA10 (rebalanced halves) | 1 | 23 samples, sub-periods, rolling 10/20 y |
| **Total** | | | **26** | |

Not counted: 15 panic re-entry scenarios (20261213T1200), delay lags, static-mix weight grid,
safe-asset variants. The 10-month and 12-month parameters themselves were selected by their
original authors from earlier data (unknown number of trials), so post-publication data
(2007 onward) is the only sample free of that selection.

Suggested effective number of independent trials for the drawdown-tool family: about 5 to 15
(SMA10, TSMOM12, partial and band variants are highly correlated; rotation is a separate family).
`dsr_overlay.txt` shows the deflated values for N = 5 to 200.
