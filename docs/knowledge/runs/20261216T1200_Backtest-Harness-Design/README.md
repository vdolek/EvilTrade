# Backtest harness design

- Run: 20261216T1200_Backtest-Harness-Design
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Inbox P1 (backtest harness, direction change 2), Q-016, Q-117   Decisions: D6
- Research question: What design of a reproducible backtest harness in `tools/backtest/` (cost and slippage model per venue, Czech tax, walk-forward and out-of-sample split, trial register, deflated Sharpe ratio, paper-to-live haircut) does the evidence on backtest pitfalls support, and what minimal version can be built now?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** The literature supports a harness that (1) enforces by
  construction that a signal computed from bar *t* is executed no earlier than the next bar
  (open or close of *t+1*), so look-ahead is impossible by default; (2) charges costs per fill
  from a venue table (commission per contract or per cent, half spread, a slippage term) and
  Czech tax per calendar year without loss carry-forward, reusing `tools/benchmark.py`
  parameters; (3) reports the probabilistic and deflated Sharpe ratio with the trial count of
  `trials.md`, plus a walk-forward or held-out out-of-sample split fixed before the run; and (4)
  applies a paper-to-live haircut of roughly a third to a half of the backtest Sharpe ratio (or
  2 to 4 points a year of return) before any comparison with buy and hold. Combinatorial
  purged cross-validation and PBO are useful for parameter grids but not required for the
  minimal version. Expected: a minimal module of a few hundred lines in standard Python plus
  pandas/numpy, with unit tests that reproduce published numbers (PSR/DSR example of Bailey and
  Lopez de Prado) and a look-ahead test, and one example run that replicates an existing trial
  (10-month SMA on the US market, run 20261211T0900) rather than testing a new rule.
- **Why this prior:** runs 20261211T0900 and 20261214T1200 already found DSR, minimum track
  record length, PBO and haircuts (Harvey and Liu) to be the standard tools; McLean and Pontiff
  report sizeable post-publication decay; practitioner frameworks (backtrader, zipline,
  NautilusTrader) all execute orders on the next bar or event by default.
- **What would refute or change it:** (a) evidence that walk-forward or simple hold-out
  testing is unreliable enough that the harness must use CPCV/PBO from the start; (b) evidence
  that backtest statistics carry almost no information about live results (e.g. very low R²
  between in-sample and out-of-sample Sharpe in large samples of real strategies), which would
  push the haircut well above one half and make the harness mainly a refutation tool; (c)
  evidence that a mature open-source framework with suitable licence already covers costs,
  futures rolls and walk-forward well enough that building our own is not worth it; (d)
  evidence that next-bar execution is itself biased for the relevant horizons (e.g. closing
  auction versus next open), which would change the default fill rule.
- **Search plan:** peer-reviewed and SSRN papers: Bailey and Lopez de Prado (deflated Sharpe
  ratio, 2014), Bailey, Borwein, Lopez de Prado and Zhu (PBO, 2017), Harvey and Liu
  (backtesting, 2015), Harvey, Liu and Zhu (2016, t > 3), Arnott, Harvey and Markowitz
  ("A backtesting protocol in the era of machine learning", 2019), McLean and Pontiff (2016),
  Suhonen, Lennkh and Perez (2017, quantitative strategy backtests vs live), Wiecki et al.
  (2016, Quantopian "all that glitters is not gold"), survivorship (Elton, Gruber and Blake
  1996; Brown et al. 1992), futures roll construction (back-adjusted continuous contracts).
  Official documentation of open-source frameworks (backtrader, zipline-reloaded,
  NautilusTrader, vectorbt) for default fill rules, cost models and licences. The repository's
  BENCHMARK.md and benchmark.py for costs and tax. **Opposite-answer searches:** "backtest
  Sharpe ratio predicts out-of-sample performance" (evidence that backtests are informative,
  i.e. a smaller haircut), "walk-forward analysis criticism overfitting" and "cross-validation
  versus walk-forward backtest comparison" (evidence that walk-forward is the wrong default),
  and "open-source backtesting framework futures roll commission model" (evidence that building
  our own is unnecessary).
- **Own code (PROTOCOL 4.7):** no new candidate rule is tested. The example run replicates an
  existing trial (10-month SMA long/cash on the Ken French US market, monthly, 1927 onwards,
  10 bps per switch, as in run 20261211T0900) to validate the harness; success criterion: the
  harness reproduces that run's tracking error of 12.1 points and 47 % of losing calendar years
  to within rounding. The row in `trials.md` will be marked as a harness validation of an
  already registered rule, not a new trial.
