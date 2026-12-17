# Quote archive, run 20261217T1800_Overnight-Buy-The-Dip-After-2020

All accessed 2026-12-17. Short excerpts (fair quotation).

**[1] Boyarchenko, Larsen, Whelan, "The Overnight Drift", FRBNY Staff Report 917 (rev. Aug 2022)**, https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf
- K1, p. 27: "We also consider a conditional trading strategy that 'buys-the-dip', denoted BtD, which holds the e-mini during the OD+ period but only on trading days following a negative order flow at market close"
- K1, Table IX (a) last column (RSV close t−1 < 0): "Mean ... 6.07", "Sdev ... 2.95", "Sharpe ratio ... 1.78"; Table IX (b): "Mean 8.95 ... 4.04", "Sdev 19.35 ... 2.92", "Sharpe ratio 0.42 ... 1.10", "beta 1.00 ... 0.02". Caption: "returns including transaction costs are computed from the best bid and ask prices quotes. The sample period is 2004.1 — 2020.12."
- K1, p. 28: "the BtD strategy remains highly profitable (Sharpe ratio of 1.1) because it only pays the bid-ask spread on half the trading days"
- K1, p. 29: "while it does not beat a passive position in the market, it has a significantly higher Sharpe ratio"

**[2] Boyarchenko, Larsen, Whelan, "The Disappearing Overnight Drift", Liberty Street Economics (FRBNY), 1 July 2026**, https://libertystreeteconomics.newyorkfed.org/2026/07/the-disappearing-overnight-drift/
- K2, intro: "Five additional years of data later, that pattern appears to have faded: the 2:00–3:00 window that previously generated roughly 3.7 percent per annum has averaged close to zero since 2021."
- K2, chart notes: "Sample: S&P 500 E-mini futures, January 2021–December 2025 (1,245 trading days)."; "The 2:00–3:00 window—previously responsible for more than 60 percent of the contract’s 5.9 percent annualized close-to-close return—is flat. The same pattern holds in the E-mini Nasdaq-100 (NQ) and E-mini Dow Jones (YM) contracts."
- K3, section "Has the Drift Faded": "In 2021–25 (bottom panel), the spread is much narrower, consistent with a weaker predictive link in the post-publication sample." Chart title: "The Order-Imbalance–Overnight-Return Relationship Has Broken Down"
- K4: "the standard deviation of end-of-day RSV fell from 6.5 percent to 2.9 percent—a compression of more than half."; "In ongoing work, we find that limit orders posted at the close have become smaller in the post-publication sample, consistent with algorithmic liquidity providers slicing flow more finely"
- K5: "Our framework yields a falsifiable prediction: if order-imbalance dispersion widens back toward its pre-2020 range, the overnight drift should reappear in the same 2:00–3:00 window"
- K6: "In June 2022, NightShares launched two ETFs—NSPY and NIWM—designed to capture overnight equity returns by going on long index futures at the U.S. close and selling at the U.S. open; ... Both funds were closed fourteen months later, consistent with the weakened pattern over this sample (though ETF-specific costs likely also contributed)."

**[3] RePEc record of SR917**, https://econpapers.repec.org/RePEc:fip:fednsr:87539
- "market selloffs generate robust positive overnight reversals, while reversals following market rallies are much more modest." "Date: 2020-02-01 Note: Revised August 2022." Related "Journal Article: The Overnight Drift (2023)".

**[4] Bondarenko, Muravyev, "Market Return Around the Clock: A Puzzle", JFQA 58(3) 2023, 939-967, abstract**, https://econpapers.repec.org/RePEc:cup:jfinqa:v:58:y:2023:i:3:p:939-967_1
- K7: "Strikingly, 4 hours around European open account for the entire average market return. This period's returns have a 1.6 Sharpe ratio and remain high after transaction costs."

**[5] Glasserman, Krstovski, Laliberte, Mamaysky (2025), "Does Overnight News Explain Overnight Returns?", arXiv 2507.04481v1**, https://arxiv.org/pdf/2507.04481
- K8, abstract: "Over the past 30 years, nearly all the gains in the U.S. stock market have been earned overnight, while average intraday returns have been negative or flat. We find that a large part of this effect can be explained through features of intraday and overnight news." Text: news "from 1996 to 2022".

**[6] Databento, "Trades" schema documentation**, https://databento.com/docs/schemas-and-data-formats/trades
- K9: "side char The side that initiates the trade. Can be A sk for a sell aggressor in a trade, B id for a buy aggressor in a trade, or N one where no side is specified."

**[7] Databento, NYSE Integrated dataset page**, https://databento.com/datasets/nyse-integrated
- K10: "This feed also includes imbalance data for NYSE's opening and closing auctions"; "History 8 years Starting May 1, 2018"

**[8] NYSE, "TAQ Order Imbalances"**, https://www.nyse.com/market-data/historical/taq-order-imbalances
- K10: "TAQ NYSE Order Imbalances Historical data available as of 14 May 2008 - present. Purchase Now"

**[9] Interactive Brokers Ireland, "Commissions Futures"**, https://www.interactivebrokers.ie/en/pricing/commissions-futures.php
- K11: "Spot-Quoted Futures, E-Nano Futures, E-micro Futures and Futures Options (MES, MNQ, ... ) Monthly Volume (Contracts) ... ≤ 1,000 USD 0.25 /contract"
