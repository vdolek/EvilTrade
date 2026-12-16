# Backtest harness design

- Run: 20261216T1200_Backtest-Harness-Design
- Status: complete
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Inbox P1 (backtest harness, direction change 2), Q-016, Q-117   Decisions: D6
- Research question: What design of a reproducible backtest harness in `tools/backtest/` (cost and slippage model per venue, Czech tax, walk-forward and out-of-sample split, trial register, deflated Sharpe ratio, paper-to-live haircut) does the evidence on backtest pitfalls support, and what minimal version can be built now?
- Devil's advocate: no
- Length: about 3 100 words including tables and the source list; not split because the design and its minimal implementation have to be checked together. Code: `tools/backtest/` (harness.py, test_harness.py, examples/, README.md); `trials.md` got one row marked harness validation.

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

## TL;DR

The evidence supports a harness that makes the common errors impossible by construction rather
than one that relies on discipline: the signal sees only bars up to the decision bar and fills
at the next open by default (the convention of the established frameworks, #7, #9), every
position change pays venue costs, the user's 1x and 20 % drawdown limits and the Czech yearly
tax are built in, and every result is reported with the deflated Sharpe ratio using the honest
trial count from `trials.md` (#1) next to a paper-to-live haircut, because backtests of
published or marketed strategies lose roughly half of their Sharpe ratio, or 2 to 3 points a
year at 10 % volatility, once live (#4, #5, medium). A single hold-out is weak evidence on
short samples and ignores the number of trials (#2, #3), so it is kept only as the
pre-registered last check; walk-forward is the default scheme and CPCV/PBO wait until a run
tunes a parameter grid. A minimal module is now in `tools/backtest/` (about 400 lines, pandas
and numpy, 15 passing tests); it reproduces the published DSR example exactly and run
20261211T0900's SMA10 statistics to the second decimal (#13). No strategy is assessed here.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The significance of a backtest depends on the number of trials: in the paper's example an annualised Sharpe of 2.5 over 5 years of daily data has "only a 90% chance" of a true Sharpe above zero, and would have had "0.9505" after "N=46" trials. | [1] | Numerical example, pp. 9-10 | peer-reviewed (author's version) | medium (with #3) |
| 2 | A hold-out is "clearly inadequate for small samples"; it should not be applied below "1, 000 observations" (a weekly strategy needs at least "20 years"), and it ignores "the number of trials attempted". | [2] | "Comparisons to other approaches", pp. 6-7 | peer-reviewed (author's revised version) | medium |
| 3 | Out-of-sample tests on history are not truly out of sample ("there is no true OOS that uses historical data"); the common 50 % Sharpe haircut is "only a rule of thumb" and the right haircut is "nonlinear". | [3] | p. 12; section "In-Sample Multiple Testing versus Out-of-Sample Validation" | peer-reviewed | medium (with #2) |
| 4 | Sharpe ratios of published stock anomalies "decay by about one half after publication"; decay grows "by 5ppt" per later publication year, and signal complexity and sensitivity to outliers add "15%" of explanatory power. | [4] | Abstract; p. 3 | working-paper | low (medium with #5 for "live results are roughly half of backtests") |
| 5 | 1 726 marketed bank strategies, returns rescaled to 10 % volatility: pro-forma 3.6 % a year, live 1.5 % (decay −2.1 points, 6 months); 4.1 % vs 1.0 % (−3.1 points, 12 months, N = 1 694); maximum drawdown worse live for 54 % of strategies. | [5] | Table 3 "Full sample"; Table 8 | working-paper | low (medium with #4) |
| 6 | Walk-forward, "the most widely applied backtest scheme", "validates in one market situation, which can easily result in overfitting". | [6] | Section "Backtest Using Walk-Forward" | working-paper | low |
| 7 | NautilusTrader requires bars to be timestamped at the close of the interval so that a bar cannot be seen "before it formed"; it has no native next-bar-open fill, and using the current bar's open in the callback "introduces look-ahead"; intrabar path by default "Open -> High -> Low -> Close", a heuristic. | [7] | "Bar timestamp convention"; "Next-bar-open fills and look-ahead" | primary (official docs, own software) | high |
| 8 | NautilusTrader's default fill model applies "prob_slippage=0.0" (no slippage) unless the user configures one. | [8] | "Fill Models", defaults | primary | high |
| 9 | Backtrader fills a market order "with the 1st tick of the next bar (namely the open price)"; filling at the signal bar's open needs the explicit "cheat-on-open" mode. | [9] | bbroker module; cheat-on-open page | primary | high |
| 10 | Licences and maintenance (PyPI, 2026-12-16): backtrader GPLv3+, last release 1.9.78.123 on 2023-04-19; nautilus-trader LGPL-3.0-or-later, 1.231.0 on 2026-08-02; zipline-reloaded Apache-2.0, 3.2.1 on 2026-10-25; vectorbt 1.2.2 on 2026-11-28 under "Apache 2.0 with Commons Clause". | [10], [11] | JSON `info.license`, upload time; LICENSE.md | primary | high |
| 11 | Survivorship and delisting bias in crypto, 3 904 coins 2014-2021: "0.93%" a year for value-weighted and "62.19%" for equal-weighted portfolios; the size premium is overstated "by 50%" in a survivor sample. | [12] | Abstract | abstract (working paper, "Refereed No") | low |
| 12 | Continuous futures series must be adjusted at each roll (backward or forward, spread or ratio) or contract changes "introduce artificial price jumps". | [13] | "Continuous Futures", adjustment modes | primary | high |
| 13 | The new harness reproduces the DSR example (0.9004 at N = 100; 0.9505 at N = 46; 95 % crossed between N = 88 and 89 for normal returns) and run 20261211T0900's SMA10 result (1927-2025: mean yearly excess −1.35 points, tracking error 12.1 points, t −1.11, identical). | own, [1] | `data/dsr_reproduction.txt`, `data/sma10_replication.txt` | own | low |
| 14 | Look-ahead check on a random walk: a rule decided on bar t and filled at the next open earns Sharpe −0.13; the same rule written as a vectorised same-bar calculation (the classic look-ahead bug) shows 10.87. | own | `data/lookahead_check.txt` | own | low |
| 15 | Illustration of the built-in limits (US market from 1926-07, after yearly tax): SMA10 7.94 % a year with a 20 % drawdown stop that never restarts: 3.28 % (stopped 1929-10-31); buy and hold taxed every year 8.27 % against 10.34 % when held over 3 years (exempt). | own | `data/sma10_replication.txt` | own | low |
| 16 | With the honest trial count of `trials.md` (N = 28) the SMA10 result on the 2010-2026 hold-out has PSR 0.989 against zero but DSR 0.620. | own, [1] | `data/sma10_replication.txt` | own | low |

Every row has its excerpt in `data/sources.md` (rows 13 to 16: the calculation files).

## Analysis

### What the harness must guard against, and how

| Pitfall | Evidence | Built-in guard in `tools/backtest/harness.py` |
|---------|----------|-----------------------------------------------|
| Look-ahead (using the bar the decision is made on, or its future) | #7, #9, #14 | The signal function receives `prices.iloc[:t+1]` only; fills at `next_open` (default) or `next_close`; `same_close` raises an error unless `allow_same_bar_close=True` is set and justified. Bars are labelled by their close (as #7 requires). |
| Optimistic fills (no spread, no slippage) | #8 | Every position change pays `Venue.side_cost`: fee per order with minimum, percentage fee, fee per contract, half spread, slippage, FX. `VENUES["zero"]` exists only for tests. |
| Granularity and leverage | run 20261216T0300 (unreviewed): one FSXE = 147 143 CZK | `lot_value` rounds to whole contracts toward zero, `leverage_cap=1.0` (PROTOCOL 4.6). |
| The user's 20 % drawdown stop | PROTOCOL 4.6 | `dd_stop=0.20`; after a hit the strategy goes flat at the next fill and stays flat. |
| Czech tax drag | ITA s. 10 as recorded in D7; `benchmark.py` | 15 % of each positive calendar year, no carry-forward; test shows identical result to `benchmark.active()`. |
| Multiple testing | #1, #2, #3, #4 | `trial_count(trials.md)` and `dsr()`; `walk_forward_select` returns how many trials it consumed. |
| Hold-out weakness | #2, #3 | `holdout_split` exists but is reported only as the pre-registered last check; walk-forward with non-overlapping test windows is the default scheme. |
| Backtest-to-live decay | #4, #5 | `live_haircut()`: base = Sharpe halved and −2.1 points per 10 points of volatility; pessimistic = −3.1 points per 10 points and Sharpe × 0.27. |
| Survivorship | #11 | Not automatable here: the README of `tools/backtest/` requires a point-in-time universe for crypto and stocks and a statement in each run. |
| Futures rolls | #12 | Not built: feed back-adjusted continuous series and state the roll rule; roll costs must be added as extra trades until a roll module exists. |

### Build versus reuse

The pre-registration allowed for "a mature framework already covers this" (refutation c). The
frameworks do handle fills correctly by default (#7, #9), but none fits as the repository's
core: backtrader's last release is from April 2023 and it is GPLv3+, NautilusTrader is
LGPL and production-grade but large (event engine, Rust core) and needs hand-written roll
transitions and a fill model to be realistic (#8, #12), and vectorbt's Commons Clause is
harmless for private use but adds licence questions to a public repository with a proprietary
licence (#10, #11). What the project needs that none of them has is the Czech tax rule, the
user's two risk limits, the trial register and the haircut. A 400-line module that does those
and nothing else is easier to audit by a review run than a framework configuration. If a later
run needs intraday order-book or limit-order simulation, NautilusTrader is the candidate (open
question). The prior is confirmed on this point.

### Validation scheme

The literature does not support a single hold-out as the main test (#2, #3). Walk-forward is
the common practice but tests one market path (#6); combinatorial purged cross-validation was
reported to beat it on PBO and DSR in a synthetic study (lead not accessed). The design
therefore uses: (1) pre-registered rule and parameters; (2) walk-forward with anchored
training windows when a parameter is selected, otherwise the full sample; (3) a hold-out fixed
in the start commit (for published rules: the years after publication, the cleanest available
out-of-sample); (4) PSR and DSR with the register's N; (5) the haircut. CPCV and PBO are
deferred until a run actually tunes a grid of more than a handful of combinations, because
with one or two pre-registered rules there is nothing to select among. This deviates from
none of the pre-registration.

Example 16 shows why the trial count matters in practice: a Sharpe of 0.58 over 17 years of
monthly data passes a single test easily (PSR 0.989) but not after 28 trials (DSR 0.620), even
with the null variance V = 1/T, which is the mildest choice. `trials.md` does not yet record
the frequency and length of each trial's sample, so the variance of trial Sharpe ratios
cannot be estimated from it (open question).

### Paper-to-live haircut (Q-117)

Two independent working papers point the same way: anomaly Sharpe ratios halve after
publication (#4), and 1 726 marketed strategies lose 2.1 to 3.1 points a year of
volatility-adjusted return (10 % volatility) within the first year live (#5); risk also
worsens (drawdown worse live for 54 %, #5). The haircut in Q-117 (2 to 4 points a year) is
consistent with this at about 10 % to 13 % volatility. A risk is that both samples are of
published or marketed strategies, whose backtests were chosen to impress; a rule designed and
registered by this project may decay less, but the project's own trial count (28) shows it is
not free of selection either. The 73 % median decay of Suhonen et al. (2017) could not be
opened and is used only for the pessimistic case.

### Limits of the minimal version

Bar data only (no limit orders, no intrabar path), one instrument per backtest (several
markets need one run each and an external combination), tax on mark-to-market (exact for
futures, conservative for securities held over 3 years, which the benchmark comparison then
handles through `benchmark.py`), no financing of short ETF positions, no roll module, and the
drawdown stop has no re-entry rule. Each is stated in the module docstring. The engine is a
Python loop (about 0.1 ms per bar): fine for daily and monthly data over decades, slow for
years of 1-minute bars (millions of bars); a vectorised path would be needed then.

### Counter-arguments

- *Own code has its own bugs.* True; the 15 tests and two replications reduce, not remove,
  this. The replication found a real difference in the "share of losing years" (45 % vs 47 %),
  traced to when the switch cost is booked (`data/cost_booking_check.txt`); the money is the
  same. Review runs should re-run the tests.
- *Next-open fills are not always realistic either.* Opening auctions and gaps can be costly
  for larger orders; at 1 to 6 micro contracts this is small, but slippage should be set from
  measured fills (D6 live test) rather than assumed.
- *The haircut may double-count costs.* The bank-strategy decay in #5 is after the costs in
  those indices; applying it on top of explicit costs is conservative by design.

### Strategy checklist (PROTOCOL 4.4)

Not applicable: no strategy is assessed. The SMA10 numbers are a harness validation of an
already registered rule, not a new result; no `--grid` or `--project` run was needed.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #5 decay −2.1 / −3.1 points (Liu 2026) | arXiv PDF downloaded again, same sha256, Table 3 row found at line 1038 | confirmed word for word | none |
| #1 DSR example 90 % / 0.9505 / N=46 | author's PDF downloaded again (same sha256), both strings found | confirmed | none |
| #7 Nautilus no native next-bar-open fill | live page fetched again | confirmed ("does not provide a native next-bar-open fill mode") | none |
| Confidence caps | all rows checked against PROTOCOL 4.3: primary docs high (facts about own software, dated today); peer-reviewed medium only with a second row; working papers low, medium only together; own low | consistent | row 4/5 combined medium stated as "with" |

Extra counter-evidence search (search log 21): "out-of-sample close to backtest, trend following
live track record". It found no study in which backtests predicted live results well; the only
large-sample sources again show decay (Liu 2026; a Research Affiliates smart-beta paper that
could not be downloaded). Conclusion unchanged.

## Implications for EvilTrade

- **D6 (validation protocol):** the historical gate now has a tool. Proposed rule for the
  review: no active strategy passes the gate unless (a) it is pre-registered, (b) its
  walk-forward or post-publication result after costs and yearly tax beats buy and hold
  **after** the base haircut, and (c) its DSR with the register's N exceeds 0.95. Amendment A1
  (trial register) is implemented in code (`trial_count`).
- **D1, D3:** unchanged; the harness makes no claim about any strategy. It lowers the cost of
  the next steps (the overnight "buy the dip" rule, Inbox line of run 20261216T0300; leverage 2 to 3x
  research, Inbox 2026-12-16) once data is available (Databento credit, run 20261216T0600).
- **20 % drawdown stop:** example 15 shows that a stop without a restart rule can turn a
  decent rule into cash for the rest of the sample (US 1929). The live rule waits for Martin;
  backtests need a pre-registered assumption about what happens after a stop.

Questions for the user:
- After the 20 % drawdown stop the bot waits for you. For backtests, should we assume (a) it
  never restarts (most conservative, current harness), or (b) a restart rule fixed in advance,
  for example after 3 months or when the price is back above its 10-month average? This decides
  how much the stop costs in every strategy estimate.

## Open questions

- 2026-12-16 | 20261216T1200_Backtest-Harness-Design | Risk management | D6, D1 | P1 | After the 20 % drawdown stop, what restart rule (none, time-based, signal-based) do backtests assume? Without one a stop in 1929 kept SMA10 in cash until 2026 (3.3 % instead of 7.9 % a year, own). Needs the user's choice; the harness then implements it.
- 2026-12-16 | 20261216T1200_Backtest-Harness-Design | Backtesting and data | D6 | P2 | Should `trials.md` record each trial's return frequency, sample length T and per-period Sharpe, so the deflated Sharpe ratio can use the variance of trial Sharpe ratios instead of the null V = 1/T?
- 2026-12-16 | 20261216T1200_Backtest-Harness-Design | Backtesting and data | D6 | P2 | Validate the harness's futures path on real continuous futures (back-adjusted, explicit roll trades and roll costs) once Databento data is available; add a roll module and a multi-market portfolio wrapper.
- 2026-12-16 | 20261216T1200_Backtest-Harness-Design | Backtesting and data | D6 | P3 | Add CPCV and PBO (Bailey et al.; Arian et al. 2024, Knowledge-Based Systems, not accessed) before any run tunes a parameter grid of more than about 5 combinations.

## Sources

1. Bailey, D. H., Lopez de Prado, M., "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality", Journal of Portfolio Management 2014, author's version, https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf, accessed 2026-12-16, full text.
2. Bailey, D. H., Borwein, J. M., Lopez de Prado, M., Zhu, Q. J., "The Probability of Backtest Overfitting", revised February 2015 (Journal of Computational Finance), https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf, accessed 2026-12-16, full text.
3. Harvey, C. R., Liu, Y., "Backtesting", Journal of Portfolio Management, Fall 2015, https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF, accessed 2026-12-16, full text.
4. Falck, A., Rej, A., Thesmar, D., "Why and how systematic strategies decay", arXiv:2105.01380v1, May 2021, https://arxiv.org/pdf/2105.01380, accessed 2026-12-16, full text.
5. Liu, C., "Evaluating Structured Strategy Backtests: Peer Benchmarks, Regime Timing, and Live Performance", arXiv:2604.18821v1, April 2026 (preprint), https://arxiv.org/pdf/2604.18821, accessed 2026-12-16, full text.
6. Gort, B. J. D., Liu, X.-Y., Gao, J., Chen, S., Wang, C. D., "Deep Reinforcement Learning for Cryptocurrency Trading: Practical Approach to Address Backtest Overfitting", arXiv:2209.05559v6, January 2023, https://arxiv.org/pdf/2209.05559, accessed 2026-12-16, full text.
7. NautilusTrader documentation, "Bar-Based Execution", https://nautilustrader.io/docs/latest/concepts/backtesting/bar-execution/, accessed 2026-12-16, official page.
8. NautilusTrader documentation, "Fill Models", https://nautilustrader.io/docs/latest/concepts/backtesting/fill-models/, accessed 2026-12-16, official page.
9. Backtrader documentation, "Cheat-on-open", https://backtrader.com/docu/cerebro/cheat-on-open/cheat-on-open/, and `backtrader.brokers.bbroker`, https://backtrader.readthedocs.io/en/latest/api/brokers/backtrader.brokers.bbroker.html, accessed 2026-12-16, official pages.
10. PyPI JSON API for backtrader, nautilus-trader, zipline-reloaded, vectorbt, https://pypi.org/pypi/backtrader/json (and the same for the others), accessed 2026-12-16, official page.
11. vectorbt LICENSE.md, https://raw.githubusercontent.com/polakowo/vectorbt/master/LICENSE.md, accessed 2026-12-16, official page.
12. Ammann, M., Burdorf, T., Liebi, L., Stöckl, S., "Survivorship and Delisting Bias in Cryptocurrency Markets", University of St. Gallen repository record, 2022-11-28, https://www.alexandria.unisg.ch/handle/20.500.14171/108037, accessed 2026-12-16, abstract only.
13. NautilusTrader documentation, "Continuous Futures", https://nautilustrader.io/docs/latest/concepts/continuous_futures/, accessed 2026-12-16, official page.
14. Kenneth R. French Data Library, F-F_Research_Data_Factors_CSV.zip (CRSP 202610), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip, accessed 2026-12-16, data file (not committed; sha256 in the example script).

Leads not accessed: Wiecki, Campbell, Lent, Stauth (2016), "All that Glitters Is Not Gold", SSRN 2745220 (SSRN 403); Suhonen, Lennkh, Perez (2017), JPM (no open copy); Arnott, Harvey, Markowitz (2019), JFDS 1(1) 64-74 (SSRN 403; Duke record has no text); Arian, Norouzi Mobarekeh, Seco (2024), Knowledge-Based Systems 305, doi 10.1016/j.knosys.2024.112477 (ScienceDirect 403); McLean and Pontiff (2016), JF 71(1) (subscriber only); Research Affiliates, "Live from Newport Beach, It's Smart Beta!" (PDF connection failed).
