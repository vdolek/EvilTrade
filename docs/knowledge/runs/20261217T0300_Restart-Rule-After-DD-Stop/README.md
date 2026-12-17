# Restart rule after the 20 % drawdown stop

- Run: 20261217T0300_Restart-Rule-After-DD-Stop
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-136 (P1, user), Q-018, Q-092   Decisions: D6, D1; user question U-19
- Research question: Which pre-registered restart rule after the 20 % drawdown stop (time-based, signal-based such as back above the 10-month average, drawdown recovery, reduced-size re-entry; absolute stop versus a stop relative to buy and hold) keeps most of the long-run return of an equity-like bot while still limiting losses, tested on US daily and ACWI-in-CZK data?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. For an equity-like bot (1x index exposure, the "beta leg" of every remaining candidate), a
     restart rule recovers most of the cost of "stop and stay in cash" (run 20261216T1800: median
     10-year terminal-wealth ratio 0.592 vs no stop, US daily). Expected median 10-year ratio vs
     no stop: never restart about 0.6; time-based re-entry after 6 months about 0.90 to 0.97;
     re-entry on the 10-month SMA about 0.92 to 1.00; half-size re-entry about 0.85 to 0.95;
     re-entry after a 20 % rebound from the trough about 0.90 to 0.98. Expected best: the
     10-month SMA re-entry, close to but not above no stop over the full sample.
  2. With a restart the account's loss is no longer capped at 20 %: two or more stops in one bear
     market (1929 to 1932, 2000 to 2003, 2007 to 2009) give a cumulative loss from the first peak
     of roughly 30 % to 45 % in the worst case. The user's intent "lose at most 20 %" and
     "restart automatically" cannot both hold; a cap on the number of automatic restarts (for
     example one restart, then wait for the user) is the expected compromise.
  3. A stop **relative to buy and hold** (stop when the bot's equity falls 20 % behind the
     benchmark's from the ratio's running peak) never triggers on a bot that is the index, and
     triggers rarely (expected 5 % to 25 % of 10-year windows) on an active equity rule such as
     the 10-month SMA timing rule; it measures "the bot is failing" rather than "the market fell",
     so it suits the kill rule but not the loss limit.
  4. No restart rule makes the stopped strategy beat buy and hold without a stop in the long run
     (consistent with Kaminski and Lo: stops lower expected return under a random walk and add
     value only with momentum).
- **Why this prior:** run 20261214T1800 (reviewed): after panic sales a pre-committed re-entry
  after 3 to 6 months or on the 10-month SMA cut the median cost to about −1.4 to +0.5 points a
  year; run 20261216T1800 (reviewed): never-restart stop cost 30 % to 40 % of the median 10-year
  result; Kaminski and Lo (2014) stopping premium negative under a random walk; equity bear
  markets often have several legs.
- **What would refute or change it:** (a) a restart variant with a median 10-year ratio clearly
  below 0.85 in both samples (then restarting does not rescue an equity-like bot with the
  stop); (b) a variant clearly above 1.0 in both the in-sample and the hold-out (stop plus
  restart adds return); (c) a worst cumulative loss under about 25 % for the restart variants
  (then the intent conflict in hypothesis 2 is small); (d) published evidence that drawdown-
  controlled or CPPI-style re-entry beats a static allocation net of costs; (e) the relative stop
  triggering in more than a third of 10-year windows for the SMA rule.
- **Own calculation (PROTOCOL 4.7), pre-registered:**
  - Underlying: (i) US total market, daily, Kenneth French library (Mkt-RF + RF), July 1926 to
    the latest month; in-sample 1926-07 to 2009-12, hold-out 2010-01 onward (same split as run
    20261216T1200); (ii) developed markets total market, monthly, French library, 1990-07 onward
    (out-of-sample market); (iii) MSCI ACWI net in CZK, monthly, 2001 onward (same source as run
    20261216T1800), if the endpoint still answers. No parameter is tuned on any sample; every
    parameter below is fixed now.
  - Strategy before the stop: 1x long the index (cash earns RF while flat). Stop: account equity
    at or below 80 % of its running peak at a close; exit at the next close (daily) or next
    month-end (monthly). After a restart the peak resets to the equity at the restart (a fresh
    20 % budget). Costs: 10 bps per switch (as run 20261211T0900 and the harness example). Tax:
    not applied in the window statistics (same for all variants and the benchmark); the net
    comparison uses `tools/benchmark.py`.
  - Variants (each a trial in `trials.md`):
    - R0 never restart (reference, already measured by run 20261216T1800; not a new trial);
    - R1 time: re-enter 100 % 6 calendar months after the stop;
    - R2 signal: re-enter 100 % at the first month-end close after the stop at which the index
      is above its 10-month SMA of month-end closes;
    - R3 half size: re-enter 50 % 3 months after the stop, 100 % 12 months after the stop;
    - R4 rebound: re-enter 100 % when the index closes 20 % above its lowest close since the stop;
    - R2c capped: R2, but at most one automatic restart per 5 years; a second stop within 5 years
      of the first waits (stays flat) until the 5 years have passed and then applies R2.
  - Relative stop test (U-19): strategy S = 10-month SMA long/cash timing rule on the same
    index (already registered); relative stop when S's equity divided by buy-and-hold equity
    falls 20 % below its running peak; measured in rolling windows (no restart; descriptive
    hit rate) and compared with the absolute stop's hit rate on S.
  - Measures: rolling windows starting every month of 5 and 10 years (peak measured from the
    window start): median, 10th percentile and mean of the terminal-wealth ratio vs no stop;
    share of windows with ratio ≥ 1; share of windows with a stop; mean number of stops per
    window; share of time out of the market; worst loss from the window's starting capital and
    worst drawdown from the running peak (across all stops). Full-sample CAGR, volatility, maximum
    drawdown and Sharpe for each variant in-sample and hold-out.
  - Success criterion for recommending a variant: the highest median 10-year ratio in the US
    in-sample sample, provided it is at least 0.90 there **and** in the hold-out and in the
    developed-market sample; ties (within 0.02) broken by the smaller worst cumulative loss.
    If none reaches 0.90, recommend none and say the stop itself is the problem.
  - Deflated Sharpe ratio with the honest trial count from `trials.md` for the chosen variant.
- **Search plan:** (1) peer-reviewed stop-loss and re-entry evidence: Kaminski and Lo (2014),
  Lo and Remorov (2017), Han, Zhou and Zhu "Taming momentum crashes" (stop-loss on momentum);
  (2) drawdown-constraint theory: Grossman and Zhou (1993), Cvitanić and Karatzas (1995), CPPI
  (Black and Perold 1992) and its gap risk; (3) trend re-entry evidence: Faber (10-month SMA),
  Zakamulin on moving-average timing out of sample; (4) **opposite answer**: "stop-loss re-entry
  whipsaw underperformance", "drawdown control reduces returns", "CPPI cash lock", and evidence
  that time-based or signal-based re-entry adds nothing or loses after costs; (5) the data pages
  (French library, MSCI). Key terms: "stop-loss rule re-entry", "drawdown control portfolio
  insurance", "CPPI cash-lock", "moving average timing out-of-sample", "stop-loss momentum crash".
