# Search log (run 20261215T1200)

| # | Search / lookup | Result | Used / rejected, why |
|---|-----------------|--------|----------------------|
| 1 | curl IBKR IE commissions-futures-europe.php | 200, futures tables Europe + US | used [1] |
| 2 | curl IBKR IE commissions-options.php | 200 | used [2] |
| 3 | curl IBKR IE market-data-pricing.php | 200 | used [3] |
| 4 | WebSearch "Interactive Brokers Ireland trading permissions futures options knowledge experience ... appropriateness" | IBKR KB MiFID page (JS only), brokerchooser (affiliate), forum | KB page empty via curl; affiliate and forum rejected (PROTOCOL 4.1) |
| 5 | curl ibkb node/3783, IBKR CEDX page, IBKR campus TWS doc | KB empty shell; CEDX page general; campus 403 | not used |
| 6 | WebSearch "Interactive Brokers Ireland cryptocurrency trading EEA retail commission 0.18% minimum" | crypto news sites (secondary) | rejected as evidence; led to official page [4] |
| 7 | WebSearch "Saxo Bank Czech futures commission listed options ..." | Saxo official pages | led to [8], [9] |
| 8 | WebSearch "Kraken Pro fee schedule ... EU API trading terms automated" | Kraken official fee/support pages | led to [10] |
| 9 | curl batch: IBKR crypto commissions (200, used [4]); IBKR crypto trading page (404); Saxo CZ futures (table is JS, empty) and options (200, used [9]); kraken.com/features/fee-schedule (consumer fees only); kraken.com/legal/eu/terms (404); coinmate.io/fees (JS shell); bitstamp fee schedule (empty); etoro fees (200, used [13]); api-portal.etoro.com (200, used [14]) | mixed | as noted |
| 10 | Playwright render of Saxo CZ futures page | 3 EUR/USD per contract Classic | used [8] |
| 11 | Playwright render of kraken.com/features/fee-schedule | only links to Pro fees | rejected (no Pro table) |
| 12 | curl kraken.com/pro/fees, legal/api-terms (404), legal/eu (404), bitvavo fees (403), coinmate apiary (403), coinbase advanced fees (403), Kraken minimums article (200) | | used [10], [12]; Bitvavo, Coinbase, Coinmate API not accessible (leads) |
| 13 | WebSearch "Kraken terms of service API automated trading ... Payward Europe" (counter-evidence: terms that forbid bots) | EEA terms URL | led to [11]; found a literal anti-automation clause |
| 14 | WebSearch "ESMA algorithmic trading retail clients API brokers supervisory briefing 2026 ..." (counter-evidence: restrictions on retail API trading) | ESMA briefing 26 Feb 2026, law-firm summaries | not reopened: the briefing binds investment firms (D4 already records its definition, run 20261212T0300); law-firm summaries are secondary; no rule found that bars a retail client from API trading on own account |
| 15 | WebSearch "eToro public API trading EU users ETF real asset or CFD ..." | press releases, news | rejected (secondary); used official API portal [14] |
| 16 | curl api-portal.etoro.com market-orders.md, rate-limits.md | 200 | used [14] |
| 17 | curl Kraken EEA terms (eea-terms) | 200, 444 kB text, Last updated December 2, 2026 | used [11] |
| 18 | CNB daily fixing denni_kurz.txt | 14.12.2026 EUR 24.510, USD 22.789 | used [16] |
| 19 | WebSearch "Interactive Brokers zerohash crypto FAQ EEA order types API TWS ..." | IBKR docs | led to [5] |
| 20 | WebSearch "cheaper than Interactive Brokers futures broker Europe retail API micro futures commission EU regulated" (counter-evidence: a venue cheaper than IBKR) | barchart, benzinga, goodmoneyguide, dailyforex (affiliate/sponsored), forums; US FCMs (NinjaTrader, Plus500 Futures) | all rejected as evidence (affiliate or forum); the cheaper offers found are US FCMs without EU investor protection and not checked for Czech residents; no EU-regulated broker cheaper than IBKR found |
| 21 | curl IBKR IE ib-api.php, research-news-marketdata.php | 200 | used [6]; snapshot page context only |
| 22 | WebSearch "interactivebrokers.com docs tws-api pacing limitations 50 messages per second"; curl introduction.md (page not found), ibkrcampus .md (403) | | not accessible; lead only (pacing far above the frequencies in scope) |
| 23 | WebSearch "Interactive Brokers PRIIPs KID futures options EEA retail ..." | IBKR KB, Schwab, E*TRADE pages | Playwright render of IBKR KB used [7]; Schwab/E*TRADE are other brokers' pages, context only |
| 24 | Yahoo chart API ^GDAXI and SPY (15 Dec 2026) | 25188.45; 697.43 | used only for contract-size arithmetic (own, low); not a trusted source for any claim |
| 25 | WebSearch "Eurex Micro-DAX Options contract specifications ..."; curl Eurex page | 200 | used [15] |
| 26 | WebSearch "support.kraken.com API trading bots allowed third-party trading bot policy API key" (self-check counter-search on the Kraken finding) | Kraken support article | used [17]: Kraken support says bots may place orders; conflicts with [11] |
| 27 | Self-check re-fetch of [4], [3], [8] (rendered) | strings present verbatim | see README Self-check |
| 28 | stooq.com quote CSV | empty response | not used |
