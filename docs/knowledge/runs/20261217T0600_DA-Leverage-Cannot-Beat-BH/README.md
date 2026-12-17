# Devil's advocate: can a strategy levered 2x to 3x beat buy and hold at equal risk?

- Run: 20261217T0600_DA-Leverage-Cannot-Beat-BH
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-127 (P1, user), Q-018   Decisions: D1, D3, D6
- Research question: Devil's advocate against the negative lean "no strategy levered 2x to 3x (trend book, overnight or short-horizon rules with high Sharpe but low return at 1x, risk-parity style mixes) beats buy and hold of the benchmark at equal volatility or equal drawdown after financing, margin, roll costs, Czech tax and the 20 % stop with today's restart rule".
- Devil's advocate: yes (target: the negative lean above, part of D1 "no active bot beats buy and hold for this user")

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** the target (negative lean) **survives**, but less cleanly
  than D1 suggests.
  1. Leverage at equal volatility turns the question into one about Sharpe ratios: a book levered
     to the benchmark's volatility beats it only if its Sharpe ratio after financing, roll and
     trading costs exceeds the equity index's by roughly (tax drag + extra costs) / volatility.
     Expected: the strongest published case (Asness, Frazzini and Pedersen, levered risk parity
     beating the market at equal volatility over 1926 to 2010) exists and is peer-reviewed, but
     rests heavily on the 1981 to 2020 bond bull market; Anderson, Bianchi and Goldberg-type
     critiques (borrowing costs, sub-period instability) cut it down; after 2010, and above all
     after 2022, a levered stock/bond mix trails equities at equal volatility.
  2. Time-series momentum at equal volatility: AQR's TSMOM factor had a Sharpe ratio of about 0.40
     after 2010 (run 20261216T0900), below equities, so levering it cannot beat equities after
     2010; and equal equity volatility needs about 4x to 5x notional, above the 3x the user
     allows.
  3. Equity plus a trend overlay (100 % equity + trend, Winton style) at 2x to 3x notional is the
     candidate most likely to break the target: expected to beat equities at equal volatility
     before 2010 and to roughly tie or trail after 2010.
  4. Czech tax: futures gains are taxed every year with no time test, while buy and hold is
     deferred and exempt after 3 years; expected drag 1 to 2 points a year at a 7 % index, enough
     to turn a small pre-tax win into a net loss.
  5. The 20 % stop: at equal volatility to equities a levered book hits the stop about as often as
     buy and hold (60 % to 80 % of 5-year windows); with one restart (run 20261217T0300, R2c) the
     stop costs it a similar 1 to 3 points a year.
  Expected verdict: no candidate beats buy and hold at equal risk after costs, tax and the stop in
  **both** the in-sample and the hold-out; at most one candidate wins before 2010 only.
- **Why this prior:** reviewed runs 20261215T0600 (active families are diversifiers, not return
  enhancers), 20261216T0900 (TSMOM Sharpe 0.40 after 2010 vs about 0.6 for equities; trend books
  already run at about 3.8x notional), 20261216T1800 (futures cash yield near zero below USD 100 000
  NAV; 2x buy and hold hits the stop in about 97 % of 5-year windows); unreviewed run
  20261217T0300 (no restart rule keeps 90 % of buy and hold); the 2022 stock/bond drawdown.
- **What would refute or change it:** (a) a candidate that, levered to the benchmark's
  volatility with leverage at most 3x, beats buy and hold by more than **1 point a year after
  financing and trading costs (before tax)** in both the in-sample and the hold-out of the own
  test, and still beats it after `benchmark.py` tax in the base case; then the target fails and
  D1 must change to "a levered diversified book may beat buy and hold at equal risk".
  (b) Peer-reviewed post-publication or live (net of fees) evidence that levered risk parity, a
  levered 60/40 or equity plus trend beat the equity index at equal volatility after 2010.
  (c) A live retail product (for example a UCITS "efficient core" 90/60 fund) whose net record
  beats its equity benchmark at similar volatility since launch. A win in only one sample, or a
  win before tax that disappears after tax, is reported as "target survives, weakened".
- **Own calculation (PROTOCOL 4.7), pre-registered:**
  - Data: Kenneth French US market (Mkt-RF, RF) monthly 1926-07 onward; FRED GS10 (10-year
    Treasury constant maturity, monthly) 1953-04 onward, bond total return approximated by
    re-pricing a 10-year par bond at the next month's yield (coupon = last yield, maturity
    10 − 1/12 years) plus nothing else; AQR TSMOM factor monthly (as run 20261216T0900); French
    developed market as a second equity series where TSMOM is used. All returns as excess over
    RF, then the financing and cost model below.
  - Split: in-sample start of data to 2009-12; hold-out 2010-01 to latest. Nothing tuned; every
    parameter fixed here.
  - Candidates (each a row in `trials.md`):
    - **L1 levered 60/40**: 60 % US equity + 40 % 10-year bond, monthly rebalance, scaled each
      month so its trailing 36-month volatility equals the equity index's trailing 36-month
      volatility (both known at the decision date), gross notional capped at 3x.
    - **L2 risk parity (2 assets)**: equity and bond weights inverse to their trailing 36-month
      volatility, then scaled as L1, cap 3x.
    - **L3 TSMOM at 3x**: the AQR TSMOM factor scaled to 3x gross notional (factor × 3 / 3.84),
      the most the user would allow (equal equity volatility would need more).
    - **L4 equity + trend**: 1x equity (developed markets for the TSMOM sample) plus TSMOM at
      1x notional (factor ÷ 3.84 ... i.e. 2x total notional), no further scaling; also reported
      at 3x total (TSMOM at 2x notional).
  - Benchmark at equal risk: buy and hold (1x) and buy and hold scaled to the candidate's
    realised volatility over the same sample (financed at the same cost if above 1x).
  - Costs: leverage via futures financed at RF + **0.30 %** a year on notional above 1x
    (sensitivity 0 % and 0.60 %); trading 3 bps per unit of notional traded including 4 quarterly
    rolls a year; cash of the account earns RF (money-market ETF case) and, as sensitivity,
    RF − 2 points (cash at IBKR below USD 100 000 NAV, run 20261216T1800).
  - Stop: user's 20 % drawdown from the account's peak at month-end, exit at that close, with the
    R2c restart of run 20261217T0300 applied to the strategy's own shadow equity (re-enter at a
    month-end close above its 10-month average, at most one automatic restart per 5 years).
  - Measures: CAGR, volatility, Sharpe, maximum drawdown in each sample; excess CAGR over buy and
    hold at equal volatility; probabilistic Sharpe ratio of the candidate against equity's Sharpe;
    share of 5-year windows with a stop; full-sample CAGR with stop and R2c. Then `benchmark.py
    --grid` and `--project` (futures: `--active-small-sales-exemption 0`) with the pessimistic,
    base and optimistic gross return derived from the results.
  - Success criterion for "the target fails": point (a) above.
- **Search plan:** (1) the strongest case: Asness, Frazzini and Pedersen "Leverage aversion and
  risk parity" (FAJ 2012), Frazzini and Pedersen "Betting against beta" (JFE 2014), Asness "Why
  not 100 % equities" (JPM 1996), Hurst, Ooi and Pedersen "A century of evidence on trend-following"
  (JPM 2017), Bhansali and others on risk parity; (2) **opposite answer**: Anderson, Bianchi and
  Goldberg "Will my risk parity strategy outperform?" (FAJ 2012), Novy-Marx and Velikov "Betting
  against betting against beta" (JFE 2022), risk parity in 2022, critiques of leverage costs and
  volatility drag of daily leveraged ETFs; (3) live records: UCITS "efficient core" 90/60 ETF
  factsheet (WisdomTree), US risk-parity ETF and fund factsheets; (4) costs: IBKR margin and
  interest pages, CME or Eurex material on the financing implied in index futures (implied
  repo / basis); (5) Czech tax of futures versus ETFs from reviewed runs (20261215T1800). Key
  terms: "leverage aversion risk parity", "risk parity performance 2022", "implied financing
  rate equity index futures", "efficient core 90/60 performance", "betting against beta
  replication transaction costs".
