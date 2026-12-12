# Decisions

What the research has to decide, what the user has already decided, and what is still waiting
for the user. The 21:00 review run keeps this file up to date. The 00:00 planning run uses it
to choose topics.

_Last updated: 2026-12-12 (user answers to U-6 and U-7; the 21:00 review re-evaluates D1 and D6 with them). Earlier 2026-12-11 21:00 (daily review 20261211T2100: D4 lean changed after run 1200, D5 and D6 get first leading options, D1 and D3 survived a devil's-advocate run; user answers U-4, U-5; new questions U-6, U-7). Earlier 2026-12-11 (user answers to U-1 to U-3). Earlier 2026-12-10 (daily review 20261210T2100: first leading options for D1 to D4 and D7)._

## User constraints

Stated by the user (Martin). Runs treat these as fixed. Only record here what the user
actually said, with the date.

| Date | Constraint |
|------|------------|
| 2026-12-09 | Natural person (FO), tax resident in the Czech Republic. |
| 2026-12-09 | Test capital 1 000 to 5 000 CZK, to check that the approach works before risking more. |
| 2026-12-09 | If the bot earns trust, the account grows to about 50 000 CZK, at most 100 000 CZK. |
| 2026-12-09 | Markets and products are open; the user wants advice. |
| 2026-12-09 | Horizon: leans intraday "for the dynamics", but the research decides. |
| 2026-12-09 | Long-term viability. No gambling. |
| 2026-12-09 | The research must give the most realistic answer. It may conclude that active trading does not pay for this user, and may recommend a different strategy, including automated passive or low-frequency investing. |
| 2026-12-09 | Open goals: pick a platform where fees do not eat the account; decide between a purely analytical algorithm, AI, or a combination. |
| 2026-12-09 | The repository stays public for now. Nothing secret or personal goes into it. |
| 2026-12-11 | The user already has a DIP (long-term investment product). Money in this project must stay liquid (no lock-up until 60). A DIP variant of the benchmark is not needed. |
| 2026-12-11 | The user has own infrastructure that can run the bot at about zero cost. Server or hosting costs are not counted (fixed yearly cost for a server = 0). Market-data subscriptions still count if a design needs them. |
| 2026-12-11 | Explore all paths for automation (Trading 212 AutoInvest for passive investing, a semi-automated bot whose orders the user confirms at Trading 212, a fully automated bot at a broker that permits it, and a written question to Trading 212 support). Manual confirmation of each order is acceptable if there are few trades. (Answer to run 20261211T1200, via the project chat: "Zkusme prozkoumat všechny cesty. Pokud obchodů nebude hodně, tak mi nevadí ruční potvrzování.") |
| 2026-12-11 | The user already has a Trading 212 account with CZK as primary currency, and is willing to open another account in another currency if worthwhile. (Note: Trading 212 allows only one account per client, help-centre article 360008603397, re-checked 2026-12-11.) |
| 2026-12-12 | Probably willing to accept about 0.5 to 2 points a year lower expected return for roughly half the maximum drawdown (a once-a-month trend overlay on the benchmark ETF), answer "Asi ano" to U-6. |
| 2026-12-12 | The 1 000 to 5 000 CZK test checks only that the bot works and what trading costs; the move to 50 000 CZK is decided on that plus historical evidence, never on the test's profit (answer "Ano" to U-7). |
| 2026-12-10 | Among the other goals, the research must give the knowledge to estimate approximately the return over time for different strategies and different starting account sizes (see `BENCHMARK.md`, "Return over time"). |

## Key decisions

Status: `open` (no leading option), `tentative` (leading option, evidence still thin),
`decided` (evidence at least medium and stable, or the user decided).

| ID | Decision | Status | Leading option | Confidence | Supporting runs |
|----|----------|--------|----------------|------------|-----------------|
| D1 | Go / no-go: active trading bot, or automated passive / low-frequency investing, or nothing | tentative | Automated passive investing in the benchmark ETF as the default (Trading 212 AutoInvest does it without own order code). No active strategy with documented post-publication, net-of-cost edge has been found (single-index timing rules, factor, ML and LLM signals all checked). A once-a-month trend overlay (10-month SMA or 12-month momentum, long/cash) is an optional **risk** choice, about half the drawdown for about 0.5 to 2 points a year less expected return, not an edge (user question U-6). Survived a devil's-advocate run against it on 2026-12-11 | medium | [10/0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md), [10/0900](runs/20261210T0900_Broker-Costs-API/README.md), [10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md), [11/0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md) (devil's advocate), [11/0600](runs/20261211T0600_Strategy-Types-OOS-Evidence/README.md), [11/0900](runs/20261211T0900_Validation-Protocol-Small-Live-Test/README.md) |
| D2 | Market and product (shares, ETFs, futures, CFDs, FX, crypto, ...) | tentative | Unleveraged fractional UCITS ETFs and shares, preferably the most liquid EUR-traded ETFs (VWCE, EUNL class) during Xetra hours, where the spread is about 0.01 % to 0.02 % per side; spot crypto at a MiCA-authorised provider only as an optional second market; no CFDs, futures or options in the test phase | medium | [10/1200](runs/20261210T1200_EU-Retail-Products-Min-Size/README.md), [10/0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md), [11/1500](runs/20261211T1500_Real-Spreads-Small-Orders/README.md) |
| D3 | Horizon (intraday, swing, position, passive) | tentative | Passive or position (12 or fewer round trips a year); intraday ruled out at all four account sizes, swing unless an edge of 5+ points a year is found. At position frequency the documented single-index rules do not beat buy and hold in return (devil's-advocate run 2026-12-11; the lean survived) | medium for "intraday not viable" and for "position rules give no return edge" | [10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md), [10/0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md), [10/0900](runs/20261210T0900_Broker-Costs-API/README.md), [11/0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md) |
| D4 | Platform / broker, for the test account and for the scaled account | tentative (changed 2026-12-11) | **Passive default and human-confirmed orders: Trading 212** (cheapest at 2 000 to 5 000 CZK; AutoInvest is compliant built-in automation). **A fully automated bot is not allowed at Trading 212**: its API Terms (12.11.2026) and Invest Terms (11.12.2026) prohibit "Algorithmic Trading" ("limited to no human intervention") and allow account closure. Fully automated only at a broker whose terms permit it (Interactive Brokers), realistically from the scaled account (minimum fee). On the user's CZK account every API order in an EUR ETF pays 0.15 % FX per side. Execution quality does not separate the brokers for a liquid ETF; counterparty protection is similar (EUR 20 000 / 90 % schemes); avoid XTB fractional shares. Still open: whether a human-confirmed design is outside the prohibition (Q-048), and whether to ask Trading 212 in writing | high for the terms and costs, medium for the overall choice | [10/0900](runs/20261210T0900_Broker-Costs-API/README.md), [10/1500](runs/20261210T1500_Benchmark-ETF-Definition/README.md), [10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md), [11/1200](runs/20261211T1200_Trading212-API-In-Practice/README.md), [11/1500](runs/20261211T1500_Real-Spreads-Small-Orders/README.md), [11/1800](runs/20261211T1800_Broker-Counterparty-Risk/README.md) |
| D5 | Strategy type: rule-based, statistical, ML, LLM, or a hybrid | tentative (new 2026-12-11) | Simple, transparent, low-turnover rule-based logic; ML and LLMs only as tooling around the bot (data checks, monitoring, reports, code review), not as the source of return. No type has a reachable net-of-cost, post-publication edge for a long-only retail account (anomalies about 0 net, smart beta negative after listing, ML gains in microcaps and shorts, LLM news signals die at 20 bps per round trip) | medium for "no type has a reachable edge", low for the design choice | [11/0600](runs/20261211T0600_Strategy-Types-OOS-Evidence/README.md), [11/0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md), [10/0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md) |
| D6 | Validation protocol: what the 1 000 to 5 000 CZK test has to show, kill criteria, when to scale | tentative (new 2026-12-11) | Edge is judged only on pre-registered historical evidence with an honest trial count (deflated Sharpe ratio); a micro live test cannot prove an edge (a 2-point edge needs about 43 to 97 years for 50 % power) and checks only mechanics, measured costs per fill, tax records and operator behaviour, with kill rules fixed in advance; scale-up never depends on the live return (user question U-7). Paper stage on the Trading 212 demo API; the live micro stage must be human-confirmed at Trading 212 or run at a broker that permits automation | medium for "a small live test cannot prove an edge", low for the exact ladder | [11/0900](runs/20261211T0900_Validation-Protocol-Small-Live-Test/README.md), [10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md), [11/1200](runs/20261211T1200_Trading212-API-In-Practice/README.md) |
| D7 | Tax and legal setup for a Czech natural person | tentative | Trade as a non-business natural person (s. 10 ITA), no trade licence; per-lot records with one CZK conversion method per year; securities exempt after more than 3 years or under 100 000 CZK gross proceeds a year; derivatives and CFDs never exempt; no loss carry-forward. Any timing overlay forfeits the 3-year exemption (median holding about 8 months), so keep yearly gross proceeds at or below 100 000 CZK | high for securities and crypto, medium for derivatives | [10/0600](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md), [11/0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md) |

## Questions for the user

Decisions that only the user can make. The review run adds them and repeats the open ones in
the daily summary. Answers are recorded with their date.

| ID | Asked | Question | Answer |
|----|-------|----------|--------|
| U-1 | 2026-12-10 | May money in the project be locked up until age 60 (DIP, long-term investment product, 15 % tax deduction on contributions), or must it stay liquid? This decides whether a DIP variant of the benchmark is relevant (run 1500). | 2026-12-11: No. The user already has a DIP; project money stays liquid. |
| U-2 | 2026-12-10 | Do you have taxable income in the Czech Republic against which a DIP deduction could be claimed? (Yes / no is enough; nothing personal goes into the repository.) | 2026-12-11: Not relevant (the user already has a DIP). |
| U-3 | 2026-12-10 | May `tools/benchmark.py` get two structure changes: (a) separate spread and fee parameters for the benchmark and for the active strategy, (b) a fixed yearly cost parameter (server, market data)? Runs 1500 and 1800 found that without them the tool either overstates the benchmark's cost or ignores costs that exceed a 2 000 CZK account. | 2026-12-11: Yes. Implemented the same day (`--bench-*` options, `--fixed-cost-yearly`). |
| U-4 | 2026-12-11 | A fully automated bot is forbidden by the Trading 212 terms. Which way: (a) passive with AutoInvest, (b) semi-automated bot with each order confirmed by you at Trading 212, (c) fully automated at Interactive Brokers, (d) ask Trading 212 support in writing first? (run 1200) | 2026-12-11: Research all paths; manual confirmation is fine if there are few trades. |
| U-5 | 2026-12-11 | Do you have a Trading 212 account, and in which primary currency? (run 1200) | 2026-12-11: Yes, in CZK; willing to open another account in another currency if worthwhile (Trading 212 allows one account per client, so this needs checking, Q-047). |
| U-6 | 2026-12-11 | Would you accept about 0.5 to 2 percentage points a year lower expected return in exchange for roughly halving the worst loss (for example about -20 % to -45 % instead of -50 % to -58 %)? If yes, a once-a-month trend overlay on the benchmark ETF is a sensible "bot"; if no, plain buy and hold stays the default. (run 0300) | 2026-12-12: "Asi ano" (probably yes). A once-a-month trend overlay on the benchmark ETF is acceptable to the user in exchange for a smaller drawdown. |
| U-7 | 2026-12-11 | Do you accept that the 1 000 to 5 000 CZK test cannot show whether a strategy makes money (it would take decades), so that it checks only that the bot works correctly and what trading really costs, and that the move to 50 000 CZK is decided on that plus historical evidence, never on the test's profit? (run 0900) | 2026-12-12: "Ano" (yes). The test validates function and costs only; scale-up is decided on that plus historical evidence, never on the test's profit. |

## End-of-research criteria

The review run recommends ending the research phase (see PROTOCOL.md, weekly checkpoint) when
all of these hold:

1. D1 to D7 are each `tentative` or `decided` with at least medium confidence.
2. Every leading option has survived at least one devil's-advocate run.
3. Two consecutive days of runs did not change any leading option.
4. No open P1 question remains in `open-questions.md`.
5. The "Return over time" table in `BENCHMARK.md` has a row, with at least low confidence, for
   the leading option of D1 and for every strategy still under consideration.

The user decides whether the phase actually ends.
