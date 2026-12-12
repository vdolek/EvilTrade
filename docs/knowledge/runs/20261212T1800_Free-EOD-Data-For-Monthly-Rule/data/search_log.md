# Search log (run 20261212T1800)

All on 2026-12-12 (Europe/Prague, about 18:05 to 18:40). "Used" = cited in the README;
"rejected" = not cited, with the reason. Raw pages and PDFs were read with curl, pdftotext and
plain text extraction; search-engine summaries were used only to find URLs.

| # | Search or lookup | Result | Decision |
|---|------------------|--------|----------|
| 1 | Web: "Deutsche Börse market data policy end-of-day data non-display use fee delayed data" | MDDA price lists 16_0 / 16_1, trade press (WatersTechnology), BSE Sofia, Börse Stuttgart | price list 16_1 opened [6]; trade press rejected (secondary, not needed) |
| 2 | Web: "ECB data portal reuse policy statistics free of charge source acknowledged" | ECB usage policy (all languages), BNR copy | EN page opened [8] |
| 3 | Web: "Interactive Brokers TWS API historical data market data subscription required historical bars" | IBKR docs (market-data limitations, historical data, campus) | docs opened in .md form [12], [13], [14]; campus articles rejected (marketing/education, docs suffice) |
| 4 | Web: "MSCI website terms of use index data personal non-commercial use not redistribute" | msci.com/legal/index-terms, index-terms, accept-terms pages | opened: all msci.com pages return a reCAPTCHA page from the container; **not accessible** (lead only). An automated browser attempt was blocked by the session's safety rules and not pursued |
| 5 | MDDA Price List 16_1 PDF (valid 1 Aug 2026) | full text | used [6] |
| 6 | Web: "General Terms and Conditions to the Market Data Dissemination Agreement" Deutsche Börse pdf | GTC 9_5 to 10_1, Non-Display GTC 4_7 | GTC 10_1 opened [5] |
| 7 | Web: "live.deutsche-boerse.com terms of use price history download private use" | disclaimer page, Marketplace GTC, stockanalysis.com | disclaimer opened [7]; stockanalysis rejected (aggregator); Marketplace GTC not needed (paid product) |
| 8 | Web: "Vanguard UK ETF VWCE IE00BK5BQT80 NAV price history download terms of use" | TradingView, stockanalysis, marketscreener | all rejected (aggregators); Vanguard sources found by #11 and the factsheet URL of run 20261210T1500 |
| 9 | Web (Czech): "ČNB kurzy devizového trhu podmínky užití dat" | ČNB pages | cnb.cz not reachable from the container (tunnel closed, 3 attempts, same as run 20261212T1500); **not accessible** |
| 10 | ČNB daily.txt and year.txt rate files | no response | not accessible |
| 11 | Web: "vanguard.co.uk website terms and conditions personal use content reproduce price data" | vanguard.co.uk professional and fund-directory terms, other Vanguard regions | UK pages opened [9]; non-UK Vanguard terms rejected (other jurisdictions) |
| 12 | Web: "FTSE Russell LSEG website terms of use index values data personal non-commercial use" | LSEG website terms, LSEG ESG terms, FTSE information-provider terms | LSEG website terms opened [11]; FTSE-specific terms URL tried (lseg.com/en/ftse-russell/legal/website-terms-use): 404; ESG terms rejected (other data) |
| 13 | Web: Ince and Porter (2006) Datastream | RePEc / EconPapers | IDEAS page opened [17] (abstract only) |
| 14 | Web (counter-evidence on free-data quality): "peer-reviewed study discrepancies between financial databases price data errors backtest results differ CRSP Compustat Yahoo" | Flanegin et al. (JABR), Rosenberg & Houglet, Courtenay & Keller, Korean DB study, review article | Flanegin et al. opened [18] (abstract); others rejected: individual-stock databases with corporate actions, not relevant to one accumulating ETF or one index |
| 15 | Vanguard VWCE factsheet PDF (URL from run 20261210T1500) | full text, 31 Oct 2026 | used [10] (inception date) |
| 16 | Trading 212 API Terms PDF and OpenAPI bundle (URLs from runs 20261211T1200, 20261212T1200) | full text; 22 operations, version v0 | used [15], [16] |
| 17 | Web (opposite answer: licence fees for automated use): "exchange market data policy non-display use of delayed data fee applies algorithmic trading end of day licence" | NSE, PSE, ICE, Euronext Athens, WatersTechnology on CME EOD licensing | rejected as evidence for Xetra (other exchanges); noted in Analysis as the general risk that some exchanges (CME) license end-of-day data; Deutsche Börse's own terms decide for Xetra |
| 18 | Web: "ESMA guidelines market data reasonable commercial basis delayed data free of charge 15 minutes MiFIR Article 13" | ESMA ISR Art. 13, FIN-FSA copy of guidelines, Council docs, law-firm notes | ESMA ISR opened [1]; guidelines copy rejected (third-party host; law text suffices); law-firm notes rejected |
| 19 | EUR-Lex HTML for Delegated Regulation (EU) 2025/1156 and MiFIR consolidated | empty responses from eur-lex.europa.eu | retried via publications.europa.eu content negotiation (xhtml): full OJ text of DR 2025/1156 [2] |
| 20 | Web: "Deutsche Börse Xetra free delayed market data 15 minutes MiFIR Article 13 download file delayed post-trade" | MD+S "Delayed data" page, Börse Stuttgart, Nasdaq, Cboe | MD+S page opened [3]; others rejected (other venues) |
| 21 | mfs.deutsche-boerse.com/DETR-posttrade (file service page, its app.js, the listing /api/DETR-posttrade) | terms of use on the page; listing: "DaysToKeepOnWebpage":"1", 1 322 files incl. daily file for 2026-12-11 | used [4] |
| 22 | Download DETR-posttrade-daily-2026-12-11.json.gz (17.7 MB gz, 187 MB JSON) and extraction of IE00BK5BQT80 trades (`vwce_close_check.py`, output `vwce_close_check.txt`) | 2 606 VWCE trades | used as own calculation (row 6); raw file not stored (licence; size) |
| 23 | ECB data API EXR D.CZK.EUR.SP00.A from 2026-11-25 | daily CZK/EUR reference rates to 2026-12-11 | used [8b] |
| 24 | Web (opposite answer, after first draft): "Xetra end-of-day closing prices licence fee private investor automated trading program use of delayed data requires licence" | Deutsche Börse marketing pages, 2009 press release on paid real-time order book | no evidence that a private, non-commercial user needs a licence for delayed or end-of-day Xetra data; rejected (marketing, 2009) |
| 25 | `tools/benchmark.py --grid` with fixed yearly cost 0 and 4 772 CZK (`data_cost_grid.sh`) | see `data_cost_grid.txt` | used (row 14) |
| 26 | Self-check counter-evidence search: "Deutsche Börse delayed data terms of use \"non-commercial\" private use automated trading prohibited MiFID delayed file service" | Non-Display GTC 3_5 to 5_1, UBS legal page | Non-Display GTC 5_1 opened [19]: non-display is defined on Real-time Data (< 15 minutes); the delayed or after-midnight non-display uses it names (s. 18.1, 22.1) concern TAIFEX and BMV information, not Xetra. UBS page rejected (third-party reproduction). The finding survives |
