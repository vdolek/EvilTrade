# Search log

One line per search or lookup, in order. "WS" = web search (used only to find URLs; nothing
is cited from snippets or search summaries). "curl" = raw page or PDF fetched and converted to
text locally (HTML tags stripped, pdftotext); figures were read from that raw text.

| # | Query or URL | Returned | Decision |
|---|--------------|----------|----------|
| 1 | curl iShares IWDA product page (ishares.com/uk/individual, product 251882) | full HTML, key facts, calendar-year table, listings | used [1] |
| 2 | curl Vanguard UK professional product page 9679 | full HTML incl. OCF, domicile, listings, PDF links | used [2] |
| 3 | curl justETF profile IE00BK5BQT80 | page returned | rejected: third-party comparison site (PROTOCOL 4.1); not read |
| 4 | curl Vanguard factsheet PDF (31 Oct 2026) | 4-page PDF | used [3] |
| 5 | curl Vanguard KIID PDF ie00bk5bqt80-en | 2-page PDF | used [4] (OCF only) |
| 6 | WS "Amundi Prime All Country World UCITS ETF Acc IE0003XJA0J9 ongoing charges" | comdirect, finanzen.net, extraETF, TradingView (0.07 %) | rejected: third-party only; official page sought (#7 to #9) |
| 7 | curl amundietf.de product page IE0003XJA0J9 | HTML shell, product data loaded by JavaScript | not accessible; lead |
| 8 | headless browser on amundietf.de (with cookie-banner click) | blocked by the session's permission policy | not attempted further |
| 9 | curl Deutsche Börse live page for the Amundi ETF; WebFetch amundietf.com professional page | DB page: labels only, values via JavaScript; Amundi .com: 404 | not accessible; lead |
| 10 | curl trading212.com/trading-instruments/invest (and /VWCEd_EQ) | 403 | not accessible; lead (availability of VWCE unverified) |
| 11 | WS "Trading 212 Vanguard FTSE All-World VWCE invest instrument" | TradingView, Morningstar, Lightyear, trackinsight | rejected: no Trading 212 source; third-party |
| 12 | (from #11) third-party pages show VWCE "0.22%" / "0.19%" | older fee level | rejected; noted that the official OCF is now 0.14 % [3] |
| 13 | curl zakonyprolidi.cz 1992-586 (version 157, valid 01.08.2026 to 31.12.2026) | full text | used [13]: s. 4(1)(t), (u), s. 15(6), s. 15a, s. 15b |
| 14 | WS "dlouhodobý investiční produkt seznam poskytovatelů ČNB DIP ETF broker" | news articles (Seznam Zprávy, Newstream), Fio DIP PDF | news rejected (secondary, primary law used instead); Fio PDF opened (#15) |
| 15 | curl Fio DIP documents PDF | full text, 6 929 lines | not used: only repeats the 10-year minimum of the law; provider costs out of scope |
| 16 | WS "ESMA market report costs and performance ... 2025 ETF ongoing costs" | ESMA press release, CMS summary, third-party PDF copy | CMS and copy rejected; ESMA original fetched (#17) |
| 17 | curl ESMA press release + report PDF ESMA50-1949966494-4065 | full text, 41 pp. | used [7] |
| 18 | WS "tracking difference versus TER UCITS equity ETFs study physical synthetic replication journal" (**counter-search: TD worse than TER / synthetic better**) | Morningstar 2013, Broby & Spence 2020 (Ulster, Strathclyde), ZHAW WP, Nova thesis | Morningstar opened (#19); Broby & Spence 403 (lead); thesis rejected (not peer-reviewed); ZHAW not needed |
| 19 | curl Morningstar "On The Right Track" PDF; curl core.ac.uk 268105349 | Morningstar full text; core.ac.uk 403 | Morningstar used [8] |
| 20 | WS "akumulační ETF zdanění fyzická osoba časový test financnisprava ..." (**counter-search: yearly taxation of accumulating funds**) | e15 article, VanEck pages, ATO forum | rejected (secondary / foreign / forum); no source found that taxes accumulating funds before sale |
| 21 | WS "Deutsche Börse Xetra ETF ETP monthly statistics report average spread XLM pdf 2026" | monthly volume press releases, "ETF Facts and Figures 2025" PDF | PDF used [6]; press releases not needed |
| 22 | curl MSCI ACWI factsheet (documents/10199/a71b65b5-...) | 3-page PDF, data to 30 Nov 2026 | used [5] |
| 23 | curl ČNB denni_kurz.txt for 29.12.2000, 30.11.2016, 30.11.2026, 09.12.2026 | fixing files | used [9] |
| 24 | curl Trading 212 help-centre articles 11471996799517, 360018909758, 11669719976093 | full text | used [10], [11], [12] |
| 25 | Self-check: re-ran pdftotext on [3], re-read [1] calendar table and [13] s. 4(1)(t), (u) | matches | see README Self-check |

Tool note: `python3 tools/benchmark.py --help` fails with "ValueError: unsupported format
character ','" (a `%` in an argparse help string). The options were read from the source code
instead. For the review: a cosmetic bug in the tool, outside this run's folder.
