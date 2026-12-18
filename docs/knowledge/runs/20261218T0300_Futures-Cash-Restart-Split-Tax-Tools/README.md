# Futures cash model, restart rule R2 and split-account tax in the tools

- Run: 20261218T0300_Futures-Cash-Restart-Split-Tax-Tools
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-128 (user-approved U-21), Q-146, Q-148   Decisions: D1, D6
- Research question: Implement and unit-test in `tools/backtest/` (and, for the cash model, `tools/benchmark.py` as approved by U-21) the futures account model (exposure × (index − financing) + the cash yield IBKR Ireland actually pays, idle cash split into an EUR overnight-rate ETF per run 20261217T1200), the restart rule R2 chosen by the user (U-23), and a run-level split-account tax helper (ETF leg with the 3-year time test, futures overlay taxed yearly); how much do they change the projections of runs 20261216T0900, 20261216T1800 and 20261217T0600?
- Devil's advocate: no
- Length: above 3 000 words with the tables and the pre-registration; not split because the three tools share one cash and tax model and the re-projection needs all three.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. *Futures cash model.* Implemented as gross = exposure × (index total return − financing rate −
     financing spread) + cash yield, where the cash yield follows IBKR Ireland's rule (0 % on the
     first EUR 10 000, benchmark − 0.5 % above, scaled by NAV / USD 100 000 below that NAV; no
     interest on commodities-segment margin cash) or the split design (margin + buffer at IBKR,
     rest in an EUR overnight-rate ETF at €STR + 0.085 % − 0.10 % TER). Unit tests reproduce the
     hand calculations of run 20261217T1200 (`cash_model.txt`: A 0.00 / 0.19 / 0.61 %, B10
     2.10 / 1.98 / 1.99 % at 250 000 / 500 000 / 1 000 000 CZK) within 0.02 points.
  2. *Effect on earlier projections.* Run 20261216T1800 already modelled the IBKR rule and an ETF
     variant, so its numbers move little (10-year final within ±3 %). Run 20261216T0900 (trend
     bot at 1x, gross 2 / 3.5 / 8 % with cash implicitly at the full rate) loses about 1.5 to 2.5
     points of gross a year at 250 000 CZK with all cash at IBKR and about 0.3 to 0.7 points with
     the split; its verdict (behind buy and hold) gets stronger, not weaker. Run 20261217T0600's
     overlay (gross 6.2 / 7.4 / 8.4 %, taxed in full every year as futures) **gains** from the
     split tax model: putting the 1x equity leg in an ETF held over 3 years removes roughly 0.8 to
     1.0 point a year of tax drag, so I expect its base case to move from about 6 % behind buy and
     hold after 10 years at 500 000 CZK to roughly level (−3 % to +5 %), while the IBKR cash rule
     and the margin cash the overlay needs (an ETF cannot be futures margin, run 20261217T1200)
     take back 0.2 to 0.6 points. Net: the split tax is the larger effect; D1 does not flip on the
     tools alone, but the 15:00 Q-147 test becomes less pessimistic than the all-futures tax model.
  3. *Restart rule.* The harness's R2 (unlimited restarts) reproduces run 20261217T0300's
     full-period numbers (stop counts identical, CAGR within 0.05 points, end wealth vs no stop
     within 0.01) on the same French data; small gaps can come only from bar-timing conventions,
     which the run will explain. The user's rule U-23 (R2 with **one** automatic restart, then
     flat until the user) gives a median 10-year terminal-wealth ratio vs buy and hold between R0
     and R2: about 0.70 to 0.85 in the US in-sample sample, with the worst loss from the starting
     capital bounded near 36 % plus the execution gap.
  4. *Split tax helper.* A FIFO lot book per tax kind (securities: ETF lots with the 3-year
     test, gains and losses netted within the year, a net loss ignored; "jiná věc": futures
     netted per year, a net loss ignored; no carry-forward), kept outside `benchmark.py` because
     the user approved only the cash-model structure change (U-21).
- **Why this prior:** the inputs are already verified in reviewed or complete runs (20261216T1800,
  20261217T0300, 20261217T1200, 20261217T0600, 20261215T1800); this run mostly implements them.
  The tax effect estimate is 15 % of a 6 % to 7 % equity gain, deferred and then exempt.
- **What would refute or change it:** (a) the live IBKR interest page shows a changed rule or
  rate (then the tests use the new values and say so); (b) the R2 reproduction differs by more
  than the tolerance for a reason that is not a stated convention (then one of the two
  implementations is wrong); (c) the overlay's re-projection with split tax ends clearly ahead
  of buy and hold in the pessimistic case, or still more than 5 % behind in the base case;
  (d) a source showing that a held ETF lot used alongside futures loses the 3-year exemption, or
  that futures and ETF gains are one kind.
- **Own calculation (PROTOCOL 4.7), pre-registered:**
  - No new strategy is tested. One new rule variant is registered in `trials.md` in this start
    commit: **R2-1 (U-23)**, R2 with at most one automatic restart over the whole path; a second
    stop stays flat (stands for "waits for the user"). Parameters fixed a priori (10-month SMA of
    month-end closes, 20 % stop, peak reset at restart, 10 bps per switch). Samples exactly as
    run 20261217T0300: US daily (French) 1926-07 to 2009-12 in-sample, 2010-01 onward hold-out;
    developed markets monthly 1990-07 onward; MSCI ACWI net in CZK monthly 2001 onward if the
    endpoint answers. Measures: full-period CAGR, max drawdown, stops, end wealth vs no stop,
    and median / 10th percentile of the 10-year terminal-wealth ratio vs buy and hold.
  - Reproduction (not a trial, "harness validation"): R0 and R2 through the harness on the same
    data, compared with `runs/20261217T0300.../data/restart_results.txt`.
  - Re-projection: the gross inputs of the three earlier runs recomputed per account size with
    the new cash model and today's dated rates, then `benchmark.py --project` (futures:
    `--active-small-sales-exemption 0`) and, for the overlay, the split-tax helper; grid and
    break-even in bps reported for the changed designs.
- **Search plan:** (1) live IBKR Ireland interest and margin pages (rates, tiers, commodities
  segment rule; date them); (2) ECB €STR latest; (3) ITA § 4(1)(u) and § 10(1)(b), § 10(4) on
  zakonyprolidi.cz for the tax kinds and loss rule; GFŘ / Financial Administration guidance on
  § 10 kinds; (4) futures pricing (cost of carry: futures embed the financing rate) from an
  exchange or peer-reviewed source; (5) **opposite answer:** search for evidence that IBKR pays
  interest on commodities-segment cash or accepts securities as futures margin at IBKR Ireland,
  and for any Czech source treating futures and securities gains as one kind or futures income
  as taxed only at closing (affects the mark-to-market approximation).

## TL;DR

The three tools are in the repository and tested (31 tests, `benchmark.py --selftest`): a futures
cash model with IBKR Ireland's interest rule and the margin-plus-ETF split (#1, #2, #8), the
user's restart rule (R2 with one restart, U-23) in the harness, which reproduces run
20261217T0300's R0 and R2 numbers exactly (#9), and a Czech split-account tax helper (#7). The
tools barely move the held-future and trend-bot projections (−2.7 % to +0.6 % of the 10-year
result, #11, #12), but they make the only open lead, the equity-plus-trend overlay, look **worse,
not better**: the ETF leg's tax saving (about 50 000 CZK over 10 years at 500 000 CZK) is smaller
than the cost of the margin cash the overlay needs, because securities cannot be futures margin
and that cash earns almost nothing at IBKR (#3, #4, #13). In the base case the overlay ends 10
years at 870 519 CZK against 966 791 CZK for buy and hold, and needs about +1.9 points a year of
overlay excess return to tie (#13). The user's rule R2-1 keeps a median 0.831 of buy and hold's
10-year result in the US before 2010 but only 0.500 after 2010 and 0.713 in developed markets,
with a worst loss of 44.7 % from the starting capital (#10).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | IBKR Ireland pays EUR credit interest "0 ≤ 10,000 0%", "> 10,000 2.058% (BM - 0.5% )"; accounts below USD 100 000 NAV "receive interest at rates proportional to the size of the account"; interest "is payable only on the uninvested cash in the securities segment"; "No interest will be paid on excess funds in the commodities segment". | [1] | Rates table; "Interest Rates" text; "Calculations" step 4 | primary (18 Dec 2026) | high |
| 2 | CZK cash earns nothing up to 250 000 CZK and "1.876% (BM - 2% )" above, against BM − 0.5 % for EUR: a CZK-based futures account earns less on its cash than an EUR one. | [1] | Rates table, CZK row | primary (18 Dec 2026) | high |
| 3 | IBKR may charge a "Margin Financing Charge" on overnight futures margin (credit rate minus IBKR's effective rate on its margin deposits); the size is not published. | [2] | "Margin Financing Charge" | primary (18 Dec 2026) | high (existence), size unknown |
| 4 | IBKR does not hold securities in the commodities segment as margin collateral; "cash remains the only asset eligible to be transferred between the two" segments. | [3] | Background section | primary (undated FAQ, written for IB LLC) | medium (with run 20261217T1200 #1, reviewed) |
| 5 | Inputs of 18 Dec 2026: €STR 2.443 % (16 Dec), EURCZK 24.495 and EURUSD 1.0711 (17 Dec), so IBKR's EUR benchmark is €STR + 0.115 points (2.058 + 0.5 − 2.443). | [4], [5], [1] | series values | primary | high |
| 6 | A future's price deducts the financing of the position: "the holder of the future receives interest on its equivalent cash position", so exposure × (index − financing) + the account's own cash yield is the right decomposition. | [7] | p. 2 "Fair value" | primary-old (2019 exchange guide) | medium |
| 7 | ITA (version 157): § 4(1)(u) exempts a security sold after more than "dobu 3 let"; § 10(1)(b) separates "2. cenného papíru a 3. jiné věci"; § 10(4) ignores a net loss of a kind ("k rozdílu se nepřihlíží"); § 16(1) 15 % up to 36 times the average wage, 23 % above. Implemented in `tools/backtest/cz_tax.py`. | [6] | § 4(1)(u), § 10(1)(b), § 10(4), § 16(1) | primary (law in force 1 Aug to 31 Dec 2026) | high |
| 8 | Own: `FuturesCashModel` reproduces run 20261217T1200's hand calculation within 0.02 points (all cash at IBKR 0.00 / 0.19 / 0.61 %; split with 10 % buffer 2.10 / 1.98 / 1.99 %; 20 % buffer 1.95 / 1.77 / 1.77 % at 250 000 / 500 000 / 1 000 000 CZK). With today's rates and a 10 % buffer the split yields 1.90 % to 1.94 % for a book at 1x notional (more margin cash than at 0.59x to 0.88x). | [1], [4], [5], own | `tools/backtest/test_accounts.py` TestCashModel; `data/reproject.txt` B | own (recomputes primary inputs) | low |
| 9 | Own (harness validation): through `tools/backtest/harness.py`, R0 and R2 reproduce run 20261217T0300: US daily 1926–2009 R2 CAGR **8.80 %**, max DD −51.4 %, **23** stops, end wealth vs no stop **0.849**; 2010–2026 **10.67 %**, 4 stops, **0.598**; developed monthly **7.30 %**, 7 stops, **0.676**; developed 10-year windows R2 median **0.991**, p10 0.777 (all identical). | own, [run 20261217T0300] | `data/restart_harness.txt` | own | low |
| 10 | Own (trial R2-1 = U-23): median / p10 of the 10-year result vs buy and hold: US daily 1926–2009 **0.831 / 0.510**, 2010–2026 **0.500 / 0.367**, developed 1990–2026 **0.713 / 0.532**, ACWI in CZK 2001–2026 **1.000 / 1.000**; worst loss from the starting capital −44.7 %, −21.2 %, −43.9 %, −30.9 %. R2 (unlimited) had 0.877, 0.716, 0.991, 1.000. | own | `data/restart_harness.txt` | own | low |
| 11 | Own: held index future at ≤ 1x (whole FSXE contracts, index 7 %, financing €STR): gross 2.68 / 4.22 / 4.63 % (cash at IBKR) and 4.78 / 6.00 / 6.02 % (split, 10 % buffer) at 250 000 / 500 000 / 1 000 000 CZK; 10-year result 369 627 / 815 035 / 1 631 687 CZK (split) vs 483 396 / 966 791 / 1 933 582 CZK for buy and hold; within −1.1 % to +0.6 % of run 20261216T1800. | own | `data/reproject.txt` A; `data/project_held_future.txt` | own | low |
| 12 | Own: diversified trend book at 1x (excess 0 / 1.3 / 4.3 %): split cash yield 1.90–1.94 % instead of the 2.23 % run 20261216T1800 assumed; base 10-year result 321 377 / 644 060 / 1 289 427 CZK, 2.4 % to 2.7 % lower than that run; with all cash at IBKR unchanged (−0.0 % to −0.8 %). Verdict unchanged (far behind buy and hold). | own | `data/reproject.txt` B | own | low |
| 13 | Own: equity 1x + trend overlay at 2x notional (L4b) as a buildable split account: the margin and buffer for 2x + top-up notional need 34 % / 49 % / 84 % of the account in cash (buffer 5 / 10 / 20 % of notional), so only 66 % / 51 % / 16 % can sit in the tax-exempt ETF; at 500 000 CZK, overlay excess 0 / 0.4 / 1.4 points, 10-year result **881 392 / 904 899 / 966 591** (5 % buffer) and **846 937 / 870 519 / 932 447** (10 %) vs **966 791** for buy and hold and 827 325 / 911 135 / 986 732 under run 20261217T0600's all-futures model. Split tax saves 51 708 CZK (10 % buffer, base); break-even overlay excess **+1.93** points a year. | own, [1], [3] | `data/reproject.txt` C | own | low |
| 14 | `benchmark.py` counted an active strategy with 0 round trips as exempt even with `--active-small-sales-exemption 0`; fixed (the exemption now needs a positive limit). No published number used 0 round trips with a zero exemption (grep of all `data/` folders). | own | `tools/benchmark.py`, `active()` | own | low |

Every row has its excerpt in `data/sources.md` (own rows point to their files).

## Analysis

**What was built.**
`tools/backtest/futures_account.py` (standard library, so both tools import it) holds
`IBKRInterest` (threshold, BM − 0.5 %, NAV proportionality, #1) and `FuturesCashModel` with three
modes: `flat` (the old assumption, all equity earns the overnight rate), `ibkr` (margin in the
commodities segment earns nothing, the rest earns IBKR's rule) and `split` (margin plus a buffer
at IBKR, the rest in an EUR overnight-rate ETF at €STR + 0.085 % − 0.10 % TER with refill costs).
`futures_gross_return()` is exposure × (index − rf − spread) + overlay + cash yield (#6).
The harness gets `funded=False, price_is_total_return=True, financing_spread, cash_model` for a
futures position on a total-return index, `initial_weight`, and the restart: `restart`,
`max_restarts`, `mark_month_ends()` and `sma_monthend_restart(10)`. `max_restarts=1` is U-23;
after the second stop the account stays flat, which is how "waits for the user" is simulated.
`benchmark.py --project --futures-exposure X` turns `--strategy-returns` into index returns and
computes the gross per account size (whole contracts with `--contract-czk`, cash model, rf,
spread, optional `--match-benchmark` so the benchmark earns the same index return).
`tools/backtest/cz_tax.py` (Q-148) has a FIFO lot book with the 3-year test, yearly tax by kind
(securities, "jiná věc", interest; no offset across kinds, a net loss ignored, #7) and
`split_account_projection()`, a yearly model of an ETF leg held to the horizon plus a futures leg
taxed every year. It reproduces `benchmark.buy_and_hold` exactly when the ETF share is 1 (test).
It stays outside `benchmark.py` because U-21 approved only the cash model.

**Restart rule.** The harness matches run 20261217T0300 to the printed digit in CAGR, drawdown,
stop counts and end wealth (#9), which is a check of both codes. Small differences remain in two
derived columns: "share of windows with ratio ≥ 1" (that run compared floats exactly; a window
with no stop gives 1.000 ± 1e-16 here, so ACWI shows 22 % instead of 64 %) and the share of
windows with a stop (98.1 % vs 97.8 %, one window start convention). The user's rule R2-1 sits
between "never restart" and R2, as expected, but closer to R0 after 2010 (0.500 vs R0 0.467 and
R2 0.716), because every 10-year window after 2010 has two stops (mean 2.00), so the automatic phase ends early
(#10). In practice the user would restart after reviewing, so the numbers are a floor for "user
restarts late" and R2 is the ceiling for "user always restarts". The worst loss from start is
44.7 %, above the 36 % planned in run 20261217T0300, because of fills one day after the stop in
1929–1933 and October 1987 style gaps; the hold-out stayed at 21.2 %.

**Re-projections (point 4 of the slot).**
1. *Held index future (16/1800).* The new model gives nearly the same numbers (#11): that run
   already had the IBKR rule. Two parameter changes offset each other: financing now €STR instead
   of IBKR's benchmark (+0.1 point), and the split keeps margin plus 10 % of notional at IBKR
   instead of 10 % of the account (−0.1 to −0.2 point). Still 15 % to 24 % behind buy and hold.
2. *Trend bot at 1x (16/0900, as re-projected by 16/1800).* Margin plus buffer of a 1x book
   is about 20 % of the account, not 10 %, so the split yields 1.9 % instead of 2.23 % (#12).
3. *Equity plus trend overlay (17/0600, L4b).* This is where the tools matter. Run 0600 treated
   the whole account as futures taxed every year and assumed cash earns the overnight rate. A
   buildable version holds an ETF (exempt after 3 years) but must keep the margin and buffer for
   3x notional in cash at IBKR (#4), and that cash earns about zero below USD 100 000 NAV and
   below EUR 10 000 (#1). The equity exposure the ETF cannot carry has to come from index futures
   whose price already deducts €STR (#6). Net: the overlay pays the financing rate on about half
   the account without earning it back. The tax saving (#13) is real but smaller. The pre-
   registered expectation (split tax lifts the base case to roughly level) is **refuted**: the
   base case moves from −6 % (old) to −10 % (10 % buffer) or −6 % (5 % buffer) behind buy and
   hold at 500 000 CZK, and only the optimistic case ties at a 5 % buffer.

**Grid and break-even (futures, no exemption, 4 and 8 round trips, 3 years, 7 % scenario):**
break-even gross 8.14 % (203.4 bps per round trip) and 8.22 % (102.8 bps), with 20 % volatility
8.66 % and 8.75 %, the same at every size (`data/grid.txt`; the other scenarios there). These
are unchanged from run 20261217T0600, as the fix in #14 does not touch them. `--project` for the
held future with the new cash model, 15 % volatility, 1 to 10 years: `data/project_held_future.txt`
(P(above benchmark) after 10 years 17 % / 25 % / 25 % in the 7 % case with the split).

**Counter-arguments and limitations.**
- The overlay's margin need is modelled with FSXE's 9.6 % initial margin for all markets; bond
  and FX futures need less, crude more. A 5 % margin rate raises the ETF share and moves the base
  case to about −6 %, still behind.
- A margin loan against the ETF (securities-segment debit swept to the commodities segment) could
  keep the ETF at 100 %. Not modelled: IBIE's debit rate and whether a debit may fund futures
  margin were not checked in this run (new question).
- The mark-to-market year for futures income and the netting of futures with other "jiná věc"
  income remain unconfirmed (run 20261215T1800); the counter-search found nothing new.
- Interest is taxed as § 8 income here (own reading). It hardly matters: the interest is near zero.
- The restart numbers are a 100-year US sample and short other samples; all own, low.
- IBKR's own EUR example (NAV €80 000, cash €20 000: 0.843 %) is not reproduced with today's ECB
  EURUSD (it implies about 1.17); the example is dated 11 Dec with another rate, and the
  proportional rule itself is stated in words (#1). The tests use run 20261217T1200's inputs.

**Deviations from the pre-registration.** Hypotheses 1, 3 and 4 confirmed (cash model within
0.02 points; R2 reproduced exactly; R2-1 at 0.831 inside the expected 0.70 to 0.85 for the US
in-sample sample). Hypothesis 2 confirmed for runs 16/1800 and 16/0900 (the trend bot lost less
than the 1.5 to 2.5 points expected at 250 000 CZK only because 16/1800 had already applied the
IBKR rule) and **refuted for the overlay** (see point 3). Not pre-registered: the fix in #14 and
the `--match-benchmark` option, both found while building.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 IBKR EUR tier, proportional rule, no interest on commodities-segment cash | [1] raw text, grep of the archived excerpts | all four excerpts found verbatim | none |
| #7 ITA § 4(1)(u), § 10(1)(b), § 10(4), § 16(1) | [6] raw text, version 157 | verbatim | none |
| #6 cost of carry | [7] pdftotext p. 2 | verbatim (line break only) | none |
| Confidence caps | PROTOCOL 4.3 | own rows low; [3] undated FAQ capped medium; [7] 2019 primary-old medium | none |

Extra counter-evidence search (search log #10, #15): nothing says IBKR pays interest on
commodities-segment cash or accepts securities as futures margin; the IBKR page text has no
IBIE-specific exception. The tax counter-search (#11) found no authority on timing or kinds.
Tests: `python3 -m unittest test_accounts test_harness` 31 tests OK; `benchmark.py --selftest` ok.

## Implications for EvilTrade

- **D1:** no change in direction, but the last lead is weaker. The 15:00 Q-147 test should model
  the overlay as a split account with margin cash (`cz_tax.split_account_projection` and
  `FuturesCashModel`), not as one futures account taxed yearly with cash at the overnight rate.
  On today's inputs the overlay needs about +1.9 points a year of excess return at 2x notional to
  tie with buy and hold at any size, against a published post-2010 base of about +0.4 to +1.4.
- **D6:** the user's restart rule is implemented (`max_restarts=1`). Expect about half to five
  sixths of buy and hold's 10-year result for an equity-like bot when the user does not restart
  after the second stop; the worst historical loss from the start was 44.7 %, not 36 %.
- **D4:** an EUR-based IBKR account, not CZK (#2), and idle cash in an overnight-rate ETF
  wherever the strategy does not need it as margin.
- Questions for the user: None.

## Open questions

- 2026-12-18 | 20261218T0300_Futures-Cash-Restart-Split-Tax-Tools | Platforms and fees | D1, D4 | P2 | Can an IBKR Ireland account fund futures margin with a margin loan against a held ETF (securities-segment debit swept to the commodities segment), at what EUR debit rate, and does that beat cutting the ETF share in a split equity-plus-overlay account (run 20261218T0300 #13)?
- 2026-12-18 | 20261218T0300_Futures-Cash-Restart-Split-Tax-Tools | Backtesting and data | D6 | P3 | How did IBKR treat EUR cash in the negative-rate years 2015–2022 (negative credit interest above a threshold?), so that the cash model can be used in backtests of those years?
- 2026-12-18 | 20261218T0300_Futures-Cash-Restart-Split-Tax-Tools | Strategies | D1 | P2 | For Q-147: with real per-market margins (bond and FX futures far below FSXE's 9.6 %), how large is the ETF share of a 4- to 8-market overlay account, and how much of the +1.9-point break-even does that remove?

## Sources

1. Interactive Brokers Ireland, "Interest Rates", https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php, accessed 2026-12-18, official page.
2. Interactive Brokers Ireland, "Margin Requirements" (Margin Financing Charge), https://www.interactivebrokers.ie/en/trading/margin-futures-fops.php, accessed 2026-12-18, official page.
3. Interactive Brokers FAQ, "Cash sweeps", https://www.interactivebrokers.com/support/faq/content/cash-sweeps-1112354345, accessed 2026-12-18, official page (undated).
4. European Central Bank, €STR, series EST.B.EU000A2X2A25.WT, https://data-api.ecb.europa.eu/service/data/EST/B.EU000A2X2A25.WT, accessed 2026-12-18, official data.
5. European Central Bank, euro foreign exchange reference rates (CZK, USD), https://data-api.ecb.europa.eu/service/data/EXR/D.CZK+USD.EUR.SP00.A, accessed 2026-12-18, official data.
6. Zákon č. 586/1992 Sb., o daních z příjmů, version 157 (1 Aug to 31 Dec 2026), https://www.zakonyprolidi.cz/cs/1992-586, accessed 2026-12-18, full text.
7. Montréal Exchange, "Guide to the SXF roll" (2019), https://www.m-x.ca/f_publications_en/guide_to_sxf_roll_en.pdf, accessed 2026-12-18, full text.
8. Kenneth R. French data library (US daily and developed 3 factors), MSCI ACWI net index levels in EUR, ECB monthly EURCZK, via `runs/20261217T0300_Restart-Rule-After-DD-Stop/data/fetch_inputs.sh`, accessed 2026-12-18, official data (sha256 identical to that run; not committed).

Internal (reviewed runs, used as inputs and test targets): 20261216T0900, 20261216T1800,
20261217T0300, 20261217T0600, 20261217T1200, 20261215T1800.

Leads not accessed: CME Group "Calculating Fair Value" and "What is Equity Index Basis?" (blocked
for scraping); Deutsche Börse XEON product page (data rendered by script, not in raw HTML); any
Czech authority on when a non-business person's futures income arises.

Code changed in `tools/` (PROTOCOL 2 allows research runs to add or fix `tools/backtest/`; the
`benchmark.py` structure change is the one the user approved as U-21): `tools/backtest/futures_account.py`
(new), `tools/backtest/cz_tax.py` (new), `tools/backtest/test_accounts.py` (new, 16 tests),
`tools/backtest/harness.py` (restart, futures carry and cash model, initial weight),
`tools/backtest/README.md`, `tools/benchmark.py` (futures mode, selftest, the fix in #14).

## Review note (2026-12-18, review 20261218T2100)

IBKR Ireland's rate page re-opened at about 21:30 Prague (headless browser, currency selector): the structure quoted in rows 1 and 2 is confirmed, but the benchmark-linked rates have moved to EUR 2.111 % (BM − 0.5 %) and CZK 1.908 % (BM − 2 %). They move daily; no result of this run changes. `data/reproject.py` and `benchmark.py --selftest` reproduced identically; 46 unit tests in `tools/backtest/` pass.
