# Benchmark and cost model

Every strategy is compared with the same benchmark, at the same account sizes, with the same
cost and tax model. Otherwise results of different runs cannot be compared.

_Last updated: 2026-12-20 21:00 (daily review 20261220T2100: one "Return over time" row (crisis cash sleeve, rejected); the R2-1 row's CZK note corrected (daily checks); no parameter value changed). Earlier 2026-12-19 21:00 (daily review 20261219T2100: two "Return over time" rows: capped 80/20 momentum experiment and an ETF core under the 20 % stop with one restart; no parameter value changed; measured single-stock cost bands proposed as documented options, Q-174). Earlier 2026-12-18 21:00 (daily review 20261218T2100: two new "Return over time" rows: equity plus a 5-market trend overlay as a split account, European small and mid cap tilt; `benchmark.py` fix for 0 round trips with a zero exemption (run 20261218T0300); futures cash model in `tools/backtest/` (U-21); no parameter value changed). Earlier 2026-12-17 21:00 (daily review 20261217T2100: four new "Return over time" rows: equity-like bot under the 20 % stop with one restart, equity plus a 2x trend overlay, held index future with cash split into an EUR overnight-rate ETF, overnight "buy the dip" (dropped); no parameter value changed. Sensitivity only, not a default: a § 7 reclassification of bot income would mean `--tax-rate 0.3781` on the active side (run 20261217T0900)). Earlier 2026-12-16 21:00 (daily review 20261216T2100: three rows at 250 000 to 1 000 000 CZK). Earlier 2026-12-15 21:00 (daily review 20261215T2100: four new "Return over time" rows (intraday index-futures momentum, momentum factor ETF tilt, trend following as a fund, BTC trend rule); the exemption parameters note that this user cannot count on the 100 000 CZK exemption (U-14 yes); no value in `benchmark.py` changed). Earlier 2026-12-13 21:00 (daily review: four new "Return over time" rows from runs 20261213T0300, T0600 and T1800: static 80/20 mix, 50/50 partial overlay, full overlay entered by hand, regional rotation; no parameter value changed). Earlier 2026-12-12 21:00 (daily review: fixed data cost of end-of-day designs verified as 0 CZK, run 20261212T1800; per-trade FX 0 for app orders paid from an EUR balance on the multi-currency account, run 20261212T0900; new "Return over time" row for the trend overlay on the global index in CZK, run 20261212T1500). Earlier 2026-12-11 21:00 (daily review: verified spread values from run 20261211T1500 adopted as defaults, strategy 0.05 % → 0.02 %, benchmark 0.02 % → 0.01 %; two new "Return over time" rows from runs 20261211T0300 and T0600). Earlier 2026-12-11 (separate benchmark costs and fixed yearly costs, approved by the user). Earlier 2026-12-10 21:00 (daily review: benchmark fund chosen, verified parameter values adopted, first "Return over time" rows). Earlier 2026-12-10 (added "Return over time": estimate table and `--project`, requested
by the user). Earlier 2026-12-10 (model: separate exemption for strategy and benchmark, scenario grid,
bps per round trip, volatile check; requested by the user. Parameter values unchanged and
still placeholders)._

## The benchmark

**Buy and hold a broad, low-cost, accumulating global equity index UCITS ETF**, bought once
and left alone. A second variant, monthly investing of equal amounts, is used when a strategy
also adds money over time.

Fund (Q-006, run [20261210T1500](runs/20261210T1500_Benchmark-ETF-Definition/README.md),
reviewed 2026-12-10): **Vanguard FTSE All-World UCITS ETF (USD) Accumulating, ISIN
IE00BK5BQT80, Xetra ticker VWCE, traded in EUR**, ongoing charge 0.14 %, tracking difference
about 0 over 3 and 5 years. Fallback: iShares Core MSCI World (IE00B4L5Y983, EUNL, TER 0.20 %).
Broker: Trading 212 Invest, CZK deposited by bank transfer and converted once to EUR
(0.15 % FX in and out, no commission, no custody fee).

## Standard account sizes

| Label | Size | Why |
|-------|------|-----|
| Test | 2 000 CZK | middle of the user's test range |
| Test max | 5 000 CZK | top of the user's test range |
| Scaled | 50 000 CZK | the user's target if the bot earns trust |
| Scaled max | 100 000 CZK | the user's former upper limit (until 2026-12-15) |
| Large | 250 000 CZK | intermediate step, added 2026-12-15 |
| Large target | 500 000 CZK | the user's account limit from 2026-12-15 |
| Large max | 1 000 000 CZK | the user's extreme limit from 2026-12-15 |

Report results for all seven (user, 2026-12-15: the account limit is 500 000 CZK, 1 000 000 CZK
in the extreme case, and the research must recommend an account size with return estimates
per size). Sizes below 50 000 CZK matter only for the test stage. A strategy that only works at one size has to say so. Other
starting sizes can be computed with `--accounts`.

## Standard horizons

1 year (a gain is normally taxable) and 3 years or more (relevant for the Czech time test).

## What to report for a strategy

- net return per year after all costs and tax, next to the benchmark's;
- the gross return per year the strategy needs just to match the benchmark (break-even), and
  the same expressed as gross edge per round trip in basis points, so that it can be compared
  with per-trade edges reported in the literature;
- the scenario grid (`--grid`): benchmark returns 0, 4, 7 and 10 % a year, 1 and 3 years, each
  also with 20 % yearly volatility of the strategy (see below). A conclusion that holds only
  in the 7 % scenario has to say so;
- cost drag per year as a share of the account, number of trades and turnover per year;
- volatility, maximum drawdown and Sharpe ratio where the source reports them;
- the assumptions used, and every parameter that differs from the table below.

## Cost and tax model

Implemented in [`tools/benchmark.py`](tools/benchmark.py) (Python standard library only):

```
python3 docs/knowledge/tools/benchmark.py --selftest
python3 docs/knowledge/tools/benchmark.py --years 1 --round-trips 12 50 250
python3 docs/knowledge/tools/benchmark.py --fee-fixed 25 --fee-pct 0 --json
python3 docs/knowledge/tools/benchmark.py --grid --round-trips 12 50 250      # standard grid
python3 docs/knowledge/tools/benchmark.py --active-small-sales-exemption 0     # derivatives / CFDs
python3 docs/knowledge/tools/benchmark.py --years 3 --volatility 0.25          # own volatility
python3 docs/knowledge/tools/benchmark.py --project --strategy-returns -0.02 0.03 0.08 \
    --round-trips 50 --horizons 1 3 5 10 --accounts 3000 20000 --volatility 0.20  # over time
```

The model, in words:

- **Benchmark**: convert CZK (FX cost), buy once (order cost), grow at the scenario return less
  the fund's yearly cost, sell at the end (order cost), pay tax unless exempt, convert back.
- **Active strategy**: convert CZK, then each year earn a gross return before costs, pay the
  order cost twice per round trip, pay tax on a positive net gain for the year unless exempt,
  convert back at the end.
- **Order cost** = fixed fee + order value × (percentage fee + half the bid-ask spread +
  per-trade FX cost).
- **Break-even** = the gross yearly return at which the active strategy ends with the same
  money as the benchmark. **bps per round trip** = break-even ÷ (round trips × position
  fraction).
- **Volatile check** (`--volatility`, always on in `--grid`): the strategy's yearly gross
  returns are drawn from a normal distribution (fixed seed, 1 000 paths by default), the
  benchmark stays at the scenario return. The column gives the mean gross return needed for
  the strategy's average final value to match the benchmark. Because Czech s. 10 losses
  cannot be carried forward, a taxed strategy needs more than in the deterministic case; the
  difference is the cost of volatility under tax. Differences below about 0.2 percentage
  points are simulation noise.
- **Separate benchmark costs** (user decision 2026-12-11): the benchmark's orders use
  `--bench-fee-fixed`, `--bench-fee-pct`, `--bench-half-spread-pct` and `--bench-trade-fx-pct`;
  the strategy's orders use `--fee-fixed`, `--fee-pct`, `--half-spread-pct` and
  `--trade-fx-pct`. Verified low ETF costs therefore no longer make strategy trades look cheap.
- **Fixed yearly costs** (user decision 2026-12-11): `--fixed-cost-yearly` (CZK a year: server,
  market data, subscriptions) is charged to the active strategy at the end of each year and
  is part of the cost drag. Typical values found so far (run 20261210T1800): small cloud
  server about 1 950 CZK a year incl. VAT, real-time Xetra L1 data at IBKR about 4 770 CZK a
  year. A position-level bot with end-of-day data on a scheduled job may need neither.
  **User decision 2026-12-11: the user runs the bot on own infrastructure at about zero
  cost, so server costs are 0.** Only paid market data or other subscriptions that a
  design really needs go into `--fixed-cost-yearly`.
  Runs report results with 0 and with the fixed costs their design actually needs.
  **Verified 2026-12-12 (run [20261212T1800](runs/20261212T1800_Free-EOD-Data-For-Monthly-Rule/README.md)):**
  delayed Xetra post-trade data is free under MiFIR Art. 13(2) and Delegated Regulation
  2025/1156, and Deutsche Börse charges "No Data Fees ... for Delayed Data" when the data is not
  commercialised; its non-display fee applies only to real-time data. End-of-day designs (monthly
  or other low-frequency rules) therefore use `--fixed-cost-yearly 0`; the 4 770 CZK real-time
  figure applies only to intraday designs.
- **Tax exemption per side**: `--small-sales-exemption` applies to the benchmark (a security),
  `--active-small-sales-exemption` to the strategy (0 for derivatives and CFDs). Before
  2026-12-10 one parameter applied to both.

Known simplifications: each round trip trades a fixed share of the start-of-year account;
losses are not carried forward (this matches s. 10 of the Czech Income Tax Act); the
100 000 CZK exemption is tested on start-of-year position × round trips, not on actual
proceeds; the benchmark is not volatile; no financing costs, leverage, dividends or inactivity fees;
the tax exemptions are modelled in the simplest possible way. A run that needs more detail
extends the calculation in its own `data/` folder and says so.

## Return over time

A goal of the research (user, 2026-12-10): the knowledge base must allow an approximate
estimate of how much money a strategy makes **over time** (1, 3, 5 and 10 years), for
different strategies and different starting account sizes, after costs and tax, next to the
benchmark.

Two parts:

1. **Estimates** (table below): for each strategy, or strategy class, that a run has assessed,
   a realistic range of gross yearly return before costs (pessimistic, base, optimistic), its
   volatility, maximum drawdown, typical round trips per year and the share of the account
   traded. Values come from the evidence of the runs (net of publication decay and of the
   haircuts the run argues for), not from the best backtest. The review run fills the table
   from reviewed runs only.
2. **Projection** (`--project` in `tools/benchmark.py`): takes those estimates and computes,
   for each starting size (`--accounts`, any CZK amount) and horizon (`--horizons`), the final
   value and net yearly return of the strategy and of the benchmark, and with `--volatility`
   the 10th, 50th and 90th percentile of the final value and the share of paths that end above
   the benchmark.

A projection is a rough estimate, not a forecast. It inherits the confidence of the weakest
input (estimate or cost parameter), and has to be reported with that confidence and with the
pessimistic case first.

| Strategy (class) | Gross return / yr: pessimistic, base, optimistic | Volatility / yr | Max drawdown | Round trips / yr | Position fraction | Account sizes it works at | Confidence | Supporting runs | Date |
|------------------|---------------------------------------------------|-----------------|--------------|------------------|-------------------|---------------------------|------------|-----------------|------|
| Benchmark: VWCE (global equity index ETF) | scenarios 0, 4, 7, 10 % (no forecast). History, USD: MSCI ACWI 11.95 % (10 y), 7.16 % (since 2000); in CZK about 10.5 % and 5.0 % (CZK appreciation) | about 15 % (ACWI 10-y std dev 14.78 %) | about 58 % (2007 to 2009) | 0 | 1 | all | high for history (primary), low for the CZK conversion | [1500](runs/20261210T1500_Benchmark-ETF-Definition/README.md) | 2026-12-10 |
| Intraday class (about 250 round trips) | -17.6 %, 0 %, 4.2 % (pessimistic from day traders' 7 bps a day loss before costs; optimistic from market intraday momentum before costs, in futures) | about 4 % | not reported | 250 | 1 | none of the four sizes | low | [1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) | 2026-12-10 |
| Swing class (about 50 round trips), no documented edge | 4 %, 7 %, 9.4 % (market exposure; optimistic adds the top post-publication anomaly edge of 20 bps a month) | 20 % (assumed) | not reported | 50 | 1 | not viable at any size without a 5+ point edge | low | [1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) | 2026-12-10 |
| Position class (12 or fewer round trips), no documented edge | 4 %, 7 %, 9.4 % (as above) | 20 % (assumed) | not reported | 12 | 1 | cost-feasible at all sizes at Trading 212, at IBKR from about 50 000 CZK; trails the benchmark without a 1 to 5 point edge | low | [1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) | 2026-12-10 |
| Trend-timing overlay, US evidence (10-month SMA or 12-month momentum, long/cash; superseded for this user by the next row) | 5.0 %, 6.4 %, 7.5 % against the 7 % scenario (post-publication shortfall about 2 points; century shortfall about 0.6 points; optimistic +0.5 not seen in data) | about 11 % (two thirds of the market's) | about half of the index's (US backtests 18 % to 43 % against 50 % to 84 %) | 1 to 2 | 1 | all four sizes at Trading 212; at 100 000 CZK any exit after a gain hits the 100 000 CZK gross-proceeds cliff; forfeits the 3-year exemption | low (return), medium (drawdown benefit) | [20261211T0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md) | 2026-12-11 |
| Trend-timing overlay on the benchmark ETF, global index in CZK (10-month SMA or 12-month momentum, long/cash, CZK account) | 4.2 %, 6.2 %, 7.7 % against the 7 % scenario (pessimistic from the post-2009 shortfall of 3 to 4 points, base from the 10-year rolling median and the US century figure, optimistic from the full 2000 to 2026 sample's advantage halved) | about 10 % (index about 12 % to 15 %) | 16 % to 21 % in a deep bear market (index 54 % to 64 % in CZK, 2000 to 2009); no smaller than the index's in mild or fast declines (2018, 2020, 2022) | 0.35 to 0.7 | 1 | all four sizes at Trading 212; at 100 000 CZK multi-exit years can cross the 100 000 CZK gross-proceeds cliff; usually forfeits the 3-year exemption | low (return), low to medium (drawdown benefit, one deep-bear episode in the sample) | [20261212T1500](runs/20261212T1500_Trend-Overlay-Global-Index-EUR-CZK/README.md), [20261211T0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md) | 2026-12-12 |
| Static mix 80/20 (VWCE + CZK cash or CZK money-market fund, rebalanced each January; no signal) | 5.5 %, 5.9 %, 6.2 % against the 7 % scenario (0.8 × 6.86 % + 0.2 × (CZK cash rate − 0.30 %), cash at 0.26 % / 2.44 % / 4.02 %: the 2013 to 2017, 2000 to 2026 and November 2026 CZ 1-month rates). 70/30: 4.9 %, 5.4 %, 5.9 % | about 12 % (70/30: 10.5 %) | about 48 % to 51 % in a deep bear market (70/30: 43 %); **every** decline about 20 % (70/30: 25 % to 40 %) smaller than the index's, including 2018, 2020, 2022 | about 0.05 of the account a year | 0.8 equity | all four sizes; stays within the 100 000 CZK gross-proceeds limit and mostly passes the 3-year test (tax about 0); at Trading 212 the safe part is broker cash (interest taxed under s. 8; CZK rate unverified) because no CZK money-market UCITS ETF was found | low (return; cost known in advance within about ±0.3 points), medium (drawdown is mechanical) | [20261213T0300](runs/20261213T0300_Partial-Overlay-vs-Static-Mix/README.md), [20261213T1500](runs/20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX/README.md) | 2026-12-13 |
| 50/50 partial trend overlay (half buy and hold, half 10-month SMA long/cash, month end, CZK account) | 5.5 %, 6.5 %, 7.3 % against the 7 % scenario (half the benchmark row plus half the global-index overlay row) | about 12.5 % | about 35 % in a slow deep bear market (index 64 % in CZK); none in fast or mild declines (deeper than the index in 2015-16 and 2018) | 0.35 (0.7 switches of half the account) | 0.5 to 1 | all four sizes at Trading 212 with app orders; at 50 000 to 100 000 CZK one exit-and-re-entry year can reach the 100 000 CZK gross-proceeds limit (keep the out-of-market half in broker cash so only ETF sales count) | low | [20261213T0300](runs/20261213T0300_Partial-Overlay-vs-Static-Mix/README.md) | 2026-12-13 |
| Full trend overlay entered by hand ("bot informs, user enters", execution 1 to 3 trading days after the month-end signal) | 3.4 %, 6.0 %, 7.7 % against the 7 % scenario (the global-index overlay row minus a delay haircut of 0.8 / 0.2 / 0 points) | about 10 % | about 20 % to 28 % in a deep bear market, rising with the delay | 1 | 1 | all four sizes; beyond about 3 trading days of delay the cost reaches 0.3 to 1.5 points a year | low | [20261213T1800](runs/20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards/README.md), [20261212T1500](runs/20261212T1500_Trend-Overlay-Global-Index-EUR-CZK/README.md) | 2026-12-13 |
| Long-only regional rotation (relative momentum across 5 MSCI regions, optional cash filter) | 3.5 %, 6.0 %, 8.5 % against the 7 % scenario (post-2009 median shortfall about 4 points; full-sample +0.9 halved and set against the post-2009 record; optimistic a third of the in-sample long-only excess) | about 14 % | 15 % to 36 % with a cash filter (the trend filter's benefit), 44 % to 54 % without | about 3 | 1 | all four sizes; at 50 000 CZK and 2 or more switches the 100 000 CZK limit is crossed and the taxed post-2009 median is −5 points | low | [20261213T0600](runs/20261213T0600_DA-Long-Only-ETF-Rotation-Edge/README.md) (devil's advocate) | 2026-12-13 |
| Long-only factor or ML stock-selection tilt | 6.0 %, 7.0 %, 8.8 % (market minus 1 point after listing; net anomaly edge about 0; optimistic adds the strongest post-publication anomaly) | about 20 % (assumed) | ML portfolios 31 % to 70 % (long-short, gross) | about 6 | 1 | trails the benchmark in the pessimistic and base case at every size | low | [20261211T0600](runs/20261211T0600_Strategy-Types-OOS-Evidence/README.md) | 2026-12-11 |
| Intraday last-half-hour index momentum on one Eurex Micro-EURO STOXX 50 future at IBKR (about 250 round trips, EUR 0.40 a side plus one tick) | 0 %, 4.3 %, 10.2 % at 100 000 CZK (edge gone out of sample; 58 % post-publication haircut; in-sample 6.86 % before costs scaled by the position) | 5.9 % at 100 000 CZK (11.8 % at 50 000) | not reported | 250 | 1.49 at 100 000 CZK (2.98 at 50 000) | infeasible at 2 000 and 5 000 CZK (one contract about 149 000 CZK); trails the benchmark in every case but the unhaircut optimistic one at 50 000 to 100 000 CZK | low | [20261215T0300](runs/20261215T0300_DA-Intraday-Algo-Steelman/README.md) | 2026-12-15 |
| Long-only momentum factor UCITS ETF tilt (IWMO class, TER 0.25 %, held like the benchmark, no bot) | 5.5 %, 7.0 %, 8.0 % against the 7 % scenario (58 % decay and the recent 5-year shortfall; anomalies about 0 net; half the 2016 to 2025 gap of +1.34 points, t = 0.57) | about 16 % | about the index's, with momentum-crash risk | 0 | 1 | all four sizes (fractions needed below one unit) | low | [20261215T0600](runs/20261215T0600_Active-Strategy-Families-Ranked/README.md) | 2026-12-15 |
| Trend following / managed futures as a fund or own futures system | 2.0 %, 4.5 %, 7.0 % (CZK cash about 2 % to 3 % plus an excess of 0 from live CTAs after fees, about 2 points from the century simulation after fees, about 4 points in a good trend decade) | about 10 % | not reported | 1 | 1 | the UCITS ETF at all sizes; an own diversified futures system only far above 100 000 CZK; trails the benchmark in every scenario (a diversifier) | low | [20261215T0600](runs/20261215T0600_Active-Strategy-Families-Ranked/README.md) | 2026-12-15 |
| BTC long-or-cash trend rule (10 to 50 week SMA or 4 to 26 week momentum, spot at a MiCA venue) | −10 %, +5 %, +20 % (own 2020 to 2026 backtest after cost and tax, haircut for survivorship and the end of the adoption phase; no documented edge over holding BTC) | about 45 % | −40 % to −75 % | 2 | 1 | all sizes (minimum about EUR 5 an order); beats the benchmark only in the optimistic case (probability at 10 years about 3 % / 18 % to 20 % / 54 % to 57 %); projection uses the separate crypto exemption (U-17) | low | [20261215T0900](runs/20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax/README.md) | 2026-12-15 |
| Index future held at ≤1x (Micro-EURO STOXX 50 at IBKR, about 4 round trips a year for rolls, futures taxed yearly) | 2.61 % / 4.14 % / 4.60 % gross at 250 000 / 500 000 / 1 000 000 CZK with cash at IBKR (0.59x / 0.88x / 0.88x exposure, cash yield 0.00 / 0.23 / 0.68 %); 4.83 % / 6.14 % / 6.14 % with idle cash in an EUR money-market ETF; index scenario 7 % | about 15 % to 18 % | as the index (about −50 % to −60 %) | 4 | 0.59 to 0.88 | 250 000 to 1 000 000 CZK (one contract about 147 000 CZK); never ahead of the benchmark in the base case | low (own; implied financing assumed equal to IBKR's EUR benchmark) | [20261216T1800](runs/20261216T1800_Account-Size-Returns-And-DD-Stop/README.md) | 2026-12-16 |
| Last-half-hour long-or-flat overlay on the index future at ≤1x (go flat in the last half hour when the signal is negative) | 7.0 % / 8.35 % / 10.21 % gross before the cash effect (overlay 0 / 1.35 / 3.21 points; in-sample, before post-publication decay); after the cash effect at 1 000 000 CZK about 1.36 / 1.50 / 1.72 million CZK after 10 years against 1.93 million | about 18 % to 20 % | as the index | about 125 | 0.59 to 0.88 | 250 000 to 1 000 000 CZK; needs 3.0 bps per round trip, earned 2.6 in sample | low (own) | [20261216T0300](runs/20261216T0300_Short-Horizon-Edges-At-500k-1M/README.md), [20261216T1800](runs/20261216T1800_Account-Size-Returns-And-DD-Stop/README.md) | 2026-12-16 |
| Diversified futures trend book at 1x gross notional (self-run, micro futures, no fund fees) | 2.0 % / 3.5 % / 8.0 % gross (cash plus a 1x excess of 0 / 1.3 / 4.3 %: post-2010 and pre-2010 AQR TSMOM scaled by 1/3.84); with cash at IBKR lower at 250 000 to 500 000 CZK | about 3 % to 10 % | −7 % (diversified) to −31 % (equity and commodity only), monthly, 1990 to 2026 | about 8 | 1 (gross notional) | contract sizes allow only about 3 contracts at 500 000 CZK, no bond future below 2.4 million CZK; 0 % to 5 % of simulated paths ahead of the benchmark after 10 years; a diversifier, not a return candidate | low (own; medium with the peer-reviewed rows for "no return edge after 2009") | [20261216T0900](runs/20261216T0900_DA-Self-Run-Futures-Trend-Bot/README.md), [20261216T1800](runs/20261216T1800_Account-Size-Returns-And-DD-Stop/README.md) | 2026-12-16 |
| Equity-like bot (1x index) under the user's 20 % drawdown stop with one automatic restart rule (re-enter when the month-end close is back above the 10-month average) | 3.7 % / 5.7 % / 6.9 % gross (from the median 10-year ratios 0.72 to 0.88 of buy and hold; index scenario 7 %); after 10 years 500 000 CZK becomes 677 199 / 797 508 / 878 608 CZK against 966 791 CZK | about 13 % | −51 % (US daily 1926 to 2026, repeated stops), −25 % (MSCI ACWI in CZK) | about 1 | 1 | any size; a safety design, not an edge; with restarts the loss is no longer capped at 20 % | low (own) | [20261217T0300](runs/20261217T0300_Restart-Rule-After-DD-Stop/README.md) | 2026-12-17 |
| Equity 1x (UCITS ETF or future) plus a time-series-momentum overlay at 2x notional (3x gross; leverage above 1x needs the user's OK) | 6.2 % / 7.4 % / 8.4 % gross (2010 to 2026 edge +1.4 points before tax, about 0 after 2016; −0.85 with IBKR's cash rule); futures tax model, 4 round trips; after 10 years 500 000 CZK becomes 827 325 / 911 135 / 986 732 CZK against 966 791 CZK; 26 % / 36 % / 44 % of simulated paths ahead | about 15 % | −25 % (2010 to 2026 with the stop), −47 % (1990 to 2009) | about 4 | 1 equity + 2 overlay | tested only as the 58-market AQR factor; at 250 000 to 1 000 000 CZK roughly 6 micro contracts, a different strategy (Q-147) | low (own; medium with the peer-reviewed trend-overlay row for the pre-2016 pattern) | [20261217T0600](runs/20261217T0600_DA-Leverage-Cannot-Beat-BH/README.md) | 2026-12-17 |
| Index future held at ≤1x with idle cash split into an EUR overnight-rate ETF (corrects the money-market variant of the 2026-12-16 row, which was about 0.2 to 0.5 points too optimistic) | 4.6–4.8 % / 5.8–6.0 % / 5.8–6.0 % gross at 250 000 / 500 000 / 1 000 000 CZK (cash yield about 1.8 to 2.1 %; financing inside the future = €STR 2.443 %); after 10 years 365 410–369 919 / 800 347–814 077 / 1 600 693–1 628 154 CZK against 483 396 / 966 791 / 1 933 582 CZK | about 15 % to 18 % | as the index | 4 | 0.59 / 0.88 / 0.88 | never ahead of the benchmark in the base case; an ETF cannot be futures margin at IBKR | low (own on primary inputs) | [20261217T1200](runs/20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral/README.md) | 2026-12-17 |
| Overnight "buy the dip" on one MES future (long overnight only after negative closing order flow), **dropped** | 2.4 % / 3.9 % / 8.47 % gross incl. about 2.4 % cash yield (the optimistic case is the undecayed 2004 to 2020 result; its authors find the drift about zero since 2021); after 10 years 1 000 000 CZK becomes 1 139 384 / 1 291 123 / 1 872 099 CZK against 1 933 582 CZK | about 3 % | small (beta 0.02) | about 126 | 1 (one MES, fits only about 1 000 000 CZK) | none; needs 7.0 bps per round trip, earned 4.8 gross in sample | low (own; working-paper evidence) | [20261217T1800](runs/20261217T1800_Overnight-Buy-The-Dip-After-2020/README.md) | 2026-12-17 |
| Equity 1x (UCITS ETF) plus a 5-market trend overlay of futures at 2x notional (US and European equity, US and German 10-year, EUR/USD), split account | 6.0 % / 7.6 % / 8.2 % gross as one futures-taxed account (equity 7 % plus overlay excess +0.20 / +1.81 / +2.4, no live haircut); in the run's split-tax model with the hold-out mean 500 000 CZK becomes 960 862 CZK after 10 years against 966 791 (break-even +1.90 points a year); on the actual 2010–2026 yearly path −20.2 % to +2.0 % against buy and hold, ahead in 2 of 7 windows | about 15 % (overlay 9.6 %) | equity-like; with the 20 % stop and one restart stopped twice in 2010–2026 and flat from 2016 | about 4 plus 4 rolls per market | 2.49 (1 equity + 2x overlay, partly as margin cash) | none buildable below about 1 000 000 CZK (Bund leg about half one mini Bund at 500 000 CZK) | low (own; published support needs about 50 markets) | [20261218T1500](runs/20261218T1500_DA-Equity-Plus-Trend-Overlay/README.md), [20261218T0300](runs/20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md) | 2026-12-18 |
| European small and mid cap value plus profitability tilt, held 3 years (tax-exempt), and small-cap momentum (taxed yearly) | value/profitability 4.6 % / 5.6 % / 9.3 %; momentum 7.0 % / 8.5 % / 10.5 % (gross, before tax); after 10 years 500 000 CZK becomes 762 751 / 839 084 / 1 185 015 CZK (value/profitability) and 740 568 / 836 499 / 981 773 CZK (momentum) against 966 791 CZK; momentum needs 9.6 % to 11.1 % gross to tie | about 18 % to 19 % | about 35 % (hold-out, value/profitability) | about 0.33 (value) / 3 (momentum) | 1 | 250 000 to 1 000 000 CZK (single stocks at IBKR, 0.05 % commission, UK stamp duty) | low (own; peer-reviewed premia medium) | [20261218T1800](runs/20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold/README.md) | 2026-12-18 |
| Capped experiment: 80 % VWCE held + 20 % European mid-cap momentum book (25 names, monthly, taxed yearly, measured costs) | momentum sleeve 7.0 % / 8.5 % / 10.5 % gross; at 1 000 000 CZK after 10 years 1 824 063 / 1 860 222 / 1 915 028 CZK against 1 933 582 CZK (about −0.4 points a year in the base case); the full book needs 9.77 % gross to tie (8.67 % with optimistic costs) | sleeve about 18 % to 19 % | sleeve −35 % (paper hold-out) | 3 (sleeve) | 0.2 | 1 000 000 CZK | low (own; measured spreads low/medium) | [20261219T0600](runs/20261219T0600_DA-Small-Cap-Momentum-Beats-BH/README.md), [20261219T1800](runs/20261219T1800_Final-Synthesis-Direction/README.md) | 2026-12-19 |
| ETF core under the absolute 20 % stop with one restart (R2-1), 1 round trip a year | −0.2 % / 3.4 % / 5.0 % gross; at 500 000 CZK after 10 years 486 665 / 660 636 / 753 373 CZK against 966 791 CZK (USD samples; in CZK with daily checks the stop costs about as much, median 0.63 to 0.67 of buy and hold, [20261220T0600](runs/20261220T0600_DA-Stop-Cost-In-CZK/README.md); the earlier "barely fired in CZK" held only for month-end checks) | about 15 % | about 20 % to 45 % (worst 5-year loss with the stop) | about 1 | 1 | any | low (own) | [20261219T0300](runs/20261219T0300_Stop-Form-Absolute-vs-Relative/README.md), [20261219T1500](runs/20261219T1500_Graduated-Drawdown-Control/README.md) | 2026-12-19 |
| Crisis cash sleeve (80/20 VWCE + CZK cash, half deployed at a 20 % drawdown, the rest at 30 %, rebuilt at the next high; Q-157) | 5.16 % / 6.26 % / 6.66 % gross (7 % scenario minus 1.7 / 0.6 / 0.2 points from the backtests, minus TER); at 500 000 CZK after 10 years about 824 000 / 915 000 / 950 000 CZK against 966 791 CZK; trails in every sample, no better than a static 90/10 mix | about 14 % | about 4 to 5 points smaller than buy and hold | about 0.1 | 0.8 to 1 | any | low (own) / medium (literature) | [20261220T0900](runs/20261220T0900_Crisis-Rebalancing-Sleeve/README.md) | 2026-12-20 |

Illustrative projection (run 1800, `data/projection_setB.txt`, Trading 212 without per-trade
FX, 10 years, pessimistic / base / optimistic, low confidence): 2 000 CZK becomes 8 to 194 CZK
intraday, 1 803 / 2 367 / 2 897 CZK swing and 2 628 / 3 504 / 4 385 CZK position, against
3 864 CZK for the benchmark. 100 000 CZK in the position class becomes 126 138 / 161 322 /
195 576 CZK against 193 204 CZK, because the active account is taxed every year. These rows
describe horizon classes without a documented edge; a specific strategy gets its own row
once a run assesses it (Q-011, Q-014, Q-048).

Illustrative projection for the two strategy rows of 2026-12-11 (review re-run with the new spread
defaults, [`benchmark_rerun.txt`](runs/20261211T2100_Daily-Review/data/benchmark_rerun.txt),
10 years, pessimistic / base / optimistic, low confidence): trend overlay 2 000 CZK becomes
3 236 / 3 694 / 4 094 CZK and 100 000 CZK becomes 151 750 / 170 319 / 186 316 CZK; factor or ML
tilt 2 000 CZK becomes 3 491 / 3 835 / 4 533 CZK; benchmark 3 867 and 193 358 CZK. Share of
simulated paths above the benchmark: trend overlay 26 % / 41 % / 53 % (16 % / 28 % / 40 % at
100 000 CZK), tilt 35 % / 42 % / 52 %. The tool treats the benchmark as riskless, so the trend
overlay's one real benefit (about half the drawdown) does not show here.

Illustrative projection for the global-index overlay in CZK (run 20261212T1500,
[`projection_trend_global_czk_rt1.txt`](runs/20261212T1500_Trend-Overlay-Global-Index-EUR-CZK/data/projection_trend_global_czk_rt1.txt),
1 round trip a year, per-trade FX 0.15 %, 10 years, pessimistic / base / optimistic, low
confidence): 2 000 CZK becomes 2 912 / 3 524 / 4 056 CZK against 3 867 CZK; 100 000 CZK becomes
138 461 / 163 465 / 184 808 CZK against 193 358 CZK. Share of simulated paths above the
benchmark 14 % / 34 % / 53 % (8 % / 21 % / 39 % at 100 000 CZK). The tool taxes the active
account every year, which overstates the tax of a rule that trades about once in two years.

Illustrative projections for the rows of 2026-12-13 (10 years, pessimistic / base / optimistic,
low confidence; the tool treats the benchmark as riskless and taxes the active account every
year, so drawdown benefits do not show and the tax of rarely traded rules is overstated):
static 80/20: 2 000 CZK becomes 3 405 / 3 537 / 3 638 CZK and 100 000 CZK 170 270 / 176 837 /
181 911 CZK; 50/50 partial overlay 3 368 / 3 701 / 3 989 CZK and 168 391 / 185 070 / 199 468 CZK
([run 0300](runs/20261213T0300_Partial-Overlay-vs-Static-Mix/data/projection.txt)); full overlay
entered by hand 2 775 / 3 558 / 4 171 CZK and 132 775 / 164 815 / 189 365 CZK
([run 1800](runs/20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards/data/projection_overlay_manual_delay.txt));
regional rotation 2 732 / 3 471 / 4 385 CZK
([run 0600](runs/20261213T0600_DA-Long-Only-ETF-Rotation-Edge/data/projection.txt)); benchmark
3 867 and 193 358 CZK. A CZK-hedged world ETF is not a risk reducer for a CZK investor (run
[20261213T1500](runs/20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX/README.md): same
volatility, deeper drawdowns after 2009); its past advantage was koruna appreciation, so it gets
no row.

## Parameters

Values marked **verified** were checked from primary sources by a reviewed run; the others
are still placeholders, and no conclusion may rely on them. The defaults of
`tools/benchmark.py` match this table (updated by the review of 2026-12-11: spread defaults).

| Parameter | Script option | Value | Status | Source, date checked |
|-----------|---------------|-------|--------|----------------------|
| Benchmark gross return per year | `--benchmark-gross-return` | 7 % | scenario, not a forecast; report sensitivity | history in "Return over time" |
| Fund cost per year (TER) | `--ter` | 0.14 % | verified (VWCE OCF; tracking difference about 0, so conservative) | [VWCE factsheet 31 Oct 2026](https://fund-docs.vanguard.com/FTSE_All-World_UCITS_ETF_USD_Accumulating_9679_EU_INT_UK_EN.pdf), 2026-12-10, run 1500 |
| Fixed fee per order | `--fee-fixed` | 0 CZK | verified for Trading 212 (IBKR Tiered: EUR 1.25 minimum, i.e. about 30.6 CZK) | [Trading 212 fees](https://helpcentre.trading212.com/hc/en-us/articles/11471996799517-What-are-the-fees-in-the-Invest-and-ISAs), 2026-12-10, runs 0900, 1500 |
| Percentage fee per order | `--fee-pct` | 0 % | verified for Trading 212 (IBKR Tiered 0.05 % plus exchange fees) | as above |
| Half bid-ask spread, strategy | `--half-spread-pct` | 0.02 % (base); 0.05 % pessimistic, 0.01 % optimistic | verified for VWCE / EUNL-class ETFs during Xetra hours: Xetra Liquidity Measure for VWCE 2.14 to 3.58 bps per round trip (EUR 100 000) in Jan to Oct 2026; Trading 212's internaliser fills "no worse than" the reference best bid/ask and adds no spread. Use 0.05 % for smaller ETFs, single shares, the first minutes of trading or unmeasured fills. Replace with measured fills from the live test (Q-015) | [Deutsche Börse ETF & ETP monthly report Oct 2026](https://www.cashmarket.deutsche-boerse.com/cash-en/Data-Tech/statistics/etf-etp-statistics), [Trading 212 Order Execution Policy 08.10.2026](https://www.trading212.com/legal-documentation/cy/common/Order-Execution-Policy_EN.pdf) cl. 10.3, 17.3; 2026-12-11, run 1500 |
| Half bid-ask spread, benchmark | `--bench-half-spread-pct` | 0.01 % | verified: VWCE Xetra Liquidity Measure 2.18 bps per round trip in October 2026 (range 2.14 to 3.58 in 2026), i.e. about 0.011 % to 0.018 % per side; one purchase, so the value hardly matters | as above, run 1500 (earlier 0.02 % from the 2025 average of the 20 most liquid ETFs, run 20261210T1500) |
| Fee and FX per benchmark order | `--bench-fee-fixed`, `--bench-fee-pct`, `--bench-trade-fx-pct` | 0, 0 %, 0 % | verified (Trading 212, VWCE bought in EUR) | runs 0900, 1500 |
| Fixed yearly costs, strategy | `--fixed-cost-yearly` | 0 CZK | default 0; set per design (see the model above) | run 1800 |
| FX cost per trade side | `--trade-fx-pct` | 0 % | verified when the instrument's currency equals the account's primary currency. **A Trading 212 API bot on a CZK account trading EUR or USD instruments pays 0.15 % per side: use 0.0015** (also Pies and AutoInvest). Orders entered in the app and paid from an EUR balance of the multi-currency CZK account pay no per-trade FX: use 0 (one 0.15 % conversion into EUR is then a deposit cost, `--fx-pct`) | [Trading 212 API](https://docs.trading212.com/api), 2026-12-10, run 1800; [multi-currency account](https://helpcentre.trading212.com/hc/en-us/articles/11669719976093), 2026-12-12, run [20261212T0900](runs/20261212T0900_DA-Trading212-As-Passive-Home/README.md) |
| FX cost on deposit and withdrawal | `--fx-pct` | 0.15 % | verified (Trading 212: spot + 0.15 %) | [Trading 212 FX fee](https://helpcentre.trading212.com/hc/en-us/articles/360018909758-What-is-the-FX-Fee-Invest-ISA), 2026-12-10, runs 0900, 1500 |
| Income tax rate on gains | `--tax-rate` | 15 % | verified (23 % only on the part of the tax base above 36 times the average wage) | [Act 586/1992 s. 16(1)](https://www.zakonyprolidi.cz/cs/1992-586), version 157, tax years 2026 and 2027, run 0600 |
| Time test: holding period for exemption | `--time-test-years` | 3 years | verified (law says "exceeds 3 years": sell at least one day after the third anniversary; crypto the same) | s. 4(1)(u), (zk), run 0600 |
| Exempt gross sale proceeds per year, strategy | `--active-small-sales-exemption` | 100 000 CZK (0 for derivatives and CFDs) | verified: cliff on the sum of gross proceeds, securities and crypto counted separately. **For this user use 0 for securities** (U-14 yes, 2026-12-14: other securities sales count toward the same sum); crypto 100 000 only if he has no other crypto sales (U-17 open); never for e-money tokens (run 20261215T1800) | s. 4(1)(t), (zj); derivatives: dauc.cz Q&A 2017 (medium), run 0600 |
| Exempt gross sale proceeds per year, benchmark | `--small-sales-exemption` | 100 000 CZK | verified (the ETF is a security). **For this user use 0** (U-14 yes); the benchmark held over 3 years is exempt by the time test anyway, so only results under 3 years change | s. 4(1)(t), run 0600 |

Tax treatment differs by product: see run
[20261210T0600](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md). Losses net only within
the same kind of income in the same year and are never carried forward.
