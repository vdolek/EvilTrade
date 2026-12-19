# Search log (run 20261219T0600_DA-Small-Cap-Momentum-Beats-BH), 2026-12-19

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | WebSearch "Xetra Liquidity Measure SDAX shares bps monthly statistics" | Deutsche Börse press releases 2008–2010; XLM for MDAX only, old | rejected: older than 12 months, no SDAX figures |
| 2 | WebSearch "European small cap bid-ask spread by market capitalisation ESMA statistics" | Euronext market-quality PDFs 2014–2017, EFFAS deck, SEC US paper | Euronext 2017 opened (#4); others not used |
| 3 | WebSearch "iShares Edge MSCI Europe Momentum Factor UCITS ETF factsheet" | iShares factsheets | used: [S8] (raw PDF) |
| 4 | euronext.com market_quality_201709.pdf (pdftotext -layout and -raw) | spread row has 5 values for 6 columns; SME column cannot be assigned | rejected: ambiguous layout, 2017 data |
| 5 | WebSearch "Euronext market quality 2025 pdf" ; guessed URLs 2018–2025 | only 2012–2017 files; newer URLs 301 | rejected (stale) |
| 6 | WebSearch "Frazzini Israel Moskowitz Trading Costs 2018" | SSRN abstract, press summaries | SSRN 403; not used (lead) |
| 7 | WebSearch (extended) "quoted bid-ask spread European small caps bps size decile" | arXiv 2003.10353, Oxera/EC summary | used: [S2] |
| 8 | arxiv.org/pdf/2003.10353 | full text, Table 6 by cap group | used [S2] |
| 9 | WebSearch "Deutsche Börse cash market statistics XLM MDAX SDAX 2025 2026" | volume releases only | rejected: no spread data |
| 10 | WebSearch "Israel Moskowitz 2013 role of shorting" ; AQR PDF | AQR summary (abstract) | used [S11], abstract only |
| 11 | WebSearch "momentum transaction costs European stocks net small caps" (counter-evidence, both sides) | Springer FMPM paper (winners-only profitable after costs), CEPR DP10804 (mid-size momentum survives costs), UK studies | Springer and CEPR full text not accessible (redirect / 403); leads only |
| 12 | WebSearch "Size and Momentum Profitability in International Stock Markets pdf" | RePEc, SFI pages; SSRN 403 | not accessible; lead |
| 13 | WebSearch "Daniel Moskowitz Momentum crashes pdf" ; NBER w20439 | NBER returned 403 | not accessible; crash risk shown with own data instead |
| 14 | Novy-Marx and Velikov author PDF | full text | used [S7] (turnover with buy/hold spread) |
| 15 | IBKR Ireland European commissions page (raw HTML) | Tiered 0.05 %, min EUR 1.25 | used [S4] |
| 16 | French Data Library: Europe 25 ME×Prior, Europe 6 ME×Prior, Europe and Developed 3 factors | CSV, 202610 database | used [S1] for M1 (pre-registered) |
| 17 | WebSearch "Oxera 2020 Primary and secondary equity markets in the EU bid-ask spread" ; Oxera PDF; FESE Liquidity Matrix 2025 PDF | Oxera full text has spreads by cap band; FESE has no numeric spreads | used [S3]; FESE rejected (no figures) |
| 18 | WebSearch French FTT 0.4 % ; legifiscal.fr ; bofip URL (404) ; legifrance (403) | rate 0.4 % since 1 Apr 2025 (professional journal) | used [S6] as secondary; a 2026/2027 rate change proposal seen in a search snippet is unverified |
| 19 | WebSearch Spain/Italy FTT ; IBKR KB 4017 (HTTP 500) ; IBKR campus (403) | snippets only | rejected for numbers; Spain/Italy rates used only as an assumption |
| 20 | gov.uk/tax-buy-shares | 0.5 % SDRT | used [S5] |
| 21 | Vanguard VWCE factsheet 30 Nov 2026 | 5-year USD return | used [S9] |
| 22 | FRED DEXUSEU (403) ; ECB EXR API | ECB reference rates | used [S10] |
| 23 | Self-check counter-evidence search: "long-only momentum European small and mid caps net of transaction costs outperformance out-of-sample 2010s" | same Springer/CEPR leads, a large-cap European long-only factor study, Portuguese study | no accessible post-2010 net-of-cost evidence for the book; conclusion unchanged |
