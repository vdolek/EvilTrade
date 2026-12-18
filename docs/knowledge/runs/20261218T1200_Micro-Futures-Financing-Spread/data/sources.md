# Quote archive, run 20261218T1200_Micro-Futures-Financing-Spread

Accessed 2026-12-18. Short excerpts for fair quotation.

**[1] / [2] Eurex, TRF conversion parameters (history zip and TRF_PARAM_COMPL_20261217.csv)**
https://www.eurex.com/ex-en/data/trading-files/total-return-futures-conversion-parameters
Rows from TRF_PARAM_COMPL_20261217.csv (columns Contract, DaysToMaturity, FundingRate, SettlSpread):
```
TESX MAR27 92 2.443000 53.00000000
TESX JUN27 183 2.443000 97.00000000
TESX DEC27 365 2.443000 79.00000000
TXXP MAR27 92 2.443000 59.50000000
TMWO DEC27 367 4.180000 40.00000000
```
History file Equity_Index_TRF_Conversion_Parameters.csv, example row (2020-03-18):
`TESX JUN2020,...,2020-03-18,...,FundingRate -0.446000,...,DaysToMaturity 95,...,SettlSpread 77.000000`
Derived yearly statistics: `trf_spreads_out.txt` (script `trf_spreads.py`).

**[3] Eurex, "STOXX Total Return Futures – Listed Solution for Implied Repo Trading", November 2026**
https://www.eurex.com/resource/blob/257552/f8dce1b280a96c7532b615fec7b0dc71/data/presentation-stoxx-total-return-futures.pdf
- p. 9 "Product Structure (2/2)": "The cost of funding will be made up in part by the overnight funding rate (€STR)and the traded TRF Spread. This spread represents the additional rate required by the seller over €STR until expiry."
- p. 10: "Quotation (TRF Spread) in basis points" ... "TRF Spread as annualized rate expressed in basis points with one decimal (+ / - / 0)".
- p. 7 chart "TRF Spread per Back-Month Maturity, as of end of November 2026": EURO STOXX 50 TRF (TESX) line read from the rendered chart at about 30 bps (Dec-26), about 80 (Dec-27), about 101 (Dec-31) and about 113 (Dec-35).

**[4] D. E. Shaw & Co., "Imbalance Sheet: Supply, Demand, and S&P 500® Financing", January 2025**
https://deshaw.com/assets/articles/DESCO_Imbalance_Sheet_20250123.pdf
- p. 1: "The series shows a significant runup starting in early 2024 that persisted throughout the year, which contrasts with a largely rangebound history. The series peaked at over 1.4% in December 2024, much higher than the average of 0.3% seen between 2021 and 2023."
- p. 1: "The S&P 500® financing spread can't be directly observed, but it can be estimated by comparing the actual price of futures to the fair value implied by dividend forecasts, interest rates, and spot prices."
- p. 3: "In short, we believe the elevated financing spread observed since early 2024 reflects abnormally large demand for financing capacity exceeding constrained supply. In market jargon, there has been a shortage of balance sheet."

**[5] Hazelkorn, Moskowitz and Vasudevan, "Beyond Basis Basics: Liquidity Demand and Deviations from the Law of One Price", Journal of Finance 78(1), 2023, abstract**
https://econpapers.repec.org/RePEc:bla:jfinan:v:78:y:2023:i:1:p:301-345
- "We show that the basis comoves with dealer and investor futures positions, is contemporaneously positively correlated with futures and spot market returns, and negatively predicts futures and spot returns." ... "We find persistent supply‐demand imbalances for equity index exposure reflected in the basis, giving rise to an annual premium of 5% to 6%."

**[6] van Binsbergen, Diamond and Grotteria, "Risk-Free Interest Rates", Journal of Financial Economics 143(1), 2022, abstract**
https://econpapers.repec.org/RePEc:eee:jfinec:v:143:y:2022:i:1:p:1-29
- "Our estimated convenience yield on Treasuries equals about 40 basis points, is larger below three months maturity, and quadruples during the financial crisis."

**[7] Yahoo Finance chart API (vendor data, own calculation)** — inputs and checksums in `inputs.sha256`; output `es_implied_spread_out.txt`, e.g.
`== ESH27.CME div 0.00288 rate 0.04315` / `2026-12-17 391 median 42.5 bps  p10 32.9 p90 48.9`;
`== MESH27.CME div 0.00288 rate 0.04315` / `2026-12-17 391 median 42.2 bps  p10 32.8 p90 49.1`.
SPY ex-dividend amounts: 2025-03-21 1.696; 2026-03-20 1.797; 2026-06-18 1.904; 2026-09-18 1.889. SR3Z26 close 95.685, SR3H27 95.385.

**[8] ECB Data Portal, €STR (EST.B.EU000A2X2A25.WT)**
https://data-api.ecb.europa.eu/service/data/EST/B.EU000A2X2A25.WT — 2026-12-15, 2026-12-16, 2026-12-17: 2.443.

**[9] Federal Reserve Bank of New York, SOFR**
https://markets.newyorkfed.org/api/rates/secured/sofr/last/5.json — "effectiveDate": "2026-12-16", "type": "SOFR" ,"percentRate": 4.18.
