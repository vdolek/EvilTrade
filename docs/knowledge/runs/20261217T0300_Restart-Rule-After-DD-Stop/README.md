# Restart rule after the 20 % drawdown stop

- Run: 20261217T0300_Restart-Rule-After-DD-Stop
- Status: complete
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-136 (P1, user), Q-018, Q-092   Decisions: D6, D1; user question U-19
- Research question: Which pre-registered restart rule after the 20 % drawdown stop (time-based, signal-based such as back above the 10-month average, drawdown recovery, reduced-size re-entry; absolute stop versus a stop relative to buy and hold) keeps most of the long-run return of an equity-like bot while still limiting losses, tested on US daily and ACWI-in-CZK data?
- Devil's advocate: no
- Length: about 3 400 words of text without the pre-registration, above the soft limit because the restart test and the relative-stop test (U-19) share one data set and one simulation; splitting would have duplicated both.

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

## TL;DR

No pre-registered restart rule rescues an equity-like bot under the user's 20 % drawdown stop.
On US daily data 1926 to 2009 the best rules (re-entry on the 10-month average, R2 and R2c) keep a
median 87.7 % of the 10-year result of plain buy and hold, against 63.3 % for "stop and stay in
cash"; in the 2010 to 2026 hold-out the best keeps 78.6 % and the 10-month rule 71.6 % (#1, #4),
and the ranking of the rules changes from sample to sample (#2). So the pre-registered bar
(at least 0.90 in every sample) is missed and no rule is recommended as an edge. Worse for the
user's intent, any automatic restart breaks the 20 % loss limit: repeated stops in one bear
market lost 45 % to 70 % of the starting capital in US history (#3). A stop relative to buy and
hold at 20 % is not a quiet kill rule either: it would have stopped a 10-month-average timing
rule in 79 % to 98 % of 10-year windows on US and developed data (#7). The literature points the
same way: simple stops lower expected return unless returns trend (#9), the optimal drawdown
policy is gradual de-risking rather than all-or-nothing (#10), and drawdown rules are best used
to detect a strategy that has lost its edge (#14).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Median 10-year terminal wealth vs buy and hold without a stop (1x index, 20 % stop, 10 bps a switch, no tax): US daily in-sample 1926-07 to 2009-12 **R0 0.633, R1 0.826, R2 0.877, R3 0.835, R4 0.836, R2c 0.877**; hold-out 2010 to 2026 **0.467 / 0.658 / 0.716 / 0.598 / 0.786 / 0.496**; developed markets monthly 1990 to 2026 **0.628 / 1.104 / 0.991 / 0.944 / 0.970 / 0.788**. No variant reaches 0.90 in all three samples. | [1], [2], [3] | `data/restart_results.txt`, 10-year windows, column "median" | own | low |
| 2 | The best variant differs by sample: R2/R2c in the US in-sample, R4 (20 % rebound) in the US hold-out, R1 (6 months) on developed markets; in the US hold-out every variant ends below buy and hold in 100 % of 10-year windows. | [1] | same, columns "median" and "share ratio>=1" | own | low |
| 3 | With automatic restarts the loss is no longer capped at 20 %: worst loss from the starting capital within 5 years, US in-sample, **R0 −35.4 %, R1 −70.0 %, R2 −51.2 %, R3 −69.1 %, R4 −62.5 %, R2c −44.7 %**; developed −32.5 % (R0) to −43.8 % (R1, R2); MSCI ACWI in CZK −29.5 % (R0) to −46.7 % (R1). Even R0 loses more than 20 % because the exit fills one day after the signal. | [1], [2], [3], [4], [5] | `data/restart_results.txt`, 5-year windows, "worst loss from start" | own | low |
| 4 | A restart recovers a large part of the cost of never restarting: the median 10-year ratio rises from 0.633 to 0.83 to 0.88 (US in-sample) and from 0.628 to 0.79 to 1.10 (developed); in line with the reviewed panic-sale study (re-entry after 3 to 6 months or on the 10-month average cut the median cost to about −1.4 to +0.5 points a year). | [1], [13] | `data/restart_results.txt`; run 20261214T1800 TL;DR | own | low |
| 5 | Whole US sample 1926 to 2026: R2 CAGR **9.10 %**, volatility 13.11 %, Sharpe 0.50, maximum drawdown −51.4 %, 27 stops, 15.1 % of the time in cash; buy and hold 9.81 %, 17.09 %, 0.46, −84.1 %. Probability that R2's true Sharpe exceeds buy and hold's: PSR 0.66 (not significant). | [1], [2] | `data/restart_results.txt`, "Full period US daily whole sample" | own | low |
| 6 | MSCI ACWI net in CZK 2001 to 2026: R2 7.91 % a year vs 5.08 % for buy and hold, maximum drawdown −25.4 % vs −56.9 %, from only 2 stops (September 2001 and January 2008, month-end data); a single sample that starts in a bear market, not evidence of an edge. | [1], [4], [5] | "Full period MSCI ACWI net in CZK monthly" | own | low |
| 7 | Relative stop (U-19), 10-month-average timing rule vs buy and hold, 20 % from the ratio's peak: hit in **62.9 % / 97.5 %** of 5- / 10-year windows (US daily 1926 to 2026), **36.1 % / 78.9 %** (developed), **10.7 % / 57.3 %** (ACWI in CZK); the absolute stop hits the same rule in 42.2 % / 65.1 %, 12.7 % / 34.1 % and 0 % / 0 %. | [1] | "Relative stop (U-19)" | own | low |
| 8 | `benchmark.py`: in the 7 % scenario a strategy that sells once a year must earn **8.09 %** gross over 3 years (809 bps per round trip) to match buy and hold; with the restart-rule return range 3.7 / 5.7 / 6.9 % the 500 000 CZK account ends 10 years at 677 199 / 797 508 / 878 608 CZK vs 966 791 CZK. | [1] (tool), BENCHMARK.md | `data/grid.txt`, `data/projection.txt` | own | low |
| 9 | Stop-loss rules on index futures: "At longer sampling frequencies, certain stop-loss policies can increase expected return while substantially reducing volatility". | [6] | abstract | abstract (peer-reviewed) | medium |
| 10 | Optimal policy under a drawdown floor (wealth ≥ α × running maximum): invest in risky assets "in proportion to the “surplus”Wt ‐ αMt", i.e. gradual de-risking, not 0/1. | [7] | abstract | abstract (peer-reviewed) | medium |
| 11 | That policy "does not retain its optimal long-run growth property when generalized to the discrete-time setting". | [8] | abstract | abstract (peer-reviewed) | medium |
| 12 | Portfolio-insurance rules can be "cash-locked" even when the underlying ends "several times its initial value"; the probability depends more on the multiplier and the horizon than on the underlying. | [9] | abstract | abstract (peer-reviewed) | medium |
| 13 | Counter-evidence: drawdown control by "adjusting the risk aversion based on realized drawdown" controlled drawdowns out of sample over two decades "with little or no sacrifice of mean-variance efficiency" (multi-asset, model-based). | [10] | author page abstract | abstract (peer-reviewed) | medium |
| 14 | Drawdown rules are "particularly useful ... by detecting managers that lose their ability to outperform"; used for risk reduction they affect "both expected returns and risk". | [12] | abstract | abstract (peer-reviewed) | medium |
| 15 | Moving-average timing without look-ahead is "at best ... only marginally better" than buy and hold and statistically indistinguishable from it. | [11] | abstract | abstract (peer-reviewed) | medium |

Every row has its excerpt in `data/sources.md`. Rows 9 to 15 are theory or other settings
(index futures at other frequencies, multi-asset model portfolios, single funds); they bound
and interpret the own results but do not raise their confidence (PROTOCOL 4.7).

## Analysis

**Setup, as pre-registered.** The bot is the "beta leg" that every remaining equity-like
candidate shares: 1x long the index, cash at the T-bill rate while flat, 10 bps a switch, the
user's 20 % stop from the running peak, the peak reset at each restart. Five restart rules plus
the never-restart reference were logged in `trials.md` before the results were read. Code:
`data/restart_rules.py`; inputs by `data/fetch_inputs.sh` (sha256 in `data/inputs.sha256`); output
`data/restart_results.txt`. Data quality: French daily data have no gaps; the US index is a
value-weighted total-return market series (survivorship handled by the provider); the ACWI series
uses ECB monthly *average* CZK rates (smooths turning points) and a flat 2.44 % cash rate (as run
20261216T1800); the 10-month average uses month-end closes known at the decision close, filled
at the next close (no look-ahead).

**1. How much a restart recovers.** Restarting matters a lot: never restarting leaves the
account in cash about 60 % to 70 % of a 10-year window and keeps 0.47 to 0.63 of buy and hold's
median result (#1, #4). Every restart rule brings the time in cash down to 5 % to 29 %. But no
rule closes the gap: the stop fires in 98 % to 100 % of 10-year windows on US and developed
data, and each stop sells after a 20 % fall and buys back later, usually higher. That is the
Kaminski and Lo mechanism (#9): a stop adds value only when returns trend at the horizon of the
stop. US index returns trended enough before 2010 for the cost to be about 1.3 points a year
(ratio 0.877 over 10 years); after 2010 the falls were short and V-shaped (2011, 2018, 2020,
2022), so the bot sold near the bottom and re-entered after the rebound, costing about 3.3 points
a year (0.716). Developed markets 1990 to 2026 had long bear markets (2000 to 2003, 2008/09), and
there the restart rules roughly broke even (#1).

**2. Which rule.** By the pre-registered criterion, none: the best in-sample rule (R2, 0.877)
is below 0.90, and the ranking flips between samples (#2), which is what noise looks like with
about 3 stops per decade. R2 (re-enter at a month-end close above the 10-month average) is the
least bad on balance: highest in-sample median, highest 10th percentile (0.754), middle of the
pack elsewhere, and the smallest worst loss among the full restart rules (−51.2 %, #3). Its
whole-sample Sharpe ratio (0.50 vs 0.46, #5) is not significantly higher than buy and hold's
(PSR 0.66; with the honest trial count of 35 the deflated test against a zero Sharpe is
meaningless here, because the benchmark itself has a positive Sharpe). Zakamulin's finding that
moving-average timing is at best marginally better than buy and hold (#15) fits: R2 is a
moving-average rule that is only switched on after a 20 % fall.

**3. The user's two wishes conflict.** "Stop at 20 %" and "restart automatically" cannot both
hold for an equity-like bot. A bot with the 6-month restart started in September 1931 lost 70 %
of its capital within five years; with the 10-month-average restart, one started in September
1929 lost 51 % (#3; a bot started in January 1929 was stopped 5 times in 5 years with R1 and 3
times with R2). Even the
one-restart-per-5-years cap (R2c) lost 44.7 % within 5 years and 54.9 % within 10. Without any
restart the loss still reached 35 % (window starting September 1929) because the stop fills one
day after the signal and the October 1929 daily moves were large. Arithmetic (own inference): allowing exactly one automatic restart and
then waiting for the user bounds the planned loss at 1 − 0.8 × 0.8 = 36 % plus the execution
gap; no tested rule bounds it at 20 %.

**4. Absolute versus relative stop (U-19).** Hypothesis 3 is refuted. A timing rule that is
in cash part of the time trails buy and hold by 20 % or more in most decades (#7), because it
misses rebounds; the 20 % relative stop would have killed it in 79 % to 98 % of 10-year windows
on US and developed data, and even in the CZK sample where the rule beat buy and hold over the
whole period (57 %). So a relative stop at the same 20 % level would mostly kill working rules.
Van Hemert et al. support the idea of a drawdown rule as an "edge lost" detector (#14), but such a
rule must be calibrated to the strategy's tracking error and expected edge (in the spirit of
their probability-of-hitting analysis), not set at a round 20 %.

**5. What the theory suggests instead (not tested here).** The 0/1 stop is the crudest
drawdown control. Grossman and Zhou's optimal policy holds risk in proportion to the cushion above
the floor (#10), which never sells everything at once; Nystrup et al. found that adjusting risk
with realised drawdown kept efficiency almost intact out of sample (#13). The catches: the
policy is not growth-optimal in discrete time (#11), and near the floor it becomes a cash lock
(#12), which is the same "stuck in cash" problem as R0. A graduated rule (for example exposure =
min(1, m × cushion)) is the natural next test; it was not pre-registered here, so it goes to
the Inbox.

**Strategy evidence checklist (PROTOCOL 4.4) for "1x index bot with 20 % stop and R2 restart".**
1. Sample: US total market daily 1926 to 2026; developed markets monthly 1990 to 2026; MSCI ACWI
net in CZK monthly 2001 to 2026. 2. Hold-out 2010 to 2026 (US) and two other markets; no
parameter tuned. 3. 10 bps a switch; no financing (cash instrument); tax in `benchmark.py`.
4. The 10-month rule was published by Faber in 2007; the hold-out is mostly post-publication and
worse (0.716). 5. Replication: the same mechanism in the reviewed run 20261214T1800 (#4).
6. Six trials logged; PSR against buy and hold 0.66 (#5). 7. Accessible: any UCITS index ETF or
future. 8. Feasible at every standard size (one or a few switches a decade). 9. Net vs
benchmark: below in every sample except ACWI in CZK (one sample, #6). 10. Return over time:
gross yearly return with a 7 % index = 7 % minus the stop cost: optimistic 6.9 % (developed
sample, 0.1 point a year), base 5.7 % (US in-sample, 1.3 points), pessimistic 3.7 % (US hold-out,
3.3 points); volatility about 13 %, maximum drawdown about −50 % historically (with restarts),
about 0.3 round trips a year, position fraction 1. `--project` (1 round trip a year, no
exemption) at 250 000 / 500 000 / 1 000 000 CZK after 10 years: base 398 754 / 797 508 /
1 595 015 CZK vs benchmark 483 396 / 966 791 / 1 933 582 CZK; after 1, 3 and 5 years see
`data/projection.txt`. The `--grid` (`data/grid.txt`) shows the break-even of 8.09 % gross in the
7 % scenario over 3 years: realising gains at each stop also costs tax that buy and hold defers
(the 3-year time test).

**Counter-arguments and limitations.** (a) Kaminski and Lo found stops that raise return on index
futures (#9), and the ACWI-in-CZK sample shows R2 well ahead (#6); both depend on trending
episodes, which the US hold-out lacked. (b) Nystrup et al. (#13) is strong counter-evidence
against "drawdown control must cost return", but for a model-based, graduated, multi-asset
policy, not a 0/1 stop. (c) Daily closes only; an intraday stop would exit earlier on some days
and later on gap days. (d) No tax inside the window statistics; with tax the stop is a little
worse (#8). (e) The developed and ACWI samples are monthly and fill at the month-end close where
the signal appears (the convention of run 20261216T1800), which is optimistic for the stop and
the restart; the pre-registration said "next month-end" for the stop, the code used the same
close: a deviation, stated here. (f) Window statistics overlap heavily; the effective number of
independent 10-year periods is about 10 in the US sample.

**Deviations from the pre-registration.** The monthly fill convention (e). DSR replaced by PSR
against buy and hold's Sharpe for the reason in point 2. The worst-loss column also reports
R0 (pre-registered only for restart variants). Otherwise as registered.

**Prior versus result.** Hypothesis 1 partly refuted (restart ratios 0.83 to 0.88 in-sample,
below the expected 0.90 to 1.00, and much lower in the hold-out). Hypothesis 2 confirmed and worse
than expected (45 % to 70 % instead of 30 % to 45 %). Hypothesis 3 refuted (the relative stop fires
often). Hypothesis 4 confirmed in the US, not on developed or ACWI-in-CZK data.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #9 Kaminski and Lo wording | [6] re-fetched, string search | "certain stop-loss policies can increase expected return while substantially reducing volatility" found verbatim | none |
| #10 Grossman and Zhou "surplus" | [7] re-fetched, string search | "in proportion to the “surplus" found verbatim | none |
| #13 Nystrup et al. | [10] re-fetched, line search | "with little or no / sacrifice of mean-variance efficiency" (line break in the page) | none |
| #1, #3, #7 own figures | `data/restart_results.txt` re-read against the table | match | none |
| Confidence caps | 4.3 table | own rows low; abstract rows medium (peer-reviewed abstract cap) | none |

Extra counter-evidence search: "drawdown-based de-risking re-risking rule equity portfolio
out-of-sample re-entry" found van Hemert et al. (2020), opened and added as #14: drawdown rules as
risk reduction cost expected return, and are most useful to detect a lost edge. It supports the
conclusion. Thomakos and Yahlomi (2018, "Dynamic stop-loss rules as universal performance
enhancers") claim daily stops beat buy and hold but could not be opened (lead).

## Implications for EvilTrade

- **D6 (risk rules):** the absolute 20 % stop and an automatic restart cannot both be kept for an
  equity-like bot. Proposed default if a bot is built: keep the 20 % stop; allow **one**
  automatic restart by rule R2 (month-end close above the 10-month average, at full size, peak
  reset); a second stop within the life of the account waits for the user (planned worst loss
  about 36 % plus execution gap). This is a safety design, not an edge, and it should be stated
  as such. For low-volatility candidates (1x trend book, 3 % to 4 % volatility) the stop almost
  never fires (run 20261216T1800), so the restart rule hardly matters there.
- **D1:** strengthened. Under the user's stop, an equity-like bot loses about 1.3 points a year
  (base) to 3.3 points (recent decade) to buy and hold before tax, on top of any other cost. An
  active bot that is equity-like must beat the index by more than this just to break even.
- **U-19:** a relative stop at 20 % is not a quiet kill rule; it would kill most timing rules
  within a decade. A relative kill rule needs a level calibrated to the strategy's tracking
  error (Inbox).
- **Questions for the user:** (1) Which matters more to you if the bot holds equity-like risk:
  (a) the 20 % loss limit (then restart only with your OK), or (b) automatic restart (then
  accept that two stops in one bear market can lose about 36 % to 50 %)? Recommendation: one
  automatic restart by R2, then wait for you. (2) For U-19: keep the relative check as a
  warning, not an automatic stop, until a calibrated level exists? Recommendation: yes.

## Open questions

Appended to the Inbox of `open-questions.md`:

1. Graduated drawdown control instead of 0/1 stop: does exposure = min(1, m × (equity − 0.8 × peak) / equity) (Grossman-Zhou style, m fixed a priori) keep more of buy and hold's 10-year result than R2 while never losing more than about 20 %, on the same three samples? (D6, D1; P2)
2. Calibrated relative kill rule: at what level of underperformance against buy and hold (in units of the strategy's tracking error and horizon) would a strategy with a true edge of 1 to 2 points a year be killed in at most 10 % of 10-year windows? (D6, U-19; P2)
3. Add the restart rules R0 to R4 to `tools/backtest/` (the harness stays flat for good after a stop) so that later strategy tests use the registered restart rule. (D6; P3)

## Sources

1. Own calculation: `data/restart_rules.py`, output `data/restart_results.txt`; `tools/benchmark.py` outputs `data/grid.txt`, `data/projection.txt`; harness `psr`. 2026-12-17.
2. Kenneth R. French Data Library, F-F Research Data Factors (daily), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, factor description https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html, downloaded 2026-12-17, full data / official page.
3. Kenneth R. French Data Library, Developed 3 Factors (monthly), same library, downloaded 2026-12-17, full data.
4. MSCI ACWI Index (892400), net total return, EUR, end of month, https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph (parameters in `data/fetch_inputs.sh`), downloaded 2026-12-17, full data.
5. European Central Bank, EXR M.CZK.EUR.SP00.E, https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata, downloaded 2026-12-17, full data.
6. Kaminski, K. M. and Lo, A. W., "When do stop-loss rules stop losses?", Journal of Financial Markets 18 (2014) 234-254, https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254, accessed 2026-12-17, abstract only (full manuscript was opened by reviewed run 20261214T1800; MIT DSpace returned a bot-check page today).
7. Grossman, S. J. and Zhou, Z., "Optimal investment strategies for controlling drawdowns", Mathematical Finance 3(3) (1993) 241-276, https://econpapers.repec.org/RePEc:bla:mathfi:v:3:y:1993:i:3:p:241-276, accessed 2026-12-17, abstract only.
8. Klass, M. J. and Nowicki, K., "The Grossman and Zhou investment strategy is not always optimal", Statistics & Probability Letters 74(3) (2005) 245-252, https://ideas.repec.org/a/eee/stapro/v74y2005i3p245-252.html, accessed 2026-12-17, abstract only.
9. Gaspar, R. M. and Sousa, P., "Design risk: the curse of constant proportion portfolio insurance", Journal of Investment Strategies, https://econpapers.repec.org/RePEc:rsk:journ6:7959438, accessed 2026-12-17, abstract only.
10. Nystrup, P., Boyd, S., Lindström, E. and Madsen, H., "Multi-Period Portfolio Selection with Drawdown Control", Annals of Operations Research 282 (2019) 245-271, https://web.stanford.edu/~boyd/papers/multiperiod_portfolio_drawdown.html, accessed 2026-12-17, abstract only (author page).
11. Zakamulin, V., "Revisiting the Profitability of Market Timing with Moving Averages", International Review of Finance 18(2) (2018) 317-327, https://econpapers.repec.org/RePEc:bla:irvfin:v:18:y:2018:i:2:p:317-327, accessed 2026-12-17, abstract only.
12. van Hemert, O., Ganz, M., Harvey, C. R., Rattray, S., Martin, E. S. and Yawitch, D., "Drawdowns", Journal of Portfolio Management (1 September 2020), https://scholars.duke.edu/publication/1461725, accessed 2026-12-17, abstract only (institutional repository page).
13. Earlier reviewed runs: [20261214T1800_Panic-Guard-Reentry-Rule](../20261214T1800_Panic-Guard-Reentry-Rule/README.md), [20261216T1800_Account-Size-Returns-And-DD-Stop](../20261216T1800_Account-Size-Returns-And-DD-Stop/README.md) (status reviewed).

Leads not accessed: Klement (2013), "Assessing stop-loss and re-entry strategies", Journal of
Trading (only blog summaries found); Thomakos and Yahlomi (2018), "Dynamic stop-loss rules as
universal performance enhancers", Investment Management and Financial Innovations
(https://businessperspectives.org/..., not reachable from the container); Zakamulin (2014),
Journal of Asset Management 15(4) 261-278 (Springer JavaScript challenge); Lo and Remorov (2017)
published version; Kaminski and Lo manuscript (MIT DSpace bot check today); Han, Zhou and Zhu,
"Taming momentum crashes" (econbiz bot check; only a forum copy found, not allowed).
