# Daily review 2026-12-12

- Run: 20261212T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5

## Runs reviewed

All folders with `Status: complete` (the 2026-12-12 plan and six research runs). Review folders
(20261210T2100, 20261211T2100 and this one) are not themselves reviewed and stay `complete`.

| Run | Status given | Why |
|-----|--------------|-----|
| 20261212T0000_Daily-Plan | reviewed | all six slots ran as planned, on the topics the 2026-12-11 review proposed |
| 20261212T0300_Human-Confirmed-Orders-Algo-Definition | reviewed | 5/5 confirmed (ESMA briefing, MiFID definition, Trading 212 terms) |
| 20261212T0600_Brokers-Permitting-Automated-Retail | reviewed | 5/5 confirmed; script and grid re-run, identical |
| 20261212T0900_DA-Trading212-As-Passive-Home | reviewed | 4/4 confirmed; devil's advocate, the D4 lean survives with new wording |
| 20261212T1200_Minimal-Safe-Bot-Architecture | reviewed | 3 confirmed, 1 partly (#6: inference beyond the quote); review note |
| 20261212T1500_Trend-Overlay-Global-Index-EUR-CZK | reviewed | 5/5 confirmed; backtest and rolling windows re-run on fresh data, identical; review note |
| 20261212T1800_Free-EOD-Data-For-Monthly-Rule | reviewed | 4/4 confirmed |

Artefact check (all six research runs): the Pre-registration in each `Start:` commit (56b3f74,
b066284, a0e024e, 543d87a, 3247e0a, 0a8a23f) is identical to the current README section (compared
with `git show`, ignoring trailing blank lines); each `data/search_log.md` contains marked
opposite-answer searches (1 to 5 lines each; 0900 has one, which is enough); each has
`data/sources.md` and a Self-check section. Confidences checked against the caps of PROTOCOL 4.3;
no row exceeds its cap. Borderline: 0600 #13 `high (with #3, #10)` for eToro's permission rests
on eToro's own beta terms plus practice elsewhere, acceptable as a fact of record. No run was set
to `needs rework`.

## Verification log

Decision-relevant rows were chosen by judgement (every claim that changes the status or leading
option of D1 to D7). Random rows: `random.seed('<folder name>')`, then
`random.sample(range(1, n+1), n)` over the n Key findings rows, and the first two rows of that
order not already checked. Orders: 0300 [9, 14, ...], 0600 [16, 4, ...], 0900 [16, 3, ...],
1200 [8, 6, ...], 1500 [1, 14, ...], 1800 [10, 13, ...]. Sources were re-opened live tonight
(curl + pdftotext, Zendesk JSON for the Trading 212 help centre, the OpenAPI bundle); the runs'
own scripts were re-run (1500 on a fresh download of MSCI, ECB and Eurostat data; outputs
identical).

**Confirmed share: today 26 of 27 checked claims confirmed (96 %), 1 partly, 0 not confirmed,
0 source not accessible. In total (3 days): 87 of 91 confirmed (96 %), 3 partly, 1 source not
accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #3 ESMA: authorising orders "does not negate" that an algorithm set parameters (D4) | [3] ESMA74-1505669079-10311, para. 13 | confirmed |
| 0300 | opus-5-5 | #4 exclusion only where a human sets all parameters (D4) | [3] para. 14 | confirmed |
| 0300 | opus-5-5 | #10 Invest Terms 11.12.2026 cl. 5.1 prohibition and account closure (D4) | [9] Invest Terms PDF | confirmed |
| 0300 | opus-5-5 | #9 (random) API Terms define Algorithmic Trading without the statutory exclusions | [8] API Terms cl. 11 | confirmed |
| 0300 | opus-5-5 | #14 (random) classification of five designs | own, from #2 to #11 | confirmed (follows from the quotes) |
| 0600 | opus-5-5 | #1 IBKR Tiered 0.05 %, min EUR 1.25 (also fractional), max EUR 29 (D4) | [1] IBKR Europe commissions, Germany | confirmed |
| 0600 | opus-5-5 | #3 IBKR markets the API for algorithmic retail trading (D4) | [4] IB API page | confirmed |
| 0600 | opus-5-5 | #15 crossover against 0.15 % FX at about 29 000 to 36 000 CZK (D4) | `broker_order_costs.py` re-run; 1.78 / 0.0015 and 2.18 / 0.0015 EUR × 24.47 | confirmed |
| 0600 | opus-5-5 | #16 (random) IBKR break-even 59.67 / 28.25 / 10.61 / 8.38 % | `data/benchmark_grid.txt` | confirmed |
| 0600 | opus-5-5 | #4 (random) market data off below USD 500; Xetra L1 EUR 16.25 | [5] IBKR market-data pricing | confirmed |
| 0900 | opus-5-5 | #1 multi-currency account, "Pay no FX fees ... selecting the asset's currency" (D4) | [1] help centre 11669719976093 (updated 2026-12-03) | confirmed (the article notes currencies "may differ depending on your country of residence"; CZK and EUR listed) |
| 0900 | opus-5-5 | #2 Pies and AutoInvest use the primary currency, 0.15 % (D4, D1) | [1] | confirmed |
| 0900 | opus-5-5 | #16 (random) 2021 outage about five hours; GME sell-only; complaint not upheld | [20] FOS DRN-3369373 | confirmed |
| 0900 | opus-5-5 | #3 (random) card deposits free up to 2 000 GBP/EUR, then 0,7 % | [6] help centre 360007139838 | confirmed |
| 1200 | opus-5-5 | #1 read-only keys, IP restriction recommended (D4, D6) | [1] help centre 14584770928157 | confirmed |
| 1200 | opus-5-5 | #2 scopes enforced; 22 operations, none moves money; market order not idempotent (D4) | [2] OpenAPI bundle | confirmed (22 operations listed) |
| 1200 | opus-5-5 | #8 (random) IBKR IP restrictions 1 to 2 business days; PTC page contradictory | [8] IBKR Web API security page | confirmed |
| 1200 | opus-5-5 | #6 (random) IBKR 2FA required; "the API does not support account management" | [6] IBKR 2FA page | partly (quotes exact; "cannot move money" is an inference) |
| 1500 | opus-5-5 | #2 full-sample CZK results BH 4.46 %, SMA10 7.02 %, TSMOM12 6.47 % (D1) | `global_trend_backtest.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #3 post-2009 shortfall −3.05 / −3.89 points (D1, U-9) | same | confirmed (identical) |
| 1500 | opus-5-5 | #7 rolling after-tax windows (D1, U-9) | `rolling_after_tax.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #1 (random) data reproduce factsheet 11.95 % / 7.16 %, max DD 58.38 % | [1] MSCI ACWI factsheet Nov 30, 2026; own recomputation 11.95 % / 7.17 % | confirmed |
| 1500 | opus-5-5 | #14 (random) MAD portfolios "abnormal profits after transaction costs", double-digit alphas | [10] RePEc abstract | confirmed |
| 1800 | opus-5-5 | #3 Deutsche Börse delayed files free unless commercialised (BENCHMARK) | [4] mfs.deutsche-boerse.com terms and JSON listing | confirmed |
| 1800 | opus-5-5 | #4 non-display fee only for real-time; "No Data Fees ... for Delayed Data"; EUR 120 (BENCHMARK) | [5] MDDA GTC 10_1; [6] Price List 16_1 | confirmed |
| 1800 | opus-5-5 | #10 (random) IBKR L1 for historical bars, USD 500, demo cannot subscribe | [12] IBKR market-data requirements | confirmed |
| 1800 | opus-5-5 | #13 (random) Yahoo / MSN acceptable especially for larger, well-known firms | [18] JABR abstract | confirmed |

## Issues found and fixes made

- **Run 20261211T1200 (reviewed yesterday):** its inference that human-confirmed orders are
  "arguably outside" the ban is contradicted by ESMA's 2026 briefing (run 0300). Review note
  added; INDEX.md and D4 changed.
- **U-6 premise:** the user answered "probably yes" to a cost of 0.5 to 2 points a year (US
  evidence). On the global index in CZK the realistic cost is about 1 to 3 points (3 to 4 after
  2009). The answer is not overwritten; the question is re-asked as U-9 and Q-070 (partial
  overlay or static lower equity share) is raised to P1.
- **Run 1500 cost per switch:** 0.17 % assumed per-trade FX; app orders from an EUR balance avoid
  it (run 0900). Effect below 0.1 point a year; review note.
- **Run 1200 #6:** inference recorded as partly confirmed; review note.
- **Run 0600, minor (not fixed):** the grid uses the EUR 1.78 fixed fee at every size; at
  100 000 CZK IBKR's percentage fee (about EUR 2.0 plus exchange fees) applies, so the 100 000 CZK
  break-even is slightly understated. Does not change the conclusion.

## Contradictions

- Run 11/1200 vs run 12/0300 on human-confirmed orders: resolved in favour of 0300 (primary ESMA
  text).
- US trend-overlay evidence (11/0300) vs global index (12/1500): different samples, same
  conclusion (risk choice, no reliable edge); the cost range given to the user changes.
- Per-trade FX on the user's CZK account (10/1800, D4) vs the multi-currency account (12/0900):
  resolved; per-trade FX applies to API, Pies and AutoInvest only.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **INDEX.md:** new conclusions in Platforms and fees (one-click approval inside the ban,
  multi-currency account, brokers that permit automation, passive alternatives), Strategies
  (global-index overlay), Risk management (U-6/U-9, bot safety), Backtesting and data (free
  end-of-day data, closing-price risk, U-7), first Infrastructure conclusion, Benchmark
  (global overlay projection, IBKR break-even); contradictions, coverage and runs tables.
- **DECISIONS.md:** D1 overlay cost revised to about 1 to 3 points, confidence split (medium
  passive default, low overlay); **D4 refined** to "human-entered orders" (one-click approval
  treated as prohibited), IBKR named for full automation from about 50 000 CZK, survived a
  devil's-advocate run; D6 records U-7, design C and data checks; D7 notes the open fraction
  question. New user questions **U-8** (send the Trading 212 support question) and **U-9**
  (does U-6 still hold at 1 to 3 points?).
- **open-questions.md:** 12 Inbox lines moved (Q-062 to Q-073). Answered: Q-017, Q-023, Q-024,
  Q-028, Q-047, Q-048, Q-049, Q-050. Q-070 set to P1; Q-064 (eToro) lowered from the run's
  proposed P1 to P2 because the leading D4 path needs no full automation at about one trade a
  year. **Open P1: 1 (Q-070); P2: 17.** Previous days after review: 5 / 17 (2026-12-10) and
  2 / 15 (2026-12-11); P1 + P2 22 → 17 → 18, no 3-day growth.
- **BENCHMARK.md:** fixed data cost 0 for end-of-day designs (primary sources, run 1800);
  per-trade FX 0 for app orders paid from an EUR balance (run 0900); new "Return over time" row
  for the global-index overlay in CZK (4.2 / 6.2 / 7.7 %), the US row kept and labelled; its
  projection.

## End-of-research criteria (DECISIONS.md), status

1. D1 to D7 tentative with at least medium confidence: all tentative; D1's overlay part, D5 and
   D6 design parts are low. Not yet met.
2. Leading options that survived a devil's-advocate run: D1, D3, D4. Not D2, D5, D6, D7.
3. Two days without a change of leading option: no (D4 wording changed today; D1's passive
   default unchanged).
4. Open P1: 1 (Q-070).
5. Return-over-time rows: met.

## Pipeline health

- All six research runs planned for 2026-12-12 exist, started within 1 to 8 minutes of their
  slot and finished `complete` after 7 to 13 minutes. None failed, stuck or resumed. No `run/*`
  branches on origin. Every run, the plan and this review used `claude-opus-5-5`.
- One coordinator commit outside the schedule (12:49 Prague) recorded the user's answers to U-6
  and U-7 in DECISIONS.md; consistent with the user constraints table.
- Access gaps today: CNB fixing (connection closed), EUR-Lex HTML (empty 202; runs used the
  Publications Office and legislation.gov.uk copies, capped correctly), msci.com reCAPTCHA for
  terms pages, Freedom24 fee PDFs (login), Saxo ETF pages (404).
- Third day in a row with no invented or misquoted figure in the spot checks.

## Suggestions for the next plan

1. **Q-070 (P1, D1), Strategies:** partial overlay (50/50) versus a static lower equity share
   (part in a CZK money-market fund) versus the full overlay, on rolling after-tax windows of the
   global index in CZK; gives the user a concrete alternative for U-9.
2. **Devil's advocate, negative direction** (today's was positive): attack "no strategy type has a
   reachable edge" (D5) or "the micro test cannot prove anything" (D6), e.g. strongest
   peer-reviewed post-publication evidence for a long-only, low-turnover ETF rotation (momentum
   across regions or asset classes) that a retail account can trade.
3. **Q-066 (P2, D7), CZ regulation and taxes:** tax status of fractional holdings for the 3-year
   and 100 000 CZK exemptions.
4. **Markets and products and Risk management** are due (last covered 2026-12-11; 3-day window
   ends 2026-12-14): Q-018 (position sizing, drawdown limits) or Q-030 (CZK currency risk,
   hedged vs unhedged) as the best value of information; Q-062 (manual-entry delay) for
   Infrastructure.
5. **Q-064 (P2, D4):** eToro for a fully automated test-size set-up, only if a slot is free.
