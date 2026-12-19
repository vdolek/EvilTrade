# Daily review 2026-12-19

- Run: 20261219T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5
- Note: the start commit (a2faf4c) was pushed after the verification work had begun, not before
  it (PROTOCOL 3.3); no other session held the slot, so nothing was lost.

## Runs reviewed

All folders with `Status: complete`: the 2026-12-19 plan and its six research runs. Review folders
stay `complete`. No run was stuck `in progress`, no planned run is missing, no `run/*` branch
exists on origin (`git branch -r`, about 21:06).

| Run | Status given | Why |
|-----|--------------|-----|
| 20261219T0000_Daily-Plan | reviewed | all six slots ran as planned and in the planned dependency order; devil's-advocate direction alternated correctly (negative lean of D1); Infrastructure covered as due |
| 20261219T0300_Stop-Form-Absolute-vs-Relative | reviewed | 3/3 confirmed; `stop_forms.py` reproduced identically on freshly downloaded French data (sha256 identical) |
| 20261219T0600_DA-Small-Cap-Momentum-Beats-BH | reviewed | 6/6 confirmed; `m1_test.py` and `cost_scenarios.sh` identical; review note on the DSR convention |
| 20261219T0900_Bot-Operational-Core-Build-or-Defer | reviewed | 4/4 confirmed (IBKR paper page, FCA review, Trading 212 API docs) |
| 20261219T1200_Honest-DSR-Trial-Variance | reviewed | 3/3 confirmed; `honest_dsr.py` reproduces every DSR value (only the register counts moved by later rows of today); 51 tests in `tools/backtest/` pass |
| 20261219T1500_Graduated-Drawdown-Control | reviewed | 3/3 confirmed; `graduated.py` identical on fresh inputs (sha256 identical) |
| 20261219T1800_Final-Synthesis-Direction | reviewed | 4/4 confirmed; `calc.sh` and `blend.py` identical |

Artefact check (all six research runs): the Pre-registration in each `Start:` commit (878447b,
02d8695, 9ea4137, 61f1ed1, 838bb6e, dc44f30) is identical to the current README section (`git
show`, blank lines ignored); each `data/search_log.md` has marked counter-evidence searches (2 to 4
matching lines each); each has `data/sources.md` and a Self-check section. Confidences are within
the caps of PROTOCOL 4.3. No run set to `needs rework`. All six runs exceed the 3 000-word soft
limit (3 479 to 5 151 words) and say why in the header; not fixed (cosmetic). Four trials were
appended to `trials.md` today, append-only.

## Verification log

Decision-relevant rows were chosen by judgement (claims that change the status or leading option of
D1 to D7). Random rows: `random.seed('<folder name>')`, then `random.sample(range(1, n+1), n)` over
the n Key findings rows, first two not already checked. Orders: 0300 [6, 1, ...], 0600 [10, 8, ...],
0900 [8, 2, 5, ...] (#2 decision, so #8 and #5), 1200 [2, 5, ...], 1500 [5, 9, ...], 1800 [14, 5,
...]. Sources re-opened live tonight (curl + pdftotext or raw HTML); own calculations re-run with
the runs' scripts on freshly downloaded Kenneth French, MSCI and ECB inputs (sha256 identical to the
runs' records).

**Confirmed share: today 23 of 23 checked claims confirmed (100 %). In total (10 days): 305 of 319
confirmed (96 %), 11 partly, 3 source not accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #5 ETF core with R2-1: median 0.831 / 0.500 / 0.713 of buy and hold, stop in 97.7 / 100 / 97.8 % of windows; relative stop never fires (D6) | `stop_forms.py` re-run | confirmed (identical) |
| 0300 | opus-5-5 | #6 (random) calibrated relative kill fired in 16.1 % of US in-sample windows, medians 0.843 / 0.673 / 0.995 | same | confirmed (identical) |
| 0300 | opus-5-5 | #1 (random) K1 thresholds 7.0 / 16.5 / 25.5 / 33.5 / 41.0 / 47.5 % | same | confirmed (identical) |
| 0600 | opus-5-5 | #1 M1 hold-out 14.12 % vs 10.79 %, +2.96 points, t = 1.29 (D1) | `m1_test.py` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #2 +0.87 since 2017, +0.26 since 2020 (D1) | same | confirmed (identical) |
| 0600 | opus-5-5 | #11 break-even 9.77 % / 8.67 % at 1 000 000 CZK (D1) | `cost_scenarios.sh` re-run | confirmed (identical) |
| 0600 | opus-5-5 | #4 STOXX 600 small caps quoted spread 9.43 bps, impact 6.69 bps (D1) | [S2] arXiv 2003.10353v2 Table 6 | confirmed |
| 0600 | opus-5-5 | #10 (random) "half of momentum profits"; "no reliable relation with size" | [S11] AQR abstract | confirmed |
| 0600 | opus-5-5 | #8 (random) momentum 10/20 buy/hold: 1.20, TO 18.8 (vs 1.33, 34.5) | [S7] Novy-Marx & Velikov Tables 3, 6 | confirmed |
| 0900 | opus-5-5 | #1 paper account "will not be opened until your account has been funded"; "Only existing clients" (D6) | [1] IBKR guide | confirmed |
| 0900 | opus-5-5 | #2 "Fills are simulated from the top of the book"; stops "always simulated"; remainder rejected (D6) | [1] | confirmed |
| 0900 | opus-5-5 | #8 (random) deployment procedures "critical", Knight Capital; "operational efficiency" poor practice | [8] FCA 2018 | confirmed |
| 0900 | opus-5-5 | #5 (random) API "in beta"; "only in the primary account currency"; "Multi-currency accounts are not currently supported" | [4] Trading 212 docs | confirmed |
| 1200 | opus-5-5 | #10 DSR V4 0.656, M1 0.491, L4 0.270, OV1 0.194; max 0.742 (D1) | `honest_dsr.py` re-run | confirmed (identical values) |
| 1200 | opus-5-5 | #2 (random) interpolated N, eq. (9), Appendix A.3; "number of effectively uncorrelated trials" | [1] DSR paper, [7] RePEc abstract | confirmed |
| 1200 | opus-5-5 | #5 (random) haircut "almost always more than and sometimes much larger than 50%" | [4] Harvey & Liu | confirmed |
| 1500 | opus-5-5 | #1 medians R2-1 / G3 / G5 / G5-1 / G10-1, none ≥ 0.90 in all four (D6) | `graduated.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #5 (random) 2016–2026 CAGR 14.75 / 3.92 / 7.46 / 6.29 / 9.15 / 10.65 % | same | confirmed (identical) |
| 1500 | opus-5-5 | #9 (random) "impossible to escape it"; "contact the client or the board"; "higher average risk aversion"; "daily allocation updates are sufficient" | [6] Nystrup et al. | confirmed |
| 1800 | opus-5-5 | #9 9.77 % gross, 325.6 bps per round trip (D1) | `calc.sh` re-run | confirmed (identical) |
| 1800 | opus-5-5 | #10 −187 063 / −124 196 / −91 699 CZK; 10.5 % ahead only from 500 000 CZK (D1) | same | confirmed (identical) |
| 1800 | opus-5-5 | #14 (random) DSR 0.66 / 0.49 / 0.27 / 0.19, max 0.74 | run 1200 output | confirmed |
| 1800 | opus-5-5 | #5 (random) TSMOM positive in 8 of 10 stress periods; 1987; "losing up to 25%" | [5] Hurst, Ooi, Pedersen 2017 | confirmed |

## Issues found and fixes made

- **DSR figures in INDEX.md** were on four different conventions (run 1200, #12). The review
  adopted the run's convention (Q-178) and replaced the overlay "≤ 0.44" and small-cap momentum
  "0.36" with 0.19 and 0.66 (Q-180). Review note in run 0600 (its 0.21 is 0.49 under the convention).
- No wrong number, bad source or outdated fee found. `harness.trial_count()` now returns 55
  because run 1500 added a descriptive row; run 1200 already showed it over-counts; replacing it is
  part of Q-178 (new runs should use `dsr_honest.classify_register()`).
- Not fixed (minor): the start commit of this review came after the checks began.

## Contradictions

- DSR conventions: resolved in favour of run 1200 (see above), listed in INDEX.md.
- **Stop on an ETF core:** the user's rule (20 % from the account's peak stops trading, one
  restart, U-23) versus runs 0300 and 1500 (on an ETF core the stop keeps a median 50 % to 83 % of
  buy and hold in USD samples, while the user said he would not sell his own ETF in a crash, U-11).
  Not decided here: asked as U-25, relevant only if the user picks B or C. Caveat raised by run 1500:
  on MSCI ACWI net in CZK the stop barely fired (median 0.999, never since 2010), so stop costs quoted
  in USD overstate the cost for a CZK investor in recent years (Q-181, P2).
- No contradiction with D1: every run points the same way.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **DECISIONS.md:** D1 unchanged ("no active bot beats buy and hold for this user", medium), now with
  the final synthesis and a devil's-advocate run in the negative direction (survives, weakened); the
  status stays `tentative` until the user chooses a direction. D3 and D5 confirmed by the synthesis.
  D6 extended (stop form, graduated control rejected, DSR convention, thin operational slice). New
  questions **U-24** (direction A / B / C) and **U-25** (stop only on active capital). No user answer
  arrived today.
- **open-questions.md:** 13 Inbox lines processed: Q-172 to Q-184 (Q-181 and Q-183 P2, the rest P3;
  Q-178 and Q-180 done by this review). Answered Q-117, Q-137, Q-141, Q-143, Q-144, Q-145, Q-168,
  Q-170, Q-171. **Open P1: 0 (was 1), P2: 11 (was 14).** P1 + P2 after review: 22 → 17 → 18 → 15 →
  14 → 13 → 19 → 19 → 15 → 11; falling.
- **INDEX.md:** new conclusions in Strategies (final synthesis; small/mid cap momentum with measured
  costs), Risk management (stop form; graduated control), Backtesting and data (honest DSR),
  Infrastructure (operational core), Benchmark; DSR figures replaced; two contradiction lines;
  coverage; runs table; last updated.
- **BENCHMARK.md:** two "Return over time" rows (capped 80/20 momentum experiment; ETF core under the
  20 % stop with one restart). No parameter value changed.

## Pipeline health

- All six planned runs exist; start commits at 03:02, 06:03, 09:07, 12:11, 15:04 and 18:03 Prague,
  each `complete`. None failed, stuck or resumed; no `run/*` branches; no fallback pushes. Every run,
  the plan and this review used `claude-opus-5-5`.
- The day worked as the planned pipeline: 03:00 to 15:00 supplied inputs that 18:00 used, each
  marked as unreviewed input; the synthesis did not wait for any slot.
- Tenth day with no invented or misquoted figure in the spot checks; every own calculation
  reproduced exactly.

## End-of-research criteria

(1) D1 to D7 tentative with at least medium confidence for the core: met. (2) Every leading option
survived a devil's-advocate run: met (D1 again today in the negative direction). (3) Two days
without a change of leading option: met (D1 lean unchanged since 2026-12-15). (4) No open P1:
**met** (Q-143 answered today). (5) Return-over-time rows: met. **All five criteria are met.**
Sunday's checkpoint (2026-12-20) should recommend ending the research phase and put U-24 to the user.

## Suggestions for the next plan

The research is waiting for the user's direction (U-24). Until he answers, fewer slots are enough.

1. **Reduce to about three slots a day** (or pause research slots) until U-24 is answered; the
   value of information of any further run is low while D1 is stable and no P1 is open.
2. **Devil's advocate, positive lean** (alternation: today attacked a negative lean): e.g. against
   "no automatic stop on an ETF core" (target from runs 0300 / 1500), tested in CZK on ACWI (Q-181).
3. **Markets and products is due** (last 2026-12-17; 3-day rule): Q-154 only if futures stay in a
   design, otherwise a direction-neutral question such as Q-176 (Trading 212 API FX cost) for
   direction B.
4. If the user picks **B**: Q-183 (forward paper-test protocol), Q-177 (thin slice into
   `tools/bot/`), Q-179 (fresh out-of-sample data). If **A**: Q-184 (yearly re-open triggers) and a
   short closing document. If **C**: Q-175 (momentum decay since 2017) and Q-179.

## Weekly checkpoint

Not a Sunday; none. Tomorrow's review (2026-12-20) writes it.
