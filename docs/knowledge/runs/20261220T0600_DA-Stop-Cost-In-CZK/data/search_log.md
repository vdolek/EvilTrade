# Search log, run 20261220T0600_DA-Stop-Cost-In-CZK

All accessed 2026-12-20. "Used" = cited in Key findings or Analysis.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | app2.msci.com getLevelDataForGraph, World 990100 USD END_OF_MONTH from 1969 | error: "Calculation date cannot be earlier than 19970101" | rejected: no pre-1997 MSCI history from this endpoint; daily data start 2000-12-29 |
| 2 | app2.msci.com, ACWI 892400 and World 990100, NETR, DAILY, CZK and USD; ACWI CZK END_OF_MONTH | JSON, 6 776 daily levels each, 2000-12-29 to 2026-12-18 | used [2]: MSCI computes the CZK version itself |
| 3 | cnb.cz kurzy-devizoveho-trhu rok.txt, 1993 to 2026 | daily fixings, USD column found by header in each block; 8 563 days | used [3] |
| 4 | cnb.cz vyvoj_repo_historie.txt | 2W repo rate from 1995-12-08 (11.30 %) to 2026-11-06 (4.00 %) | used [4]; English URL returned HTML |
| 5 | Kenneth French daily factors and Developed 3 factors | US daily to 2026-10-30, Developed monthly to 2026-10 | used [5] |
| 6 | federalreserve.gov H.10 DEM/USD CSV; FRED DEXGEUS; Bundesbank BBEX3 | empty / 403 / no response | rejected: no long FX series for a pre-1993 "European investor" proxy; noted as limitation |
| 7 | search "Campbell Serfaty-de Medeiros Viceira Global Currency Hedging Journal of Finance pdf" | econpapers, DASH, NBER, Harvard scholar links | DASH, NBER, scholar.harvard.edu PDFs returned HTML / 403 / verification pages; econpapers abstract used [7] |
| 8 | search "Ranaldo Söderlind Safe haven currencies Review of Finance" | econpapers record | used [8] (abstract) |
| 9 | search "Kaminski Lo When do stop-loss rules stop losses" | econpapers, MIT DSpace | DSpace PDF behind human verification; econpapers abstract used [10] (counter-evidence: longer sampling frequencies) |
| 10 | search "CNB koruna depreciation March 2020 risk aversion ..." | CNB Bank Board situation report 26 March 2020 PDF; HNB (Croatia) hits | CNB PDF used [6]; HNB rejected (other currency); fxstreet / inter.capital rejected (not trusted) |
| 11 | search "Schmittmann Currency Hedging for International Portfolios IMF" | econpapers IMF WP 10/151 | used [13] (abstract, working paper) |
| 12 | **opposite answer:** "emerging market currencies depreciate equity sell-off correlation local investor unhedged foreign equity hedging study" | Cho et al. (Scribd copy), Asian UEP study, asset-manager notes (Acadian, WisdomTree, LSEG) | asset-manager notes rejected (vendor material); Scribd rejected (third-party copy); original located in #13 |
| 13 | search "Cho Choi Kim Kim Flight-to-quality and correlation between currency and stock returns" | econpapers JBF 62 (2016) | used [9] (abstract) |
| 14 | **opposite answer:** "stop-loss monitoring frequency daily versus monthly drawdown rule cost discrete monitoring gap risk paper" | Arratia and Dorador (QF 2019), Bonn CPPI thesis, Medium post, mql5 blog | Arratia-Dorador abstract used [12] (counter-evidence: stops can help); Medium / mql5 rejected (untrusted); thesis not needed |
| 15 | econpapers Broadie, Glasserman, Kou (1997) Mathematical Finance | abstract with the continuity correction 0.5826 σ √Δt | used [11] |
| 16 | **counter-evidence (self-check):** "Czech koruna safe haven or risk currency correlation with global equities CNB working paper risk-off depreciation" | CNB WP 2014/07 (econpapers), CNB Inflation Report box, finance.cz, fxstreet, ING notes | used [14], [15]; news and bank notes rejected (not trusted sources) |
