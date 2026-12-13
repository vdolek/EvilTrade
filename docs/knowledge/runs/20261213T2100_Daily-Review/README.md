# Daily review 2026-12-13

- Run: 20261213T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5

## Runs reviewed

All folders with `Status: complete`: the 2026-12-13 plan and its six research runs. Review
folders (20261210T2100 to 20261212T2100 and this one) are not themselves reviewed and stay
`complete`. No run was stuck `in progress`, no planned run is missing, no `run/*` branch exists
on origin.

| Run | Status given | Why |
|-----|--------------|-----|
| 20261213T0000_Daily-Plan | reviewed | all six slots ran as planned, on the topics the 2026-12-12 review proposed |
| 20261213T0300_Partial-Overlay-vs-Static-Mix | reviewed | 6/6 confirmed; all six output files reproduced byte for byte; review note (safe part = broker cash at Trading 212) |
| 20261213T0600_DA-Long-Only-ETF-Rotation-Edge | reviewed | 4 confirmed, 1 partly (#13 wording); backtest reproduced; review note; devil's advocate, the D5/D1 lean survives |
| 20261213T0900_Fractional-ETF-Holdings-CZ-Tax | reviewed | 7/7 confirmed (law, Trading 212, IBKR, Revolut terms) |
| 20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking | reviewed | 5/5 confirmed; backtest reproduced |
| 20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX | reviewed | 6/6 confirmed; all four scripts reproduced |
| 20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards | reviewed | 6/6 confirmed; all four outputs reproduced |

Artefact check (all six research runs): the Pre-registration in each `Start:` commit (e4b8c79,
c4255bf, 0c57e8d, e648d8b, b5e4b6c, c6a9ed1) is identical to the current README section
(`git show`, blank lines ignored, 0 differing lines); each `data/search_log.md` contains marked
counter-evidence searches (3 to 5 lines each); each has `data/sources.md` and a Self-check
section. Confidences checked against the caps of PROTOCOL 4.3; no row exceeds its cap. Source
note: run 0900 row #16 rests on warengo.com (a named-author Czech personal-finance news article),
used correctly as `secondary` at low confidence; it supports no decision on its own. No run was
set to `needs rework`.

## Verification log

Decision-relevant rows were chosen by judgement (every claim that changes the status or leading
option of D1 to D7). Random rows: `random.seed('<folder name>')`, then
`random.sample(range(1, n+1), n)` over the n Key findings rows, and the first two rows of that
order not already checked. Orders: 0300 [6, 8, 9, ...], 0600 [9, 4, 13, ...], 0900 [6, 14, ...],
1200 [5, 15, ...], 1500 [14, 10, ...], 1800 [3, 14, 1, 6, 13]. In 0600, 1500 and 1800 the first
random rows coincided with decision rows, so the next rows were taken (0600 #13; 1800 #14, #13).
Sources were re-opened live tonight (curl + pdftotext; Zendesk JSON for the Trading 212 help
centre); every own backtest was re-run on a fresh download of the MSCI, ECB, Eurostat and FRED
data with the run's own scripts, and all outputs matched byte for byte.

**Confirmed share: today 34 of 35 checked claims confirmed (97 %), 1 partly, 0 not confirmed,
0 source not accessible. In total (4 days): 121 of 126 confirmed (96 %), 4 partly, 1 source not
accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #2 full-sample CAGR / max DD of static, partial and full variants (D1) | `mix_vs_overlay.py --safe mmf --section full` re-run | confirmed (identical) |
| 0300 | opus-5-5 | #3 post-2009 and last-10-year ranking flip (D1) | same | confirmed (identical) |
| 0300 | opus-5-5 | #5 rolling after-tax windows, partial −0.84 / −1.00 / +0.04, 60/40 −2.52 / −2.20 / −2.36 (D1, U-10) | `--section rolling` re-run | confirmed (identical) |
| 0300 | opus-5-5 | #6 (random) median within-window drawdown 60/40 vs partial vs BH | `rolling_mmf.txt` re-run | confirmed |
| 0300 | opus-5-5 | #8 (random) broker-cash and bond-proxy variants, 2022 drawdown 12.4 % vs 7.2 % | `--safe cash`, `--safe bond` re-run | confirmed |
| 0300 | opus-5-5 | #9 CZ 1-month rate 4.02 % in Nov 2026, averages 2.44 / 2.02 / 0.26 % (static-mix cost) | [4] Eurostat irt_st_m live CSV; `cz_rate_averages.txt` | confirmed |
| 0600 | opus-5-5 | #8 0 of 16 variants beat ACWI after 2009 / 2013, median −3.9 / −3.8 (D5, D1) | `rotation_backtest.py` re-run | confirmed (identical; "after 2009" is the 2010 to 2026 column) |
| 0600 | opus-5-5 | #9 (random) full-sample lead only from 2002 to 2009; equal-weight control | same | confirmed |
| 0600 | opus-5-5 | #4 (random) long-only monthly country momentum turnover > 30 %, "most of them actually generate losses" (D5) | [2] Zaremba and Andreu, accepted manuscript | confirmed |
| 0600 | opus-5-5 | #5 annual rebalancing alphas 0.44 % a month; profits from small, illiquid, emerging markets (D5) | [2] | confirmed |
| 0600 | opus-5-5 | #13 (random) regional ETF TERs 0.07 / 0.18 / 0.20 % "cost more than VWCE's 0.14 %" | [9] iShares page, [10] factsheet | partly (figures exact; the S&P 500 ETF at 0.07 % is cheaper, not dearer) |
| 0900 | opus-5-5 | #2 § 4(1)(u) wording "tohoto cenného papíru ... dobu 3 let" (D7) | [1] zakonyprolidi.cz, version 157 | confirmed |
| 0900 | opus-5-5 | #4 § 10(3)(a) excludes § 10(1)(b) from the 50 000 CZK exemption (D7 risk case) | [1] | confirmed |
| 0900 | opus-5-5 | #10 Trading 212 cl. 13.2, 13.4 beneficial interest in fractions (D7, D4) | [6] Invest Terms 11.12.2026 PDF | confirmed |
| 0900 | opus-5-5 | #11 whole investments held by a nominee "on trust", omnibus account (D7) | [6] cl. 16.7, 16.8 | confirmed |
| 0900 | opus-5-5 | #13 IBKR beneficial owner; fractions "on all IBKR platforms except via IBKR API" (D4) | [7] IBKR "Fractional Trading" page | confirmed |
| 0900 | opus-5-5 | #6 (random) OZ § 1115 co-ownership wording | [2] zakonyprolidi.cz 2012-89 | confirmed |
| 0900 | opus-5-5 | #14 (random) Revolut omnibus, fractions "no commercial value outside of the investment platform" (Finnish version) | [8] Revolut terms PDF | confirmed |
| 1200 | opus-5-5 | #3 timing costs "only 0.10% per year" (D1) | [4] FAJ abstract (CFA Institute page) | confirmed |
| 1200 | opus-5-5 | #4 −1.26 % splits into −0.21 % timing and −0.95 % hindsight (D1) | [5] Hayley, accepted manuscript | confirmed |
| 1200 | opus-5-5 | #11 systematic-trend investors −0.4 % vs funds 2.2 % (D1) | [3] Morningstar article | confirmed |
| 1200 | opus-5-5 | #5 (random) German ETF users do not improve performance, poor timing and selection | [6] RePEc abstract | confirmed |
| 1200 | opus-5-5 | #15 (random) panic at 35 %: trails in 77 % to 80 % of panic windows, median −3.8 to −4.6 | `panic_vs_overlay.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #2 cash interest, banks / QMMF only with consent, rates "at our discretion" (D1 static mix) | [2], [3] help centre JSON | confirmed |
| 1500 | opus-5-5 | #4 custody migrated to Trading 212 EU GmbH; EdW and ICF 90 % up to EUR 20 000 (D4) | [6], [2] help centre JSON | confirmed |
| 1500 | opus-5-5 | #7 EUR money-market sleeve in CZK −0.09 %, DD 18.6 % vs CZK cash 2.37 % (D2) | `sleeve.py` re-run | confirmed (identical) |
| 1500 | opus-5-5 | #13 CZK-hedged vs unhedged volatility and drawdowns (D2) | `hedge.py` 0.6 and 1.0 re-run | confirmed (identical) |
| 1500 | opus-5-5 | #14 (random) correlation −0.36 / −0.49, currency return −1.95 %, carry +0.56 | `hedge_w06.txt`, `carry.py` re-run | confirmed |
| 1500 | opus-5-5 | #10 (random) § 38g(2) 20 000 CZK no-filing rule | [11] zakonyprolidi.cz, version 157 | confirmed |
| 1800 | opus-5-5 | #1 1-day delay −0.17 to +0.22 points (D4) | `delay_backtest.py` re-run (EUR, CZK, World) | confirmed (identical) |
| 1800 | opus-5-5 | #2 2 to 3 days: SMA10 unchanged, TSMOM12 −0.56 (t −2.92) / −0.82 (D4) | same | confirmed |
| 1800 | opus-5-5 | #3 5 and 10 days: losses, worst year −10.22, max DD 24.1 / 27.9 % (D4) | same | confirmed |
| 1800 | opus-5-5 | #6 daily 200-day rule 6.60 / 2.66 / 1.65 switches, 5.93 / 6.34 / 6.72 % vs 7.76 % (Q-071) | same | confirmed |
| 1800 | opus-5-5 | #14 (random) Madrian and Shea: default retained, "participant inertia" | [12] IDEAS abstract | confirmed |
| 1800 | opus-5-5 | #13 (random) Trading 212 slippage at "market openings"; market gaps; 08.10.2026 | [10] Order Execution Policy PDF | confirmed |

## Issues found and fixes made

- **Run 0300 (safe asset):** modelled as a CZK money-market fund at 0.30 %; run 1500 found no
  such UCITS ETF and could not read Trading 212's CZK cash rate. Review note: at Trading 212 the
  static mix means the run's broker-cash variant (0.05 to 0.15 points a year lower, interest
  taxed under s. 8) or a CZK fund outside Trading 212 (0.72 % a year). No conclusion changes.
- **Run 0600 #13:** wording "cost more than VWCE" wrong for the S&P 500 ETF; column label
  "after 2009" is 2010 to 2026. Review note; no conclusion changes.
- **INDEX.md counterparty line:** Trading 212 custody has moved to Trading 212 EU GmbH (run
  1500, confirmed). Added; the cover is the same.
- **Lengths:** all six runs exceed the 3 000-word soft limit (3 200 to 3 800 words by their own
  count) and each gives the required one-line reason. Not an error, but a trend: the tables and
  4.4 checklists grow. Not fixed (PROTOCOL is not edited by runs).

## Contradictions

- 0300 (money-market fund) vs 1500 (no CZK money-market ETF): resolved by the broker-cash
  variant (review note in 0300).
- 11/1800 and INDEX (Cyprus ICF) vs 1500 (custody at Trading 212 EU GmbH, German EdW): same
  cover; which scheme applies is Q-083; conclusion unchanged.
- 1200: Morningstar's 1.1-point ETF gap vs 0.1 to 0.2 points of timing cost in peer-reviewed
  work: measurement difference (hindsight effects), not a contradiction.
- No contradiction with DECISIONS.md: today's runs refine D1, D2, D4, D7 and confirm D5.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **INDEX.md:** new conclusions on custody and cash interest (Platforms), hedging and the CZK
  low-risk part (Markets), regional rotation, static mix vs partial overlay, daily rule
  (Strategies), behaviour gap (Risk), fractional holdings (Taxes), manual-entry delay and
  safeguards (Infrastructure), four return-over-time rows (Benchmark); contradictions,
  coverage and runs tables.
- **DECISIONS.md:** D1 restated: passive default unchanged (medium); the drawdown tool is a user
  choice between a static 80/20 mix and a 50/50 partial overlay, the full overlay is dominated;
  the behaviour case is small. D2: unhedged VWCE, CZK low-risk part. D4: manual entry costs
  little, custody migration, no IBKR API fractions. D5: survived a devil's-advocate run
  (negative direction). D6: delay log and kill rule. D7: fraction risk case and whole-unit
  mitigation. New user questions **U-10** (replaces U-9: buy and hold, fixed 80/20 mix, or half
  overlay?), **U-11** (would you panic-sell in a deep fall; can you act within 3 trading days?),
  **U-12** (whole units by hand vs AutoInvest fractions at 50 000 CZK or more). U-8 still open.
- **open-questions.md:** 16 Inbox lines moved (Q-074 to Q-086; two merged into Q-045 and
  Q-072). Answered: Q-030, Q-034, Q-052, Q-060, Q-062, Q-066, Q-070, Q-071. Parked as P3:
  Q-019, Q-037 (crypto), Q-021 (business reclassification). **Open P1: 0 (was 1); P2: 15
  (was 17).** P1 + P2 after review: 22 → 17 → 18 → 15; no 3-day growth.
- **BENCHMARK.md:** four "Return over time" rows (static 80/20 mix, 50/50 partial overlay, full
  overlay entered by hand, regional rotation) with projections; a note why the CZK-hedged ETF
  gets no row. No parameter value changed (Trading 212's CZK cash rate is unverified).

## Pipeline health

- All six research runs planned for 2026-12-13 exist; they started 1 to 9 minutes after their
  slot (start commits 03:01, 06:09, 09:06, 12:08, 15:03, 18:05 Prague) and finished `complete`
  after 10 to 12 minutes. None failed, stuck or resumed; no `run/*` branches; no fallback
  pushes. Every run, the plan and this review used `claude-opus-5-5`.
- Access gaps today: penize.cz and epravo.cz (Cloudflare), Trading 212 "Terms and Fees" page
  (403, so no CZK interest rate), SSRN (403), core.ac.uk (challenge), ČNB data.
- This review made no separate `Start:` commit before the work (oversight of PROTOCOL 3.3); the folder was committed once, at the end. No other session took the slot.
- Fourth day in a row with no invented or misquoted figure in the spot checks; every own
  backtest reproduced exactly.

## Suggestions for the next plan

Devil's-advocate direction: today's target was a negative lean (D5); tomorrow a positive lean.
Platforms and fees and Backtesting and data were last covered on 2026-12-12.

1. **Devil's advocate on D7 (Q-074), positive lean "the tax set-up works"**: amendments for
   2027, per-lot identification with monthly plans, whether 3-year-exempt sales count toward
   the 100 000 CZK sum, limits across brokers and crypto. Needed for end-of-research
   criterion 2.
2. **Devil's advocate on D6 or D2** (the other two leading options never challenged): for D6,
   "the micro test can only check mechanics"; for D2, "unhedged VWCE at Trading 212 is the right
   instrument" (e.g. Amundi Prime All Country World, Q-045).
3. **Q-075 (P2, D1), Strategies:** is the partial overlay's advantage over a static mix robust
   on longer samples (US from 1926, MSCI World from 1970)? Decides option (c) of U-10.
4. **Q-072 (P2, D6), Backtesting and data:** the Xetra closing price of VWCE in free files and
   the gap to the ACWI close at the realistic execution time.
5. **Platforms and fees:** Q-068 (Trading 212 key permissions, read-only reconciliation) or
   Q-079 (AutoInvest fractions as whole units).
6. **Q-077 (P2, D1, D6), Risk management:** a pre-committed re-entry rule ("panic guard") as a
   bot role next to buy and hold.

If the user chooses to narrow or reduce slots (weekly checkpoint below), keep items 1 to 3.

## Weekly checkpoint

First checkpoint (research started 2026-12-10; 24 research runs, 4 plans, 4 reviews).

**Status of the key decisions**

| ID | Status | Leading option (short) | Confidence | Devil's advocate | What still blocks it |
|----|--------|------------------------|------------|------------------|----------------------|
| D1 | tentative | Automated passive investing in VWCE; optional drawdown tool (static 80/20 or 50/50 partial overlay) | medium (passive), low (tool) | survived (2026-12-11, 2026-12-13 via D5) | user choice U-10, U-11; robustness Q-075 |
| D2 | tentative | Unleveraged UCITS ETFs (VWCE, unhedged), low-risk part in CZK | medium | none | devil's-advocate run |
| D3 | tentative | Passive or position (12 or fewer round trips); intraday ruled out | medium | survived (2026-12-11) | nothing material |
| D4 | tentative | Trading 212: AutoInvest or human-entered app orders; IBKR only for full automation from about 50 000 CZK | high (terms, costs), medium (choice) | survived (2026-12-12) | Trading 212's written answer (U-8) |
| D5 | tentative | Simple transparent rules; ML and LLMs as tools only | medium | survived (2026-12-13) | nothing material |
| D6 | tentative | Edge judged on history; micro test checks mechanics and costs only (user agreed, U-7) | medium | none | devil's-advocate run; exact ladder |
| D7 | tentative | Non-business natural person, s. 10, exemptions; whole units | high (securities), low (fractions) | none | devil's-advocate run; official view on fractions (Q-076) |

**What the week changed.** The starting idea, an intraday bot, was ruled out on costs and base
rates (day 1). The evidence then converged: no active strategy type has a reachable net-of-cost
edge for this user (timing rules, factors, ML, LLM, and today regional rotation); Trading 212
forbids algorithmic trading, and ESMA's 2026 briefing puts even one-click approval inside that
definition, so the realistic "bot" at Trading 212 informs and the user enters the order; data
cost is zero; a micro live test cannot prove an edge (user agreed). This week's last open
strategic question, the drawdown tool, now has two concrete, priced options for the user.

**Unresolved despite several runs.** (1) Whether a drawdown tool is wanted at all and which one
(U-6, then U-9, now U-10): the evidence is in, the choice is the user's. (2) How Trading 212
itself reads its ban (U-8): only a written answer settles it. (3) The tax status of fractional
holdings: no official source; mitigated by buying whole units.

**End-of-research criteria** (DECISIONS.md): (1) all D1 to D7 tentative with at least medium
confidence for their core: met; design details are low. (2) Devil's-advocate survival: D1, D3,
D4, D5 yes; D2, D6, D7 not yet. (3) Two consecutive days without a change of leading option:
today is the first (D4's wording changed on 2026-12-12). (4) No open P1: met. (5) Return-over-time
rows for every option still considered: met.

**Recommendation: narrow, and reduce slots.** The research has answered its main question
(active trading does not pay for this user; the best "bot" is automated passive investing with
an optional, user-chosen drawdown tool). More six-slot days mostly add detail. Proposal: two
more days (2026-12-14 and 2026-12-15) with **three** research slots each, limited to the
devil's-advocate runs on D2, D6 and D7 and the robustness check Q-075 (plus one run on the
user's answers if they arrive); then, if criteria 2 and 3 are met, end the research phase on
the 2026-12-15 review and start designing the passive bot (AutoInvest or app orders, read-only
reconciliation, tax records, and the drawdown tool the user picks). The alternatives: continue
as is (six slots a day), narrow without reducing slots, or end the research phase now (D2, D6,
D7 would stay unchallenged).

**Question to the user (U-13 in DECISIONS.md):** which option do you choose: (a) continue as is, (b) narrow to the
named questions, (c) narrow and reduce to three slots a day for two days, then end (recommended),
or (d) end the research phase now and start designing the bot?
