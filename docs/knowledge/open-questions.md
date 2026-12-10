# Open Questions

Backlog of research questions. The 00:00 planning run picks from the "Open" table. The 21:00
review run maintains the tables: it gives new questions an ID, pillar, priority and linked
decision, and marks answered ones with a link to the run.

**Any run may append new questions to the "Inbox" section at the end of this file** (one line
each). Nothing else in this file is edited by planning or research runs.

Priority: **P1** blocks a key decision in [DECISIONS.md](DECISIONS.md) · **P2** needed to
design the bot · **P3** useful later. Decisions D1 to D7 are defined in DECISIONS.md.

_Last updated: 2026-12-09 (initial backlog, written before any research). 2026-12-10: Q-015 raised to P1 at the user's request (the assumed spread drives every break-even so far)._
_2026-12-10: Q-031 (return over time) added at the user's request._

## Open

| ID | P | Pillar | Decision | Question |
|----|---|--------|----------|----------|
| Q-001 | P1 | Markets and products | D3 | Which trading horizon (intraday, swing, position, passive) is viable for a 2 000 to 5 000 CZK account, and for 50 000 to 100 000 CZK, after fees, spreads, FX costs and tax? |
| Q-002 | P1 | Platforms and fees | D4 | Which brokers and exchanges open to a Czech natural person have the lowest all-in cost for small, frequent trades (order fees, spread, FX, custody, inactivity, minimum deposit, minimum order, fractional shares) and an official API? |
| Q-003 | P1 | CZ regulation and taxes | D7 | How are trading gains taxed for a Czech natural person per product type (shares and ETFs, derivatives and CFDs, FX, crypto): time test, exemption for small yearly sales and what counts towards it, offsetting losses, record keeping? Law valid for tax years 2026 and 2027. |
| Q-004 | P1 | Strategies | D1 | Base rates: what share of retail day traders, retail algorithmic traders and CFD clients is profitable after costs (academic studies, regulator statistics), and what are the main failure modes? |
| Q-005 | P1 | Strategies | D5 | Rule-based, statistical, ML, LLM or hybrid: what does credible out-of-sample, net-of-cost evidence say about each for strategies a retail client can actually run? |
| Q-006 | P1 | Platforms and fees | D1 | Benchmark definition: which specific ETF and broker should BENCHMARK.md use, and what are the verified values of its cost and tax parameters? |
| Q-007 | P1 | Backtesting and data | D6 | What can a live test with 1 000 to 5 000 CZK actually prove? Sample sizes and statistical power, a validation ladder (backtest, walk-forward, paper trading, micro live), kill criteria fixed in advance. |
| Q-008 | P1 | Markets and products | D2 | Which products can an EU retail client legally and practically trade (UCITS and non-UCITS ETFs under PRIIPs/KID, shares, CFDs under ESMA measures, futures and micro futures, options, crypto under MiCA), and what are the minimum position sizes relative to a 2 000 CZK account? |
| Q-009 | P2 | Markets and products | D2, D3 | US pattern day trader rule: current status, and does it affect a Czech retail client at the candidate brokers (cash and margin accounts)? |
| Q-010 | P2 | Platforms and fees | D4 | Which candidate brokers allow automated trading in their terms, and what are their API limits, order types, and paper-trading or demo environments? |
| Q-011 | P2 | Strategies | D5 | Trend following and time-series momentum: evidence net of costs, after publication, at retail scale. |
| Q-012 | P2 | Strategies | D5 | Mean reversion, pairs trading and cross-sectional momentum: evidence net of costs, after publication, at retail scale. |
| Q-013 | P2 | Strategies | D3, D5 | Intraday strategies (opening-range, intraday momentum and reversal): evidence net of realistic retail costs. |
| Q-014 | P2 | Strategies | D1, D5 | Low-frequency systematic investing (regular investing, rebalancing, volatility targeting) against plain buy-and-hold: is there a net benefit? |
| Q-015 | P1 | Markets and products | D2, D4 | Real trading costs of small retail orders: spreads, slippage, order routing and payment for order flow in the EU, order types. How to estimate them realistically before trading? |
| Q-016 | P2 | Backtesting and data | D6 | Backtesting pitfalls (overfitting, multiple testing, look-ahead, survivorship) and the methods that guard against them. |
| Q-017 | P2 | Backtesting and data | D2 | Reliable free or cheap historical and live data for the candidate markets: quality, licence terms, survivorship bias. |
| Q-018 | P2 | Risk management | D6 | Position sizing and risk limits for small accounts: fractional Kelly, volatility-based sizing, drawdown limits, risk of ruin. |
| Q-019 | P2 | Markets and products | D2 | Crypto as a candidate market: costs on regulated EU venues, 24/7 operation, MiCA, custody and counterparty risk, and evidence on strategy profitability after costs. |
| Q-020 | P2 | Markets and products | D2 | CFDs and leveraged FX: ESMA restrictions, leverage limits, negative balance protection, published client loss rates. Is anything here compatible with "no gambling"? |
| Q-021 | P2 | CZ regulation and taxes | D7 | Can systematic trading by a natural person be reclassified as a business activity, with consequences for tax and for social and health insurance? |
| Q-022 | P2 | Risk management | D4 | Counterparty and platform risk: broker domicile and regulator, segregation of client assets, investor compensation schemes. |
| Q-023 | P3 | Infrastructure | | Where should the bot run (cloud server or home server): reliability, monitoring, alerting, failure handling, cost relative to the account size? |
| Q-024 | P3 | Infrastructure | | Security: API keys without withdrawal rights, secret handling given a public repository, two-factor authentication. |
| Q-025 | P3 | Infrastructure | | Open-source frameworks for backtesting and live execution: maturity, licence, broker connectivity. |
| Q-026 | P3 | Strategies | D5 | LLMs in the loop (news and sentiment signals): out-of-sample evidence, look-ahead contamination in LLM backtests, cost and latency. |
| Q-027 | P3 | Strategies | D5 | Which ML approaches have credible evidence in finance, and are they reachable with retail data and capital? |
| Q-028 | P3 | CZ regulation and taxes | D7 | Regulatory duties relevant to a retail client who trades algorithmically: scope of MiFID II algorithmic-trading rules, market abuse rules, broker restrictions. |
| Q-029 | P3 | Risk management | D6 | Governance: how to stop the operator from overriding the bot, and the rules for scaling from 5 000 CZK to 50 000 or 100 000 CZK. |
| Q-030 | P3 | Markets and products | D2, D4 | Currency risk and FX costs for an investor whose base currency is CZK; hedged and unhedged funds. |
| Q-031 | P2 | Strategies | D1, D5 | Return over time: for each strategy class considered, what realistic gross yearly return range (pessimistic, base, optimistic), volatility and drawdown does the evidence support after publication decay, so that `benchmark.py --project` can estimate the result over 1 to 10 years for any starting account size? Also: a realistic forward-looking return range for the benchmark ETF. |

## Answered

| ID | Question | Answer in run |
|----|----------|---------------|
| | _None yet._ | |

## Inbox

New questions from runs, one line each, appended at the end. The review run moves them into
the tables above. Format:

`- YYYY-MM-DD | <run folder> | <pillar> | <decision, e.g. D3> | <suggested P1/P2/P3> | <question>`

Older lines without decision and priority are valid; the review fills those in. At most 5 lines
per run, only questions that could change a decision or the bot design (PROTOCOL 6).

- 2026-12-10 | 20261210T0000_Daily-Plan | CZ regulation and taxes | Does the Czech long-term investment product (DIP, tax deduction for contributions since 2024) change the benchmark for a Czech natural person, which brokers offer it, and does it allow an ETF buy-and-hold strategy within the user's account sizes?
- 2026-12-10 | 20261210T0300_Retail-Trader-Base-Rates | Strategies | Is there any peer-reviewed or regulator evidence on the live, net-of-cost results of retail automated traders (broker API accounts, MetaTrader expert advisors, copy-trading), as opposed to backtests?
- 2026-12-10 | 20261210T0300_Retail-Trader-Base-Rates | Risk management | Which failure modes in the retail base-rate studies does automation remove (attention, overconfidence, persistence after losses) and which remain (no gross edge, costs, overfitting)? Can a pre-registered kill rule address the remaining ones?
- 2026-12-10 | 20261210T0300_Retail-Trader-Base-Rates | Strategies | Do retail investors who trade at low frequency (monthly or less) also trail the index after costs, and by how much (investor return gap in funds and ETFs, from trusted sources)?
- 2026-12-10 | 20261210T0300_Retail-Trader-Base-Rates | Platforms and fees | Updated base rates: full SEBI F&O study for FY25, recent ESMA or ČNB CFD loss statistics, and a dated table of the mandatory CFD loss-rate warnings of brokers that serve Czech clients.
- 2026-12-10 | 20261210T0600_CZ-Tax-Trading-Gains | CZ regulation and taxes | Are CFD and futures gains of a Czech natural person "other income" under s. 10(1)(b)(3) or s. 10(1)(r) (which would allow the 50 000 CZK exemption), and can derivative losses offset securities gains in the same year? Find a GFŘ, KV KDP or court source newer than 2017.
- 2026-12-10 | 20261210T0600_CZ-Tax-Trading-Gains | CZ regulation and taxes | Is a crypto-to-crypto swap (including into stablecoins) a taxable sale for a natural person, and how is the 100 000 CZK crypto limit counted for swaps? Check the GFŘ comprehensive crypto material when published.
- 2026-12-10 | 20261210T0600_CZ-Tax-Trading-Gains | CZ regulation and taxes | Do health and social insurance contributions apply to s. 10 trading income of an employee, and at what volume or degree of automation could the tax office treat automated trading as business income (s. 7)?
- 2026-12-10 | 20261210T0600_CZ-Tax-Trading-Gains | Backtesting and data | Should tools/benchmark.py get separate small-sales exemption parameters for the benchmark and for the active strategy, and model the 100 000 CZK cliff on actual proceeds? (A structure change that needs the user.)
- 2026-12-10 | 20261210T0900_Broker-Costs-API | Markets and products | Where do Trading 212 and XTB execute retail orders in EU ETFs and US shares, and what is the effective spread of a 2 000 to 50 000 CZK order compared with the Xetra or primary-market quote?
- 2026-12-10 | 20261210T0900_Broker-Costs-API | Platforms and fees | Trading 212 Public API: does live trading support limit and stop orders, what are the per-endpoint rate limits, do the terms explicitly permit automated strategies, and what is the risk that the beta API is withdrawn (XTB precedent, March 2025)?
- 2026-12-10 | 20261210T0900_Broker-Costs-API | Platforms and fees | Interactive Brokers for a small API account: required market-data subscriptions and their cost, Tiered third-party fees on Xetra, CZK base currency, and the cost of converting a 2 000 CZK deposit.
- 2026-12-10 | 20261210T0900_Broker-Costs-API | Platforms and fees | Saxo (CZ): Classic-tier commissions for Xetra ETFs and US shares, and whether retail clients may use OpenAPI for automated trading.
- 2026-12-10 | 20261210T0900_Broker-Costs-API | Markets and products | Which MiCA-authorised crypto venues serve Czech residents with an official API, at what fees below EUR 10 000 monthly volume, and is Coinmate MiCA-authorised?
- 2026-12-10 | 20261210T1200_EU-Retail-Products-Min-Size | Markets and products | D2, D3 | P2 | Did the CME E-nano equity index futures launch, does CME publish a PRIIPs KID for them so that IBKR offers them to EU retail clients, and what are their exchange margin, IBKR margin and all-in cost per contract?
- 2026-12-10 | 20261210T1200_EU-Retail-Products-Min-Size | Platforms and fees | D2 | P2 | What is the overnight financing cost of index and share CFDs at XTB and IBKR for a Czech retail client, and how does a 1-year CFD position compare with holding the UCITS ETF after financing and tax?
- 2026-12-10 | 20261210T1200_EU-Retail-Products-Min-Size | Infrastructure | D4 | P2 | Does the Trading 212 Public API accept fractional quantities (market and limit orders) for UCITS ETFs and shares, and with what minimum order value?
- 2026-12-10 | 20261210T1200_EU-Retail-Products-Min-Size | Markets and products | D2 | P3 | Has the EU Retail Investment Strategy amended PRIIPs or MiFID II in a way that changes retail access (KID format, US ETFs, execution-only) from 2027?
- 2026-12-10 | 20261210T1500_Benchmark-ETF-Definition | Backtesting and data | D1, D5 | P2 | Should tools/benchmark.py get a separate half-spread (and fee) parameter for the benchmark ETF and for the active strategy, so that verified low benchmark costs (Xetra ETF half-spread about 0.02 %) are not applied to strategy trades? (Structure change, needs the user.)
- 2026-12-10 | 20261210T1500_Benchmark-ETF-Definition | CZ regulation and taxes | D1, D7 | P2 | Which DIP providers offer cheap purchases of a global UCITS ETF (VWCE or similar) for small monthly contributions (fees, minimums, FX), and is a DIP with a global ETF the best passive option for this user if the money may be locked until age 60?
- 2026-12-10 | 20261210T1500_Benchmark-ETF-Definition | Markets and products | D1, D2 | P3 | Verify that VWCE (IE00BK5BQT80) or the fallback EUNL is tradable at Trading 212 and through its API, and check the cheapest all-world alternative (Amundi Prime All Country World, IE0003XJA0J9) from its official KID.
- 2026-12-10 | 20261210T1800_Horizon-Viability-Small-Account | Strategies | D1, D3, D5 | P1 | Is there peer-reviewed, post-publication, net-of-cost evidence that a low-turnover rule (12 or fewer round trips a year) on one or a few UCITS equity ETFs beats buy and hold by 1 to 5 percentage points a year?
- 2026-12-10 | 20261210T1800_Horizon-Viability-Small-Account | Platforms and fees | D4 | P2 | Can a Czech resident open a Trading 212 Invest account with EUR as the primary currency, and does the API (which trades only in the primary account currency) then trade EUR-listed UCITS ETFs with no FX fee per trade?
- 2026-12-10 | 20261210T1800_Horizon-Viability-Small-Account | Backtesting and data | D2, D4 | P2 | Which price data can a Trading 212 API bot use (the API has no market-data endpoints): free or cheap end-of-day and intraday sources for Xetra ETFs, their licence terms and cost?
- 2026-12-10 | 20261210T1800_Horizon-Viability-Small-Account | Backtesting and data | D1, D6 | P2 | Should tools/benchmark.py get a fixed yearly cost parameter (data, server, subscriptions)? A server plus real-time Xetra data cost more than a 2 000 CZK account. (Structure change, needs the user.)
- 2026-12-10 | 20261210T1800_Horizon-Viability-Small-Account | Strategies | D3 | P2 | Devil's advocate on "intraday is unviable": does the opening-range-breakout result of Zarattini, Barbon and Aziz (2024) survive realistic EU retail costs (Trading 212 spread and FX) and out-of-sample data after 2023?
