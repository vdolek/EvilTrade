# Search log

Run 20261213T0900_Fractional-ETF-Holdings-CZ-Tax, 2026-12-13 (Prague). One line per search or lookup.
"Counter" marks searches aimed at the opposite answer (fractions are NOT securities / exemptions do not apply).

| # | Tool / query or URL | Result | Used / rejected, why |
|---|---------------------|--------|----------------------|
| 1 | Repo: runs 20261210T0600, 20261211T1800, 20261212T0900, 20261212T1800 | Earlier tax run, trust structure, fraction liquidation, VWCE price | Used as context (reviewed runs); sources re-opened where a claim depends on them |
| 2 | DirectCase get_law ZDP § 4(1)(t), (u), (c); § 10(1)(b); § 10(3)(a); § 21b | Wording valid 2026-12-13 | Used [1] |
| 3 | DirectCase search_law "cenným papírem se pro účely tohoto zákona rozumí" in ZDP | No definition of "cenný papír" in ZDP; § 21b(3) on book-entry securities | Used [1] (absence of a definition, § 21b(3)) |
| 4 | DirectCase get_law OZ § 514, § 1115; ZPKT § 3(1), (2), (3) | Wording | Used [2], [3] |
| 5 | DirectCase search_vector (NSS) time test, foreign shares via foreign broker / nominee | Only time-test cases on share exchanges (8 Afs 246/2019, 3 Afs 177/2022, 3 Afs 249/2024), 5 Afs 33/2004 (assignment of a receivable from a share sale is not exempt) | 8 Afs 246/2019 and 3 Afs 177/2022 used [4] (literal reading). 5 Afs 33/2004 rejected: has negative treatment (IV. ÚS 650/05, 1 Afs 74/2009) that could not be resolved (document reader rate-limited) |
| 6 | DirectCase search_keyword "frakční" akcie; spoluvlastnický podíl "cenného papíru" osvobození | Rate limit reached | Not run; recorded as a gap |
| 7 | DirectCase search_vector "zlomek akcie / spoluvlastnický podíl na cenném papíru ... osvobození" (all collections) | No decision on fractional shares; only time-test and VAT securities cases | Used as negative finding (KF 9) |
| 8 | DirectCase search_vector "akcie na účtu custodiana na jméno obchodníka, investor skutečný vlastník" | Unrelated (withholding, insolvency of a securities dealer) | Rejected, irrelevant |
| 9 | DirectCase get_document IV. ÚS 650/05 | Rate limit reached | Not accessible |
| 10 | WebSearch "frakční akcie daň z příjmů časový test osvobození cenný papír" (counter) | Blogs, broker-adjacent sites, penize.cz, warengo.com | Search-engine summary not used. warengo.com opened (raw HTML) → [10] secondary. Blogs (alocano, nikolazitkova, financnikuchar, danesestandou, rozbiteprasatko) rejected: not trusted sources under PROTOCOL 4.1 |
| 11 | WebSearch KV KDP "frakční akcie" / "zlomky akcií" | Only old KV KDP PDFs, nothing on fractions | Led to #12 |
| 12 | financnisprava.gov.cz KV KDP index pages 2019 to 2026 and 30 distinct minute files 2021-01 to 2026-09 (Zapis_KV_KDP_04_26.pdf, _10_25.pdf, _12_25.pdf, _2_26.pdf, Zapis_z_jednani _KV_KDP_09_26.pdf, _06_26.pdf; ZAPIS_KV_KDP_01_22 ... Zapis_KV_KDP_12_24.docx, full list in sources.md) | No contribution on fractional shares ("frak", "zlomek", "zlomk") | Used [5]. 2021-01 file (.docx.doc) unreadable; pre-2021 minutes not searched |
| 13 | curl penize.cz "Frakce akcie a daně. Když máte podíl, o daňové úlevy nepřijdete" (article 460293) and 433067 | Cloudflare challenge page | Not accessible. Search-engine summary claims a Financial Administration statement that fraction holders cannot use the time test or the 100 000 CZK limit, and a broker's counter-view; NOT used as evidence (summary only). Further attempts (archive copy, WebFetch) were blocked by the session's permission policy and abandoned. Lead for a later run |
| 14 | curl epravo.cz "Nástin problematiky tzv. frakčních akcií"; akcie.cz tax page | Cloudflare challenge / no response | Not accessible (leads) |
| 15 | WebSearch site:financnisprava.gov.cz frakční akcie | No financnisprava.gov.cz result | Negative finding (search engine only, weak) |
| 16 | WebSearch Finanční správa frakce "časový test" broker vlastní akcie (counter) | Same penize.cz article, akcie.cz, taxero, finex | Not used (summaries; non-trusted sites) |
| 17 | Trading 212 Invest Terms PDF (11.12.2026) | cl. 13.1 to 13.4, 16.5 to 16.10 | Used [6] |
| 18 | WebSearch IBKR fractional disclosure | IBKR UK page, Lynx-hosted IBKR disclosures | IBKR's own page used [7]; Lynx copies rejected (third-party copy, original available) |
| 19 | WebSearch Revolut Securities Europe fractional terms; help.revolut.com pages | Help pages are JavaScript-rendered (no text in raw HTML); CDN PDFs of trading terms | Help pages not accessible; Finnish-resident terms of 5 Aug 2026 used [8] (Czech-resident version not identified) |
| 20 | ESMA press release 28/03/2023 | Raw HTML | Used [9] |
| 21 | ECB data API EUR/CZK; CNB daily fixing (txt) | ECB worked; CNB connection dropped by proxy | ECB used [11] |
| 22 | WebSearch "frakční akcie GFŘ stanovisko cenný papír osvobození 2026 ..." (counter, self-check) | finexpert forum thread titled "Stanovisko GFŘ k frakčním akciím", blogs | Forum rejected (PROTOCOL 4.1); title recorded as a lead that an official statement may exist; no official document found |
| 23 | zakonyprolidi.cz ZDP version 157 (self-check) | § 4(1)(t), (u) wording identical | Used for self-check |
| 24 | tools/benchmark.py --project (with and without exemptions) | data/benchmark_exemption_loss.txt | Used KF 18 |
