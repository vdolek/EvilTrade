# Final synthesis: does any design beat buy and hold, and which directions to put to the user

- Run: 20261219T1800_Final-Synthesis-Direction
- Status: complete
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-143, Q-168, Q-031   Decisions: D1, D3, D5, D6 (U-13 a)
- Research question: Final synthesis: given all reviewed runs and today's unreviewed inputs, is there any design (any horizon, 250 000 to 1 000 000 CZK, leverage only with the user's OK) that beats buy and hold in return after costs and Czech tax; which low-correlation complements are worth reporting; and which two or three directions, with return-over-time numbers per account size, should be put to the user?
- Devil's advocate: no
- Length: about 3 200 words of text with tables, above the soft limit because the synthesis covers all seven decisions and three directions in one place; splitting would separate the answer from its numbers.

## Pre-registration

Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** No design found in ten days of research beats VWCE buy and
  hold in return, in the base case, after costs and Czech tax (no 100 000 CZK exemption), at
  250 000, 500 000 or 1 000 000 CZK. The closest misses are (a) a long-only European small/mid
  cap momentum book (base about buy and hold minus 1 to 2 points a year) and (b) equity 1x plus a
  futures trend overlay (break-even not reached; not buildable granularly below about 1 000 000
  CZK). The only low-correlation complement worth reporting is trend following / managed futures
  (as a UCITS fund or ETF, not a self-run book), with a return below the benchmark. The
  directions to put to the user will be: (A) end the active research and keep his own buy and
  hold (optionally a passive momentum-factor tilt, no bot); (B) a small learning bot built on the
  broker-independent thin slice, one pre-registered rule, paper or micro live, honestly
  benchmarked and expected to lose to buy and hold by about 1 to 2 points a year on the capital
  it uses; (C) a capped experiment with the closest miss (European mid-cap momentum) on a
  limited share of the account, with fixed kill rules. Recommended: A, with B as the option if
  he values the engineering and the cost data. The 20 % stop belongs on active capital only, not
  on an ETF core.
- **Why this prior:** D1 has leaned "no active bot beats buy and hold" (medium) since
  2026-12-15 and survived devil's-advocate runs in both directions (2026-12-16, 2026-12-17,
  2026-12-18, and today's 06:00 run, unreviewed); today's honest DSR run (unreviewed) finds no
  candidate above DSR 0.74; the base-rate evidence (retail day traders, active funds, factor
  decay after publication) points the same way.
- **What would refute or change it:** (1) any reviewed or today's run reporting a base-case
  net result ahead of buy and hold at a standard size that I missed or misread; (2) recent
  (2023 to 2026) peer-reviewed or regulator evidence that a strategy accessible to an EU retail
  client beats a broad equity index net of costs out of sample; (3) a recomputation with
  `benchmark.py` showing a break-even below the base gross return of a candidate; (4) evidence
  that the managed-futures complement has no diversification value after fees (it would be
  dropped from the list of complements). If (1) to (3) happen, the synthesis names that design as
  direction C with its confidence instead of the momentum book.
- **Search plan:** mostly reading: INDEX.md, DECISIONS.md, BENCHMARK.md, the runs of
  2026-12-15 to 2026-12-18 that carry D1, and today's five runs (unreviewed). Re-open the
  primary and peer-reviewed sources behind the three claims that matter most (base rate that
  active management and retail trading lose to the index; post-publication decay of anomalies;
  Czech tax rule that makes yearly-taxed active accounts trail a 3-year-held ETF), plus the
  IBKR price list and the honest-DSR source. Searches for the opposite answer: "retail
  algorithmic trading outperforms index net of costs", "momentum strategy outperformance after
  2020 net of transaction costs Europe", "managed futures fund performance after fees 2022 2025
  diversification" (to check the complement), and "active funds outperform index 2025 SPIVA
  Europe" for the latest scorecard. Recompute the grid, break-evens and `--project` numbers for
  the directions with `tools/benchmark.py`.

## TL;DR

After ten days and about 60 runs, no design found beats VWCE buy and hold **in return** in the
base case after costs and Czech tax at 250 000, 500 000 or 1 000 000 CZK, at any horizon and at
leverage the user allows; this is the recorded lean of D1 (medium), and today's five runs
(unreviewed) left it standing or firmer (#13). The closest miss, a monthly European mid-cap
momentum book at 1 000 000 CZK, needs 9.77 % gross against a base 8.5 % and ends 10 years about
187 000 CZK behind (#9, #10); the reasons are the base rates (#1, #2), post-publication decay
(#3), yearly tax against a 3-year-exempt ETF (#6), and a selection-adjusted DSR far below 0.95
(#4, #14). The only complement worth reporting is trend following held as a fund, a crisis
diversifier with a lower expected return (#5). Three directions go to the user: **A, end the
active research and keep his own buy and hold (recommended)**; B, a small learning bot that
forward-tests the closest miss on paper, expected to cost money rather than earn it (#11, #12);
C, continue research at a reduced pace on fresh data.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Retail investors lose money through trading at short horizons; retail order imbalance predicts returns, but average retail trades lose money | [1] | Abstract; Section I | peer-reviewed | medium (with #2) |
| 2 | Across EU jurisdictions 74-89 % of retail CFD accounts typically lose money (EUR 1 600 to 29 000 average loss per client) | [2] | Paragraph on NCA analyses | primary-old | medium |
| 3 | For 97 published cross-sectional predictors, portfolio returns are 26 % lower out of sample and 58 % lower after publication | [3] | Abstract | copy (peer-reviewed) | medium |
| 4 | Not controlling for the number of trials leads to over-optimistic expectations; the DSR corrects for selection bias under multiple testing and non-normal returns | [4] | p. 1 | peer-reviewed | medium |
| 5 | Time-series momentum had positive returns in 8 of the 10 largest 60/40 drawdowns since 1880, but may fail in very rapid crashes (1987) and has had drawdowns of up to 25 % | [5] | Crisis periods; Exhibit 6; drawdown section | peer-reviewed | medium |
| 6 | Income from selling a security is tax-exempt when more than 3 years pass between acquisition and sale (the benchmark ETF qualifies, a yearly-turning active book does not) | [6] | § 4(1)(u) | primary | high |
| 7 | Counter-evidence: momentum premia, especially in medium-sized stocks, stayed economically and statistically significant after transaction costs in most of 23 markets (sample to about 2014, before tax) | [7] | Abstract | working-paper (abstract) | low |
| 8 | Counter-counter-evidence: of momentum implementations in 24 markets only about 6 % gave significant positive risk-adjusted net returns, none in France, Germany, Spain or the US | [8] | Abstract | working-paper (abstract) | low |
| 9 | Closest miss (25-name EU mid-cap momentum, 3 round trips, 0.10 % half-spread, 0.186 % fee per side, taxed yearly, no exemption) needs 9.77 % gross (325.6 bps per round trip) to tie a 7 % benchmark over 3 years at 1 000 000 CZK; 1.57 % / 6.24 % / 13.29 % at 0 / 4 / 10 % benchmarks | [9] | data/calc.txt section 1 | own (on primary inputs) | low |
| 10 | At the base 8.5 % gross it ends 10 years 187 063 CZK behind at 1 000 000 CZK (124 196 at 500 000, 91 699 at 250 000); only the optimistic 10.5 % is ahead, and only from 500 000 CZK | [10] | data/calc.txt section 2 | own | low |
| 11 | A capped experiment (20 % of 1 000 000 CZK in that book, 80 % VWCE) trails by 109 519 / 73 360 / 18 554 CZK after 10 years (pessimistic / base / optimistic), about 0.4 points a year in the base case | [11] | data/blend.txt | own | low |
| 12 | A learning bot running the monthly 10-month trend overlay on 50 000 CZK trails by 26 578 / 14 170 / 3 603 CZK after 10 years | [12] | data/calc.txt section 3 | own | low |
| 13 | Synthesis of the reviewed record: every candidate tested (intraday index momentum, overnight dip, held index futures, self-run trend book, 2x to 3x leverage, equity plus trend overlay, regional rotation, factor tilts, crypto trend) trails buy and hold in its base case at every standard size | DECISIONS.md D1, BENCHMARK.md Return over time | D1 row; table rows 2026-12-10 to 2026-12-18 | own (synthesis of reviewed runs) | low here; D1 itself is recorded at medium by the review |
| 14 | Under one honest convention the best register candidates have DSR 0.66 / 0.49 / 0.27 / 0.19, maximum 0.74 under any combination tried (unreviewed, run 20261219T1200_Honest-DSR-Trial-Variance) | run 1200 | TL;DR, #10 | own | low |

Every row with an external source has its excerpt in `data/sources.md`; rows 13 and 14 rest on
repository files.

## Analysis

### 1. The answer to the user's question of 2026-12-15

The user asked the research to find a bot that earns long term, test it on history and recommend
an account size with return estimates. The honest answer is that **no design found earns more
than his own buy and hold** after costs and Czech tax, and that a larger account does not change
this: at 250 000 to 1 000 000 CZK costs are no longer the obstacle (2 to 3 bps per round trip for
Eurex micro futures, about 0.1 % a side for liquid European stocks), but the missing edge and the
tax are. The pieces, all from reviewed runs except where marked:

- **Intraday and short horizon** (the user's first guess): the best documented rule
  (last-half-hour index momentum) earned about its own cost in sample and nothing out of sample;
  the overnight dip rule faded to about zero after 2020; skill among day traders is real but rare
  and not a copyable rule. Base rates point the same way (#1, #2).
- **Futures and leverage**: a held index future trails the ETF because IBKR pays almost nothing
  on margin cash at these sizes; leverage of 2x to 3x at equal risk ties or trails a 100 % equity
  index; equity plus a 5-market trend overlay reached +1.81 points against a +1.90 break-even,
  and with the 20 % stop it sat in cash from 2016.
- **Stock selection and factors**: anomaly returns fall by about half after publication (#3);
  the European small/mid value tilt trails; the closest miss is mid-cap momentum (#9, #10;
  today's 06:00 devil's-advocate run, unreviewed: excess +2.96 points a year 2010 to 2026 on paper,
  +0.87 since 2017, +0.26 since 2020).
- **Crypto**: no edge after MiCA-venue fees and tax; a BTC trend rule is a risk allocation.
- **Tax**: the ETF held over 3 years is tax-free (#6); any active account that sells within
  3 years pays 15 % every year, about 1.05 to 1.2 points a year of gross return at a 7 %
  scenario, before trading costs. This alone needs a pre-tax edge of about 1 point to break even
  (06:00 run: 8.05 % gross with zero trading costs).
- **Statistics**: under an honest trial count no candidate is distinguishable from the luckiest
  of 7 families (#4, #14). The 2010 to 2026 hold-out is used up; a new idea needs fresh data.

### 2. Strategy evidence checklist (PROTOCOL 4.4) for the closest miss

1. Sample: French Europe size quintiles 2 and 3, winners, 1990 to 2026 (06:00 run, unreviewed).
2. Out of sample: 2010 to 2026 hold-out, +2.96 points a year gross, t = 1.29; weaker since 2017.
3. Costs: measured spreads (about 9 bps full spread for EUR 10 000 in STOXX 600 small caps), IBKR
   commission, buy-side transaction taxes; in #9.
4. Post-publication: momentum published 1993; decay per #3; recent European excess shrinking.
5. Independent replication: yes for momentum in general (#7), but #8 finds few significant net
   implementations; mixed.
6. Multiple testing: DSR 0.66 lenient, 0.27 at the raw count (#14), far below 0.95.
7. EU retail access: single stocks at IBKR Ireland, no PRIIPs issue, no leverage or shorting.
8. Feasible sizes: 500 000 to 1 000 000 CZK (25 names at about EUR 800 to 1 600 each); at
   250 000 CZK the commission minimum raises cost.
9. Net against the benchmark: behind in the base case at every size (#10).
10. Return over time (`--project`, 7 % benchmark, gross 7.0 / 8.5 / 10.5 %): after 10 years
    250 000 CZK becomes 346 497 / 391 696 / 460 203 CZK against 483 396; 500 000 CZK becomes
    746 032 / 842 595 / 988 814 against 966 791; 1 000 000 CZK becomes 1 547 040 / 1 746 519 /
    2 048 440 against 1 933 582 (data/calc.txt). The range is the BENCHMARK row of 2026-12-18
    (pessimistic = no excess, base = half the hold-out excess after haircut, optimistic = the
    hold-out kept); no further haircut for live implementation, so it is optimistic.

Grid (#9): at 1 000 000 CZK, 3 round trips, the break-even gross return is 1.56 % / 5.58 % /
8.57 % / 11.57 % over 1 year and 1.57 % / 6.24 % / 9.77 % / 13.29 % over 3 years at benchmark
returns of 0 / 4 / 7 / 10 %; in basis points per round trip 52 to 443; with 20 % volatility (tax
without loss carry-forward) 2.60 % to 13.65 % over 3 years. Parameters: `--active-small-sales-exemption 0`
(U-14), `--trade-fx-pct 0` (EUR account), half-spread 0.10 % and fee 0.186 % per side incl.
transaction taxes from run 20261219T0600 (unreviewed, its `data/cost_table.md`), all other
values the BENCHMARK.md defaults.

### 3. Low-correlation complements (PROTOCOL 4.6)

Only one family qualifies: **trend following / managed futures held as a UCITS fund or ETF**,
not run by the bot. Its long history shows gains in 8 of the 10 deepest 60/40 drawdowns (#5),
but the reviewed expected return is 2.0 / 4.5 / 7.0 % gross (BENCHMARK row 2026-12-15), below
the benchmark, it did not help in the fast 2020 crash, and own futures books cannot be built
granularly below about 1 000 000 CZK. It is a portfolio decision for the user, not a bot.
The user also holds crypto (U-17); that is an allocation, not a complement found by research.

### 4. Stop form for each design (Q-168, from today's 03:00 and 15:00 runs, unreviewed)

- **ETF core (direction A):** no automatic stop. The absolute 20 % stop with one restart would
  fire in almost every decade on US and developed samples and keep a median 50 % to 83 % of buy
  and hold's 10-year result (on MSCI ACWI net in CZK it barely fired since 2001, run 1500, so the
  cost depends on the sample);
  a stop relative to buy and hold can never fire on the benchmark itself. An alert at −20 % is
  enough, matching the user's own answer that he would buy more in a fall (U-11).
- **Active capital (directions B and C):** the user's absolute 20 % stop with one restart (U-23)
  on the active capital only, plus a relative "edge lost" kill calibrated at about 4 tracking
  errors of relative drawdown, which falls back to the benchmark rather than to cash. Graduated
  drawdown control is not a better compromise; the pure ratchet (m = 5, daily) is the cleanest
  form only if the user insists on a hard automatic limit.

### 5. The three directions for the user (U-13 a)

| | A: end active research (recommended) | B: learning bot, forward paper test | C: continue research, reduced |
|---|---|---|---|
| What | Keep his own monthly VWCE buy and hold; no bot for return; knowledge base stays; re-open only on a named trigger | Finish the thin-slice bot core (run 0900: 2.5 to 4.5 person-days), Trading 212 demo or IBKR paper adapter, run the mid-cap momentum book and the trend overlay **on paper** for 12 to 24 months as fresh out-of-sample evidence; optional live mechanics test of at most 5 000 CZK (U-18) | 1 to 3 research slots a day on fresh data (other countries, pre-1990 data, new peer-reviewed work) for the two closest misses |
| Money at risk | 0 | 0 on paper; at most 5 000 CZK live (may be lost, U-7) | 0 |
| Expected result vs buy and hold | equal by definition | paper: none; if later scaled, base about −0.4 points a year on a 1 000 000 CZK account with a 20 % sleeve (#11), −1.1 points a year as a whole account (#10) | most likely confirms D1; value of information low (hold-out used up) |
| What would change the answer | a candidate with DSR > 0.95 on fresh data | a forward paper excess that, added to the history, lifts the DSR above 0.95 (unlikely within 2 years) | same |
| Effort | none | about 1 to 2 weeks of building, then 15 minutes a month | tokens and the user's reading time |

Direction C as a **live capped experiment** (20 % of the account in the momentum book now) is not
offered: it would break the gate the user accepted (U-18: no live money until a strategy passes
the historical gate), and even the optimistic case trails at a 200 000 CZK sleeve (#11).

**Recommendation:** A. If the user values building the bot as a project in itself, B is honest
and cheap, as long as both sides accept that its purpose is learning and fresh evidence, not
income. Recommended account size if a live bot is ever built: 500 000 CZK for futures designs
(earlier review), 1 000 000 CZK for a single-stock book; neither beats buy and hold in the base
case.

### 6. End-of-research criteria

1. D1 to D7 tentative with at least medium confidence on their main claim: met (D6 exact ladder
   low). 2. Every leading option survived a devil's-advocate run: met. 3. No leading option
   changed on 2026-12-18 and 2026-12-19: met if the review confirms today's runs. 4. No open P1:
   met once this run answers Q-143. 5. Return-over-time rows for D1's leading option and every
   candidate: met. The review can recommend ending the research phase at the Sunday checkpoint.

### 7. Counter-arguments and limitations

- **Momentum after costs survives in mid caps** (#7) is the strongest counter-evidence. It is
  before tax, ends around 2014 and is a working paper; today's 06:00 run built exactly that size
  band and found the excess decaying after 2017. #8 finds the opposite for most markets.
- **Recent retail order flow predicts returns** (Boehmer et al., noted in the search log): it is
  a cross-sectional signal of about a week, with no timing ability, and #1 shows the average
  retail trade still loses.
- **The benchmark could underperform for a decade** (MSCI World lost money 1999 to 2009). This
  is a risk of the benchmark, not an edge of the bot: the designs that would have helped in
  that decade (trend overlays) are the ones that cost return afterwards (reviewed runs of
  2026-12-12 to 2026-12-18).
- **Synthesis risk:** most numbers here are own calculations (low) built on medium evidence; the
  conclusion is the absence of a winner, which is robust to many single errors but would flip if
  a credible new edge appeared.
- **Deviations from the pre-registration:** the prior is confirmed. Direction C changed from a
  live capped experiment to "continue research, reduced", because the blend calculation (#11)
  and the user's own gate (U-18) rule out live money; the capped experiment is kept as a
  calculation. The SPIVA Europe scorecard could not be opened (403); the base rate rests on #1
  and #2 instead. The IBKR futures price list was not used (reviewed rows suffice).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #3 26 % / 58 % decay | McLean & Pontiff PDF re-fetched, page 1 text | verbatim match | none |
| #1 retail trades lose money | Barber, Lin & Odean PDF re-fetched | verbatim match | none |
| #6 3-year time test | zakonyprolidi.cz 586/1992 re-fetched, § 4(1)(u) | verbatim match, current consolidated version | none |
| #5 8 of 10 drawdowns | AQR PDF text re-read | verbatim match | none |
| Confidence caps | all rows | #3 copy capped medium; #7, #8 abstract working papers low; #13 and #14 own low; #1 medium (peer-reviewed alone would be medium; #2 is primary-old, so no high) | #1 kept at medium |

Extra counter-evidence search (search log #18): "individual investor systematic strategy beat
MSCI World after taxes costs" found only a provider article (a multi-factor index slightly ahead
of MSCI World 1999 to 2025, pre-tax) and blogs; no credible evidence that a retail systematic
strategy beats a world index after tax. Conclusion unchanged.

## Implications for EvilTrade

- **D1:** answer Q-143: "no active bot beats buy and hold for this user" at 250 000 to
  1 000 000 CZK, every horizon, leverage at most 1x (2x to 3x tested, also no). Proposed move
  from `tentative` to `decided` once the user chooses a direction; confidence stays medium.
- **D3:** passive; no horizon wins. **D5:** simple rules only if B is chosen; no type has a
  reachable edge. **D6:** stop on active capital only; ETF core with an alert, not a stop
  (question from run 0300); the DSR gate with `dsr_honest.py` stays.
- **BENCHMARK.md:** the review may add a row "capped experiment, 80 % VWCE + 20 % mid-cap
  momentum at 1 000 000 CZK" from #11 (low).

Questions for the user (for the Sunday checkpoint, 2026-12-20):
- **U-new (direction, follow-up to U-13 a and direction change 2):** No design found beats your
  own buy and hold after costs and Czech tax at 250 000 to 1 000 000 CZK; the closest miss
  (European mid-cap momentum) would end 10 years about 187 000 CZK behind on 1 000 000 CZK in the
  base case. Which way: (A) end the active research and keep your own buy and hold, no trading
  bot (recommended); (B) build a small learning bot that tests the two closest candidates on paper
  for 1 to 2 years, with at most 5 000 CZK live for mechanics, knowing it will very likely not
  beat buy and hold; or (C) continue the research at a reduced pace on fresh data?
- The stop question from run 20261219T0300 (20 % stop on the active part only, alert on the ETF
  core) applies only if B or C is chosen.

## Open questions

Appended to the Inbox of `open-questions.md`:

- Direction B only: pre-registered forward paper-test protocol for the mid-cap momentum book and
  the trend overlay (universe, rebalance day, licence-clean daily price source for EU mid caps,
  how the forward months enter the DSR). D6, D1. P2.
- If the research phase ends (A): which yearly review and named triggers (e.g. a new
  peer-reviewed net-of-tax result, a tax-law change to § 4(1)(u), a candidate with DSR > 0.95 on
  fresh data) should re-open D1, and who checks them? D1. P3.

## Sources

1. Barber, B. M., Lin, S., Odean, T., "Resolving a Paradox: Retail Trades Positively Predict
   Returns but Are Not Profitable", Journal of Financial and Quantitative Analysis (authors'
   manuscript), https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/resolving_a_paradox_retail_trades_positively_predict_returns_but_are_not_profitable.pdf,
   accessed 2026-12-19, full text.
2. ESMA, "ESMA agrees to prohibit binary options and restrict CFDs to protect retail investors",
   27 March 2018, https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors,
   accessed 2026-12-19, official page.
3. McLean, R. D., Pontiff, J., "Does Academic Research Destroy Stock Return Predictability?",
   Journal of Finance 71(1), 2016, third-party copy https://www.gwern.net/doc/economics/2016-mclean.pdf
   (original https://doi.org/10.1111/jofi.12365, paywalled), accessed 2026-12-19, third-party copy.
4. Bailey, D. H., López de Prado, M., "The Deflated Sharpe Ratio", Journal of Portfolio
   Management 2014, authors' version https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf,
   accessed 2026-12-19, full text.
5. Hurst, B., Ooi, Y. H., Pedersen, L. H., "A Century of Evidence on Trend-Following Investing",
   Journal of Portfolio Management, Fall 2017, AQR reprint
   https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf,
   accessed 2026-12-19, full text.
6. Zákon č. 586/1992 Sb., o daních z příjmů, § 4(1)(u), current consolidated version,
   https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-19, official page.
7. Schmidt, P. S., von Arx, U., Schrimpf, A., Wagner, A. F., Ziegler, A., "Size and Momentum
   Profitability in International Stock Markets", Swiss Finance Institute RP 15-29 / CEPR DP10804,
   2015, https://ideas.repec.org/p/chf/rpseri/rp1529.html, accessed 2026-12-19, abstract only.
8. Gao, X., "Time-series and cross-sectional momentum investment strategies: International
   evidence", PhD thesis, University of Waikato, 2012,
   https://researchcommons.waikato.ac.nz/entities/publication/1b712882-d9e9-43a6-94a9-670a28de8fda,
   accessed 2026-12-19, abstract only.
9. to 12. Own calculations: `data/calc.sh`, `data/calc.txt`, `data/blend.py`, `data/blend.txt`
   (`tools/benchmark.py` at commit dc44f30).
13. Repository: DECISIONS.md (D1 to D7, U-7, U-11, U-13, U-14, U-17, U-18, U-23), BENCHMARK.md
   (Return over time), INDEX.md, as of the 2026-12-18 review; today's runs 20261219T0300,
   T0600, T0900, T1200, T1500 (unreviewed).

Leads not accessed: SPIVA Europe Year-End 2025 (https://www.spglobal.com/spdji/en/spiva/article/spiva-europe-year-end-2025/,
HTTP 403 from this environment); CEPR DP10804 page (blocked; RePEc abstract used); full text of
Schmidt et al. on SSRN 2642185.
