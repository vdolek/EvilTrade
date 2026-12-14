# Search log, run 20261214T1200

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | WebSearch: Jorion Goetzmann "Global Stock Markets in the Twentieth Century" survivorship pdf | RePEc, NBER digest, NBER WP link | Leads for [3], [4] |
| 2 | WebSearch: Bailey López de Prado "deflated Sharpe ratio" pdf | SSRN, Wikipedia, blogs | Used author URL known from run 20261211T0900 for [1]; blogs rejected |
| 3 | WebSearch: Trading 212 practice demo account prices execution differ | T212 help (charts), forum threads, other brokers | Forum rejected (not trusted); led to [6] |
| 4 | WebSearch: vigilance decrement signal rate rare signals review | Frontiers perspective, MITRE report, thesis | Rejected: lab tasks on minute scale, not about rare monthly actions |
| 5 | curl davidhbailey.com deflated-sharpe.pdf | PDF 22 pp | Used [1] (pdftotext) |
| 6 | curl nber.org w5901 PDF (two URLs) | HTTP 403 | Not accessible |
| 7 | curl davidhbailey.com backtest-pseudo.pdf | PDF | Used [2] |
| 8 | curl Harvey-Liu Backtesting PDF | PDF | Opened; not needed (point covered by [1], [2]) |
| 9 | curl nber.org digest jul97 | HTML | [4], context only |
| 10 | WebSearch: Suhonen Lennkh Perez quantifying backtest overfitting | blog summaries, Aalto news | Blogs rejected; Aalto page HTTP 406, not accessible |
| 11 | WebSearch (site helpcentre.trading212.com): practice account difference | T212 article 360007380937, forum | Used [6]; forum rejected |
| 12 | curl T212 help article 360007380937 | HTML | Used [6] |
| 13 | curl ideas.repec.org Jorion-Goetzmann | abstract | Used [3] (abstract only) |
| 14 | WebSearch: McLean Pontiff "Does Academic Research Destroy..." | EconPapers, BC news, course copies | EconPapers had no abstract; course copy third-party; not used |
| 15 | curl EUR-Lex RTS 6 HTML | HTTP 202, empty | Not accessible; used legislation.gov.uk copy [8] |
| 16 | WebSearch (site msci.com): ACWI factsheet launch date back-tested | factsheet links | USD factsheet = bot challenge (not accessible); GBP factsheet used [5] |
| 17 | curl docs.trading212.com/api | HTML | Used [7] |
| 18 | Counter-evidence: WebSearch "deflated Sharpe ratio criticism too conservative effective number of trials" | Wikipedia, arXiv, blogs | Argument (raw N over-penalises correlated trials) addressed by N grid; no trusted critique found |
| 19 | Counter-evidence (self-check): WebSearch "paper trading demo account fills same as live real money execution differences" | forums, vendor blogs, IBKR campus | None trusted; no broker-published measurement that demo fills equal live; no change |
| 20 | Ken French data via fetch_data.sh of run 20261214T0900 | CSV/DAT files | Used [9] for own calculations |
| 21 | Code read: 20261212T1500 global_trend_backtest.py, 20261213T0300 mix_vs_overlay.py, 20261214T0900 long_sample_overlay.py | signal functions | Used for #13 (no look-ahead) |
