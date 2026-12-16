# Search log (run 20261216T0600)

| # | Query or URL | Result | Used / rejected, why |
|---|---|---|---|
| 1 | raw GitHub binance/binance-public-data README.md, LICENSE, LICENSE.md, TERMS_AND_CONDITIONS.md | README and terms opened; LICENSE files 404 (README says repo code is MIT) | used [1] [2] |
| 2 | S3 listing of data.binance.vision BTCUSDT 1m monthly | 112 zip files 2017-08 to 2026-11 | used [3] |
| 3 | download BTCUSDT-1m-2023-03 and 2026-11 with CHECKSUM | checksums OK; own gap check | used (own, row 4) |
| 4 | search "Kraken downloadable historical OHLCVT data support article" | Kraken support + developer docs; third-party blogs (Concretum, GitHub) | used official [4] [5]; rejected blogs (not allowed as evidence) |
| 5 | search "Interactive Brokers TWS API historical data limitations expired futures pacing" | deprecated GitHub page, campus pages, MultiCharts, groups.io | used IBKR deprecated page [8]; campus page content not rendered (JS nav only, tried curl, .md, llms.txt, Playwright, WebFetch 403); forums rejected |
| 6 | search "Databento pricing historical data CME pay as you go free credit" | pricing page, reviews | used [9] (rendered with Playwright); reviews rejected (affiliate/secondary) |
| 7 | databento.com/llms.txt, /terms | 404 | rejected |
| 8 | search "Dukascopy historical data feed terms of use personal non-commercial redistribution" | Dukascopy terms (Swiss, Europe), GitHub issues | used Swiss terms [7] (rendered); GitHub issues rejected |
| 9 | search "Deutsche Börse Data Shop historical intraday Eurex futures price" | MDDA price lists (real-time, not historical), product sheet, Data Shop | Data Shop not accessible (connection timeout twice); price lists not relevant to historical files; lead not accessed |
| 10 | search "Cong Li Tang Yang Crypto Wash Trading Management Science" | NBER, INFORMS, Reading accepted version | used accepted version [17] (full text) |
| 11 | eurex.com historical data page | generic navigation text only | rejected (no content on historical products or prices) |
| 12 | Kenneth French data library page | full page | used [16] |
| 13 | search "datashop.deutsche-boerse.com Eurex tick data futures historical price" | brochures, product sheets, no prices | rejected (no prices); lead not accessed |
| 14 | search "CME DataMine historical data pricing time and sales futures cost" | catalog, Scribd copies of old price guide, news on 2027 real-time fees | catalog used [15] (no prices without sign-in); Scribd copies rejected (third-party, undated) |
| 15 | search "Databento terms of service historical data license internal use redistribution" | user agreement, blog | used [11]; blog [12] read (vendor statement about licensing, not used for a KF row) |
| 16 | search "Kenneth French data library terms of use" | aggregators, CASRAI claim of CC-BY | rejected aggregators; official page [16] says no redistribution (contradicts CASRAI claim) |
| 17 | **counter-evidence** search "free intraday futures historical data academic individual license ES 1-minute free download exchange" | FirstRate, Portara, MarketParquet, Barchart, blogs | no free licence-clean long intraday futures source found; vendor pages used for their own prices [13] [14] |
| 18 | search "AQR data sets terms of use Time Series Momentum" | AQR library page says terms are in a tab of each spreadsheet | not opened (xlsx terms tab); lead for later |
| 19 | search "Kraken terms of service market data use license restrictions" | Kraken global and EEA terms, Kraken Securities agreement | used EEA terms PDF [6] cl. 11.5 |
| 20 | FirstRate ES page, futures list, licence | ES 1-min from 2008, USD 199.95; licence | used [13]; no Eurex index futures found in their futures list (not searched exhaustively) |
| 21 | Databento dataset pages XEUR.EOBI and GLBX.MDP3 | start dates | used [10] |
| 22 | ECB EXR API USD and CZK | 2026-12-15 rates | used [18] for USD/CZK = 22.82 (own calc) |
| 23 | tools/benchmark.py --grid with fixed yearly data cost 0 and 761 CZK | `data/data_cost_grid.txt` | used (own) |
| 24 | **counter-evidence** search "Eurex historical data free academic research access individuals EURO STOXX 50 futures intraday" | Portara, Barchart (2 years daily free), no Eurex free programme | used Portara [14] for price; Barchart rejected (terms not read, daily only 2 years) |
| 25 | Portara DSX intraday, daily and licence pages | prices and licence | used [14] |
| 26 | self-check re-open: Binance terms cl. 3.1, 4.1, 4.2; Dukascopy terms; Databento dataset start dates | all unchanged | see README Self-check |
