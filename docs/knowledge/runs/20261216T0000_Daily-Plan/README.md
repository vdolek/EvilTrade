# Daily plan 2026-12-16

- Run: 20261216T0000_Daily-Plan
- Status: reviewed
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261215T2100_Daily-Review](../20261215T2100_Daily-Review/README.md)
  exists (`Status: complete`). All six research runs planned for 2026-12-15 exist and are
  `reviewed`; none is missing, `failed`, stuck `in progress` or `needs rework`. No `run/*`
  branch on origin (checked 00:05 Prague). Nothing to carry over.
- **Direction change after the review.** The review pushed at about 21:00; afterwards the user
  changed the direction in the project thread (21:25 to 21:34 Prague), answering U-16 with a new
  option. The changes are already in the repository: PROTOCOL 4.6 (goal, account up to
  500 000 CZK, 1 000 000 CZK at most, 20 % drawdown stop, leverage at most 1x, data budget,
  CFDs excluded) and 4.7 (own backtests, trial register `trials.md`), BENCHMARK standard sizes
  250 000 / 500 000 / 1 000 000 CZK (commits 259a1c2, 05e6a2d, d94a778, c2bc504), and seven
  Inbox lines in `open-questions.md`, four of them new P1 questions. `DECISIONS.md` does not
  record them yet; **tonight's review should** (user constraints, U-16 answer, D1/D3/D6 status).
  This plan already follows PROTOCOL 4.6 and treats the four Inbox P1 lines as P1.
- The review's suggestions (Q-110 momentum ETF tilt, Q-113 BTC share, wrap-up if the user picks
  a or d) were written before the direction change. The user picked neither a nor d; Q-110 and
  Q-113 are passive-portfolio questions that no longer serve the main goal (a bot that beats
  buy and hold), so they are not scheduled today. Q-105, Q-106, Q-107 and Q-117 are folded into
  the slots below.

## Rationale

The leading options were built for accounts of 2 000 to 100 000 CZK: D1 (active part) "no
active bot beats buy and hold" (medium), D3 "intraday ruled out at all four account sizes",
D2 "no futures in the test phase". The new limit of 500 000 to 1 000 000 CZK changes the cost
side (IBKR micro and mini futures about 2 to 3 bps per round trip, several markets in
parallel), and the user now allows and expects own historical tests. Today therefore:

1. re-examines the edge evidence at the new account sizes, for short horizons (03:00) and for
   the strongest position-horizon candidate, self-run futures trend following (09:00, devil's
   advocate);
2. builds the two things every later strategy run needs: free historical data (06:00) and a
   reproducible backtest harness (12:00), both P1 and the Backtesting pillar is due by
   2026-12-17;
3. covers the overdue Infrastructure pillar with the operating design of an autonomous IBKR bot
   (15:00), now in scope because the user wants a bot;
4. turns the results into return estimates per account size under the 20 % drawdown stop and
   1x leverage (18:00, the fourth Inbox P1).

**Devil's-advocate direction:** yesterday's target was a negative lean (D3 "intraday can never
work"), so today attacks a **positive** lean: the optimistic assumption behind the new
direction that a self-run futures bot at 500 000 to 1 000 000 CZK, free of fund fees, beats buy
and hold in return. Trend following is the target because it is the family with the most
published evidence and the one the larger account makes newly feasible (a diversified set of
micro futures).

Pillars today: Strategies 2, Backtesting and data 2, Infrastructure 1, Risk management 1.
3-day window: Platforms and fees, Markets and products and CZ regulation and taxes were covered
on 2026-12-15 and stay within the window until 2026-12-17.

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261216T0300_Short-Horizon-Edges-At-500k-1M` | Strategies | Inbox P1 (direction change 2, "which strategies of any horizon"), Q-106, Q-107 / D1, D3 | At 250 000 to 1 000 000 CZK with IBKR micro and mini futures costs (about 2 to 3 bps per round trip, several markets in parallel, leverage at most 1x), does any intraday or swing strategy have independent, post-publication, net-of-cost evidence of beating buy and hold in return after Czech tax, and does the larger account change the "edge below cost" verdict of run 20261215T0300? | no |
| 06:00 | `20261216T0600_Free-Historical-Data-For-Backtests` | Backtesting and data | Inbox P1 (historical data), Q-107 / D6 | What historical data (intraday and daily; index and commodity futures, FX, crypto, ETFs) can a Czech natural person get free or for a one-off of at most about USD 100, with a licence that allows private backtests, how far back, and how clean? | no |
| 09:00 | `20261216T0900_DA-Self-Run-Futures-Trend-Bot` | Strategies | Inbox P1 (direction change 2), Q-031 / D1, D2, D3 | Devil's advocate against the positive lean "a self-run diversified futures trend-following bot at 500 000 to 1 000 000 CZK (micro futures, 1x leverage, no fund fees) beats buy and hold in return after costs and Czech tax". | **yes** (positive lean) |
| 12:00 | `20261216T1200_Backtest-Harness-Design` | Backtesting and data | Inbox P1 (backtest harness), Q-016, Q-117 / D6 | What design of a reproducible backtest harness in `tools/backtest/` (cost and slippage model per venue, Czech tax, walk-forward and out-of-sample split, trial register, deflated Sharpe ratio, paper-to-live haircut) does the evidence on backtest pitfalls support, and what minimal version can be built now? | no |
| 15:00 | `20261216T1500_IBKR-Autonomous-Bot-Operations` | Infrastructure | Q-105, Q-092 / D4, D6 | What operating design does a fully autonomous bot at IBKR Ireland need for a Czech natural person (API choice, self-hosted server, session and reconnect handling, order idempotency, position reconciliation, kill switch incl. the 20 % drawdown stop, alerting, market-data subscriptions and their cost), and what are the documented failure modes? | no |
| 18:00 | `20261216T1800_Account-Size-Returns-And-DD-Stop` | Risk management | Inbox P1 (return estimates per size), Q-018, Q-092, Q-031 / D1, D6 | For each candidate still considered (today's 03:00 and 09:00 runs, the momentum tilt, buy and hold), what return range after costs and Czech tax does `tools/benchmark.py --project` give at 250 000, 500 000 and 1 000 000 CZK, how often would the 20 % drawdown stop trigger at 1x leverage, and which account size should be recommended? | no |

## Slot notes

**03:00 Short-horizon edges at 500k to 1M CZK.** New versus run 20261215T0300 and
20261215T0600: the account is 5 to 10 times larger, so several micro or mini contracts and
several markets can run in parallel, and minimum-size constraints fall away; the question is
whether that changes anything beyond diversification, since costs per round trip do not fall
with size.
- Which intraday or swing rules have post-publication, net-of-cost out-of-sample evidence on
  liquid futures (index, rates, commodities, FX), crypto perpetuals excluded unless on a
  regulated exchange? Include Q-106 (factor-zoo intraday signals, Aleti, Bollerslev and
  Siggaard 2025) and Q-107 (thresholded last-half-hour momentum after 2020).
- Is there evidence of capacity or cost advantages at 0.5 to 1M CZK versus 100k, or only of
  diversification across markets (more independent bets)?
- Base rate: regulator or broker statistics on retail futures day traders (CFTC, ESMA, academic
  data sets).
- Run the strategy checklist (PROTOCOL 4.4) and `--project` for any survivor.
- Sources: peer-reviewed and NBER/SSRN papers, CME and Eurex contract specs and fee lists, IBKR
  commission pages, regulator statistics.

**06:00 Free historical data for backtests.** Not covered before beyond free end-of-day ETF
data (run 20261212T1800).
- Free or cheap sources per asset class: exchange data (Eurex, CME DataMine), broker history
  through the IBKR API (limits, depth of history, licence for private use), crypto exchanges
  (Binance, Kraken, Coinbase public archives), FX (Dukascopy, HistData), daily futures
  (continuous contracts), academic data sets (Kenneth French, AQR, Pinnacle).
- Licence: is private backtesting allowed; may derived results and download scripts be
  committed to a public repository (PROTOCOL 4.6)?
- Quality: gaps, time zones, roll method, survivorship, bid/ask versus trades.
- Recommend one source per asset class and whether a paid one-off of at most about USD 100 is
  justified.
- Sources: official data-provider terms and documentation, exchange pages, academic data
  pages, papers that describe the data sets.

**09:00 Devil's advocate: self-run futures trend bot (positive lean).** New versus run
20261215T0600 (live trend funds earned about T-bills after fees): a self-run bot pays no 2/20
fees, can use micro futures at 0.5 to 1M CZK, but must keep leverage at 1x (funds typically run
higher notional), pays 15 % Czech tax every year on futures gains (no exemption) and bears the
20 % drawdown stop. The run should build the strongest case that it beats buy and hold, then
say whether that case survives.
- Gross trend premium after publication (Moskowitz, Ooi and Pedersen 2012 and later
  out-of-sample studies, Hurst, Ooi and Pedersen century of evidence, post-2010 decay) and what
  fees explained in the live-fund gap.
- How many micro or mini contracts and markets are needed for a diversified trend book at 1x
  notional and 500k to 1M CZK; does the 1x cap leave the strategy's volatility far below
  equity volatility, and therefore its return?
- Tax drag: futures gains taxed every year versus the benchmark's 3-year exemption; drawdown
  stop frequency at the strategy's historical drawdowns.
- Optional own backtest (PROTOCOL 4.7) only if free daily continuous futures data is already
  available; pre-register it, log trials in `trials.md`.
- Sources: peer-reviewed papers, SG/BTOP50 trend index data pages, IBKR and CME/Eurex fee
  pages, Czech income tax act (ITA s. 10, 4).

**12:00 Backtest harness design.** Q-016 was partly covered by run 20261211T0900 (deflated
Sharpe, PBO); new is the concrete design and a minimal implementation in `tools/backtest/`.
- Which pitfalls must the harness guard against by construction (look-ahead, survivorship,
  overlapping samples, roll gaps, time zones, multiple testing), and how do established open
  frameworks and the literature handle them (Bailey and Lopez de Prado, Harvey and Liu)?
- Cost model: commission, spread, slippage and fill rules per venue (IBKR futures, IBKR ETFs,
  Trading 212, crypto exchange), using `BENCHMARK.md` values; Czech tax via
  `tools/benchmark.py`.
- Validation: walk-forward scheme, out-of-sample hold-out, deflated Sharpe ratio from the trial
  register, paper-to-live haircut (Q-117: 2 to 4 points a year).
- Deliverable: design in the README, a minimal tested module in `tools/backtest/` with one
  example run on a small free data set; no strategy claims.
- Sources: peer-reviewed and SSRN papers on backtest overfitting, documentation of open-source
  backtest libraries (official docs only), the repository's own BENCHMARK.md.

**15:00 IBKR autonomous bot operations.** Infrastructure last covered 2026-12-13 (overdue).
Q-105 was conditional on a bot being built; the user now wants one, so it is in scope.
- TWS API versus IB Gateway versus Client Portal Web API: authentication, daily restarts,
  session limits, two-factor rules for automated logins, pacing limits.
- Market-data subscriptions needed for futures and ETFs, their monthly cost for a
  non-professional, and whether delayed data suffices for the candidate horizons.
- Safety: order idempotency, reconciliation after reconnect, kill switch implementing the 20 %
  drawdown stop and 1x leverage cap, alerting, logging for Czech tax records.
- Documented failure modes and IBKR's own risk controls (auto-liquidation, margin rules).
- Sources: IBKR official API documentation and price lists, exchange rules, incident reports
  from regulators (ESMA, SEC) on algorithmic trading failures.

**18:00 Account size, return estimates and the drawdown stop.** Uses today's complete (but
unreviewed) runs as inputs, marking their claims as unreviewed (PROTOCOL 6.2).
- Pessimistic, base and optimistic gross return, volatility and drawdown for each candidate;
  `--project` at 250 000, 500 000 and 1 000 000 CZK for 1, 3, 5 and 10 years versus buy and
  hold, including Czech tax (no 100 000 CZK exemption, U-14).
- Probability that a 20 % drawdown from peak is hit within 1, 3 and 5 years at 1x leverage for
  each candidate (historical drawdowns plus a live-decay margin); what that means for the
  realistic return.
- Fixed costs that matter at these sizes (market data, minimum commissions); recommend an
  account size, or say that no size is justified.
- Sources: run outputs, `BENCHMARK.md`, risk-of-ruin and drawdown literature (peer-reviewed),
  broker fee pages.

## Questions for the user

None. (The direction questions were answered on 2026-12-15 between 21:25 and 21:34.)

## Inbox lines added

- Q-021 (reclassification of systematic trading as a business, health and social insurance)
  is P3 but becomes relevant at 500k to 1M CZK with an autonomous bot; one Inbox line asks the
  review to raise it.
