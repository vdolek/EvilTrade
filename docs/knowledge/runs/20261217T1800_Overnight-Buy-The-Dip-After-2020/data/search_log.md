# Search log, run 20261217T1800_Overnight-Buy-The-Dip-After-2020 (2026-12-17)

| # | Search or lookup | Result | Used / rejected, why |
|---|------------------|--------|----------------------|
| 1 | Repo: runs 20261216T0300 (reviewed), 20261216T0600 (reviewed), 20261217T1200 and T1500 (unreviewed), open-questions Q-126, DECISIONS U-22 | Earlier BLW reading (Table IX), data options, MES costs, €STR | Used as context; unreviewed claims marked |
| 2 | web: "overnight drift" Boyarchenko Larsen Whelan replication after 2020 | RePEc entries, arXiv 2507.04481, Substack | RePEc and arXiv opened (#3, #5); Substack rejected (blog) |
| 3 | web (counter-evidence): overnight drift disappeared after 2020 S&P 500 futures European open returns | Liberty Street Economics 2026-07-01 "The Disappearing Overnight Drift" | Used, key source [2], raw HTML read |
| 4 | web: Bondarenko Muravyev "Market return around the clock" | JFQA 2023, RePEc abstract, Alpha Architect | RePEc abstract used [4]; Alpha Architect rejected (secondary blog) |
| 5 | https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf | Full text, pdftotext | Used [1], Table IX and pp. 27-29 |
| 6 | https://libertystreeteconomics.newyorkfed.org/2026/07/the-disappearing-overnight-drift/ | Full text (curl + tag strip) | Used [2] |
| 7 | Free daily OHLC data for the pre-registered proxy test: stooq.com SPY CSV | Connection failed (HTTP 000) | Not available |
| 8 | Yahoo Finance chart API (query1, query2) for SPY | HTTP 429 "Too Many Requests"; terms of use not licence-clean anyway | Not available |
| 9 | Further attempt at several alternative free sources in one command (stooq.pl, Alpha Vantage demo key, Nasdaq API, Binance Vision) | Blocked by this session's safety policy before running | Not pursued (would need the user's approval; not worth it given [2]) |
| 10 | web: NightShares NSPY NIWM ETF liquidation SEC filing | SEC 497 (2023-07-14), Bloomberg, InvestmentNews, etf.com | SEC page: HTTP 403 (automated tool block); press rejected (not allowed as evidence). Fact used only as quoted in [2] |
| 11 | web: overnight returns S&P 500 futures 2021 2024 still positive anomaly persists | Liberty Street, arXiv 2507.04481, Alpha Architect, Advisor Perspectives | No new independent post-2020 evidence; blogs rejected |
| 12 | https://arxiv.org/pdf/2010.01727 (expected Bondarenko-Muravyev) | Turned out to be Knuteson "Strikingly suspicious overnight and intraday returns" | Rejected: wrong paper, not peer-reviewed, speculative |
| 13 | https://econpapers.repec.org/RePEc:cup:jfinqa:v:58:y:2023:i:3:p:939-967_1 | JFQA abstract | Used [4] |
| 14 | https://econpapers.repec.org/RePEc:fip:fednsr:87539 | SR917 abstract, revision Aug 2022, link to RFS 2023 | Used [3] |
| 15 | https://arxiv.org/abs/2507.04481 + PDF | Glasserman et al. 2025, stocks, news, sample 1996-2022 | Used [5] (competing explanation; no post-2022 data) |
| 16 | web: NYSE closing auction order imbalance historical data free download | NYSE TAQ Order Imbalances (paid), Databento NYSE Integrated, Mendeley replication set | NYSE and Databento pages used [7], [8]; Mendeley not opened (lead) |
| 17 | web (counter-evidence): "overnight" equity index futures returns 2022 2023 European open drift persists 2025 2026 | Only BLW material | No evidence that the drift persists after 2020 |
| 18 | https://databento.com/docs/schemas-and-data-formats/trades | `side` field = aggressor side | Used [6] |
| 19 | https://databento.com/datasets/nyse-integrated | History from May 1, 2018; includes imbalance | Used [7] |
| 20 | https://www.nyse.com/market-data/historical/taq-order-imbalances | Paid product, history from 14 May 2008 | Used [8] |
| 21 | https://www.interactivebrokers.ie/en/pricing/commissions-futures.php | E-micro USD 0.25 per contract (<= 1 000 a month) | Used [9] |
| 22 | web (self-check counter-evidence): "buy the dip" overnight E-mini order imbalance strategy out-of-sample 2021 2025 returns | Liberty Street, SR917, older stock-imbalance papers | Nothing new; no post-2020 evidence for the rule |
