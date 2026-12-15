# Autonomous API venues for a Czech natural person: futures, options, stocks/ETFs and spot crypto

- Run: 20261215T1200_Autonomous-API-Venues-CZ-Person
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-090 (absorbs Q-041, touches Q-064)   Decisions: D4 (also D2, D3)
- Research question: Which brokers and exchanges let a Czech natural person run a fully autonomous API bot on futures, options, stocks/ETFs and spot crypto (terms permit it, API, fees, minimums, market-data costs), and which is cheapest per strategy family?
- Devil's advocate: no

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
