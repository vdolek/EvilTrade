# Search log, run 20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking

All searches and lookups on 2026-12-13 (Europe/Prague). Raw pages were downloaded with curl and
converted to text locally (`pdftotext -layout`, HTML tag stripping); numbers were read from that
raw text, not from search-engine summaries.

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | search: Dichev 2007 "What are stock investors' actual historical returns" dollar-weighted AER | RePEc, Michigan news, Keswani-Stolin abstract, City University PDF (Hayley) | Dichev full text not opened (AER paywall); used Hayley's accepted manuscript [5], which reports Dichev's and Keswani-Stolin's figures |
| 2 | search: Morningstar "Mind the Gap" 2025 investor return gap index funds allocation funds | Morningstar report page, FAJ 2026 critique | Used: FAJ abstract [4]. Morningstar report page (morningstar.com/business/insights/research/mind-the-gap-2025) returned HTTP 202 with empty body: not accessible |
| 3 | search: Giglio Maggiori Stroebel Utkus Five Facts / COVID | PNAS COVID paper on PMC | Used [9] (full text from ncbi.nlm.nih.gov/pmc). AER "Five Facts" not opened (not needed) |
| 4 | https://rpc.cfainstitute.org/.../bad-timing-does-not-cost-investors-funds-returns | FAJ 2026 article page with abstract | Used [4], abstract only (full text members / Taylor & Francis) |
| 5 | https://openaccess.city.ac.uk/id/eprint/6226/1/... | Hayley, accepted manuscript of JFQA 2014 | Used [5], full text |
| 6 | search: Bhattacharya Loos Meyer Hackethal "Abusing ETFs" | RePEc, HKUST summary, UTS closed repository | Used abstract [6] and HKUST summary [7]; academic.oup.com returned 403 |
| 7 | search: Hsu Myers Whitby "Timing Poorly" | TTU abstract record, Robeco and Firstlinks commentary | Rejected: only vendor commentary and a metadata record opened via search; not opened in full; listed as lead |
| 8 | search: Mind the Gap 2025 pdf allocation sector index | Morningstar AU and other secondary pages | Used Morningstar AU article [1] (2026 edition) |
| 9 | morningstar.com.au/insights/funds/... (Ptak, 14 Aug 2026) | Full article | Used [1] |
| 10 | morningstar.co.uk/uk/news/242413 | HTTP 403 | Not accessible |
| 11 | wealthmanagement.com article on Mind the Gap | Trade press copy of Morningstar figures | Rejected: secondary of a secondary; [1] is Morningstar's own text |
| 12 | american.edu "The Dark Side of ETFs and Index Funds" pdf | HTTP 404 | Not accessible |
| 13 | search: "Abusing ETFs" pdf SAFE working paper | No open full text | Lead only |
| 14 | search: 401(k) participants trading March 2020 Vanguard target-date | NBER w27438 (Blanchett, Finke, Reuter), trade press on Vanguard | Used NBER abstract via EconPapers [8]; nber.org returned 403 to every URL tried |
| 15 | search: Mitchell Utkus target-date funds portfolio choice | JPEF 2022 paper, Yamaguchi et al. "Winners and Losers" | Used Yamaguchi et al. working paper [12] (Pension Research Council PDF); mrdrc.isr.umich.edu returned 403 |
| 16 | pnas.org PDF | HTTP 403 | Used the PMC full text instead (same article) |
| 17 | search: D'Acunto Prabhala Rossi robo-advising | RFS 2019 record, CESifo WP 6907 | Used CESifo WP [13] (full text, abstract quoted) |
| 18 | search: Blanchett Finke Reuter portfolio delegation | EconPapers / IDEAS record | Used [8] |
| 19 | search (counter-evidence): managed futures / tactical funds investor return gap trend following flows | Morningstar "Oddball funds" article, other Morningstar pages | Used [3]: rule-based trend funds have a large investor gap (evidence that a rule product does not remove the gap) |
| 20 | morningstar.com/personal-finance/fund-investors-who-kept-it-simple-captured-more-return | Morningstar 2024 edition article (15 Aug 2024) | Used [2] |
| 21 | search: Elkind Kaminski Lo Siah Wong "When Do Investors Freak Out" | MIT DSpace record, trade press | Used author's accepted manuscript from MIT DSpace [11] (bitstream via DSpace API) |
| 22 | search: automatic investment plan investors return gap peer-reviewed | Morningstar 2017 global gap (via NAPA), FSR 2007 simulation | Rejected: trade-press summaries; FSR paper is a simulation, not behaviour data |
| 23 | search: Vanguard How America Saves 2021 trading 2020 | Vanguard press release (How America Invests), trade press | Used Vanguard release [10] as vendor data about its own clients (low) |
| 24 | corporate.vanguard.com press release 3 Dec 2020 | Full release | Used [10] |
| 25 | search: AMF retail investors COVID-19 | AMF study page and PDF | Opened AMF page print (27 Apr 2020): only says 150 000 clients bought SBF 120 shares for the first time; the underlying study was not opened. Not used (about new direct-share buyers, not low-frequency fund holders) |
| 26 | search: Keswani Stolin robustness | Abstract records | Not opened directly; Keswani-Stolin is cited only as reported in Hayley [5] |
| 27 | search (counter-evidence): investors abandon trend following strategy after underperformance | Practitioner blogs (Swedroe/etf.com, Reformed Broker, Advisor Perspectives, IBKR campus) | Rejected: blogs and practitioner commentary, not trusted sources (PROTOCOL 4.1) |
| 28 | search (counter-evidence, self-check): robo-advisor clients COVID crash panic selling less | Liu, Yang, Wen (POM 2023) via University of Minnesota news; trade press | Used UMN news [14] as secondary (paper itself returned 403 at experts.umn.edu); crossref confirmed DOI 10.1111/poms.14029 |
| 29 | MSCI ACWI index data, ECB CZK/EUR, Eurostat CZ 1M rate (fetch_data.sh of run 20261212T1500) | Monthly series 1999-01 to 2026-11 | Used for own calculation `panic_vs_overlay.py` |
| 30 | tools/benchmark.py --grid / --project | Cost-model grid | Used, `benchmark_runs.txt` |
