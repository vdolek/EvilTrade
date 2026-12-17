# Trial register

Every candidate rule, parameter set and sample that a run tests on history, so that the
deflated Sharpe ratio uses an honest number of trials (PROTOCOL 4.7, DECISIONS D6 amendment A1).
**Append-only:** any run may add rows at the end; nobody edits or deletes rows.

Trials before 2026-12-15: **26** candidate rules, reconstructed in
[runs/20261214T1200_DA-Validation-Ladder-Sound/data/trial_register.md](runs/20261214T1200_DA-Validation-Ladder-Sound/data/trial_register.md)
(low confidence, own reconstruction). Count them in the total.

| Date | Run | Rule | Parameters | Market and sample (in-sample / out-of-sample) | Costs assumed | Sharpe (IS / OOS) | Kept or dropped |
|------|-----|------|------------|------------------------------------------------|---------------|-------------------|-----------------|
| 2026-12-16 | 20261216T0900_DA-Self-Run-Futures-Trend-Bot | AQR TSMOM factor (MOP 2012, 12-month signal, 1-month hold) scaled to 1x gross notional (÷3.84) | none tuned; scale from MOP Table 1 volatilities | 58 futures/forwards, 1990-07 to 2009-12 / 2010-01 to 2026-05 (published factor data) | none (gross); costs added in benchmark.py at 2.16 bps per round trip | 1.39 / 0.40 | dropped (return far below equities at 1x) |
| 2026-12-16 | 20261216T0900_DA-Self-Run-Futures-Trend-Bot | 50/50 mix of AQR TSMOM equity and commodity sub-factors scaled to 1x (÷1.745) | none tuned | equity index and commodity futures, 1990-07 to 2009-12 / 2010-01 to 2026-05 | none (gross) | 1.14 / 0.17 | dropped |
| 2026-12-16 | 20261216T1200_Backtest-Harness-Design | SMA10 long/cash (already registered, run 20261211T0300; replicates run 20261211T0900) | 10-month SMA, 10 bps per switch, month-end fill | US market (Ken French), 1926-07 to 2026-10; hold-out from 2010-01 | 10 bps per switch; Czech tax yearly in part 2 | full 0.42 (after tax) / hold-out 0.58 | harness validation (not a new trial) |
| 2026-12-16 | 20261216T1800_Account-Size-Returns-And-DD-Stop | Measurement of the user's risk rule, not a candidate: 20 % drawdown-from-peak stop, then cash for the rest of the window, applied to buy and hold (1x, 2x, 3x) and to the 1x TSMOM books of run 20261216T0900 | none tuned (20 % is the user's rule); windows of 1, 3, 5, 10 years starting every month | US market daily 1926-07 to 2026-10; developed markets monthly 1990-07 to 2026-10; MSCI ACWI in CZK monthly 2001-01 to 2026-11; AQR TSMOM 1990-07 to 2026-05; no hold-out (descriptive) | none (gross) | n/a (no Sharpe selection) | descriptive; not a strategy trial |
| 2026-12-17 | 20261217T0300_Restart-Rule-After-DD-Stop | R1 restart after the 20 % stop: re-enter 100 % 6 months after the stop (peak resets at restart) | 6 months, fixed a priori (run 20261214T1800 range) | US market daily (French) 1926-07 to 2009-12 / 2010-01 to latest; developed monthly 1990-07+; MSCI ACWI in CZK monthly 2001+ | 10 bps per switch | see run data/restart_results.txt | registered before results |
| 2026-12-17 | 20261217T0300_Restart-Rule-After-DD-Stop | R2 restart on the 10-month SMA of month-end closes | 10 months, fixed a priori | same | 10 bps per switch | see run | registered before results |
| 2026-12-17 | 20261217T0300_Restart-Rule-After-DD-Stop | R3 half-size restart: 50 % after 3 months, 100 % after 12 months | 3 / 12 months, 50 %, fixed a priori | same | 10 bps per switch | see run | registered before results |
| 2026-12-17 | 20261217T0300_Restart-Rule-After-DD-Stop | R4 restart when the index is 20 % above its low since the stop | 20 %, fixed a priori | same | 10 bps per switch | see run | registered before results |
| 2026-12-17 | 20261217T0300_Restart-Rule-After-DD-Stop | R2c = R2 with at most one automatic restart per 5 years | 10 months, 5 years, fixed a priori | same | 10 bps per switch | see run | registered before results |
| 2026-12-17 | 20261217T0300_Restart-Rule-After-DD-Stop | Relative stop (U-19): stop the 10-month SMA timing rule when its equity falls 20 % behind buy and hold from the ratio's peak; descriptive hit rate | 20 % (user's level), no restart | same | 10 bps per switch | n/a (descriptive) | descriptive; not a strategy trial |
