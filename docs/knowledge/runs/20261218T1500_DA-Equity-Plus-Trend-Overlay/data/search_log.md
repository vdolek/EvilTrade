# Search log, run 20261218T1500_DA-Equity-Plus-Trend-Overlay (2026-12-18)

| # | Query or URL | Result | Used / rejected and why |
|---|--------------|--------|-------------------------|
| 1 | `futures_data.py fetch ~/.cache/eviltrade` (17 free series of run 20261218T0900) | all files downloaded 14:03 to 14:05 UTC, sha256 in the manifest printed by the tool | used: inputs of the own test (raw data not committed) |
| 2 | WebSearch "You can't always trend when you want" Babu Levine Ooi Pedersen Stamelos JPM | only Threadreader and Scribd copies | rejected: no primary copy (lead not accessed, as in run 20261217T0600) |
| 3 | WebSearch trend following number of markets diversification Sharpe few assets | Graham Capital research note, Macquarie/Winton page, arXiv essays, Advisor Perspectives | Graham note used (industry study, low); Macquarie page rejected (marketing summary of Winton); arXiv essays not about market count |
| 4 | WebSearch Eurex Micro Bund / CME Micro 10-Year Yield specs | Eurex micro page, Euronext mini Bund spec, Eurex Bund spec | Euronext MBUN and Eurex micro page used (primary); CME page: curl blocked ("IP address is blocked"), lead not accessed |
| 5 | WebSearch trend following managed futures 2022–2024 CTA losses (opposite-direction context) | Hedgeweek, BarclayHedge press, Nasdaq, Business Insider | rejected as evidence (press); led to the BarclayHedge BTOP50 official page (#9 below) |
| 6 | curl AQR JPM-Fall-2017.pdf (Hurst, Ooi, Pedersen) | full text PDF, 16 pages | used (peer-reviewed, authors' firm copy of the published article) |
| 7 | curl grahamcapital.com Market-Diversification 2017 PDF | full text, 4 pages | used (industry study, low) |
| 8 | curl Eurex micro factsheet PDF | 242-byte HTML redirect | rejected (not accessible); used the Eurex micro product page instead |
| 9 | curl BarclayHedge BTOP50 index page | monthly table 2022 to 2026 | used (index data, net of fees, as a description of the live CTA record only) |
| 10 | curl pages.stern.nyu.edu TimeSeriesMomentum.pdf | full text | used for the method locator (40 % position volatility) |
| 11 | WebSearch "Trends Everywhere" ... abstract (search for the pro-trend side) | no relevant hit | rejected |
| 12 | WebSearch "time series momentum overlay equity portfolio improves return after 2010 out-of-sample" (**search for the opposite answer**) | core.ac.uk working papers, arXiv 2611.15646, Alpha Architect blogs, Scribd copies | arXiv 2611.15646 abstract opened: model comparison, not an overlay test, rejected; blogs and Scribd rejected (not allowed); no peer-reviewed post-2010 overlay test found |
| 13 | curl econpapers Huang, Li, Wang, Zhou (JFE 2020) | abstract | used (abstract only, counter-evidence to TSMOM) |
| 14 | curl SSRN 3386035 | Cloudflare challenge | rejected (not accessible) |
| 15 | curl joim.com/trends-everywhere | title page, login wall | used only to confirm journal, volume and issue |
| 16 | curl aqr.com Insights Trends-Everywhere | abstract text on the authors' firm page | used (abstract only; pro-trend out-of-sample evidence) |
| 17 | WebSearch managed futures strong 2025 2026 returns small account micro futures (**self-check counter-search**, pro-target) | 247wallst, Dividend.com, WisdomTree blog, Institutional Investor, Cision | rejected (press and promotional); none addresses few-market or retail-size trend books; noted that the 2025–2026 CTA gains are reported as concentrated in energy futures (WisdomTree, issuer commentary, not used as evidence) |
| 18 | Self-check re-fetch of #6, #9 and the Euronext spec | see README Self-check | used |
