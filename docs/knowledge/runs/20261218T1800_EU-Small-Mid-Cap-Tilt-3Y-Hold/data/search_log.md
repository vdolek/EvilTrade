# Search log, run 20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold

All accessed 2026-12-18 (Europe/Prague evening). "Used" = cited in Sources.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | Ken French ftp: Europe_6_Portfolios_ME_BE-ME, _ME_OP, _ME_Prior_12_2, Europe_3_Factors, Developed_3_Factors (CSV zips) | HTTP 200, data to 2026-10 (Bloomberg 202610 database) | used [1]; raw files not committed, checksums in inputs.sha256 |
| 2 | Ken French data_library.html, Data_Library/six_portfolios_developed.html and six_portfolios_momentum_developed.html | construction text (bottom 10 % = small) | used [2]; six_portfolios_europe.html and six_portfolios_profitability_europe.html guessed URLs returned 404 |
| 3 | search: Jacobs Müller "Anomalies across the globe" JFE | econpapers record, HU Berlin PDF (Oct 2018 accepted version) | used [3] (counter-evidence: no post-publication decline outside the US) |
| 4 | search: Novy-Marx Velikov taxonomy trading costs pdf | author PDF (Aug 2015) | used [4] (turnover and costs of value, profitability, momentum) |
| 5 | search: SPDR MSCI Europe Small Cap Value Weighted UCITS ETF factsheet | SSGA PRIIPs past-performance file and factsheet (30 Sep 2026 data) | used [5], [6]; finanzen.net and TradingView snapshots rejected (third-party, not primary) |
| 6 | search (opposite answer): "European small cap value premium outperformance since 2010 evidence after costs" | blogs (investmentmoats, financialexpertclass, freenance), WisdomTree and Danske marketing, Kroll summary | all rejected: blogs or vendor marketing (PROTOCOL 4.1); none gave a primary post-2010 net record better than the own test |
| 7 | search: bid-ask spread European small caps ESMA | no ESMA small-cap spread statistics; Euronext market-quality reports 2014-2017; Deutsche Börse glossary | rejected: no usable per-size figure; Euronext reports older than 12 months and venue-specific (lead for later) |
| 8 | search: Ken French international "top 90%" | description pages | used via #2 |
| 9 | search (opposite answer): momentum transaction costs Europe small caps long-only net | Springer (German momentum), Aston/EFM 2007 (UK), CEPR DP10804, Lancaster 2023 (Bašić et al.), AQR live momentum funds (via blogs) | Lancaster PDF: connection reset twice (not accessible); others not opened (time); blog summaries rejected |
| 10 | search: Fama French 2012 JFE pdf | copy on johnhcochrane.com (publisher layout with JFE footer) | used [7] as third-party copy (publisher version paywalled) |
| 11 | https://www.interactivebrokers.ie/en/pricing/commissions-stocks-europe.php | Tiered 0.05 %, min EUR 1.25, max EUR 29 (Germany, France, UK 0.05 %) | used [8] |
| 12 | search: Frazzini Israel Moskowitz Trading Costs pdf | SSRN abstract (2018, not opened), NBER conference draft 2012 | used [9] (2012 draft, working paper); aqr.com URL returned HTML, not the PDF |
| 13 | search: quoted spread by market cap European SDAX basis points | SEC small-cap liquidity (US), Euronext reports | rejected: US-only or old |
| 14 | https://fred.stlouisfed.org/graph/fredgraph.csv?id=DEXUSEU | EUR/USD daily to 2026-12-11 | used [10] |
| 15 | https://www.zakonyprolidi.cz/cs/1992-586 | ITA consolidated version 01.08.2026 to 31.12.2026 (verze 157), § 4(1)(u) 3-year time test | used [11] |
| 16 | https://www.gov.uk/tax-buy-shares | 0.5 % SDRT on electronic purchases | used [12] |
| 17 | search (counter-evidence, self-check): European small cap momentum 2015-2025 decline crowding | MSCI blog on US momentum crowding (2018), arXiv 2512.11913 preprint | rejected: US / not Europe small caps; nothing that contradicts the own test's V4 numbers |
| 18 | self-check re-downloads: PRIIPs file, Jacobs-Müller PDF, French momentum CSV (checksum), Fama-French 2012 Table 1 | identical | see README Self-check |
