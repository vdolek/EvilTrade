# Knowledge Index

Living summary of the reviewed conclusions of the EvilTrade research. Only the 21:00 review
run edits this file, after verifying the runs it summarises (see [PROTOCOL.md](PROTOCOL.md)).
Each conclusion is one or two lines, links to the runs that support it and states a
confidence level (high / medium / low). Detail stays in the runs.

Related: [DECISIONS.md](DECISIONS.md) (key decisions and their status) ·
[BENCHMARK.md](BENCHMARK.md) (standard benchmark and cost model) ·
[open-questions.md](open-questions.md) (backlog).

_Last updated: 2026-12-13 (review [20261213T2100](runs/20261213T2100_Daily-Review/README.md), day 4, 6 runs reviewed; total 24)._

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
[11/1800] = [20261211T1800_Broker-Counterparty-Risk](runs/20261211T1800_Broker-Counterparty-Risk/README.md);
day 3: [12/0300] = [20261212T0300_Human-Confirmed-Orders-Algo-Definition](runs/20261212T0300_Human-Confirmed-Orders-Algo-Definition/README.md),
[12/0600] = [20261212T0600_Brokers-Permitting-Automated-Retail](runs/20261212T0600_Brokers-Permitting-Automated-Retail/README.md),
[12/0900] = [20261212T0900_DA-Trading212-As-Passive-Home](runs/20261212T0900_DA-Trading212-As-Passive-Home/README.md),
[12/1200] = [20261212T1200_Minimal-Safe-Bot-Architecture](runs/20261212T1200_Minimal-Safe-Bot-Architecture/README.md),
[12/1500] = [20261212T1500_Trend-Overlay-Global-Index-EUR-CZK](runs/20261212T1500_Trend-Overlay-Global-Index-EUR-CZK/README.md),
[12/1800] = [20261212T1800_Free-EOD-Data-For-Monthly-Rule](runs/20261212T1800_Free-EOD-Data-For-Monthly-Rule/README.md);
day 4: [13/0300] = [20261213T0300_Partial-Overlay-vs-Static-Mix](runs/20261213T0300_Partial-Overlay-vs-Static-Mix/README.md),
[13/0600] = [20261213T0600_DA-Long-Only-ETF-Rotation-Edge](runs/20261213T0600_DA-Long-Only-ETF-Rotation-Edge/README.md),
[13/0900] = [20261213T0900_Fractional-ETF-Holdings-CZ-Tax](runs/20261213T0900_Fractional-ETF-Holdings-CZ-Tax/README.md),
[13/1200] = [20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking](runs/20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking/README.md),
[13/1500] = [20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX](runs/20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX/README.md),
[13/1800] = [20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards](runs/20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards/README.md).

## Platforms and fees

- At 2 000 to 5 000 CZK only brokers without a minimum fee per order work: Trading 212 (no commission, 0.15 % FX) and XTB (no commission, 0.5 % FX). At IBKR, Degiro, Lynx and Fio a 2 000 CZK ETF order costs 1.2 % to 7.8 % one way. **high** (fees checked 2026-12-10) [0900]
- Only Trading 212 combines no minimum fee with an official API, but the API is beta, Invest and ISA accounts only, and trades only in the account's primary currency (a CZK account pays 0.15 % FX on every buy and sell, 0.30 % per round trip). **high** for the facts, **low** for API stability [0900], [1800]
- **Trading 212 forbids a fully automated bot.** Its API Terms (12.11.2026) and Invest Terms (re-checked in the 11.12.2026 version) prohibit "Algorithmic Trading" (an algorithm decides orders "with limited to no human intervention") and allow closing the account; the API licence is revocable and "only for testing purposes". Fine for passive investing (built-in AutoInvest, execution-only). **high** [11/1200]
- **A one-click "approve" does not escape the ban.** MiFID II Art. 4(1)(39), Reg. 2017/565 Art. 18 and ESMA's supervisory briefing of 26 Feb 2026 (para. 13: a human authorising orders "does not negate" that an algorithm set their parameters) put a program-built order that the user only approves inside algorithmic trading; outside are only signals that "only serve to inform" while the user sets all parameters, plus read-only use. Trading 212 reads its ban "as required by MiFID II" and has given no interpretation; a written question is proposed (U-8). The MiFID duties bind investment firms, not the user; the constraint is contractual. **high** (law, ESMA), **low** (how Trading 212 applies it) [12/0300]
- The CZK Invest account at Trading 212 is multi-currency: orders entered in the app can be paid from an EUR balance with no per-trade FX; only the API, Pies and AutoInvest use the primary currency (0.15 % per conversion). An EUR primary account is not needed. **high** [12/0900]
- Brokers that permit fully automated retail API trading for a Czech resident: IBKR Ireland (and Lynx, an IBKR introducer), Saxo, Freedom24, eToro. All but eToro charge a minimum per order, so a 2 000 to 5 000 CZK order costs 0.6 % to 3.7 % one way; IBKR Tiered (about EUR 1.78 to 2.18 all-in on Xetra) beats 0.15 % FX per side from about 29 000 to 36 000 CZK per order. An unattended IBKR API session needs a manual login once a week. eToro (no commission, 1 % CZK deposit fee, some ETF buys executed as CFDs) unchecked for UCITS ETFs (Q-064). **high** (fees, terms), **medium** (Freedom24 permission, IBKR fee row) [12/0600]
- Passive alternatives: Revolut ETF plans (no commission on recurring buys) are cheaper than Trading 212 from about 7 600 CZK and IBKR's free iShares plan from about 44 000 CZK, but by only 0.03 to 0.05 points a year over 10 years; Portu 1 % a year, XTB 0.5 % FX on a CZK account. Trading 212 can terminate with 30 days' notice without reason; fractions are not transferable. The passive-home lean survived a devil's-advocate run. **high** (fees), **low** (cost model) [12/0900]
- Trading 212 API in practice: market, limit, stop and stop-limit orders, fractions by quantity only, market-order endpoint not idempotent, rate limits far above 12 trades a year, demo environment for paper trading; primary currency fixed at opening, one account per client. **high** [11/1200], [11/0900]
- Execution: Trading 212's internaliser fills "no worse than" the reference best bid/ask, adds no spread and takes no payment for order flow (banned EU-wide since 1 July 2026); execution quality does not separate Trading 212 from IBKR for a liquid ETF; FX and minimum fees do. **high** for the policy, **medium** for comparisons [11/1500]
- XTB switched its API off on 14 March 2025; Degiro's client agreement forbids algorithmic trading and automated tools (medium, source not re-accessible at review); Fio adds about 3 % FX per conversion. None of them suits a bot. **high / medium** [0900]
- Trading 212 custody has moved from Trading 212 Markets Ltd to Trading 212 EU GmbH, now "the sole provider of the custody services" (German EdW, 90 % up to EUR 20 000); Czech clients still contract with Markets Ltd (Cyprus ICF, same cover). Uninvested cash earns interest (bank deposits, money-market funds only with consent), paid gross to non-Cypriot residents; the CZK rate was not readable from a primary page (Q-082). IBKR offers fractions on all platforms except its API. **high** [13/1500], [13/0900]
- Client-asset protection is similar: Trading 212 Markets Ltd (Cyprus ICF), IBKR Ireland (Irish ICS) 90 % up to EUR 20 000, XTB (Polish KDPW) 100 % to EUR 3 000 and 90 % above, at most EUR 20 100; all user sizes are far below the caps; payouts take months to over a year. XTB's own risk declaration says fractional rights are not protected in its bankruptcy: avoid XTB fractions. **high** for scheme terms, **medium** for XTB fractions (2023 document) [11/1800]
- Interactive Brokers has the most complete API and becomes cost-competitive from about 50 000 CZK (Tiered 0.05 %, min. EUR 1.25); market data is switched off below USD 500 of equity, real-time Xetra L1 costs EUR 16.25 a month (re-checked 2026-12-12). **high** [0900], [1800], [12/0600]
- Crypto venues with an API charge 0.40 % to 0.80 % per side at retail volume, several times a Trading 212 trade. **high** (Kraken), **medium** (Coinmate) [0900]

## Markets and products

- US-domiciled ETFs are blocked for EU retail clients (no PRIIPs KID); UCITS ETFs and listed shares are non-complex and need no appropriateness test. **high** for broker practice, **medium** for the law texts (versions older than 12 months) [1200]
- At 2 000 to 5 000 CZK only fractional UCITS ETFs and shares and spot crypto can be held without leverage; CFDs only with leverage (ČNB/ESMA caps 30:1 to 2:1); one Micro-DAX future is about 636 000 CZK notional; one short-dated Micro-DAX option costs 2 300 to 5 600 CZK. **high** for sizes [1200]
- Since 1 July 2026 only MiCA-authorised providers may serve Czech crypto clients (11 domestic CASPs authorised). **high** [1200]
- Horizon: intraday is not viable at any of the four sizes (round-trip cost 10 to 40 bps at Trading 212 against about 1.7 bps a day gross for the best documented intraday effect); swing (about 50 round trips) needs 12 % to 28 % gross against a 7 % benchmark; position (12 or fewer) is cost-feasible but needs a real 1 to 5 point yearly edge. **medium** for "intraday not viable", **low** for the edge sizes [1800]
- Spread is no longer a material cost for VWCE: Xetra liquidity measure 2.14 to 3.58 bps per round trip (EUR 100 000) in 2026, about 0.01 % to 0.02 % per side for small orders; regulator studies find 1 to 12 bps extra on PFOF venues. On a CZK account FX (0.15 % per side) is 5 to 15 times the spread. **high** (Xetra data), **low** (transfer to Trading 212 fills, unmeasured) [11/1500]
- For a CZK investor, currency hedging does not lower risk: the koruna weakens when world equities fall (correlation −0.36, −0.49 after 2009); an approximate CZK-hedged world index had the same volatility over 2001 to 2026 and deeper drawdowns in 2011, 2020 and 2022; its higher past return was koruna appreciation. Keep VWCE unhedged (peer-reviewed support: currencies that fall with equities make hedging riskier). The low-risk part of a mix belongs in CZK: an EUR money-market fund returned about 0 % a year in CZK with an 18.6 % drawdown; no CZK money-market or bond UCITS ETF was found (CZK fund outside Trading 212: 0.72 % a year). Cheapest all-world UCITS ETF: Amundi Prime All Country World, 0.07 % plus 0.05 % transaction costs. **low** (own backtest), **medium** (literature), **high** (fund facts) [13/1500]
- Fixed yearly costs of a server (about 1 950 CZK) and real-time Xetra data (about 4 770 CZK) exceed a 2 000 CZK account. **high** for the numbers [1800]. The user runs the bot on own infrastructure (server cost 0, DECISIONS.md); real-time data is needed only for intraday designs, end-of-day data is free ([12/1800]).

## Strategies (rule-based, statistical, ML, LLM)

- Base rate: most retail short-term traders lose money (71 % to 97 % depending on market and product; 74 % to 89 % of EU CFD accounts); about 1 % are persistently profitable after costs; losers keep trading. **high** (regulators and complete-market studies agree) [0300]
- In India FY24, 96 to 97 % of the F&O profits of proprietary traders and foreign institutions came from algorithmic trading, while individuals lost; "algorithmic" is not an edge for a retail account. **high** for the figures, **low** for the transfer to retail bots [0300]
- Backtest Sharpe ratios barely predict live results (R² < 0.025 across 888 algorithms). **medium** (one industry study) [0300]
- Default for D1: a retail bot should be assumed to underperform the ETF benchmark until a live net-of-cost record shows otherwise. **medium** [0300], [1800]
- Low-turnover timing of one equity index (10-month SMA, 12-month time-series momentum, volatility targeting) has no reliable return edge over buy and hold: about −0.4 to −0.7 points a year over a century of US data and −1.8 to −2.0 points after publication (2007 to 2026); it roughly halves the maximum drawdown. Real-time volatility management does not beat the market (Sharpe 0.42 vs 0.46). A risk choice, not an edge. **medium** (return), **medium** (drawdown) [11/0300] (devil's advocate; the passive lean survived)
- On the benchmark's own index (MSCI ACWI net, month-end, in EUR and CZK, 2000 to 2026) the same rules beat buy and hold over the whole sample (+1.4 to +2.6 points a year, t below 1) only because of the 2000 to 2009 bear markets; after mid-2009 they trailed by 3 to 4 points a year (CZK); after costs and Czech tax they ended ahead in about 30 % of 3-year, 37 % of 5-year and half of 10-year windows. Maximum drawdown 16 % to 20 % against 54 % to 64 %, but no smaller after 2009. International studies agree that single-index timing lost its edge after costs and in recent years. Realistic cost about 1 to 3 points a year. **low** (own backtest, re-run by the review), **medium** (literature) [12/1500]
- Long-only rotation across regional ETFs (devil's advocate against "no type has a reachable edge"; the lean survived): country and asset-class momentum is well documented but long-short, in-sample (to 2007 to 2011) and across 18 to 42 markets; long-only monthly country-ETF momentum lost money after real spreads, annual rebalancing helped mainly in small and emerging markets. On five MSCI regions in CZK, 0 of 16 variants beat MSCI ACWI after 2009 (median −3.9 points a year); the cash filter, not the rotation, gave the drawdown benefit. **medium** (literature), **low** (own backtest) [13/0600]
- Ways to cut the drawdown, global index in CZK 2000 to 2026: a **static mix** (80/20 or 70/30 with CZK cash, yearly rebalancing) cuts every decline by a fixed share at a cost known in advance (about 0.15 to 0.5 points a year over the full sample, 2 to 4 after 2009; forward about 0.7 to 1.3 points for 80/20 at CZK rates of 4 % to 0.3 %) and is almost tax-free; a **50/50 partial overlay** reaches the same worst drawdown as 60/40 (about 35 % vs 64 %) at a median rolling after-tax cost of 0 to 0.8 points against 2.2 to 2.5, but only in slow deep bears (deeper than the index in 2015-16 and 2018); the full overlay is dominated by the partial one. **low** (own backtest, reproduced by the review) [13/0300]
- A daily-checked 200-day rule does not beat the month-end 10-month rule: 1.7 to 6.6 switches a year, 1 to 2 points a year less, no smaller drawdown; peer-reviewed S&P 500 evidence also favours month-end decisions. **low** (own), **medium** (direction) [13/1800]
- Published stock anomalies lose about 26 % out of sample and 58 % after publication; net of costs the average anomaly earns about −3 to +8 bps a month; smart-beta indexes earn −0.44 % a year alpha after ETF listing. **medium** [11/0600]
- ML return forecasts work on paper but rely on microcaps, shorts and over 100 % monthly turnover; LLM news signals (post-cutoff) are daily long-short and unprofitable at 20 bps per round trip; long-run LLM timing trails buy and hold. ML and LLMs are tools, not edges, for this user. **medium** (ML), **low** to **medium** (LLM, mostly working papers) [11/0600]

## Risk management

- Broker counterparty risk is second-order at 1 000 to 100 000 CZK (see Platforms and fees). Cost-free rules: no share lending (opt-in at Trading 212), little idle cash, whole ETF units once affordable (Trading 212 fractions are liquidated on transfer or closure). **high** for the terms [11/1800]
- A timing overlay's only documented benefit is lower drawdown; the user said "probably yes" to 0.5 to 2 points a year (U-6). On the global index in CZK the full overlay costs about 1 to 3 points; a 50/50 partial overlay or a static 80/20 mix give a smaller drawdown more cheaply (see Strategies). The choice is put to the user as U-10 (replaces U-9). **low** [11/0300], [12/1500], [13/0300]
- Behaviour gap: the dollar-weighted gap of fund investors is about 1.2 points a year (index mutual funds 0.2, index ETFs 1.1; industry data), but two peer-reviewed studies put the part caused by bad timing at only 0.1 to 0.2 points. In the 2020 crash 67 % to 73 % of Vanguard clients did nothing and 2.1 % of target-date investors changed anything; panic selling hit 9 % of households over 13 years, and the cost comes from not re-entering (31 % never returned). Trend-fund investors lost about 2.6 points a year to their own timing: rules that de-risk do not close the gap, automation and defaults do. A behaviour case for an overlay needs a personal panic-and-stay-out probability of about one in three per decade (U-11). **medium** (timing part), **low** (rest) [13/1200]
- Safety of a low-frequency bot: the realistic loss path is the account login (2FA mandatory at Trading 212 and IBKR), not the API; Trading 212 keys can be read-only and IP-restricted and the API has no deposit, withdrawal or transfer operation; a one-click confirmation is a weak control (automation bias); hard limits and reconciliation of intended against actual positions matter more (Knight Capital 2012). **high** (key facts), **medium** (lessons), **low** (architecture) [12/1200]

## Backtesting and data

- The Trading 212 API gives no real-time market data (API Terms cl. 7.1(b)); a bot on it needs a separate price source. **high** [1800], [11/1200]
- A micro live test cannot prove an edge: a 2-point yearly edge at 8 % to 12 % tracking error needs about 43 to 97 years for a 50 % chance of significance; a strategy with no edge beats the benchmark after 1 to 10 years about as often as not. Low Sharpe ratios need decades (minimum track record 11 years at Sharpe 0.5), and every extra variant tried raises the bar (deflated Sharpe ratio). **medium** [11/0900]
- What the live test can do: check mechanics, kill rules, tax records and measure cost per fill (about ±4 bps after one year at 12 round trips). Paper stage on the Trading 212 demo API. **low** (own synthesis) [11/0900]. The user agreed that the test validates function and costs only (U-7, 2026-12-12).
- Free end-of-day data is enough for a monthly rule: since 23 Aug 2026 MiFIR Art. 13(2) and Reg. 2025/1156 oblige Xetra to publish delayed post-trade data free, without registration, in daily machine-readable files; Deutsche Börse charges "No Data Fees ... for Delayed Data" if it is not commercialised, and its non-display fee covers real-time data only. Fixed data cost of an end-of-day design = 0 CZK. **high** [12/1800]
- Data quality is the remaining risk: on one day VWCE's last Xetra trade was 0.57 % below the closing-auction price and the file has no auction flag; the bot must pick the official close deliberately and cross-check it (Q-072). Index providers' and Vanguard's website terms allow only personal, largely manual use; raw index data stays out of the public repository. **low** (one day), **high** (terms) [12/1800]

## Regulation and taxes (Czech natural person)

- Trading gains of a non-business natural person are s. 10 "other income", taxed at 15 % (23 % above 36 times the average wage). **high** (ITA version 157, tax year 2026; unchanged for 2027) [0600]
- Securities and crypto: exempt if held more than 3 years, or if that year's **gross sale proceeds** stay at or below 100 000 CZK (a turnover cliff: about 50 round trips at 2 000 CZK, 2 at 50 000 CZK). Derivatives and CFDs get neither exemption. **high** (securities, crypto), **medium** (derivatives) [0600]
- Losses net only against gains of the same kind in the same year; no carry-forward, no offset against salary. **high** [0600]
- Czech tax adds about 1 percentage point a year to the hurdle of a short-term strategy; costs dominate. **low** (model) [0600]
- A timing overlay holds positions a median of about 8 months, so it loses the 3-year exemption and stays tax-free only while yearly gross proceeds are at most 100 000 CZK (at 100 000 CZK any exit after a gain becomes taxable). **high** (law), **low** (holding periods) [11/0300]
- Fractional holdings: the ITA does not define "cenný papír", and no guidance, KV KDP minute (2021 to 2026) or court decision addresses fractions. Trading 212 and IBKR state beneficial ownership of fractions as of whole units (Trading 212 holds whole units on trust in an omnibus account too); Revolut says fractions have "no commercial value outside of the investment platform". Best reading: fractions count as securities; risk case: a claim against the broker ("jiná věc", § 10(1)(b)(3)), fully taxable with no 3-year, 100 000 CZK or 50 000 CZK exemption, worth at most about 0.8 points a year off the benchmark over 10 years. Mitigation: whole units once a contribution reaches one unit (about 4 000 CZK). A forced sale of fractions is an ordinary sale. **high** (law and terms wording), **low** (application) [13/0900]
- DIP: contributions deductible up to 48 000 CZK a year (with pension products), payout only after 120 months and from age 60, deductions clawed back on early exit. **high** [1500]. Not relevant: the user already has a DIP and project money stays liquid (2026-12-11).

## Infrastructure

- Minimal safe architecture for the "bot informs, user enters" design, on the user's own server: end-of-day data job, deterministic monthly signal, notification, read-only reconciler that writes per-lot tax records, external heartbeat alert; no order-capable key at all. Secrets in a private file outside the repository (OWASP advises against environment variables where feasible); GitHub's free secret scanning has no Trading 212 or IBKR pattern, so the public repository needs its own pre-commit check and a "revoke first" rule (leaked keys are found within a median of 20 seconds). A fully automated design at IBKR adds order limits, a kill switch and the weekly re-login. **high** (broker and GitHub facts), **medium** (OWASP, NDSS 2019), **low** (the design) [12/1200]
- The manual step of "bot informs, user enters" costs little for a monthly rule: 1 trading day late is noise (−0.2 to +0.2 points a year), 2 to 3 days leave the 10-month SMA unchanged (12-month momentum −0.4 to −0.9), 5 to 10 days cost 0.3 to 1.5 points with single years off by up to 10 to 15 points. The real risk is not acting (investors log in 9.5 % less after market falls). Safeguards: pre-announcement before month end, one action message per switch, a written missed-signal rule, a Trading 212 price alert as backup, a delay log and a kill rule after two misses. Full automation at IBKR is not justified by delay cost. **low** (own backtest, reproduced), **medium** (attention and reminder studies), **high** (Trading 212 alert limits) [13/1800]

## Benchmark: buy an index ETF

- Benchmark fund: Vanguard FTSE All-World UCITS ETF Acc (IE00BK5BQT80, VWCE on Xetra in EUR), OCF 0.14 %, tracking difference about 0; fallback iShares Core MSCI World (EUNL, TER 0.20 %). **high** [1500]
- Held at Trading 212 from a CZK deposit: about 0.48 % all-in in year 1, about 0.17 % a year over 10 years; tax-free after more than 3 years. **high** for inputs, **low** for the spread at Trading 212 [1500]
- History: MSCI ACWI 11.95 % a year over 10 years and 7.16 % since 2000 in USD; about 10.5 % and 5.0 % in CZK because the koruna appreciated; volatility about 15 %, maximum drawdown 58 %. **high** (USD), **low** (CZK approximation) [1500]
- Break-even with the verified parameters (Trading 212, 7 % scenario, 1 year, 2 000 CZK; spread now verified, run [11/1500]): 6.87 % gross at 1 round trip, 7.31 % at 12 on an EUR account; with per-trade FX (API on the user's CZK account) 10.91 % at 12. At 50 000 CZK and 12 round trips the 100 000 CZK gross-proceeds cliff adds tax. **low** (model), **high** (inputs) [11/1500], review re-run
- Return over time, global-index overlay in CZK (2026-12-12): 4.2 / 6.2 / 7.7 % gross against the 7 % scenario; after 10 years 2 000 CZK becomes 2 912 / 3 524 / 4 056 CZK against 3 867 CZK (BENCHMARK.md). With free end-of-day data and app orders from an EUR balance, the overlay's break-even is about 6.9 to 7.2 % gross at 1 to 2 round trips: its cost is timing and tax, not fees. **low** [12/1500], [12/0900], [12/1800]
- Fully automated at IBKR, 12 round trips, 1 year: break-even 59.7 % (2 000 CZK), 28.3 % (5 000), 10.6 % (50 000), 8.4 % (100 000) against 7 %. **low** (model), **high** (inputs) [12/0600]
- Return-over-time rows added for a trend-timing overlay (5.0 / 6.4 / 7.5 % gross, about half the drawdown) and a long-only factor or ML tilt (6.0 / 7.0 / 8.8 %): both trail the benchmark in the pessimistic and base case at every size (BENCHMARK.md). **low** [11/0300], [11/0600]

- Return-over-time rows added 2026-12-13 (gross pessimistic / base / optimistic against the 7 % scenario): static 80/20 mix 5.5 / 5.9 / 6.2 %, 50/50 partial overlay 5.5 / 6.5 / 7.3 %, full overlay entered by hand 3.4 / 6.0 / 7.7 %, regional rotation 3.5 / 6.0 / 8.5 %. After 10 years 2 000 CZK becomes 3 405 / 3 537 / 3 638 (static), 3 368 / 3 701 / 3 989 (partial), 2 775 / 3 558 / 4 171 (overlay by hand), 2 732 / 3 471 / 4 385 CZK (rotation) against 3 867 CZK. Every variant trails the benchmark in the base case; the static mix and the partial overlay trail least and buy a smaller drawdown. **low** [13/0300], [13/0600], [13/1800]

## Contradictions and stale items

- Run [0900] recommended converting once to EUR and trading in EUR to pay FX only once; run [1800] found that the Trading 212 API trades only in the primary account currency. Resolved by a review note in [0900]: the advice holds only for an account whose primary currency is EUR (Q-038).
- Benchmark spread: resolved; the tool has separate spreads since 2026-12-11 (U-3) and both are verified (strategy 0.02 %, benchmark 0.01 %, run [11/1500]).
- D4 lean "Trading 212 for the test bot" (review 2026-12-10, runs [0900], [1800]) contradicted by [11/1200]: its terms forbid algorithmic trading. Resolved: D4 changed (DECISIONS.md).
- Run [11/0900] plans the live micro stage on the Trading 212 API; per [11/1200] that stage must be human-confirmed there or run at a broker that permits automation. Review note added to [11/0900].
- Break-even figures in [11/0300] and [11/0600] were computed before the benchmark/strategy cost split and the verified spreads; differences are below 0.1 point and change no conclusion (review notes).
- Run [11/1200] called human-confirmed orders "arguably outside" the ban; [12/0300] (ESMA briefing, para. 13) shows a one-click approval is inside. Resolved: review note in [11/1200], D4 changed to "human-entered orders".
- Trend overlay: US century data ([11/0300]) shows a small return shortfall; the global index 2000 to 2026 ([12/1500]) shows a full-sample gain but a 3 to 4 point shortfall after 2009. Not a contradiction of the conclusion (no reliable edge, drawdown benefit only in deep bear markets), but U-6 was answered on the US cost range; re-asked as U-9.
- Run [10/1800] and the D4 lean assumed per-trade FX for every Trading 212 order on a CZK account; [12/0900] shows app orders can be paid from an EUR balance. Applies only to human-entered orders; the API, Pies and AutoInvest still convert at 0.15 %.
- Run [13/0300] modelled the safe part as a CZK money-market fund (a security); run [13/1500] found no such UCITS ETF and could not read Trading 212's CZK cash rate. Resolved by a review note in [13/0300]: at Trading 212 the static mix uses broker cash (its cash variant, 0.05 to 0.15 points a year lower); conclusions unchanged.
- Run [11/1800] and INDEX named Trading 212 Markets Ltd (Cyprus ICF) as the protection; run [13/1500] shows custody moved to Trading 212 EU GmbH (German EdW). Same cover (90 % up to EUR 20 000); the scheme that applies is open (Q-083), the conclusion (counterparty risk second-order) is unchanged.
- Behaviour gap 1.1 points for index ETFs (Morningstar) versus 0.1 to 0.2 points of timing cost (peer-reviewed): not a contradiction; the dollar-weighted gap includes hindsight and measurement effects ([13/1200]).
- Nothing stale yet (all fee and law evidence checked 2026-12-10 to 2026-12-13).

## Coverage

Research runs per pillar, kept by the review run. The planning run uses it to rotate pillars.

| Pillar | Runs total | Runs in last 3 days | Last covered | Devil's-advocate runs |
|--------|------------|---------------------|--------------|-----------------------|
| Platforms and fees | 5 | 3 | 2026-12-12 | 1 |
| Markets and products | 4 | 2 | 2026-12-13 | 0 |
| Strategies | 6 | 5 | 2026-12-13 | 3 |
| Risk management | 2 | 2 | 2026-12-13 | 0 |
| Backtesting and data | 2 | 2 | 2026-12-12 | 0 |
| CZ regulation and taxes | 3 | 2 | 2026-12-13 | 0 |
| Infrastructure | 2 | 2 | 2026-12-13 | 0 |

## Runs

Reviewed runs, newest first.

| Run | Pillar | Questions | Key finding | Confidence |
|-----|--------|-----------|-------------|------------|
| [20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards](runs/20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards/README.md) | Infrastructure | Q-062, Q-071 | Manual entry within 1 to 3 trading days costs about 0 to 1 point; risk is not acting; safeguards; no daily-checked rule | low / medium |
| [20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX](runs/20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX/README.md) | Markets and products | Q-030, Q-045 | Keep VWCE unhedged; low-risk part in CZK cash, not EUR; custody moved to Trading 212 EU GmbH | high / low |
| [20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking](runs/20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking/README.md) | Risk management | Q-052, Q-034 | Timing gap only 0.1 to 0.2 points; rules that de-risk do not close it; automation and defaults do | medium / low |
| [20261213T0900_Fractional-ETF-Holdings-CZ-Tax](runs/20261213T0900_Fractional-ETF-Holdings-CZ-Tax/README.md) | CZ regulation and taxes | Q-066, Q-060 | No guidance on fractions; best reading "security", risk case fully taxable; buy whole units | high / low |
| [20261213T0600_DA-Long-Only-ETF-Rotation-Edge](runs/20261213T0600_DA-Long-Only-ETF-Rotation-Edge/README.md) | Strategies (devil's advocate) | Q-012, Q-053, Q-031 | Regional rotation has no reachable net edge (0 of 16 after 2009); D5 lean survives | medium / low |
| [20261213T0300_Partial-Overlay-vs-Static-Mix](runs/20261213T0300_Partial-Overlay-vs-Static-Mix/README.md) | Strategies | Q-070, Q-031 | Partial overlay cheapest at matched worst drawdown; static mix cuts every decline, near tax-free; full overlay dominated | low |
| [20261212T1800_Free-EOD-Data-For-Monthly-Rule](runs/20261212T1800_Free-EOD-Data-For-Monthly-Rule/README.md) | Backtesting and data | Q-017 | Free delayed Xetra data is legal for a monthly rule; data cost 0; closing price must be identified carefully | high / low |
| [20261212T1500_Trend-Overlay-Global-Index-EUR-CZK](runs/20261212T1500_Trend-Overlay-Global-Index-EUR-CZK/README.md) | Strategies | Q-050, Q-031 | Global index in CZK: overlay gain only from 2000 to 2009, 3 to 4 points shortfall after 2009; cost about 1 to 3 points a year | low / medium |
| [20261212T1200_Minimal-Safe-Bot-Architecture](runs/20261212T1200_Minimal-Safe-Bot-Architecture/README.md) | Infrastructure | Q-024, Q-023 | Read-only keys, home server, own secret scanning, reconciliation; security is no blocker | high / low |
| [20261212T0900_DA-Trading212-As-Passive-Home](runs/20261212T0900_DA-Trading212-As-Passive-Home/README.md) | Platforms and fees (devil's advocate) | Q-047, Q-059, Q-060, Q-030 | Trading 212 survives as passive home; multi-currency account avoids per-trade FX for app orders | high / low |
| [20261212T0600_Brokers-Permitting-Automated-Retail](runs/20261212T0600_Brokers-Permitting-Automated-Retail/README.md) | Platforms and fees | Q-049, Q-039 | IBKR, Saxo, Freedom24, eToro permit automation; minimum fees make it a 50 000 CZK option | high / medium |
| [20261212T0300_Human-Confirmed-Orders-Algo-Definition](runs/20261212T0300_Human-Confirmed-Orders-Algo-Definition/README.md) | CZ regulation and taxes | Q-048, Q-028 | One-click approval is still algorithmic trading (ESMA 2026); only "inform, user enters" is outside | high / low |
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
