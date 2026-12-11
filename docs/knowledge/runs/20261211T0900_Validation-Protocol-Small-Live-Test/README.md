# What can a small live test prove? Validation protocol for EvilTrade

- Run: 20261211T0900_Validation-Protocol-Small-Live-Test
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-007, Q-016   Decisions: D6, D1
- Research question: What can a live test with 1 000 to 5 000 CZK and 12 or fewer round trips a year statistically prove, and what validation ladder and pre-registered kill and scale-up criteria should D6 adopt?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: A live test of this size and frequency **cannot prove an
  edge** in any reasonable time. With a yearly volatility of about 15 % and a true edge of
  1 to 5 points a year over the benchmark, the standard error of the mean excess return after
  T years is about sigma_te / sqrt(T); with a tracking-error volatility of 10 to 15 % a
  2-sigma detection of a 2-point edge needs on the order of 100 years, and even a 5-point edge
  needs about 16 to 36 years. The number of round trips does not help, because the noise is
  driven by calendar time, not by trade count. So the live test can only verify **mechanics**
  (orders, fills, slippage against the model, data feed, error handling, tax records,
  uptime) and can only **kill** (stop on a pre-defined loss, drawdown or implementation
  shortfall), never confirm an edge. Statistical evidence of edge has to come from long
  out-of-sample history with corrections for multiple testing (deflated Sharpe ratio,
  probability of backtest overfitting, White's reality check / Hansen SPA, t > 3 hurdle),
  and even that is weak for a single-index rule. The expected D6 recommendation: a ladder of
  (1) pre-registered rule from published literature, (2) long-history backtest with costs and
  Czech tax, deflated Sharpe and a cap on the number of variants tried, (3) paper trading of
  1 to 3 months for mechanics, (4) micro live with 1 000 to 5 000 CZK for 6 to 12 months with
  mechanical and implementation-shortfall criteria, (5) scale-up decided on mechanics and on
  the absence of kill triggers, not on returns, with the passive benchmark as the default.
- Why this prior: Basic statistics of mean estimation (the "minimum track record length" of
  Bailey and López de Prado; Sharpe ratio standard error by Lo 2002), run 0300's finding that
  backtest Sharpe barely predicts live results, and runs 0300 / 0600 of today that found no
  credible single-index edge of 1 to 5 points.
- What would refute or change it: (a) a credible method that shortens the needed horizon
  materially for a low-frequency strategy (e.g. testing on many independent assets at once,
  or using per-trade information so that 12 trades a year carry more than one year of
  information); (b) peer-reviewed evidence that paper trading or short live periods predict
  long-run live performance; (c) practitioner or regulator guidance (ESMA RTS 6, FCA
  algorithmic trading reviews) that sets a different testing standard that is achievable at
  this scale; (d) Bayesian or sequential testing approaches (e.g. SPRT) that allow an earlier
  decision with acceptable error rates.
- Search plan:
  - Kinds of sources: peer-reviewed statistics and finance papers (Lo 2002 Financial
    Analysts Journal; Bailey and López de Prado on the deflated Sharpe ratio and minimum track
    record length, Journal of Portfolio Management / Journal of Risk; Bailey, Borwein,
    López de Prado, Zhu on the probability of backtest overfitting, Journal of Computational
    Finance; Harvey and Liu "Backtesting" JPM 2015; White 2000 Econometrica; Hansen 2005;
    Wiecki et al. 2016 on Quantopian), arXiv / SSRN working papers, ESMA / EUR-Lex for
    RTS 6 (Delegated Regulation (EU) 2017/589) testing rules, FCA algorithmic trading review.
  - Key terms: "minimum track record length", "deflated Sharpe ratio", "probability of
    backtest overfitting", "standard error Sharpe ratio Lo 2002", "backtesting Harvey Liu
    haircut Sharpe", "reality check data snooping White", "paper trading live performance
    predictive", "sequential probability ratio test trading strategy", "RTS 6 testing of
    algorithms conformance testing".
  - Searches for the opposite answer: "short track record sufficient to detect skill",
    "Bayesian evaluation of trading strategy short sample", "sequential test trading strategy
    early detection of edge", "paper trading predicts live trading performance".
  - Own calculation in `data/`: power analysis (years needed for given edge, tracking-error
    volatility, alpha and power), minimum track record length from the Bailey-López de Prado
    formula, and what a 2 000 CZK account can detect in money terms (slippage per trade
    against the model) in one year with 12 round trips.
