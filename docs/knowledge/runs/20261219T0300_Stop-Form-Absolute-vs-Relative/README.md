# Stop form: absolute versus relative to buy and hold

- Run: 20261219T0300_Stop-Form-Absolute-vs-Relative
- Status: complete
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-168, Q-145, Q-018   Decisions: D6, D1 (user answers U-19, U-23)
- Research question: Which live stop form (absolute 20 % from peak with one restart, a calibrated stop relative to buy and hold, both, or no automatic stop for an ETF-based core) best fits the user's rules and return goal, and at what calibrated threshold does a relative kill rule stop a strategy with a true 1 to 2 point edge in at most 10 % of 10-year windows?
- Devil's advocate: no
- Length: about 3 000 words of text without the pre-registration and Sources, at the upper end because the calibration (Q-145) and the form comparison (Q-168) share one simulation; splitting would have duplicated it.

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

## TL;DR

For an account whose core is the benchmark ETF itself, the user's absolute 20 % stop with one
restart (R2-1) costs a median 17 % to 50 % of buy and hold's 10-year result, fires in 98 % to
100 % of 10-year windows and needs the user about once a decade, while a stop relative to buy
and hold can never fire on that core (#5); so the core should carry **no automatic stop**, only
an alert. A relative kill rule calibrated so that a strategy with a true +1 point edge is killed
in at most 10 % of 10-year windows needs about 4 tracking errors of relative drawdown: 7 % at
2 % tracking error, 33.5 % at 8 %, 47.5 % at 12 % (#1); at those levels a zero-edge strategy is
killed in only 14 % to 42 % and a −2 point strategy in 28 % to 100 % of decades, typically after
6 to 7 years (#2), and real, non-normal active returns of a timing rule give about the same
answer (#4). The literature agrees that performance-based firing mostly reacts to noise
(#8, #9, #10, #11). Recommended form: no automatic stop on an ETF core; for an active sleeve,
the absolute 20 % stop with one restart on the sleeve's own capital plus a calibrated relative
kill that falls back to the benchmark, and only where tracking error is low (about 4 % or less)
does the relative kill have useful power.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Relative-drawdown kill (K1, ratio bot/buy and hold below its running peak) calibrated to kill a +1 point edge in ≤ 10 % of 10-year windows: threshold **7.0 % / 16.5 % / 25.5 % / 33.5 % / 41.0 % / 47.5 %** at tracking error 2 / 4 / 6 / 8 / 10 / 12 % (1.15 to 1.70 × σ√10 in log terms, about 3.5 to 4.25 σ); calibrated at +2 points: 4.5 % / 13.0 % / 21.5 % / 30.0 % / 37.5 % / 44.5 %. | [1] | `data/stop_forms.txt`, Part A, rows "K1 mu=+1%" and "K1 mu=+2%" | own | low |
| 2 | At the +1 calibration, kill rates for a true edge of 0 / −2 / −4 points: **42.1 / 99.6 / 100.0 %** (σ 2 %), **25.4 / 77.3 / 98.6 %** (4 %), 19.7 / 53.5 / 85.6 % (6 %), **17.1 / 40.8 / 68.9 %** (8 %), 15.3 / 32.7 / 55.1 % (10 %), 14.4 / 27.8 / 45.6 % (12 %); median time to the kill 6.0 to 7.4 years for a zero edge at σ ≥ 4 %. | [1] | same, columns "kill rate" and "median years to kill" | own | low |
| 3 | A shortfall-from-start rule (K2) has the same power as K1 at a lower threshold (+1 calibration: 4.5 / 12.5 / 20.5 / 28.0 / 35.0 / 41.0 %) and kills somewhat earlier; the Monte Carlo agrees with the closed-form first-passage probability within about 1 to 3 points (continuous vs monthly monitoring). | [1], [6] | Part A, rows "K2" and "K2 closed-form check" | own | low |
| 4 | Real active returns of the 10-month-average timing rule vs US buy and hold (monthly 1927 to 2026, 10 bps a switch): mean **−0.68 %** a year, tracking error **13.34 %**, skew −0.01; Brownian K1 threshold for that σ **51.5 %**; block bootstrap at that threshold kills 7.4 % (+1 point), 9.3 % (0), 17.8 % (−2 points); the bootstrap's own 10 % threshold is 48.5 % (non-normality moves it by about 6 %). | [1], [3] | Part A2 | own | low |
| 5 | ETF core (1x index), median 10-year result vs plain buy and hold: **F1 absolute + R2-1: 0.831 / 0.500 / 0.713** (US 1926–2009 / US 2010–2026 / developed 1990–2026), 10th percentile 0.518 / 0.367 / 0.532, stop in 97.7 / 100 / 97.8 % of windows, 0.76 / 1.00 / 0.81 user events per decade, worst 5-year loss −44.7 / −25.4 / −43.8 % (no stop: −84.0 / −30.6 / −53.6 %); **F2 relative: never fires, 1.000.** | [1], [2], [3] | Part B, "design D-core" | own | low |
| 6 | 10-month-average timing rule: the calibrated relative kill (51.5 %) fired in 16.1 % of US in-sample 10-year windows and never in the hold-out or developed sample, leaving the median unchanged (0.843 / 0.673 / 0.995 of buy and hold); falling back to the index made the worst 5-year loss larger (−51.8 % vs −47.4 %); adding F1 lowered the median to 0.819 / 0.660 / 0.995. | [1], [2], [3] | Part B, "design D-sma" | own | low |
| 7 | Under normal i.i.d. outcomes "the recovery spans three times the period involved in accumulating the maximum quantile loss"; some hedge funds "may be firing more than three times the number of skillful portfolio managers" than they intended by using traditional metrics. | [4] | Abstract; Section 6, Theorem 1 | peer-reviewed | medium |
| 8 | Drawdown rules "can be particularly useful ... by detecting managers that lose their ability to outperform"; as risk reduction they affect "both expected returns and risk". | [5] | Man Group summary page of the JPM article (abstract) | abstract | medium |
| 9 | Plan sponsors' terminations: "if plan sponsors had stayed with fired investment managers, their excess returns would be no different from those delivered by newly hired managers" (3 400 sponsors, 1994–2003). | [7] | Abstract | abstract (peer-reviewed) | medium |
| 10 | Institutional reallocation 1984–2007: "Investment products that receive contributions subsequently underperform products experiencing withdrawals over one, three, and five years." | [8] | Abstract | abstract (peer-reviewed) | medium |
| 11 | Mutual-fund subadvisor turnover: "no evidence of improvements in return performance related to departures". | [9] | Abstract | abstract (peer-reviewed) | medium |
| 12 | The regulatory "kill functionality" for algorithmic trading is an operational emergency control: a firm "shall be able to cancel immediately, as an emergency measure, any or all of its unexecuted orders"; it is not a performance stop. | [12] | Commission Delegated Regulation (EU) 2017/589 (RTS 6), Article 12(1) | primary | high |
| 13 | The expected maximum drawdown of Brownian motion grows like the square root of the horizon at zero drift, logarithmically with positive drift and linearly with negative drift. | [6] | Abstract | abstract (peer-reviewed) | medium |
| 14 | Optimal policy under a floor at α × running maximum: risky investment "in proportion to the “surplus” Wt ‐ αMt" (gradual, not 0/1). | [11] | Abstract | abstract (peer-reviewed) | medium |
| 15 | Stop-loss rules on index futures: "At longer sampling frequencies, certain stop-loss policies can increase expected return while substantially reducing volatility" (counter-evidence to "a stop always costs return"). | [10] | Abstract | abstract (peer-reviewed) | medium |
| 16 | `benchmark.py` (BENCHMARK.md defaults, 1 round trip a year, no exemption): break-even 8.09 % gross over 3 years in the 7 % scenario (809.1 bps per round trip); an ETF core with F1 (gross −0.2 / 3.4 / 5.0 % a year) ends 10 years at 500 000 CZK with 486 665 / 660 636 / 753 373 CZK vs 966 791 CZK. | [1], BENCHMARK.md | `data/grid.txt`, `data/projection.txt` | own | low |

Every row has its excerpt or output line in `data/sources.md`. Rows 7 to 15 are other settings
(managers, theory, regulation); they interpret the own results and do not raise their
confidence (PROTOCOL 4.7).

## Analysis

**Setup.** Part A treats the log of the bot's wealth divided by buy and hold's as a Brownian
motion with drift μ (the true edge) and volatility σ (tracking error), checked monthly for 10
years, 200 000 paths per σ. This is the textbook null for "is the strategy still beating the
benchmark" (Bailey and López de Prado use the same normal i.i.d. frame, #7; Magdon-Ismail et
al. give the drawdown distribution, #13). Part A2 replaces the normal shocks by 12-month blocks
of a real timing rule's active returns. Part B applies the four forms to history with the same
inputs and sha256 as the reviewed runs 20261217T0300 and 20261218T0300; F1 reproduces their
numbers exactly (0.831 / 0.500 / 0.713, worst −44.7 %), which validates the code. Code
`data/stop_forms.py`, output `data/stop_forms.txt`.

**1. A relative kill rule that spares good strategies is weak (Q-145).** The calibrated
threshold is about 4 tracking errors of relative drawdown (#1). That is a lot: a strategy with
8 % tracking error must fall a third behind buy and hold before it is killed. And even then the
rule has little power: a strategy with no edge survives a decade in 83 % of cases, one that
loses 2 points a year to the benchmark in 59 % (#2), and when the kill comes it comes after
six to seven years, when most of the damage is done. The reason is simple arithmetic: with an
information ratio μ/σ of 0.1 to 0.25, ten years are far too short to separate edge from luck
(Magdon-Ismail: drawdown grows with √T at zero drift and only logarithmically with positive
drift, #13). Only at low tracking error (2 % to 4 %, an information ratio of 0.25 to 0.5 for a
1-point edge) does the rule earn its keep: a −2 point strategy is killed in 77 % to 100 % of
decades. Bailey and López de Prado reach the same conclusion from the other side: limits tight
enough to stop bad managers fire skilled ones, possibly more than three times as many as
intended (#7). The pre-registered expectation (1.6 to 2.0 × σ√10, zero-edge kill 12 % to 25 %)
was roughly right for σ ≥ 6 %; at σ = 2 % the zero-edge kill rate (42 %) exceeds the refutation
bar of 40 %, which is exactly the low-tracking-error exception.

**2. Non-normal returns do not rescue it.** The timing rule's real active returns have a
tracking error of 13.3 %, more than the 8 % to 10 % I expected, and almost no skew; the
bootstrap threshold (48.5 %) is within a quarter of the Brownian one (51.5 %), and the kill rates
are similar or lower (#4). Refutation (c) does not apply.

**3. On history the calibrated kill rarely matters.** For the timing rule it fired in 16 % of
US in-sample decades and never later, and changed no median (#6). One subtlety matters for the
design: after a relative kill the bot should hold the benchmark, not cash, because a relative
kill says "this strategy has no edge", not "the market is dangerous". That fallback can deepen
the loss in a crash (1929 to 1932: −51.8 % vs −47.4 %), which shows that a relative kill is
**not a loss limit**.

**4. The absolute stop on an ETF core is the expensive part (Q-168).** On a core that is the
benchmark, F1 keeps a median 0.50 to 0.83 of buy and hold over 10 years, sells after a 20 % fall
in almost every decade, and asks the user to decide after the second stop about once a decade
(#5). It does cap the 5-year loss (−44.7 % instead of −84 % in the 1930s; −25.4 % instead of
−30.6 % since 2010), but at a price the user has already said he would not pay with his own
money: he holds buy and hold and would buy more, not sell, in a crash (U-11). A relative stop on
the same core never fires (#5). In `benchmark.py` terms the stopped core earns −0.2 % to 5.0 % a
year gross against 7 %, and at 500 000 CZK it trails by 213 000 to 480 000 CZK after 10 years
(#16).

**5. What each form is for.** The evidence separates three jobs that the single "20 % stop"
currently mixes:
- *Operational failure* (runaway orders, a bug, a broken data feed): this is what the
  regulators call kill functionality (#12): cancel orders at once, independent of performance.
  The bot needs it in any design (run 20261216T1500 lists it).
- *Loss limit*: only an absolute stop caps losses, and only without automatic restarts (run
  20261217T0300). It is worth having on capital the user would not otherwise hold, that is on
  an active sleeve, not on the ETF core.
- *Edge lost*: a relative rule, calibrated to the tracking error (#1), with the benchmark as
  fallback. Van Hemert et al. support drawdown rules for this job (#8), but the institutional
  evidence shows that firing on past underperformance usually does not improve later returns
  (#9, #10, #11), and the simulation shows why: low power at realistic information ratios. So
  the real protection against a strategy without edge is the pre-registered historical gate and
  a small allocation (D6), not the live kill rule.

**6. Proposed form for the synthesis (Q-143).**
- *ETF-based core* (the user's own buy and hold, or the ETF leg of a core-plus-overlay account):
  **no automatic stop**; a 20 % drawdown from the peak sends the user an alert and a
  pre-written reminder of his own rule (U-11), nothing is sold.
- *Active sleeve* (overlay or strategy capital, measured on its own capital and P&L): the
  user's absolute 20 % stop with one automatic restart (U-23) applies to the sleeve; in an
  overlay design the sleeve's result is by construction the account's result relative to the
  benchmark, so here "absolute on the sleeve" and "relative on the account" are the same thing.
- *Relative kill*: K1 calibrated by the table in #1 from the strategy's backtest tracking
  error at a +1 point edge (for example 33.5 % at 8 %, 41 % at 10 %); on a kill the sleeve
  goes to the benchmark (or cash for a pure futures overlay, whose benchmark exposure is the
  ETF leg anyway). Where the tracking error is above about 6 %, state plainly that the rule only
  catches gross failure and report it yearly rather than relying on it.
- *Operational kill*: always on.
This changes the scope of the user's rule "a 20 % drawdown from the account's peak stops all
trading" (PROTOCOL 4.6) for the core, so it goes back to him (question below).

**7. Graduated control.** Grossman and Zhou's policy (#14) is the alternative to the 0/1 stop;
the 15:00 run of today tests it (Q-144). Kaminski and Lo (#15) show that stops can add return
when returns trend at the stop's horizon; the 2010 to 2026 hold-out (0.500) shows the opposite
regime. Neither changes the core argument: the user does not want the core sold.

**Strategy evidence checklist (PROTOCOL 4.4)** for "ETF core under the F1 stop" (the only
strategy-like object assessed; the relative rules are risk rules). 1. US daily 1926–2026,
developed monthly 1990–2026. 2. Hold-out 2010–2026 and a second market; nothing tuned.
3. 10 bps a switch; tax via `benchmark.py`. 4. Not a published edge. 5. Reproduces reviewed
runs 20261217T0300 and 20261218T0300 exactly. 6. Risk rules logged as descriptive trials in
`trials.md`; no Sharpe selection. 7. Any UCITS index ETF. 8. Feasible at every size. 9. Below
buy and hold in every sample (#5). 10. Return over time: gross −0.2 / 3.4 / 5.0 % a year
(pessimistic = US hold-out 0.500, base = developed 0.713, optimistic = US in-sample 0.831,
each converted as 7 % × ratio^(1/10)); volatility about 13 % to 15 %; about 0.3 round trips a year
(modelled as 1, conservative); position fraction 1. `--project` after 10 years at 250 000 /
500 000 / 1 000 000 CZK, base: 330 318 / 660 636 / 1 321 273 CZK vs 483 396 / 966 791 /
1 933 582 CZK (1, 3, 5 years in `data/projection.txt`). Grid: break-even 6.90 % (1 year) and
8.09 % (3 years) gross in the 7 % scenario, 689.5 and 809.1 bps per round trip; full grid with
0 %, 4 %, 10 % and the 20 % volatility column in `data/grid.txt`.

**Counter-arguments and limitations.** (a) Brownian active returns with constant μ ignore edge
decay; a strategy whose edge turns from +2 to −4 points midway is caught somewhat faster, but
the median kill still comes years later. (b) Bootstrap and history use one timing rule; an
overlay with fatter tails could behave differently (its 9.55 % hold-out tracking error from run
20261218T1500 sits between the table rows 8 % and 10 %). (c) Monthly monitoring; daily would
raise kill rates slightly (closed form vs Monte Carlo, #3). (d) The institutional evidence
(#9 to #11) concerns managers chosen by people, not pre-registered rules; it supports "noise
dominates" but is indirect. (e) Khorana (1996) reported improvements after replacing
underperforming fund managers (relative to the same fund's past), not opened in this run (see
leads); Kostovetsky and Warner, with sharper tests, found none (#11). (f) No tax in the window
statistics; with tax every stop that realises gains is worse.

**Deviations from the pre-registration.** None in the code or parameters. The SMA rule's
tracking error (13.3 %) was outside the pre-registered σ grid, so its threshold was computed for
its own σ as planned. The K2 fallback was not run on history (only K1, as pre-registered).
Bailey and López de Prado's full text was opened; Van Hemert et al. only as the publisher-
sponsored summary page (the full-text flipbook did not render as text).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #7 triple penance and firing skilled managers | [4] eScholarship PDF, abstract and Theorem 1 | confirmed word for word | none |
| #9 fired vs hired managers | [7] EconPapers abstract | confirmed word for word | none |
| #8 drawdown rules detect lost skill, risk reduction costs return | [5] Man Group page | confirmed word for word | none |
| #1, #2, #5 own numbers | re-ran `stop_forms.py` output check against the reviewed F1 numbers of run 20261218T0300 | identical (0.831 / 0.500 / 0.713, −44.7 %) | none |

Extra counter-evidence search: "absolute drawdown stop-loss on equity index improves long-run
return out-of-sample" (search log): only short-sample optimisation papers and a crypto preprint,
no credible long-sample evidence that an absolute stop raises an index's return; conclusion
unchanged. Confidence caps: all own rows low; abstract-only peer-reviewed rows medium; #7
(full text, one study) medium; #12 law text high. No row exceeds its cap.

## Implications for EvilTrade

- **D6:** the live risk rules should be split into operational kill (always), loss limit
  (absolute 20 % with one restart, on the active sleeve's own capital) and edge-lost kill
  (relative, calibrated by tracking error, falling back to the benchmark). The live kill rule
  cannot be the main protection against a strategy without edge; the historical gate and a small
  allocation are.
- **D1:** an ETF-based design under the absolute account stop is far behind buy and hold
  (median 0.50 to 0.83 over 10 years); without a stop on the core, the stop drag only applies to
  the sleeve, which removes one of the obstacles named on 2026-12-18 (5.3 % vs 12.1 % a year)
  but not the main one, the missing edge.
- **Q-018:** drawdown limits for a chosen strategy should be expressed in tracking-error units
  (table #1), not as a round percentage.
- **For the synthesis (18:00):** use the form in Analysis point 6 (unreviewed until the 21:00
  review).

Questions for the user:
- **U-new (stop on the ETF core):** Your rule "a 20 % fall from the peak stops the bot" would
  also sell the ETF part of an account in almost every decade and keep only 50 % to 83 % of buy
  and hold's 10-year result, although you said you would not sell your own ETF in a crash. Should
  the 20 % stop (with one restart) apply only to the bot's **active part** (overlay or strategy
  capital), with the ETF core never sold automatically and only an alert to you at −20 %
  (recommended), or to the whole account as now?

## Open questions

1. Add the relative kill rule K1 (threshold from tracking error, fallback to the benchmark) and
   sleeve-level stop accounting to `tools/backtest/`, so candidate tests report the stop form
   proposed here. (D6; P3) (run 20261219T0300)
2. Since a live relative kill has power only at low tracking error, is a low-tracking-error
   version of the best remaining candidate (for example a 20 % to 30 % small-cap momentum
   sleeve, tracking error about 3 % to 4 %) a better live design than a full allocation, at the
   same expected edge per unit of tracking error? (D1, D6; P3) (run 20261219T0300)

## Sources

1. Own calculation: `data/stop_forms.py` (imports `french`, `prep` from run 20261217T0300), output `data/stop_forms.txt`; `tools/benchmark.py` outputs `data/grid.txt`, `data/projection.txt`. 2026-12-19.
2. Kenneth R. French Data Library, F-F Research Data Factors (daily) and Developed 3 Factors (monthly), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, downloaded 2026-12-19 by `../20261217T0300_Restart-Rule-After-DD-Stop/data/fetch_inputs.sh`, sha256 identical to `inputs.sha256` of that run; full data.
3. Kenneth R. French Data Library, F-F Research Data Factors (monthly), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip, downloaded 2026-12-19, sha256 75e1a6eecb3fa6d5d933606b25f7b82b856c25f41da46600bcea1f3e339d80bf; full data.
4. Bailey, D. H. and López de Prado, M., "Stop-outs under serial correlation and 'the triple penance rule'", Journal of Risk 18(2) (2015), doi 10.21314/jor.2015.317, https://escholarship.org/uc/item/758637dr (PDF https://escholarship.org/content/qt758637dr/qt758637dr.pdf, author version October 2014, marked "Peer reviewed"), accessed 2026-12-19, full text.
5. van Hemert, O., Ganz, M., Harvey, C. R., Rattray, S., Sanchez Martin, E. and Yawitch, D., "Drawdowns", Journal of Portfolio Management (September 2020), summary page https://www.man.com/insights/drawdowns, accessed 2026-12-19, abstract only (full-text eprint is an image flipbook).
6. Magdon-Ismail, M., Atiya, A. F., Pratap, A. and Abu-Mostafa, Y. S., "On the maximum drawdown of a Brownian motion", Journal of Applied Probability 41(1) (2004) 147-161, https://www.cambridge.org/core/journals/journal-of-applied-probability/article/on-the-maximum-drawdown-of-a-brownian-motion/F9E3B8A454B020DDEBF0AC3390EF7807, accessed 2026-12-19, abstract only.
7. Goyal, A. and Wahal, S., "The Selection and Termination of Investment Management Firms by Plan Sponsors", Journal of Finance 63(4) (2008) 1805-1847, https://econpapers.repec.org/RePEc:bla:jfinan:v:63:y:2008:i:4:p:1805-1847, accessed 2026-12-19, abstract only.
8. Stewart, S. D., Neumann, J. J., Knittel, C. R. and Heisler, J., "Absence of Value: An Analysis of Investment Allocation Decisions by Institutional Plan Sponsors", Financial Analysts Journal 65(6) (2009) 34-51, https://econpapers.repec.org/RePEc:taf:ufajxx:v:65:y:2009:i:6:p:34-51, accessed 2026-12-19, abstract only.
9. Kostovetsky, L. and Warner, J. B., "You're Fired! New Evidence on Portfolio Manager Turnover and Performance", Journal of Financial and Quantitative Analysis 50(4) (2015) 729-755, https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/youre-fired-new-evidence-on-portfolio-manager-turnover-and-performance/D3ED76B0012B2EEF2775F7F8DC20BA47, accessed 2026-12-19, abstract only.
10. Kaminski, K. M. and Lo, A. W., "When do stop-loss rules stop losses?", Journal of Financial Markets 18 (2014) 234-254, https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254, accessed 2026-12-19, abstract only.
11. Grossman, S. J. and Zhou, Z., "Optimal investment strategies for controlling drawdowns", Mathematical Finance 3(3) (1993) 241-276, https://econpapers.repec.org/RePEc:bla:mathfi:v:3:y:1993:i:3:p:241-276, accessed 2026-12-19, abstract only.
12. Commission Delegated Regulation (EU) 2017/589 (RTS 6, organisational requirements of investment firms engaged in algorithmic trading), Article 12, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32017R0589, accessed 2026-12-19, official page (law text).
13. Reviewed runs: [20261217T0300_Restart-Rule-After-DD-Stop](../20261217T0300_Restart-Rule-After-DD-Stop/README.md), [20261218T0300_Futures-Cash-Restart-Split-Tax-Tools](../20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md), [20261218T1500_DA-Equity-Plus-Trend-Overlay](../20261218T1500_DA-Equity-Plus-Trend-Overlay/README.md).

Leads not accessed: Lo and Remorov, "Stop-loss strategies with serial correlation, regime
switching, and transaction costs", Journal of Financial Markets 34 (2017) (search result only);
Khorana (1996, 2001) on fund manager replacement (search result only); the full text of Van
Hemert et al. (2020) with its hitting-probability tables; Chekhlov, Uryasev and Zabarankin
(2005) on conditional drawdown (not searched for lack of time).
