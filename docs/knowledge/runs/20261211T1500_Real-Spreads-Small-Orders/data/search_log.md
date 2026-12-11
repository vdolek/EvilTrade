# Search log, run 20261211T1500_Real-Spreads-Small-Orders

All on 2026-12-11. "Used" = cited in the README; "rejected" with reason.

| # | Query or URL | Returned | Decision |
|---|--------------|----------|----------|
| 1 | curl Trading 212 Order Execution Policy PDF (CY entity, from run 1200) | 200, full text | Used [1] |
| 2 | curl xtb.com legal-documentation pages (cz, cy, en, int) | 404 | Rejected (not found) |
| 3 | Web search: "XTB order execution policy pdf stocks ETF OMI execution venue" | XTB UK, CY CFD, Belize, 2018 policies | Leads only; UK/CY/Belize entities do not serve Czech clients |
| 4 | Web search: "Interactive Brokers Ireland order execution policy best execution pdf venues ETF" | IBIE policy page | Used [5] |
| 5 | Web search: "Regulation (EU) 2024/791 Article 39a ... 30 June 2026" | ESMA rulebook, law-firm summaries | ESMA used [7]; law-firm blogs rejected (secondary, not needed) |
| 6 | curl EUR-Lex CELEX:32024R0791 HTML | HTTP 202, empty body | Not accessible; ESMA copy of the article used |
| 7 | curl ESMA Art. 39a page | Full article text | Used [7] |
| 8 | Web search: XTB S.A. Order Execution Policy OMI 2026 | French XTB S.A. policy 05/01/2026 among others | Used [2] |
| 9 | Web search (Czech): "XTB pravidla provádění pokynů akcie ETF OMI místo výkonu pdf" | CZ 2018 policy, CZ 2023 venue report, CZ terms, finhacker article | CZ policy used [3]; 2023 venue report read (CFD classes only, not needed); terms PDF 403; finhacker rejected (media) |
| 10 | curl XTB CZ basic information PDF | Full text | Used [4] |
| 11 | curl IBIE execution policy page | Full text, no date | Used [5] |
| 12 | Web search: "Xetra Liquidity Measure ETF monthly statistics per ETF spread bps IE00BK5BQT80" | Xetra XLM pages, press releases | Led to the statistics page |
| 13 | Web search: "payment for order flow Germany retail execution quality neobroker study ..." | BaFin 2022 page, WHU study, Muenster page, FRL 2025 | WHU used [13]; FRL abstract used [14]; Muenster page had no results text; BaFin 2022 page 404 |
| 14 | curl BaFin 2022 PFOF study news page | 404 | Not accessible |
| 15 | Web search (bafin.de): BaFin PFOF study 2022 | BaFin 2026 supervisory statement and news | Used [8], [9] |
| 16 | Deutsche Börse statistics page and monthly xlsx files Jan to Oct 2026 | 10 files | Used [10]; XLM methodology PDF (2002) read for definition only |
| 17 | curl AFM news page and paper PDF (version 2, March 2022) | Full text | Used [11] (also the opposite-direction check: PFOF venue costs) |
| 18 | Web search (counter-evidence): "CySEC OR FCA fine Trading 212 best execution OR order execution" | Forum reviews, fines against other brokers | No sanction against Trading 212 found; forum and news sites rejected (not allowed as evidence) |
| 19 | Web search: Schwarz et al. "The Actual Retail Price of Equity Trades" | EconPapers, SSRN, IDEAS | EconPapers abstract used [12]; SSRN not opened (403 from container in earlier runs) |
| 20 | Web search (counter-evidence, self-check): "retail ETF orders Europe execution cost small orders wider than exchange spread study systematic internaliser markup evidence" | efl LS Exchange abstract, ESMA Art. 15, FCA handbook, 2007 simulation, CFA blog | efl abstract used [15]; others rejected (rules text not needed, pre-MiFID simulation, blog) |
| 21 | Web search (counter-evidence): "ESMA 2025 OR 2026 report retail order execution quality ETFs systematic internaliser spreads small orders Europe" | Law-firm summaries of ESMA RTS reports, student thesis | Rejected (secondary; no execution-quality data) |
| 22 | Web search: "Trading 212 help centre Invest spread no spread price shown reference exchange market hours" | Community forum threads, help-centre index pages | Rejected (forum not allowed; help-centre articles not opened) |
| 23 | curl IBKR spot currency commissions page | Full text | Used [6] |
| 24 | curl CNB daily FX fixing (EN and CS) | No response | Not accessible; FX rate for the USD 2 minimum stated as own approximation |
| 25 | Self-check: re-download [1], [10] October file, [11] | Text matches the archive | Confirmed |
