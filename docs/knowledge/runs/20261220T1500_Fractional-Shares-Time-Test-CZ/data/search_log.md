# Search log, run 20261220T1500_Fractional-Shares-Time-Test-CZ

All accesses on 2026-12-20 (Europe/Prague afternoon).

| # | Query or URL | Tool | Result | Used / rejected, why |
|---|--------------|------|--------|----------------------|
| 1 | "frakční akcie" | DirectCase keyword, all collections | 2 hits (ÚS restitution 1999; SÚKL file "frakční exkrece") | Rejected: unrelated; supports #12 (nothing on point) |
| 2 | "zlomek akcie" | DirectCase keyword, all collections | 10 hits (share buy-outs, VAT fractions, CJEU) | Rejected: unrelated; supports #12 |
| 3 | time test for securities held via a dealer in an omnibus (nominee) account | DirectCase hybrid | NSS/KS time-test cases (1 Afs 238/2019, 3 Afs 177/2022, 50 Af 30/2018, 5 Afs 33/2004) | Used: 5 Afs 33/2004 (#11); others background (literal reading, already in run 13/0900) |
| 4 | acquisition date when the same shares are bought on several days, FIFO for the time test | DirectCase hybrid (NSS, ÚS, NS) | KS Ostrava 25 Af 16/2025 (real estate share, FIFO-like), 1 Afs 238/2019 | Used: #9 |
| 5 | share in a security held by a dealer in its own name for the client is not the client's security for income tax (counter-evidence) | DirectCase vector (NSS, ÚS, NS, finarb) | NS customer-asset decisions (29 ICdo 196/2023, 29 Cdo 4229/2013, 29 Odo 242/2006), 5 Afs 33/2004 | Used: #10; nothing in favour of the opposite answer |
| 6 | get_document 25 Af 16/2025 | DirectCase | Rate limit (20 calls / 90 days) | Not accessible; passages from #4 used, marked copy |
| 7 | IV.ÚS 650/05 (negative treatment of 5 Afs 33/2004) | DirectCase hybrid (ÚS) | nález granted, headnote "in dubio mitius" | Used: #11; resolves the negative citation flagged in run 13/0900 |
| 8 | Trading 212 legal-documentation page | curl | 403, JavaScript page, no links | Rejected; PDFs fetched directly (#13, #14) |
| 9 | penize.cz 460293 | curl, WebFetch | 403 | Not accessible |
| 10 | epravo.cz 116768 (and ?pdf=1) | curl, WebFetch | 403 (Cloudflare) | Not accessible |
| 11 | archive.org availability API for both articles | curl | snapshots exist (penize 2026-11-16, epravo 2026-06-15) | Lead only |
| 12 | web.archive.org snapshot of penize.cz | curl (connection reset), WebFetch | blocked by the session's permission policy | Not accessible; not retried by other means |
| 13 | Invest-Terms_EN.pdf | curl + pdftotext | 200, version 11.12.2026 | Used: #2 |
| 14 | Pies-and-AutoInvest-Terms_EN.pdf | curl + pdftotext | 200, version 02.12.2026 | Used: #5 |
| 15 | Help centre 9511997937437 (fractional shares) | curl | 200 | Used: #3 |
| 16 | Help centre 16105401083805 (portfolio transfer) | curl | 200 | Used: #4 |
| 17 | "frakční akcie časový test finanční správa stanovisko" | WebSearch | broker explainers (finex, testado, finhacker, eToro), epravo | Rejected: not trusted sources (finex claims fractions "nejsou považovány za standardní cenné papíry" without authority; noted as opposite-answer lead only) |
| 18 | "frakce akcií nelze uplatnit časový test osvobození daň zlomky akcií jiná věc" (opposite answer) | WebSearch | epravo, EY alert on nominal value, KV KDP 2006/2007 files | Rejected: nothing on fractions; old KV KDP files not on point |
| 19 | site:financnisprava.gov.cz frakce akcie | WebSearch | no financnisprava hits | Supports #6 |
| 20 | KV KDP fractions / § 4(1)(w) | WebSearch | dauc.cz guide; KV KDP 558/29.01.20 lead (gradual acquisition) | Lead followed in #22 |
| 21 | KV KDP year pages 2015 to 2020 | curl | 35 minute files (PDF, DOCX) | Used: #6 (no fractions) |
| 22 | full-text search of the 35 files for "frakc", "frakč", "zlomek", "zlomk", "FIFO", "postupně nab" | grep | fractions: 1 unrelated hit (2016, VAT "zlomku osob"); FIFO: contribution 558B in 01/2020 and 06/2020 files | Used: #6, #7 |
| 23 | Pokyn GFR D-59 | curl + pdftotext | 200 | Used: #8 |
| 24 | "časový test cenné papíry nakupované postupně FIFO ... D-59" | WebSearch | university course notes and theses | Rejected: not authority |
| 25 | ZDP § 4 via DirectCase get_law | DirectCase | rate limit | Replaced by zakonyprolidi.cz (#26) |
| 26 | https://www.zakonyprolidi.cz/cs/1992-586 | curl | version 157 | Used: #1 |
| 27 | income from a right to a share held by a dealer is not a securities sale (counter-evidence, self-check) | DirectCase hybrid (NSS, ÚS, from 2018) | company-share and exchange cases only | Nothing against the conclusion |
| 28 | German BMF on fractional shares (foreign cross-check) | WebSearch | general Abgeltungsteuer letters | Rejected: nothing on fractions |
| 29 | HMRC fractional shares CGT | WebSearch | HS284 pooling rules, XTB help pages | Rejected: no official statement on fractions; UK pooling is a different law |
