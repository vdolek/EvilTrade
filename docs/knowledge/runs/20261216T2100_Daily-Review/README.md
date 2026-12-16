# Daily review 2026-12-16

- Run: 20261216T2100_Daily-Review
- Status: complete
- Model: claude-opus-5-5

## Runs reviewed

All folders with `Status: complete`: the 2026-12-16 plan and its six research runs. Review folders
stay `complete`. No run was stuck `in progress`, no planned run is missing, no `run/*` branch exists
on origin (`git ls-remote`, 21:20).

| Run | Status given | Why |
|-----|--------------|-----|
| 20261216T0000_Daily-Plan | reviewed | all six slots ran as planned; correctly flagged that direction change 2 still had to be recorded in DECISIONS.md |
| 20261216T0300_Short-Horizon-Edges-At-500k-1M | reviewed | 6/6 confirmed (FRBNY SR 917 Table IX(b) and p. 29, Baltussen et al. Table 6, Rosa abstract; `benchmark.py` grid and projection reproduced); review note (cash interest of a futures account, from run 1800) |
| 20261216T0600_Free-Historical-Data-For-Backtests | reviewed | 5/5 confirmed (Databento pricing and dataset start dates, PortaraCQG price box, wash-trading paper; Binance quality check reproduced on fresh downloads) |
| 20261216T0900_DA-Self-Run-Futures-Trend-Bot | reviewed | 5 confirmed, 1 partly (#8 IBKR interest rate: structure confirmed, rate now 2.074 % not 1.917 %); `tsmom_vs_equity.py`, `dd_stop_check.py`, notional table and both `benchmark.py` outputs reproduced exactly on inputs with matching sha256; review note |
| 20261216T1200_Backtest-Harness-Design | reviewed | 5/5 confirmed (DSR paper, Harvey and Liu, bank-strategy preprint Table 3; 15 harness tests pass; SMA10 example reproduced; DSR now 0.614 instead of 0.620 only because `trials.md` gained a row since) |
| 20261216T1500_IBKR-Autonomous-Bot-Operations | reviewed | 3 confirmed, 1 partly (#16 is an absence claim; consistent with the pages re-opened, not provable by a spot check) |
| 20261216T1800_Account-Size-Returns-And-DD-Stop | reviewed | 5/5 confirmed (IBKR interest page live, Montréal Exchange fair-value guide, Kaminski and Lo abstracts; `size_projection.py`, `dd_stop_history.py`, `dd_stop_acwi_czk.py` and the futures grid reproduced exactly) |

Artefact check (all six research runs): the Pre-registration in each `Start:` commit (1fd4e19,
4da0f92, 8f96c2b, 90416d0, 6e32306, c7d5bfb) is identical to the current README section (`git show`,
blank lines ignored; the only difference is the following heading); each `data/search_log.md` has
marked counter-evidence searches ("CE" or equivalent, 2 to 6 each); each has `data/sources.md` and a
Self-check section. Confidences are within the caps of PROTOCOL 4.3 (own calculations marked high
only where they recompute primary inputs, 0300 #13). No run set to `needs rework`. All six exceed
the 3 000-word soft limit (about 3 800 to 5 200 words by `wc -w` incl. tables); not fixed.

## Verification log

Decision-relevant rows were chosen by judgement (claims that change the status or leading option
of D1 to D7). Random rows: `random.seed('<folder name>')`, then `random.sample(range(1, n+1), n)`
over the n Key findings rows, first two not already checked. Orders: 0300 [1, 2, 6, ...] (#2 decision,
so #1 and #6), 0600 [4, 15, ...], 0900 [4, 10, ...], 1200 [1, 15, 3, ...] (#15 decision, so #1 and #3),
1500 [16, 8, ...], 1800 [2, 12, ...]. Sources re-opened live tonight (curl + pdftotext, raw HTML,
IBKR docs as served Markdown); own calculations re-run with the runs' scripts on freshly downloaded
inputs whose sha256 match the runs' `inputs.sha256`.

**Confirmed share: today 29 of 31 checked claims confirmed (94 %), 2 partly, 0 not confirmed,
0 source not accessible. In total (7 days): 221 of 230 confirmed (96 %), 8 partly, 1 source not
accessible, 0 not confirmed.**

| Run | Model | Claim | Source | Result |
|-----|-------|-------|--------|--------|
| 0300 | opus-5-5 | #2 E-mini 8.95, BtD 4.04 (Sharpe 1.10, beta 0.02) with costs; "does not beat a passive position" (D1) | [1] SR 917 Table IX(b), p. 29 | confirmed |
| 0300 | opus-5-5 | #3 η(rROD) 6.86 (3.96) vs buy and hold 8.76 (17.29); "we do not consider transaction costs" (D1, D3) | [2] JFE PDF Table 6, p. 386 | confirmed |
| 0300 | opus-5-5 | #15 overlay break-even 10.76 % = 3.0 bps per round trip vs 2.6 bps in sample (D1, D3) | `benchmark.py` grid re-run | confirmed (identical) |
| 0300 | opus-5-5 | #16 10-year projection 1 426 989 / 1 593 076 / 1 850 399 vs 1 933 582 CZK (D1) | `--project` re-run | confirmed (identical) |
| 0300 | opus-5-5 | #1 (random) 3.7 % a year, 1.48 bps a day; Sharpe 1.1 → −0.5; 1.3 → 0.3 | [1] pp. 3-4 | confirmed |
| 0300 | opus-5-5 | #6 (random) "The predictability disappears in the out‐of‐sample period"; thresholds | [5] RePEc abstract | confirmed |
| 0600 | opus-5-5 | #9 USD 125 free credit; CME dataset since 2010-06-06 (D6) | [9], [10] Databento pages | confirmed |
| 0600 | opus-5-5 | #10 XEUR.EOBI since 2025-03-10 (D6) | [10] | confirmed |
| 0600 | opus-5-5 | #13 FESX 1-minute from 1998 Jun 30, 269.2 MB, USD 220 (usual 330) (D6) | [14] PortaraCQG page | confirmed |
| 0600 | opus-5-5 | #4 (random) BTCUSDT 2023-03: 80 missing minutes, 72 zero-volume bars; 2026-11 complete | `check_binance_klines.py` on fresh Binance Vision files | confirmed (identical) |
| 0600 | opus-5-5 | #15 (random) wash trading 77.5 % of volume on unregulated exchanges | [17] accepted manuscript | confirmed |
| 0900 | opus-5-5 | #1 MOP sizing implies 3.84x gross notional (D1) | `notional_from_mop_table1.txt` | confirmed |
| 0900 | opus-5-5 | #3 TSMOM 1990-2009 vs 2010-2026, 1x scaling 4.34 / 1.32 %, EQCM 10.74 / 1.10 % (D1) | `tsmom_vs_equity.py` re-run | confirmed (identical) |
| 0900 | opus-5-5 | #9 break-even 8.22 %; projection 1 163 100 / 1 317 661 / 1 898 544 vs 1 933 582 CZK (D1) | `benchmark.py` re-run | confirmed (identical) |
| 0900 | opus-5-5 | #8 IBKR EUR 1.917 %, CZK 1.753 % above the free tier (D4) | [11] IBKR interest page, live | partly (structure confirmed; live rates 2.074 % / 1.834 %) |
| 0900 | opus-5-5 | #4 (random) BTOP50 14.88 / −1.85 / 5.50 / 3.06 % (2022 to 2025) | [9] BarclayHedge page | confirmed |
| 0900 | opus-5-5 | #10 (random) 1x book max DD −6.7 %; EQCM crossed −20 % in Feb 2012 | `dd_stop_check.py` re-run | confirmed (identical) |
| 1200 | opus-5-5 | #5 pro-forma 3.6 % vs live 1.5 %; 4.1 vs 1.0 % (D6) | [5] arXiv 2604.18821 Table 3 | confirmed |
| 1200 | opus-5-5 | #15 SMA10 with a never-restarting stop 3.28 %, stopped 1929-10-31; buy and hold 8.27 vs 10.34 % (D6) | harness example re-run | confirmed (identical) |
| 1200 | opus-5-5 | #16 PSR 0.989, DSR 0.620 at N = 28 (D6) | harness example re-run | confirmed (0.614 at today's N = 29) |
| 1200 | opus-5-5 | #1 (random) "only a 90% chance"; "0.9505" after "N=46" | [1] DSR PDF pp. 9-10 | confirmed |
| 1200 | opus-5-5 | #3 (random) "there is no true OOS that uses historical data"; 50 % haircut "only a rule of thumb", "nonlinear" | [3] Harvey and Liu PDF | confirmed |
| 1500 | opus-5-5 | #1 "Never lock Trader Workstation", "Auto restart"; weekly cycle from Monday, manual login on "Soft token=0" (D4, U-20) | [1] IBKR TWS docs | confirmed |
| 1500 | opus-5-5 | #4 Client Portal Gateway for "Individual Accounts"; OAuth only advisor, broker, prop, fund, third-party; browser login on the same machine (D4) | [8], [9] IBKR Web API docs | confirmed |
| 1500 | opus-5-5 | #16 (random) no IBKR account-level drawdown stop for retail (absence) | [1]-[23], search log | partly (absence claim; consistent with the pages re-opened) |
| 1500 | opus-5-5 | #8 (random) limited-permission user "without having withdrawal access"; data sharing on the same machine | [7] IBKR market-data docs | confirmed |
| 1800 | opus-5-5 | #1 EUR "2.074% (BM - 0.5% )", CZK "1.834%", first USD 10 000 not payable, NAV-proportional below USD 100 000 (D1, D4) | [1] IBKR interest page, live | confirmed |
| 1800 | opus-5-5 | #3, #4 cash yield 0.00 / 0.23 / 0.68 %; gross 2.61 / 4.14 / 4.60 % and 4.83 / 6.14 / 6.14 %; 1.45 / 1.65 vs 1.93 million CZK (D1) | `size_projection.py` re-run | confirmed (identical) |
| 1800 | opus-5-5 | #8 stop hit rates 24.6 / 59.8 / 81.6 % (US 1926), 12.7 / 22.5 / 34.1 % (ACWI CZK) (D6, U-19) | `dd_stop_history.py`, `dd_stop_acwi_czk.py` re-run | confirmed (identical) |
| 1800 | opus-5-5 | #2 (random) "the holder of the future receives interest on its equivalent cash position" | [5] Montréal Exchange PDF p. 2 | confirmed |
| 1800 | opus-5-5 | #12 (random) "simple 0/1 stop-loss rules always decrease a strategy's expected return"; "50 to 100 basis points per month"; "can increase expected return" | [6], [7] RePEc abstracts | confirmed |

## Issues found and fixes made

- **Runs 0300 and 0900 projected futures without IBKR's interest rule** (no interest on the first
  EUR 10 000, NAV-proportional below USD 100 000). Run 1800 found it and corrected the projections;
  every correction makes the bot look worse, no conclusion changes. Review notes in 0300 and 0900;
  tool change proposed (Q-128) and asked as U-21 because PROTOCOL 2 reserves structure changes of
  the tool to the user.
- **Run 0900 #8**: IBKR rates changed (2.074 % / 1.834 % live tonight and in run 1800); review note.
- **Direction change 2 and the user's decisions of 2026-12-15/16** were only in PROTOCOL 4.6/4.7 and
  the Inbox; now recorded in DECISIONS.md (User constraints, U-16 answer).
- **INDEX.md confidence pairs** were in mixed order (12 "high / low", 9 "medium / low", 7
  "high / medium"); all rewritten lowest first and a legend added (user's request of 14:45).
- Minor, not fixed: 1800 #3 uses SX5E of 15 Dec with the CNB rate of 16 Dec (24.520), 0300 the rate
  of 15 Dec (24.490); 147 324 vs 147 143 CZK per contract, no effect.

## Contradictions

- 0900 vs 1800 on IBKR credit rates: resolved (later figures).
- 0300/0900 vs 1800 on futures returns: resolved in favour of 1800 (cash interest).
- 1800 recommendation "500 000 CZK if a bot is built anyway" vs the user's 20 % absolute stop: the
  stop would end an equity-like bot in most 5-year windows; open, U-19 and Q-136.
- No contradiction with INDEX.md or DECISIONS.md otherwise: every run points the same way as D1.

## Changes to INDEX.md, open-questions.md, DECISIONS.md, BENCHMARK.md

- **DECISIONS.md:** user constraints for direction change 2 (verbatim), the 21:26 clarification, the
  21:31 rules, the 21:34 CFD decision, the 2026-12-16 leverage-test, restart and INDEX-order
  decisions; U-16 answered (new option). D1 re-examined at 250 000 to 1 000 000 CZK: **unchanged**,
  "no active bot beats buy and hold for this user" (medium), supported by a failed devil's-advocate
  run in the positive direction; D2 (contract sizes), D3 (unchanged at the new sizes), D4 (IBKR
  operations, weekly 2FA, cash interest), D6 (harness, 20 % stop conflict, data) extended. New
  questions U-19 (absolute or relative stop), U-20 (weekly 2FA), U-21 (futures cash model in the
  tool), U-22 (Databento account, only when needed).
- **open-questions.md:** 30 Inbox lines processed: Q-122 to Q-142 new (Q-122 to Q-125 answered the
  same day; 2 P1, 7 P2, 8 P3 open), lines merged into Q-127 and Q-136; answered Q-016, Q-105; Q-021
  raised to P2; Q-110, Q-113 lowered to P3. **Open P1: 2 (was 0); P2: 17 (was 13).** P1 + P2 after
  review: 22 → 17 → 18 → 15 → 14 → 13 → 19; growth for 1 day only (the direction change), no 3-day
  growth.
- **INDEX.md:** confidence legend and lowest-first order; new conclusions in Platforms and fees
  (IBKR futures account economics, backtest data), Strategies (short horizons at the new sizes,
  trend at 1x), Risk management (20 % stop conflict, account size), Backtesting and data (harness),
  Infrastructure (IBKR operations), Benchmark (new return-over-time rows), contradictions, coverage,
  runs table, last updated.
- **BENCHMARK.md:** three "Return over time" rows (index future held at ≤1x, last-half-hour overlay
  on the future, 1x diversified trend book) at 250 000 to 1 000 000 CZK. No parameter changed.

## Pipeline health

- All six research runs planned for 2026-12-16 exist; start commits at 03:08, 06:04, 09:09, 12:11,
  15:03 and 18:04 Prague; each finished `complete` after 8 to 13 minutes. None failed, stuck or
  resumed; no `run/*` branches; no fallback pushes. Every run, the plan and this review used
  `claude-opus-5-5`.
- Non-run commits on behalf of the user: 1ba15ef (11:18, leverage test), 89dc3b7 (13:06, restart),
  65b4b3a (13:26, schedule restart research for 2026-12-17), dc80cba (14:46, PROTOCOL 4.3 range
  format; PROTOCOL changed at the user's request).
- Seventh day with no invented or misquoted figure in the spot checks; every own calculation
  reproduced exactly.

## End-of-research criteria

(1) D1 to D7 tentative with at least medium confidence for the core: met. (2) Every leading option
survived a devil's-advocate run: met (D1 active part again today, positive direction). (3) Two days
without a change of leading option: met for the leading options (D1 lean unchanged since 2026-12-15),
but the user widened the scope on 2026-12-15. (4) No open P1: **not met** (Q-127 leverage, Q-136
restart rule, both user requests). (5) Return-over-time rows: met. The research question the user
asked on 2026-12-15 has a clear answer at every size (no); what remains are his two P1 requests.

## Suggestions for the next plan

Devil's-advocate direction: today's target was a positive lean (trend bot); tomorrow a **negative**
lean, for example "no leveraged strategy can beat buy and hold at equal risk" (feeds Q-127) or "the
20 % stop makes every equity-like bot worse than buy and hold".

1. **Q-136 (P1, Risk management), the user's scheduled slot:** restart rules after the 20 % stop,
   absolute and relative to buy and hold, with `tools/backtest/` on US daily and ACWI-in-CZK data,
   every variant in `trials.md`.
2. **Q-127 (P1, Risk management or Strategies):** leverage 2x to 3x on the 1x trend book and the
   overnight rule against buy and hold at equal volatility and equal drawdown, with financing and
   the IBKR cash rule; can be the devil's-advocate slot (negative lean above).
3. **Q-126 (P2, Strategies):** overnight "buy the dip" after 2020: the only cost-surviving
   low-correlation short-horizon lead; needs a closing-order-flow proxy (data check first).
4. **Q-129 (P2, Platforms and fees):** money-market ETF as IBKR margin collateral and its tax; worth
   2 to 5 points a year to any futures design at 250 000 to 500 000 CZK.
5. **Q-021 (P2, CZ regulation and taxes):** business-income risk of an autonomous futures bot at
   500 000 to 1 000 000 CZK; the tax pillar is due by 2026-12-17.
6. **Q-140 (P2, Infrastructure)** or **Q-106 (P2)** if a slot remains. Platforms and fees and
   Markets and products are due within the 3-day window (last covered 2026-12-15).

If Q-127 and Q-136 confirm the lean, the next review should propose a wrap-up: a final synthesis run
and a direction conversation with the user (U-13 a asked for one).
