# Manual-entry delay cost and safeguards for a monthly trend overlay

- Run: 20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Infrastructure
- Questions: Q-062, Q-071   Decisions: D4, D6
- Research question: In the "bot informs, user enters" design, how much does a delay of 1 to 5 trading days between a month-end signal and the manual order cost a 10-month SMA or 12-month momentum overlay on the global index, and which safeguards (reminders, missed-signal rule, reconciliation) does the manual step need?
- Devil's advocate: no
- Plan: today's plan row for 18:00 ([20261213T0000_Daily-Plan](../20261213T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The **expected** cost of a 1 to 5 trading-day delay between the
  month-end signal and the manual order is small: about 0 to 0.3 points a year for the
  10-month SMA and 12-month momentum overlays on MSCI ACWI in EUR/CZK (2000 to 2026), because
  these rules switch only about 0.7 to 1.5 times a year and a few days of drift around a switch
  is close to random in sign. The **dispersion** is larger than the mean: in single years or
  short windows a delay can move the result by 1 to 3 points either way (it is the same
  phenomenon as "rebalance timing luck"), so the backtest will show a noisy, non-monotone
  relation between delay and return, mostly not distinguishable from zero. The maximum drawdown
  changes by at most a few points. A daily-checked rule (Q-071) adds switches (whipsaws) and
  will not be better net of costs and tax than the month-end rule; it trades more often and
  needs the user more often, which is worse for a manual design. Safeguards: the literature and
  official guidance will support (a) a fixed execution window and a pre-committed missed-signal
  rule (execute at the next opportunity, no discretion), (b) reminders with escalation,
  (c) read-only reconciliation of intended against actual position after the window, (d) a
  per-lot tax record; the main risk of the manual step is not the delay but skipped or
  overridden signals (behaviour), which a few days of delay does not capture.
- Why this prior: run 20261212T1500 (reviewed) found 0.7 to 1.5 switches a year for these rules
  on ACWI and a switching cost dominated by the timing of a few episodes; the general result in
  the trend literature that monthly rules are insensitive to the exact rebalance day on average
  but sensitive in individual paths; run 20261213T1200 (unreviewed) found that investor
  behaviour around rule-based products costs more than mechanical frictions.
- What would refute or change it: (a) a mean delay cost above about 0.5 points a year at 3 to 5
  days, or a monotone, statistically clear deterioration with delay (would favour full
  automation at IBKR for rule-based variants and change D4 for them); (b) a delay that clearly
  improves results (would suggest the month-end close is a bad execution point, for example a
  turn-of-the-month effect); (c) peer-reviewed or regulator evidence that retail investors
  routinely fail to act on pre-committed signals at a high rate (would make the manual design
  weak regardless of the delay cost); (d) a daily-checked rule that beats the month-end rule
  net of costs.
- Search plan:
  - Data (primary): daily MSCI ACWI net index levels in EUR (msci.com index service, as in run
    20261212T1500, daily frequency) if accessible; fallback: daily FTSE/MSCI-based ETF prices
    or a daily equity index from a public source with stated licence; ECB daily CZK/EUR rates;
    Euribor / CZ money-market rates for cash. Raw data not stored in the repository (licence).
  - Calculations: own backtest in `data/`: month-end signal, execution at the close of trading
    day 0, 1, 2, 3, 5 (and 10 as a stress) after month end; full sample and subsamples;
    distribution of the per-switch and per-year difference; drawdown; a daily-checked SMA
    variant (200-day / 10-month equivalent) with and without a band; `tools/benchmark.py`
    grid and break-even for the switching frequencies found.
  - Literature: peer-reviewed or working papers on execution lag / implementation delay in
    moving-average and time-series-momentum rules (Zakamulin; Faber; Clare, Seaton, Smith and
    Thomas; Hurst, Ooi and Pedersen), "rebalance timing luck" (Hoffstein et al.), turn-of-the-
    month effect (Lakonishok and Smidt; McConnell and Xu), and evidence on human compliance with
    pre-committed plans and alert fatigue (behavioural finance, operations or medical alert
    literature as secondary).
  - Opposite answer searches: "execution delay destroys moving average timing returns", "trend
    following signal lag cost large", "turn of the month effect execution day matters", and
    "investors ignore trading signals / alert compliance low".
