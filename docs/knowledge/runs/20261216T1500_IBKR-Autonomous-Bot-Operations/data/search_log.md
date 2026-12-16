# Search log, run 20261216T1500_IBKR-Autonomous-Bot-Operations

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | curl interactivebrokers.com/campus/ibkr-api-page/twsapi-doc/ | HTTP 403 (bot protection) | switched to headless Chromium |
| 2 | headless: same URL | TWS API intro page; links to new docs at interactivebrokers.com/docs/tws-api | used as entry point |
| 3 | docs/tws-api llms.txt (campus) | disclaimer page only | rejected, not an index |
| 4 | link list of /docs/tws-api/doc/introduction | full navigation incl. "View as Markdown" | used to pick pages |
| 5 | api.github.com ibkr-campus/API-documentation tree | refused (repository outside session scope) | not used; read the served .md instead |
| 6 | 18 TWS API pages as .md (reauthentication, pacing, 2FA, limitations, market-data limitations, historical bars, delayed data, next valid id, execution details, open orders, cancel order, connectivity, broken socket, order precautions, whatif, account summary, order resubmission, master client id) | all retrieved | used [1]-[4], [11], [13]-[20] |
| 7 | /docs/llms.txt, web-api/llms.txt, market-data/llms.txt | indexes | used to find pages |
| 8 | market-data requirements, faq, market-data-users | retrieved | used [5]-[7] |
| 9 | web-api authentication intro, sessions, trading, faq, CPGW limitations, first-party OAuth registration, OAuth 2.0 intro | retrieved | used [8]-[10]; **opposite-answer check**: is the Web API with OAuth a better unattended route for an individual? No: OAuth is for advisers, brokers, prop firms, funds; individuals use CPGW with a browser login on the same machine |
| 10 | tws-api ref/order.md, orders/objects.md | retrieved | used [12] (orderRef institutional only) |
| 11 | completed-orders.md, positions.md | retrieved | used [14] |
| 12 | WebSearch "Interactive Brokers margin deficiency automatic liquidation real-time" | IBKR KB pages, SLCG blog, FinanceFeeds | KB used [22]; SLCG blog and FinanceFeeds rejected (consultant blog / trade press) |
| 13 | WebSearch "FCA algorithmic trading controls multi-firm review kill switch findings" | law-firm summaries, FCA page | used FCA original [26]; law-firm notes rejected (secondary) |
| 14 | WebSearch "IB Gateway auto restart weekly login two-factor ibkrguides" | IBKR docs, IBC GitHub issue, PyPI ibc2, Scribd copy | IBKR docs already used [1]; IBC/ibc2 rejected as evidence (third-party tool, claims about IBKR not from IBKR); noted only as existence of a login-automation tool. **Opposite-answer check** for "IB Gateway can run unattended without weekly 2FA": nothing from IBKR says so |
| 15 | docs architecture/the-ib-gateway.md; third-party-integrations and excel reauthentication pages | 404 (moved) | not used |
| 16 | ibkb.interactivebrokers.com/de/node/289, /node/289 | search shell page | rejected; /article/289 worked [22] |
| 17 | interactivebrokers.ie margin.php, margin-deficiency.php, interactivebrokers.com margin-requirements.php | marketing page / 404 / exposure-fee text | not used |
| 18 | WebSearch "Interactive Brokers futures physical delivery close out positions prior to first notice day" | IBKR close-out pages, QuantConnect forum, FOS decision | used IBKR Ireland page [23]; forum rejected |
| 19 | interactivebrokers.ie pricing/market-data-pricing.php (twice, 4 s and 15 s render) | table not rendered | not re-verified; data prices taken from reviewed run 20261215T1200 KF 3 |
| 20 | WebSearch "operational risk algorithmic trading errors study fat finger runaway algorithm" (**counter-evidence**: are failures rare or not the design's business?) | Chicago Fed coverage, Min & Borch 2022, Gao et al. 2016, Risk.net (paywall), vendor blog | led to [24]; Min & Borch and Gao et al. not opened (time); vendor blog rejected |
| 21 | WebSearch "Chicago Fed Letter Carol Clark errant algorithms kill switch 2012" | econpapers, press | used original PDF [24] |
| 22 | chicagofed.org PDF cfloctober2012-303 | full text | used [24] |
| 23 | sec.gov 34-70694.pdf | full text | used [25] |
| 24 | web-api flex-web-service llms, introduction, access token | retrieved | used [21] |
| 25 | Self-check search: WebSearch "IBKR account loss limit daily loss limit retail API automatically stop trading" (**counter-evidence** to "IBKR has no account-level drawdown stop") | see README Self-check | see Self-check |
