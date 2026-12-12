# Search log (run 20261212T1500)

All on 2026-12-12. "Used" = cited in the README; "rejected" = not cited, with the reason.

| # | Search or lookup | Result | Decision |
|---|------------------|--------|----------|
| 1 | MSCI indexmaster service, ACWI (892400) NETR EUR, start 19981231 | 312 month-end levels 2000-12..2026-11 | used [2] |
| 2 | Same, start 19870101, NETR/GRTR/STRD × EUR/USD | error "Calculation date cannot be earlier than 19970101"; 503 errors | retried |
| 3 | Same, start 19970101, NETR/GRTR/STRD × EUR/USD (with retries) | NETR and GRTR from 2000-12; STRD EUR from 1998-12, STRD USD from 1997-01 | used (NETR EUR, STRD EUR, NETR USD) |
| 4 | Same for MSCI World (990100) NETR/STRD EUR | NETR from 2000-12, STRD from 1998-12 | used as robustness (`bt_world_mm_cash.txt`) |
| 5 | ČNB exchange-rate year files (cs and en URLs, 1999 and 2005) and PRIBOR year files | no response (timeout, HTTP 000), three attempts | rejected: not accessible; ECB reference rate used instead (deviation) |
| 6 | ECB data API EXR M.CZK.EUR.SP00.E and M.USD.EUR.SP00.E | 335 monthly end-of-period rates 1999-01..2026-11 | used [3] |
| 7 | ECB data API FM Euribor 1-month monthly average | 1994-01..2026-11 | used [4] |
| 8 | Eurostat irt_st_m, CZ, IRT_M1 (1-month money market rate) | 1995-01..2026-11 | used [5] |
| 9 | MSCI ACWI (USD) factsheet, Nov 30 2026 | full text; 10 y 11.95 %, since Dec 29 2000 7.16 %, max DD 58.38 % | used [1] (data cross-check) |
| 10 | Web: "moving average timing international equity markets out-of-sample trend following stock indices journal" | Abudy et al. 2024 (JIFMIM), Glabadanidis 2015, Zakamulin 2014, Nagy 2024, a Medium post, an mql5 forum copy | Abudy used (abstract) [10]; Nagy used [9]; Glabadanidis and Zakamulin already covered by run 20261211T0300; Medium and mql5 rejected (not trusted) |
| 11 | Web: Georgopoulou and Wang, Review of Finance 2017 | Manchester accepted manuscript, Lancaster repository, core.ac.uk | used Manchester PDF [6]; core.ac.uk returned 403 |
| 12 | Web (counter-evidence against the drawdown benefit): "trend following moving average rule fails non-US stock markets whipsaw does not reduce drawdown study" | Newfound Research blog, VanEck white paper, Advisor Perspectives, Stockopedia, A Wealth of Common Sense, Alpha Architect | all rejected: blogs or vendor material (PROTOCOL 4.1); no peer-reviewed source showing the drawdown benefit fails outside the US |
| 13 | ideas.repec.org page of Nagy (2024), then MNB PDF | full text | used [9] |
| 14 | ideas.repec.org page of Abudy, Kaplanski, Mugerman (2024) | abstract only | used [10] (pro-edge counter-evidence; cross-country MAD portfolios, not a single-index long/cash rule) |
| 15 | Web: "Clare Seaton Smith Thomas trend following international equity markets drawdown moving average country indices" | CAMA WP 2014-08 (European equity), White Rose docx (multi-asset, already in run 0300), IJFE 2021, City repository | CAMA abstract used [11]; others not needed |
| 16 | econpapers CAMA 2014-08 | abstract | used [11] |
| 17 | arXiv 1404.3274, Lempérière et al., "Two centuries of trend following" | full text | used [7] (strongest pro-trend evidence; long-short, gross) |
| 18 | Web (opposite answer, for a return edge): "200-day moving average timing MSCI World or international stock indices 1990-2023 outperforms buy and hold after costs peer-reviewed" | Abudy 2024, Glabadanidis 2015, Rink 2023 (Springer), core.ac.uk PDFs, Hong Kong/Asia study (Emerald), UiA thesis | Rink abstract used via RePEc [8]; Springer PDF not opened (download blocked in this environment); Asian and thesis items not opened (lower relevance) |
| 19 | ideas.repec.org page of Rink (2023) | abstract | used [8] |
| 20 | Trading 212 help centre, FX fee article | official page | used [12] |
| 21 | Web: "Trading 212 interest on uninvested cash CZK rate help centre" | brokerchooser, investingintheweb, wikifx, ozbargain (rejected: not trusted), help-centre article, trading212.com page | help-centre article used [13]; trading212.com/interest-on-cash returned 403 (CZK rate not verified) |
| 22 | Self-check counter-evidence search (after drafting): see README Self-check | | |
