# Search log, run 20261217T0600_DA-Leverage-Cannot-Beat-BH (2026-12-17)

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | HTTP status checks of AQR TSMOM xlsx, FRED GS10, French zip (before pre-registration, status only) | all 200 | used to fix the data plan; no content read before the start commit |
| 2 | Web: Asness Frazzini Pedersen "Leverage Aversion and Risk Parity" FAJ 2012 pdf | AQR PDF, RePEc, CFA page | used: AQR PDF (published article with journal header) [6] |
| 3 | Web: Anderson Bianchi Goldberg "Will My Risk Parity Strategy Outperform?" (counter-evidence) | RePEc, CFA, Berkeley CDAR PDF | used: RePEc abstract [7]; CDAR PDF host unreachable (502); escholarship PDF empty |
| 4 | Web: WisdomTree Global Efficient Core UCITS factsheet (live levered 90/60) | third-party data sites only (finanzfluss, finanzen.net, extraetf) | rejected: aggregator sites not allowed; official page not found in results |
| 5 | Web: Hurst Ooi Pedersen century of trend-following | Scribd copies, Janus Henderson | rejected copies; AQR JPM PDF opened directly [8] |
| 6 | Web: NTSX performance since inception | WisdomTree official page | not accessible: Cloudflare block for scripts; fetch tool denied by the session's permission check; not retried by other means |
| 7 | Web: RPAR risk parity ETF 2022 factsheet (counter-evidence: live risk parity in 2022) | SEC N-CSR, aggregators | SEC requires a declared automated user agent with contact details; not opened (no personal data sent); aggregators rejected |
| 8 | Web: CME equity index futures implied financing | CME articles | not accessible: CME blocks scripted access under its terms; not retried |
| 9 | Web: Babu et al. "You can't always trend when you want" | thread summaries, blogs | rejected: no primary copy found |
| 10 | Web: Novy-Marx Velikov "Betting against betting against beta" (counter-evidence to BAB leverage) | RePEc, author PDF | used: RePEc abstract [9] |
| 11 | Web: leveraged ETF volatility decay, Cheng and Madhavan | JOIM PDF link | not accessible (HTML login page) |
| 12 | Web: BIS equity futures basis implied financing | Berkeley CDAR implied financing rate, NBER w26773 | not accessible (CDAR unreachable, NBER returned HTML) |
| 13 | Web: risk parity performance 2022 leverage loss study (counter-evidence) | MSCI blog, CAIA, LinkedIn, vendor articles | rejected: vendor blogs and a master's thesis summary; no peer-reviewed source; own 2022+ rows used instead |
| 14 | IBKR Ireland interest rate page (rendered with Playwright) | rates and NAV examples, 11 Dec 2026 | used [10] |
| 15 | Self-check counter-search: "trend following overlay equity portfolio out-of-sample after 2010 underperformance net of costs" | see README Self-check | see README |
