# Knowledge Index

Living summary of the reviewed conclusions of the EvilTrade research. Only the 21:00 review
run edits this file, after verifying the runs it summarises (see [PROTOCOL.md](PROTOCOL.md)).
Each conclusion is one or two lines, links to the runs that support it and states a
confidence level (high / medium / low). Detail stays in the runs.

Related: [DECISIONS.md](DECISIONS.md) (key decisions and their status) ·
[BENCHMARK.md](BENCHMARK.md) (standard benchmark and cost model) ·
[open-questions.md](open-questions.md) (backlog).

_Last updated: 2026-12-10 (review [20261210T2100](runs/20261210T2100_Daily-Review/README.md), first day of research, 6 runs reviewed)._

Run links: [0300] = [20261210T0300_Retail-Trader-Base-Rates](runs/20261210T0300_Retail-Trader-Base-Rates/README.md),
[0600] = [20261210T0600_CZ-Tax-Trading-Gains](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md),
[0900] = [20261210T0900_Broker-Costs-API](runs/20261210T0900_Broker-Costs-API/README.md),
[1200] = [20261210T1200_EU-Retail-Products-Min-Size](runs/20261210T1200_EU-Retail-Products-Min-Size/README.md),
[1500] = [20261210T1500_Benchmark-ETF-Definition](runs/20261210T1500_Benchmark-ETF-Definition/README.md),
[1800] = [20261210T1800_Horizon-Viability-Small-Account](runs/20261210T1800_Horizon-Viability-Small-Account/README.md).

## Platforms and fees

- At 2 000 to 5 000 CZK only brokers without a minimum fee per order work: Trading 212 (no commission, 0.15 % FX) and XTB (no commission, 0.5 % FX). At IBKR, Degiro, Lynx and Fio a 2 000 CZK ETF order costs 1.2 % to 7.8 % one way. **high** (fees checked 2026-12-10) [0900]
- Only Trading 212 combines no minimum fee with an official API, but the API is beta, Invest and ISA accounts only, and trades only in the account's primary currency (a CZK account pays 0.15 % FX on every buy and sell, 0.30 % per round trip). **high** for the facts, **low** for API stability [0900], [1800]
- XTB switched its API off on 14 March 2025; Degiro's client agreement forbids algorithmic trading and automated tools (medium, source not re-accessible at review); Fio adds about 3 % FX per conversion. None of them suits a bot. **high / medium** [0900]
- Interactive Brokers has the most complete API and becomes cost-competitive from about 50 000 CZK (Tiered 0.05 %, min. EUR 1.25); market data is switched off below USD 500 of equity, real-time Xetra L1 costs EUR 16.25 a month. **high** [0900], [1800]
- Crypto venues with an API charge 0.40 % to 0.80 % per side at retail volume, several times a Trading 212 trade. **high** (Kraken), **medium** (Coinmate) [0900]

## Markets and products

- US-domiciled ETFs are blocked for EU retail clients (no PRIIPs KID); UCITS ETFs and listed shares are non-complex and need no appropriateness test. **high** for broker practice, **medium** for the law texts (versions older than 12 months) [1200]
- At 2 000 to 5 000 CZK only fractional UCITS ETFs and shares and spot crypto can be held without leverage; CFDs only with leverage (ČNB/ESMA caps 30:1 to 2:1); one Micro-DAX future is about 636 000 CZK notional; one short-dated Micro-DAX option costs 2 300 to 5 600 CZK. **high** for sizes [1200]
- Since 1 July 2026 only MiCA-authorised providers may serve Czech crypto clients (11 domestic CASPs authorised). **high** [1200]
- Horizon: intraday is not viable at any of the four sizes (round-trip cost 10 to 40 bps at Trading 212 against about 1.7 bps a day gross for the best documented intraday effect); swing (about 50 round trips) needs 12 % to 28 % gross against a 7 % benchmark; position (12 or fewer) is cost-feasible but needs a real 1 to 5 point yearly edge. **medium** for "intraday not viable", **low** for the edge sizes [1800]
- Fixed yearly costs of a server (about 1 950 CZK) and real-time Xetra data (about 4 770 CZK) exceed a 2 000 CZK account. **high** for the numbers [1800]

## Strategies (rule-based, statistical, ML, LLM)

- Base rate: most retail short-term traders lose money (71 % to 97 % depending on market and product; 74 % to 89 % of EU CFD accounts); about 1 % are persistently profitable after costs; losers keep trading. **high** (regulators and complete-market studies agree) [0300]
- In India FY24, 96 to 97 % of the F&O profits of proprietary traders and foreign institutions came from algorithmic trading, while individuals lost; "algorithmic" is not an edge for a retail account. **high** for the figures, **low** for the transfer to retail bots [0300]
- Backtest Sharpe ratios barely predict live results (R² < 0.025 across 888 algorithms). **medium** (one industry study) [0300]
- Default for D1: a retail bot should be assumed to underperform the ETF benchmark until a live net-of-cost record shows otherwise. **medium** [0300], [1800]

## Risk management

_No conclusions yet._

## Backtesting and data

- The Trading 212 API has no market-data endpoints; a bot on it needs a separate price source. **medium** (absence observed) [1800]

## Regulation and taxes (Czech natural person)

- Trading gains of a non-business natural person are s. 10 "other income", taxed at 15 % (23 % above 36 times the average wage). **high** (ITA version 157, tax year 2026; unchanged for 2027) [0600]
- Securities and crypto: exempt if held more than 3 years, or if that year's **gross sale proceeds** stay at or below 100 000 CZK (a turnover cliff: about 50 round trips at 2 000 CZK, 2 at 50 000 CZK). Derivatives and CFDs get neither exemption. **high** (securities, crypto), **medium** (derivatives) [0600]
- Losses net only against gains of the same kind in the same year; no carry-forward, no offset against salary. **high** [0600]
- Czech tax adds about 1 percentage point a year to the hurdle of a short-term strategy; costs dominate. **low** (model) [0600]
- DIP: contributions deductible up to 48 000 CZK a year (with pension products), payout only after 120 months and from age 60, deductions clawed back on early exit. **high** [1500]

## Infrastructure

_No conclusions yet._

## Benchmark: buy an index ETF

- Benchmark fund: Vanguard FTSE All-World UCITS ETF Acc (IE00BK5BQT80, VWCE on Xetra in EUR), OCF 0.14 %, tracking difference about 0; fallback iShares Core MSCI World (EUNL, TER 0.20 %). **high** [1500]
- Held at Trading 212 from a CZK deposit: about 0.48 % all-in in year 1, about 0.17 % a year over 10 years; tax-free after more than 3 years. **high** for inputs, **low** for the spread at Trading 212 [1500]
- History: MSCI ACWI 11.95 % a year over 10 years and 7.16 % since 2000 in USD; about 10.5 % and 5.0 % in CZK because the koruna appreciated; volatility about 15 %, maximum drawdown 58 %. **high** (USD), **low** (CZK approximation) [1500]
- Break-even with the verified parameters (Trading 212, 7 % scenario, 1 year): 7.9 % to 9.1 % gross at 12 round trips, 11.7 % to 12.9 % at 50, 33 % at 250, if trades need no FX; with per-trade FX (API on a CZK account) 11.2 %, about 27 % and about 108 %. **low** (spread is a placeholder, Q-015) [1800], [0900]

## Contradictions and stale items

- Run [0900] recommended converting once to EUR and trading in EUR to pay FX only once; run [1800] found that the Trading 212 API trades only in the primary account currency. Resolved by a review note in [0900]: the advice holds only for an account whose primary currency is EUR (Q-038).
- Benchmark spread: [1500] verified about 0.02 % per side for liquid Xetra ETFs, but the tool has one spread for both sides, so the 0.05 % placeholder stays (question U-3).
- Nothing stale yet (all evidence checked 2026-12-10).

## Coverage

Research runs per pillar, kept by the review run. The planning run uses it to rotate pillars.

| Pillar | Runs total | Runs in last 3 days | Last covered | Devil's-advocate runs |
|--------|------------|---------------------|--------------|-----------------------|
| Platforms and fees | 2 | 2 | 2026-12-10 | 0 |
| Markets and products | 2 | 2 | 2026-12-10 | 0 |
| Strategies | 1 | 1 | 2026-12-10 | 1 |
| Risk management | 0 | 0 | | 0 |
| Backtesting and data | 0 | 0 | | 0 |
| CZ regulation and taxes | 1 | 1 | 2026-12-10 | 0 |
| Infrastructure | 0 | 0 | | 0 |

## Runs

Reviewed runs, newest first.

| Run | Pillar | Questions | Key finding | Confidence |
|-----|--------|-----------|-------------|------------|
| [20261210T1800_Horizon-Viability-Small-Account](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) | Markets and products | Q-001 | Intraday not viable at any size; passive or position only; fixed costs exceed a test account | medium / low |
| [20261210T1500_Benchmark-ETF-Definition](runs/20261210T1500_Benchmark-ETF-Definition/README.md) | Platforms and fees | Q-006 | Benchmark = VWCE at Trading 212, OCF 0.14 %, about 0.2 % a year all-in long run | high |
| [20261210T1200_EU-Retail-Products-Min-Size](runs/20261210T1200_EU-Retail-Products-Min-Size/README.md) | Markets and products | Q-008 | Test account universe = fractional UCITS ETFs and shares (+ spot crypto); US ETFs blocked; futures too large | high / medium |
| [20261210T0900_Broker-Costs-API](runs/20261210T0900_Broker-Costs-API/README.md) | Platforms and fees | Q-002, Q-010 | Trading 212 (beta API) for small, IBKR from about 50 000 CZK; XTB, Degiro, Fio not for a bot | high / medium |
| [20261210T0600_CZ-Tax-Trading-Gains](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md) | CZ regulation and taxes | Q-003 | 15 %, 3-year test, 100 000 CZK gross-proceeds cliff, no loss carry-forward | high |
| [20261210T0300_Retail-Trader-Base-Rates](runs/20261210T0300_Retail-Trader-Base-Rates/README.md) | Strategies (devil's advocate) | Q-004 | Most retail short-term traders lose; about 1 % persistently profitable; target assumption fails | high |
