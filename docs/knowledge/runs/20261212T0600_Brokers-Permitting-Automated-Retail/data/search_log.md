# Search log, run 20261212T0600_Brokers-Permitting-Automated-Retail

All lookups on 2026-12-12 (Europe/Prague). Raw text was read with `curl` + HTML/PDF to text
(`pdftotext`), or with a headless browser (`innerText`) where the page loads its tables with
JavaScript. No numbers were taken from tool summaries; search-engine summaries were used only to
find URLs.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | interactivebrokers.ie/en/pricing/commissions-stocks-europe.php | Germany table: Tiered 0.05 %, min EUR 1.25, max EUR 29; Fixed 0.05 % min EUR 3; fractional min EUR 1.25; Fixed third-party fees "None" | used [1] |
| 2 | interactivebrokers.ie/en/accounts/fees/IBIS-StkFees.php?nhf=T (link from #1, "Xetra (IBIS)") | Xetra exchange, clearing, regulatory fees | used [2] |
| 3 | Web search "Interactive Brokers Ireland customer agreement PDF automated trading API" | links to Lynx-hosted copies and lawinsider copies | rejected (third-party copies); went to IBKR's own form server instead |
| 4 | interactivebrokers.ie/Universal/servlet/Registration_v2.formSampleView?formdb=4750 | IBIE Customer Agreement, form 4750, dated 2 November 2026; searched for "API", "automat", "algorithm", "software" | used [3]: no prohibition of automated or API trading found; only a risk clause on IBKR's own algorithmic order types |
| 5 | interactivebrokers.ie/en/trading/ib-api.php | API page: "Automate algorithmic trading strategies"; "Retail, Day or Algorithmic Traders" | used [4] |
| 6 | interactivebrokers.ie/en/pricing/market-data-pricing.php | free delayed data, USD 500 equity rule, Xetra L1 EUR 16.25 | used [5] |
| 7 | interactivebrokers.ie/en/trading/commission-free-etfs-mkt.php, /en/etf/no-fees/vanguard.php, /en/etf/no-fees/blackrock-ishares.php | Commission Free Trading Programme: only via Recurring Investment feature, direct IBIE retail clients; Vanguard list excludes Czech Republic, iShares list includes it | used [6], [7]; relevant for the passive path, not for API orders |
| 8 | interactivebrokers.ie/en/pricing/commissions-spot-currencies.php | 0.20 bp, min USD 2; auto conversion about 0.03 % | used [8] |
| 9 | interactivebrokers.ie/en/accounts/required-minimums.php | account minimum USD 0, inactivity fee USD 0 | used [9] |
| 10 | interactivebrokers.com/docs/tws-api/doc/tws-settings/daily-weekly-reauthentication (via TWS API doc index) | weekly manual re-login for API sessions | used [10] |
| 11 | lynxbroker.cz/obchodni-platformy/api/ | 404 | rejected (not found) |
| 12 | Web search "LYNX broker API TWS API algoritmické obchodování" | lynxbroker.com/trading-software, finex.cz review, fxstreet.cz | review sites rejected (not allowed sources); used Lynx's own pages |
| 13 | lynxbroker.com/trading-software/ and lynxbroker.cz/obchodni-platformy/ | "Automatizujte vaše obchodní strategie ... s rozhraním API" | used [11] |
| 14 | lynxbroker.cz/poplatky/ and documents.lynxbroker.com/documents/IE/CZ_List_of_Prices_and_Services_CZ.pdf | price list valid from 1. 10. 2026; no Xetra row; Gettex/Tradegate 1 EUR + 0.15 %; FX 0.005 % min 125 CZK; inactivity 0 EUR for personal accounts; live data needs USD 200 equity | used [12] |
| 15 | developer.saxo/openapi/appmanagement | empty shell (JS) | rejected (no text) |
| 16 | Web search "Saxo OpenAPI retail client own account live access" | developer.saxo learn page and Saxo zendesk article | followed to the official pages |
| 17 | saxobank.zendesk.com/hc/en-us/articles/4416505486481 | "Direct retail clients ... may use the OpenAPI for personal use ... Run automated trading on your own account." Updated 9 Nov 2026 | used [13] (Saxo's own support centre) |
| 18 | developer.saxo/openapi/learn/direct-clients-request-for-openapi-application-credentials-for-the-live-environ | live app: funded account, SIM first, automatic evaluation, monitoring | used [14] |
| 19 | home.saxo/cs-cz/rates-and-conditions/stocks/commissions (curl, then headless browser) | static part: custody 0.15 % Classic + 25 % Danish VAT; rendered table: Xetra Classic 0.08 % min 3 EUR | used [15] |
| 20 | home.saxo/cs-cz/rates-and-conditions/etfs/commissions, .../custody-fees, .../other-fees/currency-conversion-fees | 404 / no table | rejected |
| 21 | home.saxo/cs-cz/rates-and-conditions/commissions-charges-and-margin-schedule (rendered) | "pouze 0,25 % za měnovou konverzi", no inactivity fee | used [16] |
| 22 | Web search "Freedom24 Tradernet API ... fees" | fee schedule PDFs (Dec 2025) on freedom24.com | PDFs need login (download returned login page); rejected; used tariffs page instead |
| 23 | freedom24.com/tariffs (rendered) | Smart in EUR: 0.02 EUR per share + 2 EUR per order; withdrawal EUR 7 | used [17] |
| 24 | freedom24.com/api-fix-connection (rendered) | "Create your own trading applications and automated systems" | used [18] |
| 25 | Web search "eToro public API trading endpoints retail users terms" | eToro press release, builders.etoro.com, api-portal changelog, trade press | trade press rejected; used eToro's own pages |
| 26 | builders.etoro.com/learn/getting-started-with-etoro-api.md, /learn/building-an-algo-trading-bot.md | any eToro account creates API keys; official guide to an algorithmic trading bot with demo first | used [19] |
| 27 | etoro.com/wp-content/uploads/2026/03/Master_eToro_Builders_Economy_Terms_17-Feb-2026-clean_R.pdf | beta; "Permitted Use" own account; cl. 2.5 autonomous trading must self-rate-limit | used [20] |
| 28 | etoro.com/trading/fees/ (rendered) | ETFs zero commission; "some non-leveraged BUY positions in ETFs are also executed as CFDs"; local accounts GBP, EUR, AUD, DKK | used [21] |
| 29 | etoro.com/trading/fees/conversion/ (rendered) | CZK: bank transfer 1 %, online banking 3300 pips; no CZK local account | used [22] |
| 30 | Counter-evidence: web search "European neobroker official trading API retail ETF fractional zero commission automated trading allowed 2026 Lightyear Scalable Trade Republic Bitpanda API" | no official order API found for Trade Republic, Scalable, Lightyear, Bitpanda (stocks); trade-press items on Webull NL and eToro ETFs | rejected as evidence (reviews and press); recorded as "no official order API found" (absence of evidence, low) |
| 31 | Counter-evidence: web search "Interactive Brokers API order message rate limit excessive order cancel ratio" | IBKR Order Efficiency Ratio pages | follow-up below |
| 32 | interactivebrokers.com/docs/general/order-types/notes-limitations/order-efficiency-ratio | 404 | not accessible |
| 33 | ibkb.interactivebrokers.com/es/node/1343 | page shell without the article text | not accessible; lead for a later run (OER > 20 restriction is irrelevant at about 12 orders a year) |
| 34 | cnb.cz daily fixing (denni_kurz.txt) | connection closed by proxy, twice | not accessible; EUR/CZK 24.470 (CNB 10 Dec 2026) taken from reviewed run 20261210T1800 |
| 35 | boerse-frankfurt.de/etf/ie00bk5bqt80 (rendered twice) | empty body | not accessible; VWCE unit price not verified, so the whole-unit question for brokers without fractions stays open |
| 36 | Self-check counter-evidence: IBIE Customer Agreement re-searched for "prohibit", "not permitted", "may not use" near API/software terms | only the software licence clause (no reverse engineering, no transfer) | no restriction on automated trading found; conclusion unchanged |
