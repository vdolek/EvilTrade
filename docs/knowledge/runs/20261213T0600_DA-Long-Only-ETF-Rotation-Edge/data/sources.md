# Quote archive, run 20261213T0600_DA-Long-Only-ETF-Rotation-Edge

Short excerpts behind each Key findings row, copied from the raw PDF or page text (pdftotext
-layout or raw HTML), accessed 2026-12-13.

## [1] Asness, Moskowitz, Pedersen (2013), Value and Momentum Everywhere, Journal of Finance 68(3)
URL: https://pages.stern.nyu.edu/~lpederse/papers/ValMomEverywhere.pdf (published version, JF header, pp. 929-985)

- Section A.2, p. 934-935 (row #1): "The universe of country equity index futures consists of the following 18 developed equity markets [...] The sample covers the period January 1978 to July 2011, with the minimum number of equity indices being 8 and all 18 indices represented after 1980. The returns on the country equity index futures do not include any returns on collateral from transacting in futures contracts, hence these are comparable to returns in excess of the risk-free rate."
- Table I, Panel B, row "Country indices 01/1978 to 07/2011", momentum columns P1, P2, P3, P3-P1 (rows #1, #2):
  "Mean ... 2.3% 5.8% 11.0% 8.7% 7.4%" ; "(t-stat) ... (0.81) (2.13) (3.72) (4.14) (3.57)" ; "Stdev ... 16.2% 15.4% 16.8% 11.9% 11.8%". (The Alpha row is not used: its columns do not align unambiguously in the text extraction.)

## [2] Zaremba, A. and Andreu, L. (2018), Paper profits or real money? Trading costs and stock market anomalies in country ETFs, International Review of Financial Analysis, DOI 10.1016/j.irfa.2018.01.007
URL: https://zaguan.unizar.es/record/130945/files/texto_completo.pdf (accepted manuscript, University of Zaragoza repository; record https://zaguan.unizar.es/record/130945)

- Abstract, p. 1 (rows #4, #5): "We review, classify, and replicate 120 equity anomalies within a sample of 42 country equity indices for the years 1996–2017. [...] The effect of transaction costs proves largely lethal to returns, leaving only a handful of anomalies profitable. Less frequent rebalancing (annually) helps to regain the effectiveness of the strategies, increasing the monthly alphas on the long-only anomaly portfolios to 0.44% on average."
- Section on Table 4 (row #4): "The long-only momentum portfolios are characterized by a remarkable turnover exceeding, on average, 30% per month, which has a deadly effect on profitability. In consequence, the momentum strategies are not only unprofitable, but most of them actually generate losses."
- Section on Table 8 (row #5): "Importantly, even the high-turnover momentum strategies perform very well, with the majority of the portfolios producing positive abnormal returns."
- Section on Table 7 (row #5): "The profits are often generated largely by the small, illiquid, and emerging markets (Zaremba, 2016a), and it is exactly the role of these components that is diminished in the capitalization-weighted portfolios."

## [3] Andreu, L., Swinkels, L., Tjong-A-Tjoe, L. (2013), Can exchange traded funds be used to exploit industry and country momentum? Financial Markets and Portfolio Management 27(2), 127-148
URL: https://repub.eur.nl/pub/76761 (abstract only)

- Abstract (row #3): "We find that over the sample periods during which these ETFs were traded, an investor would have been able to exploit country and industry momentum strategies with an excess return of about 5 % per annum. [...] The daily average bid-ask spreads on ETFs are substantially below the implied break-even transaction cost levels."

## [4] Blitz, D. and van Vliet, P. (2008), Global Tactical Cross-Asset Allocation: Applying Value and Momentum Across Asset Classes, ERIM Report ERS-2008-033-F&A
URL: https://repub.eur.nl/pub/12598/ERS-2008-033-F&A.pdf (working paper, full text)

- Abstract (row #6): "For a long top-quartile and short bottom-quartile portfolio based on a combination of momentum and value signals we find a return of 12% per annum over the 1986-2007 period. Performance is stable over time, also present in an out-of-sample period and sufficiently high to overcome transaction costs in practice."
- Section on Exhibit 8 (row #6): "For example, at costs of 25 bp per trade, a third of the performance of the 12-1 month momentum strategy is lost and only about 15% of the performance of the valuation strategy."
- Pre-sample test (row #6): "A second robustness test is a pre-sample test on the period from January 1974 to January 1986. [...] the returns of the various GTCAA strategies tend to be somewhat lower, but still strong over this out-of-sample period."

## [5] Baltussen, G., Swinkels, L., van Vliet, P. (2021), Global factor premiums, Journal of Financial Economics 142(3), 1128-1154
URL: https://repub.eur.nl/pub/133359 (abstract only)

- Abstract (row #7): "Replication yields ambiguous evidence within a unified testing framework that accounts for p-hacking. Out-of-sample tests reveal strong and robust presence of the large majority of global factor premiums, with limited out-of-sample decay of the premiums."

## [6] MSCI end-of-day index levels (app2.msci.com indexmaster service), NETR, month-end
URLs: see fetch_data.sh. Codes 892400 ACWI, 984000 USA, 990500 Europe, 939200 Japan, 991400 Pacific ex Japan, 891800 EM. Series start 2000-12-29 for NETR in EUR and USD.

- Identity check (own computation from the raw levels, rotation_backtest.txt), calendar-year 2008 net USD: "USA -37.6 Europe -46.4 Japan -29.2 PacxJ -50.5 EM -53.3 ACWI -42.2"; 2013: "USA 31.8 Europe 25.2 Japan 27.2 PacxJ 5.5 EM -2.6 ACWI 22.8".

## [7] ECB, EXR M.CZK.EUR.SP00.E (CZK per EUR, end of period)
URL: https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata
- First row: "EXR.M.CZK.EUR.SP00.E,M,CZK,EUR,SP00,E,1999-01,36.827,A,F,..." (used to convert EUR index levels to CZK).

## [8] Eurostat irt_st_m, M.IRT_M1.CZ (Czech 1-month money-market rate, % a year)
URL: https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_st_m/M.IRT_M1.CZ?format=SDMX-CSV
- First row: "ESTAT:IRT_ST_M(1.0),11/12/26 11:00:00,M,IRT_M1,CZ,1995-01,11.40000,," (cash leg and absolute filter).

## [9] iShares product pages (BlackRock), raw HTML structured data
- https://www.ishares.com/uk/individual/en/products/264659/ishares-msci-emerging-markets-imi-ucits-etf (row #13): "Total Expense Ratio","value":"0.18"
- https://www.ishares.com/uk/individual/en/products/253743/ishares-sp-500-b-ucits-etf-acc-fund (row #13): "Total Expense Ratio","value":"0.07"

## [10] iShares Core MSCI Pacific ex Japan UCITS ETF factsheet (BlackRock)
URL: https://www.ishares.com/gls-download/literature/fact-sheet/cspxj-ishares-core-msci-pacific-ex-japan-ucits-etf-fund-fact-sheet-en-gb.pdf
- p. 1 (row #13): "Performance, Portfolio Breakdowns and Net Asset information as at: 30-Nov-2026. All other data as at 03-Dec-2026." ; "Total Expense Ratio : 0.20%"

## Own calculations (rows #8 to #12, #14)
- rotation_backtest.py / rotation_backtest.txt: 16 variants, all reported.
- grid.txt (benchmark.py --grid), projection.txt (benchmark.py --project).
