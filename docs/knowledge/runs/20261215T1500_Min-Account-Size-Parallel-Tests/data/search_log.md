# Search log, run 20261215T1500_Min-Account-Size-Parallel-Tests

All on 2026-12-15. "Raw" = fetched with curl and read from the raw HTML/PDF text.

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | interactivebrokers.ie/en/trading/margin-futures-fops.php (raw) | Margin overview, risk-based margin, exposure fee; no FSXE figure | Rejected for numbers (no per-contract margin); context only |
| 2 | interactivebrokers.ie/en/accounts/required-minimums.php (raw) | Account minimum USD 0, inactivity USD 0, API USD 0 | Used [1] |
| 3 | eurex.com Micro-EURO-STOXX-50-Futures-1427698 (raw) | German product menu page, no spec | Rejected (wrong page); replaced by #4 |
| 4 | eurex.com ...Micro-EURO-STOXX-50-Index-Futures-2615510 (raw) | Contract values table | Used [7] |
| 5 | helpcentre.trading212.com article 360007077598 (raw) | "page doesn't exist" | Rejected (dead link) |
| 6 | WebSearch "Trading 212 help centre minimum order value fractional shares 1 EUR" | Forum posts, learn page (GBP 1) | Rejected (forum, not EUR); kept reviewed run 20261210T1200 ("about EUR 1") as background |
| 7 | support.kraken.com minimums article (raw) | Minimums table and examples | Used [9]; table (0.00006 BTC) and text example (0.0001 BTC) differ |
| 8 | coinmate.io/fees (raw) | Fee tiers, CZK withdrawal 75 CZK | Used [11] |
| 9 | interactivebrokers.ie commissions-stocks-europe.php (raw) | Germany min EUR 1.25 / 3.00 | Used [3] |
| 10 | interactivebrokers.ie margin-futures-europe.php (raw) | 15 kB shell, no table | Rejected (no data) |
| 11 | eurex.com FTSE Bitcoin index futures (raw) | No contract value found in text | Rejected |
| 12 | WebSearch "Eurex Micro-EURO STOXX 50 futures FSXE initial margin requirement" | TradeStation 2021 article, Eurex factsheet | Rejected (2021, broker blog; margin not decision-relevant because leverage, not margin, binds) |
| 13 | davidhbailey.com sharpe-frontier.pdf (raw PDF) | Full text | Used [13] |
| 14 | davidhbailey.com deflated-sharpe.pdf (raw PDF) | Full text | Used [14] |
| 15 | davidhbailey.com backtest-prob.pdf | Full text | Not used (DSR covers the point) |
| 16 | princeton.edu copy of Kelly 1956 (raw PDF) | Full text | Used [15], third-party copy |
| 17 | edwardothorp.com Kelly PDF | HTML page, not PDF | Rejected (not accessible) |
| 18 | WebSearch "MacLean Thorp Ziemba Good and bad properties of the Kelly criterion pdf" | Berkeley copy, eScholarship, RePEc | Led to #19, #20 |
| 19 | escholarship.org qt5mr5k8qj.pdf | HTML, not PDF | Rejected (not accessible) |
| 20 | stat.berkeley.edu Good_Bad_Kelly.pdf (raw PDF) | Full text, 6 pages | Used [16], third-party copy |
| 21 | esma.europa.eu ESMA71-98-128 press release (raw PDF) | Full text | Used [12] (primary-old) |
| 22 | eur-lex ESMA decision 2018/796 HTML | Empty response | Rejected (not accessible) |
| 23 | interactivebrokers.ie crypto commissions (raw) | 0.18 %, USD 1.75 min capped 1 % | Used [5] |
| 24 | WebSearch "Wiecki All that glitters is not gold ..." | mql5 forum copy, SSRN, Quantpedia | **Counter-evidence search** (do small live/OOS samples inform?). Forum copy rejected (forum host); SSRN #25 |
| 25 | papers.ssrn.com abstract 2745220 | "Content Blocked" | Not accessible; lead for later |
| 26 | WebSearch "Eurex nano futures retail smaller than micro index futures 2026" | CME E-nano launched 24 Aug 2026 | **Counter-evidence search** for the pre-registered "futures need 100 000 to 150 000 CZK": found smaller contracts; followed up #27 to #31 |
| 27 | cmegroup.com E-nano FAQ (raw) | JSON "IP address is blocked due to suspected web scraping"; CME terms prohibit automated access | Rejected; did not retry (respect site terms) |
| 28 | WebSearch "prnewswire CME Group E-nano ... multiplier" | CME press release (cmegroup.com), CQG, fxnewsgroup | CQG chosen (#29); cmegroup.com blocked |
| 29 | news.cqg.com E-nano article (raw) | Multipliers and notional at 24 Aug 2026 | Used [8] (secondary, vendor) |
| 30 | WebSearch "Interactive Brokers E-nano S&P 500 futures NES available commission" | CME pages only | Led to #31 |
| 31 | interactivebrokers.ie futures commissions, US table (raw) | E-Nano group incl. NES, N2K, NDOW at USD 0.25 | Used [4] |
| 32 | WebSearch "Interactive Brokers knowledge base open additional account linked accounts same user" | KB on additional users, not separate accounts | Rejected for the claim (does not answer whether an individual can hold several linked accounts); open question |
| 33 | cnb.cz denni_kurz.txt (raw) | Fixing 15.12.2026 | Used [6] |
| 34 | interactivebrokers.ie market-data-pricing.php (raw) | USD 500 minimum, CME L1 USD 1.55, Eurex waived | Used [2] |
| 35 | WebSearch "study implementation shortfall paper trading versus live trading retail algorithm difference" | Review of Finance 2025 (paper vs tradable factors 2 to 4 % a year), arXiv crypto paper, blogs | **Counter-evidence search** (is a live test more informative than I assume?). RoF paper #36 |
| 36 | academic.oup.com/rof/article/29/1/103/7755053 | Cloudflare challenge | Not accessible; lead for later. Blogs, forum and the arXiv item with an unusual identifier rejected |
| 37 | kraken.com/pro/fees (raw) | Tier table | Used [10] |
| 38 | helpcentre.trading212.com article 360008603397 (raw) | "No. It is not allowed to have two separate accounts" | Used [17] |
| 39 | WebSearch "Interactive Brokers Ireland futures trading permission requirements retail client minimum equity margin account EUR" (self-check counter-search) | Benzinga (US USD 110 000 portfolio margin), IBKB BaFin futures rules for German-domiciled clients, broker reviews | No official minimum equity for futures for a non-German IBKR Ireland retail client found; BaFin rule (free-cash margin, loss capped at allocated margin) applies to German residents only; Benzinga and broker-review sites rejected (not allowed sources). Conclusion unchanged |
