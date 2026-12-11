# Search log (run 20261211T1800_Broker-Counterparty-Risk), 2026-12-11

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | WebSearch "Trading 212 Markets Ltd Investor Compensation Fund client money protection fractional shares legal documentation" | T212 ICF PDF, help-centre pages, a blog, a community forum thread | Used official pages [2][3][6]; rejected blog (financialexpertclass) and forum (not allowed) |
| 2 | WebSearch "trading212.com legal-documentation cy Terms of Business Invest PDF" | Paths of CY, DE, UK Invest Terms | Led to [1]; noted DE entity (Trading 212 EU GmbH, BaFin, EdW) |
| 3 | curl CY Invest Terms EN, CS; ICF PDF; DE Invest Terms EN; Order Execution Policy | All 200, PDF | [1], [2] used; CS version only to confirm CY entity serves Czech-language clients; DE terms checked, not the Czech entity; OEP used for "Trading 212 IE" note |
| 4 | curl help-centre articles 10745031931165, 360007315158, 360007315078, 360008702918, 12933782261917; trading212.com/en/about-us | Help centre 200, about-us 403 | [3][4][5][6] used; about-us not accessible |
| 5 | WebSearch "XTB S.A. organizační složka ochrana prostředků klientů systém náhrad KDPW 22 000 EUR" | brokerchooser, invezz, iocharts (rejected: affiliate/review sites), XTB CZ and SK PDFs | XTB PDFs opened |
| 6 | WebSearch "KDPW system rekompensat 3000 euro 90% 22000 ..." | KDPW resolutions on contributions, irrelevant news | Not used directly; led to #7 |
| 7 | WebSearch "kdpw.pl compensation scheme investors EUR 22 000 limit ..." | KDPW EN page, EC page, Directive copies | [10], [12], [13] opened |
| 8 | curl xtb.com/cz/dulezite-dokumenty/zakladni-informace-o-xtb.pdf | Old version naming X-Trade Brokers DM S.A., Pobřežní 394/12 | Rejected as outdated (superseded by [7] with the XTB S.A. name and new address) |
| 9 | curl xtb.com/sk/.../Informacia_o_systeme_ochrany_investicii... | SK branch compensation info, limit "do konca r. 2025" | Rejected as older and SK-specific; [7] and [10] give the same figures |
| 10 | WebSearch "XTB frakční akcie vlastnictví obchodní podmínky ..." | XTB CZ terms and "risk declaration" URLs, finhacker (blog) | [7][8] opened; finhacker rejected (blog) |
| 11 | curl CZ_Obchodni_podminky.pdf, CZ_Prohlaseni_o__vedomi_investicniho_rizika.pdf | Terms of 16 May 2024; the "Prohlaseni" URL serves the basic-information document | [7][8] used |
| 12 | curl xtb.com/cz/prohlaseni-o-vedomi-investicniho-rizika.pdf; xtb.com/cz/dulezite-dokumenty, pravni-dokumenty, dokumenty | 404 | Czech risk declaration not found |
| 13 | curl xtb.com/sk/deklaracia_investicneho_rizika_sk.pdf | SK risk declaration of 11 April 2023, cl. 4.7, 4.8 on fractional shares | [9] used (primary-old, SK branch of the same XTB S.A.; capped at medium) |
| 14 | WebSearch "XTB 'Frakční akcie' 'konkurzní podstaty' ..." | Same XTB PDFs; finhacker copy of a change description | Rejected third-party copy; noted that a revised OMI risk declaration took effect 30.9.2026 (lead, not accessed) |
| 15 | WebSearch "XTB akcje ułamkowe 'masy upadłości' powiernik ..." (Polish, counter-check) | SII (Polish investors' association) news pieces, press | SII page returned 403 to curl and WebFetch: not accessible; listed as lead |
| 16 | WebSearch "Interactive Brokers Ireland investor protection ICCL EUR 20,000 ..." | IBIE client-protection pages | [11] opened |
| 17 | curl interactivebrokers.ie fractional-trading page | Marketing text, no ownership detail | Rejected (no relevant legal statement) |
| 18 | WebSearch "CySEC Investor Compensation Fund announcement compensation payment ..." (counter-evidence: scheme failures) | financemagnates, financefeeds (trade press), broker ICF PDFs | Rejected trade press; went to CySEC directly (#19) |
| 19 | curl cysec.gov.cy ICF pages and all announcement PDFs | List of 7 compensation processes 2015 to 2022, Maxigrid announcement | [14] used |
| 20 | WebSearch "...Investor Compensation Fund ... annual report ... site:cysec.gov.cy" | No CySEC report; broker documents; finance magnates article quoting a fund size of EUR 17.5 m | Rejected (trade press); ICF fund size remains an open lead |
| 21 | WebSearch "EBA opinion Investor Compensation Schemes Directive review 2022 underfunding ICS payout delays" (counter-evidence) | EC page, 2010 proposal documents | [12] used; no EBA opinion found |
| 22 | curl / WebFetch EUR-Lex CELEX 31997L0009 and ELI | 202 with empty body | Used the legislation.gov.uk copy [13] (public-body copy of the OJ text) |
| 23 | WebSearch "Beaufort Securities special administration client assets costs ..." (precedent) | FSCS, FCA, PwC pages | [15][16] used; PwC papers not needed |
| 24 | WebSearch "HM Treasury review investment bank special administration regime ..." | Bloxham review 2014, FCA DP16/2 | Not used (UK regime detail, Beaufort pages suffice) |
| 25 | WebSearch "CySEC fine Trading 212 ... Interactive Brokers Ireland Central Bank fine client asset ... KNF kara XTB" (counter-evidence: client-asset breaches) | No CySEC or CBI action against T212 or IBIE found; KNF PLN 20 m fine on XTB reported by aggregators (CFD suitability and product governance, not client assets) | Aggregators rejected; noted as lead only |
| 26 | WebSearch "investment firm insolvency EU clients shortfall omnibus account client assets lost regulator report ..." (self-check counter-search) | CSDR Art. 38(6) bank disclosures (omnibus shortfall shared pro rata) | Consistent with [1] cl. 16.8; not cited (no new fact) |
| 27 | curl / WebFetch CNB daily fixing (cs and en) | Error / 503 | EUR/CZK not verified; calculation uses a 23 to 26 range as an assumption |
