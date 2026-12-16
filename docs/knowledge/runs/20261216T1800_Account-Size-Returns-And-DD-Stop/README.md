# Account size, return estimates and the 20 % drawdown stop

- Run: 20261216T1800_Account-Size-Returns-And-DD-Stop
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Inbox P1 (return estimates per account size, direction change 2), Q-018, Q-092, Q-031   Decisions: D1, D6
- Research question: For each candidate still considered (today's 03:00 and 09:00 runs, the momentum tilt, buy and hold), what return range after costs and Czech tax does `tools/benchmark.py --project` give at 250 000, 500 000 and 1 000 000 CZK, how often would the 20 % drawdown stop trigger at 1x leverage, and which account size should be recommended?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. Account size between 250 000 and 1 000 000 CZK does **not** change the net return of any
     candidate relative to buy and hold in a material way: futures costs are per contract
     (about 2 bps per round trip at every size), and the only fixed costs (market data of at most
     a few USD a month, a one-off data purchase of about USD 100 to 125) cost under about
     0.3 points a year at 250 000 CZK and under 0.1 at 1 000 000 CZK. Size matters only through
     granularity (whole contracts at 1x). Expected recommendation: no account size is justified
     for live money **for return**, because no candidate beats buy and hold in the base case; if
     the user still wants a live bot, the smallest size that allows 1x granularity of the chosen
     contracts (about 250 000 CZK) and not more.
  2. The 20 % drawdown stop and the return goal pull in opposite directions: a candidate with
     equity-like return (buy and hold of the index, a 1x index future, a momentum tilt, the
     last-half-hour overlay on a 1x index future) has equity-like volatility (about 15 % to 20 %)
     and will hit a 20 % drawdown from peak often: expected roughly 10 % to 25 % of 1-year
     windows, 30 % to 50 % of 3-year windows and 40 % to 65 % of 5-year windows on long histories.
     A low-volatility candidate (1x diversified trend book, about 3 % to 4 % volatility; overnight
     "buy the dip", about 4 % volatility) will almost never hit it, but earns far less than the
     index.
  3. "Stop and stay flat" (the harness default until a restart rule exists) costs an
     equity-like candidate about 1 to 3 points a year of expected return over 5 to 10 years
     compared with no stop; the stop does not improve long-run return for a random-walk-like
     asset.
- **Why this prior:** today's 03:00 and 09:00 runs (unreviewed) found no short-horizon or trend
  rule that beats buy and hold at 1x; per-contract futures pricing (run 20261216T0300,
  unreviewed); the analytic result for the maximum drawdown of a Brownian motion with drift
  (drawdown probability grows with sigma and horizon and falls with drift); world equities had
  drawdowns of 20 % or more in 2000 to 2003, 2008 to 2009, 2011, 2020 and 2022.
- **What would refute or change it:** (a) historical 1-, 3- and 5-year hit rates for a broad
  equity index well below the ranges above (for example under 20 % for 5-year windows); (b)
  peer-reviewed evidence that a 20 % drawdown stop-loss on an equity index raises long-run
  return (stop-loss literature such as Kaminski and Lo); (c) a fixed cost that does not scale
  with the account (for example a commission minimum or a data fee) large enough to make
  250 000 CZK clearly worse than 1 000 000 CZK; (d) a candidate whose base case beats buy and
  hold after Czech tax at some size.
- **Own calculation (PROTOCOL 4.7), pre-registered:** this run tests no new trading signal; it
  measures how often a fixed risk rule (stop all trading when equity falls 20 % from its running
  peak, then stay in cash at the risk-free rate) would have triggered, and what it cost.
  - Series: (i) US total market, daily, Kenneth French data library (Mkt-RF + RF), July 1926 to
    the latest month; (ii) developed-markets total market, monthly, French library (Mkt-RF + RF),
    July 1990 to the latest month; (iii) AQR TSMOM factor scaled to 1x (÷3.84) plus RF, monthly,
    1985/1990 to the latest month, as computed in run 20261216T0900 (unreviewed); (iv) synthetic
    paths (normal daily returns) for each candidate's pessimistic, base and optimistic return and
    volatility, 10 000 paths, fixed seed.
  - Measures: share of rolling windows (start every month) of 1, 3 and 5 years in which the
    drawdown from the running peak (measured from the window start, the live account's
    inception) reaches 20 %; terminal-wealth ratio "stop and stay flat" vs "no stop" over 5 and
    10 years (median and mean); sensitivity at 2x and 3x gross exposure (daily rebalanced,
    financing at RF) because the user asked on 2026-12-16 for leverage up to 2x to 3x to be
    tested, marked as a sensitivity case only.
  - No parameter is tuned; the 20 % level is the user's rule. Logged in `trials.md` as a
    measurement of the user's risk rule, not as a candidate strategy.
  - Success criterion: none (descriptive); the result refutes hypothesis 2 if the 5-year hit rate
    of the broad equity series is below 20 %.
- **Return estimates:** take each candidate's pessimistic / base / optimistic gross return from
  the reviewed "Return over time" table of `BENCHMARK.md` and from today's unreviewed runs (marked
  as such); run `benchmark.py --project` at 250 000, 500 000 and 1 000 000 CZK for 1, 3, 5 and
  10 years with the venue's costs (IBKR futures: per-contract commission; ETFs at Trading 212 or
  IBKR) and the user's tax facts (no 100 000 CZK exemption, U-14; futures never exempt), plus the
  `--grid` and break-even in bps per round trip for the futures candidates.
- **Search plan:** (1) peer-reviewed drawdown theory: Magdon-Ismail et al. 2004 (maximum
  drawdown of a Brownian motion), Grossman and Zhou 1993 (investment under a drawdown
  constraint); (2) **opposite answer**: stop-loss rules that add value (Kaminski and Lo 2014
  "When do stop-loss rules stop losses?", Lo and Remorov 2017), and evidence that equity
  drawdowns of 20 % are rare; (3) primary data pages (French data library, AQR data sets, MSCI
  ACWI factsheet for maximum drawdown); (4) IBKR fee pages for commission minimums, market data
  fees and interest on idle cash, Eurex/CME contract specifications for granularity at each
  account size. Key terms: "maximum drawdown Brownian motion expected", "stop-loss rules
  momentum returns", "drawdown constraint portfolio", "probability of drawdown 20 percent
  equity", "IBKR market data fees non-professional".
