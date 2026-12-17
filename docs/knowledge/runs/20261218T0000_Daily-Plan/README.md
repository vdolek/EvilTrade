# Daily plan 2026-12-18

- Run: 20261218T0000_Daily-Plan
- Status: complete
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261217T2100_Daily-Review](../20261217T2100_Daily-Review/README.md) exists
  (`Status: complete`, commit 95435b0). It started late (start commit about 21:45) but finished.
- All six runs planned for 2026-12-17 exist and were set to `reviewed`, plus one ad-hoc run
  (20261217T1100, the user's question in the project chat), also `reviewed`. None is missing,
  `failed`, stuck `in progress` or `needs rework`; no `run/*` branch reported. Nothing to carry over.
- After the review the user answered **U-23 = (b)**: one automatic restart (month-end close back
  above the 10-month average), a second stop waits for his OK (commit 6c105e5). Today's runs use
  this rule wherever a 20 % stop is simulated.
- Standing user approvals that need a slot: U-21 (futures cash model in the tools, Q-128),
  restart rules in the harness (Q-146, to go with Q-128).

## Rationale

State after the 2026-12-17 review: D1 leans "no active bot beats buy and hold for this user"
(medium), unchanged since 2026-12-15 and confirmed by devil's-advocate runs in both directions.
End-of-research criteria are met except "no open P1": Q-147 (equity plus a trend overlay of micro
futures, the **only open lead that could flip D1**) and Q-143 (final synthesis, which waits for
Q-147). Today is therefore built as a **pipeline towards a credible Q-147 test**, so that the
2026-12-18 review can judge it and the 2026-12-19 plan can schedule the final synthesis:

1. 03:00 builds the tooling Q-147 needs (futures cash model, restart rule R2 per U-23, split-account
   tax), already approved by the user (U-21);
2. 06:00 decides whether the overlay may hold commodity futures at all (licence question);
3. 09:00 prepares free continuous-futures data for the overlay markets with roll handling;
4. 12:00 pins down the financing spread of micro index futures, on which the overlay's edge changes
   sign (0 % to 0.6 % a year);
5. 15:00 runs Q-147 itself, as today's devil's-advocate run (positive lean);
6. 18:00 tests the second slow lead from run 20261217T1100 that could beat buy and hold in return
   without futures (European small and mid cap tilt held over 3 years).

Slots run in separate sessions; each later slot reads the `complete` (unreviewed) output of the
earlier ones and marks what it takes from them as unreviewed (PROTOCOL 6.2). If an earlier slot
failed, the later one proceeds with stated fallbacks (see slot notes).

**Coverage (INDEX.md, last covered):** every pillar was covered on 2026-12-16 or 2026-12-17, so no
pillar is forced today by the 3-day rule. Backtesting and data and Infrastructure (both last
2026-12-16) must be covered by **2026-12-19**. Today: Backtesting and data 2 slots (03:00, 09:00),
CZ regulation and taxes 1, Platforms and fees 1, Strategies 2 (15:00, 18:00; the maximum).
Risk management (4 runs in the last 3 days) and Markets and products rest. **Infrastructure gets
no slot today and is due tomorrow** (Q-141 or Q-140; flagged for the next plan).

**Devil's advocate direction:** 2026-12-17 attacked a negative lean (leverage cannot beat buy and
hold; it survived, weakened). Today attacks a **positive** lean: "a granular equity plus
trend-overlay book of 4 to 8 micro futures beats buy and hold for this user after costs, Czech tax,
the IBKR cash rule and the 20 % stop with one restart". It is the right target because it is the
last optimistic hypothesis still standing (the 2026-12-17 review proposed exactly this framing),
and the run must try hard to break it before the synthesis relies on either answer.

**Value of information, in short:** 03:00 and 09:00 decide whether the Q-147 test is credible at
all (without them the overlay is judged on an all-futures tax model and a too-optimistic cash
model, 1 to 5 points a year off); 06:00 can remove gold and crude from the overlay (fewer, more
correlated markets, smaller diversification benefit) or open the § 7 route (tax drag up); 12:00
decides the sign of the overlay's net edge; 15:00 is the only slot that can flip D1 directly;
18:00 can add a second D1 candidate that needs no leverage and no futures. No slot is spent on
intraday execution details: D3 rules intraday out at all sizes and no devil's-advocate run is
challenging that today.

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261218T0300_Futures-Cash-Restart-Split-Tax-Tools` | Backtesting and data | Q-128 (U-21 approved), Q-146, Q-148 / D1, D6 | Implement and unit-test in `tools/backtest/` (and, for the cash model, `tools/benchmark.py` as approved by U-21) the futures account model (exposure × (index − financing) + the cash yield IBKR Ireland actually pays, idle cash split into an EUR overnight-rate ETF per run 20261217T1200), the restart rule R2 chosen by the user (U-23), and a run-level split-account tax helper (ETF leg with the 3-year time test, futures overlay taxed yearly); how much do they change the projections of runs 20261216T0900, 20261216T1800 and 20261217T0600? | no |
| 06:00 | `20261218T0600_Commodity-Futures-Licence-CZ` | CZ regulation and taxes | Q-150 / D7, D2, D1 | Does own-account trading of commodity futures (gold, crude) through IBKR Ireland by a Czech natural person, with no clients, need an investment-firm authorisation or another licence under ZPKT (§ 4b(1)(d) and the "provided as a business" condition) or MiFID II Art. 2, and would a licence requirement move the income to § 7 (GFŘ D-59)? | no |
| 09:00 | `20261218T0900_Free-Continuous-Futures-Data-Overlay` | Backtesting and data | Q-138, Q-147 / D6, D1 | Which free, licence-clean daily data can represent the 4 to 8 overlay markets (equity indices, gold, crude, 10-year government bonds, EUR/USD) back to at least 1990 with explicit roll handling (back-adjusted continuous series, roll dates and roll costs), how good is it (gaps, roll artefacts, look-ahead), and can a download script plus checksums and a roll module be added to `tools/backtest/`? | no |
| 12:00 | `20261218T1200_Micro-Futures-Financing-Spread` | Platforms and fees | Q-149 / D1, D4 | What implied financing spread over €STR / SOFR do Eurex micro EURO STOXX 50 / DAX and CME micro S&P 500 futures carry (from primary settlement prices, index levels, dividend expectations and rates, plus published studies of equity-futures basis), and does it put the overlay's net edge above or below zero? | no |
| 15:00 | `20261218T1500_DA-Equity-Plus-Trend-Overlay` | Strategies | Q-147 (P1) / D1, D3, D6 | Devil's advocate against the positive lean "equity 1x in a UCITS ETF plus a trend overlay of 4 to 8 micro futures at 1x to 2x notional beats buy and hold for this user": pre-registered on free data with 2010 onward as hold-out, after costs, financing spread, the IBKR cash rule, Czech tax on the overlay only, and the 20 % stop with one restart (U-23). Does the target survive? | **yes** (positive lean) |
| 18:00 | `20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold` | Strategies | Q-155 / D1, D3, D2 | Does a slow, cost-aware long-only tilt (value plus profitability, optionally momentum) in European small and mid caps, rebalanced rarely and held mostly over 3 years (tax-exempt), beat VWCE in return at 250 000 to 1 000 000 CZK after spreads, costs and Czech tax, judged on post-publication evidence and a pre-registered own test on free factor data? | no |

## Slot notes

### 03:00 Futures cash model, restart rule and split-account tax in the tools (Q-128, Q-146, Q-148)
- Repeated question: Q-128 and Q-146 were proposed by runs 20261216T1800 and 20261217T0300.
  **New:** the user approved the structure change (U-21, 2026-12-17) and chose the restart rule
  (U-23 = b, 2026-12-17 21:23); run 20261217T1200 added the cash facts (no interest on
  commodities-segment cash, idle cash in an overnight-rate ETF, buffer 12 % vs 26 %).
- Sub-questions: (1) Implement the futures account model with IBKR Ireland's interest rule
  (nothing on the first EUR 10 000, NAV-proportional below USD 100 000; check the live page and
  date it) and the ETF cash split; unit tests that reproduce the hand calculations of run
  20261217T1200. (2) Implement R2 (one automatic restart on a month-end close back above the
  10-month average, peak reset, second stop = flat until the user) and check it reproduces run
  20261217T0300's R2 numbers. (3) A run-level split-account tax helper (Q-148); a structure change
  of `benchmark.py` beyond U-21 is not approved, so keep the tax split outside it and say so.
  (4) Re-project the three earlier futures designs and report the change.
- Sources: IBKR Ireland interest and margin pages (primary, dated), Income Tax Act § 4 and § 10
  (zakonyprolidi.cz), runs 20261216T1800, 20261217T0300, 20261217T1200, existing tests.
- Value of information: no decision flips by itself, but without it the 15:00 Q-147 test would be
  judged on a model that is 1 to 5 points a year too optimistic (cash) and taxes the ETF leg wrongly.
- Fallback for 15:00 if this run fails: use run-level scripts with the same rules, stated.

### 06:00 Licence for own-account commodity futures (Q-150)
- New question (run 20261217T0900).
- Sub-questions: (1) What exactly does ZPKT § 4b(1)(d) (and the MiFID II Art. 2(1)(d) and (j)
  exemptions it implements) say about dealing on own account in commodity derivatives, and does
  "investiční služba poskytovaná podnikatelsky" catch a private person with no clients at all?
  (2) Has the CNB or ESMA (Q&A, guidance, decisions) said anything about natural persons trading
  commodity futures for themselves? (3) If a licence were needed, would GFŘ D-59 route the income
  to § 7 (with social and health insurance)? (4) Practical answer for the overlay: may it hold gold
  and crude futures, and if not, which overlay markets remain (equity indices, rates, FX futures)?
- Sources: zakonyprolidi.cz (ZPKT, ITA), EUR-Lex (MiFID II, Delegated Regulation 2017/565 and RTS
  on the ancillary exemption), cnb.cz, ESMA Q&A, DirectCase for Czech case law and CNB decisions.
- Value of information: "licence needed" removes commodities from Q-147 (less diversification,
  smaller overlay benefit) or adds a § 7 tax drag; "no licence" removes a silent blocker of the
  overlay and of D7.

### 09:00 Free continuous futures data for the overlay (Q-138, input to Q-147)
- Repeated pillar topic: run 20261216T0600 surveyed free data (mostly index and crypto data;
  Stooq unreachable and Yahoo rate-limited in run 20261217T1800). **New:** the specific overlay
  markets, roll handling, and a reusable download script and roll module (Q-138), so that the 15:00
  run can test on real futures-like series, not only on index proxies.
- Sub-questions: (1) Which free, licence-clean sources cover each overlay market back to 1990 or
  earlier (e.g. central bank and FRED series for rates and FX, LBMA / FRED for gold, EIA for crude
  spot, index providers; exchange settlement history where free)? (2) How to approximate futures
  returns from spot plus carry (rates, dividends, storage / convenience yield), and how large is
  the error for each market? (3) Data quality checks (gaps, time zones, look-ahead, survivorship).
  (4) Commit script, checksums and a roll / carry module in `tools/backtest/` with tests; no
  licensed raw data in the repository.
- Sources: data providers' official licence and documentation pages, FRED, ECB SDW, EIA, CME / Eurex
  settlement data pages, peer-reviewed papers that construct futures returns from spot (e.g. the
  time-series momentum literature's data appendices).
- Value of information: decides whether Q-147 can be tested on its real market set or only on a
  reduced, more equity-heavy set (weaker diversification, lower expected overlay benefit).
- Fallback for 15:00 if this run fails: index and spot proxies with a stated carry approximation.

### 12:00 Financing spread of micro index futures (Q-149)
- New question (run 20261217T0600), suggested P3 by the review; **raised in today's plan** because
  run 20261217T0600 found the overlay's edge changes sign between 0 % and 0.6 % a year of financing
  spread, which makes it decisive for the only open D1 lead. Q-152 (IBIE segments, P2) stays open
  for a later Platforms slot.
- Sub-questions: (1) Implied financing (basis minus expected dividends) of Eurex FESX/FSXE, FDAX/FDXS
  and CME ES/MES over €STR / SOFR from primary settlement prices on several dates. (2) Published
  evidence on the equity-futures basis premium (e.g. BIS and central bank work on the futures-
  implied repo spread, its level and its spikes in stress). (3) Roll cost per quarter at micro
  sizes. (4) Net effect on the overlay and on a held-future design in `benchmark.py` terms.
- Sources: Eurex and CME settlement data (official pages), STOXX / S&P dividend points data where
  public, ECB €STR and NY Fed SOFR, BIS Quarterly Review and central-bank working papers.
- Value of information: a spread near 0.6 % a year or higher would kill the overlay's net edge and
  strengthen D1; near zero leaves it alive for 15:00.

### 15:00 Devil's advocate (positive lean): equity plus trend overlay (Q-147)
- Repeated lead: run 20261217T0600 found the 58-market AQR trend factor as an overlay added +0.9 to
  +1.4 points a year before tax; run 20261216T0900 found a self-run trend bot alone fails.
  **New:** a granular, buildable version (4 to 8 micro futures, the user's account sizes), on free
  data with a pre-registered hold-out, with the tools and inputs from 03:00, 06:00, 09:00 and 12:00.
- Sub-questions: (1) Strongest published evidence that a small trend overlay (few markets) keeps the
  diversified factor's benefit, and the post-2010 record of managed futures (independent of AQR).
  (2) Pre-register 2 to 4 variants (markets, lookback, overlay size 1x / 2x, volatility target),
  with 2010 onward as hold-out, and log every trial in `trials.md`; report the deflated Sharpe ratio.
  (3) Net comparison with buy and hold after costs, financing spread (12:00), IBKR cash rule and
  split tax (03:00), and the 20 % stop with one restart (U-23); `--project` for 250 000, 500 000
  and 1 000 000 CZK. (4) Does the target survive, and if so at what leverage (above 1x live needs
  the user's OK)?
- Sources: peer-reviewed managed-futures and time-series momentum papers (JFE, JPM, FAJ),
  SG CTA / BarclayHedge index methodology pages only as data descriptions, today's earlier runs
  (unreviewed), `tools/backtest/`.
- Value of information: if the target survives, D1 changes from "no" to "a 1x to 2x overlay may
  beat buy and hold", and U-18 sizing plus a leverage question go to the user; if it fails, the
  last P1 lead closes and the next plan schedules Q-143 (final synthesis) and the direction
  conversation (U-13 a).

### 18:00 European small and mid cap tilt held over 3 years (Q-155)
- New question (run 20261217T1100). Partly related to the factor-ETF runs of 2026-12-13 (long-only
  ETF rotation); **new** is the direct small/mid-cap stock tilt held past the 3-year time test, so
  that the gain is tax-exempt while VWCE's is too, at the new account sizes.
- Sub-questions: (1) Post-publication, net-of-cost evidence for value, profitability and momentum
  in European small and mid caps (peer-reviewed, incl. replication studies), and the size of
  realistic spreads for orders of 5 000 to 50 000 CZK per name. (2) A pre-registered own test on
  free factor data (Ken French developed-Europe factors or AQR data sets, licence permitting) with a
  hold-out and an explicit cost and turnover model; log in `trials.md`. (3) How many names and which
  rebalancing rhythm keep most of the gain tax-exempt (holding periods over 3 years)? (4) Does it
  beat VWCE in return after everything, or only reduce correlation?
- Sources: peer-reviewed asset-pricing papers (JF, JFE, RFS), Ken French data library documentation,
  broker price lists for European exchanges at IBKR, Income Tax Act § 4.
- Value of information: a survivor would give D1 a second, lower-risk "yes" candidate that needs no
  futures, no leverage and no § 7 risk; a failure narrows the synthesis to "buy and hold".

## Notes for the next plan

- Infrastructure is due by 2026-12-19 (3-day rule): Q-141 (operational core on the IBKR paper
  account, or defer) or Q-140.
- If Q-147 is reviewed on 2026-12-18, schedule Q-143 (final synthesis) on 2026-12-19.
- Q-152 (IBIE segments and liquidation with an ETF in the account) remains the open Platforms P2.

## New Inbox questions

None. All questions raised while planning are already in the tables (Q-149's priority change is
proposed here, not edited).

## Questions for the user

None from this plan.
