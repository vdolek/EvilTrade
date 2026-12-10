# Daily review 2026-12-10

- Run: 20261210T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5

## Runs reviewed

All seven folders with `Status: complete` (the first day of the pipeline):

| Run | Status given | Why |
|-----|--------------|-----|
| 20261210T0000_Daily-Plan | reviewed | plan complete, all six slots ran as planned |
| 20261210T0300_Retail-Trader-Base-Rates | reviewed | 5/5 checks confirmed; confidence caps applied to #2, #3, #5; #11 reworded |
| 20261210T0600_CZ-Tax-Trading-Gains | reviewed | 6 confirmed, 1 partly |
| 20261210T0900_Broker-Costs-API | reviewed | 5 confirmed, 1 source not accessible; D4 implication corrected (Trading 212 API currency) |
| 20261210T1200_EU-Retail-Products-Min-Size | reviewed | artefacts complete, 5/5 confirmed |
| 20261210T1500_Benchmark-ETF-Definition | reviewed | artefacts complete, 5/5 confirmed; parameters adopted |
| 20261210T1800_Horizon-Viability-Small-Account | reviewed | artefacts complete, 5/5 confirmed |

Artefact check (runs started from 12:00 Prague: 1200, 1500, 1800): the pre-registration in
each `Start:` commit is identical to the current README section (compared line by line), each
`data/search_log.md` contains marked opposite-answer searches, each has `data/sources.md` and a
Self-check. Runs 0300, 0600 and 0900 started before 12:00 and are exempt; their quote archives
were backfilled in the afternoon (commit 7b7f16f).

No run was set to `needs rework`.

## Verification log

Random rows: `random.seed('<folder name>')`, then `random.sample(range(1, n+1), n)` over the n
Key findings rows; the first two rows of that order that were not already checked as
decision-relevant. Sources re-opened live tonight (curl + pdftotext, a headless browser for
script-rendered pages, DirectCase for court decisions) and compared with the quote archive.

**Confirmed share: today 31 of 33 checked claims confirmed (94 %), 1 partly, 1 source not
accessible, 0 not confirmed. In total (first day): the same, 31/33.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #1 Taiwan day traders net negative in each of 15 years (D1) | [1] Barber et al. 2017 WP, intro | confirmed |
| 0300 | opus-5-5 | #5 Brazil: 97 % of persistent day traders lost, 1.1 % above minimum wage (D1) | [2] copy of SSRN 3423101 | confirmed |
| 0300 | opus-5-5 | #10 SEBI: 93 % of over 1 crore F&O traders lost, only 1 % above ₹1 lakh, 75 % continued (D1) | [4] SEBI PR 22/2024 | confirmed |
| 0300 | opus-5-5 | #3 (random) about 5 % profitable; < 1 % predictably | [1] | confirmed |
| 0300 | opus-5-5 | #14 (random) backtest Sharpe R² < 0.025 | [6] Quantopian copy | confirmed |
| 0600 | opus-5-5 | #2 3-year time test, s. 4(1)(u) (D7) | [1] ITA version 157 | confirmed |
| 0600 | opus-5-5 | #3 100 000 CZK gross-proceeds exemption, s. 4(1)(t) (D7) | [1] | confirmed |
| 0600 | opus-5-5 | #7 derivatives not exempt, s. 10(1)(b)(3) (D7, D2) | [8] dauc.cz 2017 | confirmed (secondary, medium) |
| 0600 | opus-5-5 | #9 losses of a kind "k rozdílu se nepřihlíží", s. 10(4) (D7) | [1] | confirmed |
| 0600 | opus-5-5 | #12 15 % / 23 % above 36 times average wage, s. 16(1) (D7) | [1] | confirmed |
| 0600 | opus-5-5 | #14 (random) uniform FX rate of the acquisition year | [9] NSS 2 Afs 4/2019 headnote | confirmed |
| 0600 | opus-5-5 | #17 (random) broker reports not tax records; s. 10 not s. 7 | [10] NSS 9 Afs 1/2013 | partly (case and outcome confirmed, passage not re-read) |
| 0900 | opus-5-5 | #7 XTB API discontinued 14 March 2025 (D4) | [6] XTB help centre | confirmed |
| 0900 | opus-5-5 | #8 Trading 212: only fee is 0.15 % FX (D4) | [7] | confirmed |
| 0900 | opus-5-5 | #10 Trading 212 API beta, 50 pending orders per ticker (D4) | [11] | confirmed |
| 0900 | opus-5-5 | #12 Degiro forbids algorithmic trading (D4) | [14] client agreement PDF | source not accessible (site maintenance) |
| 0900 | opus-5-5 | #5 (random) Lynx fees, account at IBIE | [4] | confirmed |
| 0900 | opus-5-5 | #2 (random) IBKR US Fixed USD 0.005, Tiered USD 0.0035 | [1] | confirmed |
| 1200 | opus-5-5 | #2 IBKR blocks US ETFs without KID (D2) | [2] IBKR KB (browser) | confirmed |
| 1200 | opus-5-5 | #5 ČNB CFD margins, Annex I (D2) | [3] ČNB measure 2019 | confirmed |
| 1200 | opus-5-5 | #14 MiCA transition ended 1 July 2026, 11 CASPs, no questionnaire (D2) | [15] ČNB PR 19 Oct 2026 | confirmed |
| 1200 | opus-5-5 | #6 (random) XTB DE40 margin 5 %, leverage 20 | [5] | confirmed |
| 1200 | opus-5-5 | #9 (random) CME E-nano one-tenth of Micro E-mini, 24 August | [9] PR Newswire | confirmed |
| 1500 | opus-5-5 | #1 VWCE OCF 0.14 %, physical, accumulating (benchmark) | [3] factsheet | confirmed |
| 1500 | opus-5-5 | #7 Xetra Liquidity Measure 3.9 bps (benchmark spread) | [6] Deutsche Börse | confirmed |
| 1500 | opus-5-5 | #10 Trading 212 fees and "spot + 0.15 %" (benchmark) | [10], [11] | confirmed |
| 1500 | opus-5-5 | #3 (random) iShares TER 0.20 %, ISIN, net assets | [1] | confirmed |
| 1500 | opus-5-5 | #4 (random) IWDA calendar returns vs index, +0.08 pp a year | [1] | confirmed (recomputed) |
| 1800 | opus-5-5 | #2 Trading 212 API only primary account currency (D4) | [3] | confirmed |
| 1800 | opus-5-5 | #5 IBKR data off below USD 500; Xetra L1 EUR 16.25 (D3, D4) | [5] | confirmed |
| 1800 | opus-5-5 | #10 intraday momentum 4.21 %, before costs (D3) | [9] JFE 2021 | confirmed (see review note on the tick-cost remark) |
| 1800 | opus-5-5 | #7 (random) fixed yearly costs 1 951 + 4 772 CZK | [5], [6], [7] | confirmed (recomputed) |
| 1800 | opus-5-5 | #15 (random) TSMOM uses 67 markets | [14] copy | confirmed |

## Issues found and fixes made

- **0300:** confidence above the caps of PROTOCOL 4.3: #2 high → low (working paper alone),
  #3 high → medium, #5 high → medium (third-party copy). #11 reworded ("individuals and others",
  figures before transaction costs). Review note added.
- **0900:** the D4 advice to fund in CZK, convert once and trade EUR instruments in EUR does not
  work for an API bot (the API trades only in the primary account currency). Corrected in a
  review note; Trading 212 break-evens without per-trade FX apply only to an account whose
  primary currency is EUR.
- **tools/benchmark.py:** `--help` crashed on an unescaped `%` (reported by run 1200); fixed.
  Defaults changed to the verified values (TER 0.14 %, fee 0 %, FX in/out 0.15 %); selftest
  passes. Default half-spread stays the 0.05 % placeholder.
- Review notes added to all six research runs.

## Contradictions

- 0900 vs 1800 on per-trade FX at Trading 212: resolved in favour of 1800 (confirmed live).
- Same Taiwan claim ("lose 7 bps before costs") was `high` in 0300 and `low` in 1800; aligned
  to low.
- No contradiction with DECISIONS.md (all decisions were open before today).

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **INDEX.md:** first conclusions in five pillars, benchmark section, contradictions, coverage,
  runs table.
- **DECISIONS.md:** D1, D2, D3, D4, D7 `open` → `tentative` with leading options (see file);
  D5 and D6 stay `open` with notes. New questions for the user U-1 (DIP lock-up), U-2 (taxable
  income for a DIP deduction), U-3 (benchmark.py structure changes).
- **open-questions.md:** 27 Inbox lines moved: 15 new questions Q-032 to Q-046, 6 merged into
  Q-007, Q-013, Q-015, Q-017, Q-019, Q-021, 1 already implemented. Answered: Q-001, Q-002,
  Q-003, Q-004, Q-006, Q-008. Parked as P3: Q-009, Q-020 and several new ones that cannot
  change a leading option. **Open P1: 5 (Q-005, Q-007, Q-015, Q-038, Q-046); P2: 17.** Before
  the review: 9 P1 and 14 P2 (day 1, no trend yet).
- **BENCHMARK.md:** fund chosen (VWCE at Trading 212); verified values for TER, fees, FX,
  tax rate, time test and exemptions; benchmark row and three horizon-class rows in "Return
  over time" (low confidence).

## Pipeline health

- All six research slots ran on time and finished `complete`; none failed, stuck or resumed.
  No `run/*` branches on origin. Every run used `claude-opus-5-5` (the plan had intended Fable;
  since the user's decision of 2026-12-10 all runs use the project default).
- Runs 0300, 0600, 0900 predate protocol v3 (no pre-registration, search log or evidence-type
  column); their quote archives were backfilled.
- Recurring access gaps: SSRN, cmegroup.com, financnisprava.gov.cz (503 at times),
  trading212.com public pages (403), Degiro PDFs. Published journal versions mostly not
  reachable, so working-paper versions are used and capped.

## Suggestions for the next plan

1. **Q-005** (strategy types, D5) and **Q-007** (validation protocol and kill criteria, D6):
   the remaining original P1 questions; D5 and D6 are still open. Q-007 belongs to
   Backtesting and data, which is due by 2026-12-12 (3-day rule).
2. **Q-046** (low-turnover rule on UCITS ETFs vs buy and hold, post-publication, net of cost):
   decides whether the active branch of D1 survives at all.
3. **Devil's advocate, negative direction** (yesterday's target was the positive lean): attack
   "intraday is not viable" / "active trading cannot beat the benchmark", for example via the
   opening-range-breakout claim (Q-013) or the best net-of-cost evidence for time-series
   momentum on ETFs.
4. **Q-015 / Q-038:** real spreads at Trading 212 and the API facts (EUR primary currency,
   order types, terms) that the D4 lean depends on.
5. Pillars with no run yet: Risk management (Q-018), Infrastructure (Q-023 to Q-025); at least
   one of them, plus Backtesting and data, by 2026-12-12.
