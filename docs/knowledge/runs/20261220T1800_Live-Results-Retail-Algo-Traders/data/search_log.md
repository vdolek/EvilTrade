# Search log, run 20261220T1800_Live-Results-Retail-Algo-Traders

All on 2026-12-20, Europe/Prague evening. "WS" = web search (results used only to find sources; nothing cited from
summaries). Raw text read with `pdftotext -layout` or an HTML-to-text script.

| # | Query or URL | Tool | Result | Used / rejected, why |
|---|--------------|------|--------|----------------------|
| 1 | ESMA statement copy trading retail investors 2023 supervisory briefing | WS | ESMA35-42-1428 PDF, NCA circulars, trade press | Used: ESMA PDF opened [15]; secondary items rejected |
| 2 | ESMA35-42-1428 PDF | curl + pdftotext | full text, 25 pages; no performance statistics | Used: #16 (rules on simulated and gross performance); shows ESMA publishes no copy-trading outcome data |
| 3 | social trading eToro copy trading performance followers peer-reviewed | WS | 2012 eToro/MIT press release, theses, arXiv preprint, Wikipedia | Rejected: press release (vendor), student theses, Wikipedia; leads to Pelster/Hofmann |
| 4 | retail algorithmic trading individual investors performance study automated trading accounts (extended) | WS | blogs, algotrader.ch compilation, ResearchGate preprint "dualtrader" | Rejected: blogs and vendor compilations; preprint (ResearchGate) not opened, see Leads |
| 5 | SEBI study FY25 equity derivatives individual traders algo | WS | news on FY25 study | Rejected (press); led to #6 |
| 6 | Pelster Hofmann social trading disposition effect JBF | WS | EconPapers record | Used: [8] abstract opened |
| 7 | wikifolio social trading performance empirical study net of fees | WS | Oehler et al. 2016 IRFA, Vienna thesis | Used: [6] abstract via IDEAS; thesis rejected (not peer-reviewed) |
| 8 | nature.com s41598-023-49648-3 PDF | curl | Andraszewicz et al. 2023, lab experiment on upward social comparison | Rejected: simulated market, behaviour not returns; consistent with [9] |
| 9 | link.springer.com s41265-016-0028-0 (Glaser & Risius) | curl | no abstract text returned | Not accessible |
| 10 | Suhonen Lennkh Perez backtest overfitting (2 searches) | WS | Alpha Architect, CXO, Portfolio123-hosted PDF, Aalto portal | Used: Portfolio123 copy of the JPM article [11]; blogs rejected; Aalto pages returned no text |
| 11 | Apesteguia Oechssler Weidenholzer Copy trading Management Science | WS + EconPapers | abstract | Used: [9] |
| 12 | expert advisors MetaTrader signal providers performance survivorship academic (extended) | WS | only blogs, forums, vendor pages | Rejected all: no academic or regulator source on EA / MQL5 signal outcomes exists in results |
| 13 | EFMA 2015 "A Primer on Social Trading Networks" PDF | curl | HTTP 404 | Not accessible (lead) |
| 14 | SSRN 3108422, ScienceDirect S106297691730248X | curl | Elsevier/SSRN bot block | Not accessible; abstract taken from IDEAS instead |
| 15 | IDEAS finlet v108 2026 (Nasr et al.) | curl | abstract | Used: [7] |
| 16 | IDEAS finana v46 2016 (Oehler et al.) | curl | abstract | Used: [6] |
| 17 | Kakhbod et al. Finfluencers | WS + IDEAS (two versions) | abstracts SFI 2023, CEPR 2025 | Used: [10] (SFI abstract, numbers); CEPR version consistent |
| 18 | SEBI algo trading individuals share of profits FY26 (extended) | WS | press, blogs | Rejected (press); led to SEBI PDFs |
| 19 | social trading signal providers performance persistence eToro (extended) | WS | Dorfleitner et al. 2018, Nasr et al. 2026, EFMA primer | Used: [5], [7] |
| 20 | "To follow or not to follow" journal | WS + IDEAS | QREF 70 (2018) abstract | Used: [5] |
| 21 | sebi.gov.in algo FY26 study | WS | SEBI PDFs 1787233506209 and 1787233601328 | Used: [2], [3] |
| 22 | D'Acunto Prabhala Rossi robo-advising | WS + EconPapers (RFS and CESifo versions) | abstracts | Used: [13], [14] |
| 23 | SEBI 1787233601328.pdf (trading behaviour) | curl + pdftotext | full text, 53 pages, no algo split | Used: #5 (persistence) |
| 24 | SEBI 1787233506209.pdf (profitability) | curl + pdftotext + page render p. 41 | full text, 91 pages, section 6.18, Chart 20 | Used: #3, #4; bar colours read from the rendered page |
| 25 | Quantopian paper, mql5-hosted copy (as in run 10/0300) | curl + pdftotext | full text | Used: [12], marked copy; noted OOS is simulated |
| 26 | **Counter:** retail investors algorithmic trading outperform manual traders (extended) | WS | Utah lab paper, SSRN thesis, broker page "11 % a year" | Used: Utah lab paper [16] as counter-evidence; SSRN student thesis rejected; broker marketing claim rejected (no study named) |
| 27 | **Counter:** copy trading leaders outperform persistence net of fees | WS | KuCoin blog, AInvest | Rejected: exchange marketing; their own numbers point the other way (under half of followers profitable) |
| 28 | ASIC report retail CFD clients copy trading automated trading | WS | ASIC REP 828 (Jan 2026) | Used: [1] |
| 29 | ASIC REP 828 PDF | curl + pdftotext | full text, Table 11 algorithmic trading and copy trading outcomes | Used: #1, #2 |
| 30 | Barber, Lee, Liu, Odean 2009 RFS | WS + Odean faculty page PDF | published version (journal pagination, JEL codes) | Used: [4] |
| 31 | AMF copy trading / automated trading study 2024 2025 | WS | AMF 2014 Forex/CFD letter (89 % losers), consumer pages | Rejected: no automated split, data 2009-2012, already covered by ESMA/ČNB in run 10/0300 |
| 32 | **Counter:** trading bots retail crypto users returns peer-reviewed | WS | ICIS 2022 paper (bots raise human traders' returns as market makers), arXiv, vendor blog | Rejected: measures bots as market makers or exchange-wide effects, not retail bot users' net results; vendor claim rejected |
| 33 | Utah lab paper PDF | curl + pdftotext | full text (working paper, 2024) | Used: #17 counter-evidence |
| 34 | Self-check re-fetch: ASIC PDF, SEBI profitability PDF (first fetch truncated, re-fetched), JPM copy, RFS 2009 | curl | all quoted figures present | Confirmed, see README Self-check |
| 35 | **Self-check counter:** retail automated trading accounts profitable majority "expert advisors" OR "trading robots" regulator 2024 2025 | WS | vendor pages, one lab review, Quantopian again | Nothing credible in favour; rejected (vendor / unverified) |
