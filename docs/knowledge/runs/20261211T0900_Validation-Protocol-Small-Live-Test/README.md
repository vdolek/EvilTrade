# What can a small live test prove? Validation protocol for EvilTrade

- Run: 20261211T0900_Validation-Protocol-Small-Live-Test
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-007, Q-016   Decisions: D6, D1
- Research question: What can a live test with 1 000 to 5 000 CZK and 12 or fewer round trips a year statistically prove, and what validation ladder and pre-registered kill and scale-up criteria should D6 adopt?
- Devil's advocate: no
- Length: about 3 500 words from TL;DR to Open questions; not split because the statistical limit (what a test can prove) and the resulting ladder and kill criteria answer one decision (D6) and depend on each other.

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

## TL;DR
A live test with 1 000 to 5 000 CZK and 12 or fewer round trips a year cannot show whether a
strategy has an edge over the benchmark: for a 2-point yearly edge at a tracking error of 8 to
12 points, a 50 % chance of a significant result takes about 43 to 97 years (#4), and a strategy
with no edge looks better than the benchmark after one to five years about as often as not
(#5, #14). The best-known statistical tools (minimum track record length, deflated Sharpe ratio,
haircut Sharpe ratio, probability of backtest overfitting) all point the same way: low Sharpe
ratios need decades of data, and every extra variant tried raises the bar (#2, #3, #6, #7, #8).
What a micro live test can do is check the mechanics (#11, #12) and measure real costs per
order to within a few basis points in a year (#13). So D6 should judge edge on pre-registered,
long out-of-sample history with an honest trial count, use the live test only for mechanics,
costs and kill rules, and keep the passive benchmark as the default.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The Sharpe ratio is an estimate with standard error √[(1 + ½SR²)/T] for IID returns; with 60 observations the SE is "0.188" when the true Sharpe ratio is 1.50. | [5] | p. 38, Eq. 9 | copy (of peer-reviewed) | medium |
| 2 | Minimum track record length, monthly IID normal returns, 95 % confidence: an observed annualised Sharpe of 0.5 needs "11.02" years to show that the true Sharpe exceeds 0; a Sharpe of 1.0 needs "2.90" years. Longer with negative skew or fat tails. | [1] | Section 5, Figure 10 | peer-reviewed (author's accepted version) | medium (with #3; #4 recomputes it) |
| 3 | A held-out test of time-series momentum returned "+55% over nine held-out years" and was "still under-powered (t ≈ 0.49√9 ≈ 1.5)"; "Certifying moderate low-frequency edges requires decades or breadth." | [7] | Summary item 2; section "Windows and power" | working-paper | low |
| 4 | Years of live record for a one-sided 5 % test: a 2-point yearly edge at 8 % tracking error needs 43 years for 50 % power and 99 years for 80 % power; at 12 % tracking error 97 and 223 years; a 5-point edge at 8 % needs 7 and 16 years. Round trips do not enter the formula. | own | `data/power_analysis.txt` | own | low (pure arithmetic; reproduces [1] Figure 10 exactly) |
| 5 | A 10-month moving-average long/cash rule on the US market (Ken French data, 10 bps per switch, before tax) had a yearly tracking error of 12.1 points against buy and hold in 1927 to 2025 and trailed it in 47 % of calendar years; to be significant after 5 years its average excess would have to exceed 8.9 points a year (after 1 year 20.0, after 10 years 6.3). | own, data [12] | `data/tracking_error.txt` | own | low |
| 6 | The expected maximum Sharpe ratio rises with the number of independent trials, so the same backtest Sharpe is significant after few trials and not after many; in the paper's example a Sharpe of 2.5 over 5 years of daily data has "only a 90% chance" of a true Sharpe above 0 given the trials run, but would have passed "after running only N=46 independent trials". | [2] | Abstract; numerical example, PDF pp. 9–10 | peer-reviewed (author's accepted version) | medium |
| 7 | The usual 50 % Sharpe haircut is wrong in both directions: for an annualised Sharpe below 0.4 the multiple-testing haircut is "almost always more than and sometimes much larger than 50%", above 1.0 "at most 25%". | [4] | JPM Fall 2015, p. 18 | peer-reviewed | medium (with #6) |
| 8 | Hold-out testing "tend[s] to be unreliable and inaccurate" for investment backtests; the probability of backtest overfitting (PBO) is the probability that the configuration that is best in sample underperforms the median configuration out of sample, estimated by combinatorially symmetric cross-validation. | [3] | Abstract; section on the four analyses, item 1 | peer-reviewed (author's revised version) | medium |
| 9 | Technical trading rules that beat the benchmark on 1897 to 1986 data even after a data-snooping correction did not continue: in 1987 to 1996 the best rule chosen by 1986 earned "2.8 percent with a nominal p-value of 0.322", and there was "scant evidence" of economic value. | [6] | Introduction; Section V | copy (of peer-reviewed) | medium |
| 10 | Paper trading is closer to live trading than a backtest but not equal: in a four-week real-money crypto test (24 Aug to 21 Sep 2026) the average absolute Sharpe gap fell from 1.91 (backtest vs live) to 0.94 (paper vs live), the paper-to-live return gap reached 6.38 pp, and the average execution price difference rose from about 0.31 ‰ (paper) to 1.86 ‰ (live). | [8] | Section 4.3, p. 8; Table 5 | working-paper | low |
| 11 | EU rules for investment firms' algorithms (RTS 6, by analogy only; they do not bind a retail client) require testing that the algorithm "does not behave in an unintended manner", a test environment "separated from its production environment", "predefined limits" on instruments, order value and numbers and positions before deployment, and an immediate "kill functionality". | [10] | Art. 5(4)(a), 7(1), 8, 12(1) | copy (of primary-old law text) | medium |
| 12 | The Trading 212 Public API has a separate paper-trading (demo) environment (`demo.trading212.com/api/v0`) next to the live one, for testing "without risking real funds". | [11] | API introduction, environments | primary | high |
| 13 | With 12 round trips a year (24 fills) and a slippage standard deviation of 10 bps per fill, one year of live trading pins down the mean cost per fill to about ±4 bps (95 %); with 4 round trips ±7 bps; 52 small monthly-plan or weekly test buys give ±2.7 bps. | own | `data/power_analysis.txt` | own | low (assumed SD) |
| 14 | In the standard cost model (Trading 212, EUR account, 2 round trips a year, 15 % volatility), a strategy with zero edge ends above the benchmark in 49 % of simulated paths after 1 year and 44 % after 10 years, and one with +1 point in 52 %; the difference in money between −1.5 and +1 point a year on a 2 000 CZK account after 1 year is about 50 CZK. | own, via [BENCHMARK.md] | `data/projection_test_cost.txt` | own | low |
| 15 | Counter-evidence search: a proposed "sequential" evaluation of trading strategies still uses the minimum track record length and only adds a floor of 30 observations and a third verdict, "longer track record required"; it does not shorten the record needed for a low Sharpe. | [9] | Evaluation steps, PDF p. 3 | working-paper | low |

Every row has its excerpt in `data/sources.md` (rows 4, 5, 13, 14: the calculation files).

## Analysis

### Why a small live test cannot prove an edge
The question for D6 is whether a test can tell a strategy with a real 1 to 5 point yearly edge
from one with none. That is a test of the mean of the yearly excess return over the benchmark.
Its noise is the tracking error, the volatility of the difference between strategy and
benchmark. For a long/cash timing rule on the same index, the tracking error comes from the
months when the rule is out of the market while the market moves; in the US data it was 12.1
points a year over a century (#5), so the rule's average excess is invisible next to its
year-to-year noise. For a tilt that stays invested (a factor or ML tilt, run 0600 today), the
tracking error is lower, say 4 %, but the edges in the evidence are also smaller (unreviewed,
run 20261211T0600_Strategy-Types-OOS-Evidence).

The arithmetic (#4) gives decades for any edge the literature makes plausible. The result does
not depend on the account size (percentages scale) and not on the number of round trips at a
fixed position frequency, because the decisions are few and the noise accrues by calendar
time. The published minimum track record length table (#2) agrees: even the market itself,
with an annual Sharpe ratio of about 0.5, needs 11 years to show that its Sharpe ratio is above
zero, and an excess-return Sharpe (information ratio) of 0.1 to 0.25 needs far longer. A 2026
held-out test (#3) found the same with real data: nine years of time-series momentum, a well
documented premium, produced t ≈ 1.5.

The opposite also holds: a positive first year says almost nothing. A strategy with no edge
beats the benchmark after a year about half the time (#14), and one with a real +2 point edge
still trails it after 5 years in about 29 % to 35 % of cases (`data/power_analysis.txt`). So
"scale up when the test made money" is a coin flip dressed as a decision, and "kill it when it
lost money in year one" would kill good strategies about 40 % of the time.

### Where evidence of edge has to come from
If live data cannot decide, the decision about edge must rest on history, and history is only
useful if it is not overfitted:
- Count every variant tried. The deflated Sharpe ratio (#6) and the haircut (#7) both make the
  required Sharpe rise with the number of trials, and the haircut is largest exactly for the low
  Sharpe ratios that low-turnover rules have (below 0.4 the haircut usually exceeds 50 %).
- Prefer rules fixed by someone else before the data: a published rule tested on data after
  its publication date. Sullivan, Timmermann and White (#9) show the pattern: rules that pass a
  data-snooping test on 90 years can still fail in the next 10.
- Plain hold-out testing is not enough when many configurations are compared (#8); with only a
  few pre-registered variants, a simple pre-/post-publication split plus the deflated Sharpe
  ratio is proportionate for this project.
- Even then, for a single-index rule the history available (about 100 years of US data, about
  25 to 30 years for global indices) cannot separate a 1 to 2 point edge from zero (#5 shows
  t = −1.1 for the 10-month rule over 99 years). In practice this means: a strategy enters
  the live phase only if its documented post-publication evidence is strong, and a single-index
  timing rule will usually not qualify on return; it can qualify only as a risk-reduction
  choice, as run 0300 concluded (unreviewed, run 20261211T0300_Low-Turnover-Rule-vs-BuyHold).

### What the micro live test can check
Things with many observations or binary outcomes, where one year is enough:
1. **Mechanics**: the bot sends the intended order (instrument, side, size), handles rejections,
   partial fills, holidays and API outages, and reconciles its positions with the broker's. RTS 6
   (#11) is a good checklist by analogy: unintended behaviour, separate test environment,
   predefined limits, kill functionality, change records. The Trading 212 demo environment
   (#12) allows the first stage without money.
2. **Costs**: the cost per fill against a reference quote (for example the Xetra mid price at
   order time). This is the single most useful number the test can produce, because the spread
   is still a placeholder in every break-even (Q-015). One year gives about ±4 bps (#13), which
   is enough to tell whether the 5 bps half-spread assumption holds. Paper trading cannot
   measure this: in the only controlled comparison found, execution price differences were
   about six times larger live than on paper (#10).
3. **Implementation shortfall against the rule**: the live account against a shadow calculation
   of the same rule at reference prices. This isolates errors and costs from the market and
   needs no years of data.
4. **Tax records**: per-lot records with one CZK conversion method (D7), checked once at year end.
5. **Operator behaviour**: whether the user overrides the bot (run 0300 found that persistence
   after losses drives retail losses).

### Proposed validation ladder for D6 (own synthesis, low)
0. **Pre-register** the rule, its parameters and the full list of variants to be tried, in the
   repository, before any backtest. Every later change is a new trial.
1. **Evidence gate**: published rule; post-publication or out-of-sample data; costs and Czech
   tax via `tools/benchmark.py`; deflated Sharpe ratio with the honest trial count. Pass if the
   pessimistic net result is not worse than the benchmark by more than the user accepts, or if
   the rule is chosen explicitly for risk reduction (lower drawdown) and the user accepts the
   expected return gap.
2. **Paper stage**: 1 to 3 months on the Trading 212 demo API; pass on zero unintended orders
   and correct reconciliation.
3. **Micro live**: 1 000 to 5 000 CZK for at least 12 months (at least 24 fills or 12 monthly
   plan buys); kill and scale-up criteria below.
4. **Scale-up**: decided on mechanics, measured costs and the absence of kill triggers, and on
   the evidence gate re-run with the measured costs, **not on the live return**.

Pre-registered kill criteria (any one stops trading until a fix is reviewed): an unintended
order or a position mismatch not resolved within a day; measured mean cost per fill above the
assumed cost by more than its 95 % interval after 24 fills (then re-run the evidence gate with
the measured value); implementation shortfall against the shadow rule worse than 1 point a
year; a manual override of the bot; any change to the rule outside the pre-registered list.
A loss limit is useful for the scaled account (for example stop if the drawdown exceeds the
benchmark's drawdown over the same period by 10 points), but at 2 000 CZK the money at stake is
tens of CZK (#14), so it guards behaviour rather than wealth.

**The passive default fits the same ladder**: monthly buys of the benchmark ETF through the API
pass stages 2 and 3 in the same way and produce the cost measurements; the only difference is
that the evidence gate is already passed. That also gives a simple answer to "when to scale":
the passive bot can scale as soon as its mechanics pass, an active rule only when the evidence
gate says so.

### Counter-arguments and limitations
- **"Trade count, not calendar time, gives power."** True for strategies with many independent
  bets (an intraday strategy with 200 trades a quarter). But D3 rules out high frequency on cost
  grounds, and a long/cash rule on one index makes a handful of decisions a year whose payoffs
  overlap with the market; their information is driven by calendar time. Breadth (the same rule
  on many markets) would help, but correlated equity markets add less than their number, and
  the user's account cannot hold many markets at 2 000 CZK (open question below).
- **Bayesian approach.** A prior from the literature combined with a short live record could
  in principle sharpen the estimate. The one paper found (Witzany 2021) could not be opened.
  The arithmetic suggests the live year would barely move a reasonable prior, so the decision
  would still rest on the prior, that is on history.
- **The analysis assumes normal, IID yearly excess returns.** Timing rules have skewed excess
  returns (large gains in crashes, small losses in rallies); [1] shows that skew and fat tails
  lengthen the record needed, so the numbers here are optimistic, not pessimistic.
- **The tracking error in #5 is from US data in USD**; a global index in CZK would differ, but
  not by enough to change decades into years.
- Sources #3, #10 and #15 are working papers; #1, #9 and #11 are third-party copies (originals
  not reachable from the container). The core conclusion does not depend on them: it follows
  from #2 and #4, which agree exactly.

### Deviations from the pre-registration
The prior is confirmed. Deviations: (a) the pre-registration estimated 16 to 36 years for a
5-point edge at 10 to 15 % tracking error; the calculation gives 16 to 56 years at 12 to 15 %
tracking error depending on power (#4), and 7 to 16 years at 8 %; same order. (b) No search found a method that shortens the
record for a low-frequency strategy; sequential testing (#15) does not. (c) Planned searches for
an FCA algorithmic trading review were dropped for time; RTS 6 covers the point. (d) Added a
tracking-error estimate from data (#5) that the pre-registration did not plan.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 MinTRL 11.02 years for Sharpe 0.5 vs 0 (monthly) | [1] re-downloaded, Figure 10 row "0.5 11.02" | confirmed, also reproduced by `power_analysis.py` | none |
| #7 haircut above 50 % for Sharpe < 0.4, at most 25 % above 1.0 | [4] re-downloaded, p. 18 | confirmed word for word | none |
| #3 TSMOM +55 % over nine years, t ≈ 1.5, "decades or breadth" | [7] re-downloaded | confirmed word for word | none |

Confidence check against PROTOCOL 4.3: #2 and #7 are peer-reviewed (author versions) alone or
with one other row: medium, not high, because they are statistical method papers without
independent out-of-sample replication in this run. #1, #9, #11 copies capped at medium. #3,
#10, #15 working papers: low. #12 official page read on the day: high. Own rows: low.

Extra counter-evidence search ("live trading record few months predicts strategy skill ...
short track record reliable", `data/search_log.md` #22): only blogs and forums, none trusted;
the one argument worth answering (trade count instead of calendar time) is answered above. No
change to the conclusion.

## Implications for EvilTrade

- **D6 (validation protocol)**: proposed leading option: the ladder above. Edge is judged only
  on pre-registered historical evidence with an honest trial count; the live test checks
  mechanics, measured costs, implementation shortfall, tax records and operator behaviour;
  scale-up never depends on the live return. Confidence: medium for "a small live test cannot
  prove an edge" (#2 with #4, #3), low for the exact ladder and thresholds (own synthesis).
- **D1**: strengthens the passive lean. An active rule can never earn trust from its own live
  record on a useful timescale, so it must earn it from history, where no single-index rule
  has shown a return edge (run 0300, unreviewed). The passive bot passes the same ladder and
  can scale as soon as its mechanics pass.
- **D4 / Q-015**: the micro live test is the cheapest way to replace the spread placeholder
  with a measured value; Trading 212 has a demo API for the paper stage (#12).
- **Benchmark**: the grid (`data/grid_t212_eur.txt`, `data/grid_t212_czk_fx.txt`) is unchanged
  from earlier runs: at 2 and 12 round trips on an EUR account a rule needs about 0 to 1 point a
  year of gross edge (about 8 bps per round trip at 12 round trips, 0 % to 10 % scenarios,
  1 year; up to 2.2 points at 50 000 CZK and 12 round trips in the 7 % scenario because of the
  tax cliff); on a CZK account with per-trade FX about 4.2 points at 12 round trips. This run
  assesses no strategy, so no "Return over time" row is proposed; `data/projection_test_cost.txt`
  only shows how little money a micro test risks.
- **Questions for the user**: one. Do you accept that the 1 000 to 5 000 CZK test cannot show
  whether a strategy makes money (it would take decades), so that the test checks only that the
  bot works correctly and what trading really costs, and that the move to 50 000 CZK will be
  decided on that plus historical evidence, never on the test's profit?

## Open questions
Appended to the Inbox of `open-questions.md`:
- 2026-12-11 | 20261211T0900_Validation-Protocol-Small-Live-Test | Backtesting and data | D6, D5 | P2 | Should the repository keep a trial register (every strategy variant backtested by any run or by the bot project, with its Sharpe ratio) so that the deflated Sharpe ratio can be computed with an honest trial count, and how many variants have runs 0300 and 0600 already tried implicitly?
- 2026-12-11 | 20261211T0900_Validation-Protocol-Small-Live-Test | Backtesting and data | D6, D2 | P3 | Can breadth (the same low-frequency rule on many ETFs or country indices) shorten validation materially, given the correlation of equity markets (effective number of independent bets), and is it feasible with fractional ETFs at 2 000 to 50 000 CZK?
- 2026-12-11 | 20261211T0900_Validation-Protocol-Small-Live-Test | Platforms and fees | D4, D6 | P2 | How does the Trading 212 demo API fill orders (at which price, with which delay, any simulated spread), so that the paper stage can be compared with live fills, and is the demo environment available to Czech accounts?

## Sources

1. Bailey, D. H., López de Prado, M., "The Sharpe Ratio Efficient Frontier", Journal of Risk 15(2), 2012; author's accepted version July 2012. https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf, accessed 2026-12-11, full text.
2. Bailey, D. H., López de Prado, M., "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality", Journal of Portfolio Management 40(5), 2014; author's version of 31 July 2014. https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf, accessed 2026-12-11, full text.
3. Bailey, D. H., Borwein, J. M., López de Prado, M., Zhu, Q. J., "The Probability of Backtest Overfitting", Journal of Computational Finance 20(4), 2017; authors' revised version February 2015. https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf, accessed 2026-12-11, full text.
4. Harvey, C. R., Liu, Y., "Backtesting", Journal of Portfolio Management, Fall 2015, pp. 12–28 (typeset article on the author's site). https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF, accessed 2026-12-11, full text.
5. Lo, A. W., "The Statistics of Sharpe Ratios", Financial Analysts Journal 58(4), 2002, pp. 36–52. https://traders.studentorg.berkeley.edu/papers/The-Statistics-of-Sharpe-Ratios.pdf, accessed 2026-12-11, third-party copy (original, members only: https://rpc.cfainstitute.org/research/financial-analysts-journal/2002/the-statistics-of-sharpe-ratios).
6. Sullivan, R., Timmermann, A., White, H., "Data-Snooping, Technical Trading Rule Performance, and the Bootstrap", Journal of Finance 54(5), October 1999. https://bashtage.github.io/kevinsheppard.com/files/teaching/mfe/advanced-econometrics/Sullivan_Timmermann_White.pdf, accessed 2026-12-11, third-party copy (original: https://doi.org/10.1111/0022-1082.00163).
7. Gençay, E., "What survives honest evaluation? Leakage-safe, search-aware assessment of LLM-driven trading strategy discovery", arXiv 2608.27734v1, 27 Aug 2026. https://arxiv.org/pdf/2608.27734, accessed 2026-12-11, full text.
8. Yu, X. et al., "Can AI Make Money in Crypto? Measuring the Gap from Backtests to Real Markets", arXiv 2609.34510v1, 28 Sep 2026. https://arxiv.org/pdf/2609.34510, accessed 2026-12-11, full text.
9. Bernardini, M. S., de Castro, P. A. L., "Is it a great Autonomous Trading Strategy or you are just fooling yourself", arXiv 2101.07217v2, 19 Nov 2021. https://arxiv.org/pdf/2101.07217, accessed 2026-12-11, full text.
10. Commission Delegated Regulation (EU) 2017/589 (RTS 6, organisational requirements of investment firms engaged in algorithmic trading), text as adopted by the EU. https://www.legislation.gov.uk/eur/2017/589/chapter/II/adopted, accessed 2026-12-11, third-party copy (original: https://eur-lex.europa.eu/eli/reg_del/2017/589/oj, not reachable from the container).
11. Trading 212, "Trading 212 Public API" documentation. https://docs.trading212.com/api, accessed 2026-12-11, official page.
12. Kenneth R. French Data Library, Fama/French 3 Factors, monthly (created from the 202610 CRSP database). https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip, accessed 2026-12-11, full data (used only for own calculation #5).

Leads not accessed:
- Witzany, J., "A Bayesian Approach to Measurement of Backtest Overfitting", Risks 9(1), 18, 2021. https://www.mdpi.com/2227-9091/9/1/18 (HTTP 403).
- EUR-Lex original of Regulation 2017/589 (HTTP 202, empty) and eScholarship copy of [3] (HTTP 202, empty).
- Wiecki et al. 2016 (Quantopian, 888 algorithms): used in run 20261210T0300; only forum and file-sharing copies found.
- arXiv 1905.08042 "Testing Sharpe ratio: luck or skill?" (not opened, time).

## Review note 2026-12-11

Daily review [20261211T2100](../20261211T2100_Daily-Review/README.md): Verified #2, #4 (power_analysis.py re-run: identical), #12 and, at random, #5 (tracking_error.py re-run: identical) and #13: all confirmed. Contradiction with run 20261211T1200 (reviewed the same day): the Trading 212 API and Invest Terms prohibit algorithmic trading, so the live micro stage of the ladder must be human-confirmed at Trading 212 or run at a broker that permits automation; the demo API for the paper stage is unaffected. The question for the user is carried into DECISIONS.md as U-7.
