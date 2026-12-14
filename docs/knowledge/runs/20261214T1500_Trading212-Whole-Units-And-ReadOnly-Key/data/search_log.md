# Search log

Run 20261214T1500_Trading212-Whole-Units-And-ReadOnly-Key, 2026-12-14.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | curl Invest Terms CY PDF (trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf) | 200, 66 pages, 11.12.2026 | used [1]: cl. 13, 16, 17, 24.4, 25.2, 26, 42 |
| 2 | curl API Terms PDF | 200, 12.11.2026 | used [14]: cl. 2.1, 3.3, 3.4 |
| 3 | curl OpenAPI bundle docs.trading212.com/_bundle/api.json?download | 200 | used [13]: 403 scope messages per operation, schemas, rate limits |
| 4 | Zendesk search API helpcentre.trading212.com/api/v2/help_center/en-us/articles/search.json | 404 | rejected, endpoint not public; switched to #5 |
| 5 | Zendesk list API articles.json (5 pages, 458 en-us articles) | 200 | used: title and full-text regex search for fraction/whole/AutoInvest/Pie/API/export/transfer |
| 6 | Regex over all 458 bodies: "whole share|whole number|whole unit|full share|only whole|fractional part" | hits in 9511997937437, 16105401083805, 360018929317, 30772347994653 (SIPP, UK only, not used) | used [5], [6], [7] |
| 7 | Articles 30668804460061, 30661163244317, 360014192518, 360018769897, 360016898917, 30674563143581, 4406856253457, 360008145638 | full bodies | used [8], [9], [10], [11], [15]; 30674563143581 (pie import/export) and 4406856253457 (cancel) read, nothing relevant to whole units |
| 8 | Regex "whole share" etc. in AutoInvest/Pies articles for a whole-units setting (**search for the opposite answer**: a setting exists) | none found | used as absence finding (KF 5) |
| 9 | Articles 11471996799517, 360018909758 (fees, FX fee) | full bodies | used [11] |
| 10 | Legal-documentation index page | 403 (WAF) | rejected; tried direct PDF names |
| 11 | Guessed PDF names cy/invest/Pies-and-AutoInvest-Terms_EN.pdf (200), others (403) | Pies and AutoInvest Terms 02.12.2026 | used [2] |
| 12 | cy/common/Order-Execution-Policy_EN.pdf (URL from runs 11/1200, 13/1800) | 200, 08.10.2026 | used [3]: cl. 10.1, 10.3, 14 |
| 13 | cy/common/Disclosure-Notice_EN.pdf (link from article 9511997937437) | 200, undated | used [4]: section 4, revocation of consent |
| 14 | Share lending: Invest Terms cl. 26; articles 11452227562653, 11452410662045 | opt-in, can be disabled | used [1], [16] |
| 15 | xetra.com trading hours page | 200 but hours not in static HTML | rejected; Xetra hours and opening spread taken from reviewed run 20261211T1500 |
| 16 | WebSearch "Trading 212 fractional shares remain fractional not converted to whole shares accumulate" (**counter-evidence**: fractions never merge) | only community.trading212.com forum threads (user reports: transfers only of whole units; whole-number quantity entry sometimes reverts) and the help article already used | forum rejected as evidence (PROTOCOL 4.1); noted as context only; no official statement that fractions stay fractional |
| 17 | WebSearch "Trading 212 API export CSV permission scope read-only key history exports" | third-party MCP servers, PyPI client, Chrome extension, 2020 forum thread | rejected (not trusted sources); no official scope name for exports found |
| 18 | curl https://demo.trading212.com/api/v0/equity/history/exports without key | 401 | no scope information without a key; export scope remains unverified (needs a demo key, Q-068) |
| 19 | Self-check re-open: Invest Terms def., OEP 14.2, OpenAPI 403 messages, help article 9511997937437 | see README Self-check | — |
| 20 | Self-check counter-search: regex in all help-centre bodies for "convert|merge|combine|consolidat" near "fraction" | see README Self-check | — |
