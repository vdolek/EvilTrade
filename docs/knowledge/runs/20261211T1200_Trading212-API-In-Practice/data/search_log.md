# Search log: 20261211T1200_Trading212-API-In-Practice

All lookups on 2026-12-11 (Europe/Prague, about 12:08 to 12:55). "Used" means the source supports
a Key findings row or the Analysis. Raw text was read with curl + a local HTML/PDF-to-text
step (pdftotext), never from a summarising tool.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | https://docs.trading212.com/api (curl) | 200, Redocly page; general info, rate limiting, API limitations | Used [3] |
| 2 | https://docs.trading212.com/page-data/shared/api-docs-api.json.json | 200, page data incl. endpoint list and per-endpoint 429 texts | Used to list endpoints; text read from rendered operation pages (#3) |
| 3 | docs.trading212.com/api/orders/{placemarketorder, placelimitorder, placestoporder, placestoporder_1, orders}, /api/instruments/instruments, /api/accounts/getaccountsummary, /api/positions/getpositions, /api/historical-events/requestreport, /api/pies-(deprecated) | 200 each | Used [4] (order types, time validity, rate limits, quantity-only, Pies deprecated) |
| 4 | https://t212public-api-docs.redoc.ly/ | redirects to a login page | Rejected (old docs host, login) |
| 5 | https://www.trading212.com/legal-documentation/API-Terms_EN.pdf (link from the API docs "Useful Links") | 200, PDF 11 pages, "last updated and published on 12.11.2026", sha256 12a47904...5c9 | Used [1] (decision-changing) |
| 6 | web.archive.org snapshot of API-Terms_EN.pdf (2025-04-15) | availability API listed it; download denied by this session's tool policy | Not accessed; lead for a later run (did older API Terms contain the prohibition?) |
| 7 | helpcentre.trading212.com article 14584770928157 "Trading 212 API key" | 200 | Used [5] (live order types, key permissions, IP restriction) |
| 8 | Help-centre article 360007308078 "Can I change my account's primary currency?" | 200 | Used [6] |
| 9 | Help-centre article 360008603397 "Can I have two accounts on the platform?" | 200 | Used [6] (one account only) |
| 10 | Help-centre search API (Zendesk) queries: "base currency", "account currency", "AutoInvest", "minimum order", "Czech", "API", "fractional shares", "CZK", "koruna", "available currencies", "Transaction minimums" | 200, article lists | Used to find articles #11 to #16 |
| 11 | Article 11700242769565 "How do I select my Trading 212 account currency?" | 200 | Used [6] (currencies vary by location; points to website page) |
| 12 | Article 12933782261917 "What are the supported countries?" | 200 | Used [7] (Czech Republic -> Trading 212 Markets Ltd.) |
| 13 | Article 34159237080861 (currency per order, Invest) and 11669719976093 (multi-currency, supported currencies incl. CZK and EUR) | 200 | Used [6] (Pies primary currency only; currencies may differ by residence) |
| 14 | Article 9511997937437 "Can I trade with fractional shares?" | 200 | Used [9] |
| 15 | Articles 360014192518 (AutoInvest time), 30668804460061 (AutoInvest payments), 30661163244317 (Pies intro), 17861030897821 (funds in main currency) | 200 | Used [10] (AutoInvest 07:00 GMT, free funds for Trading 212 Markets Ltd clients, Pie orders in primary currency); 17861030897821 background only |
| 16 | https://www.trading212.com/terms, /terms/transaction-minimums, /legal-documentation (index) and guessed PDF paths without region folder | 403 "Access Denied" | Not accessible. The "Transaction minimums" page (base currencies per country, minimum order values) remains unverified |
| 17 | Help-centre search results scanned for "legal-documentation/" links | list of regional PDF paths | Used to find the Cyprus-entity documents (#18) |
| 18 | trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf | 200, 66 pages, last updated 07.08.2026 | Used [2] (decision-changing: clause 5.1, 4.8, 12.11, 20.1, definitions) |
| 19 | .../cy/invest/Pies-and-AutoInvest-Terms_EN.pdf | 200, 12 pages, last updated 02.12.2026 | Used [11] |
| 20 | .../cy/common/Order-Execution-Policy_EN.pdf | 200, 18 pages, last updated 08.10.2026 | Used [12] (systematic internaliser; detail left to run 1500 slot Q-015) |
| 21 | .../cy/common/Disclosure-Notice_EN.pdf | 200 | Downloaded, not needed for a finding |
| 22 | WebSearch "Trading 212 API terms "Algorithmic Trading" prohibited bot" (counter-evidence: is automation actually allowed?) | API-Terms PDF, a community forum thread, a Scribd copy, a GitHub "trading212-labs/agent-skills" README, unrelated SEBI orders | Forum and Scribd rejected (not trusted / third-party copy); README read as a lead (#24); nothing found that permits algorithmic trading |
| 23 | WebSearch "Trading 212 public API automate trading strategy allowed beta 2026" (counter-evidence) | affiliate guide, PyPI wrappers, forum pages, the same README | Rejected (affiliate sites, unofficial wrappers, forum). No official statement allowing automated strategies |
| 24 | https://cdn.jsdelivr.net/gh/trading212-labs/agent-skills@master/README.md | 200; plugin that lets AI agents place market, limit, stop orders on demo and live | Used only in the Analysis as a counter-argument; affiliation with Trading 212 not verified (GitHub API access to that repository refused in this session) |
| 25 | EUR-Lex MiFID II 2014/65/EU (CELEX 32014L0065, consolidated 02014L0065-20250117, ELI page) for the definition of algorithmic trading, Art. 4(1)(39) | 202 with empty body / challenge page, three attempts | Not accessible; comparison with the MiFID definition rests on the Trading 212 wording only |
| 26 | Self-check: re-download of API Terms PDF, Invest Terms PDF and docs page; diff against quote archive | identical sha256 / same text | Confirmed (see README Self-check) |
| 27 | Self-check counter-evidence WebSearch "Trading 212 API algorithmic trading human approval allowed support answer" | see README Self-check | see README |
