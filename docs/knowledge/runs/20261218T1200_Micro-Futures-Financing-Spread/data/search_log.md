# Search log, run 20261218T1200_Micro-Futures-Financing-Spread

All lookups on 2026-12-18 (Europe/Prague). "Used" = cited in Key findings or the Analysis.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | WebSearch "equity index futures implied financing spread over SOFR S&P 500 2025" | CME articles 2025/2026, D. E. Shaw "Imbalance Sheet", Berkeley CDAR paper | Leads; numbers in the search summary not used (raw text only) |
| 2 | curl cmegroup.com/articles/2026/funding-the-us-equity-market-to-new-heights.html and two 2025 CME articles | JSON "This IP address is blocked" | Rejected: not accessible (lead) |
| 3 | WebFetch same CME 2026 article | HTTP 503 | Rejected: not accessible |
| 4 | curl deshaw.com/assets/articles/DESCO_Imbalance_Sheet_20250123.pdf | PDF, full text via pdftotext | Used [4] (industry study, low) |
| 5 | curl cdar.berkeley.edu/sites/default/files/futures_implied_rate_022021.pdf; /publications/implied-futures-financing-rate | connection failed / no file | Rejected: not accessible (lead) |
| 6 | curl nber.org w26773 PDF (both revisions) | 425-byte HTML (bot block) | Rejected: not accessible |
| 7 | WebSearch "Hazelkorn Moskowitz Vasudevan Beyond Basis Basics ..." (2 searches) | JF 2023 listing | Lead |
| 8 | econpapers.repec.org RePEc:bla:jfinan:v:78:y:2023:i:1:p:301-345 | Abstract | Used [5] (abstract only) |
| 9 | WebSearch "Eurex EURO STOXX 50 total return futures TRF spread level 2025 basis points" | Eurex TRF presentations, product page | Lead |
| 10 | curl eurex.com presentation-stoxx-total-return-futures.pdf (blob f8dce1...) | PDF dated November 2026, 32 pages | Used [3]; chart on p. 7 read from a rendered page image |
| 11 | Eurex TESX product page (ex-de and ex-en), quotes endpoints | Prices load by JavaScript; ex-en URL 404 | Rejected: no prices in raw HTML |
| 12 | Eurex "Total Return Futures conversion parameters" page (link found on a Eurex news page) | Daily files and full history zip | Used [1], [2] (primary data) |
| 13 | Yahoo Finance chart API ESH27.CME, MESH27.CME, ESM27.CME, ^GSPC 1-minute 5 days; SPY dividends; SR3Z26/SR3H27 | Data returned | Used for own calculation [7] (vendor data, own, low) |
| 14 | Yahoo FESX.EX | not found | Rejected; Europe measured from Eurex TRF data instead |
| 15 | NY Fed markets API SOFR last 5 | 4.18 % on 2026-12-16 | Used [9] |
| 16 | ECB data API EST.B.EU000A2X2A25.WT last 3 | 2.443 % on 2026-12-15 to 17 | Used [8]; matches Eurex FundingRate |
| 17 | **Counter-evidence:** WebSearch "EURO STOXX 50 futures implied repo negative below Euribor history dividend withholding tax" | Risk.net (paywalled news), next-finance, Eurex news | Risk.net / next-finance rejected (news / not allowed type); confirmed independently in Eurex data: TESX spreads were negative in 2020-2022 (Key finding #3) |
| 18 | **Counter-evidence:** WebSearch "implied financing equity index futures cheaper than ETF ... study" | CME cost-comparison pages (LIBOR era, vendor) | Rejected: CME blocked and vendor claim; noted as lead |
| 19 | curl ssga.com back-to-the-index-futures.pdf | HTML instead of PDF | Rejected: not accessible |
| 20 | WebSearch "van Binsbergen Diamond Grotteria Risk-free interest rates ..." ; econpapers JFE abstract | Abstract | Used [6] (abstract only) |
| 21 | **Counter-evidence (self-check):** WebSearch "S&P 500 futures trading below fair value negative implied financing spread 2025 2026" | D. E. Shaw again, CDAR, news on "below fair value" intraday | Nothing credible showing a negative US spread in 2024-2026; news items rejected (not allowed type) |
| 22 | Eurex news "Total-Return-Futures-Part-2" | JavaScript page, no article text | Rejected: not accessible |
