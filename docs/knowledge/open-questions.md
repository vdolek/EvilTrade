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
_2026-12-10 21:00: Q-009 and Q-020 parked as P3 (D2 leans to unleveraged UCITS securities). Daily review moved the Inbox into the tables (Q-032 to Q-046), answered Q-001, Q-002, Q-003, Q-004, Q-006, Q-008._

## Open

| ID | P | Pillar | Decision | Question |
|----|---|--------|----------|----------|
| Q-005 | P1 | Strategies | D5 | Rule-based, statistical, ML, LLM or hybrid: what does credible out-of-sample, net-of-cost evidence say about each for strategies a retail client can actually run? |
| Q-007 | P1 | Backtesting and data | D6 | What can a live test with 1 000 to 5 000 CZK actually prove? Sample sizes and statistical power, a validation ladder (backtest, walk-forward, paper trading, micro live), kill criteria fixed in advance. Which failure modes of human traders does automation remove, and can a pre-registered kill rule address the rest (run 0300)? |
| Q-009 | P3 | Markets and products | D2, D3 | US pattern day trader rule: current status, and does it affect a Czech retail client at the candidate brokers (cash and margin accounts)? |
| Q-010 | P2 | Platforms and fees | D4 | Which candidate brokers allow automated trading in their terms, and what are their API limits, order types, and paper-trading or demo environments? |
| Q-011 | P2 | Strategies | D5 | Trend following and time-series momentum: evidence net of costs, after publication, at retail scale. |
| Q-012 | P2 | Strategies | D5 | Mean reversion, pairs trading and cross-sectional momentum: evidence net of costs, after publication, at retail scale. |
| Q-013 | P2 | Strategies | D3, D5 | Intraday strategies (opening-range, intraday momentum and reversal): evidence net of realistic retail costs. Devil's-advocate target: does the opening-range-breakout result of Zarattini, Barbon and Aziz (2024) survive EU retail costs and data after 2023 (run 1800)? |
| Q-014 | P2 | Strategies | D1, D5 | Low-frequency systematic investing (regular investing, rebalancing, volatility targeting) against plain buy-and-hold: is there a net benefit? |
| Q-015 | P1 | Markets and products | D2, D4 | Real trading costs of small retail orders: spreads, slippage, order routing and payment for order flow in the EU, order types. How to estimate them realistically before trading? Includes where Trading 212 and XTB execute and the effective spread of a 2 000 to 50 000 CZK order against the Xetra quote (run 0900). |
| Q-016 | P2 | Backtesting and data | D6 | Backtesting pitfalls (overfitting, multiple testing, look-ahead, survivorship) and the methods that guard against them. |
| Q-017 | P2 | Backtesting and data | D2 | Reliable free or cheap historical and live data for the candidate markets: quality, licence terms, survivorship bias. Note: the Trading 212 API has no market-data endpoints (run 1800). |
| Q-018 | P2 | Risk management | D6 | Position sizing and risk limits for small accounts: fractional Kelly, volatility-based sizing, drawdown limits, risk of ruin. |
| Q-019 | P2 | Markets and products | D2 | Crypto as a candidate market: costs on regulated EU venues, 24/7 operation, MiCA, custody and counterparty risk, and evidence on strategy profitability after costs. Also: which MiCA-authorised venues serve Czech residents with an API, fees below EUR 10 000 a month, is Coinmate authorised (run 0900)? |
| Q-020 | P3 | Markets and products | D2 | CFDs and leveraged FX: ESMA restrictions, leverage limits, negative balance protection, published client loss rates. Is anything here compatible with "no gambling"? |
| Q-021 | P2 | CZ regulation and taxes | D7 | Can systematic trading by a natural person be reclassified as a business activity, with consequences for tax and for social and health insurance? Also: do health and social insurance apply to s. 10 trading income of an employee (run 0600)? |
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
| Q-033 | P2 | Strategies | D1 | Is there peer-reviewed or regulator evidence on the live, net-of-cost results of retail automated traders (broker API accounts, expert advisors, copy trading), as opposed to backtests? (run 0300) |
| Q-034 | P2 | Strategies | D1 | Do retail investors who trade at low frequency (monthly or less) also trail the index after costs, and by how much (investor return gap in funds and ETFs)? (run 0300) |
| Q-035 | P3 | Strategies | D1 | Updated base rates: full SEBI F&O study for FY25, recent ESMA or ČNB CFD loss statistics, dated table of CFD loss warnings of brokers serving Czech clients. Cannot change the D1 lean. (run 0300) |
| Q-036 | P3 | CZ regulation and taxes | D7 | CFD and futures gains: s. 10(1)(b)(3) or s. 10(1)(r) (50 000 CZK exemption)? Can derivative losses offset securities gains in the same year? Parked: D2 excludes derivatives for now. (run 0600) |
| Q-037 | P2 | CZ regulation and taxes | D2, D7 | Is a crypto-to-crypto swap (including into stablecoins) a taxable sale for a natural person, and how is the 100 000 CZK crypto limit counted for swaps? (run 0600) |
| Q-038 | P1 | Platforms and fees | D4 | Trading 212 Public API in practice: can a Czech resident open an Invest account with EUR as primary currency (so the API trades EUR ETFs without per-trade FX); do live orders support limit and stop orders and fractional quantities, with what minimum; rate limits; do the terms permit automated strategies; risk that the beta is withdrawn (XTB precedent)? (runs 0900, 1200, 1800) |
| Q-039 | P3 | Platforms and fees | D4 | Interactive Brokers for a small API account: market-data cost and the USD 500 data threshold, Tiered third-party fees on Xetra, CZK base currency, cost of converting a small deposit. Needed only for the scaled account. (run 0900) |
| Q-040 | P3 | Platforms and fees | D4 | Saxo (CZ): Classic-tier commissions and whether retail clients may use OpenAPI for automated trading. Parked: custody fee makes Saxo uncompetitive. (run 0900) |
| Q-041 | P3 | Markets and products | D2, D3 | CME E-nano equity index futures: launched, PRIIPs KID available to EU retail at IBKR, margins and all-in cost per contract? Relevant only to the scaled account. (run 1200) |
| Q-042 | P3 | Markets and products | D2 | Overnight financing cost of index and share CFDs at XTB and IBKR, and a 1-year CFD position against the UCITS ETF after financing and tax. Parked: D2 excludes CFDs. (run 1200) |
| Q-043 | P3 | Markets and products | D2 | Has the EU Retail Investment Strategy amended PRIIPs or MiFID II in a way that changes retail access from 2027? (run 1200) |
| Q-045 | P3 | Markets and products | D1, D2 | VWCE (or EUNL) available at Trading 212 and through its API? Cheapest all-world alternative (Amundi Prime All Country World, IE0003XJA0J9) from its official KID. (run 1500) |
| Q-046 | P1 | Strategies | D1, D3, D5 | Is there peer-reviewed, post-publication, net-of-cost evidence that a low-turnover rule (12 or fewer round trips a year) on one or a few UCITS equity ETFs beats buy and hold by 1 to 5 percentage points a year? (run 1800; overlaps Q-011, Q-014) |

## Answered

| ID | Question | Answer in run |
|----|----------|---------------|
| Q-001 | Which trading horizon (intraday, swing, position, passive) is viable for a 2 000 to 5 000 CZK account, and for 50 000 to 100 000 CZK, after fees, spreads, FX costs and tax? | [20261210T1800_Horizon-Viability-Small-Account](runs/20261210T1800_Horizon-Viability-Small-Account/README.md): Intraday not viable at any size; swing needs 5+ points of edge; passive or position (12 or fewer round trips) remain (tentative, D3). |
| Q-002 | Which brokers and exchanges open to a Czech natural person have the lowest all-in cost for small, frequent trades (order fees, spread, FX, custody, inactivity, minimum deposit, minimum order, fractional shares) and an official API? | [20261210T0900_Broker-Costs-API](runs/20261210T0900_Broker-Costs-API/README.md): Trading 212 (no fee, 0.15 % FX, beta API) for small accounts, IBKR from about 50 000 CZK; XTB no API, Degiro forbids automation, Fio too expensive. Real spreads still open (Q-015). |
| Q-003 | How are trading gains taxed for a Czech natural person per product type (shares and ETFs, derivatives and CFDs, FX, crypto): time test, exemption for small yearly sales and what counts towards it, offsetting losses, record keeping? Law valid for tax years 2026 and 2027. | [20261210T0600_CZ-Tax-Trading-Gains](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md): s. 10 other income, 15 %; securities and crypto exempt after more than 3 years or under 100 000 CZK gross proceeds a year; derivatives never exempt; no loss carry-forward. |
| Q-004 | Base rates: what share of retail day traders, retail algorithmic traders and CFD clients is profitable after costs (academic studies, regulator statistics), and what are the main failure modes? | [20261210T0300_Retail-Trader-Base-Rates](runs/20261210T0300_Retail-Trader-Base-Rates/README.md): Most retail short-term traders lose (71 % to 97 % depending on market); about 1 % persistently profitable; no direct evidence on retail bots. |
| Q-006 | Benchmark definition: which specific ETF and broker should BENCHMARK.md use, and what are the verified values of its cost and tax parameters? | [20261210T1500_Benchmark-ETF-Definition](runs/20261210T1500_Benchmark-ETF-Definition/README.md): VWCE (IE00BK5BQT80) at Trading 212 in EUR; OCF 0.14 %; parameters adopted in BENCHMARK.md. |
| Q-008 | Which products can an EU retail client legally and practically trade (UCITS and non-UCITS ETFs under PRIIPs/KID, shares, CFDs under ESMA measures, futures and micro futures, options, crypto under MiCA), and what are the minimum position sizes relative to a 2 000 CZK account? | [20261210T1200_EU-Retail-Products-Min-Size](runs/20261210T1200_EU-Retail-Products-Min-Size/README.md): At 2 000 to 5 000 CZK only fractional UCITS ETFs and shares, spot crypto and leveraged CFDs fit; US ETFs blocked (no KID); futures and options too large. |
| (Inbox) | Separate small-sales exemption for benchmark and strategy in `benchmark.py` (run 0600) | Implemented 2026-12-10 (`--active-small-sales-exemption`). |
| Q-032 | DIP (long-term investment product): which providers offer cheap purchases of a global UCITS ETF for small contributions (fees, minimums, FX), and is a DIP with a global ETF the best passive option if the money may be locked until 60? Depends on user questions U-1 and U-2. (Inbox: plan 0000, run 1500) | 2026-12-11: dropped. The user already has a DIP and project money must stay liquid (DECISIONS.md, U-1). |
| Q-044 | Structure changes to `tools/benchmark.py`: separate spread and fee for benchmark and strategy; fixed yearly costs (server, data). Waiting for the user (U-3). (runs 1500, 1800) | 2026-12-11: implemented after the user approved (U-3). |

## Inbox

New questions from runs, one line each, appended at the end. The review run moves them into
the tables above. Format:

`- YYYY-MM-DD | <run folder> | <pillar> | <decision, e.g. D3> | <suggested P1/P2/P3> | <question>`

Older lines without decision and priority are valid; the review fills those in. At most 5 lines
per run, only questions that could change a decision or the bot design (PROTOCOL 6).
- 2026-12-11 | 20261211T0000_Daily-Plan | Platforms and fees | D1, D4 | P2 | Can the passive default be automated without custom code (e.g. a recurring investment plan or "pie" at Trading 212 or a savings plan at another broker), and what would a bot add over such a built-in plan in cost, control and tax records?
- 2026-12-11 | 20261211T0300_Low-Turnover-Rule-vs-BuyHold | Strategies | D1, D5 | P2 | Does a long/cash 10-month SMA or 12-month momentum rule on a global index (MSCI ACWI or FTSE All-World, in EUR and CZK, 1999 to 2026) show the same pattern as the US (lower return, about half the drawdown), using official index provider month-end levels?
- 2026-12-11 | 20261211T0300_Low-Turnover-Rule-vs-BuyHold | Backtesting and data | D1, D6 | P3 | Should `benchmark.py` charge the fund TER on the active strategy while invested and model the benchmark's volatility, so that risk overlays can be compared on drawdown and not only on mean return (adds to user question U-3)?
- 2026-12-11 | 20261211T0300_Low-Turnover-Rule-vs-BuyHold | Risk management | D1 | P3 | Is there peer-reviewed evidence that rule-based de-risking reduces retail investors' behaviour gap (selling after crashes), which would be the main argument for a trend overlay for this user?
- 2026-12-11 | 20261211T0600_Strategy-Types-OOS-Evidence | Markets and products | D1, D5 | P3 | Would a UCITS factor ETF (e.g. a world momentum or value fund) be a cheaper and simpler way to hold a factor tilt than a stock-picking bot, and what is its net record against VWCE since launch?
- 2026-12-11 | 20261211T0600_Strategy-Types-OOS-Evidence | Infrastructure | D5, D6 | P2 | Which LLM tooling roles (code generation and review, data validation, anomaly alerts, tax-record preparation) are worth building into the bot, and what are their running costs and failure modes?
- 2026-12-11 | 20261211T0900_Validation-Protocol-Small-Live-Test | Backtesting and data | D6, D5 | P2 | Should the repository keep a trial register (every strategy variant backtested by any run or by the bot project, with its Sharpe ratio) so that the deflated Sharpe ratio can be computed with an honest trial count, and how many variants have runs 0300 and 0600 already tried implicitly?
- 2026-12-11 | 20261211T0900_Validation-Protocol-Small-Live-Test | Backtesting and data | D6, D2 | P3 | Can breadth (the same low-frequency rule on many ETFs or country indices) shorten validation materially, given the correlation of equity markets (effective number of independent bets), and is it feasible with fractional ETFs at 2 000 to 50 000 CZK?
- 2026-12-11 | 20261211T0900_Validation-Protocol-Small-Live-Test | Platforms and fees | D4, D6 | P2 | How does the Trading 212 demo API fill orders (at which price, with which delay, any simulated spread), so that the paper stage can be compared with live fills, and is the demo environment available to Czech accounts?
- 2026-12-11 | 20261211T1200_Trading212-API-In-Practice | Platforms and fees | D4, D1 | P1 | Trading 212 forbids algorithmic trading in its API and Invest Terms: which brokers available to a Czech resident explicitly permit fully automated retail trading via API, and what is their all-in cost for 2 000 to 50 000 CZK orders in UCITS ETFs (IBKR at small size, others)?
- 2026-12-11 | 20261211T1200_Trading212-API-In-Practice | CZ regulation and taxes | D4, D6 | P2 | Does a human-confirmed design (program proposes, user approves each order) fall outside "Algorithmic Trading" as defined by Trading 212 and by MiFID II Art. 4(1)(39), and has any broker, regulator or court interpreted "limited to no human intervention" for retail clients?
- 2026-12-11 | 20261211T1200_Trading212-API-In-Practice | Platforms and fees | D4 | P3 | Which primary currencies and minimum order values does Trading 212 Markets Ltd offer to Czech residents (website "Transaction minimums" page returned 403), and did API Terms versions before 12.11.2026 contain the algorithmic-trading prohibition?
- 2026-12-11 | 20261211T1200_Trading212-API-In-Practice | (user answer, for DECISIONS.md) | D1, D4, D6 | P1 | USER ANSWER 2026-12-11 to the questions of run 1200 (Martin, via project chat): (1) "Zkusme prozkoumat všechny cesty. Pokud obchodů nebude hodně, tak mi nevadí ruční potvrzování." = research all paths (AutoInvest passive, human-confirmed semi-automated bot at Trading 212, fully automated bot at a broker that permits it, written question to Trading 212 support); manual confirmation of each order is acceptable if there are few trades. (2) "Ano, účet u Trading 212 mám v CZK. Pokud by to bylo vhodné, můžu si založit asi další účet v jiné měně." = the user has a Trading 212 account with CZK primary currency and is willing to open another account in another currency. Note for the review: the Trading 212 help centre says a client may not hold two separate accounts (article 360008603397, run 1200 #7), so a second EUR account may require closing the CZK one; planning should schedule runs covering every path.
