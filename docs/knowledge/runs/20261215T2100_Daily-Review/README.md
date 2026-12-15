# Daily review 2026-12-15

- Run: 20261215T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5

Note: the `Start:` commit (bfa152c, 21:11 Prague) was pushed about six minutes after the session
began, after the artefact checks and the re-runs of the own calculations had started; a small
deviation from PROTOCOL 3.3 with no effect on the results.

## Runs reviewed

All folders with `Status: complete`: the 2026-12-15 plan and its six research runs. Review
folders stay `complete`. No run was stuck `in progress`, no planned run is missing, no `run/*`
branch exists on origin (`git ls-remote`, 21:06).

| Run | Status given | Why |
|-----|--------------|-----|
| 20261215T0000_Daily-Plan | reviewed | all six slots ran as planned, in the order the previous review proposed; flagged the U-14 answer for this review |
| 20261215T0300_DA-Intraday-Algo-Steelman | reviewed | 6/6 confirmed (Barber et al. PDF, Rosa abstract, IBKR market-data page, CNB fixing, STOXX history; `intraday_fsxe.py` reproduced byte for byte); devil's advocate, D3 survives |
| 20261215T0600_Active-Strategy-Families-Ranked | reviewed | 6 confirmed, 1 partly (#15 launch year); `factor_etf.py`, `putwrite.py` (fresh Cboe CSVs), `momentum_etf_projection.py` and the grid reproduced; review note |
| 20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax | reviewed | 6/6 confirmed (Borri et al., BIS WP 1087, Kraken and Coinmate fee pages, ESMA CASPS.csv, Kraken EEA support, Shen et al.); BTC backtest reproduced; review note (Kraken superseded by run 1200; crypto exemption) |
| 20261215T1200_Autonomous-API-Venues-CZ-Person | reviewed | 6/6 confirmed (IBKR futures, crypto and market-data pages, TWS API crypto doc, IBKR KB PRIIPs rendered with a browser, Kraken EEA terms and support); `venue_costs.py` reproduced |
| 20261215T1500_Min-Account-Size-Parallel-Tests | reviewed | 6/6 confirmed (IBKR minimums, stock and futures commissions, market data, Trading 212 help-centre JSON, DSR paper); `size_and_ruin.py` and benchmark runs reproduced |
| 20261215T1800_CZ-Tax-Active-Instruments | reviewed | 5/5 confirmed (ITA version 157, 5405-P2 instructions, GFŘ D-59, dauc 2017 answer; `netting_sim.py` and one `tax_drag.sh` block reproduced) |

Artefact check (all six research runs): the Pre-registration in each `Start:` commit (f0e3589,
328049b, 853c5ae, 6c103c9, 7cadb7f, 0418719) is identical to the current README section
(`git show`, blank lines ignored, 0 differing lines); each `data/search_log.md` contains marked
counter-evidence searches (4 to 7 lines each); each has `data/sources.md` and a Self-check section.
Confidences checked against the caps of PROTOCOL 4.3; no row exceeds its cap (own calculations
marked high only where they recompute primary inputs, e.g. 0300 #15). No run was set to
`needs rework`. All six exceed the 3 000-word soft limit (about 4 100 to 5 400 words by `wc -w`
incl. tables); not fixed (trend continues, see suggestions).

## Verification log

Decision-relevant rows were chosen by judgement (claims that change the status or leading option
of D1 to D7). Random rows: `random.seed('<folder name>')`, then `random.sample(range(1, n+1), n)`
over the n Key findings rows, and the first two rows of that order not already checked. Orders:
0300 [2, 14, ...], 0600 [8, 3, 15, ...] (#8 was a decision row, so #3 and #15), 0900 [8, 11, 7, ...]
(#11 decision, so #8 and #7), 1200 [7, 5, ...], 1500 [2, 14, 9, ...] (#14 decision, so #2 and #9),
1800 [4, 10, ...]. Sources were re-opened live tonight (curl + pdftotext; Zendesk JSON for the
Trading 212 help centre; Playwright for the JS-rendered IBKR knowledge base); own calculations
were re-run with the runs' own scripts, on fresh Cboe downloads for `putwrite.py`.

**Confirmed share: today 35 of 36 checked claims confirmed (97 %), 1 partly, 0 not confirmed,
0 source not accessible. In total (6 days): 192 of 199 confirmed (96 %), 6 partly, 1 source not
accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #1 "(1,000 out of 360,000) are able to outperform consistently"; 13 %; 49.5 (28.1) bps; 2.0 bps alpha (D3) | [1] Barber et al. PDF | confirmed |
| 0300 | opus-5-5 | #5 "The predictability disappears in the out‐of‐sample period" (D3) | [6] RePEc abstract | confirmed |
| 0300 | opus-5-5 | #15 FSXE 148 902 CZK (index 6 075.15, EUR 24.510) (D2, D3) | STOXX history file, CNB fixing 14.12.2026, `intraday_fsxe.py` | confirmed |
| 0300 | opus-5-5 | #17 overlay +1.8 / −3.7 / −8.0 % at 100 000 CZK (D1, D3) | `intraday_fsxe.py` re-run | confirmed (identical) |
| 0300 | opus-5-5 | #2 (random) "not liquidity providers", aggressive orders, "willing to short", concentrate, 30 bps tax | [1] | confirmed |
| 0300 | opus-5-5 | #14 (random) Eurex Core (L1) "Fee Waived"; data off below USD 500 | [15] IBKR market-data page | confirmed |
| 0600 | opus-5-5 | #2 CTAs "85 basis points per annum over US T-bills", "insignificantly different from zero" (D1) | [2] Yale ICF PDF | confirmed |
| 0600 | opus-5-5 | #8 IWMO and SWDA calendar years 2016 to 2025, 5 y 8.47 / 10.35, TER 0.25 / 0.20 % (D1, D2) | [8] iShares factsheets | confirmed |
| 0600 | opus-5-5 | #9 13.59 vs 12.26 %, t = +0.57 (D1) | `factor_etf.py` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #13 PUT 6.90 % / 37.1 % vs SPX price 8.16 % / 56.8 % (D1) | `putwrite.py` on fresh Cboe CSVs | confirmed (identical) |
| 0600 | opus-5-5 | #16 break-even 8.09 / 8.53 % (7 %, 3 y) (D1) | `benchmark.py --grid` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #3 (random) Newedge Trend −0.8 % vs 8.0 %; "less than half" after crises | [3] UCC PDF | confirmed |
| 0600 | opus-5-5 | #15 (random) DBMF:GY on Xetra, "pre-fee performance", "launched 2025" | [15] iMGP press release | partly (listing and aim confirmed; release dated 3 Feb 2026, no 2025 launch stated) |
| 0900 | opus-5-5 | #4 carry "compressed sharply since 2024", Sharpe 6.45 / 4.06 / negative 2025; "exceeding 40%" (D1) | [1] arXiv v4, [3] BIS abstract | confirmed |
| 0900 | opus-5-5 | #6 Kraken Pro tier 1 0.40 / 0.80 %, futures 0.02 / 0.05 %; Coinmate 0.60 / 0.40 %, quick buy 1.5 % (D2, D4) | [4], [8] | confirmed |
| 0900 | opus-5-5 | #2 BTC trend rules vs holding BTC (D1) | `btc_trend_backtest.py` re-run on the archived Kraken CSV | confirmed (identical) |
| 0900 | opus-5-5 | #11 break-even 9.85 / 20.65 / 53.05 % (D1) | `data/benchmark_runs.md`, exemption-0 block | confirmed |
| 0900 | opus-5-5 | #8 (random) break-even 3, 7, 10 bps; "Bitstamp is 25bps" | [13] Reading accepted manuscript | confirmed |
| 0900 | opus-5-5 | #7 (random) Payward Europe (CBI, 25/06/2025) and Coinmate (CNB, 27/02/2026) in CASPS.csv; CySEC; 10x | [9], [6], [7] | confirmed |
| 1200 | opus-5-5 | #1 IBKR Micro DAX/ESTX50 EUR 0.25 tiered / 0.40 fixed; E-micro USD 0.25 (D4) | [1] IBKR futures page | confirmed |
| 1200 | opus-5-5 | #4 zerohash "0.18% * Trade Value", min USD 1.75 "but no more than 1%", "no added spreads", ICS does not protect crypto (D4) | [4] IBKR crypto page | confirmed |
| 1200 | opus-5-5 | #11 Kraken EEA terms "any other forms of automation" on Our Content; "Site" includes "APIs"; support "trading bots" (D4) | [11], [17] | confirmed |
| 1200 | opus-5-5 | #14 FSXE 2.07 to 2.96 bps (IBKR) vs 11.09 to 11.92 (Saxo); 8.42 % vs 9.92 % (D4) | `venue_costs.py` re-run | confirmed (identical) |
| 1200 | opus-5-5 | #7 (random) "block trading in a PRIIP if a KID is not available"; professional clients exempt | [7] IBKR KB (rendered) | confirmed |
| 1200 | opus-5-5 | #5 (random) IB-IE clients route to "ZEROHASHE"; "Only USD is available at this time" | [5] TWS API doc | confirmed |
| 1500 | opus-5-5 | #4 IBKR ETF bot drag 15.17 % / 1.95 %, break-even 22.38 / 9.91 % (D4, D6) | `benchmark.py` re-run; [3] "EUR 1.25" minimum | confirmed |
| 1500 | opus-5-5 | #14 "No. It is not allowed to have two separate accounts on our platform." (D6) | [17] help-centre JSON | confirmed |
| 1500 | opus-5-5 | #16 expected maximum SR "greater than zero, even if the true SR is zero"; best of 4 ≈ 1.05 (D6) | [14] DSR PDF; `size_and_ruin.py` re-run | confirmed |
| 1500 | opus-5-5 | #6 IBKR lists "E-Nano Futures" at USD 0.25 /contract (D2) | [4] IBKR futures page | confirmed |
| 1500 | opus-5-5 | #2 (random) USD 500 minimum equity for data; CME L1 USD 1.55; Eurex L1 fee waived | [2] | confirmed |
| 1500 | opus-5-5 | #9 (random) ruin probabilities by leverage | `size_and_ruin.py` re-run | confirmed (identical) |
| 1800 | opus-5-5 | #1 § 10(1)(b) "1. nemovité věci, 2. cenného papíru a 3. jiné věci"; "jednotlivými druhy příjmu" (D7) | [1] zakonyprolidi.cz version 157 | confirmed |
| 1800 | opus-5-5 | #3 "dva druhy příjmů", "ztrátu z cenných papírů nelze kompenzovat" (D7) | [2] 5405-P2 instructions | confirmed |
| 1800 | opus-5-5 | #11 tax drag 1.21 / 1.96 points (7 %, 50 000 CZK) (D1, D7) | `benchmark.py` block of `tax_drag.sh` re-run | confirmed (identical) |
| 1800 | opus-5-5 | #4 (random) "jinou věc ... měnový pár" | [7] GFŘ D-59 PDF | confirmed |
| 1800 | opus-5-5 | #10 (random) derivatives "není od daně z příjmů osvobozen", § 10(1)(b) point 3 | [5] dauc.cz 2017 | confirmed |

## Issues found and fixes made

- **Run 0600 #15:** the press release does not say the managed-futures UCITS ETF was launched in
  2025; it announces the Xetra listing on 3 Feb 2026. Review note; conclusion unchanged.
- **Run 0600 grid:** the benchmark's own 100 000 CZK exemption stayed on; after U-14 it should be
  0. No effect at 3 years (time test). Review note.
- **Run 0900 vs run 1200:** "Kraken Pro is the cheapest venue for an API bot" superseded on the
  same day (Kraken's EEA terms forbid automation on its APIs; IBKR crypto 0.18 % cheaper above
  about 22 000 CZK). Review note in 0900.
- **Run 0900 projection** uses the separate crypto exemption, valid only if the user has no other
  crypto sales: new question U-17. Review note in 0900.
- **U-14 answer** (yes, given in the project chat on 2026-12-14 at about 22:29, after that review
  pushed) recorded in DECISIONS.md user constraints and U-14; D7 and BENCHMARK.md now say the
  securities exemption is not usable for this user.

## Contradictions

- 0900 vs 1200 on Kraken: resolved (see above); written confirmation needed (Q-114).
- Kraken's own pages: terms vs support on bots, and 0.40 % vs "start at 0.25%" spot maker fee.
  Open; noted in INDEX.md with low confidence on Kraken's actual practice.
- INDEX "intraday not viable" was argued from Trading 212 costs (10 to 40 bps); 0300 shows 2 to
  3 bps at IBKR for micro futures. The conclusion stands for a different reason (missing edge);
  INDEX.md and D3 reworded.
- 0900 #10 (swap "most likely" taxable, low) vs 1800 #5 to #8 (GFŘ 2022 and a professional article,
  medium): consistent; 1800 is the better-supported statement and is used in D7.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **DECISIONS.md:** U-14 answered (yes) and recorded as a user constraint. **D1 active part:**
  leading option now "no active bot beats buy and hold for this user" (medium), with the six new
  runs as support. D2: active instruments (contract sizes, futures only at 1x on the scaled
  account, crypto only at MiCA CASPs as an allocation). **D3 survived a devil's-advocate run
  (negative direction)**, status back to tentative (challenge done). D4: IBKR Ireland as the only
  all-family autonomous venue; Kraken, eToro, one Trading 212 account. D5 unchanged after
  re-examination. D6: sizing proposal (U-18). D7: kinds of income, swaps, e-money tokens, MiCA
  scope, tax drag; securities exemption not usable for this user. New questions **U-16
  (direction, the conversation the user asked for in U-13)**, U-17 (other crypto sales), U-18
  (sizing, only if a bot is built).
- **open-questions.md:** 19 Inbox lines processed: Q-105 to Q-121 new (6 P2, 11 P3; the two Kraken
  lines merged into Q-114 and the two KID lines into Q-041); answered Q-012, Q-019, Q-036, Q-037,
  Q-064, Q-087, Q-088, Q-089, Q-090, Q-091; Q-094 lowered to P3. **Open P1: 0 (was 5); P2: 13
  (was 9).** P1 + P2 after review: 22 → 17 → 18 → 15 → 14 → 13; no 3-day growth.
- **INDEX.md:** new conclusions in Platforms and fees (IBKR autonomous venue, Kraken terms, eToro),
  Markets and products (intraday reworded after the devil's-advocate run, contract sizes, crypto),
  Strategies (day-trader skill, strategy families), Risk management (sizing and parallel tests),
  taxes (active instruments, tax drag, U-14), benchmark (new return-over-time rows, break-even with
  no exemption), contradictions, coverage, runs table, last updated.
- **BENCHMARK.md:** four "Return over time" rows (intraday FSXE momentum, momentum factor ETF
  tilt, trend following as a fund, BTC trend rule); the two exemption parameters note "use 0 for
  this user" (U-14). Tool defaults unchanged (runs pass the options explicitly).

## Pipeline health

- All six research runs planned for 2026-12-15 exist; start commits at 03:01, 06:08, 09:06,
  12:09, 15:09 and 18:08 Prague; each finished `complete` after 8 to 10 minutes. None failed,
  stuck or resumed; no `run/*` branches; no fallback pushes. Every run, the plan and this review
  used `claude-opus-5-5`.
- One non-run commit: PROTOCOL.md section 3 changed at the user's request (8a271e1, 11:13): every
  chat summary to the user is in Czech. The scheduled tasks for 00:00 to 18:00 were recreated the
  same day for this (project memory); the review task is unchanged.
- Sixth day with no invented or misquoted figure in the spot checks; every own calculation
  reproduced exactly.

## End-of-research criteria

(1) D1 to D7 tentative with at least medium confidence for the core: met. (2) Every leading option
survived a devil's-advocate run: met (D3 again today). (3) Two days without a change of leading
option: not met (D1 active part changed today from "open" to "no active bot beats buy and hold").
(4) No open P1: **met** (0). (5) Return-over-time rows for the D1 leading option and every
strategy still considered: met (benchmark row plus the candidate rows added today). The criteria
are close to met; what remains is the user's direction decision (U-16).

## Suggestions for the next plan

The research has answered the direction-change questions; the next step is the user's choice
(U-16). Until he answers, the plan should not start new broad topics. Infrastructure is overdue
(last 2026-12-13, due 2026-12-16) and Backtesting and data is due by 2026-12-17.
Devil's-advocate direction: today's target was a negative lean (D3); tomorrow a **positive** lean,
for example "the momentum factor ETF tilt beats VWCE" or "a small BTC share improves the
after-tax portfolio".

1. **Q-110 (P2, Markets and products):** momentum factor ETF tilt next to VWCE, in CZK, at
   Trading 212; devil's advocate against its weak record (positive lean to attack: "it beats
   VWCE"). Feeds U-16 (c) and (d).
2. **Q-113 (P2, Strategies):** small BTC share beside VWCE, whole-portfolio after-tax test with an
   honest trial count. Feeds U-16 (c) and (d).
3. **Q-106 / Q-107 (P2, Strategies / Backtesting and data):** the last intraday leads (factor-zoo
   intraday signals out of sample; thresholded last-half-hour momentum on EU futures and a free
   intraday data source). Backtesting pillar due.
4. **Q-105 (P2, Infrastructure):** operating design of an autonomous IBKR bot, framed so that it
   is useful even for a small learning bot (U-16 b); Infrastructure overdue.
5. **Q-117 (P2, Backtesting and data):** paper-to-live gap and fill dispersion for the live test.
6. If the user picks (a) or (d) before the plan runs, schedule the wrap-up instead: a final
   synthesis run that writes the research conclusion and the passive set-up, and reduce slots.

Length: the runs keep exceeding the soft limit by 40 % to 80 %; the plan could ask for tighter
Analysis sections, but the extra text is mostly the strategy checklist, which PROTOCOL requires.
