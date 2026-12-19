# Search log (20261219T1800_Final-Synthesis-Direction)

| # | Search or lookup | Result | Used / rejected, why |
|---|------------------|--------|----------------------|
| 1 | Repository: PROTOCOL.md, DECISIONS.md, INDEX.md, BENCHMARK.md, open-questions.md, plan 20261219T0000 | read | used: reviewed state of D1 to D7, Return-over-time rows |
| 2 | Today's runs 0300, 0600, 0900, 1200, 1500 (TL;DR, Implications; status complete, unreviewed) | read | used, marked unreviewed |
| 3 | curl spglobal.com SPIVA Europe year-end 2025 (article and PDF) | HTTP error page / 403 (also via WebFetch) | not accessible; lead for a later run (run 20261217T1100 archived its excerpts) |
| 4 | curl zakonyprolidi.cz 586/1992 | full text | used (#6) |
| 5 | curl IBKR Ireland futures Europe commissions | full page, Eurex micro line not isolated quickly | rejected: cost not decisive for this synthesis; reviewed rows suffice |
| 6 | curl AQR century of trend following (article page) | abstract | superseded by #7 |
| 7 | curl AQR JPM Fall 2017 PDF (Hurst, Ooi, Pedersen) | full text | used (#5) |
| 8 | curl davidhbailey.com deflated-sharpe.pdf | full text | used (#4) |
| 9 | WebSearch "SPIVA Europe year-end 2025 scorecard percentage of funds underperformed" | links only; snippet figures | rejected (snippet, page not accessible) |
| 10 | Counter-evidence: WebSearch "retail algorithmic trading individual investors outperform index net of costs evidence study" | Barber/Lin/Odean; Boehmer et al.; SEC comment letter; Seeking Alpha | used Barber et al. (#1, full text); Boehmer (order-flow predictability, no timing ability, no profit claim) noted; SEC comment letter and news rejected (advocacy / news) |
| 11 | Counter-evidence: WebSearch "managed futures trend following performance 2023 2024 2025 after fees ..." | news, blogs, Institutional Investor | rejected (secondary, marketing); notes 2023 losses and 2024/2025 dispersion for context only |
| 12 | Counter-evidence: WebSearch "momentum anomaly still profitable after transaction costs out-of-sample international evidence 2024 journal" | CEPR DP10804, Waikato thesis, others | used #7 and #8 via accessible pages |
| 13 | curl cepr.org DP10804 | blocked (754 bytes) | not accessible; opened RePEc copy of the same paper (#7) |
| 14 | WebSearch exact abstract phrase of DP10804 | RePEc, SSRN 2642185 | used RePEc abstract page (#7) |
| 15 | curl Waikato research commons record | abstract | used (#8) |
| 16 | ESMA 2018 CFD press release (URL from earlier runs) | full text | used (#2) |
| 17 | McLean & Pontiff, gwern copy (URL from earlier runs) | full text | used (#3), third-party copy; original at Wiley is paywalled |
| 18 | Self-check counter-evidence: WebSearch "individual investor systematic strategy beat MSCI World after taxes costs long-term evidence 2025 study" | provider article (multi-factor index beat MSCI World 1999–2025 pre-tax), Swedroe blog, GMO letter | rejected as evidence (promotional / blog); no credible study found that a retail systematic strategy beats a world index after tax |
| 19 | Self-check re-fetch of #1, #3, #6 and re-read of #5 | quotes found verbatim | confirmed |
| 20 | `tools/benchmark.py --grid` and `--project` (data/calc.sh), data/blend.py | outputs in calc.txt, blend.txt | used (#9 to #12) |
