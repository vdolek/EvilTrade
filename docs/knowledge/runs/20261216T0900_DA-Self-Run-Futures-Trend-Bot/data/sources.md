# Quote archive (run 20261216T0900_DA-Self-Run-Futures-Trend-Bot)

All accessed 2026-12-16. Excerpts are short fair quotations from the raw page or PDF text
(pdftotext / HTML stripped by a local script, not a model summary).

## [1] Moskowitz, Ooi, Pedersen, "Time series momentum", JFE 104 (2012) 228-250, author copy
URL: https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf (Pedersen's NYU page; published JFE version)
- (KF 1, s. 4.1, p. 233) "We size each position (long or short) so that it has an ex ante annualized volatility of 40%." ... "when we average the return across all securities (equal-weighted) to form the portfolio of securities which represent our TSMOM factor, it has an annualized volatility of 12% per year over the sample period 1985–2009"
- (KF 1, Table 1, p. 232-233, annualized mean, annualized volatility, 1965-2009) "S&P 500 (US) Jan-65 3.47% 15.45%"; "2-year US Apr-96 1.65% 1.86%"; "10-year EURO Dec-79 2.40% 5.74%"; "CRUDE Mar-83 11.61% 34.72%"; "EUR/USD Sep-71 1.57% 11.21%"

## [2] AQR Capital Management, "Time Series Momentum: Factors, Monthly" (data set, xlsx)
URL: https://www.aqr.com/Insights/Datasets/Time-Series-Momentum-Factors-Monthly (file /-/media/AQR/Documents/Insights/Data-Sets/Time-Series-Momentum-Factors-Monthly.xlsx)
- (KF 3, sheet "TSMOM Factors", header rows) "This file contains the excess returns of the long/short Time Series Momentum (TSMOM) factors." "The TSMOM factor here is a 12-month time series momentum strategy with a 1-month holding period." "The portfolio construction is based on Moskowitz, Ooi and Pedersen (2012), however there can be differences in data sources and methodology."
- Data rows 1985-01-31 to 2026-05-29 (last row "2026-05-29 0.000026 -0.016986 0.072426 -0.035077 0.017776"). sha256 in `inputs.sha256`.

## [3] Kenneth R. French Data Library, Developed 3 Factors and Fama/French 3 Factors (CSV)
URLs: https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/Developed_3_Factors_CSV.zip ; .../F-F_Research_Data_Factors_CSV.zip
- (KF 3, file header) "This file was created using the 202610 Bloomberg database." Columns "Mkt-RF,SMB,HML,RF", monthly, from "199007".

## [4] Kim, Tse, Wald, "Time series momentum and volatility scaling", J. Financial Markets 30 (2016) 103-124
URL: https://econpapers.repec.org/RePEc:eee:finmar:v:30:y:2016:i:c:p:103-124 (abstract)
- (KF 5, Abstract) "We find that their results are largely driven by volatility-scaling returns (or the so-called risk parity approach to asset allocation) rather than by time series momentum. Without scaling by volatility, time series momentum and a buy-and-hold strategy offer similar cumulative returns, and their alphas are not significantly different."

## [5] Huang, Li, Wang, Zhou, "Time series momentum: Is it there?", JFE 135(3) (2020) 774-794
URL: https://econpapers.repec.org/RePEc:eee:jfinec:v:135:y:2020:i:3:p:774-794 (abstract)
- (KF 6, Abstract) "asset-by-asset time series regressions reveal little evidence of TSM, both in- and out-of-sample." ... "the TSM strategy is profitable, but its performance is virtually the same as that of a similar strategy that is based on historical sample mean and does not require predictability."

## [6] Baltas, Kosowski, "Demystifying Time-Series Momentum Strategies: Volatility Estimators, Trading Rules and Pairwise Correlations", working paper (SSRN 2140091), 2015
URL: https://spiral.imperial.ac.uk/handle/10044/1/41472 (repository record, abstract)
- (KF 6, Abstract) "The poor performance of time-series momentum strategies during the post-2008 period is explained by an increased level of pairwise correlations."

## [7] Hurst, Ooi, Pedersen, "A Century of Evidence on Trend-Following Investing", JPM 44(1), Fall 2017 (third-party copy)
URL: https://fairmodel.econ.yale.edu/ec439/hurst.pdf (copy on a Yale course page; original https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing)
- (KF 2, p. 2 "Constructing...") "The positions across the three strategies are aggregated each month and scaled such that the combined portfolio has an annualized ex ante volatility target of 10% annualized."
- (KF 2, p. 2) "the strategy may also be subject to other costs such as the costs of “rolling” futures contracts, which are not accounted for in our simulations. To simulate fees, we apply a 2% management fee and a 20% performance fee"
- Exhibit 1 figures (11.0 % / 7.3 %; 2010-2016 6.2 % / 3.3 %) are an image in the PDF and could not be read as text in this run; they are taken from reviewed run 20261215T0600 (KF 1).

## [8] Winton, "Winton Trend Enhanced Global Equity (UCITS) Monthly report - November 2026" (marketing communication)
URL: https://cdn.winton.com/pdfs/WTEG-Retail-Monthly-Report.pdf
- (KF 2, p. 1) "For every $100 invested, Winton Trend Enhanced Global Equity (UCITS) aims to provide $100 of exposure to the MSCI World and $100 of exposure to Winton’s Major-Market Trend strategy."
- (KF 2, "Risk overview") "Winton gross leverage 297%" ; "UCITS – commitment leverage 1507%"
- (KF 2, note 4) "Bonds and Short-Term Interest Rates (STIRs) figures have been calculated by multiplying the notional value by the ratio of the modified duration of the bond/STIR to the modified duration of a ten year treasury note." (note 5) "the contribution from currency markets is divided by two to avoid double-counting."

## [9] BarclayHedge, "BTOP50 Index" page
URL: https://portal.barclayhedge.com/cgi-bin/indices/displayHfIndex.cgi?indexCat=Barclay-Investable-Benchmarks&indexName=BTOP50-Index
- (KF 4, table, YTD column) "2022 ... 14.88%" ; "2023 ... -1.85%" ; "2024 ... 5.50%" ; "2025 ... 3.06%" ; "2026 ... 10.74%*" ; "* Estimated data as of December-16-2026 02:10 US CST."
- (KF 4) "The BTOP50 Index seeks to replicate the overall composition of the managed futures industry with regard to trading style and overall market exposure."

## [10] BarclayHedge, "SG Prime Services Indices" page
URL: https://portal.barclayhedge.com/cgi-bin/indices/displayIndices.cgi?indexID=sg
- (KF 4) "SG Trend Index 1.19% 12.47%" (MTD, YTD; "* Estimated performance as of December-16-2026 02:10 US CST")

## [11] Interactive Brokers Ireland, "Interest Rates" page
URL: https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php
- (KF 8, rates table) "CZK 0 ≤ 250,000 0% > 250,000 1.753%" ; "EUR 0 ≤ 10,000 0% > 10,000 1.917%"
- (KF 8) "Interest will not be payable on the first USD 10,000 (or the equivalent value in other currencies) of uninvested cash balances." "An IBLLC account has two segments: securities segment and commodities segment. ... the interest is payable only on the uninvested cash in the securities segment."

## [12] Eurex, DAX futures contract specifications (Micro-DAX)
URL: https://www.eurex.com/ex-en/markets/idx/dax/Micro-DAX-Futures-2615492
- (KF 7, "Contract values and price gradations") "DAX® Futures EUR 25 1 EUR 25 Mini-DAX® Futures EUR 5 1 EUR 5 Micro-DAX® Futures EUR 1 1 EUR 1"

## [13] Eurex, Euro-Bund Futures contract specifications
URL: https://www.eurex.com/ex-en/markets/int/long-term-interest-rates/fix/government-bonds/Euro-Bund-Futures-137298
- (KF 7) "Contract values EUR 100,000 or CHF 100,000."

## [14] Cambridge Associates (Lohmeyer, Miller), "Befriend the Trend: An Overview of Managed Futures Investing", 2014
URL: https://publishedresearch.cambridgeassociates.com/wp-content/uploads/2014/10/Befriend-the-Trend-1.pdf
- (Analysis only, Executive Summary p. 1) "managed futures funds have experienced subpar results since early 2009. This may be attributed to several factors including (but not limited to) (1) zero interest rate policies, which virtually eliminated the interest income on collateral held by funds"
