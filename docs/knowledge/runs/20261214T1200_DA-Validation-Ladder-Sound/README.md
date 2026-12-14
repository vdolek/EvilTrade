# Devil's advocate on D6: is the validation ladder sound?

- Run: 20261214T1200_DA-Validation-Ladder-Sound
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-055, Q-016   Decisions: D6 (also D1, U-10)
- Research question: Is the D6 validation ladder sound, or does it miss failure modes (look-ahead and survivorship in index backtests, an unreported trial count, demo fills unlike live, a micro test too short to catch operator failure) that would let a bad bot reach 50 000 CZK?
- Devil's advocate: yes (target: D6 "the validation ladder is sound"; positive lean)
- Length: about 3 300 words from TL;DR to Open questions; not split because the four gaps are parts of one ladder and the amendments depend on each other.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The **core** of D6 survives: a micro live test cannot prove an
  edge, so edge must be judged on history and scale-up must not depend on live profit. But the
  ladder as written has four concrete gaps, and I expect at least two of them to be material:
  (1) **No trial register exists.** The runs have implicitly tried on the order of 50 to 150
  variants (SMA10, TSMOM12, partial overlays at several weights, 16 rotation variants, 200-day
  bands, delays, static-mix weights, samples and currencies). With that count, the deflated
  Sharpe ratio of the overlay-versus-static-mix advantage (run 20261214T0900) is probably not
  significant, so the "evidence gate" would not be passed on return grounds; the overlay can
  pass only as an explicit risk choice. (2) **Backtest biases specific to this project**:
  survivorship of the countries in the long country samples (markets that existed and kept data
  from 1976), index-versus-investable gaps (net index, no TER/spread before ETFs existed,
  tradable close versus month-end close), and data revisions of MSCI history; I expect these to
  shift return estimates by tenths of a point, not to reverse the drawdown conclusion. I expect
  the existing backtest code to be free of a classic one-month look-ahead (to be spot-checked).
  (3) **The demo stage is of little value** for the "bot informs, user enters" design: the bot
  holds no order-capable key, demo fills are simulated, so the demo can test only the parts that
  a dry run on real data tests equally well; it should be optional, not a gate. (4) **A micro
  live test of a monthly rule with about one switch a year cannot observe operator failure in a
  few months**: the chance of seeing zero signals in 12 months is high, so the test needs
  scheduled drills (synthetic signals) to measure response time and missed-action rate.
  Expected verdict: "target survives with amendments" (not "refuted").
- Why this prior: Run 20261211T0900 built the ladder from strong statistics (minimum track record
  length, DSR, haircut Sharpe) and that part is robust arithmetic. But it was written before the
  manual "inform, user enters" design (12/0300, 13/1800) and before most backtests were run, so
  it could not count trials or know that a switch happens about once a year. Literature on
  backtest overfitting (Bailey, López de Prado, Harvey-Liu) and on survivorship in long-run
  equity data (Jorion and Goetzmann; Dimson, Marsh and Staunton) is well known.
- What would refute or change it: (a) evidence that demo or paper fills at Trading 212 match
  live fills closely enough to measure costs (would make the demo stage useful); (b) a trial
  count low enough, or an effect large enough, that the overlay advantage passes a DSR test
  (would let it pass the evidence gate on return, strengthening U-10 option c); (c) a found
  look-ahead or survivorship error large enough to reverse a D1 conclusion (would make the
  ladder unsound in practice, not just incomplete); (d) evidence that a few months of live
  operation reliably reveal operator failure (would remove the need for drills); (e) a failure
  path in which an unsound bot reaches 50 000 CZK despite all gates (would refute the target).
- Search plan:
  - Sources: Bailey and López de Prado (deflated Sharpe ratio, PBO, "Pseudo-mathematics and
    financial charlatanism"), Harvey and Liu / Harvey, Liu and Zhu (multiple testing), Jorion
    and Goetzmann (global stock markets in the twentieth century, survivorship), Dimson, Marsh
    and Staunton (survivorship and easy data bias), MSCI index methodology and history notes
    (launch dates, back-filled data), Trading 212 demo / practice account help pages and API
    documentation, ESMA or FCA guidance on algorithm testing and conformance (RTS 6), literature
    on human monitoring of rare automated alerts (vigilance decrement, alarm response, fire
    drills, automation complacency).
  - Key terms: "deflated Sharpe ratio number of trials", "backtest overfitting trial count",
    "survivorship bias global equity markets Jorion Goetzmann", "easy data bias Dimson Marsh
    Staunton", "MSCI ACWI history backfilled launch date", "Trading 212 demo account real market
    prices fills", "paper trading fills differ from live", "vigilance rare signals detection
    rate", "fire drill reliability rare event response".
  - Searches for the opposite answer: "paper trading accurately reproduces live execution",
    "survivorship bias negligible in index data", "deflated Sharpe ratio overly conservative
    criticism", "short pilot detects operational failure".
  - Own calculations in `data/`: (i) a trial register reconstructed from the runs' code and
    READMEs; (ii) DSR of the 50/50 overlay's monthly excess over the drawdown-matched static mix
    (US data, from run 20261214T0900 inputs) for several trial counts; (iii) the probability that
    a 12-month micro test sees zero, one or more overlay switches, from the switch frequency in
    earlier runs; (iv) a spot check of signal timing in the backtest code for look-ahead.

## TL;DR
The core of D6 survives: a micro live test cannot prove an edge, so edge has to be judged on
history with an honest trial count, and scale-up must never depend on the test's profit (#1, #2).
But the ladder as written is not sound in four places, and one of them already affects a live
question. (1) No trial register exists; the runs have tried about 26 distinct candidate rules
(#3), and at matched **volatility** the 50/50 overlay's advantage over a static mix does not pass
even a single-trial test (US 1927 to 2026: PSR 0.94, t = 1.69; 0 of 22 samples with t > 2), so the
"cheaper than a static mix" part of U-10 option (c) rests on drawdown matching alone (#4, #5).
(2) The demo stage cannot measure what it is meant to (fills, costs) and is unnecessary for the
"bot informs, user enters" design (#8, #9). (3) A 12-month micro test sees no overlay switch in
about 25 % to 33 % of years, so it cannot observe operator failure; scheduled drills can (#11, #12).
(4) D6 has no re-validation after changes and no yearly review, which RTS 6 treats as basic (#10).
No look-ahead was found in the backtest code (#13). Verdict: target survives with six amendments.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The number of trials is "the most important piece of information missing from virtually all backtests"; a backtest that does not control for the extent of the search "is worthless"; multiple testing "should be carefully planned in advance". | [1] | PDF p. 3; p. 10 ("When should we stop testing?") | peer-reviewed (author's version) | medium (with #2) |
| 2 | With "only 5 years of data", "no more than 45 independent model configurations should be tried"; a backtest that does not report the number of trials N "makes it impossible to assess the risk of overfitting"; MinBTL is "a necessary, non-sufficient condition". | [2] | Section 3, PDF pp. 11–12, Figure 2 | peer-reviewed (author's version, Notices of the AMS) | medium (with #1) |
| 3 | EvilTrade has no trial register. Reconstructed from the code of six runs: about 26 distinct candidate rules were backtested (SMA10, TSMOM12, volatility targeting, three partial overlays, three daily 200-day bands, one band-rebalanced mix, 16 regional rotation variants), each on several samples, currencies and sub-periods; delay and panic scenarios not counted. | own | `data/trial_register.md` | own | low |
| 4 | Excess of the 50/50 SMA10 overlay over the **volatility-matched** static mix, monthly, before tax: US 1927–2026 +0.94 pp a year, annualised SR 0.170, t = +1.69, PSR(0) = 0.941; US 2007+ PSR(0) = 0.840; deflated at N = 10 trials: 0.54 (US) and 0.29 (US 2007+); 22 samples: 0 with t > 2, 4 with t < 0, median t +0.75. | own, data [9] | `data/dsr_overlay.txt` | own | low |
| 5 | Against the **drawdown-matched** mix the same excess looks strong (US t = +4.17, DSR at N = 10 0.99; 12 of 22 samples t > 2), but that match uses the single worst drawdown of the same sample, chosen with hindsight (static share 45 % to 81 %), so it rewards the overlay's luck in the one episode that sets the match. | own, data [9] | `data/dsr_overlay.txt`; matching code of run 20261214T0900 | own | low |
| 6 | Survivorship is real in long equity data: for 1921 to 1996 "U.S. equities had the highest real return of all countries, at 4.3 percent, versus a median of 0.8 percent for other countries" (39 markets). | [3] | Abstract | abstract (of peer-reviewed) | medium |
| 7 | MSCI: "The MSCI ACWI Index was launched on Jan 01, 2001. Data prior to the launch date is back-tested" (GBP factsheet, data to Nov 30, 2026); the runs' CZK and EUR samples start in 2000-02, so about 11 months may be back-filled (EUR variant's launch date not checked). | [5] | Factsheet p. 1, footnote | primary | high (fact of record) |
| 8 | Trading 212 describes practice mode only as access to instruments "with a virtual fund limit of $50,000"; it makes no statement that practice fills, spreads or timing match real execution. | [6] | Help-centre article 360007380937 | primary | high (fact of record) |
| 9 | The Trading 212 API has a separate "Paper Trading (Demo)" environment to "test your applications extensively ... without risking real funds"; the API works only for Invest and Stocks ISA. | [7] | "API Environments" | primary | high (fact of record) |
| 10 | EU rules for investment firms' algorithms (by analogy only) require, besides pre-deployment testing, an annual "self-assessment and validation", yearly stress tests, and that "any proposed material change ... is preceded by a review of that change". | [8] | RTS 6 Art. 9(1), 10, 11(1) | copy (of law text) | medium |
| 11 | The SMA10 signal switched 1.47 times a year (US 1927–2026) and 1.66 (US and developed, 2010+); a 12-month window contained **no switch** in 25.1 % to 32.8 % of cases, a 24-month window in 7.3 % to 15.6 %. | own, data [9] | `data/switch_windows.txt` | own | low |
| 12 | With about 1.5 real switches a year, one year without a miss bounds the user's miss rate only below 86 % (95 %); 12 monthly drills bound it below 22 %. Seeing a true 20 % miss rate with 80 % probability needs 8 events: about 4.8 years of real switches or 8 monthly drills. | own | `data/operator_power.txt` | own | low |
| 13 | Code audit: the signal functions of runs 20261212T1500, 20261213T0300 and 20261214T0900 use only month-end levels up to the previous month to set the next month's position (no one-month look-ahead). Trades still execute at the signal close, which run 20261213T1800 showed costs about ±0.2 points a year at a 1-day delay. | own | `global_trend_backtest.py` l. 75–82; `mix_vs_overlay.py` l. 70–78; `long_sample_overlay.py` l. 92–98, 127 | own | low |

Every row has its excerpt in `data/sources.md` (rows 3, 4, 5, 11, 12, 13: the calculation files).

## Analysis

### What the target claims and how it was attacked
D6 (run 20261211T0900, extended by 12/0300, 12/1200, 13/1800) says: judge edge only on
pre-registered history with an honest trial count (deflated Sharpe ratio); the micro live test
checks mechanics, costs, tax records and operator behaviour with kill rules fixed in advance;
scale-up never depends on the live return (user agreed, U-7); paper stage on the Trading 212 demo;
kill rule "two misses beyond the execution window in a row". The attack looked for any path by
which an unsound bot (or an unsound reason to run one) passes all gates to 50 000 CZK.

### 1. The honest trial count was promised but never kept
The ladder's evidence gate hinges on the deflated Sharpe ratio, and both methodological sources
say the trial count is the input that matters most (#1, #2). The project has no register. From the
code, about 26 candidate rules were tried (#3). They are correlated, so the effective number is
lower (perhaps 5 to 15: the SMA, momentum, partial and band variants are one family, rotation
another), but the same rules were also re-run on new samples, currencies and sub-periods, which
adds forking paths that a raw count misses.

The test that matters for a live decision is U-10 option (c), which INDEX and DECISIONS describe as
halving the worst case "at a lower average cost" than a static mix. That is a claim of better
return at equal risk, exactly what the DSR is for. The result depends on how risk is matched:
- **Matched on volatility** the excess is small and noisy: +0.94 points a year in the US over
  99 years with t = 1.69, so PSR(0) = 0.94 is below 0.95 **even with one trial** (#4). After the
  rule's publication (2007+) PSR falls to 0.84. Across 22 samples none reaches t = 2. At any
  plausible trial count (N = 5 to 20) the deflated value is 0.42 to 0.68 in the US.
- **Matched on worst drawdown** the excess is large and survives deflation (#5). But the
  drawdown match is set by one extreme observation per sample, chosen after the fact. The
  overlay's worst drawdown is low precisely in the samples where one slow bear market let it step
  aside; matching the static mix to that number gives the static mix a very low equity share
  (45 % to 65 % in several countries), whose lower return then becomes "the overlay's edge". This
  is a mild but real form of look-ahead in the comparison, not in the code.
So the honest reading is: the half overlay buys a different **shape** of risk (protection in slow,
deep bear markets) at a cost that is roughly the same as a static mix of equal volatility; "cheaper
insurance" is not established. This matches run 20261214T0900's own finding that the edge halves at
volatility matching (unreviewed, run 20261214T0900_Partial-Overlay-Robustness-Long-Samples), and
adds the significance test it did not run.

This does not make D1 wrong: D1 already presents the choice as a risk choice, and the gate in D6
lets a rule pass "if chosen explicitly for risk reduction and the user accepts the expected return
gap". But the gate needs a defined risk metric for such comparisons, or the conclusion can be
steered by picking the metric after seeing the data.

### 2. Backtest biases: real, but they do not reverse a conclusion
- **Look-ahead in code**: none found in the three scripts that carry D1 (#13). The month-end
  execution at the signal close is optimistic by about a day, already priced by 13/1800.
- **Survivorship**: large for "US equities 1927 onward" as a forecast of equity returns (#6),
  which inflates buy and hold and every equity-heavy option alike. For the comparison between the
  overlay and a static mix it matters less, and the French country set (developed markets from
  1975) contains no market that closed. It argues for not using US-only results to set the
  expected return of the benchmark, which BENCHMARK.md already avoids by using a global index.
- **Index versus investable**: MSCI ACWI before its 2001 launch is back-tested (#7); the CZK and
  EUR samples start 2000-02, so about 11 months (which include the start of the 2000 to 2002 bear
  market that drives the overlay result) may be back-filled. The effect on the drawdown
  conclusion is probably small, but the ladder should label back-filled periods.
- **Data snooping in the literature itself**: the 10-month and 12-month parameters were chosen by
  their authors from earlier data; post-publication tests (2007+) are the only clean sample, and
  there the vol-matched excess has PSR 0.84 (#4).

### 3. The demo stage tests the wrong thing
For the current design the bot holds no order-capable key (12/1200) and the user enters the order
in the app (12/0300). The demo API therefore tests nothing the live read-only key cannot test in
"shadow mode": signal, message, reconciliation of intended against actual positions. Trading 212
makes no claim that practice fills match real ones (#8), the API demo is for testing applications,
not execution quality (#9), and run 11/0900 found paper-to-live price gaps about six times larger
live (reviewed run, low). Whether the algorithmic-trading ban even covers the demo is still open
(Q-063). The demo stage should be optional, used only if a fully automated variant at a permitting
broker is ever tested; the gate becomes a **shadow run on real data** (signals and messages with
no money action) for at least three month-ends.

### 4. The micro test cannot see the user's failure mode
The real risk of the manual design is not acting (13/1800). But real action events are rare:
about 1.5 a year (#11). In a 12-month test there is a one-in-four to one-in-three chance of **no**
switch, so the kill rule "two misses in a row" may never be exercised, and even a clean year
bounds the miss rate only below 86 % (#12). A bad operator set-up can therefore reach 50 000 CZK
with no evidence either way. Scheduled **drills** fix this cheaply: once a month the bot sends a
clearly marked test message that asks the user to open the app and confirm the order ticket
without sending it (or to log the response time). Twelve drills bound the miss rate below 22 %;
eight drills detect a 20 % miss rate with 80 % probability (#12). Drills are not a perfect proxy
(no market stress, and the user knows it is a test), so the real switches are still logged and a
real miss still triggers a stop.

### 5. No change management or yearly re-validation
RTS 6 does not bind a retail client, but it reflects what goes wrong in practice: changes, not
first deployments, break systems, and validity decays (#10). D6 has no rule for what happens when
the code, data source, broker, instrument (e.g. a switch from VWCE to another ETF, 14/0600) or
parameters change after scale-up. Amendment: every material change goes back to the shadow stage
and is a new trial in the register; once a year the evidence gate is re-run with the measured
costs and the year's data, and the tax records are reconciled with the broker's annual statement.

### Can a bad bot reach 50 000 CZK?
Under the current wording, yes along two paths: an operator who would miss real switches (paths
not observed in the test year), and a rule chosen on a risk-matched advantage that was never
tested for multiple testing. Neither path is catastrophic: the money at stake is a share of the
difference between options (about ±1 point a year), plus in the worst case a missed exit of the
switched half in a crash. With the six amendments below both paths are closed. No path was found
in which a bot that sends wrong orders reaches 50 000 CZK, because the inform-only design sends
none and reconciliation catches a wrong manual entry within a day.

### Amendments proposed for D6 (own synthesis, low)
- **A1 Trial register**: one review-owned file listing every rule, parameter set, sample and
  result tried; runs add their trials to their README so the review can collect them (answers
  Q-055: yes; current count about 26 candidate rules).
- **A2 Defined comparison metric**: for a drawdown tool, compare with the static mix at equal
  volatility **and** at equal worst drawdown, report PSR and DSR for both with the register's N,
  and call an option "cheaper" only if both pass.
- **A3 Demo optional**: replace the demo gate by a shadow run of at least three month-ends on real
  data with the read-only key.
- **A4 Drills**: during the micro test, one drill a month; kill and fix if two of any six drills
  are missed or answered outside the execution window; scale-up needs at least 12 drills with at
  most one miss, plus one year-end tax reconciliation; a real switch is not required.
- **A5 Change management and yearly review**: as in section 5.
- **A6 Data labels**: mark back-filled index periods and the post-publication sample in every
  backtest output; the gate uses post-publication evidence when it exists.

### Strategy checklist and benchmark tool
This run assesses a validation process, not a strategy, so PROTOCOL 4.4 and `tools/benchmark.py`
`--grid`/`--project` do not apply; no new return claim against the benchmark is made. The DSR
figures compare the overlay with a static mix before tax, with the parameters of run
20261214T0900 (TER 0.14 %, cash minus 0.30 %, 0.17 % per equity trade side; not changed).

### Counter-arguments and limitations
- **Raw N overstates the penalty for correlated trials** (search log). True, which is why the DSR
  is shown for N = 1 to 200; at volatility matching the result fails at N = 1, so N_eff does not
  rescue it.
- **Volatility is the wrong risk measure for a user who cares about the worst case.** Fair: U-6
  asked about the worst loss. But a single worst drawdown is the least stable statistic there is;
  a tail measure averaged over several episodes (e.g. conditional drawdown) would be a fairer
  middle ground and was not computed (open question).
- **Drills may annoy the user and wear off.** Possible; the vigilance literature found in the
  search concerns minute-scale lab tasks and was not used. One drill a month is a guess.
- **The DSR uses the null variance of the Sharpe estimate (V = 1/T)**, not the observed
  dispersion of the project's trials, which was never logged; with correlated trials this is the
  usual approximation.
- Sources [3] and [8] are an abstract and a copy (capped at medium); the core of the verdict rests
  on own calculations on primary data and on [1], [2].

### Deviations from the pre-registration
The prior is confirmed in direction. Differences: (a) the trial count is lower than the 50 to 150
I expected (about 26 candidate rules; more if samples and sub-periods count as looks). (b) The
expectation that the overlay advantage fails the DSR holds only at volatility matching; at
drawdown matching it passes, which turned the finding into a question about the matching metric.
(c) No look-ahead in code, as expected. (d) Planned searches for MSCI history revisions and
vigilance research returned nothing usable; the planned Jorion and Goetzmann full text was not
reachable (abstract only). (e) The Harvey and Liu paper was re-opened but not needed.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #4 PSR 0.941, t = +1.69, 0 of 22 samples t > 2 | re-ran `dsr_overlay.py` on freshly extracted data | identical output | none |
| #2 "no more than 45 independent model configurations" with 5 years | [2] PDF re-extracted, p. 11 | confirmed word for word | none |
| #8 practice mode "virtual fund limit of $50,000", nothing on fills | [6] re-fetched | confirmed word for word | none |

Confidence check against PROTOCOL 4.3: #1 and #2 peer-reviewed author versions, method claims,
medium with each other; #6 abstract, medium; #7 to #9 primary facts of record read today, high;
#10 copy of law, medium; own rows low. Extra counter-evidence search: "paper trading demo account
fills same as live real money execution differences" (search log #19): only forums, vendor blogs
and other brokers' help pages (none trusted); no broker-published measurement that demo fills match
live fills. No change.

## Implications for EvilTrade

- **D6**: the core survives a devil's-advocate run (positive lean): edge from pre-registered
  history, live test for mechanics and costs, no scale-up on profit. The exact ladder should take
  amendments A1 to A6; the most important are the trial register with a defined comparison metric
  (A1, A2) and monthly drills in place of waiting for real switches (A4). Confidence: medium for
  the core, low for the amendments.
- **D1 / U-10**: the claim that option (c) halves the worst case "at a lower average cost" than a
  static mix holds only when the mix is matched on worst drawdown; at matched volatility the
  advantage is about +0.5 to +1 point a year and not statistically distinguishable from zero
  (#4, #5). Suggest the review word option (c) as "different protection, roughly similar cost".
- **D4**: no change; the demo is not needed for the inform-only design.
- Questions for the user: would you accept one clearly marked test message a month during the
  test year, to which you respond by opening the app (no order sent), so that the test can show
  whether the manual step works?

## Open questions
- 2026-12-14 | 20261214T1200_DA-Validation-Ladder-Sound | Backtesting and data | D6, D1, U-10 | P2 | Which risk metric should the evidence gate use to compare a drawdown tool with a static mix (volatility, single worst drawdown, conditional drawdown at risk, average of the 5 worst drawdowns), and does the 50/50 overlay's advantage pass a PSR/DSR test under a multi-episode tail measure?
- 2026-12-14 | 20261214T1200_DA-Validation-Ladder-Sound | Infrastructure | D6, D4 | P3 | Drill design for the manual design: message format, response window, how the user confirms without sending an order, and whether a Trading 212 price alert can double as the backup channel.
- 2026-12-14 | 20261214T1200_DA-Validation-Ladder-Sound | Backtesting and data | D6 | P3 | Launch date of the MSCI ACWI net EUR series and which months of the 2000-02 start of the CZK samples are back-tested; does excluding them change the partial-overlay result?

## Sources

1. Bailey, D. H., López de Prado, M., "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality", Journal of Portfolio Management 40(5), 2014; author's version. https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf, accessed 2026-12-14, full text.
2. Bailey, D. H., Borwein, J. M., López de Prado, M., Zhu, Q. J., "Pseudo-Mathematics and Financial Charlatanism: The Effects of Backtest Overfitting on Out-of-Sample Performance", Notices of the AMS 61(5), 2014; authors' version of 1 April 2014. https://www.davidhbailey.com/dhbpapers/backtest-pseudo.pdf, accessed 2026-12-14, full text.
3. Jorion, P., Goetzmann, W. N., "Global Stock Markets in the Twentieth Century", Journal of Finance 54(3), 1999, pp. 953–980, abstract on IDEAS/RePEc. https://ideas.repec.org/a/bla/jfinan/v54y1999i3p953-980.html, accessed 2026-12-14, abstract only (original: https://doi.org/10.1111/0022-1082.00133).
4. NBER Digest, "A Century of Global Stock Markets", July 1997 (summary of NBER WP 5901). https://www.nber.org/digest/jul97/century-global-stock-markets, accessed 2026-12-14, official page (secondary summary; used for context only, no Key findings row).
5. MSCI, "MSCI ACWI Index (GBP)" factsheet, data as of Nov 30, 2026. https://www.msci.com/documents/10199/255599/msci-acwi-index-gbp-net.pdf, accessed 2026-12-14, official page.
6. Trading 212 help centre, "What is the difference between practice and real money accounts?". https://helpcentre.trading212.com/hc/en-us/articles/360007380937-What-is-the-difference-between-practice-and-real-money-accounts, accessed 2026-12-14, official page.
7. Trading 212, "Trading 212 Public API" documentation. https://docs.trading212.com/api, accessed 2026-12-14, official page.
8. Commission Delegated Regulation (EU) 2017/589 (RTS 6), Chapter II, as adopted. https://www.legislation.gov.uk/eur/2017/589/chapter/II/adopted, accessed 2026-12-14, third-party copy (original: https://eur-lex.europa.eu/eli/reg_del/2017/589/oj, returned HTTP 202 with no content).
9. Kenneth R. French Data Library: F-F Research Data Factors, Developed 3 Factors, International Countries (monthly). https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, files fetched 2026-12-14 with `fetch_data.sh` of run 20261214T0900, full data (own calculations only; raw data not committed).

Leads not accessed:
- Jorion and Goetzmann full text and NBER WP 5901 PDF (HTTP 403).
- McLean and Pontiff, "Does Academic Research Destroy Stock Return Predictability?", JF 2016 (EconPapers shows no abstract; publisher page not fetched).
- Suhonen, Lennkh and Perez, "Quantifying Backtest Overfitting in Alternative Beta Strategies", JPM 2017 (only blog summaries found; Aalto news page returned HTTP 406).
- MSCI ACWI USD factsheet (bot challenge page).

## Review note (2026-12-14, review 20261214T2100)
- The user agreed on 2026-12-14 to one clearly marked drill message a month during the test year (the question in Implications); recorded as U-15 in DECISIONS.md.
- Amendment A3 ("demo optional") was written for the inform-only design. Since the user now wants an active, preferably autonomous bot, and Trading 212 support states that fully automated strategies are permitted on the demo account (correspondence of 2026-12-14), a demo stage becomes useful again for automated designs, with the caveat of rows #8 and #9 that demo fills say nothing about real costs.
