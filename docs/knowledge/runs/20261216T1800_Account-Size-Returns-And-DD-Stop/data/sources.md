# Quote archive, run 20261216T1800_Account-Size-Returns-And-DD-Stop

Accessed 2026-12-16. Short excerpts only (fair quotation). Own calculations are in the files named.

**[1] Interactive Brokers Ireland, "Interest Rates" (pricing-interest-rates.php)**, https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php, official page, rates table and "Paying for the use of money" / FAQ text (raw HTML)
- "Clients with a NAV of less than USD 100,000 (or an equivalent value in other currencies) will receive a lower annual rate, this rate increases the closer your NAV is to USD 100,000. Interest will not be payable on the first USD 10,000 (or the equivalent value in other currencies) of uninvested cash balances."
- "Accounts with NAV of less than USD 100,000 (or equivalent) receive interest at rates proportional to the size of the account. For example, an account with a NAV of USD 50,000 earns credit interest at a rate equal to one-half the rate paid by IBKR to accounts with a NAV of USD 100,000 or more."
- Rates table: "EUR 0 ≤ 10,000 0% > 10,000 2.074% (BM - 0.5% )"; "CZK 0 ≤ 250,000 0% > 250,000 1.834% (BM - 2% )"

**[2] Czech National Bank, daily exchange rates**, https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt, official page
- "16.12.2026 #241" / "EMU|euro|1|EUR|24,520" / "USA|dolar|1|USD|22,904"

**[3] Kenneth R. French Data Library**, F-F_Research_Data_Factors_daily_CSV.zip and Developed_3_Factors_CSV.zip, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, primary data (raw CSV)
- daily file header: "This file was created by using the 202610 CRSP database."; first row "19260701,    0.09, ..."; last row "20261030,   -1.93,   -0.16,    1.35,    0.02"
- Own results: `dd_stop_history.txt` (US 1x daily 1926-2026: hit within 1y / 3y / 5y "24.6%  59.8%  81.6%"; 1990 onward "24.1%  57.2%  78.5%"; developed monthly "15.3%  45.6%  66.3%"; stop-and-flat vs no stop, US full sample, 5y median 0.851, 10y median 0.592)

**[4] MSCI ACWI Index (892400), net total return, EUR, end of month**, MSCI index level service (URL in `fetch_inputs.sh`), primary data (raw JSON)
- first level: "{"level_eod":100.0,"calc_date":20001229}"
- Own results: `dd_stop_acwi_czk.txt` ("geometric 5.08%/yr, vol 14.01%", "max drawdown (monthly) -56.9%"; 1x hit "1y: hit 12.7%", "3y: hit 22.5%", "5y: hit 34.1%", "10y: hit 48.4%")

**[5] Montréal Exchange, "Guide to the SXF roll"** (2019), https://www.m-x.ca/f_publications_en/guide_to_sxf_roll_en.pdf, primary-old (exchange publication), p. 2 "Fair value"
- "the holder of a futures contract plus a cash position should have the same P&L than the holder of the corresponding basket of stocks (replicating the index) using the same amount of cash. Unlike the holder of the basket of stocks the holder of a long future position does not receives the stock dividends over the holding period. But, the holder of the future receives interest on its equivalent cash position."

**[6] Kaminski, K. M. and Lo, A. W. (2014), "When do stop-loss rules stop losses?", Journal of Financial Markets 18, 234-254**, EconPapers record https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254, abstract only
- "Using daily futures price data, we provide an empirical analysis of stop-loss policies applied to a buy-and-hold strategy using index futures contracts. At longer sampling frequencies, certain stop-loss policies can increase expected return while substantially reducing volatility"

**[7] Kaminski and Lo, working-paper version (Swedish Institute for Financial Research WP 63)**, https://ideas.repec.org/p/hhs/sifrwp/0063.html, abstract only
- "We show that under the Random Walk Hypothesis, simple 0/1 stop-loss rules always decrease a strategy's expected return, but in the presence of momen- tum, stop-loss rules can add value."
- "where the stop-loss asset is U.S. long-term government bonds. Using monthly returns data from January 1950 to December 2004, we find that certain stop-loss rules add 50 to 100 basis points per month to the buy-and-hold portfolio during stop-out periods."

**[8] Remorov, A. (2016), "Dynamic trading and behavioral finance", PhD thesis, MIT (advisor A. W. Lo)**, https://dspace.mit.edu/handle/1721.1/107017, abstract only
- "When applied to a large sample of individual U.S. stocks, we show that tight stop-loss strategies tend to underperform the buy-and- hold policy due to excessive trading costs. Outperformance is possible for stocks with sufficiently high serial correlation in returns. Certain strategies succeed at reducing downside risk, but not substantially."

**[9] Magdon-Ismail, M., Atiya, A. F., Pratap, A. and Abu-Mostafa, Y. S. (2004), "On the maximum drawdown of a Brownian motion", Journal of Applied Probability 41**, https://www.cambridge.org/core/journals/journal-of-applied-probability/article/on-the-maximum-drawdown-of-a-brownian-motion/F9E3B8A454B020DDEBF0AC3390EF7807, abstract only
- "For all cases, we compute the limiting ( T → ∞) behaviour, which can be logarithmic (for positive drift), square root (for zero drift) or linear (for negative drift)."

**[10] AQR Capital Management, "Time Series Momentum: Factors, Monthly"** (xlsx), URL in `fetch_inputs.sh`, primary data
- "This file contains the excess returns of the long/short Time Series Momentum (TSMOM) factors."
- Own results: `dd_stop_history.txt` (1x scaled all-markets book: 0 % hits; "TSMOM_ALL_1x: ... vol 3.37%"; equity+commodity 1x: "0.7%   8.8%  22.6%")

**[11] ECB, EXR M.CZK.EUR.SP00.E (monthly average reference rate)**, https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata, primary data
- "EXR.M.CZK.EUR.SP00.E,M,CZK,EUR,SP00,E,1999-01,36.827,..." (title "Czech koruna/Euro ECB reference exchange rate")

**[12] STOXX, EURO STOXX 50 historical data file**, https://www.stoxx.com/document/Indices/Current/HistoricalData/h_3msx5e.txt, primary data
- "15.12.2026;SX5E;6008.30;"
