# Daily review 2026-12-18

- Run: 20261218T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5
- Note: the scheduled session was cut off once by an API error before any work was committed; this
  attempt started at 21:11 Prague (start commit 537f9d6) and did the whole review.

## Runs reviewed

All folders with `Status: complete`: the 2026-12-18 plan and its six research runs. Review folders
stay `complete`. No run was stuck `in progress`, no planned run is missing, no `run/*` branch
exists on origin (`git ls-remote`, about 21:15).

| Run | Status given | Why |
|-----|--------------|-----|
| 20261218T0000_Daily-Plan | reviewed | all six slots ran as planned, in the planned order of dependence; devil's-advocate direction alternated correctly (positive lean, Q-147); Infrastructure flagged as due on 2026-12-19 |
| 20261218T0300_Futures-Cash-Restart-Split-Tax-Tools | reviewed | 2 confirmed, 2 partly (IBKR benchmark-linked rates moved since the morning); `reproject.py` identical; 46 tests and `--selftest` pass; review note |
| 20261218T0600_Commodity-Futures-Licence-CZ | reviewed | 4 confirmed, 1 source not accessible (row 11, lowered to low); review note |
| 20261218T0900_Free-Continuous-Futures-Data-Overlay | reviewed | 4/4 confirmed (EIA table, Ken French terms, ECB reuse policy, Hurst et al.) |
| 20261218T1200_Micro-Futures-Financing-Spread | reviewed | 4/4 confirmed; both Eurex files re-downloaded with identical sha256; `trf_spreads.py` and `overlay_drag.py` identical |
| 20261218T1500_DA-Equity-Plus-Trend-Overlay | reviewed | 7/7 confirmed; `overlay_test.py` reproduced on freshly fetched data (only the DSR moves with the larger trial count); `after_tax.py` identical; review note on the US bond leg |
| 20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold | reviewed | 4/4 confirmed; Ken French inputs re-downloaded with identical sha256, `tilt_test.py` and the momentum grid identical |

Artefact check (all six research runs): the Pre-registration in each `Start:` commit (ee0ce22,
9a8eebd, 115a514, f28f020, c88caa3, 9664dcd) is identical to the current README section (`git
show`, blank lines ignored); each `data/search_log.md` has marked counter-evidence searches (3 to 5
matching lines each); each has `data/sources.md` and a Self-check section. Confidences are within
the caps of PROTOCOL 4.3 (1200 rows 3 and 4 are `own` at medium, allowed because they only
recompute primary Eurex data). No run set to `needs rework`. All six runs exceed the 3 000-word
soft limit and say why in the header; not fixed (cosmetic). Nine trials were added to `trials.md`
today, append-only.

## Verification log

Decision-relevant rows were chosen by judgement (claims that change the status or leading option of
D1 to D7). Random rows: `random.seed('<folder name>')`, then `random.sample(range(1, n+1), n)` over
the n Key findings rows, first two not already checked. Orders: 0300 [6, 2, 13, ...], 0600 [11, 1,
14, ...] (#1 decision, so #11 and #14), 0900 [9, 10, 6, ...] (#9 decision, so #10 and #6), 1200
[13, 1, ...], 1500 [1, 2, 9, 11, ...] (#1, #2 decision, so #9 and #11), 1800 [3, 13, ...]. Sources
re-opened live tonight (curl + pdftotext, raw HTML, headless Chromium for IBKR's rate table); own
calculations re-run with the runs' scripts on freshly downloaded inputs (Eurex and Ken French
files with sha256 identical to the runs' `inputs.sha256`; the futures-overlay cache re-fetched with
`futures_data.py fetch`, where only daily-updated series differ from the morning manifest).

**Confirmed share: today 25 of 28 checked claims confirmed (89 %), 2 partly, 1 source not
accessible, 0 not confirmed. In total (9 days): 282 of 296 confirmed (95 %), 11 partly, 3 source
not accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #1 EUR "0 ≤ 10,000 0%", "> 10,000 2.058% (BM - 0.5%)", NAV-proportional below USD 100 000, no interest on commodities-segment cash (D4, D1) | [1] IBKR Ireland rate page | partly (all text confirmed; EUR now 2.111 %) |
| 0300 | opus-5-5 | #13 split account at 500 000 CZK 846 937 / 870 519 / 932 447 vs 966 791 CZK; break-even +1.93 (D1) | `reproject.py` re-run | confirmed (identical) |
| 0300 | opus-5-5 | #6 (random) "the holder of the future receives interest on its equivalent cash position" | [7] Montréal Exchange SXF guide | confirmed |
| 0300 | opus-5-5 | #2 (random) CZK 0 % up to 250 000, "1.876% (BM - 2%)" above | [1] | partly (structure confirmed; now 1.908 %) |
| 0600 | opus-5-5 | #1 investment services "poskytované podnikatelsky" (D7) | [1] zakonyprolidi ZPKT | confirmed |
| 0600 | opus-5-5 | #4 § 4b(1)(d) "s investičními nástroji jinými než komoditními deriváty" (D7, D2) | [1] | confirmed |
| 0600 | opus-5-5 | #9 CNB 2009: "v rámci správy vlastního majetku ... naplní znaky podnikání"; "časová arbitráž" (D7) | [7] Věstník 12/2009 PDF | confirmed |
| 0600 | opus-5-5 | #11 (random) NSS 9 Afs 42/2013 para 77 | [9] DirectCase | source not accessible (quota) |
| 0600 | opus-5-5 | #14 (random) MiFID II "výjimky výrazně zúžil" | [6] MF explanatory report 2017 | confirmed |
| 0900 | opus-5-5 | #2 EIA contract 1 "1983-2024", contract 2 "1985-2024" (D6) | [3] EIA NYMEX futures table | confirmed |
| 0900 | opus-5-5 | #9 Ken French "We do not allow redistribution of the data in any form" (D6) | [17] data library page | confirmed |
| 0900 | opus-5-5 | #10 (random) "cash index returns financed at local short-term interest rates"; roll costs "not accounted for in our simulations" | [12] Hurst et al. (third-party copy) | confirmed |
| 0900 | opus-5-5 | #6 (random) ESCB statistics "may be reused free of charge on the condition that the source is quoted" | [7] ECB reuse policy | confirmed |
| 1200 | opus-5-5 | #2 TESX Mar27 53.0, Jun27 97.0, Dec27 79.0; TXXP Mar27 59.5; TMWO Dec27 40.0 at 4.180 %; €STR 2.443 (D1) | [2] TRF_PARAM_COMPL_20261217.csv | confirmed |
| 1200 | opus-5-5 | #3 yearly front-contract spread means 2017–2026 (D1) | `trf_spreads.py` on [1] (sha256 identical) | confirmed (identical) |
| 1200 | opus-5-5 | #13 (random) drag 0.21 / 0.53 / 0.65 points; zero crossing 0.92 % | `overlay_drag.py` re-run | confirmed (identical) |
| 1200 | opus-5-5 | #1 (random) "This spread represents the additional rate required by the seller over €STR until expiry" | [3] Eurex presentation PDF | confirmed |
| 1500 | opus-5-5 | #1 V1 +9.27 in-sample, +1.81 hold-out (t = 0.78), +0.20 from 2016, +3.52 from 2022 (D1) | `overlay_test.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #2 break-even +1.75 / +1.90 / +2.07, 1x +0.95 (D1) | `after_tax.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #3 −20.2 % to +2.0 %, 2 of 7 windows, 960 862 CZK (D1) | same | confirmed (identical) |
| 1500 | opus-5-5 | #4 stops 2011-09, 2016-01, CAGR 5.27 % vs 12.12 % (D1, D6) | `overlay_test.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #13 MBUN "€ 25,000 nominal value"; Eurex micro suite equity index only (D2) | [8] Euronext spec, [9] Eurex micro page | confirmed |
| 1500 | opus-5-5 | #9 (random) "reveal little evidence of TSM, both in- and out-of-sample"; "virtually the same" | [4] RePEc abstract | confirmed |
| 1500 | opus-5-5 | #11 (random) Sharpe "increases until approximately 50 markets have been added" | [6] Graham research note | confirmed |
| 1800 | opus-5-5 | #2 V3 9.29 % vs 10.79 %, −1.36 points, 37 of 143 windows (D1) | `tilt_test.py` re-run (sha256 identical) | confirmed (identical) |
| 1800 | opus-5-5 | #5 calendar returns "4.0 13.0 -18.2 26.9 -3.5 28.3 -14.3 16.2 5.2 25.3"; 10-year net 8.87 %, index 8.91 % (D1) | [5] PRIIPs file, [6] factsheet | confirmed |
| 1800 | opus-5-5 | #3 (random) V3 vs Europe +1.81 (t = 1.30), V1 +0.85, Europe 7.33 % vs 10.79 % | `tilt_test.py` re-run | confirmed (identical) |
| 1800 | opus-5-5 | #13 (random) momentum break-even 9.55 % / 11.05 % (10.08 % / 11.58 % at 20 % vol) | `benchmark.py --grid` re-run | confirmed (identical) |

## Issues found and fixes made

- **0600 row 11** (NSS passage): not accessible tonight; confidence lowered from medium to low
  (PROTOCOL 7.3). The conclusion rests on the law texts and the CNB communication, all confirmed.
  Review note.
- **0300 rows 1 and 2:** IBKR's benchmark-linked rates moved (EUR 2.058 → 2.111 %, CZK 1.876 →
  1.908 %); no effect. Review note.
- **1500 row 13:** the claim "no contract small enough was found" holds for the Bund leg; the US
  10-year leg might be buildable with CME Micro 10-Year Yield futures (not accessible to the run
  or to this review). The verdict does not depend on it. Review note, Q-169.
- **1500 DSR:** with today's 53 trials (instead of 46) the hold-out DSR is 0.057 / 0.435 instead of
  0.064 / 0.444; not significant either way. Recorded in the review note.
- Not fixed (minor): the plan and runs label the 1200 run's pillar "Platforms and fees" though it
  is mostly market-structure evidence; coverage counted as planned.

## Contradictions

- [17/0600] judged equity plus a 2x trend overlay on an all-futures tax model with the financing
  spread on all trend notional; [18/0300] and [18/1200] show that the buildable design is a split
  account (ETF leg tax-exempt after 3 years, spread only on net long equity futures, margin cash
  earning about nothing). Resolved in favour of the split model; it changes the break-even (about
  +1.9 points a year) but not the verdict. Listed in INDEX.md.
- The user's restart rule (U-23) versus the return goal: in [18/1500] the 20 % stop with one
  restart left both buy and hold and the overlay account flat from 2016 (about 5.3 % to 5.5 % a
  year against 12.1 % unstopped). Not a contradiction between runs, but a tension the final
  synthesis must put to the user (Q-168).
- No contradiction with INDEX.md or DECISIONS.md otherwise: every run points the same way as D1.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **DECISIONS.md:** D1 unchanged ("no active bot beats buy and hold for this user", medium), now
  with the last P1 lead (Q-147) closed by a devil's-advocate run in the positive direction (formally
  survives weakened, beats buy and hold in no buildable form) and the European small-cap tilt
  (Q-155) answered "no"; D2 (bond-futures sizes, commodity licence), D4 (IBKR cash rule re-checked
  and in the tools), D6 (restart rule R2-1 measured, free-data tooling), D7 (commodity-futures
  licence) extended. No new user question; no user answer arrived today.
- **open-questions.md:** 13 Inbox lines processed: Q-160 to Q-171 new (Q-168 P2, the rest P3); the
  synthetic-futures validation line merged into Q-138. Answered Q-128, Q-146, Q-147, Q-148, Q-149,
  Q-150, Q-155. **Open P1: 1 (Q-143 final synthesis; was 2), P2: 14 (was 17).** P1 + P2 after
  review: 22 → 17 → 18 → 15 → 14 → 13 → 19 → 19 → 15; falling.
- **INDEX.md:** new conclusions in Platforms and fees (financing spread, IBKR cash rule in the
  tools), Markets and products (bond-futures sizes), Strategies (Q-147 overlay, Q-155 tilt), Risk
  management (restart rule R2-1), Backtesting and data (free futures data, split-tax helper),
  Regulation and taxes (commodity-futures licence), Benchmark; two contradiction lines; coverage;
  runs table; last updated.
- **BENCHMARK.md:** two "Return over time" rows (equity plus 5-market trend overlay as a split
  account; European small and mid cap tilt and small-cap momentum). No parameter value changed; the
  `benchmark.py` fix by run 0300 (0 round trips with a zero exemption) noted.

## Pipeline health

- All six planned runs exist; start commits at 03:03, 06:03, 09:07, 12:10, 15:06 and 18:04 Prague,
  each `complete` after 8 to 30 minutes. None failed, stuck or resumed; no `run/*` branches; no
  fallback pushes. Every run, the plan and this review used `claude-opus-5-5`.
- The day worked as a pipeline as planned: 03:00, 06:00, 09:00 and 12:00 built the tools, the
  legal answer, the data and the cost input that 15:00 used, each marked as unreviewed input.
- This review was interrupted once by an API error before its first commit and restarted at 21:11.
- Ninth day with no invented or misquoted figure in the spot checks; every own calculation
  reproduced exactly (apart from the DSR, which depends on the growing trial register).

## End-of-research criteria

(1) D1 to D7 tentative with at least medium confidence for the core: met. (2) Every leading option
survived a devil's-advocate run: met (D1 again today in the positive direction). (3) Two days
without a change of leading option: met (D1 lean unchanged since 2026-12-15). (4) No open P1:
**not met, one left** (Q-143, the final synthesis, which is a writing task and no longer waits on
any research). (5) Return-over-time rows: met. After Q-143 the criteria are met; Sunday's
checkpoint (2026-12-20) should then recommend ending the research phase and agreeing the direction
with the user (U-13 a).

## Suggestions for the next plan

Devil's-advocate direction: today attacked a positive lean (overlay); tomorrow a **negative** lean,
for example "no active bot beats buy and hold for this user" as stated in D1 (steelman the best
remaining candidate: small-cap momentum Q-170, or a low-correlation complement), or "the user's
20 % stop should stay absolute".

1. **Q-143 (P1, Strategies): final synthesis.** One run that reads all reviewed runs and writes the
   answer for the user: is there any design that beats buy and hold in return after costs and
   Czech tax at 250 000 to 1 000 000 CZK; if not, what the best use of a bot is (learning,
   low-correlation complement, automated passive), with the Return-over-time table. Include Q-168
   (which stop for an ETF core) as a proposal for the user.
2. **Devil's advocate against D1 (negative lean):** the strongest case that some reachable design
   beats buy and hold (for example small-cap momentum with measured spreads, Q-170/Q-171, or the
   overlay with real per-market margins, Q-162). Target and verdict stated in advance.
3. **Infrastructure is due** (last covered 2026-12-16; 3-day rule): Q-141 or Q-140, or a concrete
   architecture for whatever the synthesis recommends.
4. **Q-168 (P2, Risk management)** if not folded into Q-143: stop design for an ETF-based core.
5. **Q-152 / Q-154 (P2, Platforms and fees, Markets and products):** IBIE segments and CME micro
   access, only if the synthesis keeps futures in any design.
6. Consider fewer slots: with one P1 left and P1 + P2 falling, three slots a day would be enough
   until the user decides the direction.

## Weekly checkpoint

Not a Sunday; none.
