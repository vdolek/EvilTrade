# Search log, run 20261215T0300_DA-Intraday-Algo-Steelman

All on 2026-12-15 (Prague). "Raw" = text read from the PDF (pdftotext) or HTML (tags stripped) fetched with curl, not a tool summary.

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | WebSearch: Barber Lee Liu Odean "cross-section of speculator skill" JFM pdf | RePEc, escholarship (2013 version), Odean faculty page (May 2011 WP) | escholarship PDF returned 403 (CloudFront). Used the author-hosted May 2011 WP [1] (raw). Published 2014 version not opened. |
| 2 | WebSearch: Zarattini Aziz Barbon "Beat the Market" SFI | SFI page, St. Gallen repository PDF | Used: St. Gallen institutional PDF, version 3 Feb 2025 [2] (raw). |
| 3 | WebSearch: market intraday momentum out-of-sample decay after publication | McLean-Pontiff copies, arXiv 2605.04004, Chen-Velikov | Used arXiv falsification study [7] (raw) and McLean-Pontiff [5] (raw, third-party copy). Chen-Velikov already in run 10/1800. |
| 4 | WebSearch: CME Micro E-mini S&P 500 specs | cmegroup.com education pages | curl of cmegroup.com returned a JSON bot-check, not the page: **not accessible**. MES multiplier not used for a Key finding. |
| 5 | https://www3.nd.edu/~zda/intramom.pdf | Baltussen, Da, Lammers, Martens, JFE 142 (2021), publisher layout | Used [3] (raw): Table 6, p. 386 text on costs. |
| 6 | core.ac.uk/download/275589701.pdf; nottingham worktribe | HTML error pages | Rejected: not accessible (intraday TSMOM in 16 markets, Li, Sakkas, Urquhart). Lead. |
| 7 | repositorio.fgv.br item page (Chague et al.) and bitstream download | HTML only | Not accessible this run; the Brazilian evidence is taken from reviewed run 10/0300. |
| 8 | WebSearch: Aleti Bollerslev Siggaard Management Science 2025 | Duke scholars, INFORMS | Duke page has no abstract; INFORMS returned a JavaScript challenge: **not accessible**. Lead (the one peer-reviewed paper claiming OOS net-of-cost intraday predictability on ETFs). |
| 9 | WebSearch (extended): intraday momentum S&P 500 futures after 2020 out-of-sample | Rosa JFM 2022 (Wiley), blogs (dev.to, ripbacktest) | Blogs rejected (not trusted sources). Wiley page blocked; ResearchGate blocked; abstract read on EconPapers [6] (raw). |
| 10 | WebSearch: IBKR futures commissions MES | IBKR pages | Used IBKR Ireland futures (US) page [8] and Europe page [9] (raw). A sponsored Barchart/Plus500 claim of USD 0.85 per micro contract rejected (competitor marketing). |
| 11 | WebSearch: Eurex Micro-EURO STOXX 50 FSXE | Eurex product page | Used [10] (raw). |
| 12 | WebSearch (extended, counter to my prior = "intraday works"): intraday momentum 2023-2025 net profitability | SSRN Paz OOS of Zarattini (SSRN blocked: "Content Blocked"), two GitHub replications, a blog | SSRN not accessible; GitHub repos and blog rejected (anonymous / not trusted). Paz recorded as a lead. These leads point AGAINST the strategy, i.e. they would strengthen the target. |
| 13 | WebSearch: Lou Polk Skouras tug of war pdf | LSE Research Online, core, FMG | core.ac.uk blocked; used LSE accepted manuscript [4] (raw). |
| 14 | WebSearch: Chague De-Losso Giovannetti TD 525 bitstream | FGV links | Download returned HTML; not accessible. |
| 15 | WebSearch (opposite answer): crypto / bitcoin intraday momentum transaction costs | Shen, Urquhart, Wang, Financial Review 2022 | Used accepted version at University of Reading [11] (raw). |
| 16 | FRED SP500 csv; CNB denni_kurz.txt; STOXX h_3msx5e.txt | index levels and fixing | Used [12], [13], [14] (raw data files). FRED used only for context (MES notional, not a Key finding). |
| 17 | IBKR Ireland market data pricing page | fee table | Used [15] (raw): Eurex Core L1 non-professional fee waived; USD 500 minimum equity. |
| 18 | ivey.uwo.ca pontiff.pdf | empty file | Rejected; used gwern.net copy of the published JF article [5] (third-party copy, published layout). |
| 19 | Self-check counter-search: intraday momentum Euro Stoxx 50 / DAX last half hour net of costs | only general papers, Rosa abstract, a PhD thesis, mql5 copy | No study found showing the effect on European index futures net of costs after 2018; mql5 copy rejected (forum host). Result supports the conclusion. |
