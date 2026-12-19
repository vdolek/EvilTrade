# Search log, run 20261219T1200_Honest-DSR-Trial-Variance

All accesses on 2026-12-19 (Europe/Prague). Downloaded files kept outside the repository; sha256 given for PDFs.

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | Repository: `trials.md`, `tools/backtest/harness.py`, data of runs 20261214T1200, 20261216T1200, 20261217T0600, 20261218T1500, 20261218T1800, 20261219T0600 | trial rows; DSR code; each run's V and N | used: inputs of the calculation and of finding #12 |
| 2 | https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf | 22-page author version, sha256 ca4a1e83...10b5 (same hash as run 20261216T1200) | used [1]: definition of V and N, eq. (9) |
| 3 | https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf | PBO paper, revised Feb 2015, sha256 d8bfbada...a63d | used [3] for context (PBO needs the full trial matrix, which the register lacks) |
| 4 | https://www.davidhbailey.com/dhbpapers/false-strategy.pdf | HTTP 404 | rejected: not accessible (lead) |
| 5 | https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF | Harvey and Liu, JPM Fall 2015, published layout on the author's site, sha256 b32ec2e9...3e | used [4] |
| 6 | https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF | connection reset | rejected: not accessible (lead) |
| 7 | WebSearch "López de Prado Lewis Detection of false investment strategies using unsupervised learning methods pdf" | RePEc, SSRN, a third-party copy (smallake.kr) | third-party copy not used (unverified host); RePEc abstract used, #9 |
| 8 | WebSearch "Jensen Kelly Pedersen Is there a replication crisis in finance pdf" | CBS portal publisher version (CC BY), NBER | used CBS publisher version, #11 |
| 9 | https://ideas.repec.org/a/taf/quantf/v19y2019i9p1555-1565.html | publisher abstract of López de Prado and Lewis (2019) | used [7], abstract only |
| 10 | WebFetch https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3167017 | HTTP 403 | rejected: not accessible |
| 11 | https://research-api.cbs.dk/ws/portalfiles/portal/95651880/...publishersversion.pdf | JF 2023 publisher version, sha256 c6311cb5...75 | used [5] (counter-evidence: replication is better than multiple-testing pessimists say) |
| 12 | WebSearch "Lo 2002 The Statistics of Sharpe Ratios ... annualization serial correlation" | CFA member page; a copy on a student-club site | not accessed: the CFA full text is member-only and the copy is an unverified third-party host (attempt was blocked); the frequency point is taken from [2], which restates Lo |
| 13 | https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf | Bailey and López de Prado, "The Sharpe ratio efficient frontier", Journal of Risk (forthcoming version), sha256 7a756315...e5 | used [2] |
| 14 | **Counter-evidence:** WebSearch "deflated Sharpe ratio criticism too conservative variance of trials estimation number of independent trials paper" | Wikipedia, blogs, an MQL5 article, arXiv applications | rejected: not trusted sources; no peer-reviewed critique found; noted that applications cluster trials to cut N (e.g. 2304 -> 9), consistent with #2 |
| 15 | **Counter-evidence:** arXiv API search ti:"publication bias" AND au:zimmermann; https://arxiv.org/pdf/2209.13623v3 | Chen and Zimmermann, "Publication Bias in Asset Pricing Research", v3 Sep 2023, sha256 08fbb7bd...94 | used [6] (working paper) |
| 16 | Own calculation `honest_dsr.py` -> `honest_dsr.txt` | DSR grid | used: findings #8 to #13 |
| 17 | **Self-check counter-search:** WebSearch "pre-registered out-of-sample hold-out multiple testing correction not needed Sharpe ratio" | see Self-check in README | see README |
