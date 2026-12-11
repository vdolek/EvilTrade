# Search log (run 20261211T0600_Strategy-Types-OOS-Evidence), 2026-12-11

| # | Search or lookup | Returned | Used / rejected, why |
|---|------------------|----------|----------------------|
| 1 | curl NBER w25398, w23394, w20721, w20592, w28432 PDFs | HTML bot page instead of PDF (all five) | Rejected: not accessible. Hou-Xue-Zhang and Novy-Marx-Velikov stay as leads |
| 2 | curl arXiv 2304.07619 (Lopez-Lira, Tang) | PDF v6, 30 Oct 2025 | Used [10] |
| 3 | curl arXiv 2309.17322 (Glasserman, Lin) | PDF v1 | Used [11] |
| 4 | curl Fed FEDS 2020-039 (Chen, Velikov) | PDF, 72 pp. | Used [4] (working-paper version; JFQA version not opened) |
| 5 | Web search: McLean Pontiff "Does Academic Research Destroy" pdf | publisher paywalled; copies at gwern.net, ivey.uwo.ca | ivey link 404; gwern copy (identifies itself as JF vol. LXXI no. 1) used as third-party copy [1] |
| 6 | Web search: Jensen Kelly Pedersen replication crisis pdf | CBS repository publisher's version | Used [3] |
| 7 | Web search: Avramov Cheng Metzker ML vs economic restrictions | SSRN (403 from container), INFORMS paywall, EconPapers abstract, core.ac.uk | core.ac.uk 403; EconPapers abstract used [7], abstract only |
| 8 | Web search: FINSABER LLM long run | arXiv 2505.07078 v1–v5 | Used [13] v5 (KDD '26 proceedings version) |
| 9 | Web search: ML implementable efficient frontier | SFI page, SSRN, AEA | SFI abstract used [8]; full text not opened (SSRN blocked) |
| 10 | curl dachxiu.chicagobooth.edu/download/ML.pdf | RFS published version on co-author page | Used [6] |
| 11 | curl Duke page Harvey-Liu-Zhu | RFS published version on author page | Used [2] |
| 12 | Web search: ESMA AI in EU securities markets TRV | ESMA PDF, mirrors, consultancies | ESMA original used [14]; mirrors and Deloitte blog rejected (secondary) |
| 13 | Web search (counter): look-ahead bias LLM chronologically consistent | arXiv 2502.21206 | Used [12]: evidence that look-ahead bias is modest, i.e. against my prior that LLM backtests are mostly contaminated |
| 14 | Web search (counter): smart beta factor ETF after launch | Smart Beta Mirage JFQA (open access) | Used [5] |
| 15 | Web search (counter): ML long-only large caps net of costs profitable | Leippold-Wang-Zhou JFE (SFI abstract), Azevedo et al., Springer JAM European long-only study, Alpha Architect blog, AEA paper | Used LWZ abstract [9]. Springer and Azevedo not opened in time (leads). Alpha Architect rejected (blog) |
| 16 | Web search: Do Faff pairs trading | Strathprints abstracts, CFA page | Used [15], [16] abstracts |
| 17 | Web search (counter, self-check): LLM agent live trading real money outperform | arXiv 2510.11695, 2512.10971, 2511.03628, 2607.12233, 2608.06108 | Opened abstracts of 2510.11695 [18] and 2512.10971 [17]. 2511.03628 (50-day window), 2607.12233 (challenge entry, single assets), 2608.06108 (simulated capital) rejected: too short or not real money |
| 18 | Self-check re-download of [4], [10], [6], [7] | same text | quotes matched (grep count 1 or more each) |
