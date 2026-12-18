# Devil's advocate: does equity plus a small trend overlay of micro futures beat buy and hold?

- Run: 20261218T1500_DA-Equity-Plus-Trend-Overlay
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-147 (P1)   Decisions: D1, D3, D6
- Research question: Devil's advocate against the positive lean "equity 1x in a UCITS ETF plus a
  trend overlay of 4 to 8 micro futures at 1x to 2x notional beats buy and hold for this user":
  pre-registered on free data with 2010 onward as hold-out, after costs, financing spread, the
  IBKR cash rule, Czech tax on the overlay only, and the 20 % stop with one restart (U-23).
  Does the target survive?
- Devil's advocate: yes (target: the positive lean above, the last open lead that could flip D1)

## Pre-registration

Written before the research, in the start commit, and not edited later.

**Hypothesis / expected answer.** The target does **not** survive. A 5-market time-series
momentum (TSMOM) overlay built from free data (US equity, European equity, US 10-year, Bund
10-year, EUR/USD) earns, in the hold-out 2010-01 to the latest month, a net overlay excess of
about **0 to +1 point a year** (share of account equity, after trading and roll costs and the
equity-futures financing spread, before tax) at 2x notional, below the **+1.93 points a year**
that run 20261218T0300 (unreviewed) found a split account at 500 000 CZK needs to tie with buy
and hold after Czech tax and the IBKR cash rule. Expected D1 effect: the last P1 lead closes;
D1 stays "no active bot beats buy and hold for this user".

**Why this prior.** (1) Run 20261217T0600 (reviewed): the 58-market AQR factor as a 2x overlay
gave +1.36 points a year before tax in 2010–2026 and about +0.02 in 2016–2026, not significant
(DSR 0.34). Five markets have less breadth, so a lower Sharpe is expected. (2) Run
20261218T0300 (unreviewed): the split account needs about +1.9 points a year of overlay excess
because margin cash earns about zero at IBKR below USD 100 000 NAV. (3) Run 20261218T1200
(unreviewed): net long equity-index futures currently pay about 0.3 to 0.7 % a year over the
overnight rate. (4) The published post-2010 managed-futures record is weak compared with its
pre-2010 record.

**What would refute or change it.**
- The target survives if **all** of: (a) V1's hold-out net overlay excess is at least
  +1.93 points a year (or the break-even recomputed in this run with the same tools, if it
  differs); (b) the after-tax split-account projection at 500 000 CZK over 10 years with that
  excess is at least buy and hold's; (c) with the 20 % stop and one R2 restart (U-23,
  `max_restarts=1`) the hold-out pre-tax ending wealth of equity plus overlay is at least that of
  unstopped buy and hold; (d) the in-sample excess is also positive.
- "Survives weakened" if the hold-out net excess is positive but below the break-even, or if (a)
  holds only under the optimistic cost set.
- "Fails" if the hold-out net excess is zero or negative.
- Literature that would move me: peer-reviewed or regulator evidence that a trend overlay with
  few markets (fewer than 10) kept most of the diversified factor's benefit after 2010, or an
  independent post-2010 managed-futures index record clearly above cash after fees.

**Own test, fixed now (PROTOCOL 4.7).**
- Data: `tools/backtest/futures_data.py` sources (run 20261218T0900, unreviewed), fetched to a
  cache outside the repository: Ken French US and Developed Europe daily factors (equity excess
  returns), FRED DGS10 and DTB3, Bundesbank 10-year Bund yields (monthly series; daily not used
  so that all markets share one monthly frequency), ECB 3-month Euribor (monthly), Fed/ECB EUR/USD
  and Bundesbank USD/DEM before 1999. Everything is converted to **monthly** synthetic futures
  excess returns: US equity = Mkt-RF; European equity in EUR = Europe USD total return converted
  to EUR minus 3-month Euribor; bonds = `bond_future_excess_from_yield` (10-year par bond from
  month-end yields minus 3-month bill / Euribor); EUR/USD = spot return + Euribor − T-bill.
  Sample 1994-01 to the latest common month. Hold-out: **2010-01 onward**. In-sample: first
  month with a valid signal and volatility estimate (needs 24 months) to 2009-12.
- Signal (Moskowitz, Ooi and Pedersen 2012, monthly form): sign of the past 12-month cumulative
  excess return of each market, observed at month end t, held over month t+1. Volatility per
  market: exponentially weighted standard deviation of monthly excess returns, half-life 12
  months, at least 24 months of history, annualised. Raw weight w_i = sign_i × (0.40 / σ_i) / N.
- **V1 (primary):** N = 5 markets, raw weights scaled down so gross notional Σ|w_i| ≤ **2.0**
  (never scaled up). **V2:** same with cap **1.0**. **V3 (add-on, descriptive):** V1 plus crude
  (EIA held contract 2, real NYMEX, to 2024-03) and gold (World Bank monthly average price minus
  T-bill, signal lagged one extra month), N = 7, cap 2.0, sample ends 2024-03. Only V1 decides the
  verdict; V2 and V3 are reported. No other variant, lookback or parameter will be tried; any
  extra run is logged as a trial and labelled exploratory.
- Costs (base): 3 bps of notional per unit of |Δw| traded, plus 4 rolls a year per market at
  2 bps of |w| (round trip) per roll; equity-futures financing spread charged on **net long**
  equity-index notional only (long pays, short receives) at **0.30 % a year** (period-matched
  level, run 20261218T1200 unreviewed suggests 0.1 to 0.4 % for long backtests), sensitivity
  0 % and 0.65 %. Pessimistic cost set: 6 bps per unit traded, 4 bps per roll, spread 0.65 %.
- Account (for the stop test, monthly, pre-tax): equity leg = 70 % US + 30 % Developed Europe
  total return in USD, rebalanced monthly (proxy for a developed-world ETF); account return =
  equity return + overlay net excess − margin drag, with margin drag = c × (T-bill), c = 0.489
  (share held as IBKR cash for margin and buffer at a 10 % buffer, run 20261218T0300) as
  base and 0.343 (5 % buffer) as sensitivity. Stop: 20 % drawdown from peak, R2 restart on a
  month-end close above the 10-month average, at most one restart (`max_restarts=1`), compared
  with unstopped buy and hold of the same equity leg.
- After tax: `tools/backtest/cz_tax.split_account_projection` and the break-even search of run
  20261218T0300 (`data/reproject.py`), with V1's hold-out net excess as `overlay_excess`, for
  250 000, 500 000 and 1 000 000 CZK; `benchmark.py --grid` for the futures leg with
  `--active-small-sales-exemption 0`; `--project` with pessimistic / base / optimistic gross.
- Statistics: Sharpe of the overlay excess and of the account's active return; deflated Sharpe
  ratio with the honest trial count from `trials.md` plus this run's trials; t-statistic of the
  hold-out mean.
- Granularity check: number of micro contracts needed at 2x notional per account size, from the
  contract notionals in runs 20261217T1500 (reviewed) and 20261216T0900 (reviewed).

**Search plan.**
- Kinds of sources: peer-reviewed trend-following and managed-futures papers (JFE, JPM, FAJ,
  J. Portfolio Management, J. Alternative Investments), central bank or regulator work on CTA
  performance, index methodology pages (SG CTA, BarclayHedge) only as data descriptions, and the
  earlier EvilTrade runs.
- Key terms: "time series momentum post-publication performance", "trend following 2010s
  underperformance", "managed futures performance after 2008", "trend following number of
  markets diversification", "crisis alpha trend following equity drawdowns", "Hurst Ooi
  Pedersen century of evidence", "You can't always trend when you want", "trend following
  overlay equity portfolio".
- **Searches for the opposite answer** (that the overlay does beat buy and hold): "trend
  following works with few markets", "managed futures 2022 performance record", "trend overlay
  equity portfolio improves return", "time series momentum robust out of sample 2010-2024".
