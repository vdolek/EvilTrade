# Search log, run 20261212T0900_DA-Trading212-As-Passive-Home

2026-12-12, Europe/Prague. "CE" marks a search aimed at evidence against the target lean.

| # | Query or URL | Returned | Used / rejected, why |
|---|--------------|----------|----------------------|
| 1 | WebSearch "Trade Republic available countries Czech Republic 2026" (CE) | Only affiliate/review sites (investingintheweb, datawallet) and Wikipedia | Rejected as evidence (not trusted sources). Lead: official support page (#14) |
| 2 | WebSearch "Scalable Capital available countries list 2026" (CE) | Scalable factsheet PDFs (official) and review sites | Factsheet PDF download returned HTML, not a PDF (#16); not used. Lead |
| 3 | WebSearch "Trading 212 account currency options by country residency help centre" | Help-centre article 11669719976093 | Used, opened via Zendesk JSON API ([1]) |
| 4 | WebSearch "CySEC board decision Trading 212 Markets Ltd settlement fine" (CE) | CySEC settlements with other firms only | No Trading 212 enforcement found; absence of evidence, noted in Analysis |
| 5 | Zendesk API: articles 11669719976093, 360008603397, 34159237080861, 360018909758, 30661163244317 | Full JSON bodies | Used [1], [2], [3], [5], [9] |
| 6 | Zendesk search: pie currency, deposit fee, inactivity, close my account, fractional shares transfer, account restricted, primary currency, EUR account | Article lists | Used 360007139838, 360007303418, 16105401083805, 39018291970205, 360007308078, 11700242769565 ([4], [6], [8]); 11716920430365 (restricted account) read, too thin to use; 33526365263901 read, not needed |
| 7 | https://www.trading212.com/llms.txt and website currency page | Cloudflare challenge | Not accessible; per-country currency list still unverified |
| 8 | xtb.com/cz/poplatky, /ucty-a-poplatky | 404 | Wrong URLs; found correct one in #10 |
| 9 | revolut.com/cs-CZ/etfs, /revolut-invest, help.revolut.com (curl and WebFetch) | 403 | Not accessible; used Revolut CDN PDFs instead (#13) |
| 10 | WebSearch "XTB Česko poplatky investiční plány konverze měny" | xtb.com/cz/ucet-a-poplatky, XTB help centre | Used [14], [15] (raw HTML text) |
| 11 | WebSearch "Lightyear available countries Czech Republic" (CE) | Lightyear help page | Used [17]: Czech Republic not in the list |
| 12 | WebSearch "Fio e-Broker ceník poplatky ETF Xetra 2026" | Fio general price list (funds), e15 comparison | Not reopened; Fio costs taken from reviewed run 20261210T0900 (#13, #14). e15 rejected (media comparison) |
| 13 | WebSearch "Revolut Česká republika sazebník investování akcie ETF poplatek" (CE) | e15/cc.cz/finex press items, revolut.com pages (403) | Press items rejected as evidence; they pointed to ETF plans, so searched the CDN (#14) |
| 14 | WebSearch "Revolut Securities Europe UAB fee schedule ETF investment plans" ; PDFs ex-ante v6.0 EN and Investment Plan v2.0 NL-EN | PDFs | Used [10], [11]. Tried guessed URLs for newer Investment Plan versions: none found |
| 15 | WebSearch "support.traderepublic.com which countries can I open an account"; support article 701 via curl and WebFetch | JS page; redirect to traderepublic.com/support | Not accessible; Trade Republic availability for Czech residents stays unverified (lead) |
| 16 | Scalable AT factsheet PDF URL | HTML instead of PDF | Not accessible |
| 17 | WebSearch "Portu poplatek za správu investic ceník 2026"; Portu price list PDF | PDF, účinnost 1. 9. 2026 | Used [16] |
| 18 | zakonyprolidi.cz 1992-586 (version 157) | Full text | Used [19] § 4(1)(t), (u) |
| 19 | WebSearch "frakční akcie daň osvobození časový test finanční správa" (CE, tax of fractions) | epravo.cz article, Finanční správa KV papers (titles only) | epravo.cz returned 403 (curl, WebFetch): not accessible, lead only. No Financial Administration guidance on fractions found |
| 20 | WebSearch "ČNB frakční akcie stanovisko" | Unrelated ČNB pages | Nothing found |
| 21 | WebSearch "ESMA fractional shares statement"; ESMA press page | ESMA press release 28/03/2023 | Used [18]. Law-firm summaries rejected |
| 22 | WebSearch "Trading 212 FCA final notice OR fine OR voluntary requirement" (CE) | Media reports (crypto ETN permission, SIPP), no FCA notice | Rejected (media); no enforcement notice found |
| 23 | WebSearch "Trading 212 outage ... January 2021" (CE) | FOS decisions, media | Used FOS DRN-3369373 [20]; DRN-3353695 downloaded, same event, not needed |
| 24 | interactivebrokers.ie no-fee iShares page (re-opened, run 0600 was unreviewed) | Full page | Used [13] |
| 25 | Trading 212 Invest Terms PDF (11.12.2026) | Full text | Used [7] cl. 13.3, 38.1, 38.2, 38.7 |
| 26 | WebSearch "Revolut Securities Europe investor compensation Lithuania" (CE, safety of the challenger); Description of Services v2.1.0 PDF | PDF | Used [12] (primary-old) |
| 27 | Self-check re-fetch of [1], [2], [10] | Byte-identical to the first fetch | Confirmed |
