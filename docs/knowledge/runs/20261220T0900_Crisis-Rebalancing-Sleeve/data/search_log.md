# Search log, run 20261220T0900_Crisis-Rebalancing-Sleeve

All searches and lookups on 2026-12-20 (Prague). "Used" = cited in README; "rejected" = with reason.

| # | Query or URL | What it returned | Decision |
|---|--------------|------------------|----------|
| 1 | WebSearch: `"buy the dip" strategy cash reserve drawdown deploy versus buy and hold study` | AQR "Hold the Dip" (2025), Estrada "Buy the Dip? Not So Fast" (IESE, 2026), Coutts, Alpha Architect, Standard Chartered, blogs | AQR and Estrada opened (rows #1, #2); Coutts (bank marketing), blogs, skills.sh rejected (not trusted sources under PROTOCOL 4.1) |
| 2 | WebSearch: `Hallerbach "Disentangling rebalancing return" Journal of Asset Management` | IDEAS/RePEc record, CXO summary | IDEAS abstract opened (row #6); CXO rejected (secondary blog) |
| 3 | WebSearch: `Dichtl Drobetz Wambach "Testing rebalancing strategies ..."` | EconPapers, EconBiz, EFMA 2012 PDF, CFR PDF | EFMA and CFR links returned HTML, not the PDF (not accessible); EconPapers abstract of the FMPM 2014 version opened (row #5) |
| 4 | curl AQR PDF (aqr.com) | 22-page PDF, raw text via pdftotext | used (rows #1) |
| 5 | curl Estrada PDF (blog.iese.edu/jestrada) | PDF, May 2026, raw text | used (row #2) |
| 6 | WebSearch (counter): `Mueller-Glismann 2024 buy the dip drawdowns 10% subsequent returns Goldman Sachs` | news reports of Goldman notes (Bloomberg, BNN, Investing.com, Business Insider) | rejected: only press coverage of bank notes, original notes not public; noted as lead ("BTD worked since 2010" per Estrada's review) |
| 7 | WebSearch: `Vanguard "Cost averaging: Invest now or temporarily hold your cash"` | Vanguard 2023 PDF; secondary repeats | Vanguard PDF opened (row #4); Wealthfront, Yahoo, Money.com rejected (secondary) |
| 8 | WebSearch (counter): `"buy the dip" outperforms buy and hold evidence crash rebalancing beats fully invested` | AQR again, S&P Global MI "Buying the dip" (single stocks 2002-2017), Irish Times / Bespoke, CapTrader (Kommer), evidenceinvestor | S&P Global PDF: curl returned HTML (not accessible, lead); Irish Times, CapTrader, evidenceinvestor rejected (secondary/broker blogs). The S&P result is about single stocks that fell relative to the index (short-term reversal), not index drawdowns |
| 9 | WebSearch: `Hayley "Dollar cost averaging" hindsight effects ...` | City Research Online (Hayley PhD thesis 2015 and 2010 report), FPA article Cho and Kuvvet 2015 | Hayley thesis opened (row #7); Cho and Kuvvet not opened (DCA lowers risk, consistent, not needed) |
| 10 | WebSearch: `Dichtl Drobetz Wambach "Where is the value added of rebalancing" ... abstract` | EconPapers record | opened (row #5) |
| 11 | DirectCase get_law ZDP § 8 and § 4 | rate limit of the tool reached | not accessible; replaced by #12 |
| 12 | zakonyprolidi.cz/cs/1992-586 (consolidated version 01.08.2026 to 31.12.2026, version 157) | raw HTML | used (rows #10, #11) |
| 13 | Kenneth French data library: F-F_Research_Data_Factors_daily, Developed_3_Factors (sha256 in inputs.sha256) | data | used (own backtest) |
| 14 | MSCI index level service, ACWI (892400) NETR CZK end of month 2000-12 to 2026-11 | data | used (own backtest) |
| 15 | CNB repo rate history (cnb.cz) | data | used (cash rate of the CZK sample) |
| 16 | WebSearch (counter, self-check): `"war chest" OR "dry powder" cash deploy after bear market outperform fully invested equities historical study` | White Coat Investor blog, T. Rowe Price 2026 "Turning sideline cash into opportunity", FPA 2010 paper on fund cash | T. Rowe Price opened (row #3, counter-evidence on conditional forward returns; vendor material, low); WCI rejected (blog; compares with a 75/25 mix, not with full investment); FPA paper not needed |
| 17 | Self-check re-downloads: Estrada PDF, AQR PDF, Vanguard PDF; grep of the archived quotes | all three quotes found verbatim | used (Self-check) |
