# Search log (run 20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral), 2026-12-17

| # | Query / URL | Result | Used? |
|---|-------------|--------|-------|
| 1 | curl IBKR IE pricing-interest-rates.php | full rates table and calculation text | used [1] |
| 2 | curl interactivebrokers.com margin-futures-fops.php, margin-stocks.php | generic page, no table (JS) | rejected (no data) |
| 3 | curl interactivebrokers.ie margin.php, margin-rates.php | margin overview; EUR debit tiers (BM + 1.5 % up to 90 000) | context only |
| 4 | WebSearch "IBKR excess funds sweep securities segment commodities segment futures margin transfer" | pointers to IBKB cash-sweep pages | led to #7 |
| 5 | WebSearch "Interactive Brokers can stocks be used as collateral for futures margin ..." | IBKR webinar notes, margin interest page | used [8] |
| 6 | WebSearch "Xtrackers II EUR Overnight Rate Swap UCITS ETF 1C XEON factsheet TER" | third-party sites (HL, TradingView, Investing) | rejected (not primary); led to Deutsche Börse page |
| 7 | curl ibkb node/1851 (JS shell), IBKR FAQ cash-sweeps, day-1 call, IBLLC commodities considerations | FAQ texts | used [4], [5], [6] |
| 8 | WebSearch (counter) "ibkb ... commodities segment margin deficiency transfer from securities segment creates debit balance loan" | no source describing a loan against securities to fund futures; segment no-netting text | supports #1; no counter-evidence found |
| 9 | curl IBKR IE margin-futures-fops.php (raw and rendered) | Margin Financing Charge text; table JS-only | used [2] |
| 10 | WebSearch "Eurex Micro-EURO STOXX 50 FSXE initial margin requirement EUR" | TradeStation (launch-era), Eurex factsheet without margin | rejected (dated, not primary) |
| 11 | WebSearch "... FSXE margin requirement IBKR 2026 ..." (extended) | IBKR margin table URLs, broker pages (Tradovate, NinjaTrader) | broker pages rejected; IBKR table opened, used [3] |
| 12 | ECB data API €STR (last 3 and since 2021) | 2.443 % on 14-16 Dec 2026; series for tracking calc | used [11] |
| 13 | DWS etf.dws.com product pages (two URLs, rendered) | "You entered a wrong address" | not accessible |
| 14 | Deutsche Börse XEON page (rendered with Playwright) | TER, benchmark, AUM, XLM, spread | used [9] |
| 15 | WebSearch "Amundi EUR Overnight Return UCITS ETF Acc factsheet ongoing charges ISIN" | third-party (easybank) only | rejected; Amundi KID opened directly, used [10] |
| 16 | stooq XEON.DE CSV | not reachable | not accessible |
| 17 | Yahoo chart API XEON.DE 5y | daily closes | used as data input only [13] |
| 18 | zakonyprolidi 586/1992 v157 | § 4(1)(u), § 10(1)(b), § 10(4) | used [12] |
| 19 | WebSearch (counter) "Interactive Brokers Ireland futures margin stocks ETF collateral not eligible commodities segment only cash" | IBIE margin risk disclosure (Lynx copy), custody pages; nothing IBIE-specific on segments | rejected Lynx copy (IBKR original form 4750 opened instead) |
| 20 | WebSearch (counter) "money market ETF overnight rate swap risks counterparty swap fee tracking difference XEON 2022 negative" | iShares overnight swap ETF factsheets: counterparty and swap-tracking risk warnings | noted as limitation; not opened as evidence |
| 21 | WebSearch "Interactive Brokers Ireland Limited customer agreement pdf margin security interest futures" | Lynx-hosted copies, Law Insider (IB US) | rejected; IBKR-hosted form 4750 fetched, used [7] |
| 22 | WebSearch (counter, extended) "IBIE account single segment futures securities no commodities segment ... excess funds sweep not available" | only IB LLC two-segment texts, a forum thread | rejected forum; no IBIE-specific answer (limitation, Inbox question) |
| 23 | Self-check re-fetch of [1], [3], [4] | quotes match archive | — |
