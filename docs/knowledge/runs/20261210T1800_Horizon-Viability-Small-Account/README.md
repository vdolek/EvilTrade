# Which trading horizon is viable for a 2 000 to 100 000 CZK account?

- Run: 20261210T1800_Horizon-Viability-Small-Account
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-001 (touches Q-013, Q-015, Q-031)   Decisions: D3 (also D1, D4)
- Research question: Which trading horizon (intraday, swing, position, passive) is viable for a
  2 000 to 5 000 CZK account and for 50 000 to 100 000 CZK after fees, spreads, FX costs and tax?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. Intraday (about 250 or more round trips a year) is not viable at any of the four account
     sizes: even with the cheapest verified broker (Trading 212, zero commission) the
     break-even gross edge per round trip that cost and tax require is above what credible
     net-of-cost evidence shows for retail-accessible intraday strategies, and the average
     intraday trader loses even before costs.
  2. Swing trading (about 50 round trips a year) is cost-feasible only at zero-commission
     brokers or at 50 000 CZK and more; it needs a gross excess return of several percentage
     points a year over the benchmark, which the post-publication evidence does not reliably
     support.
  3. Position trading (12 or fewer round trips a year) is cost-feasible at every size at a
     zero-commission broker; its hurdle is the edge, not the cost.
  4. Passive (buy and hold, or monthly buying) dominates at 2 000 to 5 000 CZK. Fixed yearly
     costs that do not scale with the account (market data, a server, broker minimums) are a
     decisive share of a test account and push it towards low frequency.
  5. At 50 000 to 100 000 CZK, fixed minimum fees stop mattering, but active securities trading
     loses the 100 000 CZK small-sales exemption, so tax adds to the hurdle.
- Why this prior: today's (unreviewed) runs found zero-commission brokers with 0.15 % FX and
  unknown execution spreads, minimum fees of EUR 1.25 or more elsewhere, and base rates that
  show most retail short-term traders lose. The anomaly literature I know of (for example
  Novy-Marx and Velikov 2016) reports that high-turnover anomalies do not survive trading costs.
- What would refute or change it: credible (peer-reviewed or regulator) net-of-cost,
  post-publication evidence of an intraday or swing strategy, accessible to an EU retail client
  with a small account, whose per-round-trip edge exceeds the break-even computed here; or
  verified execution costs at a zero-commission broker so low that the break-even edge at
  250 round trips falls to a few basis points while such edges are documented; or evidence that
  fixed costs (data, infrastructure) are negligible for an API bot.
- Search plan:
  - Primary cost inputs: re-open the broker price lists used by the 09:00 run (Trading 212,
    IBKR commissions, IBKR market data fees) and a cloud server price list; compute the cost
    drag and break-even per horizon with `tools/benchmark.py` (`--grid`, 12, 50, 250 and
    1 000 round trips) and the fixed yearly costs as a share of each account.
  - Gross edges per horizon (cite only): trading costs and anomalies (Novy-Marx and Velikov;
    Chen and Velikov; Frazzini, Israel and Moskowitz), intraday momentum (Gao, Han, Li and Zhou;
    Baltussen, Da, Lammers and Martens), day-trader returns before costs (Barber, Lee, Liu and
    Odean), time-series momentum (Moskowitz, Ooi and Pedersen; Hurst, Ooi and Pedersen).
  - Opposite answer: search for evidence that intraday or day trading is profitable after costs
    for retail ("opening range breakout profitable after costs", "intraday momentum net of
    transaction costs", "day trading profitable retail evidence"), and for evidence that
    institutional trading costs are much lower than academic estimates.
  - Key terms: trading costs anomalies turnover, break-even transaction costs, intraday momentum,
    holding period retail investor performance, market data fees, retail execution quality.

## TL;DR

Intraday trading is not viable at any of the four account sizes. At the cheapest broker with
an official API (Trading 212) a round trip costs roughly 11 to 40 bps before tax, depending on
whether the account currency matches the instrument, while the best documented intraday
effect earns about 2 bps per day gross and the average day trader loses 7 bps before costs.
Swing trading (about 50 round trips a year) needs 12 % to 28 % gross a year to match a 7 %
benchmark, far above what the post-publication evidence supports. Position trading (12 round
trips or fewer) is the only active horizon whose cost is small enough (1.2 % to 4.8 % a year
at Trading 212), but it still needs a real edge of 1 to 5 percentage points a year, and without
one it trails the benchmark. At 2 000 to 5 000 CZK, fixed costs that do not scale (a server,
real-time data, IBKR minimum fees) can exceed the whole account, so the test account should be
passive or position-level, and it cannot prove much about an intraday edge.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Trading 212 Invest: "The only fee ... is the FX Fee. FX fee : 0.15%", trading commission "Free", custody "Free". An order in another currency converts at "spot exchange rate + 0.15% FX fee". | [1], [2] | Fees article; FX fee article, first paragraph | primary | high |
| 2 | The Trading 212 Public API is "currently in beta"; through it "Orders can be executed only in the primary account currency" and "Multi-currency accounts are not currently supported through the API". So a bot on a CZK account pays the 0.15 % FX fee on every buy and every sell of a EUR or USD instrument. | [3], [2] | API reference, "General Information" and "API Limitations" | primary (the consequence is own inference from two primary rules) | high |
| 3 | The Trading 212 API reference has sections for accounts, instruments, orders, positions, history and pies, but none for market data (quotes or bars). A bot on it needs a separate price source. | [3] | Navigation of the reference | primary (absence observed in the index, not stated by Trading 212) | medium |
| 4 | IBKR Ireland, Germany (Xetra), Tiered: "0.05% of Trade Value", minimum "EUR 1.25" per order, plus exchange, clearing and regulatory fees. | [4] | Commissions, Europe, "Germany" table | primary | high |
| 5 | IBKR: "Trading accounts with less than USD 500 (or non-USD equivalent) in equity will have their market data turned off." Real-time Xetra L1 costs "EUR 16.25" a month (non-professional); the US snapshot bundle "USD 10.00", waived from USD 30 of monthly commissions. Without a subscription Xetra data is delayed "15 minutes". | [5] | Market data pricing: minimum equity note; fee table; commission-waiver table; delayed-data table | primary | high |
| 6 | A small cloud server costs from "€ 5.49 per month, excl. VAT" (Hetzner, Regular Performance). | [6] | Cloud price page | primary | high |
| 7 | Fixed yearly costs (own calculation at the ČNB rate of 10 Dec 2026, EUR 24.470, USD 22.546): server 1 951 CZK incl. 21 % VAT, real-time Xetra L1 4 772 CZK. Together they equal 336 % of a 2 000 CZK account, 134 % of 5 000, 13.4 % of 50 000 and 6.7 % of 100 000 CZK. IBKR market data needs at least about 11 273 CZK of equity. | [5], [6], [7], own calc | `data/horizon_summary.txt` | own (recomputes primary inputs) | high for the numbers; whether a bot needs both items is inference |
| 8 | Break-even gross return per year against a 7 % benchmark, 1 year, Trading 212 with every trade converted (API on a CZK account, 0.05 % half spread): 11.2 % (12 round trips), 26.4 % to 27.6 % (50), about 108 % (250). Same broker without FX per trade: 7.9 % to 9.1 %, 11.7 % to 12.9 %, 32.9 %. IBKR Tiered at 2 000 CZK: 41.5 % at 12 round trips; at 100 000 CZK: 9.0 %, 16.6 %, 56.6 %. Round-trip cost: 40 bps, 10 bps and, for IBKR at 2 000 CZK, about 316 bps. | own calc with `tools/benchmark.py` | `data/horizon_summary.txt`, `data/horizon_grid_*.txt` | own (fees primary, spread a placeholder) | low |
| 9 | Retail execution cost varies by broker: "the mean account-level round-trip cost ranges from 0.07% to 0.46%, excluding any commissions" (85 000 simultaneous US market orders, six accounts at five brokers). | [13] | Abstract | abstract (peer-reviewed, JF 2025) | medium |
| 10 | Market intraday momentum, the best-documented intraday effect: timing equity index futures on the first half-hour return earned "4.21" % a year (std dev "3.95" %, SR "1.07"), Dec 1974 to May 2020, **before** transaction costs. The authors: "we do not consider transaction costs" and it "might not be exploitable to many investors after accounting for transaction costs". About 4.21 % over about 250 trading days is roughly 1.7 bps per round trip (own calc). | [9] | Table 6, Panel A; p. 386 | peer-reviewed | medium |
| 11 | Taiwan day traders "lose 7 basis points on their day trading before costs"; costs raise the loss "to 23.9 basis points per day". | [10] | Section III.A.1 (Table 1 discussion) | working-paper (published 2020 in RAPS, not opened) | low alone (consistent with #12) |
| 12 | US households 1991 to 1996: those that trade most earn "11.4 percent" a year against "17.9 percent" for the market; the average household with "75 percent" turnover earns "16.4 percent". More trading, lower net return. | [11] | Abstract | peer-reviewed | medium (with #11 for the direction) |
| 13 | 120 stock anomalies: net of effective spreads, post-publication and post-2005, the average expected return is "8 bps per month"; the strongest "10-20 bps". In-sample gross was "66 bps per month". | [8] | Abstract; p. 2 | working-paper (FEDS; published version not opened) | low |
| 14 | Counter-evidence: a 5-minute opening-range-breakout strategy on the top 20 "Stocks in Play" (US, 2016 to 2023) reported "total net performance of over 1,600%", Sharpe "2.81", alpha "36%". | [12] | Abstract | working-paper, abstract only | low |
| 15 | Time-series momentum (trend following), the main documented low-frequency active effect, is built from "monthly returns for 67 markets across four major asset classes" in futures and forwards. | [14] | "Data" section, p. 1 | copy (third-party copy of a peer-reviewed article) | medium |

Every row has its excerpt in `data/sources.md`.

## Analysis

### 1. Inputs and cost sets

The horizons are represented by round trips a year, with the whole account traded each time
(position fraction 1): position 12, swing 50, intraday 250 (one a day) and 1 000 (four a day).
`data/horizon_calc.py` runs `tools/benchmark.py --grid` for five cost sets. Common parameters:
`--ter 0.0014` and the tax parameters 0.15 / 3 years / 100 000 CZK for both sides. The
benchmark values come from the 15:00 run (unreviewed, run 20261210T1500_Benchmark-ETF-Definition),
and the tax values from the 06:00 run (unreviewed, run 20261210T0600_CZ-Tax-Trading-Gains).

| Set | Broker case | fee | half spread | FX per trade side | FX in/out | Source |
|-----|-------------|-----|-------------|-------------------|-----------|--------|
| A | Trading 212 API, CZK account, EUR instrument | 0 | 0.05 % | 0.15 % | 0.15 % | #1, #2; spread placeholder |
| A2 | as A, Xetra-ETF spread | 0 | 0.02 % | 0.15 % | 0.15 % | spread lower bound from the 15:00 run |
| B | Trading 212, account currency = instrument currency | 0 | 0.05 % | 0 | 0.15 % | #1 |
| C | IBKR Tiered Xetra, minimum binding (up to about 50 000 CZK) | 30.59 CZK | 0.05 % | 0 | 0.03 % | #4, #7; 0.03 % auto-FX from the 09:00 run (unreviewed) |
| C2 | IBKR Tiered Xetra, percentage binding (100 000 CZK) | 0.05 % | 0.05 % | 0 | 0.03 % | #4 |

IBKR exchange and clearing fees are left out, so C and C2 are lower bounds. The benchmark
uses the same half spread as the strategy (the tool has one parameter). That makes the
benchmark slightly more expensive than the 15:00 run found, which favours the active side by
a few hundredths of a percentage point. The 0.05 % half spread is a placeholder (Q-015). The
only measured retail figure found, 0.07 % to 0.46 % per US round trip without commission
(#9), puts 0.10 % per round trip at the optimistic end. Set A is what a bot on a CZK Trading 212
account actually pays (#2). Set B needs an account whose primary currency is EUR and EUR
instruments only; whether a Czech client can open such an account was not checked (Inbox).

### 2. Break-even by horizon

From `data/horizon_summary.txt` (7 % scenario, 1 year; 3-year values differ by under 1.5 points):

| Horizon (round trips) | Set A (T212 API, CZK) | Set B (T212, no FX) | IBKR, 2 000 CZK | IBKR, 50 000 CZK | IBKR, 100 000 CZK |
|-----------------------|-----------------------|---------------------|-----------------|------------------|-------------------|
| Position (12) | 11.2 % | 7.9 % | 41.5 % | 10.5 % | 9.0 % |
| Swing (50) | 26.4 % to 27.6 % | 11.7 % to 12.9 % | 161.6 % | 18.9 % | 16.6 % |
| Intraday (250) | about 108 % | 32.9 % | 794 % | 63.4 % | 56.6 % |
| Cost per round trip | 40 bps | 10 bps | about 316 bps | about 22 bps | 20 bps |

In the 4 % and 0 % scenarios the break-evens fall by about the benchmark difference. The
volatile check (20 % volatility) adds 0.3 to 1.5 points, most at 50 000 CZK where the tax
exemption is lost. The bps-per-round-trip column of the tool includes the benchmark return
spread over the trades. The cleaner comparison for intraday is cost per round trip against
gross edge per round trip, because an intraday strategy is out of the market overnight and
does not earn the equity premium.

Per horizon:

- **Intraday.** It needs 10 to 40 bps per round trip just for costs at Trading 212, and 20 bps or
  more at IBKR at scaled size. The documented intraday effects are an order of magnitude
  smaller: market intraday momentum about 1.7 bps a day before costs, in futures that a
  small EU retail account cannot hold (#10; 12:00 run, unreviewed). The average day trader
  loses 7 bps a day before costs (#11). The 1 000 round-trip rows show that higher frequency
  only multiplies the cost. Fixed costs make it worse: an intraday bot needs real-time data and
  an always-on machine. At IBKR, data is switched off below about 11 273 CZK of equity (#5),
  and at Trading 212 the API gives no market data (#3). **Not viable at any size.**
- **Swing.** At 50 round trips the cost drag alone is 5 % (set B) to 20 % (set A) a year. The
  strategy needs 12 % to 28 % gross against a 7 % benchmark, i.e. an alpha of 5 to 20 points a
  year. The anomaly evidence supports about 1 to 2.4 points a year at best after costs and
  publication (#13: 8 to 20 bps a month, and that is long-short institutional, not retail). At
  2 000 CZK with 50 round trips the gross sales reach exactly the 100 000 CZK exemption limit,
  so any larger or busier account pays 15 % tax yearly, while the benchmark held over 3 years
  pays none. **Not viable** without an edge far above the published evidence.
- **Position (12 or fewer).** The cost drag is 1.2 % (set B) to 4.8 % (set A) a year, and IBKR
  becomes comparable from 50 000 CZK (2.7 %, 1.9 % at 100 000). Cost does not decide here,
  but edge does: the break-even is 8 % to 12 % gross against 7 %. **Cost-feasible at Trading 212
  at every size and at IBKR from about 50 000 CZK; viable only with a real edge of 1 to 5
  points a year.** That needs evidence from Q-011 and Q-014.
- **Passive.** The benchmark costs about 0.5 % in year one and under 0.2 % a year over 10 years
  (15:00 run, unreviewed). It is tax-free after 3 years at every size, and also within 1 year
  up to 50 000 CZK. It is the default against which the three horizons above lose.

### 3. Account size

Size changes the answer in three places:
1. **Fixed minimums.** At IBKR the EUR 1.25 minimum makes every horizon except passive
   unviable at 2 000 and 5 000 CZK (#4, #8). At Trading 212 the costs are proportional, so the
   percentages are the same at every size.
2. **Fixed yearly costs.** A server plus real-time Xetra data cost more than the whole test
   account (#7). Even the server alone (1 951 CZK) is 98 % of 2 000 CZK. A position-level bot
   can run without either: it can use delayed or end-of-day data and run on a scheduled job.
   That is another reason why only low frequency fits the test account. The tool does not model
   fixed yearly costs (Inbox line); their cost should be added to the break-evens.
3. **Tax.** Active securities trading keeps the 100 000 CZK exemption only while gross sales
   stay under the limit: up to 50 round trips at 2 000 CZK, 20 at 5 000, 2 at 50 000 (06:00 run,
   unreviewed). From 50 000 CZK an active strategy is taxed every year, the benchmark after
   3 years is not.

### 4. Return over time (PROTOCOL 4.4 point 10, illustrative)

This run assesses horizon classes, not one strategy, so most of the checklist does not apply.
Points 1 to 6: see the sources per class above (all in-sample or historical, mostly before
costs; only #13 handles publication effects and data mining). Point 7: intraday momentum
needs futures; trend following needs futures in 67 markets (#15). Neither is accessible at the
test sizes (12:00 run, unreviewed). Points 8 and 9: Analysis 2 and 3.
Point 10: `data/projection_setB.txt` uses `--project` on cost set B. The gross returns are own
inference, low confidence:
- intraday (250 round trips, volatility 4 %): pessimistic -17.6 % (7 bps a day before costs,
  #11, × 252), base 0 %, optimistic 4.2 % (#10, before costs, in futures);
- swing and position (50 and 12 round trips, volatility 20 %): pessimistic 4 %, base 7 % (market
  exposure, no alpha), optimistic 9.4 % (7 % + 12 × 20 bps, the top of #13).

Results, pessimistic first: intraday ends at 8 to 194 CZK of 2 000 after 10 years (-42.6 % to
-20.8 % a year), against 3 864 for the benchmark; no simulated path beats the benchmark. Swing
at 2 000 CZK and 10 years: 1 803 / 2 367 / 2 897 CZK (net -1.0 % / 1.7 % / 3.8 % a year), with 4 %
to 20 % of paths above the benchmark. Position: 2 628 / 3 504 / 4 385 CZK (2.8 % / 5.8 % / 8.2 %),
with 19 % to 50 % of paths above. At 100 000 CZK over 10 years position gives 126 138 / 161 322 /
195 576 CZK against 193 204, because the active account pays tax every year. Only the optimistic
case with a 2.4-point yearly alpha roughly matches the benchmark.

### 5. Counter-arguments and limitations

- **ORB claims (#14).** A working paper reports large net returns for day trading US "Stocks in
  Play". It is not peer-reviewed. Only the abstract was readable here. Its costs are not
  verifiable here (it says costs were considered; the replication found in search #16 was a
  blog and was rejected). Stocks in Play are volatile small names with wide spreads. For a CZK
  account at Trading 212 they also carry 0.30 % FX per round trip. Even if the gross result
  holds, it would need well over 40 bps per trade net to survive set A. It does not change the
  conclusion, but it is the strongest counter-claim and deserves a dedicated devil's-advocate
  run (Q-013).
- **Costs may be lower than assumed.** Set B with the 0.02 % Xetra spread gives a round trip
  of 4 bps; intraday would then need about 4 bps a trade plus the forgone equity premium. That
  is still above the 1.7 bps of #10, and Trading 212's own execution quality is unmeasured
  (#9 shows a 7-fold spread between US brokers).
- **Model limits.** `benchmark.py` charges costs on the start-of-year position, so cost drags
  above 100 % are crude; they only show that the account would be gone. It has no fixed
  yearly costs and one spread for both sides.
- **Weak evidence base for gross edges.** #11 and #13 are working papers, #10 is in futures
  before costs. The direction (more trading, lower net return) agrees across #10 to #13 and the
  03:00 run (unreviewed), but the size of the edge per horizon is low confidence.
- **Deviations from the pre-registration.** The Novy-Marx and Velikov paper and Gao et al.
  could not be opened; Chen and Velikov and Baltussen et al. replaced them. Hypotheses 1, 2, 3
  and 5 were confirmed. Hypothesis 4 was confirmed more strongly than expected: fixed costs
  alone exceed a 2 000 CZK account. New, not expected: the Trading 212 API trades only in the
  account's primary currency, which quadruples the round-trip cost of a CZK account (set A
  against B).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 API trades only in the primary currency | [3] docs.trading212.com/api, re-fetched | wording identical to the archive | none |
| #10 intraday momentum 4.21 %, before costs | [9] intramom.pdf, Table 6 line re-read | "η (rONF H ) 4.21 3.95 1.07 0.55" identical | none |
| #5 IBKR USD 500 minimum, Xetra L1 EUR 16.25 | [5] IBKR IE market data, re-fetched | both identical | none |

Confidence caps (PROTOCOL 4.3): #11 and #13 are working papers, so low; #9 and #14 are
abstract-only, so medium and low; #15 is a third-party copy, so medium; #8 depends on a
placeholder spread, so low. Extra counter-evidence search (search log #26, swing and
technical trading rules net of costs): the one peer-reviewed hit (Springer, 2023) was not
accessible; the search summary was not used as evidence. Nothing found changes the conclusion.

## Implications for EvilTrade

- **D3 (horizon):** proposed lean **passive or position-level (12 round trips a year or fewer)**,
  confidence low to medium. Intraday is ruled out at all four sizes: costs per trade are 5 to
  20 times the best documented intraday edge. Swing is ruled out unless a run finds an edge of
  5 or more points a year net. This contradicts the user's initial lean towards intraday; the
  research decides (DECISIONS.md, user constraints).
- **D1:** strengthens the case for automated passive or low-frequency investing. An active bot
  is worth testing only at position frequency and only with a documented edge (Q-011, Q-014).
- **D4:** a Trading 212 bot should trade instruments in the account's primary currency. A CZK
  account trading EUR ETFs pays 0.30 % FX per round trip through the API. IBKR is unviable
  below about 50 000 CZK for anything but passive, and gives no market data below USD 500.
- **D6:** a 2 000 to 5 000 CZK test cannot cover a server and real-time data. It can test the
  mechanics of a low-frequency bot, not an intraday edge.
- **Benchmark tool:** fixed yearly costs (data, server) are missing and dominate at test size.
- Questions for the user: None.

## Open questions

Appended to the Inbox of `open-questions.md`:
- Can a Czech resident open a Trading 212 Invest account with EUR as the primary currency, and
  does the API then trade EUR-listed UCITS ETFs with no FX fee per trade? (D4, P2)
- Which price data can a Trading 212 API bot use (the API has no market-data endpoints): free
  or cheap end-of-day and intraday sources for Xetra ETFs, their licence terms and cost? (D4,
  D2, P2)
- Is there peer-reviewed, post-publication, net-of-cost evidence that a low-turnover rule (12 or
  fewer round trips a year) on one or a few UCITS equity ETFs beats buy and hold by 1 to 5 points
  a year? (D1, D3, D5, P1)
- Should `tools/benchmark.py` get a fixed yearly cost parameter (data, server, subscriptions)?
  Fixed costs exceed a 2 000 CZK account. (Structure change, needs the user.) (D1, D6, P2)
- Devil's advocate on "intraday is unviable": does the opening-range-breakout result of
  Zarattini, Barbon and Aziz (2024) survive realistic EU retail costs (Trading 212 spread and FX)
  and out-of-sample data after 2023? (D3, P2)

## Review note (2026-12-10, 20261210T2100_Daily-Review)

- Artefacts complete. Verified (seed = folder name): #2, #5, #10 (D3, D4) and random #7, #15:
  all confirmed live; #7 recomputed (1 951 CZK, 4 772 CZK, 11 273 CZK).
- Nuance not in the run: the same page of [9] also says that exploiting market intraday
  momentum in S&P 500 futures "yields a positive net Sharpe ratio when we assume transaction
  cost equal to a tick (a cost level faced commonly by advanced investors ...)". This concerns
  institutional-size futures trading, not the user's accounts, so the conclusion stands.
- The `--project` rows are illustrative (low) and were copied to the "Return over time" table
  of BENCHMARK.md as class estimates.

## Sources

1. Trading 212, "What are the fees in the Invest, ISAs, and SIPP?", https://helpcentre.trading212.com/hc/en-us/articles/11471996799517-What-are-the-fees-in-the-Invest-and-ISAs, accessed 2026-12-10, official page.
2. Trading 212, "What is the FX fee? (Invest & Stocks ISA)", https://helpcentre.trading212.com/hc/en-us/articles/360018909758-What-is-the-FX-Fee-Invest-ISA, accessed 2026-12-10, official page.
3. Trading 212, "Trading 212 Public API (v0)" reference, https://docs.trading212.com/api, accessed 2026-12-10, official page.
4. Interactive Brokers Ireland, "Commissions: Stocks, ETFs, Warrants – Europe", https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php, accessed 2026-12-10, official page.
5. Interactive Brokers Ireland, "Market Data Pricing", https://www.interactivebrokers.ie/en/pricing/market-data-pricing.php, accessed 2026-12-10, official page.
6. Hetzner Online, "Hetzner Cloud" prices, https://www.hetzner.com/cloud/, accessed 2026-12-10, official page.
7. Česká národní banka, daily FX fixing 10.12.2026 #237, https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt, accessed 2026-12-10, official page.
8. Chen, A. Y., Velikov, M., "Zeroing in on the Expected Returns of Anomalies", Finance and Economics Discussion Series 2020-039, Federal Reserve Board, May 2020, https://www.federalreserve.gov/econres/feds/files/2020039pap.pdf, accessed 2026-12-10, full text (working paper; later published in JFQA, not opened).
9. Baltussen, G., Da, Z., Lammers, S., Martens, M., "Hedging demand and market intraday momentum", Journal of Financial Economics 142 (2021) 377–403, https://www3.nd.edu/~zda/intramom.pdf (co-author's page, publisher layout), accessed 2026-12-10, full text.
10. Barber, B. M., Lee, Y.-T., Liu, Y.-J., Odean, T., Zhang, K., "Do Day Traders Rationally Learn About Their Ability?", working paper, October 2017, https://faculty.haas.berkeley.edu/odean/papers/day%20traders/day%20trading%20and%20learning%20110217.pdf, accessed 2026-12-10, full text.
11. Barber, B. M., Odean, T., "Trading Is Hazardous to Your Wealth", Journal of Finance 55(2), 2000, 773–806, https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/individual_investor_performance_final.pdf, accessed 2026-12-10, full text (author's copy).
12. Zarattini, C., Barbon, A., Aziz, A., "A Profitable Day Trading Strategy For The U.S. Equity Market", Swiss Finance Institute Research Paper 24-98, 2024, https://ideas.repec.org/p/chf/rpseri/rp2498.html, accessed 2026-12-10, abstract only.
13. Schwarz, C., Barber, B. M., Huang, X., Jorion, P., Odean, T., "The 'Actual Retail Price' of Equity Trades", Journal of Finance 80(5), 2025, 2507–2541, https://ideas.repec.org/a/bla/jfinan/v80y2025i5p2507-2541.html, accessed 2026-12-10, abstract only.
14. Hurst, B., Ooi, Y. H., Pedersen, L. H., "A Century of Evidence on Trend-Following Investing", Journal of Portfolio Management 44(1), 2017, https://fairmodel.econ.yale.edu/ec439/hurst.pdf, accessed 2026-12-10, third-party copy (original: https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing, landing text only).

Leads not accessed:
- Novy-Marx, R., Velikov, M., "A Taxonomy of Anomalies and their Trading Costs", RFS 29(1), 2016 (NBER outage, OUP 403).
- Gao, L., Han, Y., Li, F. W., Zhou, G., "Market intraday momentum", JFE 129(2), 2018 (WUSTL profile 403).
- Garvey, R., Murphy, A., active traders study, https://www.nuff.ox.ac.uk/Users/MurphyA/Active%20Traders.pdf (timeout).
- Technical trading rules net of costs, Financial Markets and Portfolio Management 2023, https://link.springer.com/content/pdf/10.1007/s11408-023-00433-2.pdf (JavaScript challenge).
- Zarattini, Barbon, Aziz full text on SSRN (SSRN blocks this container).
