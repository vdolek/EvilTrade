# Quote archive, run 20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold

Accessed 2026-12-18. Short excerpts (fair quotation).

**[1] Ken French Data Library, Europe 6 portfolios (ME, BE/ME) CSV**, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/Europe_6_Portfolios_ME_BE-ME_CSV.zip, file header:
> "This file was created using the 202610 Bloomberg database. It contains value- and equal-weighted returns for the intersections of 2 ME portfolios and 3 BE/ME portfolios in Europe."
Column header: ",SMALL LoBM,ME1 BM2,SMALL HiBM,BIG LoBM,ME2 BM2,BIG HiBM". Same structure for ME_OP (SMALL HiOP) and ME_Prior_12_2 (SMALL HiPRIOR). Results derived from these files: data/tilt_test.txt.

**[2] Ken French, Description of six portfolios (developed) and momentum (developed)**, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/six_portfolios_developed.html, "Construction":
> "Big stocks are those in the top 90% of June market cap for the region, and small stocks are those in the bottom 10%."
> "All returns are in U.S. dollars, include dividends and capital gains, and are not continuously compounded."
Momentum page: "We sort stocks in a region into two market cap and three lagged momentum return groups at the end of each month t."

**[3] Jacobs, H., Müller, S., Anomalies across the globe: Once public, no longer existent?, JFE 135(1) 2020, accepted version Oct 2018**, https://www.wiwi.hu-berlin.de/en/Professorships/bwl/finance/seminars/papers-fin-acc-res-seminars/17s/jacobs.pdf, abstract and p. 2:
> "we find that the United States is the only country with a reliable post-publication decline in long/short returns."
> "the same empirical framework suggests that none of the 38 international markets in our sample yields a reliable post-publication decline in anomaly returns."

**[4] Novy-Marx, R., Velikov, M., A Taxonomy of Anomalies and Their Trading Costs, RFS 29(1) 2016, author version Aug 2015**, https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf, Table 3 (value-weighted, US, monthly %):
> "Value 0.47 ... 2.91 [TO] 0.05 [T-costs] 0.42 [net]"; "Gross Profitability 0.40 ... 1.96 0.03 0.37"; "Momentum 1.33 0.35 34.5 0.65 0.68"
> p. 18: "The cost of trading the low turnover strategies is generally quite low, often less than 10 bp per month, primarily because all of them are constructed using annual rebalancing."

**[5] SSGA, PRIIPs past performance file, SPDR MSCI Europe Small Cap Value Weighted UCITS ETF (IE00BSPLC298), accurate as of 19 February 2026**, https://www.ssga.com/library-content/products/fund-docs/etfs/emea/kid-supplement/PRIIPS%20Performance%20file_IE00BSPLC298.pdf:
> Fund 2016-2025: "4.0 13.0 -18.2 26.9 -3.5 28.3 -14.3 16.2 5.2 25.3"; benchmark: "3.9 14.0 -18.3 26.6 -2.9 28.9 -14.6 16.2 4.8 24.8"
> "Performance data has been calculated including tax, ongoing charges and portfolio transaction costs and excluding entry and exit charges, in EUR."

**[6] SSGA factsheet, same fund, data 30 September 2026**, https://www.ssga.com/library-content/products/factsheets/etfs/emea/israel/factsheet-is-en_gb-zprx-gy.pdf, "Annualised Returns (%)":
> "10 Year 8.91 9.20 0.29 8.87 -0.04" (Index, Fund Gross, Difference, Fund Net, Difference); "Since Inception 7.46 7.76 0.30 7.44 -0.02"; "TER 0.30%"; "Share Class Currency EUR"

**[7] Fama, E.F., French, K.R., Size, value, and momentum in international stock returns, JFE 105 (2012) 457-472** (third-party copy at https://www.johnhcochrane.com/s/Fama_French_size_value_momentum_JFE.pdf; original https://doi.org/10.1016/j.jfineco.2012.05.011), Table 1, Europe, 1991-2010, % per month:
> "Mean 0.56 0.06 0.55 0.69 0.42 0.27 0.92 1.34 0.50 0.85" / "t-Mean 1.77 0.38 3.51 3.81 2.21 1.38 3.38 5.29 1.56 4.44" (columns Market, SMB, HML, HMLS, HMLB, HMLS–B, WML, WMLS, WMLB, WMLS–B)
> p. 460: "There is no size premium in any region during our sample period."

**[8] Interactive Brokers Ireland, Commissions, stocks Europe**, https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php, Germany table:
> "≤ 50,000,000 0.05% of Trade Value" (Tiered); "Minimum per order (shares) EUR 1.25"; "Maximum per order (shares) EUR 29.00"; plus exchange, clearing and regulatory fees.

**[9] Frazzini, A., Israel, R., Moskowitz, T.J., Trading Costs of Asset Pricing Anomalies, draft 5 Dec 2012**, https://conference.nber.org/conf_papers/f68262/f68262.pdf, p. 15:
> "The average large cap stock trade generates 11.21 basis points of market impact costs compared to 21.27 basis points for small cap stocks."
p. 24: "UMD has an annual drag of 3.51 percent per year from trading costs, due to its 127% turnover and an average market impact cost of 23 basis points."

**[10] FRED, DEXUSEU (U.S. dollars to one euro, daily)**, https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXUSEU, last row "2026-12-11,1.0790". Used for year-end conversion in data/dsr_and_live.py.

**[11] Act No. 586/1992 Sb. (ITA), § 4(1)(u), version 01.08.2026-31.12.2026**, https://www.zakonyprolidi.cz/cs/1992-586:
> "u) příjem z úplatného převodu cenného papíru, přesáhne-li doba mezi nabytím a úplatným převodem tohoto cenného papíru při jeho úplatném převodu dobu 3 let"

**[12] GOV.UK, Tax when you buy shares**, https://www.gov.uk/tax-buy-shares, Overview:
> "When you buy shares, you usually pay a tax or duty of 0.5% on the transaction."
