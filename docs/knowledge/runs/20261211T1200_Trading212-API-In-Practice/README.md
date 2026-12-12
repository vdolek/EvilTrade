# Trading 212 Public API in practice for a Czech resident

- Run: 20261211T1200_Trading212-API-In-Practice
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-038, Q-010   Decisions: D4, D1
- Research question: Can a Czech resident run an automated low-frequency strategy (or automated passive investing) on the Trading 212 Public API: EUR primary currency, order types, fractional minimums, rate limits, terms on automation, and risk that the beta is withdrawn?
- Devil's advocate: no
- Length note: about 3 900 words including tables and the source list (about 2 400 in TL;DR to Analysis). Not split: the terms, currency and technical limits jointly decide D4.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. A Czech resident can open an Invest account at the Trading 212 EU entity (Trading 212
     Markets Ltd., Cyprus, or the Bulgarian entity) and can choose EUR as the main (base)
     currency at sign-up; changing it later is restricted or requires support / a new account.
     Expected confidence medium (help-centre pages may be region-specific).
  2. The live API supports market, limit, stop and stop-limit orders on Invest accounts;
     market orders accept fractional quantities; the minimum is about EUR 1 per order (as in
     the app). Extended hours / time-in-force options are limited (DAY / GTC).
  3. Rate limits are per endpoint and low (around 1 request per second or less for order
     placement, stricter for history), which is ample for 12 or fewer round trips a year.
  4. The terms do not forbid automation through the official API; they make the client
     responsible for API-key security and give Trading 212 the right to change or withdraw
     the API at any time without notice. No explicit SLA.
  5. Withdrawal risk is real but the impact on a low-frequency or passive strategy is small,
     because the fallback (manual orders or a built-in "pie" / recurring investment) costs
     the same.
- Why this prior: runs 20261210T0900 and 20261210T1800 found the API beta, Invest/ISA only,
  primary-currency only, with documented limit/stop endpoints and per-account rate limits;
  20261210T1200 found that fractional limit/stop orders must be sized in shares. Brokers
  usually reserve the right to change any service.
- What would refute or change it: a help-centre or terms statement that the account currency
  is fixed by country of residence (CZK for Czech clients) or cannot be EUR; documentation
  that live API orders are market-only or that fractional quantities are not accepted; a
  clause forbidding automated / algorithmic trading or "excessive" order activity; an
  announcement of the API's end or of a paid tier; evidence that EU clients cannot use the
  API.
- Search plan: Trading 212 official API documentation (docs.trading212.com, the OpenAPI
  spec), help-centre articles (account currency, API, Pies & AutoInvest, fractional shares,
  order types), Terms of Business / client agreement and order execution policy of the EU
  entity (PDFs), regulator registers (CySEC, FSC Bulgaria) only for the entity identity;
  GitHub release notes / changelog of the API if official. Opposite-answer searches:
  "Trading 212 API discontinued", "Trading 212 API terms prohibited automated trading",
  "Trading 212 account currency cannot be changed", "Trading 212 API live market orders only".
  Forums and social media are not evidence; they may only point to official pages.

## TL;DR

The Trading 212 API works technically for a low-frequency strategy (live market, limit, stop and
stop-limit orders, fractional quantities, rate limits far above 12 trades a year), but the
contract forbids exactly what EvilTrade wants to build. Both the API Terms (updated
12.11.2026) and the Invest Terms of Trading 212 Markets Ltd, the Cyprus entity that serves Czech
residents, expressly prohibit "Algorithmic Trading", defined as a computer algorithm deciding
whether, when, at what price or in what size to trade "with limited to no human intervention";
the Invest Terms allow the broker to close such an account, and the API licence is "only for
testing purposes". The primary account currency is fixed at opening and cannot be changed, and
API orders execute only in that currency, so a CZK account pays FX on every API trade; whether
EUR is offered to Czech residents could not be verified. The D4 lean "Trading 212 for the test
bot" therefore fails for a fully automated bot; Trading 212 stays fine for the passive default
(its own AutoInvest is a compliant, built-in automation) and possibly for a human-confirmed,
semi-automated design.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The API Terms state: "You are expressly prohibited from using our API for Algorithmic Trading purposes or for providing any commercial services". The API Terms take priority over the Invest Terms for API use. | [1] | cl. 4.2(a), p. 4; cl. 1.2, p. 1 | primary (published 12.11.2026) | high |
| 2 | "Algorithmic Trading" is defined in both documents as trading "where a computer algorithm automatically determines individual parameters of Orders, such as whether to initiate the Order, the timing of execution, price or quantity of the Order, or how to manage the Order after its submission, with limited to no human intervention". | [1], [2] | [1] cl. 11, p. 10; [2] Definitions, p. 59 | primary | high |
| 3 | The Invest Terms of Trading 212 Markets Ltd prohibit using the Share Dealing Services "for Algorithmic Trading purposes" and reserve the right "to unilaterally close any such Invest Account", without liability. This applies whatever channel is used, not only the API. | [2] | cl. 5.1, p. 7 | primary (published 07.08.2026) | high |
| 4 | The API licence is "revocable" and granted "solely for your personal use [...] and only for testing purposes". | [1] | cl. 6.1, 6.2, p. 6 | primary | high |
| 5 | The API is "in beta testing"; Trading 212 may "suspend or terminate all or any part of the API functionality [...] at any time, without reason or notice", and may modify it without prior notice. | [1] | cl. 1.3, 5.3(b), 9.1 | primary | high |
| 6 | API documentation: beta; usable only for Invest and Stocks ISA accounts; "Orders can be executed only in the primary account currency"; multi-currency accounts are not supported through the API. | [3] | General Information; API Limitations | primary | high |
| 7 | The primary currency is chosen at account opening, the choice "differ[s] based on your country of residency", and "cannot be changed"; a client may not hold two accounts. EUR and CZK are among supported currencies, but whether a Czech resident may pick EUR as primary currency was not verifiable (the website page listing currencies per country returned 403). | [2], [6] | [2] cl. 4.8, p. 6; help-centre articles 360007308078, 11700242769565, 360008603397, 11669719976093 | primary | high for "fixed at opening, one account"; EUR for Czech residents: not verified |
| 8 | Czech residents are served by Trading 212 Markets Ltd (Cyprus), licensed by CySEC, licence 398/21. | [7] | "Entities and associated countries"; page footer | primary | high |
| 9 | Live API supports market, limit, stop and stop-limit orders; time validity DAY or GOOD_TILL_CANCEL; orders only by quantity, not by value; the market-order endpoint "is not idempotent" (a retry can duplicate an order). | [4], [5] | order endpoint pages; API key article | primary | high |
| 10 | Rate limits per account: market orders 50 requests a minute; limit, stop and stop-limit 1 request per 2 s; pending orders and account summary 1 per 5 s; positions 1 per s; instrument list 1 per 50 s; at most 50 pending orders per ticker. | [3], [4] | Rate Limiting; endpoint pages | primary | high |
| 11 | Fractional market, limit, stop and stop-limit orders are supported; limit and stop orders for fractions are set in shares; decimal places depend on price (e.g. 4 for a price of 100 to below 1 000). Minimum order value is not stated in any document that could be opened; the broker may change minimum and maximum order sizes at any time. | [9], [2] | fractional article; [2] cl. 12.11, p. 24 | primary | high (minimum value: not found) |
| 12 | All API orders are "processed by Trading 212's Systematic Internaliser", i.e. executed against the broker's own inventory using a reference exchange price; the API Terms warn of "wider spreads". | [1], [12], [9] | [1] cl. 3.4, 1.4; [12] cl. 10.3, 11.2 | primary | high |
| 13 | The API gives no real-time market data ("You will not receive real-time information on Market Data"). | [1] | cl. 7.1(b), p. 8 | primary | high |
| 14 | The Pies API is deprecated: "while still operational, won't be further supported and updated". | [4] | Pies (Deprecated) section | primary | high |
| 15 | Built-in AutoInvest places recurring buys on a schedule chosen by the client, into a Pie or a single instrument, as an execution-only service with no discretion by Trading 212; orders at 07:00 GMT; Trading 212 Markets Ltd clients can fund it from free cash; Pie orders run in the primary currency (FX fee if the asset is in another currency). | [10], [11] | [11] cl. 4.1, 4.2, 4.10; help-centre AutoInvest and Pies articles | primary | high |
| 16 | With per-trade FX (CZK primary account trading an EUR ETF through the API), the gross return needed to match the benchmark at 12 round trips rises from 8.01 % to 11.61 % (7 % scenario, 1 year, 2 000 CZK); at 2 round trips from 7.01 % to 7.61 %. | own, via `tools/benchmark.py` | `data/benchmark_grid.txt` | own (recomputes primary inputs; spread still a placeholder) | low |

## Analysis

### 1. The decisive point: the terms forbid algorithmic trading

Q-038 asked whether the terms permit automated strategies. They do not. The prohibition is
explicit in two independent documents, current and dated: the API Terms (#1) and the Invest
Terms of the entity a Czech resident contracts with (#3). The definition (#2) is broad: it
covers any computer algorithm that decides *whether* to place an order, its *timing*, *price*
or *quantity* "with limited to no human intervention". A moving-average or momentum bot that
places monthly orders by itself fits this definition however rarely it trades. Low frequency
is not an exception in the text; only "scalping" is defined separately as a further prohibited
practice.

The wording mirrors the MiFID II definition of algorithmic trading (Art. 4(1)(39) of Directive
2014/65/EU), which this run tried to open on EUR-Lex for comparison but could not (search log
#25). The comparison is therefore not used as evidence. What matters for EvilTrade is the
contract, and the contract wording was read in full.

The sanction is real: the Invest Terms allow Trading 212 to close the account (#3), and the API
Terms allow access to be revoked at any time without reason (#5). For a small test account the
money at stake is small, but account closure would also end the passive holding there (the
client may hold only one account, #7) and fractional shares are liquidated on transfer
(run 20261210T1200, #13), which would realise gains or losses at a moment not chosen by the
user.

Earlier runs did not see this. Run 20261210T0900 marked Trading 212 as "Automation allowed:
yes (official API)"; that was an inference from the existence of an official API, not from
the terms. Whether the clause is new (API Terms updated 12.11.2026) or older could not be
checked: the 2025 archive copy could not be downloaded (search log #6). Either way it is the
current contract.

### 2. What remains possible at Trading 212

- **Automated passive investing through Trading 212's own AutoInvest** (#15). The broker
  executes the client's standing instruction; it is the broker's feature, not a client
  algorithm. This covers the D1 default (regular purchase of the benchmark ETF) without any
  code. A Pie runs in the primary currency, so with a CZK primary account each purchase of an
  EUR ETF pays the 0.15 % FX fee once, which is the same as the benchmark model's one-time
  conversion, so passive automation loses nothing on a CZK account.
- **Read-only use of the API** (positions, history, CSV exports, #1 cl. 3.3) for monitoring
  and tax records. This involves no orders and is outside the prohibition.
- **Semi-automated ("human-in-the-loop") trading.** A program computes the signal and prepares
  the order; the user reviews and confirms every order (in the app, or by explicitly triggering
  a single API call). Whether this counts as "limited to no human intervention" is a matter of
  interpretation. A human decision on every order is more than limited intervention, so the
  design is arguably outside the definition, but this is own inference (low). Only a written
  answer from Trading 212 would settle it; that contact is for the user (see Questions).
- **Demo environment.** The paper-trading environment involves no real "Trading in
  Instruments"; it remains usable for development and the paper stage of D6. Still, the API
  licence is "for testing purposes" (#4), which fits that use.

### 3. Technical facts (useful if a compliant design is chosen)

For 12 or fewer round trips a year the technical limits are irrelevant: one limit order per 2 s
and 50 market orders a minute (#10) are many orders of magnitude above the need. Points that
matter for the bot design:

- Orders by quantity only (#9): the bot must convert a CZK or EUR amount into a share quantity
  with the right decimal precision (#11) and handle rejections.
- The market-order endpoint is not idempotent (#9): after a timeout the bot must check pending
  orders and history before retrying, or it may buy twice.
- No real-time market data (#13) and no market-data endpoints (run 20261210T1800): prices come
  from elsewhere, consistent with an end-of-day design.
- Execution is against Trading 212's systematic internaliser (#12); the effective spread is the
  15:00 run's topic (Q-015). The API Terms' warning of "wider spreads" for API orders (#12)
  suggests not assuming exchange-level spreads.
- Pies API deprecated (#14): a bot should not build on Pies endpoints.

### 4. Currency

The primary currency is fixed at opening and the user can hold only one account (#7). If the
user already has a Trading 212 account in CZK, an API strategy on EUR ETFs pays 0.15 % FX on
every buy and every sell. Run 1800's set A already modelled this; this run's grid confirms the
effect (#16): at 12 round trips a year the break-even rises from 8.0 % to 11.6 % in the 7 %
scenario (1 year, 2 000 CZK), at 2 round trips from 7.0 % to 7.6 %. With 20 % volatility the
figures are 8.3 % and 11.9 %. Full grid (0/4/7/10 %, 1 and 3 years, all four account sizes) in
`data/benchmark_grid.txt`; break-even per round trip at 7 %, 1 year: 66.7 bps (EUR account)
and 96.7 bps (CZK account) at 12 trips. Whether a Czech resident can choose EUR could not be
verified (#7); the user can see it during sign-up. Parameters: tool defaults from
`BENCHMARK.md` (strategy half-spread 0.05 % placeholder, benchmark half-spread 0.02 %, FX
0.15 %, TER 0.14 %, tax 15 %, small-sales exemption 100 000 CZK for both sides because these
are securities), plus `--trade-fx-pct 0.0015` for the CZK case; fixed yearly cost 0 (user's own
infrastructure, end-of-day data).

### 5. Withdrawal risk

The beta can change or end at any time without notice (#5), the Pies API is already
deprecated (#14), and XTB switched off its API on 14 March 2025 (run 20261210T0900, reviewed).
For a passive or low-frequency strategy the practical impact of an API shutdown is small (the
same orders can be placed by hand or by AutoInvest at the same cost), but for any automated
design it is a single point of failure. The prohibition in section 1 makes this secondary.

### Counter-arguments and limitations

- **Tolerance in practice.** A GitHub organisation named "trading212-labs" publishes an "Agent
  Skills" plugin that lets AI assistants place live orders through the API (search log #24),
  which suggests that the company tolerates or even promotes programmatic use. Its affiliation
  with Trading 212 could not be verified, and tolerance is not permission: the signed terms
  govern, and enforcement is at the broker's discretion. Relying on non-enforcement would be
  gambling with the account.
- **Interpretation.** "Algorithmic Trading" might be read by the broker as targeting
  high-frequency or professional activity. The definition contains no frequency threshold, and
  the prohibition sits next to bans on commercial services, so the safe reading is the literal
  one. No court or regulator decision on this clause was found.
- **Unverified items.** EUR as primary currency for Czech residents, the minimum order value
  and per-country transaction minimums: the website page was blocked (403). These do not
  change the conclusion.
- **No counter-evidence found.** Two searches for an official statement permitting automated
  strategies (search log #22, #23, #27) found none; the only hits were forums, affiliate
  guides and unofficial wrappers.

### Deviations from the pre-registration

The prior was wrong on its most important point (4): it expected the terms not to forbid
automation. They do, explicitly, in two documents. Points 2, 3 and 5 were confirmed (order
types, fractional quantities, generous rate limits, real withdrawal risk with low impact for
low-frequency use). Point 1 was half confirmed: the primary currency is fixed at opening and
depends on residence, but EUR availability for Czech residents could not be verified. Beyond
the plan, the run also read the Pies and AutoInvest Terms because they became the compliant
alternative.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 API Terms prohibit Algorithmic Trading | API-Terms_EN.pdf downloaded again; same sha256 (12a479...5c9); clause 4.2(a) and definition matched the quote archive word for word | confirmed | none |
| #3 Invest Terms (Cyprus) prohibit it, account may be closed | Invest-Terms_EN.pdf downloaded again; same sha256 (a5a710...e91); clause 5.1 matched word for word | confirmed | none |
| #6 API orders only in primary account currency | docs.trading212.com/api re-fetched; sentence present | confirmed | none |

Extra counter-evidence search (search log #27): "Trading 212 Algorithmic Trading API account
closed automated trading bot terms human intervention". Results: the API Terms again, a UK
Financial Ombudsman decision about an unrelated identity case, forum threads (not admissible),
a Scribd copy. Nothing permits automated strategies. Conclusion unchanged.

Confidence caps: rows 1 to 15 are facts of record from primary documents dated within 12
months (cap high); row 7's EUR point and row 11's minimum are marked as not verified; row 16 is
`own` and stays low. The interpretation of human-in-the-loop designs (Analysis 2) is own
inference, low, and is not in Key findings.

## Implications for EvilTrade

- **D4 (platform), lean broken for an automated bot.** Trading 212 cannot host a fully
  automated strategy without breaching the client's contract (#1 to #3). It remains the
  cheapest venue for the passive default (AutoInvest, #15) and possibly for a semi-automated
  design where the user confirms each order. A fully automated bot needs a broker that permits
  it: Interactive Brokers explicitly offers its API to "Automate algorithmic trading strategies"
  (run 20261210T0900, reviewed), but its minimum fee makes a 2 000 to 5 000 CZK test expensive
  (1.2 % to 7.8 % one way at 2 000 CZK, same run). The review should change D4 to: passive and
  manual or human-confirmed orders at Trading 212; fully automated only at a broker whose terms
  permit it (IBKR), realistically from the scaled account size.
- **D1 (go / no-go).** Strengthens the passive default: its automation exists off the shelf and
  is compliant. An active bot at test size now faces a choice between a contract breach
  (Trading 212), high minimum fees (IBKR), or a human confirmation step.
- **D6 (validation).** The Trading 212 demo API remains usable for the paper stage; the live
  micro stage must either be human-confirmed at Trading 212 or run at IBKR.
- **D7.** Read-only API use for per-lot tax records stays possible.
- **Benchmark.** Unchanged: the benchmark is a buy-and-hold at Trading 212 and needs no API.

Questions for the user:

1. A fully automated bot is forbidden by the Trading 212 terms. Which way should the project go:
   (a) passive investing with Trading 212 AutoInvest (no own code for orders),
   (b) a semi-automated bot that prepares orders which you confirm one by one at Trading 212,
   (c) a fully automated bot at Interactive Brokers (higher costs at test size), or
   (d) ask Trading 212 support in writing whether (b) is permitted before deciding?
2. Do you already have a Trading 212 account, and in which primary currency? It cannot be
   changed and only one account is allowed. If you open one, check whether EUR is offered to
   Czech residents.

## Open questions

- 2026-12-11 | 20261211T1200_Trading212-API-In-Practice | Platforms and fees | D4, D1 | P1 | Trading 212 forbids algorithmic trading in its API and Invest Terms: which brokers available to a Czech resident explicitly permit fully automated retail trading via API, and what is their all-in cost for 2 000 to 50 000 CZK orders in UCITS ETFs (IBKR at small size, others)?
- 2026-12-11 | 20261211T1200_Trading212-API-In-Practice | CZ regulation and taxes | D4, D6 | P2 | Does a human-confirmed design (program proposes, user approves each order) fall outside "Algorithmic Trading" as defined by Trading 212 and by MiFID II Art. 4(1)(39), and has any broker, regulator or court interpreted "limited to no human intervention" for retail clients?
- 2026-12-11 | 20261211T1200_Trading212-API-In-Practice | Platforms and fees | D4 | P3 | Which primary currencies and minimum order values does Trading 212 Markets Ltd offer to Czech residents (website "Transaction minimums" page returned 403), and did API Terms versions before 12.11.2026 contain the algorithmic-trading prohibition?

## Sources

1. Trading 212, "API Terms" (Trading 212 UK Ltd, Markets Ltd, EU GmbH, AU Pty Ltd), last updated 12.11.2026. https://www.trading212.com/legal-documentation/API-Terms_EN.pdf, accessed 2026-12-11, official page (full text, PDF).
2. Trading 212 Markets Ltd, "Invest Terms", last updated 07.08.2026. https://www.trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf, accessed 2026-12-11, official page (full text, PDF).
3. Trading 212, "Trading 212 Public API (v0)", general information, rate limiting, API limitations. https://docs.trading212.com/api, accessed 2026-12-11, official page.
4. Trading 212, Public API reference, operation pages (place market, limit, stop, stop-limit order; pending orders; account summary; positions; instruments; Pies (Deprecated)). https://docs.trading212.com/api/orders/placemarketorder and sibling pages listed in `data/sources.md`, accessed 2026-12-11, official page.
5. Trading 212 Help Centre, "Trading 212 API key" (updated 2026-12-10). https://helpcentre.trading212.com/hc/en-us/articles/14584770928157-Trading-212-API-key, accessed 2026-12-11, official page.
6. Trading 212 Help Centre, "Can I change my account's primary currency?", "How do I select my Trading 212 account currency?", "Can I have two accounts on the platform?", "What is a multi-currency account?". https://helpcentre.trading212.com/hc/en-us/articles/360007308078, /11700242769565, /360008603397, /11669719976093, accessed 2026-12-11, official page.
7. Trading 212 Help Centre, "What are the supported countries?" (updated 2026-12-10), incl. entity footer. https://helpcentre.trading212.com/hc/en-us/articles/12933782261917, accessed 2026-12-11, official page.
8. (merged into 7)
9. Trading 212 Help Centre, "Can I trade with fractional shares?" (updated 2026-11-30). https://helpcentre.trading212.com/hc/en-us/articles/9511997937437, accessed 2026-12-11, official page.
10. Trading 212 Help Centre, AutoInvest and Pies articles: "Can I pick the time and date for AutoInvest?", "AutoInvest - Payments, Adjustments & Settings", "Pies & AutoInvest - Introduction", "Can I choose the currency in which to buy/sell assets for Invest accounts?". https://helpcentre.trading212.com/hc/en-us/articles/360014192518, /30668804460061, /30661163244317, /34159237080861, accessed 2026-12-11, official page.
11. Trading 212 Markets Ltd, "Pies and AutoInvest Terms", last updated 02.12.2026. https://www.trading212.com/legal-documentation/cy/invest/Pies-and-AutoInvest-Terms_EN.pdf, accessed 2026-12-11, official page (full text, PDF).
12. Trading 212 Markets Ltd, "Order Execution Policy", last updated 08.10.2026. https://www.trading212.com/legal-documentation/cy/common/Order-Execution-Policy_EN.pdf, accessed 2026-12-11, official page (full text, PDF).

Leads not accessed:
- Archived 2025 version of the API Terms (web.archive.org snapshot 2025-04-15): download not permitted in this session.
- Directive 2014/65/EU (MiFID II), Art. 4(1)(39), on EUR-Lex: challenge page (HTTP 202, empty body), three attempts.
- Trading 212 website pages "Terms & Fees" and "Transaction minimums" (www.trading212.com/terms...): HTTP 403.
- GitHub repository trading212-labs/agent-skills: README read through the jsDelivr CDN; ownership not verifiable (GitHub API access refused in this session). Used only as a counter-argument, not as evidence.

## Review note 2026-12-11

Daily review [20261211T2100](../20261211T2100_Daily-Review/README.md): Verified #1, #3, #6, #7, #15 and, at random, #9 and #11: all confirmed. Trading 212 published a new version of the Invest Terms on 11.12.2026 (after this run read the 07.08.2026 version); the review re-read it: cl. 5.1 still prohibits use of the Share Dealing Services "for Algorithmic Trading purposes" and keeps the right to close the account, and the definition is unchanged. The user's answers to both questions (2026-12-11) are recorded in DECISIONS.md (U-4, U-5); D4 changed as this run proposed.

## Review note 2026-12-12

Analysis 2 called a design in which the user confirms every order "arguably outside the
definition" (own inference, low). Run
[20261212T0300](../20261212T0300_Human-Confirmed-Orders-Algo-Definition/README.md) found ESMA's
supervisory briefing of 26 February 2026 (para. 13): a human authorising orders before submission
"does not negate the fact that a computer algorithm has determined individual parameters". Re-read
by the review on 2026-12-12 (confirmed). Treat a one-click approval of a program-built order as
prohibited at Trading 212; only "the bot informs, the user sets the order and enters it" is clearly
outside.
