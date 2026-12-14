# Daily review 2026-12-14

- Run: 20261214T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5

Note: this session's first turn was cut off by an API error at about 21:09 Prague and was
resumed automatically at 22:00; all checks below were run in this session.

## Runs reviewed

All folders with `Status: complete`: the 2026-12-14 plan and its six research runs. Review
folders stay `complete`. No run was stuck `in progress`, no planned run is missing, no `run/*`
branch exists on origin.

| Run | Status given | Why |
|-----|--------------|-----|
| 20261214T0000_Daily-Plan | reviewed | all six slots ran as planned, ordered by the previous review's priority |
| 20261214T0300_DA-CZ-Tax-Setup-Holds | reviewed | 6/6 confirmed (law 2026 and 2027, GFŘ D-59, POHODA, own calculations reproduced); devil's advocate, D7 survives |
| 20261214T0600_DA-VWCE-Unhedged-Right-Instrument | reviewed | 6/6 confirmed (Vanguard factsheet and fee-cut page, Deutsche Börse XLM files re-downloaded, compare.py reproduced, ZDP § 8, § 16a); devil's advocate, D2 survives |
| 20261214T0900_Partial-Overlay-Robustness-Long-Samples | reviewed | 6 confirmed, 1 partly (#8 median); full backtest reproduced byte for byte; review note |
| 20261214T1200_DA-Validation-Ladder-Sound | reviewed | 6/6 confirmed; all three scripts reproduced; review note (U-15, demo); devil's advocate, D6 core survives |
| 20261214T1500_Trading212-Whole-Units-And-ReadOnly-Key | reviewed | 7/7 confirmed (Invest Terms, Pies and AutoInvest Terms, help centre JSON, OpenAPI bundle); review note (support answer) |
| 20261214T1800_Panic-Guard-Reentry-Rule | reviewed | 5/5 confirmed; simulation reproduced byte for byte; MIT DSpace PDFs re-opened |

Artefact check (all six research runs): the Pre-registration in each `Start:` commit (d1f1787,
3e502dc, ba847d7, 9f0df4e, c83ebf9, b8074f0) is identical to the current README section
(`git show`, blank lines ignored, 0 differing lines); each `data/search_log.md` contains marked
counter-evidence searches (2 to 10 lines each); each has `data/sources.md` and a Self-check
section. Confidences checked against the caps of PROTOCOL 4.3; no row exceeds its cap. No run was
set to `needs rework`.

## Verification log

Decision-relevant rows were chosen by judgement (claims that change the status or leading option
of D1 to D7). Random rows: `random.seed('<folder name>')`, then `random.sample(range(1, n+1), n)`
over the n Key findings rows, and the first two rows of that order not already checked. Orders:
0300 [12, 13, ...], 0600 [11, 15, ...], 0900 [15, 9, ...], 1200 [1, 12, ...], 1500 [5, 7, 1, ...]
(#5 was a decision row, so #7 and #1), 1800 [7, 4, ...]. Sources were re-opened live tonight
(curl + pdftotext; Zendesk JSON for the Trading 212 help centre; OpenAPI JSON; DSpace REST
bitstreams); own calculations were re-run on fresh downloads of the French, Shiller and Deutsche
Börse data with the runs' own scripts.

**Confirmed share: today 36 of 37 checked claims confirmed (97 %), 1 partly, 0 not confirmed,
0 source not accessible. In total (5 days): 157 of 163 confirmed (96 %), 5 partly, 1 source not
accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #1 § 4(1)(t) wording "úhrn ... nepřesáhne ... 100000 Kč", no carve-out for (u) (D7) | [1] zakonyprolidi.cz version 157 | confirmed |
| 0300 | opus-5-5 | #2 § 4 and § 10 identical in versions 157 and 158 (D7) | [1], [2] text diff | confirmed (both sections byte-identical after tag stripping) |
| 0300 | opus-5-5 | #5 D-59 "neposuzuje se okamžik nabytí", "nelze kombinovat" (D7) | [6] D-59 PDF | confirmed |
| 0300 | opus-5-5 | #6 POHODA "Do úhrnu příjmů se započítávají veškeré příjmy ..." (D7) | [7] | confirmed |
| 0300 | opus-5-5 | #12 (random) liquidation tax 604 CZK, 2 calendar years | `liquidation_split.py` re-run | confirmed (identical) |
| 0300 | opus-5-5 | #13 (random) 6.35 → 5.39 %, break-even 6.96 → 8.17 %, 1 989 → 2 334 bps | `benchmark.py` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #1 VWCE OCF 0.14 %, assets, 3 574 / 4 199 stocks (D2) | [1] Vanguard factsheet 31 Oct 2026 | confirmed |
| 0600 | opus-5-5 | #2 1 y 12.29 vs 12.21, 3 y 22.19 vs 22.19, 5 y 10.10 vs 10.10 (D2) | [1] | confirmed |
| 0600 | opus-5-5 | #3 OCF "from 0.19% to 0.14%" from 28 July 2026 (D2) | [2] Vanguard CH | confirmed |
| 0600 | opus-5-5 | #6 XLM means VWCE 2.74, WEBN 6.22 etc. (D2) | [6] ten monthly xlsx re-downloaded, `xlm.py` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #11 (random) Amundi −1 440 / −2 415 / +1 296 CZK vs VWCE | `compare.py` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #15 (random) § 8(1)(a) fund distributions, § 16a(1) 15 % | [15] zakonyprolidi.cz | confirmed |
| 0900 | opus-5-5 | #2 US P50 +2.11 points vs drawdown-matched mix (D1, U-10) | `long_sample_overlay.py` re-run | confirmed (whole output identical) |
| 0900 | opus-5-5 | #6 18 of 20 countries, 71.3 %, median +0.92 (D1) | same | confirmed |
| 0900 | opus-5-5 | #7 vol-matched 16 of 20, 59.9 %, +0.34 (D1) | same | confirmed |
| 0900 | opus-5-5 | #8 after 2009 11 of 20, median +0.28 (D1) | same | partly (11 of 20 correct; median of the 20 values is +0.20) |
| 0900 | opus-5-5 | #14 counter-evidence "highly overstated", "only marginally better" | [8], [9] RePEc abstracts | confirmed |
| 0900 | opus-5-5 | #15 (random) break-even 6.86 %, 1 853.5 bps | `benchmark.py` grid | confirmed |
| 0900 | opus-5-5 | #9 (random) Shiller P50 10.19 % vs BH 8.98 %, +3.16 | `long_sample_overlay.py` re-run | confirmed |
| 1200 | opus-5-5 | #4 vol-matched t +1.69, PSR 0.941, 0 of 22 t > 2 (D1, U-10) | `dsr_overlay.py` re-run | confirmed (identical) |
| 1200 | opus-5-5 | #5 DD-matched t +4.17, 12 of 22 t > 2 (D6) | same | confirmed |
| 1200 | opus-5-5 | #9 demo environment "without risking real funds"; Invest and ISA only (D6) | [7] docs.trading212.com | confirmed |
| 1200 | opus-5-5 | #11 no switch in 25.1 % to 32.8 % of 12-month windows (D6) | `switch_windows.py` re-run | confirmed (identical) |
| 1200 | opus-5-5 | #1 (random) "most important piece of information missing", "worthless", "planned in advance" | [1] DSR author's PDF | confirmed |
| 1200 | opus-5-5 | #12 (random) miss-rate bounds 86 % / 22 %, 8 events | `operator_power.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #2 "100.5 Tesla shares ... transfer 100" (D7, U-12) | [5] help centre JSON | confirmed |
| 1500 | opus-5-5 | #5 "If the funds are insufficient for a whole share, a fractional share will be purchased" (D4, U-12) | [2] Pies and AutoInvest Terms PDF | confirmed |
| 1500 | opus-5-5 | #9 read and write scopes; exports 403 "Missing Permissions" (D6) | [13] OpenAPI bundle | confirmed |
| 1500 | opus-5-5 | #11 "only read-only access (viewing account data)" (D6) | [12] help centre JSON | confirmed |
| 1500 | opus-5-5 | #7 (random) FX fee 0.15 %, commission and custody free | [11] help centre JSON | confirmed |
| 1500 | opus-5-5 | #1 (random) "less than one whole share" | [1] Invest Terms 11.12.2026 | confirmed |
| 1500 | opus-5-5 | #14 cash drag 0.02 to 0.15 points (U-12) | `whole_units_cash_drag.py` re-run | confirmed (identical) |
| 1800 | opus-5-5 | #1 median panic-sale costs by rule and threshold (D1) | `panic_guard.py` re-run | confirmed (identical) |
| 1800 | opus-5-5 | #3 clustered by sale year −0.11 / −0.82 / −1.03 / −4.47 / −7.67 | same | confirmed |
| 1800 | opus-5-5 | #5 30.9 % never return; 58.5 % within half a year | [5] Elkind et al. accepted manuscript | confirmed |
| 1800 | opus-5-5 | #7 (random) stopping premium negative under a random walk; +1.5 % return, −5 % volatility | [4] Kaminski and Lo manuscript | confirmed |
| 1800 | opus-5-5 | #4 (random) SMA re-entry median 7 months, max 22 to 33 | `panic_guard.txt` re-run | confirmed |

## Issues found and fixes made

- **Run 0900 #8:** median after 2009 is +0.20, not +0.28. Review note; no conclusion changes.
- **Runs 0900 and 1200 together:** the half overlay's advantage holds at matched worst drawdown
  but is not significant at matched volatility. Wording in DECISIONS.md and INDEX.md is
  "different protection at roughly similar cost" (review note in 0900). Moot after U-10 (a).
- **Run 1500:** two open items (how fractions become whole shares; export permission) were
  answered by Trading 212 support the same afternoon. Review note.
- **Run 1200 A3:** "demo optional" was written for the inform-only design; with the direction
  change and the support answer (automation permitted on demo) a demo stage is useful again for
  automated designs. Review note.
- **DECISIONS.md U-9 row** was malformed (answer merged into the question cell); fixed.
- **Trading 212 support reply** (correspondence file) contains a stray sentence that reads like
  an instruction to a drafting tool. Treated as data; it lowers the weight of the reply to
  medium, as the correspondence analysis already says.
- **Lengths:** all six runs exceed the 3 000-word soft limit (about 3 700 to 4 700 words by
  `wc -w` incl. tables) and give the required reason. Not fixed (trend continues).

## Contradictions

- 0900 vs 1200 on the half overlay: different matching, not a contradiction (see above).
- Run 20261212T0300 and INDEX ("one-click approval is inside the ban", ESMA 26 Feb 2026) vs
  Trading 212 support (per-order real-time approval permitted): **open**. The user is bound by
  Trading 212's contract and its own reading; ESMA binds the firm and could tighten it. Recorded
  in INDEX.md and D4 at medium confidence.
- 1500 vs support answer on fractions and export scope: resolved by the support answer.
- The direction change (bot for active trading) is not a contradiction of the research: the
  evidence for "no reachable active edge" stands at medium; the user asked the research to
  steelman active strategies, which is now P1.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **DECISIONS.md:** user constraints of 2026-12-14 recorded verbatim where useful (direction
  change: active bot that beats buy and hold in return; any market incl. crypto; test capital may
  be lost, real account not; other broker, bigger account or paid data acceptable after a concrete
  recommendation; autonomous preferred, check-and-approve acceptable; would not sell in a fall;
  own self-hosted server = own local device). Answers: **U-8** (Trading 212 written reply),
  **U-10 (a) buy and hold**, **U-11** (would not sell, would buy more), **U-12** (whole units by
  hand from one unit), **U-13 (a)** continue for now and agree the direction later; U-9 closed.
  New **U-14** (other securities sales incl. DIP near 100 000 CZK a year?) and **U-15** (monthly
  drill message; answered yes the same day). D1 restated (passive part = buy and hold, no bot
  needed; active part reopened). D2, D6, D7 survived devil's-advocate runs. D3 challenge
  scheduled. D4 widened by the support answer. D5 to be re-examined.
- **open-questions.md:** 21 Inbox lines processed: Q-087 to Q-104 new (5 P1 from the user's
  direction change and intraday request, 2 P2, 11 P3); answered Q-045, Q-055, Q-063, Q-068,
  Q-074, Q-075, Q-077, Q-079; Q-013 merged into Q-087; Q-072, Q-073, Q-076, Q-078, Q-085, Q-086
  parked or lowered to P3. **Open P1: 5 (was 0); P2: 9 (was 15).** P1 + P2 after review:
  22 → 17 → 18 → 15 → 14; no 3-day growth, but the P1 count rose because the user changed
  direction.
- **INDEX.md:** new conclusions (VWCE survives, half-overlay robustness and significance, panic
  guard, validation-ladder amendments, Trading 212 whole units and key scopes, tax devil's
  advocate, Trading 212 support answer), contradictions, coverage, runs table, last updated.
- **BENCHMARK.md:** no change. VWCE's OCF of 0.14 % is confirmed as the post-cut fee since
  28 July 2026 (run 0600); the tool already uses 0.14 %. No new return-over-time row (runs 0900
  and 1800 did not change the estimates; the overlay rows stay for reference).

## Pipeline health

- All six research runs planned for 2026-12-14 exist; start commits at 03:01, 06:08, 09:06,
  12:09, 15:03 and 18:05 Prague; each finished `complete` after 6 to 14 minutes. None failed,
  stuck or resumed; no `run/*` branches; no fallback pushes. Every run, the plan and this review
  used `claude-opus-5-5`.
- An ad-hoc run `20261214T1630_DA-Intraday-Algo-Steelman` was started at 16:31 from the project
  chat and dropped one minute later at the user's request (research in standard slots instead);
  its folder was removed and the topic became P1 Q-087. Not a failure.
- Two non-run commits from the project chat: the Trading 212 support answer archived in
  `correspondence/` (new folder) and Inbox lines with the user's direction change.
- This review made its `Start:` commit (055c19f) before the work. The session was interrupted by
  an API error and resumed one hour later.
- Fifth day with no invented or misquoted figure in the spot checks; every own calculation
  reproduced exactly.

## End-of-research criteria

(1) D1 to D7 tentative with at least medium confidence for the core: met. (2) Every leading option
survived a devil's-advocate run: **met today** (D2, D6, D7). (3) Two days without a change of
leading option: not met (D1 and D4 changed today). (4) No open P1: **not met** (5 new P1 after the
direction change). The user chose to continue (U-13 a) and wants to agree the direction later.

## Suggestions for the next plan

The user changed direction: the bot is meant for active trading that beats buy and hold in
return. Schedule the five new P1 questions first. Devil's-advocate direction: today's targets were
positive leans (D2, D6, D7); tomorrow a **negative** lean, which Q-087 is exactly ("intraday is
not viable"). Infrastructure was last covered on 2026-12-13 and is due by 2026-12-16.

1. **Q-087 (P1, Strategies, devil's advocate against "intraday is not viable")**: skill vs noise
   in persistent day-trader profits; steelman intraday momentum, opening-range breakout,
   overnight/intraday split, micro futures; thresholds that would have to change.
2. **Q-088 (P1, Strategies)**: rank active strategy families by post-publication, net-of-cost
   evidence of beating buy and hold in return; return-over-time row each.
3. **Q-089 (P1, Markets and products)**: crypto edges at MiCA venues after Czech tax.
4. **Q-090 (P1, Platforms and fees)**: brokers and exchanges for fully autonomous API trading of
   futures, options, ETFs and crypto for a Czech natural person; costs per family.
5. **Q-091 (P1, Risk management)**: minimum account size per strategy and parallel small tests;
   recommended test and scaled size for the user to confirm.
6. **CZ taxes of active strategies (reopen Q-036, Q-037; Q-094)**: futures, options, CFDs and
   crypto swaps for a natural person, loss offsetting, the 100 000 CZK limit with active turnover,
   DIP sales. Or, if the plan prefers a pillar rotation, Q-092 (kill switches) in Risk management.

Once the five P1 runs are reviewed, the review should prepare the "agree on the direction"
conversation the user asked for in U-13.
