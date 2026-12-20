# Graduated drawdown control versus the 0/1 stop

- Run: 20261219T1500_Graduated-Drawdown-Control
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-144, Q-168   Decisions: D6, D1
- Research question: Does graduated drawdown control, exposure = min(1, m × (equity − 0.8 × peak) / equity) with m fixed in advance, keep more of buy and hold's 10-year result than the 0/1 stop with one restart (R2-1) while keeping the loss near 20 %, on long US and world-index samples with costs and Czech tax?
- Devil's advocate: no
- Length: about 3 000 words of text without the pre-registration and Sources, at the upper end because the four samples, the tax path and the literature answer one pre-registered criterion; splitting would have duplicated the simulation.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. Graduated control (Grossman–Zhou / CPPI form with floor 0.8 × running peak, exposure capped
     at 1x) keeps the drawdown from the peak close to 20 % when rebalanced daily (worst case
     about 20 % to 25 %, the excess coming from overnight gaps such as 19 October 1987), but
     not when rebalanced only monthly (single months of −20 % to −30 % in 1929 to 1932 break the
     floor; worst case about 25 % to 35 %).
  2. The **pure ratchet** (peak never resets) locks the account near cash after the first deep
     bear market: once equity is near the floor, exposure is near zero and only cash interest can
     rebuild the cushion. Expected: in 10-year windows that contain a bear market of more than
     about 30 %, the ratchet ends mostly in cash and does about as badly as the stop with no
     restart (R0 of run 20261217T0300).
  3. With the same **one automatic reset** as R2-1 (reset the peak to current equity at the
     first month-end close with the index above its 10-month average, once the drawdown from
     peak is at least 15 %), the primary variant G5-1 (m = 5, so fully invested at the peak and
     scaled down from the first loss) keeps a **higher median 10-year result than R2-1** in at
     least two of the three samples, by about 0.05 to 0.15 of buy and hold, because most 10 %
     to 19 % falls are ridden partly invested instead of being sold in full at −20 %. It still
     stays **below 0.90 of buy and hold** in every sample (it sells into every dip of more than
     a few percent and buys back late; CPPI is a long-convexity rule that loses in choppy
     markets). Expected median ratios about 0.60 to 0.90.
  4. m = 3 (only 60 % invested at the peak) gives up too much in rising markets (median ratio
     below 0.80); m = 10 (fully invested until about 10 % below the peak) behaves closer to the
     0/1 stop and breaks the floor more often.
  5. Turnover is far higher than buy and hold's (several units traded a year with daily
     rebalancing even with a no-trade band), and every sale of a lot younger than 3 years is
     taxed, so after Czech tax the gap to buy and hold widens.
  6. Overall: graduated control is a **better way to implement the user's 20 % limit** than the
     0/1 stop, but it does **not** reconcile the limit with the return goal; D1 is unchanged.
- **Why this prior:** reviewed runs 20261217T0300 (restart rules all below 0.90), 20261218T0300
  and 20261218T1500 (R2-1 left buy and hold at about 5.3 % a year from 2016 against 12.1 %),
  unreviewed run 20261219T0300 (R2-1 on a 1x core keeps a median 0.831 / 0.500 / 0.713 of buy
  and hold); the CPPI literature (portfolio insurance costs return in rising and choppy markets;
  gap risk with discrete rebalancing); Grossman and Zhou (1993) give the continuous-time optimum
  under exactly this floor; the theory warns that the floor is never left once touched.
- **What would refute or change it:** (a) G5-1 median 10-year ratio ≥ 0.90 in all samples
  (then graduated control does reconcile the limit with the return goal); (b) G5-1 below R2-1 in
  two or more samples (then the 0/1 stop is not dominated); (c) the pure ratchet does not lock
  (median ratio within 0.05 of the reset variant); (d) daily-rebalanced worst drawdown above 30 %
  (then the floor does not deliver the user's limit); (e) published out-of-sample evidence that
  CPPI or drawdown-floor strategies beat buy and hold of equities in return over long periods.
- **Own calculation (PROTOCOL 4.7), pre-registered:**
  - Rule G(m): at each decision bar, target exposure w* = clip(m × (E − 0.8 × P) / E, 0, 1),
    with E the account equity at the close and P its running peak; the rest earns the cash rate
    (French RF). Leverage never above 1x (PROTOCOL 4.6).
  - Variants: m ∈ {3, 5, 10}; reset rule ∈ {none (pure ratchet, "G"), one reset ("G-1")}; plus
    G5-∞ (unlimited resets with the same trigger) as a descriptive check. Primary: **G5-1**.
    Reset trigger: drawdown from P at least 15 % and a month-end close of the index above its
    10-month SMA of month-end closes; then P := E. After the single reset, the next approach to
    the floor is not reset ("waits for the user").
  - Rebalancing: US daily data, decision at close t, fill at close t+1 (one bar lag, the
    convention of runs 20261217T0300 / 20261218T0300), trade only if |w* − w| ≥ 0.05 (no-trade
    band fixed a priori); monthly data (developed, MSCI ACWI net in CZK), decision and fill at the
    month-end close, no band. Costs 10 bps per unit of exposure traded (same as the earlier runs).
  - Comparators: plain buy and hold (1x index), R2-1 (absolute 20 % stop, one R2 restart, then
    flat) computed with the same code.
  - Samples (same inputs and sha256 as runs 20261217T0300 / 20261218T0300, via that run's
    `fetch_inputs.sh`): US daily (French) 1926-07 to 2009-12 and 2010-01 to latest (hold-out
    only in the reporting sense, nothing is tuned); developed markets monthly 1990-07 onward;
    MSCI ACWI net in CZK monthly 2001 onward if the source still downloads.
  - Measures: 5- and 10-year windows starting every month: median and 10th percentile of the
    result relative to buy and hold, share of windows ≥ 1; worst drawdown from the running peak
    inside windows (and over the full sample), share of 10-year windows with a drawdown beyond
    20 % and beyond 25 %; average exposure; units traded per year; share of windows ending
    "locked" (exposure below 0.05); full-period CAGR for 2010 to latest and for 2016 to latest.
  - Czech tax: FIFO lots with the 3-year time test via `tools/backtest/cz_tax.py` (`LotBook`),
    15 %, no 100 000 CZK exemption (U-14), on the full 2010-to-latest path of G5-1 and R2-1 versus
    buy and hold (buy and hold taxed only on final sale, after the time test: zero); then
    `benchmark.py --grid` with the measured units traded as round trips and `--project` with
    pessimistic, base and optimistic gross returns derived from the window medians.
  - Success criterion: G5-1 is "better than R2-1" if its median 10-year ratio is higher in at
    least 2 of 3 samples **and** its daily-rebalanced worst drawdown from peak is at most 25 %.
    It "reconciles the limit with the return goal" only if, in addition, its median 10-year
    ratio is at least 0.90 in every sample. All variants are logged in `trials.md` before the
    results are read; they are risk rules, marked descriptive, not strategy trials.
- **Search plan:** (1) theory: Grossman and Zhou (1993), Cvitanić and Karatzas (1995) on
  drawdown constraints, Black and Perold (1992) / Black and Jones (1987) on CPPI, Estep and Kritzman
  (1988) TIPP; (2) empirical CPPI / portfolio-insurance performance: "CPPI empirical performance
  versus buy and hold", "portfolio insurance cost long run", "gap risk CPPI"; (3) drawdown control
  practice: Chekhlov, Uryasev and Zabarankin (2005), "drawdown control volatility targeting
  momentum"; (4) **opposite answer**: "CPPI outperforms buy and hold", "drawdown control improves
  risk-adjusted return out of sample", "time-varying portfolio insurance outperforms";
  (5) regulator or fund documents that describe a floor fund's realised results (for example
  ESMA or SEC material on protected / CPPI funds).

## TL;DR

Graduated drawdown control (exposure = min(1, m × (E − 0.8 × peak) / E)) is **not** the way to
reconcile the user's 20 % limit with the return goal: no variant keeps 0.90 of buy and hold's
median 10-year result in every sample (#1). Only the **pure ratchet** (peak never reset) keeps the
loss near 20 % without the user (worst 10-year-window drawdown −16 % to −23 % with daily
rebalancing, #2), and it keeps a median 0.45 to 0.86 of buy and hold (m = 5) while ending stuck
near cash in up to 42 % of decades (#3), as theory warns (#9). Allowing one reset, as with the 0/1
stop, raises the median to 0.59 to 0.91 but lets the loss reach about 30 % to 35 % (#1, #2); it
beats the 0/1 stop with one restart (R2-1) in 2 of 4 samples and fails the pre-registered success
criterion. Graduated control trades 3 to 9 times as much as R2-1 and, with Czech tax on lots held
under 3 years, gives back most of its pre-tax advantage (#4, #6). D1 is unchanged; the result
supports this morning's proposal of no automatic stop on an ETF core (unreviewed, run
20261219T0300) and offers the pure ratchet with m = 5 as the cleanest form of a hard automatic
limit where the user insists on one.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Median 10-year result vs buy and hold (US daily in-sample / US daily hold-out 2010+ / developed monthly 1990+ / MSCI ACWI net in CZK monthly 2001+): **R2-1 0.830 / 0.500 / 0.712 / 0.999**; G3 0.712 / 0.516 / 0.717 / 0.754; **G5 0.823 / 0.450 / 0.761 / 0.858**; **G5-1 0.820 / 0.593 / 0.910 / 0.867**; G10-1 0.916 / 0.728 / 0.847 / 0.943. No variant ≥ 0.90 in all four. | [1], [2], [3] | `data/graduated.txt`, "10-year windows" blocks | own | low |
| 2 | Worst drawdown from the running peak inside 10-year windows: G3 −21.4 / −16.3 / −18.6 / −17.4 %; **G5 −23.2 / −21.0 / −20.0 / −19.5 %**; **G5-1 −31.8 / −21.9 / −29.5 / −20.6 %**; G10-1 −34.4 / −27.2 / −35.0 / −24.0 %; R2-1 −44.9 / −27.5 / −43.8 / −30.9 %. With monthly instead of daily rebalancing on US data G5 reaches −29.2 % (G3 −19.9 %). | [1] | same, column "worst DD from peak"; block "US monthly ... rebalancing check" | own | low |
| 3 | The pure ratchet locks: G5 ends a 10-year window with exposure below 0.05 in 13.2 / 41.5 / 14.2 / 0.0 % of windows, G10 in 27.1 / 41.5 / 51.1 / 0.0 %. | [1] | same, column "share ending locked" | own | low |
| 4 | Units of exposure traded a year (10-year windows): G5-1 1.75 / 2.33 / 0.89 / 0.77, G5 1.53 / 1.67 / 0.69 / 0.72, R2-1 0.27 / 0.30 / 0.27 / 0.11. | [1] | same, column "units traded/yr" | own | low |
| 5 | US daily from 2016-01 to 2026-10 (the period behind "5.3 % vs 12.1 %"): CAGR buy and hold 14.75 %, R2-1 3.92 %, G3 7.46 %, G5 6.29 %, G5-1 9.15 %, G10-1 10.65 %. | [1] | "Full path US daily: 2016-01-04 to 2026-10-30" | own | low |
| 6 | After Czech tax (15 %, FIFO, 3-year test, no exemption, liquidated at the end): US 2010–2026 buy and hold 14.09 %, R2-1 6.27 %, G5-1 7.02 % (pre-tax 8.24 %; tax paid 0.394 of the starting capital), G10-1 7.54 %; ACWI in CZK 2010–2026 buy and hold 11.17 %, R2-1 11.17 % (never stopped), G5-1 8.27 %, G10-1 9.98 %; ACWI in CZK 2001–2026 buy and hold 5.07 %, R2-1 1.65 %, **G5-1 5.28 %, G10-1 6.52 %** (start just after the 2000 peak). | [1], [9] | "After Czech tax" blocks | own | low |
| 7 | Grossman–Zhou: under the floor α × running maximum the optimal risky investment is "in proportion to the “surplus”Wt ‐ αMt", and at an all-time high "the investment in the risky asset can be expected to fall". | [4] | Abstract | abstract (peer-reviewed) | medium |
| 8 | The Grossman–Zhou strategy "does not retain its optimal long-run growth property when generalized to the discrete-time setting". | [5] | Abstract | abstract (peer-reviewed) | medium |
| 9 | Near the limit "it can be impossible to escape it (depending on the risk-free rate)"; a manager trapped at the limit "will need to contact the client or the board to get a new limit"; "Drawdown control simply leads to a higher average risk aversion"; "daily allocation updates are sufficient". | [6] | Section 2.4 (p. 251); Section 4.4 (p. 266) | peer-reviewed | medium |
| 10 | Counter-evidence: in a 1997–2016 multi-asset out-of-sample test, drawdown control worked "with little or no sacrifice of mean–variance efficiency" and leverage could "further increase the return without increasing the maximum drawdown". | [6] | Abstract | peer-reviewed | medium |
| 11 | Block-bootstrap evaluation of stop-loss, synthetic put and CPPI: "a buy-and-hold strategy generates higher average excess returns" but no stochastic dominance either way; daily-rebalanced CPPI dominates less frequent rebalancing. | [7] | Abstract | abstract (peer-reviewed) | medium (with #12) |
| 12 | Under asymmetric GARCH simulation CPPI is "inferior in the majority of cases", worse after fees and costs, and dominated by buy and hold on risk-adjusted ratios. | [8] | Abstract | working-paper (abstract) | low |
| 13 | Counter-evidence: on 2007–2015 ETF prices CPPI outperformed other strategies on holding periods over 36 months. | [10] | Abstract | abstract (peer-reviewed, low-tier journal) | low |
| 14 | Czech law exempts the sale of a security only after more than 3 years of holding, so lots a graduated rule sells sooner are taxed. | [9] | § 4(1)(u), version 157 (1 Aug to 31 Dec 2026) | primary | high |
| 15 | `benchmark.py` (BENCHMARK.md defaults, both 100 000 CZK exemptions set to 0): break-even 8.09 % gross over 3 years in the 7 % scenario (809.1 bps per round trip); G5-1 at 1.6 / 5.5 / 6.0 % gross ends 10 years at 500 000 CZK with 566 309 / 783 392 / 817 124 CZK vs 966 791 CZK. | [1] | `data/grid.txt`, `data/projection.txt` | own | low |

Every row has its excerpt or output line in `data/sources.md`. Rows 7 to 13 interpret the own
results; they do not raise their confidence (PROTOCOL 4.7).

## Analysis

**Setup and validation.** `data/graduated.py` reuses the loaders of reviewed run 20261217T0300
(same four inputs, sha256 identical) and runs every rule through one simulation loop. R2-1 in this
code gives 0.830 / 0.500 / 0.712 against 0.831 / 0.500 / 0.713 in runs 20261218T0300 and
20261219T0300; the difference of 0.001 comes from charging the initial purchase to every rule.
Daily US data use a one-bar lag and a 5-point no-trade band; monthly data rebalance at month-end.

**1. The frontier, not a free lunch.** The results line up on one trade-off curve (#1, #2). Rules
that respect the user's 20 % from the peak without a person stepping in (G3, G5 pure ratchet)
keep a median 0.45 to 0.86 of buy and hold; rules that keep more (G5-1, G10-1) do it by resetting
the floor and so allow 30 % to 35 % losses from the original peak, the same way R2-1's restart
does. This is what the theory says: a drawdown floor acts like higher risk aversion (#9, and
Cherny and Obłój's equivalence found in the self-check search), and with a 1x cap the only way to
lower average exposure is to give up equity premium. The counter-evidence (#10) is real but does
not transfer: Nystrup et al. keep mean–variance efficiency (Sharpe ratio), and they raise the
return back by **leverage**, which PROTOCOL 4.6 excludes without the user's approval. At 1x,
"same Sharpe, lower risk" means lower return, and the user's goal is return.

**2. Against R2-1.** The pre-registered criterion fails. G5-1 beats R2-1 in the US hold-out
(0.593 vs 0.500) and developed sample (0.910 vs 0.712), loses in the US in-sample (0.820 vs
0.830) and clearly in the user's own currency (0.867 vs 0.999), and its daily worst drawdown
(−31.8 %) exceeds the 25 % bar. Graduated control does have a better **distribution**: the 10th
percentile is higher than R2-1's in three samples (for example 0.733 vs 0.517 US in-sample), so
the bad decades are less bad. But it also gives up return in the good decades, because it sells
from the first loss (at a 5 % fall from the peak G5 holds about 0.79) and sits below full exposure
after every correction until a new peak.

**3. In Czech crowns the 0/1 stop is nearly free.** A finding not anticipated in the
pre-registration: on MSCI ACWI in CZK from 2001, R2-1 kept a median 0.999 of buy and hold and
never fired from 2010 (#1, #6). The koruna's fall in equity crashes (2008, 2020) cushioned the
month-end drawdown in CZK. The large stop costs found in this morning's run (unreviewed, run
20261219T0300) come from US and developed indices in USD. For a CZK investor in a world ETF the
choice of stop form matters less than the US numbers suggest, and graduated control is worse
there (0.86 to 0.94).

**4. The ratchet locks, as theory warns.** The pure ratchet G5 ended in cash in 41.5 % of
hold-out decades (#3): after the 2020 and 2022 falls it sat near the floor and the cash rate could
not rebuild the cushion. Nystrup et al. describe exactly this and the human fix: "contact the
client ... to get a new limit" (#9). So a ratchet does not remove user decisions; it turns a
"stop" event into a "locked" state that needs one. Refutation (c) is mixed: the reset changed
little in the US in-sample and CZK samples (within 0.05) but a lot in the hold-out and developed
samples.

**5. Rebalancing frequency matters for the cap.** With monthly rebalancing G5 on US data broke
the floor to −29.2 % (window starting August 1931, fully invested into the September 1931 fall),
daily rebalancing held it at −23.2 % (window starting October 1987: the one-day lag around
19 October 1987). This agrees with Annaert et al.
and Nystrup et al. that daily updates are needed (#9, #11) and with Klass and Nowicki that the
discrete version is not the continuous optimum (#8). A bot would need daily checks at the close,
which is easy for software but not for the user's manual Trading 212 workflow.

**6. Tax and turnover.** Graduated rules trade 0.7 to 2.3 units a year against 0.1 to 0.3 for R2-1
(#4). Every sale of a lot younger than 3 years is taxed (#14), so on the US 2010–2026 path G5-1
paid 0.39 of the starting capital in tax and fell from 8.24 % to 7.02 % a year after tax (#6).
The CZK 2001 path is the one case where graduated control beat buy and hold after tax (5.28 % and
6.52 % vs 5.07 %): it started 9 months after the 2000 peak and sold before 2002 and 2008. That is
the start-date effect of a single path; the rolling 10-year medians in the same data are 0.867 and
0.943 (#1). Khokhlov's pro-CPPI result (#13) comes from the same kind of sample (2007–2015,
starting into the 2008 crash).

**Strategy evidence checklist (PROTOCOL 4.4)** for G5-1 as an account-level rule on an index ETF
(the only strategy-like object; the rest are risk rules). 1. US daily 1926–2026, developed monthly
1990–2026, MSCI ACWI net in CZK 2001–2026. 2. Hold-out 2010–2026 and two further markets;
nothing tuned (m, floor, band, reset fixed a priori). 3. 10 bps per unit traded, no-trade band;
explicit FIFO tax on two paths, `benchmark.py` for the grid. 4. CPPI and Grossman–Zhou are old
(1987 to 1993); the hold-out is after publication and is the worst sample (0.593). 5. No
independent replication of this exact rule; the CPPI literature agrees on lower average return
than buy and hold (#11, #12), with one low-quality exception (#13). 6. Seven variants logged as
descriptive in `trials.md` before results were read; primary variant fixed in advance.
7. Any UCITS index ETF; daily trading needs an API (IBKR) or a daily manual check; no shorting, no
leverage. 8. Feasible at every size; turnover is the constraint, not size. 9. Below buy and hold
in every sample's median, also after tax. 10. Return over time: gross 1.6 / 5.5 / 6.0 % a year
(pessimistic = US hold-out 0.593, base = ACWI CZK 0.867, optimistic = developed 0.910, each as
7 % × ratio^(1/10)); volatility about 11 % (exposure 0.7 to 0.8 × index 14 % to 15 %); worst
drawdown 22 % to 32 %; 0.4 to 1.2 round trips a year (modelled as 1); position fraction 1.
`--project` after 10 years at 250 000 / 500 000 / 1 000 000 CZK, base: 391 696 / 783 392 /
1 566 785 CZK vs 483 396 / 966 791 / 1 933 582 CZK (1, 3, 5 years in `data/projection.txt`).
Grid: break-even 6.90 % (1 year) and 8.09 % (3 years) gross in the 7 % scenario, 689.5 and
809.1 bps per round trip; 0 %, 4 %, 10 % scenarios and the 20 % volatility column in
`data/grid.txt`.

**Counter-arguments and limitations.** (a) Implicit daily rebalancing at a constant weight
between trades is free in the window statistics; the tax path trades it explicitly. (b) The 5-point
band and 15 % reset trigger are judgement values; other values move the curve but cannot leave it
(a less active rule is closer to buy and hold and gives a weaker cap). (c) MSCI ACWI in CZK uses a
flat 2.44 % cash rate (run 20261217T0300 convention). (d) No volatility-scaled or trend-conditioned
floor was tested (that would be a new strategy trial). (e) US paths are in USD; no FX tax effect.
(f) The CZK sample has only 192 overlapping 10-year windows (about 2.6 independent decades).

**Deviations from the pre-registration.** None in code or parameters. Hypotheses 1 to 4 and 6
were confirmed in direction; hypothesis 3 ("G5-1 above R2-1 in at least two of three samples")
landed at 2 of 4 with a failing drawdown bar, so it is counted as not confirmed. The ACWI CZK
results (point 3) were not anticipated. The Brady report was planned as a primary source on
portfolio insurance in 1987 but could not be downloaded; the Czech law text came from
zakonyprolidi.cz because the law tool refused (rate limit).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #7 Grossman–Zhou proportional to surplus | [4] EconPapers abstract, raw HTML grep | confirmed word for word | none |
| #9 trap at the limit, higher risk aversion | [6] PDF re-downloaded, `pdftotext` grep | confirmed; page numbers corrected to journal p. 251 / 266 | locator fixed in `sources.md` |
| #11 buy and hold higher average excess return | [7] IDEAS abstract, raw HTML grep | confirmed word for word | none |
| #1, #2 own numbers | R2-1 rows against runs 20261218T0300 / 20261219T0300 | 0.830 / 0.500 / 0.712 vs 0.831 / 0.500 / 0.713 (initial-cost convention) | noted in Analysis |

Extra counter-evidence search ("maximum drawdown constraint cost of insurance long-run growth
rate ... empirical", search log #19): only theory (Cherny and Obłój 2013, [11]: the drawdown
problem "is in fact equivalent to an unconstrained problem with a suitably modified utility
function"), which supports reading the floor as extra risk aversion; no empirical study showing a
1x drawdown floor beating buy and hold in return. Conclusion unchanged. Caps: own rows low;
abstract-only peer-reviewed rows medium (#7, #8, #11 with #12 for the shared direction);
#9, #10 one full-text study, medium; #12, #13 low; #14 law text read today, high.

## Implications for EvilTrade

- **D6 (risk rules):** if the user wants an automatic hard limit on equity exposure, the pure
  ratchet G5 rebalanced daily is the cleanest form: it keeps the loss within about 20 % to 23 %
  without a sell-everything event, but it costs about as much as R2-1 in median and locks the
  account in cash in some decades (the lock is then a user decision, as with R2-1's second stop).
  Graduated control with a reset is not a better compromise than R2-1. Neither fixes the cost.
- **D1:** unchanged. Graduated control does not make an equity bot beat buy and hold; the
  2016–2026 gap (R2-1 3.9 % vs 14.8 % a year) shrinks to 9.2 % vs 14.8 % with G5-1, still far
  behind.
- **For the synthesis (18:00):** supports the proposal of no automatic stop on an ETF core
  (unreviewed, run 20261219T0300); the 20 % limit belongs on active capital only. In CZK the
  stop's cost is smaller than the US figures suggest (point 3).

Questions for the user:
- None new. The question proposed by run 20261219T0300 (20 % stop only on the bot's active part,
  only an alert on the ETF core) covers it; if the user keeps an automatic limit on the whole
  account, the review can add that a graduated pure-ratchet form (m = 5, daily) is the
  recommended implementation.

## Open questions

1. If the user keeps an automatic 20 % limit on equity capital, should the bot implement it as a
   daily pure-ratchet graduated rule (G5) instead of the 0/1 stop with one restart, given similar
   median cost, a higher 10th percentile and no forced full sale? (D6; P3) (run 20261219T1500)
2. The 0/1 stop barely fired on MSCI ACWI in CZK (median 0.999 since 2001, never since 2010):
   should the stop-cost figures in INDEX.md and DECISIONS.md be quoted in CZK for a CZK investor
   rather than from US and developed USD indices? (D6, D1; P2) (run 20261219T1500)

## Sources

1. Own calculation: `data/graduated.py` (imports `french`, `prep`, `acwi_czk` from run 20261217T0300 and `LotBook` from `tools/backtest/cz_tax.py`), output `data/graduated.txt`; `tools/benchmark.py` outputs `data/grid.txt`, `data/projection.txt`. 2026-12-19.
2. Kenneth R. French Data Library, F-F Research Data Factors (daily) and Developed 3 Factors (monthly), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, downloaded 2026-12-19 by `../20261217T0300_Restart-Rule-After-DD-Stop/data/fetch_inputs.sh`, sha256 identical to that run; full data (primary).
3. MSCI ACWI net total return index in EUR (MSCI end-of-month index levels, code 892400) and ECB reference rate CZK/EUR (EXR M.CZK.EUR.SP00.E), URLs in the same `fetch_inputs.sh`, downloaded 2026-12-19, sha256 identical; full data (primary).
4. Grossman, S. J. and Zhou, Z., "Optimal investment strategies for controlling drawdowns", Mathematical Finance 3(3) (1993) 241-276, https://econpapers.repec.org/RePEc:bla:mathfi:v:3:y:1993:i:3:p:241-276, accessed 2026-12-19, abstract only.
5. Klass, M. J. and Nowicki, K., "The Grossman and Zhou investment strategy is not always optimal", Statistics & Probability Letters 74(3) (2005) 245-252, https://ideas.repec.org/a/eee/stapro/v74y2005i3p245-252.html, accessed 2026-12-19, abstract only.
6. Nystrup, P., Boyd, S., Lindström, E. and Madsen, H., "Multi-period portfolio selection with drawdown control", Annals of Operations Research 282 (2019) 245-271, doi 10.1007/s10479-018-2947-3, author's personal copy https://web.stanford.edu/~boyd/papers/pdf/multiperiod_portfolio_drawdown.pdf, accessed 2026-12-19, full text.
7. Annaert, J., Van Osselaer, S. and Verstraete, B., "Performance evaluation of portfolio insurance strategies using stochastic dominance criteria", Journal of Banking & Finance 33(2) (2009) 272-280, https://ideas.repec.org/a/eee/jbfina/v33y2009i2p272-280.html, accessed 2026-12-19, abstract only.
8. Constantinou, N. and Khuman, A., "How does CPPI perform against the simplest guarantee strategies?", University of Essex Finance Discussion Paper 09-03 (2009), https://repository.essex.ac.uk/10042/, accessed 2026-12-19, abstract only.
9. Act No. 586/1992 Coll., Income Tax Act, § 4(1)(u), consolidated version 157 (1 Aug to 31 Dec 2026), https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-19, official page (law text).
10. Khokhlov, V., "Perold-Sharpe rebalancing strategies in practice", Baltic Journal of Economic Studies 2(3) (2016), https://ideas.repec.org/a/bal/journl/2256-074220162320.html, accessed 2026-12-19, abstract only.
11. Cherny, V. and Obłój, J., "Portfolio optimisation under non-linear drawdown constraints in a semimartingale financial model", Finance and Stochastics 17(4) (2013) 771-800, https://ideas.repec.org/a/spr/finsto/v17y2013i4p771-800.html, accessed 2026-12-19, abstract only.
12. Runs: reviewed [20261217T0300_Restart-Rule-After-DD-Stop](../20261217T0300_Restart-Rule-After-DD-Stop/README.md), [20261218T0300_Futures-Cash-Restart-Split-Tax-Tools](../20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md), [20261218T1500_DA-Equity-Plus-Trend-Overlay](../20261218T1500_DA-Equity-Plus-Trend-Overlay/README.md); unreviewed [20261219T0300_Stop-Form-Absolute-vs-Relative](../20261219T0300_Stop-Form-Absolute-vs-Relative/README.md).

Leads not accessed: Report of the Presidential Task Force on Market Mechanisms (Brady report,
January 1988; SEC Historical Society and Yale EliScholar downloads returned HTML); Black and
Perold (1992) full text; Estep and Kritzman (1988) on TIPP; Cvitanić and Karatzas (1995) original;
Lo and Remorov (2017) on stop-loss with transaction costs.

## Review note (2026-12-20, review 20261220T2100)

The CZK result of this run ("R2-1 barely fired on MSCI ACWI net in CZK, median 0.999, never since
2010") holds only for **month-end checks**. Run
[20261220T0600_DA-Stop-Cost-In-CZK](../20261220T0600_DA-Stop-Cost-In-CZK/README.md) (reproduced by
the review) shows that with daily checks on MSCI's daily CZK series the same stop fires in every
decade since 2001 and keeps a median 0.65 of buy and hold. The CZK caveat in INDEX.md, DECISIONS.md
and U-25 is replaced; the USD results and the conclusions of this run are unchanged.
