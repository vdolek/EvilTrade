# Search log

Run 20261211T0900_Validation-Protocol-Small-Live-Test, 2026-12-11. One line per search or lookup.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | WebSearch: Bailey López de Prado "deflated Sharpe ratio" pdf | SSRN abstract, slides, R docs, GitHub | Led to author copy on davidhbailey.com (#7). SSRN not fetched (403 from container per memory). GitHub/R docs rejected (not sources). |
| 2 | WebSearch: Bailey Borwein López de Prado Zhu "probability of backtest overfitting" | Risk.net, SSRN, eScholarship, Scribd | eScholarship PDF returned 202 empty (#6); used author copy (#8). Scribd rejected (file-sharing). |
| 3 | WebSearch: Lo 2002 "The Statistics of Sharpe Ratios" | CFA page (members), Berkeley student-org PDF | Used Berkeley copy as `third-party copy` (identifies itself as FAJ/AIMR 2002); original members-only. |
| 4 | WebSearch: Wiecki "All that glitters is not gold" 888 | MQL5 forum copy, Scribd, gist | Rejected for this run: already reviewed in run 20261210T0300 (#14 there); copies are forum/file-sharing. Referred to via INDEX only. |
| 5 | curl https://escholarship.org/content/qt4w1110bb/qt4w1110bb.pdf | HTTP 202, 0 bytes | Not accessible. |
| 6 | curl https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf | PDF, author's accepted version (JPM forthcoming 2014) | Used [2]. |
| 7 | curl https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf | PDF, author's accepted version (Journal of Risk forthcoming) | Used [1]: MinTRL, Figure 10. |
| 8 | curl https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf | PDF, revised version Feb 2015 | Used [3]: PBO definition. |
| 9 | curl https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF | PDF, JPM Fall 2015 typeset, on author's site | Used [4]: haircut. |
| 10 | WebSearch (counter-evidence): sequential test trading strategy evaluation shorter track record detect skill earlier | arXiv 2101.07217, arXiv 2608.27734, blog, Cardiff thesis | Used [9] and [7]. Blog (priceactionlab, quoting K. French "64 years") rejected: not a trusted source, original not located. |
| 11 | WebSearch (counter-evidence): "paper trading" versus live trading performance difference study | arXiv 2609.34510, dev.to, Alpaca forum, CFA Q&A site | Used [8]. Forum, dev.to and Q&A rejected (untrusted). |
| 12 | WebSearch: Commission Delegated Regulation (EU) 2017/589 Article 5 eur-lex | legislation.gov.uk only | See #13–15. |
| 13 | curl EUR-Lex CELEX:32017R0589 HTML | HTTP 202, 0 bytes | Not accessible from the container (a retry with a browser user agent was refused by the environment). |
| 14 | curl legislation.gov.uk/eur/2017/589/chapter/II/section/I/adopted | HTML, "Original (As adopted by EU)" | Used [10] Art. 5, 7, 8 as third-party copy of the EU text. |
| 15 | curl legislation.gov.uk/eur/2017/589/chapter/II/adopted | HTML | Used [10] Art. 9, 12. (section/II URL returned 404.) |
| 16 | WebSearch (counter-evidence): "How long does it take to" detect alpha ... track record length Sharpe 0.5 | arXiv 1905.08042, advisor blog, Sullivan-Timmermann-White PDF, PerformanceAnalytics docs | Used STW [6]. Blog rejected. arXiv 1905.08042 not opened (time). |
| 17 | curl arXiv 2608.27734, 2101.07217, 2609.34510; STW PDF | all PDFs | Used [7], [9], [8], [6]. |
| 18 | curl https://docs.trading212.com/api | HTML 620 kB | Used [11]: demo (paper trading) environment exists. |
| 19 | WebSearch (counter-evidence): Bayesian evaluation trading strategy short live record prior shrinkage | Witzany 2021 (Risks), arXiv 2501.03938, CME backtesting PDF | Witzany: curl mdpi.com returned 403, not accessible (lead). Others not opened. No result showed a way to validate a moderate edge from a short live record. |
| 20 | curl Ken French F-F_Research_Data_Factors_CSV.zip | CSV, built from 202610 CRSP | Used [12] for own tracking-error calculation; raw data not stored in repo. |
| 21 | Self-check re-download (see README Self-check) of [1], [4], [7] | identical text | Confirmed. |
| 22 | WebSearch (self-check counter-evidence): live trading record few months predicts strategy skill ... short track record reliable | arXiv 2101.07217 (already used), blogs: priceactionlab, Darwinex, Macrosynergy; forums: babypips, mql5, futures.io; Collective2 | No trusted source supporting short-record validation. Darwinex blog argument "trade count, not calendar time" rejected as a source (broker blog) but answered in the Analysis. Macrosynergy (research boutique blog) rejected as evidence; its point that short live records mislead agrees with this run. |
