# Knowledge Index

Living summary of the reviewed conclusions of the EvilTrade research. Only the 21:00 review
run edits this file, after verifying the runs it summarises (see [PROTOCOL.md](PROTOCOL.md)).
Each conclusion is one or two lines, links to the runs that support it and states a
confidence level (high / medium / low). Detail stays in the runs.

Related: [DECISIONS.md](DECISIONS.md) (key decisions and their status) ·
[BENCHMARK.md](BENCHMARK.md) (standard benchmark and cost model) ·
[open-questions.md](open-questions.md) (backlog).

_Last updated: 2026-12-11 (review [20261211T2100](runs/20261211T2100_Daily-Review/README.md), day 2, 6 runs reviewed; total 12)._

Run links: [0300] = [20261210T0300_Retail-Trader-Base-Rates](runs/20261210T0300_Retail-Trader-Base-Rates/README.md),
[0600] = [20261210T0600_CZ-Tax-Trading-Gains](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md),
[0900] = [20261210T0900_Broker-Costs-API](runs/20261210T0900_Broker-Costs-API/README.md),
[1200] = [20261210T1200_EU-Retail-Products-Min-Size](runs/20261210T1200_EU-Retail-Products-Min-Size/README.md),
[1500] = [20261210T1500_Benchmark-ETF-Definition](runs/20261210T1500_Benchmark-ETF-Definition/README.md),
[1800] = [20261210T1800_Horizon-Viability-Small-Account](runs/20261210T1800_Horizon-Viability-Small-Account/README.md);
day 2: [11/0300] = [20261211T0300_Low-Turnover-Rule-vs-BuyHold](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md),
[11/0600] = [20261211T0600_Strategy-Types-OOS-Evidence](runs/20261211T0600_Strategy-Types-OOS-Evidence/README.md),
[11/0900] = [20261211T0900_Validation-Protocol-Small-Live-Test](runs/20261211T0900_Validation-Protocol-Small-Live-Test/README.md),
[11/1200] = [20261211T1200_Trading212-API-In-Practice](runs/20261211T1200_Trading212-API-In-Practice/README.md),
[11/1500] = [20261211T1500_Real-Spreads-Small-Orders](runs/20261211T1500_Real-Spreads-Small-Orders/README.md),
[11/1800] = [20261211T1800_Broker-Counterparty-Risk](runs/20261211T1800_Broker-Counterparty-Risk/README.md).

## Platforms and fees

- At 2 000 to 5 000 CZK only brokers without a minimum fee per order work: Trading 212 (no commission, 0.15 % FX) and XTB (no commission, 0.5 % FX). At IBKR, Degiro, Lynx and Fio a 2 000 CZK ETF order costs 1.2 % to 7.8 % one way. **high** (fees checked 2026-12-10) [0900]
- Only Trading 212 combines no minimum fee with an official API, but the API is beta, Invest and ISA accounts only, and trades only in the account's primary currency (a CZK account pays 0.15 % FX on every buy and sell, 0.30 % per round trip). **high** for the facts, **low** for API stability [0900], [1800]
- **Trading 212 forbids a fully automated bot.** Its API Terms (12.11.2026) and Invest Terms (re-checked in the 11.12.2026 version) prohibit "Algorithmic Trading" (an algorithm decides orders "with limited to no human intervention") and allow closing the account; the API licence is revocable and "only for testing purposes". Fine for passive investing (built-in AutoInvest, execution-only) and possibly for human-confirmed orders (Q-048). **high** [11/1200]
- Trading 212 API in practice: market, limit, stop and stop-limit orders, fractions by quantity only, market-order endpoint not idempotent, rate limits far above 12 trades a year, demo environment for paper trading; primary currency fixed at opening, one account per client. **high** [11/1200], [11/0900]
- Execution: Trading 212's internaliser fills "no worse than" the reference best bid/ask, adds no spread and takes no payment for order flow (banned EU-wide since 1 July 2026); execution quality does not separate Trading 212 from IBKR for a liquid ETF; FX and minimum fees do. **high** for the policy, **medium** for comparisons [11/1500]
- XTB switched its API off on 14 March 2025; Degiro's client agreement forbids algorithmic trading and automated tools (medium, source not re-accessible at review); Fio adds about 3 % FX per conversion. None of them suits a bot. **high / medium** [0900]
- Client-asset protection is similar: Trading 212 Markets Ltd (Cyprus ICF), IBKR Ireland (Irish ICS) 90 % up to EUR 20 000, XTB (Polish KDPW) 100 % to EUR 3 000 and 90 % above, at most EUR 20 100; all user sizes are far below the caps; payouts take months to over a year. XTB's own risk declaration says fractional rights are not protected in its bankruptcy: avoid XTB fractions. **high** for scheme terms, **medium** for XTB fractions (2023 document) [11/1800]
- Interactive Brokers has the most complete API and becomes cost-competitive from about 50 000 CZK (Tiered 0.05 %, min. EUR 1.25); market data is switched off below USD 500 of equity, real-time Xetra L1 costs EUR 16.25 a month. **high** [0900], [1800]
- Crypto venues with an API charge 0.40 % to 0.80 % per side at retail volume, several times a Trading 212 trade. **high** (Kraken), **medium** (Coinmate) [0900]

## Markets and products

- US-domiciled ETFs are blocked for EU retail clients (no PRIIPs KID); UCITS ETFs and listed shares are non-complex and need no appropriateness test. **high** for broker practice, **medium** for the law texts (versions older than 12 months) [1200]
- At 2 000 to 5 000 CZK only fractional UCITS ETFs and shares and spot crypto can be held without leverage; CFDs only with leverage (ČNB/ESMA caps 30:1 to 2:1); one Micro-DAX future is about 636 000 CZK notional; one short-dated Micro-DAX option costs 2 300 to 5 600 CZK. **high** for sizes [1200]
- Since 1 July 2026 only MiCA-authorised providers may serve Czech crypto clients (11 domestic CASPs authorised). **high** [1200]
- Horizon: intraday is not viable at any of the four sizes (round-trip cost 10 to 40 bps at Trading 212 against about 1.7 bps a day gross for the best documented intraday effect); swing (about 50 round trips) needs 12 % to 28 % gross against a 7 % benchmark; position (12 or fewer) is cost-feasible but needs a real 1 to 5 point yearly edge. **medium** for "intraday not viable", **low** for the edge sizes [1800]
- Spread is no longer a material cost for VWCE: Xetra liquidity measure 2.14 to 3.58 bps per round trip (EUR 100 000) in 2026, about 0.01 % to 0.02 % per side for small orders; regulator studies find 1 to 12 bps extra on PFOF venues. On a CZK account FX (0.15 % per side) is 5 to 15 times the spread. **high** (Xetra data), **low** (transfer to Trading 212 fills, unmeasured) [11/1500]
- Fixed yearly costs of a server (about 1 950 CZK) and real-time Xetra data (about 4 770 CZK) exceed a 2 000 CZK account. **high** for the numbers [1800]. The user runs the bot on own infrastructure (server cost 0, DECISIONS.md); data costs still count.

## Strategies (rule-based, statistical, ML, LLM)

- Base rate: most retail short-term traders lose money (71 % to 97 % depending on market and product; 74 % to 89 % of EU CFD accounts); about 1 % are persistently profitable after costs; losers keep trading. **high** (regulators and complete-market studies agree) [0300]
- In India FY24, 96 to 97 % of the F&O profits of proprietary traders and foreign institutions came from algorithmic trading, while individuals lost; "algorithmic" is not an edge for a retail account. **high** for the figures, **low** for the transfer to retail bots [0300]
- Backtest Sharpe ratios barely predict live results (R² < 0.025 across 888 algorithms). **medium** (one industry study) [0300]
- Default for D1: a retail bot should be assumed to underperform the ETF benchmark until a live net-of-cost record shows otherwise. **medium** [0300], [1800]
- Low-turnover timing of one equity index (10-month SMA, 12-month time-series momentum, volatility targeting) does not beat buy and hold in return: about −0.4 to −0.7 points a year over a century of US data and −1.8 to −2.0 points after publication (2007 to 2026); it roughly halves the maximum drawdown. Real-time volatility management does not beat the market (Sharpe 0.42 vs 0.46). A risk choice, not an edge. **medium** (return), **medium** (drawdown) [11/0300] (devil's advocate; the passive lean survived)
- Published stock anomalies lose about 26 % out of sample and 58 % after publication; net of costs the average anomaly earns about −3 to +8 bps a month; smart-beta indexes earn −0.44 % a year alpha after ETF listing. **medium** [11/0600]
- ML return forecasts work on paper but rely on microcaps, shorts and over 100 % monthly turnover; LLM news signals (post-cutoff) are daily long-short and unprofitable at 20 bps per round trip; long-run LLM timing trails buy and hold. ML and LLMs are tools, not edges, for this user. **medium** (ML), **low** to **medium** (LLM, mostly working papers) [11/0600]

## Risk management

- Broker counterparty risk is second-order at 1 000 to 100 000 CZK (see Platforms and fees). Cost-free rules: no share lending (opt-in at Trading 212), little idle cash, whole ETF units once affordable (Trading 212 fractions are liquidated on transfer or closure). **high** for the terms [11/1800]
- A timing overlay's only documented benefit is lower drawdown; whether that is worth about 0.5 to 2 points a year is the user's preference (U-6). **low** [11/0300]

## Backtesting and data

- The Trading 212 API gives no real-time market data (API Terms cl. 7.1(b)); a bot on it needs a separate price source. **high** [1800], [11/1200]
- A micro live test cannot prove an edge: a 2-point yearly edge at 8 % to 12 % tracking error needs about 43 to 97 years for a 50 % chance of significance; a strategy with no edge beats the benchmark after 1 to 10 years about as often as not. Low Sharpe ratios need decades (minimum track record 11 years at Sharpe 0.5), and every extra variant tried raises the bar (deflated Sharpe ratio). **medium** [11/0900]
- What the live test can do: check mechanics, kill rules, tax records and measure cost per fill (about ±4 bps after one year at 12 round trips). Paper stage on the Trading 212 demo API. **low** (own synthesis) [11/0900]

## Regulation and taxes (Czech natural person)

- Trading gains of a non-business natural person are s. 10 "other income", taxed at 15 % (23 % above 36 times the average wage). **high** (ITA version 157, tax year 2026; unchanged for 2027) [0600]
- Securities and crypto: exempt if held more than 3 years, or if that year's **gross sale proceeds** stay at or below 100 000 CZK (a turnover cliff: about 50 round trips at 2 000 CZK, 2 at 50 000 CZK). Derivatives and CFDs get neither exemption. **high** (securities, crypto), **medium** (derivatives) [0600]
- Losses net only against gains of the same kind in the same year; no carry-forward, no offset against salary. **high** [0600]
- Czech tax adds about 1 percentage point a year to the hurdle of a short-term strategy; costs dominate. **low** (model) [0600]
- A timing overlay holds positions a median of about 8 months, so it loses the 3-year exemption and stays tax-free only while yearly gross proceeds are at most 100 000 CZK (at 100 000 CZK any exit after a gain becomes taxable). **high** (law), **low** (holding periods) [11/0300]
- DIP: contributions deductible up to 48 000 CZK a year (with pension products), payout only after 120 months and from age 60, deductions clawed back on early exit. **high** [1500]. Not relevant: the user already has a DIP and project money stays liquid (2026-12-11).

## Infrastructure

_No conclusions yet._

## Benchmark: buy an index ETF

- Benchmark fund: Vanguard FTSE All-World UCITS ETF Acc (IE00BK5BQT80, VWCE on Xetra in EUR), OCF 0.14 %, tracking difference about 0; fallback iShares Core MSCI World (EUNL, TER 0.20 %). **high** [1500]
- Held at Trading 212 from a CZK deposit: about 0.48 % all-in in year 1, about 0.17 % a year over 10 years; tax-free after more than 3 years. **high** for inputs, **low** for the spread at Trading 212 [1500]
- History: MSCI ACWI 11.95 % a year over 10 years and 7.16 % since 2000 in USD; about 10.5 % and 5.0 % in CZK because the koruna appreciated; volatility about 15 %, maximum drawdown 58 %. **high** (USD), **low** (CZK approximation) [1500]
- Break-even with the verified parameters (Trading 212, 7 % scenario, 1 year, 2 000 CZK; spread now verified, run [11/1500]): 6.87 % gross at 1 round trip, 7.31 % at 12 on an EUR account; with per-trade FX (API on the user's CZK account) 10.91 % at 12. At 50 000 CZK and 12 round trips the 100 000 CZK gross-proceeds cliff adds tax. **low** (model), **high** (inputs) [11/1500], review re-run
- Return-over-time rows added for a trend-timing overlay (5.0 / 6.4 / 7.5 % gross, about half the drawdown) and a long-only factor or ML tilt (6.0 / 7.0 / 8.8 %): both trail the benchmark in the pessimistic and base case at every size (BENCHMARK.md). **low** [11/0300], [11/0600]

## Contradictions and stale items

- Run [0900] recommended converting once to EUR and trading in EUR to pay FX only once; run [1800] found that the Trading 212 API trades only in the primary account currency. Resolved by a review note in [0900]: the advice holds only for an account whose primary currency is EUR (Q-038).
- Benchmark spread: resolved; the tool has separate spreads since 2026-12-11 (U-3) and both are verified (strategy 0.02 %, benchmark 0.01 %, run [11/1500]).
- D4 lean "Trading 212 for the test bot" (review 2026-12-10, runs [0900], [1800]) contradicted by [11/1200]: its terms forbid algorithmic trading. Resolved: D4 changed (DECISIONS.md).
- Run [11/0900] plans the live micro stage on the Trading 212 API; per [11/1200] that stage must be human-confirmed there or run at a broker that permits automation. Review note added to [11/0900].
- Break-even figures in [11/0300] and [11/0600] were computed before the benchmark/strategy cost split and the verified spreads; differences are below 0.1 point and change no conclusion (review notes).
- Nothing stale yet (all fee and law evidence checked 2026-12-10 or 2026-12-11).

## Coverage

Research runs per pillar, kept by the review run. The planning run uses it to rotate pillars.

| Pillar | Runs total | Runs in last 3 days | Last covered | Devil's-advocate runs |
|--------|------------|---------------------|--------------|-----------------------|
| Platforms and fees | 3 | 3 | 2026-12-11 | 0 |
| Markets and products | 3 | 3 | 2026-12-11 | 0 |
| Strategies | 3 | 3 | 2026-12-11 | 2 |
| Risk management | 1 | 1 | 2026-12-11 | 0 |
| Backtesting and data | 1 | 1 | 2026-12-11 | 0 |
| CZ regulation and taxes | 1 | 1 | 2026-12-10 | 0 |
| Infrastructure | 0 | 0 | | 0 |

## Runs

Reviewed runs, newest first.

| Run | Pillar | Questions | Key finding | Confidence |
|-----|--------|-----------|-------------|------------|
| [20261211T1800_Broker-Counterparty-Risk](runs/20261211T1800_Broker-Counterparty-Risk/README.md) | Risk management | Q-022 | EU schemes 90 % up to EUR 20 000; sizes far below caps; avoid XTB fractions; D4 survives | high / medium |
| [20261211T1500_Real-Spreads-Small-Orders](runs/20261211T1500_Real-Spreads-Small-Orders/README.md) | Markets and products | Q-015, Q-030 | VWCE spread about 1 to 2 bps per side; FX dominates; spread defaults verified | high / low |
| [20261211T1200_Trading212-API-In-Practice](runs/20261211T1200_Trading212-API-In-Practice/README.md) | Platforms and fees | Q-038, Q-010 | Trading 212 terms forbid algorithmic trading; API fine technically; AutoInvest for passive | high |
| [20261211T0900_Validation-Protocol-Small-Live-Test](runs/20261211T0900_Validation-Protocol-Small-Live-Test/README.md) | Backtesting and data | Q-007, Q-016 | A micro live test cannot prove an edge; test mechanics and costs only | medium / low |
| [20261211T0600_Strategy-Types-OOS-Evidence](runs/20261211T0600_Strategy-Types-OOS-Evidence/README.md) | Strategies | Q-005, Q-026, Q-027 | No strategy type has a reachable net edge; rule-based logic, ML and LLM as tools | medium / low |
| [20261211T0300_Low-Turnover-Rule-vs-BuyHold](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md) | Strategies (devil's advocate) | Q-046, Q-011, Q-014 | Timing rules trail buy and hold in return, halve drawdown; passive lean survives | medium / low |
| [20261210T1800_Horizon-Viability-Small-Account](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) | Markets and products | Q-001 | Intraday not viable at any size; passive or position only; fixed costs exceed a test account | medium / low |
| [20261210T1500_Benchmark-ETF-Definition](runs/20261210T1500_Benchmark-ETF-Definition/README.md) | Platforms and fees | Q-006 | Benchmark = VWCE at Trading 212, OCF 0.14 %, about 0.2 % a year all-in long run | high |
| [20261210T1200_EU-Retail-Products-Min-Size](runs/20261210T1200_EU-Retail-Products-Min-Size/README.md) | Markets and products | Q-008 | Test account universe = fractional UCITS ETFs and shares (+ spot crypto); US ETFs blocked; futures too large | high / medium |
| [20261210T0900_Broker-Costs-API](runs/20261210T0900_Broker-Costs-API/README.md) | Platforms and fees | Q-002, Q-010 | Trading 212 (beta API) for small, IBKR from about 50 000 CZK; XTB, Degiro, Fio not for a bot | high / medium |
| [20261210T0600_CZ-Tax-Trading-Gains](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md) | CZ regulation and taxes | Q-003 | 15 %, 3-year test, 100 000 CZK gross-proceeds cliff, no loss carry-forward | high |
| [20261210T0300_Retail-Trader-Base-Rates](runs/20261210T0300_Retail-Trader-Base-Rates/README.md) | Strategies (devil's advocate) | Q-004 | Most retail short-term traders lose; about 1 % persistently profitable; target assumption fails | high |
