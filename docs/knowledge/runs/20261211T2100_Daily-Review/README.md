# Daily review 2026-12-11

- Run: 20261211T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5

## Runs reviewed

All folders with `Status: complete` from 2026-12-11 (the plan and six research runs). Review
folders (20261210T2100 and this one) are not themselves reviewed and stay `complete`.

| Run | Status given | Why |
|-----|--------------|-----|
| 20261211T0000_Daily-Plan | reviewed | all six slots ran as planned; Infrastructure flagged as due on 2026-12-12 |
| 20261211T0300_Low-Turnover-Rule-vs-BuyHold | reviewed | 4 confirmed, 1 partly (break-even figures from the tool before the cost split, differences below 0.1 point) |
| 20261211T0600_Strategy-Types-OOS-Evidence | reviewed | 4/4 confirmed; projection re-run with the new defaults |
| 20261211T0900_Validation-Protocol-Small-Live-Test | reviewed | 5/5 confirmed (two scripts re-run, identical); review note on the contradiction with run 1200 |
| 20261211T1200_Trading212-API-In-Practice | reviewed | 7/7 confirmed, including the new Invest Terms version of 11.12.2026 |
| 20261211T1500_Real-Spreads-Small-Orders | reviewed | 5/5 confirmed; parameters adopted |
| 20261211T1800_Broker-Counterparty-Risk | reviewed | 5/5 confirmed |

Artefact check (all six research runs started after 2026-12-10 12:00): the Pre-registration in
each `Start:` commit (4c87b90, 31a4edc, 198c5a2, d3c93a3, cc6493e, 2663864) is identical to the
current README section apart from one trailing blank line; each `data/search_log.md` contains
marked opposite-answer searches (4 to 6 lines each); each has `data/sources.md` and a Self-check
section. Confidences were checked against the caps of PROTOCOL 4.3; no row exceeds its cap (the
borderline case is 0300 #14, `high` for a single peer-reviewed study "with #1, #13"; left as is
because the claim only states that study's own finding). No run was set to `needs rework`.

## Verification log

Decision-relevant rows were chosen by judgement (every claim that changes the status or
leading option of D1 to D7). Random rows: `random.seed('<folder name>')`, then
`random.sample(range(1, n+1), n)` over the n Key findings rows, and the first two rows of that
order not already checked. Sources were re-opened live tonight (curl + pdftotext, openpyxl for
the Deutsche Börse xlsx) and compared with the quote archives; the run's own scripts were re-run
on a fresh download of the Ken French file (outputs in `data/`).

**Confirmed share: today 30 of 31 checked claims confirmed (97 %), 1 partly, 0 not confirmed,
0 source not accessible. In total (2 days): 61 of 64 confirmed (95 %), 2 partly, 1 source not
accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #2 vol-managed market: Sharpe 0.51 vs 0.42 (p 0.30), real time 0.42 vs 0.46 (D1) | [1] COWY.pdf, Table 1, Table 5 | confirmed |
| 0300 | opus-5-5 | #13 best rules not selectable ex ante, offset by low costs (D1) | [13] unige archive, abstract | confirmed |
| 0300 | opus-5-5 | #16 own backtest SMA10 / TSMOM12 vs buy and hold (D1, D3) | `timing_backtest.py` re-run | confirmed (identical output; no look-ahead: signal uses month t−1) |
| 0300 | opus-5-5 | #19 (random) Trading 212 fees; break-even 6.84 % / 6.91 % / 7.77 % | [18] help centre; `benchmark.py` | partly (fees confirmed; figures from the tool before the cost split: now 6.91 / 6.94 / 7.80 %) |
| 0300 | opus-5-5 | #12 (random) Glabadanidis 3–7 % due to look-ahead bias | [7], [8] RePEc abstracts | confirmed |
| 0600 | opus-5-5 | #5 anomaly 66 bps gross, 30 bps post-publication, −3 bps net, 30 % × 111 bps (D5) | [4] FEDS 2020-039, section 3.1 | confirmed |
| 0600 | opus-5-5 | #12 GPT-4 news strategy 34 bps a day, unprofitable at 20 bps, Sharpe 6.54 → 1.22 (D5) | [10] arXiv 2304.07619v6 | confirmed |
| 0600 | opus-5-5 | #10 (random) cost-agnostic ML: "fleeting small-scale characteristics" | [8] SFI abstract | confirmed |
| 0600 | opus-5-5 | #9 (random) deep learning profits attenuate without microcaps, worse with costs | [7] RePEc abstract | confirmed |
| 0900 | opus-5-5 | #2 minimum track record 11.02 years at Sharpe 0.5, 2.90 at 1.0 (D6) | [1] Bailey, López de Prado, Figure 10 data | confirmed |
| 0900 | opus-5-5 | #4 power: 43 / 99 years at 8 % TE, 97 / 223 at 12 % (D6) | `power_analysis.py` re-run | confirmed (identical; formula checked by hand) |
| 0900 | opus-5-5 | #12 Trading 212 demo API environment (D6) | [11] docs.trading212.com/api | confirmed |
| 0900 | opus-5-5 | #13 (random) cost per fill ±4 bps after a year | `power_analysis.py` | confirmed (own, assumed SD) |
| 0900 | opus-5-5 | #5 (random) SMA10 tracking error 12.1 pp, trails in 47 % of years | `tracking_error.py` re-run | confirmed (identical) |
| 1200 | opus-5-5 | #1 API Terms cl. 4.2(a) prohibit Algorithmic Trading (D4) | [1] API Terms 12.11.2026 | confirmed |
| 1200 | opus-5-5 | #3 Invest Terms cl. 5.1 prohibit it, account may be closed (D4) | [2] Invest Terms, now version 11.12.2026 | confirmed (unchanged in the new version) |
| 1200 | opus-5-5 | #6 API only Invest/ISA, orders only in primary currency (D4) | [3] API docs | confirmed |
| 1200 | opus-5-5 | #7 primary currency cannot be changed; one account per client (D4) | [6] help-centre articles | confirmed |
| 1200 | opus-5-5 | #15 AutoInvest: recurring, execution-only, no discretion (D1, D4) | [11] Pies and AutoInvest Terms 02.12.2026 cl. 4.1, 4.2, 4.10 | confirmed (07:00 GMT detail from the help centre not re-read) |
| 1200 | opus-5-5 | #9 (random) order types, DAY/GTC, quantity only, not idempotent | [4] placeMarketOrder page | confirmed |
| 1200 | opus-5-5 | #11 (random) fractional limit/stop orders by shares; broker may limit sizes | [9] help centre; [2] | confirmed |
| 1500 | opus-5-5 | #1 internaliser fills "no worse than" reference bid/ask (D4) | [1] Order Execution Policy cl. 10.3 | confirmed |
| 1500 | opus-5-5 | #2 no commission, no additional spread (D4, benchmark) | [1] cl. 17.3 | confirmed |
| 1500 | opus-5-5 | #11 VWCE XLM 2.18 bps in October 2026 (benchmark parameters) | [10] xlsx, "Exchange Traded Funds" | confirmed (2.17809) |
| 1500 | opus-5-5 | #17 (random) savings-plan ETF premium about 1 bp | [15] eflab abstract | confirmed |
| 1500 | opus-5-5 | #8 (random) IBKR spot FX 0.20 bp, min USD 2.00 | [6] IBKR Ireland page | confirmed |
| 1800 | opus-5-5 | #2 holdings on trust, omnibus, custody at IBKR, shortfall shared (D4) | [1] Invest Terms cl. 16.7, 16.8; [3] | confirmed |
| 1800 | opus-5-5 | #8 Cyprus ICF: lower of EUR 20 000 or 90 % (D4) | [2] ICF document | confirmed |
| 1800 | opus-5-5 | #11 XTB fractions not excluded from bankruptcy estate, no KDPW cover (D4) | [9] SK declaration cl. 4.7, 4.8 | confirmed |
| 1800 | opus-5-5 | #16 (random) Directive 97/9/EC: at least 90 %, three months after eligibility | [13] Art. 4(4), 9(2) | confirmed |
| 1800 | opus-5-5 | #9 (random) KDPW 100 % to EUR 3 000, 90 % above, max EUR 20 100; segregation | [10], [7] | confirmed |

## Issues found and fixes made

- **Run 0300 and 0600 cost figures:** computed with `tools/benchmark.py` before the
  benchmark/strategy cost split (U-3, implemented 12:02) and before verified spreads. Re-run
  (`data/benchmark_rerun.txt`); differences below 0.1 point a year for 0300 and about 3 % of
  final value over 10 years for 0600's base case; no conclusion changes. Review notes added.
- **BENCHMARK.md and `tools/benchmark.py`:** spread parameters verified by run 1500 adopted:
  strategy half-spread 0.05 % placeholder → 0.02 % (pessimistic 0.05 %, optimistic 0.01 %),
  benchmark 0.02 % → 0.01 %. Selftest passes; run 1500's break-even (7.31 %, 10.91 %)
  reproduced exactly. Two "Return over time" rows added (trend overlay, factor or ML tilt).
- **Trading 212 Invest Terms changed today (11.12.2026):** run 1200 read the 07.08.2026 version.
  Re-read: the algorithmic-trading prohibition (cl. 5.1) and the definition are unchanged.
- Review notes added to all six research runs.

## Contradictions

- **D4 lean vs run 1200:** the reviewed lean of 2026-12-10 ("Trading 212 for the test bot")
  fails for a fully automated bot (terms prohibit algorithmic trading). D4 changed.
- **Run 0900 vs run 1200:** the validation ladder's live micro stage assumed the Trading 212 API;
  it must be human-confirmed there or run at a broker that permits automation. Review note in 0900.
- No contradiction between today's runs on facts; 0300, 0600 and 0900 independently support the
  passive default.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **INDEX.md:** new conclusions in Platforms and fees (algorithmic-trading prohibition, API facts,
  execution, client-asset protection), Markets (spreads), Strategies (timing rules, anomalies,
  ML, LLM), first conclusions in Risk management, Backtesting and data (live-test power), Taxes
  (timing overlay vs time test), Benchmark (verified break-even, new rows); contradictions,
  coverage and runs tables updated.
- **DECISIONS.md:** user answers of 2026-12-11 recorded (user constraints; U-4 all paths, manual
  confirmation fine for few trades; U-5 CZK account, willing to open another). D1 and D3 now
  survived a devil's-advocate run (lean unchanged, D1 adds the trend overlay as an optional risk
  choice). **D4 changed**: Trading 212 for passive and human-confirmed orders, fully automated
  only at a broker that permits it (IBKR), from the scaled size. **D5 open → tentative**
  (rule-based, ML and LLM as tools). **D6 open → tentative** (ladder; live test proves mechanics
  and costs, not edge). D2, D7 refined. New questions U-6 (trend overlay trade-off) and U-7
  (accept what the test can prove).
- **open-questions.md:** 19 Inbox lines moved: 15 new questions Q-047 to Q-061, the rest merged or
  answered. Answered: Q-005, Q-007, Q-010, Q-011, Q-015, Q-022, Q-026, Q-027, Q-038, Q-046.
  Parked as P3: Q-012, Q-014. **Open P1: 2 (Q-048, Q-049); P2: 15.** Yesterday after review: 5 P1,
  17 P2. Falling, no growth trend.
- **BENCHMARK.md:** see fixes above.

## End-of-research criteria (DECISIONS.md), status

1. D1 to D7 tentative with at least medium confidence: all tentative; D5 and D6 are medium only
   for their negative part, low for the design. Not yet met.
2. Leading options that survived a devil's-advocate run: D1, D3. Not D2, D4, D5, D6, D7.
3. Two days without a change of leading option: no (D4, D5, D6 changed today).
4. Open P1: 2.
5. Return-over-time rows: benchmark, horizon classes, trend overlay, factor or ML tilt: met.

## Pipeline health

- All six research runs planned for 2026-12-11 exist, started within 2 to 8 minutes of their slot
  and finished `complete` after 6 to 12 minutes. None failed, stuck or resumed. No `run/*`
  branches on origin. Every run used `claude-opus-5-5`.
- Three coordinator commits outside the schedule (12:02, 12:05, 14:37) recorded the user's answers
  and the approved `benchmark.py` change; they caused the tool-version mismatch noted above.
- Access gaps today: SSRN and core.ac.uk (403), EUR-Lex (empty 202), MDPI (403), Trading 212
  website pages (403; help centre and legal PDFs work), web.archive.org downloads refused, CNB FX
  fixing (503). Runs used author pages and repository copies, correctly capped.
- Runs are short but the spot checks found no invented or misquoted figures for the second day.

## Suggestions for the next plan

1. **Q-048 (P1, D4, D6), CZ regulation and taxes:** is a human-confirmed design outside
   "Algorithmic Trading" (Trading 212 definition, MiFID II Art. 4(1)(39), ESMA Q&A)? Draft the
   written question to Trading 212 support (user wants all paths explored). The pillar is due.
2. **Q-049 (P1, D4):** brokers that explicitly permit fully automated retail API trading for a
   Czech resident, with all-in cost at 2 000 to 50 000 CZK (IBKR at small size including the
   market-data threshold; others).
3. **Infrastructure (no run yet, 3-day rule ends 2026-12-12):** Q-054 (LLM tooling roles) or
   Q-024 (API key security with a public repository); the user's own infrastructure makes
   server cost moot.
4. **Devil's advocate, positive direction** (today's target was the negative lean): attack the
   D4 lean "Trading 212 is the right home for the passive default and human-confirmed orders",
   e.g. FX on a CZK account, fractional liquidation on transfer (Q-060), operational risk
   (Q-059), alternatives (IBKR, a Czech bank's ETF plan).
5. **Q-050 (P2, D1):** trend overlay on the global index in EUR and CZK, to answer U-6 with the
   benchmark's own index. Then Q-047 (EUR account) and Q-057 (demo API fills) as P2 fillers.
