# Search log, run 20261213T0300_Partial-Overlay-vs-Static-Mix

All accesses 2026-12-13 (Europe/Prague, about 03:00 to 05:00).

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | `fetch_data.sh` of run 20261212T1500 (MSCI indexmaster ACWI/World NETR, STRD EUR; ECB EXR CZK, USD; ECB Euribor 1M; Eurostat irt_st_m CZ 1M) | all files, data to 2026-11 | used: primary data [2]-[4]; BH and SMA10 reproduce run 20261212T1500 (BH 4.46 % CZK full sample, 12.01 % post-2009) |
| 2 | Eurostat irt_lt_mcby_m M.MCBY.CZ (10-year Maastricht yield) | monthly 2000-04 to 2026-11 | used for the crude bond-sleeve proxy only [5] |
| 3 | cnb.cz year file of exchange rates | connection closed by proxy | rejected (not accessible); ECB rates used as in run 20261212T1500 |
| 4 | zakonyprolidi.cz/cs/1992-586 (Income Tax Act, version 157, valid 01.08.2026-31.12.2026) | full text | used [6]: s. 4(1)(t), (u), s. 8(1)(c) |
| 5 | WebSearch "Market Timing: Sin a Little" Asness Ilmanen Maloney JOIM pdf | AQR pages, Scribd copy | AQR-hosted PDF with JOIM header opened [7]; Scribd copy rejected (third-party) |
| 6 | WebSearch trend following versus static 60/40 drawdown risk-matched comparison journal | Janus Henderson articles, Bayes (City) page | Janus Henderson rejected (fund vendor marketing, PROTOCOL 4.1); Bayes page 403 |
| 7 | WebSearch Zakamulin real-life performance moving average time-series momentum | Springer, RePEc, econbiz, etf.com (Swedroe) | RePEc abstract opened [8]; Springer full text not downloadable; etf.com summary rejected (secondary blog, numbers not verifiable) |
| 8 | WebSearch Clare Seaton Smith Thomas 2016 trend is our friend JBEF | RePEc, York and CAMA working papers, City Research Online | City Research Online record and accepted manuscript opened [9]; CAMA PDF download failed (file not written) |
| 9 | WebSearch Anarkulova Cederburg O'Doherty "Beyond the status quo" (counter-evidence: stock-bond mixes cost more than they protect over long horizons) | press coverage, AEA program page, no journal version found | not opened as evidence (working paper, only press summaries in results); listed as lead |
| 10 | WebSearch Kaminski Lo "When do stop-loss rules stop losses" | EconPapers, IDEAS, MIT DSpace | EconPapers abstract opened [10]; MIT PDF returned an HTML page (not accessible) |
| 11 | WebSearch (counter-evidence) moving average timing compared with static stock-bond mix same volatility underperforms after costs out-of-sample | Zakamulin (Springer), arXiv 2002.04304, arXiv 1712.05031, Fed 1997 WP, Money Management article, forums | no source directly tests a volatility-matched static mix against a single-index trend rule after costs; arXiv items not opened (stock/bond switching designs, not this question); forums and press rejected |
| 12 | MSCI ACWI factsheet (Nov 30, 2026) re-opened | PDF, 3 pages | used [1] to anchor the drawdown figure (58.38 %) |
| 13 | WebSearch (self-check counter) static stock bond allocation versus trend following equity drawdown control 2010-2024 | Alpha Architect, Quantpedia, AQR, etf.com (Swedroe), Man Group 'strategic rebalancing' summary | not opened as evidence (practitioner/vendor pages); Granger, Harvey, Rattray, Van Hemert (trend inside 60/40, 1960-2017) noted as lead; no source tests 2010-2024 head to head; conclusion unchanged |
