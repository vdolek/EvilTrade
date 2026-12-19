# Stop form: absolute versus relative to buy and hold

- Run: 20261219T0300_Stop-Form-Absolute-vs-Relative
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-168, Q-145, Q-018   Decisions: D6, D1 (user answers U-19, U-23)
- Research question: Which live stop form (absolute 20 % from peak with one restart, a calibrated stop relative to buy and hold, both, or no automatic stop for an ETF-based core) best fits the user's rules and return goal, and at what calibrated threshold does a relative kill rule stop a strategy with a true 1 to 2 point edge in at most 10 % of 10-year windows?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. **Calibration (Q-145).** Model the bot's log wealth relative to buy and hold as a
     Brownian motion with drift μ (true edge) and volatility σ (tracking error). For a kill rule
     on the drawdown of relative wealth from its running peak (the U-19 form), the threshold that
     kills a +1 point edge in at most 10 % of 10-year windows is expected at about 1.6 to 2.0
     × σ√10 (about 5 to 6 σ): for σ = 5 % about 25 % to 30 % relative drawdown, for σ = 10 %
     about 50 % or more. A cumulative-shortfall form (relative wealth below its start) needs a
     lower threshold (about 1.2 to 1.5 × σ√10). At those thresholds a **zero-edge** strategy is
     killed in only about 12 % to 25 % of 10-year windows and a −2 point strategy in about 25 %
     to 45 %: a relative kill rule calibrated not to kill good strategies has low power and
     catches only gross failure (edge about −5 points a year or worse, or a bug).
  2. **ETF core.** For a design whose core is the benchmark itself (1x index ETF, possibly with
     an overlay), a relative stop never fires on the core, and the absolute 20 % stop with one
     restart (R2-1) costs the core about 17 % to 50 % of buy and hold's median 10-year result
     (reviewed run 20261218T0300) while also contradicting the user's own stated behaviour
     (he would not sell in a crash, U-11). Expected recommendation: **no automatic absolute stop
     on an ETF core**; the account-level 20 % drawdown becomes an alert to the user; the
     automatic kill applies only to the active part (overlay or strategy sleeve), measured
     relative to buy and hold with the calibrated threshold, and on a kill the bot falls back to
     the benchmark, not to cash.
  3. **Active non-core strategy** (for example a futures diversifier with low equity beta): keep
     the absolute 20 % stop with R2-1 as the hard loss limit (it rarely fires on low-volatility
     designs) **plus** the calibrated relative kill rule as the "does it beat buy and hold" test,
     i.e. "both".
  4. On historical data, the 10-month-average timing rule (the stand-in for an equity-like
     active rule, tracking error about 8 % to 10 %) with the calibrated relative kill falling
     back to buy and hold keeps at least 0.95 of its own unstopped median 10-year result,
     whereas the uncalibrated 20 % relative stop (run 20261217T0300) killed it in 79 % to 98 %
     of 10-year windows.
- **Why this prior:** reviewed runs 20261217T0300 (flat 20 % relative stop killed a timing rule
  in 79 % to 98 % of 10-year windows; restart rules miss the 0.90 bar) and 20261218T0300 /
  20261218T1500 (R2-1 leaves buy and hold flat from 2016); first-passage and maximum-drawdown
  theory for Brownian motion (the maximum drawdown of a driftless Brownian motion over T has a
  mean of about 1.25 σ√T); Van Hemert et al. (2020) on drawdown rules as edge-loss detectors;
  manager-termination evidence (fired managers did not underperform afterwards) suggests that
  performance-based kill rules mostly react to noise.
- **What would refute or change it:** (a) a calibrated threshold below 3 σ (then the relative
  rule is far more practical than expected); (b) a zero-edge kill rate above 40 % at the
  calibrated threshold (useful power); (c) non-normal active returns (bootstrap of the timing
  rule's real active returns) that move the calibrated threshold by more than a quarter;
  (d) published evidence that drawdown-based or underperformance-based termination of
  strategies or managers improves subsequent net returns; (e) historical results where the
  absolute stop on an ETF core keeps at least 0.90 of buy and hold in all samples (then
  dropping it is not needed).
- **Own calculation (PROTOCOL 4.7), pre-registered:**
  - Part A, Monte Carlo (no market data): monthly steps, 10-year horizon, 200 000 paths per cell,
    seed fixed; edge μ ∈ {+2, +1, 0, −1, −2, −4} points a year (arithmetic on log relative
    wealth), tracking error σ ∈ {2, 4, 6, 8, 10, 12} % a year. Rule K1: kill when relative
    wealth is d below its running peak. Rule K2: kill when relative wealth is b below its start.
    For each σ find the smallest threshold (grid step 0.5 percentage point) with kill rate
    ≤ 10 % for μ = +1 and separately for μ = +2; report kill rates of all μ at those thresholds,
    and the median time to kill. Check K2 against the closed-form first-passage probability.
  - Part A2, non-normal check: block bootstrap (12-month blocks) of the real monthly active
    returns of the 10-month-average timing rule against US buy and hold (French monthly market
    + RF, 1927 to latest, 10 bps a switch), demeaned and shifted to μ = +1, 0, −2; compare the
    kill rates at the Part A thresholds for that series' σ.
  - Part B, form comparison on history (French US daily 1926-07 to 2009-12 / 2010-01 onward,
    developed monthly 1990-07 onward, same inputs and sha256 as runs 20261217T0300 and
    20261218T0300), 10-year windows starting every month, 10 bps a switch, no tax in window
    statistics: designs D-core (1x index) and D-sma (10-month-average timing rule); forms
    F0 none, F1 absolute 20 % with R2-1 (second stop = flat, "waits for the user"), F2 relative
    K1 at the Part A threshold for μ = +1 and the design's σ, on kill fall back to 1x index,
    F3 = F1 and F2 together. Measures: median and 10th percentile of the 10-year result vs
    plain buy and hold, share of windows with a stop or kill, worst loss from the window start
    within 5 years, mean number of events that need the user.
  - Success criterion for the recommended form: for D-core, median 10-year ratio ≥ 0.95 in all
    samples; for an active design, the form that keeps the lowest kill rate for μ ≥ +1 while
    killing μ ≤ −2 most often; ties go to the simpler rule. All rules are logged in `trials.md`
    before results are read; F2 is a risk rule, not a strategy, and is marked descriptive.
- **Search plan:** (1) relative-performance / drawdown kill rules: Van Hemert et al. "Drawdowns"
  (2020); Bailey and López de Prado "Stop-outs under serial correlation and the triple penance
  rule" (2015); Magdon-Ismail et al. "On the maximum drawdown of a Brownian motion" (2004);
  (2) manager-termination evidence: Goyal and Wahal (2008), Stewart et al. (2009); (3) drawdown
  control theory: Grossman and Zhou (1993), Chekhlov, Uryasev and Zabarankin (2005), Kaminski
  and Lo (2014); (4) **opposite answer**: "drawdown-based capital allocation improves
  performance", "stop trading strategy after drawdown improves returns", "manager termination
  performance improvement", "tracking error budget breach rule"; (5) MiFID II / ESMA guidance on
  kill functionality only as context for what an automatic stop is for.
