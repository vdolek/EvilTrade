# Search log: 20261210T1800_Horizon-Viability-Small-Account

All lookups on 2026-12-10 (Europe/Prague evening). Raw text was read with curl + pdftotext or
an HTML tag stripper (scripts outside the repository); numbers were taken from that raw text.

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | nber.org w20721 (Novy-Marx and Velikov, "A Taxonomy of Anomalies and their Trading Costs") | NBER site outage page | rejected: not accessible (lead) |
| 2 | rnm.simon.rochester.edu research page; guessed PDF names under mysimon.rochester.edu | page lists the RFS 2016 article without a PDF; guesses 404 | rejected: not accessible (lead) |
| 3 | academic.oup.com RFS 29(1) 104 | 403 | rejected: not accessible |
| 4 | federalreserve.gov FEDS 2020-039 (Chen and Velikov) | full PDF | used [8] |
| 5 | interactivebrokers.com market data page | full HTML, partial price tables | used for cross-check only; [5] is the IE page |
| 6 | interactivebrokers.ie market-data-pricing.php | full HTML with Non-Pro / Pro fee table | used [5] |
| 7 | hetzner.com/cloud | official price page | used [6] |
| 8 | Trading 212 help centre, article 360007081637 (old fees URL) | redirected to "What are the applicable stock exchange fees?" | used only as context (FTT, SEC fee), not in Key findings |
| 9 | Trading 212 help centre, fees article 11471996799517 | full page | used [1] |
| 10 | Trading 212 help centre, FX fee article 360018909758 | full page | used [2] |
| 11 | docs.trading212.com/api | full page | used [3] |
| 12 | interactivebrokers.ie commissions-stocks-europe.php | full page | used [4] |
| 13 | cnb.cz daily fixing denni_kurz.txt | 10.12.2026 #237 | used [7] |
| 14 | WebSearch "Market intraday momentum" Gao Han Li Zhou JFE pdf | RePEc, WUSTL profile, Zhi Da's copy of Baltussen et al. | Gao et al.: WUSTL profile 403, publisher not tried further (lead); Baltussen et al. used |
| 15 | www3.nd.edu/~zda/intramom.pdf (co-author's page, JFE 142 (2021) published layout) | full PDF | used [9] |
| 16 | WebSearch (counter-evidence) "opening range breakout day trading profitable after costs Zarattini Aziz" | RePEc listing; MQL5 blog replication; TradingView | RePEc abstract used [12]; MQL5 / TradingView rejected (blog, not a trusted source) |
| 17 | ideas.repec.org chf rpseri rp2498 | abstract page | used [12] (abstract only; SSRN full text blocked from this container) |
| 18 | WebSearch "A Century of Evidence on Trend-Following Investing" pdf | AQR, Yale course copy, Scribd, others | AQR page opened: landing text only; Yale copy used as third-party copy [14]; Scribd rejected |
| 19 | faculty.haas.berkeley.edu Barber et al. 2017 working paper | full PDF | used [10] (re-opened, also used by run 0300) |
| 20 | faculty.haas.berkeley.edu Barber and Odean 2000 | full PDF | used [11] |
| 21 | WebSearch (counter-evidence) "evidence individual day traders profitable net of transaction costs ..." | secondary summaries, Garvey and Murphy at nuff.ox.ac.uk, dummies.com, fool.com | Garvey and Murphy: timed out (lead); dummies / fool / TradingView rejected (not trusted) |
| 22 | nuff.ox.ac.uk Active Traders.pdf | timeout after 60 s | not accessible (lead) |
| 23 | WebSearch (counter-evidence on cost assumptions) "Actual Retail Price of Equity Trades" | RePEc JF 2025 listing, SSRN | used [13] (abstract only) |
| 24 | ideas.repec.org JF 80(5) 2507-2541 | abstract page | used [13] |
| 25 | Self-check re-open: docs.trading212.com/api, intramom.pdf, IBKR IE market data | same text as archived | confirmed (see README Self-check) |
| 26 | WebSearch (self-check counter-evidence) "swing trading short-term technical trading rules profitable after transaction costs out-of-sample" | Springer FMPM 2023 paper, CORE copies, others | Springer PDF returned a JavaScript challenge: not accessible (lead); search summary not used as evidence |
