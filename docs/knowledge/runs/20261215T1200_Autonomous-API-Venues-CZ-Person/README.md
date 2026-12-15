# Autonomous API venues for a Czech natural person: futures, options, stocks/ETFs and spot crypto

- Run: 20261215T1200_Autonomous-API-Venues-CZ-Person
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-090 (absorbs Q-041, touches Q-064)   Decisions: D4 (also D2, D3)
- Research question: Which brokers and exchanges let a Czech natural person run a fully autonomous API bot on futures, options, stocks/ETFs and spot crypto (terms permit it, API, fees, minimums, market-data costs), and which is cheapest per strategy family?
- Devil's advocate: no
- Length: about 3 300 words including the two tables; not split because the per-family venue choice has to compare futures, options, ETF and crypto venues side by side for D4.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: For a fully autonomous bot (no human per order), the only
  venue that covers futures, options and stocks/ETFs under one API with explicit permission
  and EU investor protection is **Interactive Brokers Ireland** (Lynx is the same account
  with worse fees). IBKR is also the cheapest per round trip for futures (Eurex micro
  EUR 0.25-0.40 a side, free Eurex L1 data; CME data paid, roughly USD 1.5-10 a month per
  bundle for non-professionals) and options (EUR/USD ~0.65-1.5 per contract plus fees), and
  for ETFs from about 30 000 CZK per order. Saxo permits OpenAPI automation for personal use
  but is dearer (minimum EUR 3, custody fee) and its futures/options fees are higher; eToro
  permits API bots with zero ETF commission, but CZK deposits cost 1 %, some ETF buys are
  CFDs, and it offers no exchange-traded futures or options to EU retail (so it fits only
  long-only stock/ETF and crypto at small size). For spot crypto the cheapest MiCA venues
  with a public API and explicit permission are Kraken (Payward Europe) and possibly Bitstamp,
  Coinbase or One Trading, with maker/taker fees of roughly 0.1-0.4 % at low volume;
  Coinmate (CZ) is the domestic option. No venue removes the fact found in earlier runs that
  test sizes (2 000-5 000 CZK) are too small for futures (one micro contract about
  150 000 CZK exposure) and that fixed per-order minimums make ETF bots expensive below about
  30 000 CZK per order. Expected per-family ranking: intraday/swing index futures -> IBKR
  (Eurex micro); options premium -> IBKR; ETF/stock rules -> IBKR above ~30 000 CZK per
  order, eToro below (if real securities, not CFD); crypto spot -> Kraken or Coinmate.
- Why this prior: reviewed run 20261212T0600 (IBKR, Lynx, Saxo, Freedom24, eToro permit
  automation; minimums per order), today's unreviewed runs 20261215T0300 (Eurex micro at IBKR
  2.1-3.0 bps per round trip, free Eurex L1) and 20261215T0900 (Kraken Pro and Coinmate fees
  40-80 bps per side at retail tier); background knowledge of IBKR, Saxo and exchange APIs.
- What would refute or change it: (1) a venue other than IBKR with lower all-in futures or
  options cost that permits retail automation (e.g. Saxo, Tradestation EU, NinjaTrader EU,
  a German broker such as Captrader or Tradier-like offers); (2) IBKR or EU rules blocking
  retail futures/options for a new natural person (appropriateness test, PRIIPs KID missing
  for CME micro contracts, ESMA product intervention), or market-data costs high enough to
  matter on a 50 000-100 000 CZK account; (3) eToro ETF via API held as a real security with
  EUR account at no FX, making it the cheapest small-account ETF bot; (4) a MiCA crypto venue
  with materially lower fees (< 10 bps per side at retail volume) and explicit bot
  permission, or MiCA venues whose terms forbid automated trading; (5) evidence that retail
  API access is being restricted (e.g. ESMA/national rules on algorithmic trading by
  retail, broker throttles that make a strategy infeasible).
- Search plan: official pages only. IBKR: futures and options commissions (Europe and US),
  market-data pricing (CME, Eurex, OPRA, Xetra), futures/options trading permissions and
  experience requirements for EU clients, PRIIPs KID availability for futures/options, API
  rate limits ("pacing"). Saxo: futures and listed options commissions (CZ), OpenAPI terms.
  eToro: API terms, ETF real vs CFD, EUR/CZK accounts, available instruments for EU clients
  (Q-064). Lynx: futures/options price list. Others: Tradestation International / EU,
  Captrader, NinjaTrader Europe, Freedom24 derivatives. Crypto: ESMA interim MiCA register
  (CASPs), Kraken (EU fees, API terms, minimum order, EUR withdrawal), Coinmate (fees, API),
  Bitstamp (MiCA, fees, API), Coinbase (EU, Advanced Trade fees, API), One Trading.
  Regulation: ESMA Q&A/statements on retail access to derivatives, MiFID II appropriateness,
  PRIIPs KID for exchange-traded derivatives. Opposite-answer searches: "retail algorithmic
  trading API prohibited broker Europe", "Interactive Brokers futures permission denied EU
  retail", "MiCA exchange terms automated trading prohibited", "cheapest futures broker
  Europe API lower than Interactive Brokers" (looking for a venue that beats IBKR), and
  "eToro API ETF real shares EU" (looking for eToro beating IBKR at small size).
  Calculations: per-round-trip cost per family and account size in `data/`, with
  `tools/benchmark.py --grid` (exemption 0 for derivatives) for the cheapest venue per family.

## TL;DR

For a fully autonomous API bot, **Interactive Brokers Ireland is the only venue found that
covers every strategy family under one API with explicit permission**, and it is the cheapest
or near-cheapest in each: Eurex micro index futures at EUR 0.40 a side (2.1 to 3.0 bps per round
trip, Saxo about 11 bps), options from EUR 0.40 (Micro-DAX) or USD 0.65 a contract, free Eurex
real-time data, CME or US-options data for about USD 1.5 a month, and, new since March 2026,
spot crypto through zerohash at 0.18 % a side, cheaper than Kraken Pro (0.30 % to 0.40 % maker)
for orders above about 22 000 CZK. The venue does not change the account-size wall: IBKR turns
market data off below USD 500 (about 11 400 CZK), one micro index future is about 149 000 CZK of
exposure and the smallest index option covers about 617 000 CZK, so at 2 000 to 5 000 CZK only
spot crypto (Kraken Pro, from about EUR 5 a trade) or costly ETF orders can be automated.
eToro (Q-064) is unsuitable for an active bot: some ETF buys are CFDs and crypto costs 1 % a
position. Kraken's EEA terms contain a literal anti-automation clause that conflicts with its
own support page, so its bot permission needs written confirmation.

## Key findings

All fees and terms read on 2026-12-15. FX: CNB fixing of 14 Dec 2026, EUR 24.510 CZK,
USD 22.789 CZK [16]. Calculations in [`data/venue_costs.py`](data/venue_costs.py) /
[`data/venue_costs.txt`](data/venue_costs.txt) and `data/grid_*.txt`.

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | IBKR Ireland futures: "Micro DAX and Micro ESTX50 Futures" "EUR 0.25 /contract" tiered, "EUR 0.40 /contract" fixed; US "E-micro Futures" (MES, MNQ ...) "USD 0.25 /contract" plus exchange and regulatory fees; Micro DAX tiered all-in example "EUR 0.38". | [1] | Germany table and examples; US table | primary | high |
| 2 | IBKR Ireland options: US tiered "USD 0.65 /contract" (premium ≥ USD 0.10), "Minimum Per Order" "USD 1.00"; Germany index options "EUR 0.90" tiered / "EUR 1.50" fixed ("EUR 1.70" DAX); "Micro DAX Options" "EUR 0.25" / "EUR 0.40". | [2] | United States table; Germany table | primary | high |
| 3 | IBKR market data, non-professional: "Eurex Core (L1)" "Fee Waived"; "CME Real-Time (L1)" "USD 1.55"; "OPRA (US Option Exchanges)(L1)" "USD 1.50" a month; data is turned off for accounts with less than "USD 500" equity (= 11 394 CZK). | [3], [16] | Market data tables; general note | primary | high |
| 4 | IBKR Ireland offers spot crypto through zerohash europe B.V. (AFM-authorised CASP): "0.18% * Trade Value" up to USD 100 000 a month, minimum "USD 1.75 , but no more than 1% of Trade Value", "no added spreads, markups, or custody fees"; "The ICS does not protect Crypto-assets". | [4] | Crypto commissions table and disclosures | primary | high |
| 5 | Crypto is tradable through the TWS API: IB-IE clients route to "ZEROHASHE"; "Only USD is available at this time". | [5] | Contract fields Exchange, Currency | primary | high |
| 6 | IBKR markets its API to individuals for automation ("Automate algorithmic trading strategies ..."; "Retail, Day or Algorithmic Traders"). | [6] | API page | primary | high (with #10, #12 of reviewed run 20261212T0600 for the absence of a ban in the IBIE agreement) |
| 7 | Futures and options are PRIIPs; IBKR must "block trading in a PRIIP if a KID is not available"; elective professional clients are exempt. | [7] | KB article, sections 1 and options | primary | high |
| 8 | Saxo (CZ) futures: "3 EUR / Contract" Classic, 2 Platinum, 1 VIP, per contract and per trade incl. expiry, excluding exchange fees. | [8] | Futures commissions table (rendered) | primary | high |
| 9 | Saxo (CZ) listed options: EUR "0.75" at every tier, USD "2.00" Classic; no ticket minimum. | [9] | Options commission table | primary | high |
| 10 | Kraken Pro spot maker/taker: tier 1 "0.40% 0.80%", tier 2 ($2.5K+ 30-day volume) "0.30% 0.60%", tier 3 ($10K+ or $20K assets) "0.22% 0.38%"; futures tier 1 "0.02% 0.05%". BTC trade minimum "0.00006" BTC. | [10], [12] | Fee tier table; minimums table | primary | medium (another Kraken page quotes 0.25 %, unreviewed run 20261215T0900) |
| 11 | Kraken EEA terms (Payward Europe Solutions, CBI CASP, updated 2 Dec 2026) forbid using "bots, robots, ... scripts, programs, routines, or any other forms of automation to engage in any activity on Our Content", and "Our Content" includes the services and the Site, defined to include "APIs"; Kraken support (1 Apr 2025) says its API lets "trading bots" "place and cancel orders". | [11], [17] | Sec. 11 "Our Content" and its list of prohibitions; Definitions "Site"; support article | primary (terms), primary-old (support) | low (the sources conflict) |
| 12 | eToro: "zero commission for ETF trades", but "some non-leveraged BUY positions in ETFs are also executed as CFDs"; crypto "flat 1% fee per position" for Bronze to Gold; the public API is meant for "an algorithmic trading bot", has demo and real order endpoints and per-minute limits by Club tier. | [13], [14] | Fees page, ETFs and Crypto sections; API intro, market-orders guide, rate limits | primary | high |
| 13 | Contract size: Micro-DAX option "EUR 1" per index point = about 617 000 CZK of underlying at DAX 25 188; one SPY option about 1.59 million CZK; one FSXE future about 149 000 CZK. A cash-secured index put needs 6 to 16 times the user's maximum account. | [15], own | Contract values table; `data/venue_costs.txt` part 2 | own (multiplier primary, index levels from a quote feed) | low |
| 14 | Cost per round trip on one FSXE: IBKR 2.07 to 2.96 bps, Saxo Classic 11.09 to 11.92 bps. Against the 7 % benchmark over 3 years at 100 000 CZK, 12 round trips a year: break-even gross 8.42 % (IBKR) versus 9.92 % (Saxo); at 250 round trips Saxo needs 47.36 % gross. | own from #1, #8 | `data/venue_costs.txt` part 1; `data/grid_fsxe_*.txt` | own (recomputes primary inputs; spread assumed) | low |
| 15 | Spot crypto fee per side: IBKR 1.00 % at a 2 000 CZK order, 0.80 % at 5 000, 0.18 % from about 22 156 CZK; Kraken Pro tier 1 0.40 % maker / 0.80 % taker. At 12 round trips a year, 7 % benchmark, 3 years, no exemption, a crypto strategy at 50 000 CZK needs 13.57 % gross at IBKR (113 bps per round trip) versus 16.45 % at Kraken tier 2 maker (137 bps). | own from #4, #10 | `data/venue_costs.txt` part 3; `data/grid_crypto_*.txt` | own | low |
| 16 | A CME or US-options data feed (USD 1.55 or 1.50 a month) costs 0.42 % to 0.85 % a year of a 50 000 to 100 000 CZK account and 8 % to 21 % of a 2 000 to 5 000 CZK account; Eurex data costs nothing. | own from #3 | `data/venue_costs.txt` part 4 | own (recomputes primary) | medium |

Every row has its excerpt in [`data/sources.md`](data/sources.md).

## Analysis

**Scope and what is new.** Reviewed run 20261212T0600 established which brokers permit
automated retail trading (IBKR Ireland and Lynx, Saxo, Freedom24, eToro) and their cost for ETF
orders: per-order minimums make IBKR cheaper than human-entered Trading 212 orders only from
about 29 000 to 36 000 CZK per order. This run widens to futures, options and spot crypto, adds
data costs and access rules, and asks which venue is cheapest per strategy family. Today's
earlier runs (unreviewed) found no family with a reachable net-of-cost edge
(unreviewed, run 20261215T0600_Active-Strategy-Families-Ranked), no crypto edge after fees
(unreviewed, run 20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax) and an intraday target
that survives (unreviewed, run 20261215T0300_DA-Intraday-Algo-Steelman). The venue answer
therefore matters mostly as "what it would take", not as a go signal.

**Venue per family** (fully autonomous, Czech natural person, retail client):

| Family | Instrument | Cheapest venue found | All-in cost | Minimum sensible account | Runner-up |
|--------|-----------|----------------------|-------------|--------------------------|-----------|
| Intraday or swing index trend | Eurex Micro-EURO STOXX 50 (FSXE) | IBKR Ireland (#1) | 2.1 to 3.0 bps per round trip, data free (#3) | about 150 000 CZK for 1x on one contract (#13; run 0300) | Saxo, about 11 bps (#8, #14) |
| US index futures | CME Micro E-mini (MES, MNQ) | IBKR (#1) | USD 0.25 a side plus exchange fees (not read), data USD 1.55 a month (#3) | notional of tens of thousands of USD, above the maximum (not computed this run) | Saxo USD 3 a side |
| Options premium (put writing, spreads) | Micro-DAX or US index options | IBKR for US and Micro-DAX (#2); Saxo for standard EUR options at EUR 0.75 (#9) | 0.40 to 1.50 EUR or 0.65 USD per contract | cash-secured index put needs about 617 000 CZK or more (#13); only defined-risk spreads fit, which is leverage by another name | Saxo |
| ETF / stock rules | UCITS ETFs on Xetra | IBKR Tiered from about 30 000 CZK per order (run 20261212T0600, reviewed) | about 0.06 % to 0.11 % a side at 50 000 to 100 000 CZK | about 50 000 CZK | Trading 212 only with a human entering each order (D4) |
| Spot crypto (BTC, ETH) | spot | IBKR / zerohash from about 22 000 CZK per order (#4, #15); Kraken Pro below that (#10) | 0.18 % a side at IBKR; 0.30 % to 0.40 % maker at Kraken tiers 1 and 2 | Kraken: a few hundred CZK (minimum 0.00006 BTC, #10); IBKR: about 22 000 CZK before the USD 1.75 minimum stops binding, and 11 400 CZK for market data | Coinmate (CZ, 0.40 % / 0.60 %, unreviewed run 20261215T0900); eToro 1 % (#12) |
| Crypto carry (spot plus perpetual) | perpetuals | Kraken EEA derivatives arm (unreviewed run 0900) | futures 0.02 % / 0.05 % (#10) | not assessed; the 0900 run found the premium gone in 2025 | none checked |

**Why IBKR dominates.** It is the only venue with explicit API permission for retail (#6),
EU investor protection for securities, and access to Eurex, CME, US options and now crypto
in one account. Saxo also permits OpenAPI automation (reviewed run 20261212T0600) and is
cheaper for standard Eurex index options (EUR 0.75 against IBKR fixed EUR 1.50, #2, #9), but
its futures cost five times IBKR's (#14), it charges 0.15 % custody on ETFs, and its
standard EUR options are far too large for the user's account anyway. The new finding is
crypto at IBKR: 0.18 % a side with no added spread (#4) undercuts Kraken Pro's first two maker
tiers; at 12 round trips a year that saves about 24 bps per round trip and 2.9 points of
gross return a year in the break-even (#15). Two caveats: crypto at IBKR is custodied by
zerohash and not covered by the Irish ICS (#4), and the API trades crypto only in USD (#5), so
a CZK or EUR account converts once (IBKR FX is cheap, reviewed run 20261212T0600). The claim
"no added spreads" is IBKR's own and was not tested against real fills.

**Access rules that bind.** (a) PRIIPs: futures and options need a KID; IBKR blocks the
product otherwise (#7). Whether FSXE, MES and Micro-DAX options show an English KID for a
Czech retail client was not checked (lead). Becoming an elective professional client removes
the KID requirement but also retail protections, which conflicts with the project's
"no gambling" line. (b) Market data: below USD 500 of equity IBKR switches market data off
(#3). At 2 000 to 5 000 CZK a bot at IBKR has no quotes, so it could only work from external
free data with market or limit orders priced blind; this is a reason not to run the test at
IBKR. (c) API session: reviewed run 20261212T0600 found IBKR's TWS API needs a manual login
once a week; the IBKR Web API pacing documentation was not accessible this run, but the
frequencies in scope are far below any published limit. (d) Leverage: exchange-traded futures
are not under ESMA's CFD leverage caps; the risk control must be the bot's own position limit
(one FSXE on 100 000 CZK is already 1.49x).

**Kraken's terms.** The EEA terms of 2 Dec 2026 literally forbid bots and scripts "on Our
Content", and the definitions make the Site include APIs (#11). Read with Kraken's own support
page (bots may place orders, #17), the likely intent is a ban on scraping and unauthorised
automation of the website, not on a client's own API trading, but the text does not say so.
For a public, auditable project this ambiguity matters: the same reasoning applied to
Trading 212 found a real prohibition (D4). Before any live Kraken bot the user should get a
written answer from Kraken support, as he did with Trading 212.

**eToro (Q-064).** eToro permits API bots, offers a demo endpoint and zero ETF commission
(#12), which makes it tempting for small accounts. But some non-leveraged ETF buys are executed
as CFDs (#12), which the project excludes (tax: derivatives never get the time test; risk:
counterparty), crypto costs 1 % a position, and the CZK deposit costs 1 % (reviewed run
20261212T0600). It is not the cheapest venue for any active family; at most a candidate for a
small long-only ETF test, and only if each position is verified as a real security.

**Counter-arguments and limitations.** (1) US FCMs (NinjaTrader, Plus500 Futures, AMP) quote
lower micro-futures commissions than IBKR in affiliate comparisons (search log #20), but they
are not EU-regulated, were not checked for Czech residents, and the difference (cents per
contract) is smaller than the spread; it would not turn a negative edge positive. (2) The FSXE
spread of one or two ticks and the crypto half spread of 0.05 % are assumptions. (3) Saxo's
exchange fee was approximated with IBKR's Eurex example. (4) Index levels for the option
contract size come from a public quote feed, not a trusted source; the conclusion (6 to 16
times the maximum account) is robust to any plausible level. (5) Bitvavo, Coinbase, Bitstamp
and Coinmate's API pages were not accessible; a cheaper MiCA spot venue for small orders may
exist (Bitvavo is often cited with lower fees; unverified). (6) No source tested IBKR's
crypto execution quality.

**Deviations from the pre-registration.** The prior was largely confirmed (IBKR first in
every family, Saxo dearer for futures, eToro unsuitable, the account-size wall unchanged).
Surprises: (a) IBKR now offers spot crypto and is cheaper than Kraken above about 22 000 CZK
per order, so "crypto spot -> Kraken or Coinmate" holds only for small orders; (b) Saxo is
cheaper than IBKR for standard EUR index options; (c) IBKR's USD 500 market-data threshold
makes IBKR unsuitable for the 2 000 to 5 000 CZK test; (d) Kraken's EEA terms contain a
literal anti-automation clause (refutation criterion 4 partly met: ambiguous, not a clear ban).
The expected CME data cost (USD 1.5 to 10) was at the low end (USD 1.55). Futures and options
trading permissions (experience questions) could not be read from an official page.

**Strategy checklist (PROTOCOL 4.4).** Not applicable: this run assesses venues, not a
strategy. The break-even rows (#14, #15) are cost hurdles only; return-over-time rows belong to
the strategy runs.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #4 IBKR crypto 0.18 %, USD 1.75 minimum capped at 1 % | [4] re-fetched 2026-12-15 | string "USD 1.75 , but no more than 1% of Trade Value" present verbatim | none |
| #3 USD 500 data threshold and CME L1 USD 1.55 | [3] re-fetched | both present verbatim | none |
| #8 Saxo futures EUR 3 per contract (Classic) | [8] re-rendered | "3 EUR / Contract" present | none |

Extra counter-evidence search: Kraken bot policy (search log #26). It found Kraken's support
article allowing trading bots, which weakens the reading of #11 as a ban; #11 was set to
**low** (sources conflict) rather than reported as a prohibition. Earlier counter-searches for
a cheaper EU futures venue (#20) and for rules against retail API trading (#14) found none.
Confidence caps: rows from primary pages read in full and dated within 12 months are high;
#10 lowered to medium for the conflicting Kraken page; #11 low; own calculations low except
#16, which only recomputes primary inputs (medium, below the allowed cap).

## Implications for EvilTrade

- **D4 (platform):** for a **fully autonomous** active bot the answer is IBKR Ireland for every
  family, at a scaled account (50 000 to 100 000 CZK); Saxo only if standard EUR index options
  were ever needed (they do not fit the account). For spot crypto: IBKR from about 22 000 CZK
  per order, Kraken Pro (after written confirmation of bot use) or Coinmate below that. Trading
  212 stays the home of the passive part and of human-entered orders. eToro (Q-064): not
  recommended for an active bot.
- **D2/D3:** nothing at any venue makes futures or options feasible at the test sizes; at
  50 000 to 100 000 CZK one micro future is 1.5x to 3x leverage, and index options do not fit
  at all except as defined-risk spreads.
- **D6 (test):** a 2 000 to 5 000 CZK autonomous test can only run spot crypto at Kraken
  (or, expensively, ETFs); at IBKR it would have no market data. A parallel test of an IBKR
  strategy needs about 11 400 CZK just for data, and a futures strategy about 150 000 CZK.
  This feeds the 15:00 run (Q-091).
- **D1:** unchanged. Venue costs are now low enough (2 to 3 bps for futures, 0.18 % for crypto)
  that cost is no longer the main obstacle at the scaled size; the missing edge is (today's
  runs 0300 to 0900, unreviewed).
- **Benchmark:** a crypto strategy with 12 round trips at IBKR needs about 113 bps of gross edge
  per round trip over the market to match the 7 % ETF over 3 years at 50 000 CZK (#15); an
  FSXE trend rule with 12 round trips at IBKR needs 8.42 % gross a year (#14).

Questions for the user: None (a written question to Kraken support is suggested only if a
crypto bot is ever pursued; see Open questions).

## Open questions

Appended to the Inbox of `open-questions.md`:
- 2026-12-15 | 20261215T1200_Autonomous-API-Venues-CZ-Person | Platforms and fees | D4 | P2 | Kraken's EEA terms (2 Dec 2026) literally forbid "bots ... scripts ... or any other forms of automation" on "Our Content", which includes its APIs, while its support page allows trading bots: does Payward Europe permit a client's own API bot on his own account? Needs a written answer from Kraken support before any live crypto bot there (same approach as the Trading 212 question U-8).
- 2026-12-15 | 20261215T1200_Autonomous-API-Venues-CZ-Person | Platforms and fees | D4, D2 | P2 | IBKR crypto via zerohash (0.18 % a side, "no added spreads"): what is the real execution price against the Kraken or Bitstamp mid for a 25 000 to 100 000 CZK BTC order, and how are positions reported for Czech tax (cost basis per lot, CZK conversion)?
- 2026-12-15 | 20261215T1200_Autonomous-API-Venues-CZ-Person | Markets and products | D2, D3 | P3 | Does IBKR show an English PRIIPs KID (so a Czech retail client can trade) for Eurex FSXE futures, CME MES futures and Micro-DAX options, and what do the IBKR futures and options trading-permission questions require from a new retail client?

## Sources

1. Interactive Brokers Ireland, "Commissions Futures" (Europe and US tables), https://www.interactivebrokers.ie/en/pricing/commissions-futures-europe.php, accessed 2026-12-15, official page.
2. Interactive Brokers Ireland, "Commissions Options", https://www.interactivebrokers.ie/en/pricing/commissions-options.php, accessed 2026-12-15, official page.
3. Interactive Brokers Ireland, "Market Data Pricing", https://www.interactivebrokers.ie/en/pricing/market-data-pricing.php, accessed 2026-12-15, official page.
4. Interactive Brokers Ireland, "Commissions Crypto-Assets", https://www.interactivebrokers.ie/en/pricing/commissions-cryptocurrencies.php, accessed 2026-12-15, official page.
5. Interactive Brokers, TWS API documentation, "Cryptocurrency" contracts, https://www.interactivebrokers.com/docs/tws-api/contracts/cryptocurrency.md, accessed 2026-12-15, official page.
6. Interactive Brokers Ireland, "IBKR API", https://www.interactivebrokers.ie/en/trading/ib-api.php, accessed 2026-12-15, official page.
7. Interactive Brokers Knowledge Base, "PRIIPs Regulation", https://ibkb.interactivebrokers.com/node/2993, accessed 2026-12-15 (rendered), official page.
8. Saxo Bank A/S (CZ), "Ceny futures", https://www.home.saxo/cs-cz/rates-and-conditions/futures/commissions, accessed 2026-12-15 (rendered), official page.
9. Saxo Bank A/S (CZ), "Ceny opčních kontraktů", https://www.home.saxo/cs-cz/rates-and-conditions/listed-options/commissions, accessed 2026-12-15, official page.
10. Kraken, "Kraken Pro fees", https://www.kraken.com/pro/fees, accessed 2026-12-15, official page.
11. Kraken (Payward Europe Solutions Ltd), "EEA Terms of Service", last updated 2 Dec 2026, https://www.kraken.com/legal/eea-terms, accessed 2026-12-15, official page.
12. Kraken Support, "Overview of cryptocurrency minimums", https://support.kraken.com/articles/205893708-minimum-order-size-volume-for-trading, accessed 2026-12-15, official page.
13. eToro, "Fees", https://www.etoro.com/trading/fees/, accessed 2026-12-15, official page.
14. eToro, Public API portal (Introduction, "Open and close market orders", "Rate Limits"), https://api-portal.etoro.com/, accessed 2026-12-15, official page.
15. Eurex, "Micro-DAX Options, Contract Specifications", https://www.eurex.com/ex-en/markets/idx/dax/Micro-DAX-Options-3371520, accessed 2026-12-15, official page.
16. Czech National Bank, daily FX fixing (14 Dec 2026), https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt, accessed 2026-12-15, official page.
17. Kraken Support, "Using the Kraken API with a third party service", last updated 1 Apr 2025, https://support.kraken.com/articles/360041395271-using-the-kraken-api-with-a-third-party-service, accessed 2026-12-15, official page.

Leads not accessed: IBKR TWS/Web API pacing limits (ibkrcampus.com, 403); IBKR KB "MiFID
Categorisation" and trading-permission requirements (JavaScript shell); Bitvavo fees (403);
Coinbase Advanced fees (403); Bitstamp fee schedule (empty); Coinmate API docs (403); CME
Micro E-mini exchange fees and contract specifications; Eurex and CME KID listings; ESMA
supervisory briefing on algorithmic trading (ESMA74-1505669079-10311, not re-opened; recorded
in D4 from run 20261212T0300).
