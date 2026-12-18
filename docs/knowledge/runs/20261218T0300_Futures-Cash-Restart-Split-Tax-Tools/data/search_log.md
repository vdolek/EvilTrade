# Search log, run 20261218T0300_Futures-Cash-Restart-Split-Tax-Tools

All lookups on 2026-12-18 (Prague night). Raw pages were saved to /tmp and read as text; nothing licensed is committed.

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | curl https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php | Full page, rates table rendered in HTML | Used [1]: EUR and CZK tiers, NAV proportionality, commodities segment rule, EUR comparison examples |
| 2 | curl https://www.interactivebrokers.ie/en/trading/margin-futures-fops.php | Full page | Used [2]: Margin Financing Charge wording |
| 3 | curl https://www.interactivebrokers.com/support/faq/content/cash-sweeps-1112354345 | Full FAQ | Used [3]: securities not held as commodities collateral; cash the only transferable asset |
| 4 | ECB data API EST/B.EU000A2X2A25.WT, last 5 observations | 2.443 % on 10, 14, 15, 16 Dec 2026 (2.442 on 11 Dec) | Used [4] |
| 5 | ECB data API EXR/D.CZK+USD.EUR.SP00.A, last 2 | CZK 24.495, USD 1.0711 on 17 Dec 2026 | Used [5] |
| 6 | curl https://www.zakonyprolidi.cz/cs/1992-586 | Version 157, 01.08.2026 to 31.12.2026, full text | Used [6]: § 4(1)(u), § 10(1)(b), § 10(4), § 16(1) |
| 7 | WebSearch "stock index futures fair value cost of carry financing rate minus dividend yield exchange guide pdf" | CME fair value and basis pages, O'Reilly, TradingView, Scribd | CME pages tried by curl (#8); TradingView, Scribd, bajajfinserv rejected (not trusted sources) |
| 8 | curl cmegroup.com/trading/equity-index/fairvalue.html and the "equity index basis" course page | Blocked: "This IP address is blocked due to suspected web scraping" | Not accessible; listed under leads |
| 9 | curl https://www.m-x.ca/f_publications_en/guide_to_sxf_roll_en.pdf (the exchange guide reviewed run 20261216T1800 used) | Full text (pdftotext) | Used [7]: cost of carry, holder of a future receives interest on the equivalent cash |
| 10 | WebSearch (counter-evidence) "Interactive Brokers interest paid on commodities segment cash futures margin excess funds sweep" | IBKR margin-interest and cash sweep pages; summary says no interest on commodities-segment excess | Confirms #1 and #3; no source found saying IBKR pays interest on commodities-segment cash. Snippets not cited; the cited wording is from #1 and #3 raw text |
| 11 | WebSearch (counter-evidence, tax) "zdanění futures fyzická osoba § 10 kdy vzniká příjem uzavření pozice variační marže" | Lecture slides, a thesis table of contents, lawinsider copies, US tax page | Rejected: no authority on timing of futures income or on futures and securities being one kind; the mark-to-market approximation stays flagged (run 20261215T1800 open question) |
| 12 | curl https://live.deutsche-boerse.com/etf/xtrackers-ii-eur-overnight-rate-swap-ucits-etf-1c | Page without the product data in raw HTML (rendered by script) | Not used; XEON benchmark and TER taken from reviewed run 20261217T1200 (#7 there) |
| 13 | Ken French data library, MSCI index levels, ECB EXR monthly via runs/20261217T0300.../fetch_inputs.sh | Four files, sha256 identical to that run | Used for the harness validation and the R2-1 trial |
| 14 | Self-check: re-opened #1, #6, #7 raw text (see README Self-check) | As archived | Confirmed |
| 15 | Self-check counter-search: grep of IBKR page text for "interest" near "commodities", and for any IBIE-specific exception | Only "No interest will be paid on excess funds in the commodities segment" and "interest is payable only on the uninvested cash in the securities segment" | No counter-evidence |
