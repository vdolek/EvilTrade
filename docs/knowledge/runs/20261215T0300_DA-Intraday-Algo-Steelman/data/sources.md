# Quote archive, run 20261215T0300_DA-Intraday-Algo-Steelman

Accessed 2026-12-15. Short excerpts for fair quotation; numbers exactly as printed.

**[1] Barber, Lee, Liu, Odean, "The Cross-Section of Speculator Skill: Evidence from Day Trading", working paper May 2011** (published JFM 18, 2014, 1-24), https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf
- Abstract: "the 500 top-ranked day traders go on to earn daily before-fee (after-fee) returns of 49.5 (28.1) bps per day; bottom-ranked day traders go on to earn daily before-fee (after-fee) returns of -17.5 (-34.2) bps per day."
- Section III.B, p. 13: "While about 13% earn profits net of fees in the typical year, the results of our analysis suggest that less than 1% of day traders (1,000 out of 360,000) are able to outperform consistently." ... "Their total portfolio earns a daily alpha of 2.0 basis points per day."
- Conclusion: "the most profitable day traders are not liquidity providers, as they tend to place aggressive orders in anticipation of price moves. The most successful are heavy day traders with a history of profits who are willing to short and who concentrate in a few stocks."
- Introduction p. 3: "(on top of commissions and spreads, Taiwan charges a 30 bps tax on sales)".

**[2] Zarattini, Aziz, Barbon, "Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY)", SFI RP 24-97, version 3 Feb 2025**, https://alexandria.unisg.ch/server/api/core/bitstreams/a99aba00-f967-49b3-aceb-f544dc386e0b/content
- p. 10: "a commission fee of $0.0035 per share ... Additionally, we account for a slippage of $0.001 per share".
- p. 10 and Table 1: "from 2007 to 2024, the active intraday momentum strategy realized a total return of 178%, with an average annual return of 6.2% and a volatility of 10.9%. This resulted in a Sharpe Ratio of 0.61. Despite the overall slight underperformance compared to the passive SPY exposure" ; Table 1 row "SPY (Buy&Hold) 100% 227% 7.2% 20.2% 0.45".
- p. 15, Table 3 and text: "Momentum Curr.Band + VWAP Dyn. 1,985% 19.6% 14.3% 1.33 43% 25%"; "the leverage for the active strategy is capped at 4x."
- p. 6: "data from IQFeed, covering the period from May 2007 to April 2024".

**[3] Baltussen, Da, Lammers, Martens, "Hedging demand and market intraday momentum", JFE 142 (2021) 377-403**, https://www3.nd.edu/~zda/intramom.pdf
- Table 6, Panel A (equity index futures, Dec 1974 to May 2020): "η (rONF H ) 4.21 3.95 1.07 0.55"; "η (rROD ) 6.86 3.96 1.73 0.55"; "Buy & Hold 8.76 17.29 0.51 0.54" (avg ret %, std dev %, SR, success).
- p. 386: "Note that we do not consider transaction costs. Given that trading on market intraday momentum requires frequent rebalancing, the strategy as presented might not be exploitable to many investors after accounting for transaction costs." ... "exploiting the effect in the S&P 500 futures yields a positive net Sharpe ratio when we assume transaction cost equal to a tick (a cost level faced commonly by advanced investors in the S&P 500 futures market)."

**[4] Lou, Polk, Skouras, "A tug of war: overnight versus intraday expected returns", JFE 2019, LSE accepted manuscript March 2018**, https://researchonline.lse.ac.uk/id/eprint/87481/7/Polk_Tug%20of%20War.pdf
- Introduction: "a portfolio that buys the value-weight overnight winner decile and sells the value-weight overnight loser decile has a three-factor overnight alpha of 3.47% per month ... and a three-factor intraday alpha of -3.02% per month".
- Introduction: "Of course, transaction costs will make the actual pro…tability of a trading strategy exploiting these overnight/intraday patterns much less attractive."
- Conclusion: "it is possible that trading strategies going into and out of stocks even at this high frequency may be pro…table after transaction costs for execution-savvy short-term investors. This claim seems particularly likely for trend-following strategies we have studied that invest in highly liquid equity index futures."

**[5] McLean, Pontiff, "Does Academic Research Destroy Stock Return Predictability?", JF 71(1), 2016** (third-party copy of the published article: https://www.gwern.net/doc/economics/2016-mclean.pdf; original https://doi.org/10.1111/jofi.12365)
- Abstract: "Portfolio returns are 26% lower out-of-sample and 58% lower post-publication."

**[6] Rosa, C., "Understanding intraday momentum strategies", Journal of Futures Markets 42(12), 2022, 2218-2234** (abstract on EconPapers: https://econpapers.repec.org/RePEc:wly:jfutmk:v:42:y:2022:i:12:p:2218-2234)
- Abstract: "This paper studies the out‐of‐sample performance of the intraday momentum strategy where the overnight return predicts the return of the last half‐hour of trading. The predictability disappears in the out‐of‐sample period."

**[7] Mesfin, M., "Structural Limits of OHLCV-Based Intraday Momentum Signals in MNQ Futures: A Systematic Falsification Study", arXiv 2605.04004, May 2026**, https://arxiv.org/pdf/2605.04004
- Abstract: "Fourteen signal families were evaluated on 947 trading days of five-minute bar data spanning 2021 through 2025, under expanding-window walk-forward validation. ... None passed all five." "Eleven signal families fail because their maximum gross return before friction is 0.07 to 1.50 points per trade, below the 2.0-point MNQ friction floor." "the Opening Range Breakout long at a 15-bar hold (net +2.82 points, T = 0.88 on net returns) fails the T-statistic and year-stability gates".

**[8] Interactive Brokers Ireland, "Commissions Futures" (US)**, https://www.interactivebrokers.ie/en/pricing/commissions-futures.php
- "E-micro Futures and Futures Options (MES, MNQ, ...) Monthly Volume (Contracts) ... ≤ 1,000 USD 0.25 /contract USD 0.25 /contract" ; "Fees to offset exchange and regulatory fees paid by IBKR".
- "CME Bitcoin Micro Futures ... ≤ 1,000 USD 0.85 /contract".

**[9] Interactive Brokers Ireland, "Commissions Futures" (Europe)**, https://www.interactivebrokers.ie/en/pricing/commissions-futures-europe.php
- "Micro DAX and Micro ESTX50 Futures Monthly Volume (Contracts) 1,3 Tiered Fixed ≤ 1,000 EUR 0.25 /contract EUR 0.40 /contract"
- "Micro DAX: 1 Micro DAX Futures Contract = IBKR Execution Fee EUR 0.25 + Exchange Fee EUR 0.12 + Clearing Fee EUR 0.00 + Regulatory Fee EUR 0.01 = EUR 0.38"

**[10] Eurex, Micro-EURO STOXX 50 Index Futures, contract specifications**, https://www.eurex.com/ex-en/markets/idx/stx/euro-stoxx-50-derivatives/products/Micro-EURO-STOXX-50-Index-Futures-2615510
- "Contract value per index point ... Micro-EURO STOXX 50® Index Futures EUR 1 0.5 EUR 0.50"

**[11] Shen, Urquhart, Wang, "Bitcoin intraday time-series momentum", Financial Review 57(2), 2022, 319-344, accepted version**, https://centaur.reading.ac.uk/100181/3/21Sep2021Bitcoin%20Intraday%20Time-Series%20Momentum.R2.pdf
- Section 3.7: "the entire-sample breakeven costs of 𝜂(𝑟𝑂𝑁𝐹𝐻 ),𝜂(𝑟𝑆𝐿𝐻 ) and 𝜂(𝑟𝑂𝑁𝐹𝐻 , 𝑟𝑆𝐿𝐻 ) are 3, 7 and 10 bps respectively, indicating that all of these three strategies are not profitable given that the trading fee of Bitstamp is 25bps."

**[12] STOXX, EURO STOXX 50 historical data file**, https://www.stoxx.com/document/Indices/Current/HistoricalData/h_3msx5e.txt
- "14.12.2026;SX5E;6075.15;"

**[13] Česká národní banka, kurzy devizového trhu 14.12.2026 #239**, https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt
- "EMU|euro|1|EUR|24,510" ; "USA|dolar|1|USD|22,789"

**[14] FRED, S&P 500 (SP500)**, https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500
- "2026-12-11,7066.17" (context only)

**[15] Interactive Brokers Ireland, "Market Data Pricing"**, https://www.interactivebrokers.ie/en/pricing/market-data-pricing.php
- "Eurex Core (L1) 3 Germany Fee Waived N/A" (non-professional, professional columns)
- "Trading accounts with less than USD 500 (or non-USD equivalent) in equity will have their market data turned off."
