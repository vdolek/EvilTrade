# Forward paper test power: what 12 to 24 months of paper trading can detect, and which fresh evidence should replace it

- Run: 20261220T1200_Forward-Paper-Test-Power
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-179, Q-183   Decisions: D6, U-24 (direction B), D1
- Research question: What can a 12 to 24 month forward paper test of the two closest candidates (EU mid-cap momentum, trend overlay) detect, and which fresh out-of-sample evidence should any new candidate have to pass before live money?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. *Power.* The two candidates have an active (versus buy and hold) tracking error of about
     9.4 to 9.6 points a year (M1: TE 9.4 %, run 20261219T0600; overlay V1: active vol 9.55 pp,
     run 20261218T1500). With a true edge δ of 1, 2 or 3 points a year, a 12-month forward test
     shows a positive excess with probability of only about 54 %, 58 % and 62 % (24 months: 56 %,
     62 %, 67 %), against 50 % for a zero edge. The chance that the forward result alone is
     significant at 5 % one-sided is below 15 % even at δ = 3. Minimum track record length
     (Bailey and López de Prado) for an active Sharpe ratio of 0.1 to 0.3 is decades, not months.
  2. *Combined with history.* Appending 12 to 24 forward months to the 202-month hold-out moves
     the honest DSR (convention of run 20261219T1200: V = 0.0838 a year, N = 7) of M1 (0.49) or
     the overlay (0.19) to 0.95 with a probability below 5 %, even if the hold-out Sharpe ratio
     were the true one. A forward paper test therefore cannot pass the D6 gate within 2 years;
     it can mostly falsify gross mistakes (implementation, data, costs), not establish an edge.
  3. *Fresh evidence.* Cheaper and stronger evidence than waiting exists: (a) other regions in
     free data never used by EvilTrade trials (French North America, Japan, Asia Pacific ex
     Japan size x momentum portfolios, 1990+), (b) long histories in the literature (two
     centuries of momentum, a century of trend), (c) multi-country factor databases (JKP). Their
     weakness is that momentum and trend are already published everywhere, so they test
     generality, not freshness. I expect the cross-region test of the M1 rule (below) to show a
     positive but weaker gross edge outside Europe and near zero or negative in Japan, and,
     after a cost haircut, no region with t ≥ 2 over 2010+.
  4. *Protocol.* A minimal forward protocol for direction B is still useful for engineering and
     cost measurement (fills, slippage, data errors), with fixed universe, rebalance day, log
     fields and end rules; its evidential weight is small and must be stated to the user.
- **Why this prior:** the standard error of a mean active return over T years is TE/√T, about
  9.5 / √2 ≈ 6.7 points a year for 24 months, three times the edges in question. Run
  20261219T1200 found that a 17-year hold-out needs an active Sharpe ratio of about 0.8 to pass,
  and the cross-trial spread is mostly noise. Asness, Moskowitz and Pedersen (2013) report weak
  momentum in Japan; momentum decays after publication.
- **What would refute or change it:** (1) a correct power calculation showing at least 50 %
  chance of crossing DSR 0.95 within 24 forward months at δ ≤ 3 points (would make B a real
  test); (2) literature showing that short out-of-sample or paper periods predict live
  performance well (e.g. high correlation of out-of-sample with later live Sharpe ratios);
  (3) a sequential or Bayesian design that reaches a decision in 24 months with acceptable error
  rates; (4) the cross-region test showing a net (after haircut) edge with t ≥ 2 in the pooled
  region average over 2010+, which would make M1 a stronger candidate than D1 now assumes.
- **Own test (pre-registered, PROTOCOL 4.7), trial X1:**
  - Rule: exactly the M1 rule, no parameters changed: equal mix of `ME2 PRIOR5` and `ME3 PRIOR5`
    from Kenneth French's regional `25_Portfolios_ME_Prior_12_2` files (value-weighted, monthly
    reformation, gross USD), applied separately to **North America, Japan and Asia Pacific ex
    Japan**. Benchmark: the Developed market (Mkt-RF + RF of `Developed_3_Factors`), as for M1;
    secondary: each region's own market.
  - Sample: each file's start (expected 1990-11) to the latest month; periods "full" and
    "2010-01 onward" (the hold-out window, here on regions never used).
  - Primary statistic: pooled equal-weight average of the three regional active log returns vs
    Developed, minus a cost haircut of **1.7 points a year** (base costs of run 20261219T0600:
    3 round trips x 2 sides x (0.10 % half-spread + 0.186 % fee) ≈ 1.72 %), with its t-statistic.
  - Success (M1's edge is general): pooled net active mean > 0 with t ≥ 2.0 over the full
    sample **and** > 0 over 2010+, and at least 2 of 3 regions net positive over 2010+.
    Failure: pooled net 2010+ ≤ 0 or t < 1 over the full sample. Anything between: inconclusive.
  - Registered in `trials.md` as one trial of family F7 (small-cap momentum). No tuning, no
    other variant; any added variant is reported as descriptive.
  - Evidence type: own (low). Not a live candidate (non-EUR stocks, different tax and costs);
    it tests whether the European result is part of a general pattern.
- **Power calculations:** own script in `data/` using `tools/backtest/dsr_honest.py`:
  analytic normal power for δ ∈ {0, 1, 2, 3} points, TE ∈ {9.4, 9.55}, T ∈ {1, 2, 3, 5, 10}
  years; Monte Carlo of the DSR after appending forward months to the hold-out; minimum track
  record length; posterior update of the JKP-style shrinkage after T forward years.
- **Search plan:** Bailey and López de Prado, "The Sharpe Ratio Efficient Frontier" (minimum
  track record length); the DSR paper; Harvey and Liu "Backtesting"; Wiecki et al. "All that
  glitters is not gold" (backtest vs out-of-sample on Quantopian algorithms); Asness,
  Moskowitz and Pedersen (2013); Geczy and Samonov (two centuries of momentum); Hurst, Ooi and
  Pedersen (century of trend); Jensen, Kelly and Pedersen (global factor data); Kenneth French
  data library pages for the regional files; IBKR paper trading and Trading 212 demo official
  pages for the protocol; a licence-clean daily price source for EU mid caps. **Opposite
  answer:** "short out-of-sample period predicts live performance", "paper trading results
  predictive", "sequential test strategy evaluation early stopping", "Bayesian updating short
  track record manager selection" (evidence that months can be informative).
