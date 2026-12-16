# Search log (run 20261216T0900_DA-Self-Run-Futures-Trend-Bot)

All on 2026-12-16 (Prague). "CE" marks a search aimed at the opposite answer (evidence for the target).

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | WebSearch: time series momentum gross leverage notional exposure trend following portfolio volatility target | TradingView scripts, one arXiv paper | Rejected: scripts are not trusted sources; pointed to AQR's TSMOM data set (used, #9) |
| 2 | WebSearch: time series momentum out-of-sample after 2010 performance decline trend following paper | Alpha Architect blog, arXiv 2607.01550 (short-term trend), Baltas-Kosowski, Huang et al. | Blogs rejected; Baltas-Kosowski and Huang et al. opened at repository / EconPapers (#13, #12); arXiv preprint on short-term trend not opened (other horizon) |
| 3 | WebSearch: "time series momentum and volatility scaling" Kim Tse Wald | EconPapers record, Alpha Architect, Quantpedia | EconPapers abstract opened (#11); blog summaries rejected |
| 4 | curl https://www.aqr.com/Insights/Datasets/Time-Series-Momentum-Factors-Monthly | 200, page with xlsx links | Used: link to data file |
| 5 | curl pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf | 200, JFE published version on author page | Used [1] (method, Table 1 vols) |
| 6 | curl spiral.imperial.ac.uk/.../SSRN-id2140091.pdf | 404 | Not accessible; repository record used instead (#13) |
| 7 | curl fairmodel.econ.yale.edu/ec439/hurst.pdf | 200, third-party copy of HOP 2017 | Used [7] for method text; Exhibit 1 is an image (numbers from reviewed run 20261215T0600) |
| 8 | curl AQR xlsx Time-Series-Momentum-Factors-Monthly.xlsx | 200, 1985-01 to 2026-05 | Used [2], input of own calculation |
| 9 | curl Kenneth French Developed_3_Factors_CSV.zip, F-F_Research_Data_Factors_CSV.zip | 200 | Used [3], equity excess returns and RF |
| 10 | curl cmegroup.com contract specs (MES, micro gold, micro futures overview, rulebook) | 403 | Not accessible (as in run 20261216T0300); MES size taken from that unreviewed run |
| 11 | curl econpapers Kim, Tse, Wald | 200 abstract | Used [4] |
| 12 | curl econpapers Huang, Li, Wang, Zhou | 200 abstract | Used [5] |
| 13 | curl spiral.imperial.ac.uk/handle/10044/1/41472 | 200 record with abstract | Used [6] |
| 14 | curl interactivebrokers.ie interest rates page | 200 | Used [11] |
| 15 | curl barclayhedge.com/insider/barclay-cta-index | 200, links to portal | Led to #16, #17 |
| 16 | curl portal.barclayhedge.com BTOP50 page | 200, 2022 to 2026 monthly | Used [9] (only 5 years shown) |
| 17 | curl portal.barclayhedge.com SG Prime Services Indices | 200, MTD/YTD only | Used [10] |
| 18 | curl portal.barclayhedge.com Barclay CTA Index / Systematic Traders history pages | 200 but empty body | Not accessible |
| 19 | curl wholesale.banking.societegenerale.com prime services indices | 950 bytes, no data | Not accessible |
| 20 | CE WebSearch: trend following managed futures outperformed stocks long run evidence higher return than equities | ThinkAdvisor, Cambridge Associates, PWL, FA-Mag, MSc thesis | Advisory and media pieces rejected; Cambridge Associates 2014 PDF opened (#23) as a reputable consultant's study; none showed trend beating equities in return over long periods |
| 21 | WebSearch: Baltas Kosowski demystifying time-series momentum | repository + CME copy | Repository abstract used; CME copy blocked (403 domain) |
| 22 | CE WebSearch: "Trends everywhere" Babu Levine Ooi Pedersen Stamelos JOIM | JOIM page, Scribd copy | JOIM page opened: login required -> not accessible; Scribd copy rejected (not an allowed host). Out-of-sample positive trend evidence on new markets is noted as a lead |
| 23 | curl Cambridge Associates "Befriend the Trend" 2014 PDF | 200 | Used [14] in Analysis only (secondary) |
| 24 | WebSearch: UCITS trend following prospectus "expected level of leverage" "sum of the notionals" | CSSF dashboards, law-firm notes, Winton monthly report | Winton report opened (#25); CSSF dashboards not opened (aggregate UCITS data, not trend-specific) |
| 25 | curl cdn.winton.com WTEG-Retail-Monthly-Report.pdf | 200, November 2026 | Used [8] (gross leverage of a live trend programme) |
| 26 | WebSearch + curl Eurex Micro-DAX spec page | 200 | Used [12]; Eurex micro factsheet PDF returned 503 |
| 27 | WebSearch + curl Eurex Euro-Bund spec page | 200 (first URL 404) | Used [13] |
| 28 | CE WebSearch: trend following without leverage returns comparable to equities unlevered managed futures study | MSc thesis, O'Reilly book chapter, Cambridge Associates, HOP copy | No study of an unlevered (≤1x) trend book beating equities found; thesis and book chapter rejected (not peer-reviewed / not opened) |
| 29 | CE (self-check) WebSearch: time series momentum strategy beats equity index after 2010 out-of-sample net returns futures 2025 study | core.ac.uk theses, Scribd copies, CXO summary of Struck and Cheng (2010-2018 OOS, weak), Reading accepted manuscript FINANA-D-21-00329 | Nothing showing TSMOM beating an equity index after 2010; theses, Scribd and CXO rejected (not allowed or secondary); the Reading manuscript not opened (lead for a later run). Conclusion unchanged |
