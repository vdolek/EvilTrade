# Manual-entry delay cost and safeguards for a monthly trend overlay

- Run: 20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards
- Status: complete
- Model: claude-opus-5-5
- Pillar: Infrastructure
- Questions: Q-062, Q-071   Decisions: D4, D6
- Research question: In the "bot informs, user enters" design, how much does a delay of 1 to 5 trading days between a month-end signal and the manual order cost a 10-month SMA or 12-month momentum overlay on the global index, and which safeguards (reminders, missed-signal rule, reconciliation) does the manual step need?
- Devil's advocate: no
- Length: about 3 600 words from TL;DR to Sources, mostly the 14-row Key findings table, the safeguards list and the 4.4 checklist; not split because delay cost (Q-062), daily rule (Q-071) and safeguards answer one design question for D4.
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

## TL;DR
On daily MSCI ACWI net data in EUR and CZK (2000 to 2026, own backtest, low confidence),
executing the month-end signal **1 trading day late changes the result by about −0.2 to +0.2
points a year**, which is noise; since the month-end close is not tradable for a person who
learns the signal that evening, 1 day is the realistic baseline, not a cost (#1, #2). At **2 to
3 days** the 10-month SMA is unaffected (−0.1 to +0.4) but 12-month momentum loses about 0.4 to
0.9 points a year; at **5 to 10 days** both lose about 0.3 to 1.5 points a year and single years
can swing by up to 10 to 15 points (#1, #2, #3). Part of the loss comes from delayed **entries**
missing the first trading day of the month, which in this sample earned about 6 times an
average day (#4, #5). A **daily-checked** 200-day rule (Q-071) switches 2 to 7 times a year
and earned up to 2 points a year less than the month-end rule without a smaller drawdown over the full sample (#6, #8).
The real risk of the manual step is not a short delay but not acting at all, especially after
market falls, when investors look at their accounts less (#9, #10, #11); the safeguards below
target that.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | A 1-day execution delay changes the CAGR of a month-end 10-month SMA or 12-month momentum overlay on MSCI ACWI net by −0.17 to +0.22 points a year (ACWI EUR full 2000-2026: SMA10 +0.05, TSMOM12 −0.10; ACWI CZK: +0.21, −0.09; World EUR 2002-2026: +0.22, −0.17); none of the yearly differences is significant (|t| ≤ 0.9) | own calculation on [1], [2], [3] | `data/delay_acwi_eur.txt`, `delay_acwi_czk.txt`, `delay_world_eur.txt`, rows "lag 1" | own | low |
| 2 | At 2 to 3 trading days the SMA10 overlay is unchanged or better (−0.06 to +0.40 points a year), while TSMOM12 loses 0.41 to 0.88 points a year (ACWI EUR full: −0.56 at 2 days, t −2.92; −0.82 at 3 days, t −2.71), with 78 % to 83 % of its 18 switches worse at 2 to 3 days | own calculation on [1], [2], [3] | as #1, rows "lag 2", "lag 3" and per-switch tables | own | low |
| 3 | At 5 and 10 trading days both rules lose: SMA10 −0.39 to −0.84 (5 days) and −0.70 to −1.26 (10 days) points a year; TSMOM12 −0.29 to −0.47 and −0.60 to −0.72; the standard deviation of the yearly difference is 1.8 to 3.1 points at 5 days and the worst single year −10.22 points (SMA10, 2025, ACWI EUR); the maximum drawdown of SMA10 rises from 21.7 % to 24.1 % (5 days) and 27.9 % (10 days) | own calculation on [1], [2], [3] | as #1, rows "lag 5", "lag 10" | own | low |
| 4 | On MSCI ACWI net in EUR (2001-2026) the first trading day of a month returned +0.1762 % on average (t 2.95) against 0.0294 % for all days; delayed entries miss this day | own calculation on [1] | `data/turn_of_month.txt`, row "+1" | own | low |
| 5 | The turn-of-the-month effect is long-standing and international: 1926-2005 US daily returns 0.15 % (value-weighted) over the four-day turn of the month against −0.001 % on the other 16 days; present in 31 of 35 countries | [4] | abstract and summary | peer-reviewed (abstract only) | medium |
| 6 | A daily-checked 200-day SMA executed the next day switched 6.60 times a year without a band, 2.66 with a 1 % band and 1.65 with 2 %, and earned 5.93 %, 6.34 % and 6.72 % a year against 7.76 % for the month-end SMA10 (ACWI EUR, 2000-2026), with a maximum drawdown of 23.7 % to 24.6 % against 21.7 % | own calculation on [1], [2], [3] | `data/delay_acwi_eur.txt`, last table | own | low |
| 7 | Rebalance timing luck (dispersion between otherwise identical portfolios that trade on different dates) has identical ex-ante expected returns but realised differences that do not mean-revert; splitting into N sub-portfolios cuts it by 1/N; for long-only factor indices it often exceeds 100 bps a year | [7] | "Research Papers" table, abstracts | working-paper (industry, abstract only) | low |
| 8 | On S&P 500 daily data (1988-2011) end-of-month decisions beat daily decisions for moving-average, crossover and breakout trend rules: Sharpe ratio 0.06 to 0.59 for monthly decisions against −0.79 to 0.54 for daily | [8] | abstract; discussion of Tables 1 and 2 | peer-reviewed (accepted manuscript) | medium (with #6 for the direction, not the size) |
| 9 | Investors look at their accounts less after market falls: logins fall by 9.5 % after a market decline and attention is lower when the VIX is high | [5] | abstract | peer-reviewed (abstract only) | medium |
| 10 | Reminders change financial behaviour: in three randomised field experiments reminders increased saving, more so when they named a specific goal | [6] | abstract | peer-reviewed (abstract only) | medium |
| 11 | More and repeated alerts are accepted less: likelihood of acceptance fell by 30 % per additional reminder per encounter and by 10 % per 5-point rise in the share of repeated reminders (112 clinicians) | [11] | abstract, RESULTS | peer-reviewed (abstract only, other domain) | low (transfer to investors) |
| 12 | Trading 212 lets a client set a price alert on an ETF at a fixed price or percentage, optionally recurring, limited to 1 notification per 45 minutes per instrument and 100 per 24 hours per account | [9] | sections "How to create...", "Can I set a recurring alert?", "Are there any limitations?" | primary | high |
| 13 | Trading 212 passes positive and negative slippage to clients; slippage is likelier "during ... market openings", and orders after a market gap are executed "as soon as reasonably possible" at a price that may differ (policy of 08.10.2026) | [10] | cl. 6.2, 6.4, 6.5 | primary | high |
| 14 | Inertia dominates action-requiring financial choices: many 401(k) participants keep whatever default they are given | [12] | abstract | peer-reviewed (abstract only) | medium |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What the backtest does

`data/delay_backtest.py` uses daily MSCI ACWI net levels in EUR (price index plus an average
dividend gap before 2001), converted to CZK with daily ECB rates for the CZK variant, and MSCI
World as a robustness index. The signal is computed at each month end from month-end levels as
in run 20261212T1500 (reviewed); the new position becomes effective at the close of the k-th
trading day after month end (k = 0, 1, 2, 3, 5, 10 and 21, the last meaning "missed, executed at
the next month end"). Cash earns Euribor (EUR) or the CZ 1-month rate (CZK). Costs per switch are
0.02 % for app orders paid from an EUR balance (runs 20261211T1500, 20261212T0900, reviewed) and
0.17 % in the conservative CZK variant. Nothing was tuned; all 210 cells are in `data/`.

Lag 0 is the backtest convention of run 20261212T1500 but cannot be traded: MSCI ACWI closes
after the US close, so a person learns the signal in the evening and can act at the earliest on
the first trading day of the new month. **Lag 1 is the realistic baseline.** The 0-to-1
difference (#1) shows that the monthly backtest of run 20261212T1500 is not flattered by
same-close execution. The question for the design is therefore lag 1 against lag 2 to 5.

### Results

The relation between delay and return is noisy and not monotone (#1 to #3). For SMA10, 1 to 3
days do not matter on average; 5 or more days cost about half a point to one and a quarter
points a year. For TSMOM12 the cost appears already at 2 to 3 days, then shrinks at 5 days and
grows again at 10, which is what one expects from 18 switches in 27 years rather than from a
smooth decay. Two things point to a partly real effect: the sign agrees across all three data
variants, and the per-switch table splits the loss into delayed exits (prices kept falling) and
delayed entries (missed rebounds), the second linked to the strong first trading day of the
month (#4, #5). Against it: SMA10 shows no such cost at 2 to 3 days, the t-values of about −2.7
to −2.9 are below the |t| ≈ 3 that about 40 effective tests require (search log, trial count),
and the subsamples move a lot (TSMOM12 at 5 days: −0.47 full sample, +0.62 in the last 10
years). Reading: **a delay of up to 3 trading days costs between nothing and about 1 point a
year; 5 to 10 days cost about 0.3 to 1.5 points a year, comparable to the overlay's whole
expected cost of 1 to 3 points (run 20261212T1500).**

The dispersion is the more important number for the user: at 5 days the yearly difference has a
standard deviation of 2 to 3 points and the worst single year was −10.2 points (SMA10 in 2025,
when the exit signal came at the end of March and a 5-day delay sold after the April fall). This
is rebalance timing luck (#7): the expected return of nearby execution days is the same, but a
single path can differ a lot, and the difference does not average out quickly. With about one
switch a year, the user's 10-year experience will be dominated by a handful of execution days.

Against fees, the delay is the larger cost. With app orders from an EUR balance the overlay pays
about 0.04 % a year per round trip (`grid_overlay_app_orders.txt`, cost drag 0.04 % at 1 round
trip, 0.08 % at 2), about 4 bps per round trip, while a 2 to 3 day delay of TSMOM12 cost on
average 59 to 119 bps per switch (per-switch tables, ACWI CZK and EUR). Fully automated
execution at IBKR would remove the delay but costs more per trade below about 30 000 CZK per
order (run 20261212T0600); since lag 1 is achievable manually, automation buys at most the
difference between lag 1 and the user's realistic delay.

### Daily-checked rule (Q-071)

A daily 200-day SMA executed the next day trades 2 to 7 times a year (2 to 8.5 in the last 10
years) and earned less than the month-end SMA10 in every subperiod: 1.8 to 2.1 points a year
less without a band, 0.15 to 2.0 points less with a 2 % band (smallest gap in the last 10 years,
6.72 % vs 6.87 %); its full-sample drawdown was not smaller (23.7 % to 24.6 % vs 21.7 %; in the
last 10 years the 1 % band variant had 19.0 % vs 21.7 %) (#6). This agrees with the
peer-reviewed S&P 500 result that end-of-month decisions beat daily ones (#8). For the manual
design a daily rule is also worse operationally: more alerts, each needing action within a day,
and more taxable sales. **Q-071 can be closed: no daily-checked variant.**

### Safeguards for the manual step

The evidence says the failure mode to design against is inaction, not a day or two of delay.
Investors look at their accounts less after falls and when volatility is high (#9), which is
exactly when an exit signal comes; inertia keeps people in whatever state they are in (#14);
reminders work (#10), but piling up repeated alerts lowers response (#11). From this, own
synthesis (low confidence), the manual step needs:

1. **One action message per switch, nothing else.** The bot sends a message only when the
   month-end signal differs from the current position, naming the exact order ("sell all
   VWCE", "buy VWCE for the EUR balance"). Months without a switch get at most a silent log
   entry; no daily or monthly "no action" pings (#11).
2. **Pre-announcement.** In the last week of a month, if the index is within about 2 % of the
   SMA or the momentum threshold, the bot says that a switch is possible, so the user plans
   time for the first trading day (#4).
3. **Execution window and fixed missed-signal rule, written down in advance.** Execute on the
   first Xetra trading day after the signal, during Xetra hours and not in the first minutes
   (slippage at openings, #13), with a market order. If not done by day 3, execute at the next
   opportunity anyway; never skip or second-guess a signal; if the next month-end signal has
   reversed before execution, do nothing (the position already matches). This keeps the
   expected cost in the "0 to about 1 point" zone of #2 and avoids discretionary skipping.
4. **Escalation.** Reminder on day 1 evening and day 2 through a second channel (for example
   e-mail plus phone); a Trading 212 price alert at the SMA level as an independent backup that
   works even if the user's own server is down (#12).
5. **Reconciliation.** The read-only reconciler (run 20261212T1200, reviewed) compares intended
   and actual position after the window, logs the execution day, price and delay in a per-lot
   tax record, and reports the cumulative "delay cost" against lag 1, so that the user sees
   whether the manual design is working. Two misses beyond the window in a row is a kill-rule
   trigger for the manual design (then: fall back to plain buy and hold or move to IBKR
   automation).
6. **Fallback to a default.** If the user expects to be unavailable (holiday), the safe default
   is to stay invested; a static mix or plain buy and hold needs no timely action at all, which
   is a structural advantage over any overlay for an inattentive investor (#14, run
   20261213T0300, unreviewed).

### Strategy evidence checklist (PROTOCOL 4.4), for the overlay with manual execution

1. Sample: MSCI ACWI net and MSCI World net, daily, EUR and CZK, 2000 (World 2002) to 2026-11.
2. Out-of-sample: no new rule was fitted; the rules are the published ones; post-2009 and last
   10 years reported separately.
3. Costs: 0.02 % per switch (EUR balance) or 0.17 % (CZK), TER 0.14 %; delay modelled
   explicitly; tax via `benchmark.py`.
4. After publication: Faber 2007 and Moskowitz et al. 2012; the post-2009 rows are mostly after
   publication.
5. Replication: the lag-0 results reproduce run 20261212T1500's direction (monthly data);
   the daily-vs-monthly finding agrees with #8.
6. Multiple testing: 210 reported cells; none of the delay effects passes |t| ≈ 3.
7. EU retail access: VWCE at Trading 212, app orders, free end-of-day data (run 20261212T1800).
8. Account sizes: all four; no minimum fee.
9. Against the benchmark: see "Implications".
10. Return over time: base range of run 20261212T1500 (4.2 / 6.2 / 7.7 % gross, reviewed)
    with a delay haircut of 0.8 / 0.2 / 0 points (pessimistic = TSMOM12 at 3 days; base =
    typical 1 to 3 days with the safeguards; optimistic = lag 1): **3.4 / 6.0 / 7.7 %
    gross**, volatility about 10 %, maximum drawdown about 20 % to 28 % in a deep bear market
    depending on delay, 1 round trip a year, position fraction 1.
    `--project` (`projection_overlay_manual_delay.txt`, 1 round trip, no per-trade FX, 7 %
    benchmark scenario): after 10 years 2 000 CZK becomes 2 775 / 3 558 / 4 171 CZK against
    3 867 CZK; 5 000 CZK 6 937 / 8 894 / 10 428 against 9 668; 50 000 CZK 69 373 / 88 938 /
    104 282 against 96 679; 100 000 CZK 132 775 / 164 815 / 189 365 against 193 358. Share of
    simulated paths above the benchmark after 10 years 11 % / 36 % / 56 % (6 % / 23 % / 43 %
    at 100 000 CZK). The tool taxes the active account every year and treats the benchmark as
    riskless, so it overstates the tax and ignores the drawdown benefit.

### Counter-arguments and limitations

- 18 to 38 switches in 27 years cannot pin down a delay cost; another 20 years could show the
  opposite sign. The direction for TSMOM12 rests on few events and one mechanism (turn of the
  month) whose strength in recent years is not established by any source opened here.
- The index is not the ETF: VWCE trades on Xetra in EUR while MSCI ACWI closes after the US
  market; the backtest's "day k close" is not the price the user gets at a Xetra morning order.
  This mismatch is of the same size as the 1-day effect itself.
- No source quantifying a 1 to 5 day execution lag for monthly trend rules was accessible
  (search log rows 10 and 11; a book chapter and SSRN papers are leads). The literature rows
  support mechanisms, not the size.
- The attention, reminder and alert studies (#9 to #11, #14) are abstracts, partly from other
  populations (US savers, clinicians); their transfer to one Czech investor is inference.

### Deviations from the pre-registration

The prior was mostly confirmed: small and noisy cost at short delays, large dispersion, daily rule
worse, inaction as the main risk. Deviations: (a) the 12-month momentum rule showed a larger
cost than expected at 2 to 3 days (0.4 to 0.9 points, the pre-registered refutation threshold of
0.5 points was crossed in two of three variants, but the effect is not monotone and not
significant after multiple testing); (b) a turn-of-the-month mechanism was found and checked with
own data, which was not in the plan; (c) the pre-registered literature on execution lag
(Zakamulin, Faber) could not be accessed, so the size rests only on own backtests.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 to #3 delay costs | re-ran `delay_backtest.py` on the downloaded MSCI files and compared with `delay_acwi_eur.txt` | identical output | none |
| #8 monthly beats daily | re-read the City accepted-manuscript text (pdftotext) | "monthly end of month investment decision rules are superior" and "0.06 to 0.59" found verbatim | none |
| #9 logins fall 9.5 % | re-fetched EconPapers abstract | "Account logins fall by 9.5% after market declines" verbatim | none |
| #13 policy date | re-fetched the Order Execution Policy PDF | "08.10.2026" present | none |

Confidence caps: own calculations low; abstracts capped at medium; #8 is an accepted manuscript
(peer-reviewed, medium alone); #11 lowered to low for transfer; primary facts of record #12, #13
high (read in full, dated within 12 months).

Extra counter-evidence search ("investors fail to execute planned trades inattention delay cost
retail investor inertia evidence"): found further evidence of investor inertia (Madrian and Shea,
added as #14) and of institutional inaction; nothing showing that a few days of execution delay
is large for monthly rules. The conclusion stands.

## Implications for EvilTrade

- **D4 (platform).** The "bot informs, user enters" design at Trading 212 survives for a
  monthly overlay: executing within 1 to 3 trading days costs between nothing and about 1 point
  a year, against fees of about 0.04 % a year; full automation at IBKR is not justified by the
  delay cost alone at any of the four account sizes. If the user cannot commit to acting within
  about 3 trading days, the cost rises to 0.3 to 1.5 points a year and the overlay loses most of
  its reason to exist; then plain buy and hold (or a static mix, which needs no timely action)
  is the better choice, not IBKR automation.
- **D1 / U-9.** The manual step adds a small expected cost (base about 0.2 points a year) and a
  noticeable path risk to the overlay; the overlay's return-over-time range becomes about 3.4 /
  6.0 / 7.7 % gross against the 7 % scenario. This strengthens the case of run 20261213T0300
  (unreviewed) for the partial overlay or static mix, and weakens the full overlay slightly.
- **D6 (validation).** Add to the live test: log execution delay per switch, the reconciliation
  result, and the kill rule "two misses beyond the execution window in a row".
- **Design.** Month-end rule only (Q-071 closed: no daily-checked rule), one action message per
  switch, pre-announcement, a written missed-signal rule, a Trading 212 price alert as backup.
- Benchmark grid (`grid_overlay_app_orders.txt`, 1 and 2 round trips, app orders from EUR
  balance): break-even gross 6.87 % / 6.91 % in the 7 % scenario at 2 000 to 50 000 CZK
  (1 year), 3.87 % / 3.91 % at 4 %, 9.86 % / 9.90 % at 10 %; at 100 000 CZK and 2 round trips
  the 100 000 CZK gross-proceeds limit pushes it to 6.94 % (1 year) and 11.65 % in the 10 %
  scenario over 3 years. Fees are not the issue; timing and tax are.

Questions for the user: Could you reliably place an order in the Trading 212 app within about
3 trading days of a message from the bot, about once a year, including in the middle of a market
fall or on holiday? If not, the overlay should not be used in the manual design.

## Open questions

- 2026-12-13 | 20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards | Backtesting and data | D4, D6 | P2 | How large is the gap between the MSCI ACWI close used in backtests and VWCE's Xetra price at the user's realistic execution time (Xetra morning of the first trading day), and does it bias the overlay's switch returns? Needs daily VWCE or Xetra close data (free files, run 20261212T1800).
- 2026-12-13 | 20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards | Strategies | D1 | P3 | Is the turn-of-the-month effect still present in global equity indices after 2010 (peer-reviewed, out of sample)? It decides whether entries should be timed before month end (e.g. a signal computed on day −2) or whether this is noise.
- 2026-12-13 | 20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards | Risk management | D1, D6 | P2 | Does splitting the overlay into tranches (e.g. half the switch at day 1, half at day 5, or two signals on different days) reduce timing-luck dispersion at an acceptable cost and without doubling the user's manual actions?

## Sources

1. MSCI, end-of-day index levels, MSCI ACWI (892400) and MSCI World (990100), net and price, EUR, daily; https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph ; accessed 2026-12-13; official page (data service; raw data not stored).
2. European Central Bank, Data Portal, EXR D.CZK.EUR.SP00.A; https://data-api.ecb.europa.eu/service/data/EXR/D.CZK.EUR.SP00.A ; accessed 2026-12-13; official page.
3. ECB, FM Euribor 1M monthly; Eurostat irt_st_m CZ 1M; URLs in `data/fetch_data.sh`; accessed 2026-12-13; official page.
4. McConnell, J. J. and Xu, W. (2008). Equity Returns at the Turn of the Month. Financial Analysts Journal 64(2), 49-64; https://ideas.repec.org/a/taf/ufajxx/v64y2008i2p49-64.html ; accessed 2026-12-13; abstract only.
5. Sicherman, N., Loewenstein, G., Seppi, D. J. and Utkus, S. P. (2016). Financial Attention. Review of Financial Studies 29(4), 863-897; https://econpapers.repec.org/RePEc:oup:rfinst:v:29:y:2016:i:4:p:863-897. ; accessed 2026-12-13; abstract only (cross-check: CMU press release, https://www.cmu.edu/news/stories/archives/2015/december/ostrich-effect.html).
6. Karlan, D., McConnell, M., Mullainathan, S. and Zinman, J. (2016). Getting to the Top of Mind: How Reminders Increase Saving. Management Science 62(12), 3393-3411; https://econpapers.repec.org/RePEc:nbr:nberwo:16205 ; accessed 2026-12-13; abstract only.
7. Newfound Research. Rebalance Timing Luck (research page; abstracts of Hoffstein, Sibears and Faber; Hoffstein, Faber and Braun); https://www.thinknewfound.com/rebalance-timing-luck ; accessed 2026-12-13; abstract only (industry).
8. Clare, A., Seaton, J., Smith, P. N. and Thomas, S. (2013). Breaking into the blackbox: Trend following, stop losses and the frequency of trading. Journal of Asset Management 14(3), 182-194; https://openaccess.city.ac.uk/17842/8/BLACKBOX%20%20%20SSRN-id2126476.pdf ; accessed 2026-12-13; full text (author's accepted manuscript on the university repository).
9. Trading 212 Help Centre. What are price alerts and how do I use them?; https://helpcentre.trading212.com/hc/en-us/articles/360008878817-How-to-set-and-use-Price-Alerts ; accessed 2026-12-13; official page.
10. Trading 212 Markets Ltd. Order Execution Policy, last updated 08.10.2026; https://www.trading212.com/legal-documentation/cy/common/Order-Execution-Policy_EN.pdf ; accessed 2026-12-13; official page (full text).
11. Ancker, J. S. et al. (2017). Effects of workload, work complexity, and repeated alerts on alert fatigue in a clinical decision support system. BMC Medical Informatics and Decision Making 17:36; https://doi.org/10.1186/s12911-017-0430-8 (read via PubMed abstract, https://pubmed.ncbi.nlm.nih.gov/28395667/); accessed 2026-12-13; abstract only.
12. Madrian, B. C. and Shea, D. F. (2001). The Power of Suggestion: Inertia in 401(k) Participation and Savings Behavior. Quarterly Journal of Economics 116(4), 1149-1187; https://ideas.repec.org/a/oup/qjecon/v116y2001i4p1149-1187..html ; accessed 2026-12-13; abstract only.

Leads not accessed: Glabadanidis (2015), "Performance Sensitivity", Palgrave chapter (lag
length of moving-average rules); Zakamulin, SSRN 2677212 (moving-average strategies, SSRN 403
from this container); Moskowitz, Ooi and Pedersen (2012), JFE (ideas page error); McConnell and
Xu full text (Cloudflare challenge on core.ac.uk and Purdue copies); Hoffstein, Sibears and Faber
full paper; Kunkel, Compton and Beyer (2003), "The turn-of-the-month effect still lives",
International Review of Financial Analysis.
