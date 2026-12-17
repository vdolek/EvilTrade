# Daily review 2026-12-17

- Run: 20261217T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5
- Note: started late (start commit about 21:45 Prague, after the checks); the review work itself
  began at 21:05.

## Runs reviewed

All folders with `Status: complete`: the 2026-12-17 plan, its six research runs and one ad-hoc run
the user asked for in the project chat (11:00, outside the schedule). Review folders stay
`complete`. No run was stuck `in progress`, no planned run is missing, no `run/*` branch exists on
origin (`git ls-remote`, about 21:40).

| Run | Status given | Why |
|-----|--------------|-----|
| 20261217T0000_Daily-Plan | reviewed | all six slots ran as planned; both P1 user requests scheduled first; devil's-advocate direction alternated correctly (negative lean) |
| 20261217T0300_Restart-Rule-After-DD-Stop | reviewed | 5/5 confirmed; `restart_rules.py` reproduced byte-identical on inputs with matching sha256; grid and projection reproduced |
| 20261217T0600_DA-Leverage-Cannot-Beat-BH | reviewed | 6/6 confirmed; all four `out_*.txt` variants and the projection reproduced byte-identical; AQR full texts re-opened |
| 20261217T0900_Bot-Trading-Business-Income-Risk-CZ | reviewed | 6/6 confirmed (ITA § 7 and § 10, Act 592/1992 § 2 and § 3a, GFŘ D-59, GFŘ crypto information, tax adviser page; `s7_vs_s10_sim.py` reproduced) |
| 20261217T1100_Who-Beats-The-Market-Small-Trader-Edge | reviewed | 4 confirmed, 1 source not accessible (SPIVA page blocks automated access); row 3 lowered from high to medium; review note |
| 20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral | reviewed | 5 confirmed, 1 partly (row 3: IBKR EUR rate now 2.058 %, not 2.074 %); review note |
| 20261217T1500_Micro-Futures-Access-EU-Retail | reviewed | 5/5 confirmed (IBKR PRIIPs page, Eurex KID overview CSV and KID, Eurex FSXE page, IBKR Campus page) |
| 20261217T1800_Overnight-Buy-The-Dip-After-2020 | reviewed | 5/5 confirmed (Liberty Street post by the original authors, SR 917 Table IX, Databento schema; grid reproduced); row 14 confidence above the cap (own = low), corrected; review note |

Artefact check (all seven research runs): the Pre-registration in each `Start:` commit (80c9443,
f8c3ccf, 2db3bda, 2550d8a, 694df3a, a8b51d0, 01c3a3e) is identical to the current README section
(`git show`, blank lines ignored); each `data/search_log.md` has marked counter-evidence searches
(5 to 9 matching lines each); each has `data/sources.md` and a Self-check section. Confidences are
within the caps of PROTOCOL 4.3 except 1800 row 14 (fixed). No run set to `needs rework`. Five
runs exceed the 3 000-word soft limit and say why in the header; not fixed (cosmetic).

## Verification log

Decision-relevant rows were chosen by judgement (claims that change the status or leading option of
D1 to D7). Random rows: `random.seed('<folder name>')`, then `random.sample(range(1, n+1), n)` over
the n Key findings rows, first two not already checked. Orders: 0300 [3, 12, 1, 8, ...] (#3, #1
decision, so #12 and #8), 0600 [1, 5, ...], 0900 [14, 18, ...], 1100 [10, 3, 14, ...] (#3 decision,
so #10 and #14), 1200 [13, 4, 1, 5, ...] (#13, #1 decision, so #4 and #5), 1500 [9, 1, 12, ...] (#1
decision, so #9 and #12), 1800 [9, 1, ...]. Sources re-opened live tonight (curl + pdftotext, raw
HTML, headless Chromium for pages that need JavaScript); own calculations re-run with the runs'
scripts on freshly downloaded inputs whose sha256 match the runs' `inputs.sha256`.

**Confirmed share: today 36 of 38 checked claims confirmed (95 %), 1 partly, 1 source not
accessible, 0 not confirmed. In total (8 days): 257 of 268 confirmed (96 %), 9 partly, 2 source
not accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #1 median 10-year ratios R0 to R2c in three samples; none ≥ 0.90 everywhere (D6) | `restart_rules.py` re-run | confirmed (identical) |
| 0300 | opus-5-5 | #3 worst 5-year loss with restarts −35.4 % to −70.0 % (US), ACWI −29.5 % to −46.7 % (D6, U-23) | same | confirmed (identical) |
| 0300 | opus-5-5 | #7 relative stop hits SMA10 rule 62.9 / 97.5 %, 36.1 / 78.9 %, 10.7 / 57.3 % (U-19) | same | confirmed (identical) |
| 0300 | opus-5-5 | #12 (random) CPPI cash-lock "even in scenarios where the terminal value ... exceeds several times" | [9] RePEc abstract | confirmed |
| 0300 | opus-5-5 | #8 (random) break-even 8.09 % (809 bps); 500 000 CZK → 677 199 / 797 508 / 878 608 vs 966 791 CZK | `benchmark.py` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #4 levered 60/40 +0.04 / +0.35, risk parity −0.88 / −3.39, 2022+ −6.68 / −18.33 (D1) | `leverage_equal_risk.py` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #6 TSMOM at 3x cap +9.96 / −4.78 (D1) | same | confirmed (identical) |
| 0600 | opus-5-5 | #7 L4b +1.36 (t = 0.73), +7.93; sensitivities +2.02 / +0.70 / −0.85 (D1, Q-147) | all four variants re-run | confirmed (identical) |
| 0600 | opus-5-5 | #9 L4b with stop 11.55 %; 827 325 / 911 135 / 986 732 CZK; 26 / 36 / 44 % (D1) | output + `benchmark.py` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #1 (random) RP 7.99 vs 3.84 at 15.08 % vol; "ex post realized volatility" | [6] AQR copy of FAJ article, Table 2 | confirmed |
| 0600 | opus-5-5 | #5 (random) trend allocation "reduced the maximum portfolio drawdown ... increased portfolio returns" | [8] AQR copy of JPM article | confirmed |
| 0900 | opus-5-5 | #1 § 7(1) "ke kterému je potřeba podnikatelské oprávnění" (D7) | [1] zakonyprolidi ITA | confirmed |
| 0900 | opus-5-5 | #6 D-59: § 7(1)(c) income also from § 420 activity "bez příslušného podnikatelského oprávnění" (D7) | [5] GFŘ D-59 PDF | confirmed |
| 0900 | opus-5-5 | #7 GFŘ crypto information: "Rozhodující pro zařazení příjmů ..." (D7) | [6] GFŘ PDF | confirmed |
| 0900 | opus-5-5 | #17 levy 37.81 %; gap −1.33 / −2.32 / −3.77 points (D7, D1) | `s7_vs_s10_sim.py` re-run | confirmed (identical) |
| 0900 | opus-5-5 | #14 (random) health insurance 13.5 % of 50 % of the § 7 base; minimum base not for employees | [8] zakonyprolidi 592/1992 | confirmed |
| 0900 | opus-5-5 | #18 (random) tax adviser: trading "není živností", FS "velmi liberálně" | [18] danesestandou.cz | confirmed |
| 1100 | opus-5-5 | #2 "75% of funds exhibit zero alpha", "almost none by 2006" (D1) | [2] Wermers PDF | confirmed |
| 1100 | opus-5-5 | #3 SPIVA persistence 4.5 % vs 6.25 %, 23 % vs 10 % (D1) | [3] spglobal.com | source not accessible ("Security Controls Triggered") |
| 1100 | opus-5-5 | #12 "a measly 8 bps per month"; spread "effectively wipes out the in-sample gross return" (D1) | [12] FEDS PDF | confirmed |
| 1100 | opus-5-5 | #10 (random) Buffett leverage "1.6-to-1", float "only 2.2%", BAB and QMJ | [10] Stern PDF | confirmed |
| 1100 | opus-5-5 | #14 (random) top decile "by about 8 percent per year"; one-month holding "indistinguishable from zero" | [14] UCI PDF | confirmed |
| 1200 | opus-5-5 | #1 "Interactive Brokers (IBKR) does not do so"; "cash remains the only asset eligible" (D4) | [4] IBKR FAQ | confirmed |
| 1200 | opus-5-5 | #3 no interest on commodities-segment cash; EUR 2.074 % (D4, D1) | [1] IBKR Ireland interest page | partly (structure confirmed; EUR now 2.058 %) |
| 1200 | opus-5-5 | #12 cash yield 0.00 / 0.19 / 0.61 % vs about 1.8 to 2.1 % (D4, D1) | `cash_model.py` re-run | confirmed (identical) |
| 1200 | opus-5-5 | #13 10-year 311 128 / 365 410–369 919 CZK at 250 000 etc. (D1) | `benchmark.py` re-run (position fraction = exposure) | confirmed (identical) |
| 1200 | opus-5-5 | #4 (random) FSXE 405.402 / 352.524 / 579.146 / 503.605 EUR | [3] IBKR margin table | confirmed |
| 1200 | opus-5-5 | #5 (random) IBIE "generally will not issue margin calls", liquidation "immediately", "not binding" | [7] Customer Agreement 4750 PDF | confirmed |
| 1500 | opus-5-5 | #1 IBKR must "block trading in a PRIIP if a KID is not available"; "all EEA and UK clients" (D2, D4) | [1] IBKR KB page | confirmed |
| 1500 | opus-5-5 | #2 Eurex KID overview 2026/11/30 maps FSXE and FDXS long/short to EQUITY_INDEX_FUTURES (D2) | [2] Overview_en.csv | confirmed |
| 1500 | opus-5-5 | #3 KID names "retail clients", "extensive knowledge and/ or experience" (D2) | [3] Eurex KID PDF | confirmed |
| 1500 | opus-5-5 | #9 (random) FSXE EUR 1 per point, tick 0.5 = EUR 0.50, fee EUR 0.08; FDXS fee EUR 0.12 | [9] Eurex product page | confirmed |
| 1500 | opus-5-5 | #12 (random) "Financial Profile"; IBKR "does not disclose the eligibility requirements" | [12] IBKR Campus page | confirmed |
| 1800 | opus-5-5 | #3 "roughly 3.7 percent per annum has averaged close to zero since 2021"; 1,245 days (D1) | [2] Liberty Street Economics | confirmed |
| 1800 | opus-5-5 | #4 RSV dispersion "from 6.5 percent to 2.9 percent"; relationship "Has Broken Down" (D1) | [2] | confirmed |
| 1800 | opus-5-5 | #12 break-even 8.87 % = 7.0 bps per round trip (D1) | `benchmark.py` grid re-run | confirmed (identical) |
| 1800 | opus-5-5 | #9 (random) Databento trades `side` marks the aggressor (A / B / N) | [6] Databento docs | confirmed |
| 1800 | opus-5-5 | #1 (random) BtD 6.07 (2.95, 1.78) without costs, 4.04 (2.92, 1.10, beta 0.02) with; E-mini 8.95 | [1] SR 917 Table IX | confirmed |

## Issues found and fixes made

- **1100 row 3** (SPIVA): source blocked tonight; confidence lowered from high to medium (PROTOCOL
  7.3). The conclusion rests on rows 1 and 2 (confirmed). Review note.
- **1800 row 14**: `own` evidence marked high; set to low (cap). Review note.
- **1200 row 3**: IBKR EUR credit rate moved to 2.058 % (BM − 0.5 %); no effect. Review note.
- **Cross-run:** run 1200 shows that run 20261216T1800's "cash in a money-market ETF" variant
  credited the ETF rate to the whole account; at IBKR only the part above margin plus buffer can sit
  in the ETF, and cash in the commodities segment earns nothing. About 0.2 to 0.5 points a year too
  optimistic; corrected row added to BENCHMARK.md; no conclusion changes.
- Not fixed (minor): run 1500 uses the CNB rate 24.490 for 17 Dec, earlier runs 24.520; one FSXE
  contract 145 683 vs about 147 000 CZK. The start commit of this review came after the checks
  (PROTOCOL 3.3); noted above.

## Contradictions

- 16/1800 vs 17/1200 on the cash of a futures account: resolved in favour of 17/1200 (see above).
- The user's wish that the bot restarts after the 20 % stop vs the 20 % loss limit (run 0300): an
  automatic restart means the loss can exceed 20 %. Open, asked as **U-23**.
- U-19 (relative stop accepted, research chooses): run 0300 shows a flat 20 % relative stop kills
  most timing rules within 10 years. Research choice recorded in D6: absolute stop stays the hard
  limit, the relative check is a warning until a calibrated level exists (Q-145). Reported to the
  user as he asked.
- No other contradiction with INDEX.md or DECISIONS.md: every run points the same way as D1.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **DECISIONS.md:** D1 unchanged ("no active bot beats buy and hold for this user", medium), now
  also after a devil's-advocate run in the negative direction (leverage; survived, weakened) and the
  ad-hoc "who beats the market" run; D2 (Eurex micro futures confirmed for retail, CME open), D4
  (ETF cannot be margin, split cash), D6 (restart and relative-stop findings, proposal), D7 (§ 7
  risk low but not zero, bot rules) extended; new question **U-23** (restart vs strict 20 % limit).
  The user answers U-19 to U-22 had already been recorded on 2026-12-17 at 10:52 (commit a876964).
- **open-questions.md:** 19 Inbox lines processed: Q-143 to Q-159 new; the E-nano spread line
  merged into Q-108; the user-answer line applied to Q-128 (approved, schedule a slot). Answered
  Q-021, Q-041, Q-092, Q-126, Q-127, Q-129, Q-136. Lowered to P3: Q-054, Q-057, Q-130, Q-140.
  **Open P1: 2 (Q-143 final synthesis, Q-147 equity + trend overlay; was 2), P2: 17 (was 17).**
  P1 + P2 after review: 22 → 17 → 18 → 15 → 14 → 13 → 19 → 19; no growth today.
- **INDEX.md:** new conclusions in Platforms and fees (futures account cash), Markets and products
  (micro futures access), Strategies (leverage at equal risk, who beats the market, overnight rule
  dropped), Risk management (restart and relative stop), Regulation and taxes (§ 7 risk),
  Benchmark; three contradiction lines; coverage; runs table; last updated.
- **BENCHMARK.md:** four "Return over time" rows (equity-like bot with one restart, equity + 2x
  trend overlay, held future with split cash, overnight rule dropped). No parameter changed; § 7
  levy noted as a sensitivity (`--tax-rate 0.3781`), not a default.

## Pipeline health

- All six planned runs exist; start commits at 03:02, 06:05, 09:07, 12:11, 15:03 and 18:04 Prague,
  each `complete` after 5 to 11 minutes. One ad-hoc run (11:01, the user's question in the project
  chat). None failed, stuck or resumed; no `run/*` branches; no fallback pushes. Every run, the plan
  and this review used `claude-opus-5-5`.
- Non-run commits on behalf of the user: a876964 (10:52, answers U-19 to U-22), a68a9fb (11:08,
  parked idea I-1 in `ideas.md`).
- Run 1800 could not run its pre-registered free-data test (Stooq unreachable, Yahoo rate-limited
  and not licence-clean); logged in `trials.md` as registered, not run.
- Eighth day with no invented or misquoted figure in the spot checks; every own calculation
  reproduced exactly.

## End-of-research criteria

(1) D1 to D7 tentative with at least medium confidence for the core: met. (2) Every leading option
survived a devil's-advocate run: met (D1 again today in the negative direction). (3) Two days
without a change of leading option: met (D1 lean unchanged since 2026-12-15). (4) No open P1:
**not met** (Q-147 equity + trend overlay, Q-143 final synthesis). (5) Return-over-time rows: met.
Both P1 user requests of 2026-12-16 are answered. One lead is left; after it, a final synthesis and
the direction conversation with the user (U-13 a).

## Suggestions for the next plan

Devil's-advocate direction: today's target was a negative lean (leverage); tomorrow a **positive**
lean, for example "equity plus a trend overlay beats buy and hold for this user" (Q-147 itself can
be framed as that devil's-advocate run) or "IBKR Ireland is the right venue".

1. **Q-147 (P1, Strategies):** granular equity + trend overlay (4 to 8 micro futures, FSXE as the
   equity leg where needed, Eurex/CME only where the KID is confirmed), pre-registered, 2010 onward
   as hold-out, overlay taxed yearly and the ETF leg with the time test (Q-148), the 20 % stop with
   one restart (R2), IBKR cash split (run 1200). Every variant in `trials.md`.
2. **Q-128 + Q-146 (P2, Backtesting and data, user-approved U-21):** implement the futures cash
   model and the restart rules in `tools/benchmark.py` / `tools/backtest/`; needed by Q-147.
3. **Q-150 (P2, CZ regulation and taxes):** licence question for commodity futures; decides
   whether the overlay may hold gold and crude.
4. **Q-152 (P2, Platforms and fees):** IBIE segments and liquidation with an ETF in the account.
5. **Q-155 or Q-157 (P2, Strategies):** the slow small-trader leads from run 1100.
6. Infrastructure and Backtesting and data are due within the 3-day window (last 2026-12-16):
   Q-128 covers Backtesting; Q-141 or Q-140 (now P3) for Infrastructure if a slot remains.

If Q-147 fails, the following review should schedule Q-143 (final synthesis) and propose the
direction conversation; if it passes, the user is asked about leverage above 1x for that design.

## Weekly checkpoint

Not a Sunday; none.
