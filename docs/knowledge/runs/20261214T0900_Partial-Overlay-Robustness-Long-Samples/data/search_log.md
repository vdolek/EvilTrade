# Search log, run 20261214T0900

All accessed 2026-12-14. "Used" = cited in README; "rejected" = not used, with reason.

| # | Search or lookup | Returned | Decision |
|---|------------------|----------|----------|
| 1 | MSCI indexmaster getLevelDataForGraph, MSCI World 990100 GRTR USD from 1969-12-31 | Error: "Calculation date cannot be earlier than 19970101" | Rejected: MSCI service gives no pre-1997 data; deviation from search plan (no MSCI World from 1970) |
| 2 | Ken French Data Library: F-F_Research_Data_Factors_CSV.zip | US market and T-bill, 1926-07 to 2026-10 | Used [1] |
| 3 | French data library index page, grep for country files | Links to F-F_International_Countries.zip, Developed_3_Factors | Used to locate [2], [3] |
| 4 | F-F_International_Countries.zip | 21 countries, value-weight USD and local returns, 1975 (or later) to 2025-12 | Used [3]; Malaysia skipped (only 94 contiguous months) |
| 5 | Developed_3_Factors_CSV.zip | Developed markets, USD, 1990-07 to 2026-10 | Used [2] |
| 6 | Shiller ie_data.xls (econ.yale.edu) | S&P composite 1871-2023, file last saved 2023 | Used as cross-check only [4] (monthly average prices flatter timing rules) |
| 7 | French description pages (f-f_factors, f-f_developed, int_country_port_formed) | Construction details, date ranges | Used [1]-[3] |
| 8 | Shiller data.htm | States prices are monthly averages of daily closes | Used [4] |
| 9 | WebSearch: Hurst Ooi Pedersen "A Century of Evidence on Trend-Following Investing" pdf | AQR page, Yale course copy (JPM layout), Scribd, trendfollowing.com | AQR aqrPDF link returned a 0-page PDF; used Yale-hosted JPM copy [5] (third-party copy); Scribd rejected |
| 10 | WebSearch (counter): moving average market timing international out-of-sample fails transaction costs | Zakamulin 2014 (Springer), Glabadanidis 2015, Abudy et al. 2024, mql5 copy | Used [8], [10] (abstracts via RePEc); mql5 copy rejected (forum host); Abudy et al. not opened (MA-distance rule, different question) |
| 11 | WebSearch: arXiv "two centuries of trend following" | arXiv 1404.3274, published J. Investment Strategies | Used [6] (arXiv full text) |
| 12 | AQR "Market Timing: Sin a Little" PDF (re-opened, also cited by run 20261213T0300) | Full text with JOIM header | Used [7] |
| 13 | WebSearch (counter): moving average timing versus static stock bond allocation same risk underperforms long sample | Metcalfe arXiv (investor behaviour, not rules), Faber Scribd copy, Fleming-Kirby-Ostdiek (volatility timing), Up.ac.za thesis | Rejected: none tests a rule against a risk-matched static mix; Scribd copy not allowed; thesis not peer-reviewed |
| 14 | WebSearch: Zakamulin "Market timing with moving averages" book, out-of-sample | Palgrave book page, Alpha Architect blog, Scribd copy | Led to search 15; blog and Scribd rejected; book not accessible |
| 15 | WebSearch (counter): Zakamulin "Revisiting the profitability of market timing with moving averages" | RePEc abstract, mql5 copy | Used [9] (RePEc abstract); copy rejected |
| 16 | City Research Online, Clare et al. 2016 accepted version | PDF link present | Not re-used (bears on multi-asset, already in run 20261213T0300) |
| 17 | Self-check counter search: see README "Self-check" | | |
