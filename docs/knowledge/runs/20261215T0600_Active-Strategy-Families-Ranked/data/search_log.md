# Search log, run 20261215T0600_Active-Strategy-Families-Ranked

All times 2026-12-15, Europe/Prague. "Used" = cited in Key findings; "rejected" = not cited, with reason.

| # | Query or URL | Result | Decision |
|---|--------------|--------|----------|
| 1 | web search: Huang Li Wang Zhou "Time series momentum: Is it there?" JFE | EconPapers record, core.ac.uk copy | core.ac.uk PDF returned HTTP 403; used EconPapers abstract (row 4) |
| 2 | web search: Novy-Marx Velikov "Betting against betting against beta" | author PDF on rochester.edu | used (row 10), working-paper version Nov 2018 |
| 3 | web search: Cederburg et al. "On the performance of volatility-managed portfolios" | author-hosted published JFE PDF (lehigh.edu) | used (row 11), full text |
| 4 | web search: Hurst Ooi Pedersen "A Century of Evidence on Trend-Following Investing" pdf | AQR page (PDF link returned a 0-page stub), JPM version hosted on a Yale course site | used Yale-hosted JPM copy (row 1), marked third-party copy; Exhibit 1 read from the rendered PDF page image |
| 5 | curl core.ac.uk/download/287750773.pdf (and /pdf/ variant) | HTTP 403 | not accessible |
| 6 | web search: SG Trend Index annual returns 2010-2024 | only trade-press articles (thefullfx, S&P blog) | rejected: secondary press, no primary index data |
| 7 | curl barclayhedge.com BTOP50 and CTA index pages; SG prime services indices page | Cloudflare / Incapsula block | not accessible; no live CTA index data from the provider |
| 8 | web search: MSCI World Momentum Index factsheet | msci.com document links | curl returned a bot challenge page; a browser workaround was not used; not accessible. Replaced by iShares UCITS ETF factsheets (live fund NAV) |
| 9 | web search: iShares Edge MSCI World Momentum Factor UCITS ETF factsheet | blackrock.com factsheet (IWMO, USD Acc, Nov 2026) | used (rows 8, 9) |
| 10 | blackrock.com factsheet URL variants for IWQU, IWVL, MVOL, SWDA, IWRD | PDFs for IWQU, IWVL, MVOL, SWDA, IWRD (several slugs 404) | used IWQU, IWVL, MVOL, SWDA (rows 8, 9); IWRD not needed (same index as SWDA, higher TER) |
| 11 | web search: Cboe PUT BXM performance vs S&P 500 | Wikipedia, Cboe press releases, plansponsor, Ennis Knupp summary | rejected as evidence (secondary or exchange-promotional); went to primary data instead |
| 12 | cdn.cboe.com daily price history CSV for PUT, BXM, SPX, SPXTR | PUT, BXM, SPX downloaded; SPXTR access denied | used (row 13) with SPX price index as a conservative stand-in (no dividends) |
| 13 | web search: Cboe PutWrite methodology | Cboe methodology PDF | used (row 12) |
| 14 | web search: Bhardwaj Gorton Rouwenhorst "Fooling some of the people" | EconPapers RFS record, Yale ICF WP | NBER PDF 403; Yale ICF working paper PDF opened (full text) and RFS abstract opened; used (row 2) |
| 15 | web search (counter): managed futures performance after 2008, "lost decade" | UCC working paper (Hutchinson, O'Brien 2014), trade press, AQR white paper | UCC paper used (row 3); trade press rejected; AQR white paper rejected (manager marketing, no post-2009 data) |
| 16 | EconPapers abstracts: Daniel & Moskowitz JFE 2016; Moskowitz, Ooi, Pedersen JFE 2012 | abstracts | used (rows 5, 6) |
| 17 | EconPapers abstract: Koijen, Moskowitz, Pedersen, Vrugt JFE 2018 (carry) | abstract | used (row 14) |
| 18 | web search: managed futures UCITS ETF Xetra | iMGP press release, RankiaPro, HedgeNordic, ETF Express | used the iMGP official press release (row 15); trade press rejected |
| 19 | web search (opposite answer, pro-momentum): Jegadeesh Titman 2001 post-publication momentum | EconPapers JF record | used abstract (row 7) |
| 20 | Self-check counter search: "evidence trend following managed futures beat equity index return 2010-2025 net of fees" | Wealth Management article, AQR "Demystifying Managed Futures", arXiv 2607.19497 and 2510.23150 (abstracts opened) | rejected: press article not allowed; AQR manager material; both arXiv preprints are about trend-system design and horizon weighting, none reports net-of-fee returns above an equity index after 2009. Conclusion unchanged |
