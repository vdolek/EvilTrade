# Decisions

What the research has to decide, what the user has already decided, and what is still waiting
for the user. The 21:00 review run keeps this file up to date. The 00:00 planning run uses it
to choose topics.

_Last updated: 2026-12-11 (user answers to U-1 to U-3). Earlier 2026-12-10 (daily review 20261210T2100: first leading options for D1 to D4 and D7)._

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
| 2026-12-10 | Among the other goals, the research must give the knowledge to estimate approximately the return over time for different strategies and different starting account sizes (see `BENCHMARK.md`, "Return over time"). |

## Key decisions

Status: `open` (no leading option), `tentative` (leading option, evidence still thin),
`decided` (evidence at least medium and stable, or the user decided).

| ID | Decision | Status | Leading option | Confidence | Supporting runs |
|----|----------|--------|----------------|------------|-----------------|
| D1 | Go / no-go: active trading bot, or automated passive / low-frequency investing, or nothing | tentative | Automated passive investing in the benchmark ETF as the default; an active bot only at position frequency (12 or fewer round trips a year) and only for a strategy with documented post-publication, net-of-cost edge, framed as a capped experiment | medium | [0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md), [0900](runs/20261210T0900_Broker-Costs-API/README.md), [1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) |
| D2 | Market and product (shares, ETFs, futures, CFDs, FX, crypto, ...) | tentative | Unleveraged fractional UCITS ETFs and shares; spot crypto at a MiCA-authorised provider only as an optional second market; no CFDs, futures or options in the test phase | medium | [1200](runs/20261210T1200_EU-Retail-Products-Min-Size/README.md), [0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md) |
| D3 | Horizon (intraday, swing, position, passive) | tentative | Passive or position (12 or fewer round trips a year); intraday ruled out at all four account sizes, swing unless an edge of 5+ points a year is found. Not yet challenged by a devil's-advocate run | medium for "intraday not viable", low for "position beats passive" | [1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md), [0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md), [0900](runs/20261210T0900_Broker-Costs-API/README.md) |
| D4 | Platform / broker, for the test account and for the scaled account | tentative | Test account: Trading 212 Invest (no minimum fee, official API; but the API is beta and trades only in the account's primary currency). Scaled account (from about 50 000 CZK): Interactive Brokers. Not for a bot: XTB (no API), Degiro (terms forbid automation), Fio (cost) | medium for costs, low for API stability | [0900](runs/20261210T0900_Broker-Costs-API/README.md), [1500](runs/20261210T1500_Benchmark-ETF-Definition/README.md), [1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) |
| D5 | Strategy type: rule-based, statistical, ML, LLM, or a hybrid | open | (Being algorithmic is not an edge in itself; backtest Sharpe ratios barely predict live results, run 0300 #14) | | [0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md) |
| D6 | Validation protocol: what the 1 000 to 5 000 CZK test has to show, kill criteria, when to scale | open | (Constraint found: fixed costs of a server and real-time data exceed a 2 000 CZK account, so the test can check the mechanics of a low-frequency bot, not an intraday edge) | | [1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) |
| D7 | Tax and legal setup for a Czech natural person | tentative | Trade as a non-business natural person (s. 10 ITA), no trade licence; per-lot records with one CZK conversion method per year; securities exempt after more than 3 years or under 100 000 CZK gross proceeds a year; derivatives and CFDs never exempt; no loss carry-forward | high for securities and crypto, medium for derivatives | [0600](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md) |

## Questions for the user

Decisions that only the user can make. The review run adds them and repeats the open ones in
the daily summary. Answers are recorded with their date.

| ID | Asked | Question | Answer |
|----|-------|----------|--------|
| U-1 | 2026-12-10 | May money in the project be locked up until age 60 (DIP, long-term investment product, 15 % tax deduction on contributions), or must it stay liquid? This decides whether a DIP variant of the benchmark is relevant (run 1500). | 2026-12-11: No. The user already has a DIP; project money stays liquid. |
| U-2 | 2026-12-10 | Do you have taxable income in the Czech Republic against which a DIP deduction could be claimed? (Yes / no is enough; nothing personal goes into the repository.) | 2026-12-11: Not relevant (the user already has a DIP). |
| U-3 | 2026-12-10 | May `tools/benchmark.py` get two structure changes: (a) separate spread and fee parameters for the benchmark and for the active strategy, (b) a fixed yearly cost parameter (server, market data)? Runs 1500 and 1800 found that without them the tool either overstates the benchmark's cost or ignores costs that exceed a 2 000 CZK account. | 2026-12-11: Yes. Implemented the same day (`--bench-*` options, `--fixed-cost-yearly`). |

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
