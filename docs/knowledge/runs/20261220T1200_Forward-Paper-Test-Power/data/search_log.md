# Search log (run 20261220T1200_Forward-Paper-Test-Power), 2026-12-20

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | Repository: runs 20261219T1200, 20261219T1800, 20261219T0600, 20261218T1500; trials.md; tools/backtest/dsr_honest.py | candidate statistics (M1 active SR 0.3963, TE 9.4 %; OV1 active SR 0.19, vol 9.55 pp; V = 0.0838, N = 7) | used (inputs; M1 and OV1 runs reviewed, run 19/1200 reviewed) |
| 2 | davidhbailey.com sharpe-frontier.pdf | full text, MinTRL section 4 and code | used [1] |
| 3 | French ftp: North_America / Japan / Asia_Pacific_ex_Japan 25_Portfolios_ME_Prior_12_2, Developed_3_Factors and regional 3_Factors (CSV zips) | downloaded; Developed file sha256 identical to run 19/0600 | used [5], X1 |
| 4 | French data_library.html; Data_Library/tw_5_ports_me_prior.html | library page 200; the guessed detail page 404 | library used to find links; 404 page not used |
| 5 | French Data_Library/f-f_developed_mom.html | description page (USD, dividends, Dec 1990 to Oct 2026) | used [5] |
| 6 | papers.ssrn.com abstract 2745220 (Wiecki et al.) | 403 | not accessible; original lead |
| 7 | WebSearch "All that glitters is not gold ... Quantopian 888 algorithms Wiecki pdf" | mql5 PDF copy, Quantpedia, CXO, Scribd | used the mql5 copy (shows title, authors, affiliation) as third-party copy [3]; Quantpedia/CXO/Scribd rejected (secondary summaries / unverified upload) |
| 8 | WebSearch "Asness Moskowitz Pedersen Value and Momentum Everywhere pdf Japan" | Stern PDF (published JF version) | used [4] |
| 9 | aqr.com PDF links (AMP, century of trend) via curl | HTML redirect pages, not PDFs | rejected (not the document) |
| 10 | WebSearch "Geczy Samonov Two centuries of price-return momentum pdf" | CFA Institute page (abstract), paywalled full text; Alpha Architect blog | CFA abstract used [6]; blog rejected (not allowed) |
| 11 | SSRN 2292544 (Geczy-Samonov) | 403 | not accessible |
| 12 | jkpfactors.com | official page: 153 factors, 93 countries, data to Dec 2025, CC BY-NC 4.0 | used [7] |
| 13 | interactivebrokers.com free-trial page | menu text "Paper Trading Try IBKR risk-free with simulated funds" | used [8] (fact of existence only) |
| 14 | WebSearch "interactivebrokers paper trading account market data shared" ; ibkb article 1719; IBKR campus "request paper trading account" | KB 404, campus 403 (curl and WebFetch) | not accessible; details on data sharing come only from a search summary, so not used |
| 15 | **Counter-evidence** WebSearch "sequential test trading strategy evaluation early stopping detect alpha faster than fixed sample Sharpe ratio paper" | no paper applying sequential tests that detect small alpha quickly; Harvey-Liu papers | Harvey-Liu "Evaluating trading strategies" used [2]; no counter-evidence found; own SPRT calculation added |
| 16 | **Counter-evidence** WebSearch "Pastor Stambaugh learning about skill active management slow learning" | Pástor-Stambaugh-Taylor (scale and skill), Stambaugh WP | not opened (not needed after own Bayesian calculation); lead |
| 17 | people.duke.edu P116 Evaluating trading strategies | full text (JPM 2014, published layout on author's site) | used [2] |
| 18 | WebSearch "Perold 1988 implementation shortfall paper versus reality" | ProQuest (paywall), lecture notes | not opened; lead for the paper-vs-real gap |
| 19 | WebSearch "Hurst Ooi Pedersen century of evidence trend following pdf" | AQR page, copies | not opened in this run (already used by run 19/1800); named as fresh-history lead only |
| 20 | **Counter-evidence (self-check)** WebSearch "short out-of-sample track record predicts future performance quantitative strategy persistence one year live results informative study" | Wiecki copy again, Quantpedia/CXO summaries, a Quantopian slide deck (SlideShare) saying 6 months of daily out-of-sample returns at Sharpe 1.0 give about a 75 % probability of a positive Sharpe, two arXiv preprints on unrelated strategies | no counter-evidence: the slide's figure is the same arithmetic (1.0 × √0.5 ≈ 0.71 standard errors) and applies to Sharpe ratios of about 1, not to active Sharpe ratios of 0.2 to 0.4; slide not used as evidence (not a trusted source) |
