# Minimum account size per candidate strategy, and parallel small test accounts

- Run: 20261215T1500_Min-Account-Size-Parallel-Tests
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-091   Decisions: D6, D5, D1 (also D4, D3)
- Research question: What is the minimum sensible account size for each candidate active
  strategy (contract sizes, minimum fees, leverage limits, diversification, data costs), can
  several strategies be tested in parallel on small accounts of 1 000 to 5 000 CZK each, and
  what test size and scaled size should the research recommend for the user to confirm?
- Devil's advocate: no
- Length: about 3 500 words outside tables, above the soft limit, because the user asked for one
  concrete recommendation covering all families, venues and the parallel-test idea together;
  splitting by family would have left the recommendation without its comparison.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. Minimum sensible sizes differ by an order of magnitude per family: (a) ETF or single-stock
     rules at a zero-commission broker with fractions (Trading 212) are cost-feasible from about
     1 000 CZK, but live automation there is not permitted, so an autonomous version needs IBKR,
     where minimum commissions (about EUR 1.25 per order) and the USD 500 market-data threshold
     push the sensible size to roughly 20 000 to 50 000 CZK; (b) spot crypto at a MiCA venue is
     feasible from a few thousand CZK (tiny minimum order sizes) but fees of 0.4 % to 0.8 % a side
     dominate at that size; (c) any index-futures strategy needs at least about 100 000 to
     150 000 CZK so that one micro contract is not more than about 1x to 1.5x leverage, i.e. it is
     at or above the user's maximum; (d) options strategies do not fit at all except
     defined-risk spreads.
  2. Several parallel 1 000 to 5 000 CZK tests can validate **mechanics** (order flow, fills,
     reconciliation, tax records) and measured costs per fill, but not profitability; they do not
     help the edge question and they add trials to the trial register (D6 A1), so parallel tests
     are useful only for mechanics of strategies that have already passed the historical gate.
     Expected: only spot crypto and the Trading 212 demo/inform designs fit the user's test size;
     futures cannot be tested live at any test size.
  3. Recommendation expected: since today's earlier runs (unreviewed) found no family with a
     reachable net edge, the research should recommend **no scaled active account yet**; if the
     user wants a mechanics test anyway, one account of about 5 000 CZK (or the Trading 212 demo,
     cost 0) rather than several, and a scaled size of 50 000 CZK only for a strategy that passes
     the historical gate, with a hard loss limit.
- **Why this prior:** reviewed runs found that the 1 000 to 5 000 CZK test can only check
  mechanics (D6, U-7), that IBKR minimums bite below about 30 000 CZK per order (D4), and the
  unreviewed runs of today (20261215T0300, T1200) report one FSXE contract at about 149 000 CZK
  and IBKR data off below USD 500. Risk-of-ruin theory says that with a fixed contract size and a
  small account, one loss streak ends the test.
- **What would refute or change it:** (a) a broker accessible to a Czech resident offering
  index exposure in units much smaller than a micro future without CFD-type risk (for example
  fractional futures, nano contracts, or exchange-traded micro products in the EU), which would
  lower the futures minimum to the test size; (b) IBKR or another autonomous-API broker without
  meaningful minimum fees or data thresholds; (c) evidence that small live samples can measure
  cost per fill precisely enough in a few dozen trades, making several parallel tests clearly
  worth it; (d) evidence that parallel strategy tests do not inflate false discoveries when
  pre-registered (which would weaken my "adds trials" argument).
- **Search plan:**
  - Official contract specs and margins: Eurex FSXE / Micro-DAX, CME MES/MNQ and the newer
    "micro" or "nano" products (e.g. CME Micro Bitcoin, Coinbase Derivatives nano), IBKR margin
    pages, IBKR account minimums (margin account equity, futures permission), ESMA leverage
    limits (CFD product intervention, for comparison only).
  - Venue minimums: Trading 212 minimum order and fractional rules, Kraken Pro minimum order
    sizes, Coinmate minimums and fees, IBKR minimum commissions for ETFs and crypto.
  - Peer-reviewed or textbook sources on risk of ruin and position sizing (Kelly 1956; MacLean,
    Thorp and Ziemba on fractional Kelly), on the minimum track record length (Bailey and
    López de Prado), and on multiple testing (Harvey and Liu; deflated Sharpe ratio).
  - Statistics of measuring trading costs: how many fills are needed to estimate slippage with
    useful precision (own calculation from measured spread dispersion where available).
  - Counter-searches: "small account futures fractional EU retail", "nano futures Europe retail",
    "multiple strategies small accounts diversification benefit", evidence that small live tests
    are informative ("paper trading vs live slippage difference").
  - Benchmark: `tools/benchmark.py` grid and `--project` for the minimum size per family,
    exemption 0 for derivatives.

## TL;DR

The account-size wall depends on the instrument, and only two cases fit the user's test range
of 1 000 to 5 000 CZK: orders entered by hand at Trading 212 (no fixed fee, about EUR 1 minimum)
and spot crypto at Kraken or Coinmate (minimum about EUR 5, but 0.4 % to 0.8 % a side). An
autonomous ETF bot at IBKR is sensible from about 50 000 CZK (the EUR 1.25 minimum commission
costs 15 % a year of a 5 000 CZK account at 12 round trips, 2 % at 50 000), and real-time data
switches off below USD 500 (about 11 400 CZK). Index futures got smaller in August 2026 (CME
E-nano, about 34 000 to 87 000 CZK per contract, listed at IBKR Ireland for USD 0.25), but at
the test sizes one contract is still 7x to 44x leverage, which with ordinary index volatility
wipes out the account in a large share of years. Several parallel test accounts are neither
possible (Trading 212 allows one account) nor useful: a few dozen fills measure costs, but with
4 zero-skill strategies run for a year the best one is expected to show a Sharpe ratio of about
1 by luck alone. Recommendation for the user to confirm: no live money test of an active
strategy until one passes the historical gate; mechanics on the free demo or paper account; one
live test of at most 5 000 CZK at one venue; a scaled size of 50 000 CZK, and for any futures
strategy at least the notional of one contract (leverage at most 1x).

## Key findings

FX: CNB fixing 15 Dec 2026, EUR 24.490, USD 22.815 CZK [6]. Calculations in
[`data/benchmark_runs.txt`](data/benchmark_runs.txt), [`data/grid.txt`](data/grid.txt),
[`data/size_and_ruin.py`](data/size_and_ruin.py) / [`data/size_and_ruin.txt`](data/size_and_ruin.txt),
[`data/projection_ibkr_size_effect.txt`](data/projection_ibkr_size_effect.txt).

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | IBKR Ireland individual account: "Account Minimums USD 0.00", "Inactivity Fees USD 0.00"; TWS API and REST API over the internet "USD 0.00 per month minimum commission". No fixed account cost blocks a small IBKR account. | [1] | Individual accounts table; Enhanced Network Connections, Gateway (Internet) | primary | high |
| 2 | IBKR market data needs "USD 500.00" minimum equity for an individual; below it data is "turned off" (USD 500 = 11 408 CZK). CME Real-Time L1 "USD 1.55" a month; Eurex Core L1 "Fee Waived". | [2], [6] | Minimums table; general notes; North America and Europe tables | primary | high |
| 3 | IBKR Germany (Xetra) stocks and ETFs: Tiered "0.05% of Trade Value", "Minimum per order" "EUR 1.25"; Fixed SmartRouting minimum "EUR 3.00"; fractional shares minimum EUR 1.25. The Tiered minimum binds up to an order of EUR 2 500 (about 61 000 CZK). | [3] | Germany table and examples | primary | high |
| 4 | Cost drag of an autonomous IBKR ETF bot at 12 round trips a year (min EUR 1.25 = 30.6 CZK per order, half-spread 0.02 %): 37.2 % a year at 2 000 CZK, 15.2 % at 5 000, 6.9 % at 11 408, 4.2 % at 20 000, 1.95 % at 50 000, 1.21 % at 100 000; break-even gross 43.4 %, 22.4 %, 14.6 %, 12.0 %, 9.9 %, 9.2 % against the 7 % benchmark over 3 years. Trading 212 with app orders: 0.48 % and 8.53 % at every size. | own from #3, BENCHMARK.md | `data/benchmark_runs.txt` A, C; `data/grid.txt` | own (recomputes primary inputs) | medium |
| 5 | CME began trading E-nano equity index futures on 24 Aug 2026, one tenth of Micro E-mini: NES "$0.50 × S&P 500" (notional "$3,826.43" at 7,652.86), N2K "$0.50 × Russell 2000" ("$1,497.54"), NDOW "$0.05 × DJIA" ("$2,670.86"); MES "$38,264.30". | [8] | First paragraph and contract table | secondary | medium |
| 6 | IBKR Ireland lists "E-Nano Futures" (NES, NNQ, N2K, NDOW) in the US futures table at "USD 0.25 /contract" (≤ 1 000 contracts a month) plus fees to offset exchange and regulatory fees. Whether a Czech retail client can trade them depends on a PRIIPs KID (not checked). | [4] | US table, E-Nano/E-micro product group | primary | high (listing and fee); open (KID) |
| 7 | Eurex Micro-EURO STOXX 50 (FSXE): "EUR 1" per index point, minimum price change 0.5 points = EUR 0.50. At about 6 075 points one contract is about 149 000 CZK of exposure (index level from unreviewed run 20261215T1200). | [7] | Contract values and price gradations | primary (spec); own (notional) | high (spec), low (notional) |
| 8 | Notional of one contract against the account: NES 87 300 CZK = 17.5x at 5 000 CZK, 1.7x at 50 000, 0.9x at 100 000; N2K 34 166 CZK = 6.8x / 0.7x / 0.3x; NDOW 60 936 CZK = 12.2x / 1.2x / 0.6x; FSXE 148 777 CZK = 29.8x / 3.0x / 1.5x. No index future is below 1x at the test sizes. | own from #5, #6, #7, [6] | `data/size_and_ruin.txt` part 1 | own | low (CME levels from August 2026) |
| 9 | One fixed contract held a year (fat-tailed daily returns, no drift): at 18 % index volatility the chance of losing half the account is 0.1 % at 1x, 12 % at 2x, 31 % at 3x, 67 % at 7x and 85 % at 17x; the chance of losing everything is 40 % at 7x and 72 % at 17x (25 % volatility, as for the Russell 2000: 1 %, 26 %, 47 %, 76 %, 88 %; to zero 56 % at 7x). Margin calls come earlier. | own | `data/size_and_ruin.txt` part 2 | own | low |
| 10 | Kraken: BTC "trade minimum" 0.00006 BTC in the table, while the text example says "0.0001 BTC or larger"; EUR orders "5 EUR or larger". Kraken Pro tier 1 spot "0.40%" maker, "0.80%" taker. | [9], [10] | Minimums table and trade examples; fee tier table | primary | high (fees), medium (minimum: own pages differ) |
| 11 | Coinmate: Advanced Trading below EUR 10 000 a month "0.60%" taker, "0.40%" maker; CZK bank deposit "0", withdrawal "75 CZK"; Quick Buy commission "targeted at 1.5%". | [11] | Advanced Trading fees; Deposit & withdrawal; Quick Buy | primary | high |
| 12 | IBKR crypto (zerohash): "0.18% * Trade Value", minimum "USD 1.75 , but no more than 1% of Trade Value" (so 1 % a side on orders below about 4 000 CZK, 0.18 % from about 22 000 CZK). | [5] | Crypto commissions table | primary | high |
| 13 | A spot-crypto rule at 12 round trips a year costs about 10.8 % of the account a year at Kraken tier 1 maker (break-even 18.9 % gross against 7 % over 3 years) at every size; at IBKR 24 % (orders under about 4 000 CZK), 19 % (5 000 CZK) or 4.3 % (from about 22 000 CZK). Coinmate adds the 75 CZK withdrawal: 14.6 % at 2 000 CZK, 10.9 % at 100 000. | own from #10 to #12 | `data/benchmark_runs.txt` D, D2, E | own (recomputes primary inputs) | medium |
| 14 | Trading 212: "No. It is not allowed to have two separate accounts on our platform." Parallel test accounts at Trading 212 are therefore impossible; strategies would have to share one account. | [17] | Article body | primary | high |
| 15 | The minimum track record length grows as the Sharpe ratio falls and with skew and fat tails; "a 2.73 years track record is required for an annualized Sharpe of 2 to be considered greater than 1 at a 95% confidence level." Applied (own, normal returns): to show that a strategy's true Sharpe ratio is above 0 at 95 % takes about 11 years at an observed 0.5 and about 30 years at 0.3. | [13] | Sections 4 and 5; `data/size_and_ruin.txt` part 4a | peer-reviewed + own | medium (method), low (application) |
| 16 | The expected maximum Sharpe ratio of several trials "is greater than zero, even if the true SR is zero" and grows with the number of trials. Applied (own): 4 zero-skill strategies run in parallel for 1 year produce a best annual Sharpe of about 1.05 by luck (0.61 after 3 years); the chance that at least one looks significant at 5 % is 18.5 % (26.5 % with 6). | [14] | p. 7 to 8 (eq. 1); `data/size_and_ruin.txt` part 4b | peer-reviewed + own | medium (method), low (application) |
| 17 | Betting the whole capital each time maximises expected wealth but the gambler "would be broke with probability one if he continued indefinitely"; Kelly instead bets a fraction. Full Kelly "can be very risky in the short term", and because of errors in mean estimates "the size of the wagers should be reduced"; practitioners "sharply reduce risk as their drawdown increases". | [15], [16] | Kelly p. 919; MacLean, Thorp, Ziemba p. 1 and last page | copy (peer-reviewed / journal) | medium |
| 18 | ESMA (2018): 74 % to 89 % of retail CFD accounts lose money; retail CFD leverage capped at 20:1 for major indices. CFDs would allow index exposure in small units, but stay excluded (user constraint, tax as derivatives, this base rate). | [12] | p. 1; p. 2, measure 1 | primary-old | medium |

Every row has its excerpt in [`data/sources.md`](data/sources.md).

## Analysis

### Minimum sensible size per family

"Sensible" here means three conditions together: (a) the fixed costs (minimum commissions,
data) take less than about 1 point a year of the account at the strategy's turnover, (b) the
position can be built without leverage above 1x, and (c) the venue's own thresholds are met.
The candidates are those that earlier runs kept alive as possibilities, not strategies with a
proven edge: today's runs 0300 to 1200 (unreviewed) found no family with a reachable
post-publication edge, so this is a "what it would take" table.

| Family and venue | Binding constraint | Minimum sensible size | Fits 1 000 to 5 000 CZK? |
|------------------|--------------------|-----------------------|--------------------------|
| ETF or share rule, orders entered by the user at Trading 212 | none (fee 0, about EUR 1 minimum) | about 1 000 CZK | yes, but not autonomous (D4) |
| ETF or share rule, Trading 212 API | live automation not permitted; per-trade FX 0.15 % if paid in CZK (#4: 4.1 % drag at 12 round trips) | demo only (0 CZK) | demo only |
| ETF rule, autonomous at IBKR Ireland | EUR 1.25 minimum per order (#3, #4); data off below USD 500 if the design needs real-time quotes (#2) | about 50 000 CZK (drag 1.95 % at 12 round trips, 0.65 % at 4); 20 000 CZK costs 4.2 % and 1.4 % (`benchmark_runs.txt` C) | no (15 % drag at 5 000 CZK and 12 round trips) |
| Spot crypto, Kraken Pro or Coinmate | percentage fee, not size: 0.4 % to 0.8 % a side (#10, #11, #13); Kraken bot permission unclear (unreviewed run 1200) | about EUR 5 per order technically; economically no size is sensible above about 2 to 4 round trips a year | yes, technically |
| Spot crypto, IBKR | USD 1.75 minimum capped at 1 % (#12) | about 22 000 CZK per order (fee 0.18 %) | no (1 % a side) |
| Index futures, CME E-nano at IBKR | notional of one contract (#5, #8); KID unknown (#6); CME data USD 1.55 a month | N2K about 35 000 CZK, NDOW about 61 000, NES about 87 000 CZK for leverage of at most 1x | no (7x to 44x) |
| Index futures, Eurex micro at IBKR | notional (#7, #8) | about 150 000 CZK, above the user's maximum | no |
| Index options | contract covers 600 000 CZK or more (unreviewed run 1200) | not feasible within 100 000 CZK | no |
| CFDs | excluded (#18, user constraint) | n/a | n/a |

Two points deserve emphasis. First, the E-nano contracts are new information against my
pre-registered expectation of "at least about 100 000 to 150 000 CZK" for futures: the Russell
2000 E-nano brings unleveraged index-futures exposure down to about 35 000 CZK and the S&P 500
E-nano to about 87 000 CZK. Second, this does not rescue the test sizes. With one contract the
position is binary (0 or 1 contract), so a 50 000 CZK account holds either 0x or 0.7x of
Russell 2000 or 0x or 1.7x of S&P 500; volatility targeting or partial signals are impossible
until the account holds several contracts. Futures do not fit any test account and fit the
scaled account only as a single, coarse position.

### Risk of ruin at the user's limits

The user allows the test capital to be lost but not the real account (constraint of
2026-12-14). Kelly's result [15] and its modern reading [16] say the same as the simulation
(#9): with leverage of about 3x or more on an equity index, a year with a 50 % drawdown is
likely (31 % to 47 %), and at the 7x to 17x that one futures contract implies at 5 000 CZK,
losing everything within a year is more likely than not at 25 % volatility. That is gambling
under the project rules (PROTOCOL 4.5: no unhedged leverage as a core strategy). For the scaled
account the limit should be leverage of at most 1x at entry, which with one contract means an
account at least as large as the contract's notional, plus a pre-registered drawdown stop (D6
and run [20261214T1800](../20261214T1800_Panic-Guard-Reentry-Rule/README.md) on re-entry).
Below 1x the chance of a 50 % account loss in one year is under 1 % in the simulation, about
the same as holding the ETF.

### Can several small accounts run strategies in parallel?

The user's idea (2026-12-14) has three parts: run several strategies at once, on small
accounts, to see which works.

1. **Several accounts.** Trading 212 forbids a second account (#14). IBKR lets an individual add
   users to one account; whether one person can hold several linked accounts was not
   confirmed (search log #32). Separate accounts are also unnecessary: a bot can tag each
   order with a strategy id and keep a ledger per strategy inside one account. At IBKR each
   separate account would need its own USD 500 for data (#2).
2. **Measuring costs and mechanics.** This is what a small live test can do (D6, U-7), and it
   needs few fills: about 16 fills measure a crypto or micro-futures cost per fill within about
   ±5 bps or ±0.5 bps, about 60 to 100 fills an ETF cost within ±0.5 to ±1 bp (#4c in
   `size_and_ruin.txt`, own, assumed dispersion). One account with one strategy at about
   monthly turnover reaches that in one to four years for ETFs, or faster with a few extra
   cost-measurement orders; parallel accounts add nothing that more orders in one account
   would not give.
3. **Seeing which strategy works.** This is what parallel small tests cannot do, and the
   attempt is harmful. A one-year live record cannot show a realistic edge (#15: 11 years for
   an observed Sharpe of 0.5); worse, with four strategies and no edge at all, the best of them
   is expected to show a Sharpe ratio of about 1 after a year (#16). Picking "the one that
   worked" from parallel tests is exactly the selection bias the deflated Sharpe ratio corrects,
   and every strategy run live counts as a trial in the register (D6 A1).

Absolute costs are small: four strategies at IBKR with 12 round trips each cost about
4 × 24 × 30.6 = 2 940 CZK a year in minimum commissions, a lot relative to 5 000 CZK each but
affordable as a "tuition fee". The problem is not cost; it is that the result cannot be read.

### Recommendation for the user to confirm

1. **No live money in an active strategy until one passes the historical gate** of D6
   (pre-registered rule, honest trial count, deflated Sharpe ratio, net of costs and tax).
   Today no candidate has passed it.
2. **Mechanics first at zero cost:** the Trading 212 demo with a practice key (permitted for
   full automation, D4) or an IBKR paper account, for the bot's order flow, reconciliation,
   kill switch and tax records.
3. **Test size, when a candidate exists:** one live account at the venue the strategy will use,
   at most **5 000 CZK**, one strategy (two at most, both pre-registered and counted as trials),
   judged only on mechanics and measured cost per fill, with a loss cap equal to the test
   capital. For an autonomous IBKR ETF design that means accepting about 730 CZK a year of
   minimum commissions (12 round trips); for futures there is no test size (use the paper account).
4. **Scaled size: 50 000 CZK** for ETF or crypto designs (IBKR minimum fees cost about 2 % a
   year at 12 round trips, 0.65 % at 4); **for a futures design at least the notional of one
   contract** (about 35 000 CZK for N2K, 87 000 CZK for NES; FSXE does not fit 100 000 CZK at
   1x), leverage at most 1x at entry and a pre-registered drawdown stop.

### Strategy evidence checklist (PROTOCOL 4.4)

This run does not assess a strategy's profitability; it assesses where sizes bind. Points 1 to
6 are not applicable. Point 7: instruments in the table above (E-nano KID not checked). Point
8: the table above. Point 9: break-evens in #4 and #13 and the grid in `data/grid.txt` (at
12 round trips the IBKR ETF bot needs 1.1 % gross at 100 000 CZK in the 0 % scenario and 9.2 %
in the 7 % scenario over 3 years; with 20 % volatility 2.1 % and 9.8 %). Point 10: no new
return estimate; the size effect for a no-edge strategy at IBKR (12 round trips, 7 % gross,
10 years, `data/projection_ibkr_size_effect.txt`, low confidence): 2 000 and 5 000 CZK end at
0 CZK (fixed fees exceed the account), 11 408 CZK becomes 11 465 CZK, 50 000 CZK becomes 77 450
CZK and 100 000 CZK 162 941 CZK, against 22 058, 96 679 and 193 358 CZK for the benchmark.

### Counter-arguments and limitations

- **Smaller futures keep coming.** CME cut contract size twice (micro, then E-nano); Eurex may
  follow. If a Eurex nano or a cheaper European small contract appears, the futures minimum
  falls further. The leverage argument at 5 000 CZK still holds until a contract is below about
  5 000 CZK of notional.
- **Fill dispersion is assumed**, not measured (2 to 10 bps standard deviation per fill). If real
  dispersion is larger, more fills are needed; that argues for one test with more orders, not
  for more accounts.
- **The ruin simulation is simple:** one fixed contract, no drift, Student-t df 4, no margin
  calls, no gaps over weekends beyond the t tails. Margin calls make losses happen earlier, not
  less often.
- **E-nano data are from a vendor page** (CQG) because CME blocks automated access; index levels
  are from August 2026; IBKR's E-nano fee excludes exchange fees, which may be large relative to
  a USD 0.25 commission on a USD 1 500 contract.
- **Paper versus live gap.** A Review of Finance study reported in search results (not opened)
  finds tradable factor portfolios trail paper ones by 2 to 4 points a year, for retail and
  institutions alike. If that gap is large for the bot's design, a live cost test matters more,
  which supports item 3 of the recommendation but not parallel accounts.
- **Deviations from the pre-registration.** Prior confirmed for ETFs, crypto, options and the
  parallel-test question. Refuted in part for futures: E-nano contracts (about 35 000 to 87 000
  CZK) are smaller than my 100 000 to 150 000 CZK expectation, so a single-contract futures
  strategy fits the scaled range at 1x; it still does not fit any test size. IBKR has no account
  minimum or API minimum at all (better than I assumed); the USD 500 data threshold only matters
  for designs that need real-time data.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #3 IBKR Germany minimum EUR 1.25 Tiered, EUR 3.00 Fixed | [3] raw text, Germany table, re-read | Matches: "Minimum per order (shares) EUR 1.25 EUR 3.00 EUR 4.00 EUR 6.00 EUR 3.00" | none |
| #6 IBKR lists E-Nano (NES, N2K, NDOW) at USD 0.25 | [4] raw text re-grepped | Matches the product-group line and "≤ 1,000 USD 0.25 /contract"; exchange fees separate | added "plus fees" and KID caveat |
| #2 USD 500 data minimum | [2] raw text re-read | Matches "Individual (unless listed below) USD 500.00" and "turned off" note | none |
| #5 E-nano multipliers | [8] raw text re-read | Matches the table; source is a vendor news page, so capped at medium (secondary) | confidence medium |
| Confidence caps | all rows | Own calculations ≤ medium and only where they recompute primary inputs (#4, #13); simulation and leverage rows low; copies ≤ medium | #15, #16 split into method (medium) and application (low) |

Extra counter-evidence search (search log #39): looked for an IBKR Ireland minimum equity or
permission barrier for retail futures that would raise the futures minimum further. Found only
BaFin rules for German-domiciled clients (free-cash margin, loss capped at allocated margin)
and US-only figures from non-allowed sites; no evidence changes the conclusion.

## Implications for EvilTrade

- **D6 (validation):** strengthens "a small live test checks only mechanics and costs". New:
  parallel tests of several strategies should not be used to choose a strategy (expected best
  Sharpe about 1 by luck with 4 strategies in a year); each live strategy is a trial in the
  register; one test account at one venue is enough, and at Trading 212 only one account is
  allowed. Suggested amendment: "at most two pre-registered strategies in the live test, both
  counted as trials; selection only by historical evidence".
- **D1 (active part):** unchanged; this run supplies the size thresholds the user asked for.
- **D4 (platform):** IBKR has no account or API minimum; the binding limits are the EUR 1.25
  commission minimum, the USD 500 data threshold and contract sizes. CME E-nano at IBKR is the
  smallest index-futures route found (KID to be checked).
- **D3 / D2:** futures, if ever used, only at 1x on the scaled account with E-nano contracts
  (Russell 2000 or S&P 500 exposure, not the global benchmark), never on the test account.
- **D5:** unchanged.
- **Benchmark:** at 12 round trips an autonomous IBKR ETF bot needs 9.9 % gross at 50 000 CZK
  and 22.4 % at 5 000 CZK to match the 7 % benchmark over 3 years (exemption 0, U-14).

Questions for the user:
1. Do you confirm the sizing: **no live money in an active strategy until one passes the
   historical gate; then one live test of at most 5 000 CZK with at most two strategies, judged
   only on mechanics and costs; scaled account 50 000 CZK, and for futures at least the value of
   one contract with leverage at most 1x**? Or do you prefer to start a live test now on spot
   crypto (Kraken or Coinmate, from about 5 EUR an order) only to learn the mechanics, knowing
   that no crypto edge was found and fees are 0.4 % to 0.8 % a side?
2. Would you rather test several strategies **on the demo or paper account** in parallel (free,
   unlimited) and keep only one in the live test? (Recommended.)

## Open questions

- 2026-12-15 | 20261215T1500_Min-Account-Size-Parallel-Tests | Markets and products | D2, D3, D4 | P2 | Does IBKR Ireland show a PRIIPs KID for CME E-nano futures (NES, N2K) so that a Czech retail client can trade them, and what are their exchange fees, tick size and real spread in liquid hours (one contract is about 35 000 to 87 000 CZK, the only index futures that fit 50 000 to 100 000 CZK at 1x)?
- 2026-12-15 | 20261215T1500_Min-Account-Size-Parallel-Tests | Backtesting and data | D6 | P2 | How large is the paper-to-live gap for the bot's likely designs (Review of Finance 2025 on tradable versus paper factor portfolios, 2 to 4 points a year; arXiv evidence on crypto bots), and what fill dispersion per order should the live test assume when sizing the number of cost-measurement fills?
- 2026-12-15 | 20261215T1500_Min-Account-Size-Parallel-Tests | Infrastructure | D6, D4 | P3 | Can one IBKR Ireland individual hold several linked accounts (one per strategy) with shared market data, or should the bot keep per-strategy ledgers inside one account (order reference tags, reconciliation per strategy)?

## Sources

1. Interactive Brokers Ireland, "Required Minimums", https://www.interactivebrokers.ie/en/accounts/required-minimums.php, accessed 2026-12-15, official page.
2. Interactive Brokers Ireland, "Market Data Pricing", https://www.interactivebrokers.ie/en/pricing/market-data-pricing.php, accessed 2026-12-15, official page.
3. Interactive Brokers Ireland, "Commissions Stocks, ETFs and Warrants – Europe", https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php, accessed 2026-12-15, official page.
4. Interactive Brokers Ireland, "Commissions Futures" (US table), https://www.interactivebrokers.ie/en/pricing/commissions-futures-europe.php, accessed 2026-12-15, official page.
5. Interactive Brokers Ireland, "Commissions Crypto-Assets", https://www.interactivebrokers.ie/en/pricing/commissions-cryptocurrencies.php, accessed 2026-12-15, official page.
6. Czech National Bank, daily FX fixing 15.12.2026, https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt, accessed 2026-12-15, official page.
7. Eurex, "Micro-EURO STOXX 50 Index Futures" contract specifications, https://www.eurex.com/ex-en/markets/idx/stx/euro-stoxx-50-derivatives/products/Micro-EURO-STOXX-50-Index-Futures-2615510, accessed 2026-12-15, official page.
8. CQG News, "CME Offers E-nano Stock Index Futures", August 2026, https://news.cqg.com/workspaces/2026/08/cme-offers-e-nano-stock-index-futures, accessed 2026-12-15, full text (vendor news; CME's own FAQ blocked automated access).
9. Kraken Support, "Overview of cryptocurrency minimums", https://support.kraken.com/articles/205893708-minimum-order-size-volume-for-trading, accessed 2026-12-15, official page.
10. Kraken, "Kraken Pro fees", https://www.kraken.com/pro/fees, accessed 2026-12-15, official page.
11. Coinmate, "Fees", https://coinmate.io/fees, accessed 2026-12-15, official page.
12. ESMA, press release ESMA71-98-128, 27 March 2018, https://www.esma.europa.eu/sites/default/files/library/esma71-98-128_press_release_product_intervention.pdf, accessed 2026-12-15, full text.
13. Bailey, D. H. and López de Prado, M., "The Sharpe Ratio Efficient Frontier", Journal of Risk 15(2), 2012 (authors' accepted version, July 2012), https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf, accessed 2026-12-15, full text.
14. Bailey, D. H. and López de Prado, M., "The Deflated Sharpe Ratio", Journal of Portfolio Management 40(5), 2014 (authors' version, July 2014), https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf, accessed 2026-12-15, full text.
15. Kelly, J. L., "A New Interpretation of Information Rate", Bell System Technical Journal 35(4), July 1956, third-party copy https://www.princeton.edu/~wbialek/rome/refs/kelly_56.pdf (original: Bell System Technical Journal / IEEE Xplore, not opened), accessed 2026-12-15.
16. MacLean, L. C., Thorp, E. O. and Ziemba, W. T., "Good and bad properties of the Kelly criterion", draft of 1 January 2010 (published in Quantitative Finance 10(7), 2010, 681 to 687), third-party copy https://www.stat.berkeley.edu/~aldous/157/Papers/Good_Bad_Kelly.pdf (original https://escholarship.org/content/qt5mr5k8qj/qt5mr5k8qj.pdf not accessible), accessed 2026-12-15.
17. Trading 212 Help Centre, "Can I have two accounts on the platform?", https://helpcentre.trading212.com/hc/en-us/articles/360008603397, accessed 2026-12-15, official page.

Leads not accessed: CME E-nano FAQ and press release (cmegroup.com blocks automated access);
Wiecki et al., "All that glitters is not gold" (SSRN 2745220, blocked); Review of Finance 29(1)
103 (paper versus tradable factor returns, Cloudflare); Eurex FSXE margin (no public figure
found); IBKR Ireland futures permission requirements; ESMA decision (EU) 2018/796 on EUR-Lex
(empty response); Edward Thorp's own copy of the Kelly paper (HTML).
