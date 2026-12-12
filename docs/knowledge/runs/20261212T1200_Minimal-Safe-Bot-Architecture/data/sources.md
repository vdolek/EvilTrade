# Quote archive, run 20261212T1200_Minimal-Safe-Bot-Architecture

Short exact excerpts behind each Key findings row. All accessed 2026-12-12. Line breaks and
whitespace of the raw text are normalised; "..." marks an omission.

## [1] Trading 212 Help Centre, "Trading 212 API key"
URL: https://helpcentre.trading212.com/hc/en-us/articles/14584770928157-Trading-212-API-key (official page, undated in the raw HTML)

- KF 1: "The level of access is determined by the permissions you select when generating the key - for example, you may allow only read-only access (viewing account data) or grant additional permissions such as placing orders."
- KF 1: "Restrict access to trusted IPs (recommended) : limits access only to the IPs or CIDR ranges you provide."
- KF 3: "API Secret Key – this works like a password and will be shown only once after generation."
- KF 3: "Your API Keys (both the key and the secret) are immediately and permanently deleted from our systems. Access is Blocked: All services using those credentials will lose access instantly."

## [2] Trading 212 Public API reference (docs.trading212.com/api) and OpenAPI bundle
URL: https://docs.trading212.com/api ; https://docs.trading212.com/_bundle/api.json?download (info.version "v0", sha256 prefix 2d5fb75a74e0b654)

- KF 2: response 403 of POST /api/v0/equity/orders/market: "Scope( orders:execute ) missing for API key"; of GET /api/v0/equity/orders/{id}: "Scope( orders:read ) missing for API key".
- KF 2: the 22 operations are under /api/v0/equity/: account/summary, history/(dividends, exports, orders, transactions), metadata/(exchanges, instruments), orders (list, limit, market, stop, stop_limit, get, cancel), pies (6, deprecated), positions. No operation path or summary concerns deposits, withdrawals or transfers; the strings "WITHDRAW", "DEPOSIT", "TRANSFER" occur only as values of the transaction-type enum of the read-only history schema (own check of the bundle).
- KF 2 / 9: market order: "Important: In this beta version, this endpoint is not idempotent. Sending the same request multiple times may result in duplicate orders."
- KF 1: "IP Restrictions: For enhanced security, you can optionally restrict your API keys to a specific set of IP addresses from within your Trading 212 account settings."

## [3] Trading 212, API Terms (last updated 12.11.2026)
URL: https://www.trading212.com/legal-documentation/API-Terms_EN.pdf (sha256 prefix 12a47904fda882e4)

- KF 3, cl. 2.1, p. 2: "You should generate Keys with the minimum permissions necessary for your intended use."
- KF 3, cl. 2.3, p. 2: "We may treat any instruction authenticated with your Keys as given by you and may act on it accordingly."
- KF 3, cl. 2.4, p. 2: "If you have knowledge or reason to suspect that the security of your Keys or your API Client has been compromised, you must immediately delete the Keys as described on our Website and notify us in writing by emailing info@trading212.com. You remain responsible for all use of the API made with your Keys until those Keys are deleted by you."

## [4] Trading 212 Help Centre, "What is Two-Factor Authentication (2FA)?"
URL: https://helpcentre.trading212.com/hc/en-us/articles/360012415617 (official page)

- KF 4: "The Two-factor authentication is a mandatory extra layer of security in your Trading 212 account."
- KF 4: "Enhanced security - when you try to withdraw funds, access your account information, or use your 212 cards on a new device, you can control these actions from your trusted device."

## [5] Interactive Brokers, TWS API documentation: "TWS Configuration For API Use" and legacy "Initial Setup"
URLs: https://www.interactivebrokers.com/docs/tws-api/doc/api-settings.md ; https://interactivebrokers.github.io/tws-api/initial_setup.html (IBKR's own documentation site)

- KF 5: "Enable "ActiveX and Socket Clients" * Disable "Read-Only API""
- KF 5: "By default, "Read Only" is enabled as an additional precautionary measure. Information about orders is not available to the API when read-only mode is enabled."

## [6] Interactive Brokers, TWS API documentation, "Supported Two Factor Authentication (2FA)"
URL: https://interactivebrokers.com/docs/tws-api/doc/notes-limitations/supported-two-factor-authentication-2-fa.md

- KF 6: "Given the API does not support account management, certain 2FA methods are not supported."
- KF 6: "Two Factor Authentication (2FA) is required for all users at Interactive Brokers."

## [7] Interactive Brokers, TWS API documentation, "Order Precautions" and "ApiPrecautionsConfig"
URLs: https://www.interactivebrokers.com/docs/tws-api/doc/tws-settings/order-precautions.md ; https://www.interactivebrokers.com/docs/tws-api/protobuf/api-precautions-config.md

- KF 7: "In TWS – "Global Configuration" – "API" – "Precautions", you can enable the following items to stop receiving the order submission messages. * Enable "Bypass Order Precautions for API orders"."
- KF 7: "`bypassOrderPrecautions` | `bool` | If set to true, all order precautions will be bypassed and directly submitted without warning."

## [8] Interactive Brokers, Web API documentation, "Additional Security Features"
URL: https://www.interactivebrokers.com/docs/web-api/authentication/additional-security-features.md

- KF 8: "IBKR clients can add username-specific IP restrictions that apply to all `/iserver` (trading & market data) endpoints in the Trading Web API." ... "Allow 1-2 business days for the changes to take effect" ... "Availability: Option 1 is available to all IBKR customers".
- KF 8: "IBKR's Pre-Trade Compliance (PTC) tool is available to institutional clients. PTC can be used to apply trade-related rules and restrictions on either a per-user or per-account basis." ... "Block a user from placing trades entirely" ... "Availability: Available to all IBKR customers, including CP Gateway, OAuth 1.0a, and OAuth 2.0 clients." (the page states both)

## [9] GitHub Docs, "Supported secret scanning patterns"
URL: https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns

- KF 10: "Public repositories : Secret scanning runs automatically for free."
- KF 10: "Generic http_basic_authentication_header HTTP Basic Authentication credentials in request headers Medium"
- KF 10: "Whether a capability is available to you also depends on your plan and your repository's settings."
- KF 10: own string count in the raw page text: "Trading 212" 0, "trading212" 0, "Interactive Brokers" 0 (provider list rendered: e.g. "Alibaba Cloud AccessKey ID" present).

## [10] OWASP Cheat Sheet Series, "Secrets Management Cheat Sheet"
URL: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html

- KF 11, sec. 2.7: "Avoid passing secrets through environment variables where feasible, as environment variables risk exposure through process listing, child-process inheritance, crash dumps, and application diagnostic logs."
- KF 11, sec. 8.3: "Never be logged (must implement either an encryption or masking approach in place to avoid logging plaintext secrets)"
- KF 12, sec. 9.2: "Revocation: Keys that were exposed should undergo immediate revocation." ... "Secrets in code could have commit history for the exposure squashed to before the introduction of the secret, however, this may introduce other problems as it rewrites git history"

## [11] Meli, McNiece, Reaves, "How Bad Can It Git? Characterizing Secret Leakage in Public GitHub Repositories", NDSS 2019
URL: https://ndss-symposium.org/wp-content/uploads/2019/02/ndss2019_04B-3_Meli_paper.pdf (full text)

- KF 12, sec. V (time to discovery): "We found that the median time to discovery was 20 seconds, with times ranging from half a second to over 4 minutes, and no discernible impact from time-of-day."
- KF 12, abstract: "secret leakage is pervasive — affecting over 100,000 repositories — but that thousands of new, unique secrets are leaked every day."
- KF 12, sec. IV.E: "We found that none of the monitored repos had their history rewritten, meaning the secrets were trivially accessible via Git history."

## [12] Google, Site Reliability Engineering (book), ch. 6 "Monitoring Distributed Systems"
URL: https://sre.google/sre-book/monitoring-distributed-systems/ (full text)

- KF 13: "Every page should be actionable."
- KF 13: "Rules that generate alerts for humans should be simple to understand and represent a clear failure."
- KF 13: "black-box monitoring is symptom-oriented and represents active—not predicted—problems: "The system isn't working correctly, right now.""

## [13] Commission Delegated Regulation (EU) 2017/589 (RTS 6), Art. 12 and 15, original as adopted
URL (third-party copy): https://www.legislation.gov.uk/eur/2017/589/article/15/adopted and .../article/12/adopted ; original: https://eur-lex.europa.eu/eli/reg_del/2017/589/oj (not accessible, HTTP 202 / WAF challenge)

- KF 14, Art. 12(1): "An investment firm shall be able to cancel immediately, as an emergency measure, any or all of its unexecuted orders submitted to any or all trading venues to which the investment firm is connected ('kill functionality')."
- KF 14, Art. 15(1): "(a) price collars, ...; (b) maximum order values, which prevent orders with an uncommonly large order value from entering the order book; (c) maximum order volumes, ...; (d) maximum messages limits".
- KF 14, Art. 15(3): "After a pre-determined number of repeated executions, the trading system shall be automatically disabled until re-enabled by a designated staff member."

## [14] U.S. SEC, Order Instituting Administrative and Cease-and-Desist Proceedings, In the Matter of Knight Capital Americas LLC, Release No. 34-70694 (16 Oct 2013)
URL: https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf (full text; original PDF retrieved by a fetch tool, text extracted locally with pdftotext)

- KF 15, para. 17: "For the 212 incoming parent orders that were processed by the defective Power Peg code, SMARS sent millions of child orders, resulting in 4 million executions in 154 stocks for more than 397 million shares in approximately 45 minutes."
- KF 15, para. 19: "Knight's system sent 97 of these e-mail messages to a group of Knight personnel before the 9:30 a.m. market open. Knight did not design these types of messages to be system alerts, and Knight personnel generally did not review them when they were received."
- KF 15, para. 21: "Knight did not have sufficient controls to monitor the output from SMARS, such as a control to compare orders leaving SMARS with those that entered it. Knight also did not have procedures in place to halt SMARS's operations in response to its own aberrant activity."

## [15] Parasuraman, Manzey, "Complacency and bias in human use of automation: an attentional integration", Human Factors 52(3):381-410, 2010
URL: https://pubmed.ncbi.nlm.nih.gov/21077562/ (abstract only, via NCBI E-utilities)

- KF 16: "Automation bias results in making both omission and commission errors when decision aids are imperfect. Automation bias occurs in both naive and expert participants, cannot be prevented by training or instructions, and can affect decision making in individuals as well as in teams."

## [16] UK Financial Ombudsman Service, final decision DRN-5146064 (complaint against Trading 212 UK Limited, 2025)
URL: https://www.financial-ombudsman.org.uk/decision/DRN-5146064.pdf (full text)

- KF 4: "Mr P complains Trading 212 UK Limited ("Trading 212") allowed payment of £2000 from his account to an account opened by a fraudster."
- KF 4: "Our investigator noted the account didn't have this feature enabled. He found that had it been enabled the transfer from Trading 212 to the new bank account wouldn't have taken place".
- KF 4: "I uphold Mr P's complaint for the reasons I've given above."
