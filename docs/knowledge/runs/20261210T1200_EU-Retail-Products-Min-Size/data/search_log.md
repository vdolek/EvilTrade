# Search log

One line per search or lookup, in order. Result: used / rejected / not accessible, and why.
"WS" = web search (results used only to find URLs; nothing is cited from snippets).

| # | Query or URL | Returned | Decision |
|---|--------------|----------|----------|
| 1 | curl EUR-Lex PRIIPs and MiCA HTML | HTTP 202 (bot challenge), empty | retried with headless browser (#29, #30) |
| 2 | curl ESMA press release 27/03/2018 on CFDs | full text | used [4] |
| 3 | curl ČNB OOP index page (guessed URL) | 404 | rejected |
| 4 | curl CME Micro E-mini S&P 500 contract specs | connection failed ("upstream request failed") | not accessible; lead |
| 5 | curl Eurex Micro-DAX (guessed id 1260232) | served an unrelated 2003 bond PDF | rejected |
| 6 | WS "ČNB opatření obecné povahy CFD ... 2019" | ČNB OOP PDF, press releases | URL used for [3] |
| 7 | WS "MiCA transitional period Czech ... ČNB" | ČNB press releases 2026 | URLs used for [15]; CMS law-firm summary rejected (secondary, primary available) |
| 8 | WS "Interactive Brokers KID US ETF EU retail ..." (**counter-search: routes to US ETFs**) | IBKR KB pages; QuantConnect forum | IBKR used [2]; forum rejected (not allowed) but its claim (options on US ETFs) followed up in #17 to #19 |
| 9 | curl ČNB OOP PDF 25.7.2019 | full text, 27 pp. | used [3] |
| 10 | curl ČNB MiCA press release 19.10.2026 | full text | used [15] |
| 11 | curl ČNB MiCA scope page | general page | not needed |
| 12 | curl IBKR node/2993 and node/3324 | JavaScript shell / redirect | retried with browser (#13) |
| 13 | headless browser IBKR node/2993 | full FAQ text | used [2] |
| 14 | headless browser CME contract specs; CME rulebook PDF | "upstream request failed" | not accessible; lead |
| 15 | WS "Eurex Micro-DAX futures contract specifications" | Eurex pages, factsheet, NinjaTrader | Eurex used [6]; NinjaTrader rejected (vendor blog) |
| 16 | WS "Interactive Brokers futures margin requirements MES" | IBKR campus, Benzinga, TradeStation | rejected: no primary margin figure; secondary figures undated |
| 17 | curl Eurex FDXS page | full text incl. specs | used [6] |
| 18 | curl Eurex micro factsheet PDF; curl IBKR micro futures page | factsheet 503; IBKR page full text | factsheet not accessible; IBKR used [18] |
| 19 | headless browser IBKR futures margin page (.com and .co.uk) | redirects to an interactive wizard, no table | not accessible; lead |
| 20 | WS "Eurex Clearing initial margin FDXS ..." | TradeStation undated figure; IBKR Japan pages (per snippet) | rejected: undated third-party figure; IBKR JP page not opened |
| 21 | WS "interactivebrokers.ie margin ... FDXS" | IBKR intraday page | not opened; snippet values not used |
| 22 | headless browser Eurex FDXS page | 15-min delayed quotes | used [6] (settlement price) |
| 23 | curl ČNB daily FX fixing | EUR 24.450, USD 22.460 (9 Dec 2026) | used [11] |
| 24 | WS "Interactive Brokers EEA retail clients US listed options KID ..." (**counter-search: options easier than expected?**) | IBKR KB node 4718; comparison blog | IBKR used [16]; blog rejected (affiliate comparison) |
| 25 | WS "Trading 212 fractional shares minimum order" | T212 help centre; community forum anecdote | help centre used [10]; forum rejected |
| 26 | WS "XTB frakční akcie minimální objem" | XTB pages, finhacker, fxstreet | XTB used [13]; finhacker/fxstreet rejected (secondary/blog) |
| 27 | headless browser IBKR node/4718 and T212 fractional article | full text | used [16], [10] |
| 28 | WS "Eurex Micro-DAX options ODXS" and "US listed equity options PRIIPs KID OCC" | Eurex ODXS page; OCC KID page; CME PRIIPs page | Eurex used [7]; OCC used [8]; CME page not reachable (host blocked) |
| 29 | headless browser EUR-Lex MiCA (32023R1114) and PRIIPs consolidated 09.01.2024 | full text | used [14], [1] |
| 30 | headless browser EUR-Lex MiFID II (32014L0065) | full OJ text (not consolidated) | used [17] |
| 31 | headless browser Kraken minimum order article | full text (crypto minimum table collapsed) | used [12] for Buy Crypto minimum only |
| 32 | WS "XTB DE40 CFD specifikace hodnota 1 lotu marže"; browser XTB DE40 page | margin 5 %, leverage 20; lot value not shown | used [5]; lot value = lead |
| 33 | browser XTB "minimum transaction size" | 0.01 lot | used [13] |
| 34 | WS "Eurex Micro-EURO STOXX 50 FSXE specifications" | Eurex pages (EUR 1 per point per snippet) | not opened; not cited |
| 35 | WS "smallest futures contract available retail Europe nano futures margin" (**counter-search: futures small enough for the account?**) | CME E-nano launch (Aug 2026), Euronext minis, Webull | followed up #36; Webull/FinanceMagnates rejected (media) |
| 36 | browser finviz copy, then curl PR Newswire original of CME E-nano release | full text | PR Newswire (issuer's release) used [9]; finviz copy not cited |
| 37 | browser S&P DJI S&P 500 page | 156 chars, no level | not accessible; S&P level treated as assumption |
| 38 | WS "ČNB rozdílové smlouvy ... zrušeno OR změna 2024 2025 2026" (**counter-search: CFD rules changed?**) | only 2019 documents and a 2022 Lynx notice | no evidence of repeal or change; XTB page [5] (2026) consistent with the 2019 rule |
| 39 | Self-check: re-opened [2] (browser), [3] (PDF), [6] (curl) and grepped the archived excerpts | all three matched word for word | confirmed |
| 40 | WS "Retail Investment Strategy PRIIPs amendment KID agreement 2026 US ETFs execution-only" (**counter-search: has the KID rule been relaxed?**) | 2023 proposal summaries, law-firm notes; no adopted change found | nothing to change; status of the RIS amendment = lead |
