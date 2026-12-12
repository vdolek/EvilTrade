# Search log, run 20261212T1200_Minimal-Safe-Bot-Architecture

All lookups on 2026-12-12 (Prague, about 12:05 to 12:45). "curl" = raw page fetched and converted to
text with a local HTML stripper or `pdftotext`; numbers and quotes were read from that raw text.

| # | Query or URL | What it returned | Used / rejected and why |
|---|--------------|------------------|-------------------------|
| 1 | Repo: runs 20261211T1200, 20261212T0300, 20261212T0600 (README, data/sources.md) | Prior facts: IP restriction option on Trading 212 keys, non-idempotent market-order endpoint, "inform then user enters" design C, IBKR weekly re-login | Context only; marked unreviewed where used |
| 2 | curl helpcentre.trading212.com/hc/en-us/articles/14584770928157-Trading-212-API-key | Full article: selectable permissions incl. read-only, IP restrictions, secret shown once, instant permanent deletion | Used [1] |
| 3 | curl docs.trading212.com/api | API reference landing page: environments, IP restrictions, Basic auth | Used [2] |
| 4 | curl docs.trading212.com/_bundle/api.json?download (OpenAPI v0, sha256 prefix 2d5fb75a74e0b654) | 22 operations; scopes in 403 responses (orders:execute, orders:read, pies:write, ...); no deposit, withdrawal or transfer operation | Used [2] |
| 5 | Counter-search: grep of docs text and OpenAPI bundle for "withdraw", "transfer", "deposit" | Docs text: no match. Bundle: only as enum values of the transaction-type field in history responses; no operation | Used as evidence of absence for [2] (hypothesis that a key cannot move money out survives) |
| 6 | curl trading212.com/legal-documentation/API-Terms_EN.pdf (sha256 prefix 12a47904fda882e4) | API Terms 12.11.2026, cl. 2.1 to 2.4, 3.1 on key security and liability | Used [3] |
| 7 | WebSearch "helpcentre.trading212.com two-factor authentication 2FA" | Help-centre articles plus forum posts | Help-centre article opened (#8); forum posts rejected (not trusted sources) |
| 8 | curl helpcentre.trading212.com/hc/en-us/articles/360012415617 | 2FA mandatory, trusted device, controls on withdrawals from new devices | Used [4] |
| 9 | WebSearch: Interactive Brokers TWS API "Read-Only API" setting | IBKR docs pages | Opened #10, #11 |
| 10 | curl interactivebrokers.com/docs/tws-api/doc/api-settings.md | "Disable Read-Only API" needed for trading | Used [5] |
| 11 | curl interactivebrokers.github.io/tws-api/initial_setup.html | Read-only enabled by default as precaution; order info not available in read-only mode | Used [5] |
| 12 | curl interactivebrokers.com/docs/llms.txt, then .../notes-limitations/supported-two-factor-authentication-2-fa.md | 2FA required for all users; "API does not support account management" | Used [6] |
| 13 | WebSearch: IBKR "Order Precautionary Settings" API "Bypass" size limit | IBKR docs plus a NinjaTrader forum thread | Opened #14; forum rejected |
| 14 | curl IBKR docs tws-settings/order-precautions.md and protobuf/api-precautions-config.md | Bypass switches for API order precautions | Used [7] |
| 15 | Counter-search (IBKR safer than assumed?): WebSearch IBKR add user restricted permissions read-only | IBKR docs and campus pages | Opened #16 |
| 16 | curl interactivebrokers.com/docs/web-api/authentication/additional-security-features.md | IP restrictions per username; Pre-Trade Compliance can block a user from trading (page says both "institutional clients" and "Available to all IBKR customers") | Used [8]; internal inconsistency noted, so low on the PTC point |
| 17 | WebSearch: GitHub docs push protection secret scanning public repositories | docs.github.com pages | Opened #18 |
| 18 | curl docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns | Free scanning on public repos; generic pattern http_basic_authentication_header (Medium); no Trading 212, Interactive Brokers, Binance, Kraken, Coinbase or Alpaca provider pattern (string count 0) | Used [9] |
| 19 | curl docs.github.com/en/code-security/secret-scanning/introduction | Landing page, no extra facts | Rejected (nothing beyond #18) |
| 20 | WebSearch: OWASP Secrets Management Cheat Sheet environment variables | Secondary blogs (Trend Micro, a CWE write-up, a low-quality page) | Blogs rejected; went to OWASP original (#21) |
| 21 | curl cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html | Sections 2.7, 8, 9.2: avoid env vars where feasible; revoke, rotate, delete; history rewrite caveat | Used [10]. Counter-evidence to pre-registered "environment variables are fine" |
| 22 | WebSearch "How Bad Can It Git" NDSS Meli | NDSS paper page and PDF | Opened #23; blog summary rejected |
| 23 | curl ndss-symposium.org/.../ndss2019_04B-3_Meli_paper.pdf | Full text: median discovery 20 seconds; >100,000 repos; no monitored repo rewrote history | Used [11] |
| 24 | curl sre.google/sre-book/monitoring-distributed-systems/ | Full chapter: actionable pages, simple rules, black-box symptom monitoring | Used [12] |
| 25 | curl eur-lex.europa.eu CELEX:32017R0589 (two URL forms, two user agents) | HTTP 202 with an empty body, then an AWS WAF challenge page | Not accessible; went to #26 |
| 26 | curl legislation.gov.uk/eur/2017/589/article/12/adopted and article/15/adopted ("Original (As adopted by EU)") | Art. 12 kill functionality, Art. 15 pre-trade controls | Used [13] as third-party copy (cap medium) |
| 27 | curl sec.gov/files/litigation/admin/2013/34-70694.pdf | 403 to curl | Then fetched by the WebFetch tool, which saved the original PDF bytes; text extracted locally with pdftotext (raw text, not the tool's summary). Used [14] |
| 28 | Counter-search (is human confirmation a real safeguard?): WebSearch Parasuraman Manzey 2010 complacency automation bias | PubMed, TU Berlin repository, ResearchGate | PubMed HTML returned 203 with no abstract; abstract read via NCBI E-utilities efetch (#29). ResearchGate rejected (third-party copy) |
| 29 | curl eutils.ncbi.nlm.nih.gov efetch PMID 21077562 | Abstract text | Used [15] (abstract only, cap medium) |
| 30 | Self-check counter-search: WebSearch "Trading 212 API key" compromised unauthorized orders | See README Self-check | Recorded in Self-check |
