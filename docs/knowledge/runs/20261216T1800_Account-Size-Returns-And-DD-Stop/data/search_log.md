# Search log, run 20261216T1800_Account-Size-Returns-And-DD-Stop

All lookups on 2026-12-16 (Prague evening). "Used" = cited in Key findings.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | Repository: today's plan, runs 20261216T0300, T0600, T0900, T1200, T1500 (all `complete`, unreviewed); BENCHMARK.md "Return over time"; DECISIONS D1, D3, D6 | candidate ranges, granularity, trend 1x data, harness rules | used as inputs, marked unreviewed |
| 2 | Kenneth French data library: F-F_Research_Data_Factors_daily_CSV.zip, Developed_3_Factors_CSV.zip (raw CSV) | daily US 1926-07 to 2026-10; developed monthly 1990-07 to 2026-10 | used [3] (own drawdown calculation) |
| 3 | AQR Time-Series-Momentum-Factors-Monthly.xlsx (raw file) | TSMOM factors to 2026-05 | used [10] |
| 4 | MSCI index level service, ACWI 892400 NETR EUR end of month; ECB EXR M.CZK.EUR | ACWI 2000-12 to 2026-11; CZK/EUR monthly averages | used [4], [11] |
| 5 | https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php (raw HTML, text extracted with own script) | EUR 2.074 % above 10 000; NAV below USD 100 000 proportional; first USD 10 000 no interest; CZK above 250 000 1.834 % | used [1]; note: run 20261216T0900 (unreviewed) quoted 1.917 % for EUR on the same day, the page showed 2.074 % at this run's access |
| 6 | https://www.cnb.cz/.../denni_kurz.txt | 16.12.2026 EUR 24,520, USD 22,904 | used [2] |
| 7 | https://www.stoxx.com/document/Indices/Current/HistoricalData/h_3msx5e.txt | SX5E 15.12.2026 6008.30; file holds only 2026-09-16 onward | used for contract value only; too short for volatility (EURO STOXX 50 volatility 18 % stays an assumption) |
| 8 | Search "Magdon-Ismail ... maximum drawdown of a Brownian motion pdf"; work.caltech.edu and cs.rpi.edu PDFs | PDFs not served (HTML / proxy error); Cambridge article page opened | used [9] (abstract only) |
| 9 | Search "Kaminski Lo When do stop-loss rules stop losses" (opposite answer: stops that add value) | MIT DSpace PDF behind a bot check (not accessed, not bypassed); EconPapers journal abstract; IDEAS working-paper abstract | used [6], [7] (abstract only) |
| 10 | Search "Lo Remorov stop-loss strategies serial correlation regime switching transaction costs" | econbiz behind a bot check; ScienceDirect not tried (paywall); MIT DSpace thesis record of Remorov (2016) with abstract | used [8] (thesis abstract) |
| 11 | Search "CME equity index futures fair value"; cmegroup.com/trading/equity-index/fairvalue.html | 403 via curl, 503 via fetch tool | rejected (not accessible) |
| 12 | https://www.m-x.ca/f_publications_en/guide_to_sxf_roll_en.pdf (Montreal Exchange) | fair value = interest minus dividends; futures plus cash equals the basket | used [5] (primary-old, 2019) |
| 13 | Counter-evidence search "drawdown-based stop rule equity index improves long-term return ... re-entry" | Thomakos 2018 (Investment Management and Financial Innovations) claims stop-loss rules can beat buy and hold; arXiv 1403.8125 (drawdown-ranked momentum, stock selection) | Thomakos PDF did not download (not accessible; journal quality unclear); arXiv paper is stock selection, not a stop rule: rejected |
| 14 | Self-check counter-search (see README Self-check) | see there | see there |
| 14 | Self-check counter-search "frequency of 20% drawdowns stock market how often bear market ... probability within years" | snippets: S&P Dow Jones Indices "bear markets ... on average, every 56 months" since 1932; Ned Davis 25 bear markets since 1928; Vanguard 12 global bear markets since 1980 | not opened, so not cited (search snippets, secondary or blogs); direction consistent with the own result (a 20 % fall from a peak every 4 to 5 years makes a hit within 5 years likely); does not refute hypothesis 2 |
