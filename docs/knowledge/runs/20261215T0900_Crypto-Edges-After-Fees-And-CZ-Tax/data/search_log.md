# Search log (run 20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax), 2026-12-15

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | WebSearch: Schmeling Schrimpf Todorov "Crypto carry" BIS working paper pdf | BIS WP 1087 PDF link, EconPapers, CEPR DP 20719 | Lead; abstract read on EconPapers [3] |
| 2 | WebSearch: cryptocurrency time-series momentum out-of-sample after publication ... net of transaction costs | arXiv preprints, a GitHub backtest, Zenodo (FX), thesis | Rejected: preprints of unknown authors, GitHub and theses are not trusted sources |
| 3 | WebSearch: Liu Tsyvinski "Risks and Returns of Cryptocurrency" RFS pdf | NBER, EconPapers, SSRN, arXiv 2510.14435 | Used EconPapers abstract [14] and found review [1] |
| 4 | WebSearch: perpetual futures funding rate arbitrage returns 2024 2025 decline (counter-search for carry) | arXiv 2212.06888 (He et al.), BitMEX press via KuCoin, news | Used [2]; BitMEX/news rejected (vendor, news) |
| 5 | curl https://www.bis.org/publ/work1087.pdf | JavaScript challenge page, not a PDF | Not accessible; retry with a browser user agent was blocked by the session's permission policy and not pursued |
| 6 | curl NBER w24877 PDF and abstract page | 403 / HTML | Not accessible |
| 7 | curl arXiv 2212.06888v5 | full PDF | Used [2] |
| 8 | WebSearch: cryptocurrency momentum out-of-sample decay ... Finance Research Letters (counter-search) | Grobys et al. FRL 2026, FMPM 2025, others | Used [11], [12] |
| 9 | WebSearch: Bitcoin weekend effect day-of-week anomaly disappeared transaction costs | Aharon and Qadan FRL 2019, Caporale and Plastun DIW 2017, others | Not used as findings: in-sample 2010-2019, no cost-adjusted out-of-sample test found; noted in Analysis |
| 10 | WebSearch: Kraken MiCA authorisation EU fee schedule; Bitstamp MiCA fees | Kraken europe-switch pages, cryptoslate, tracker | Used Kraken official pages [4], [5]; third-party tracker rejected |
| 11 | curl kraken.com/features/fee-schedule, /europe-switch, /pro/fees, /features/futures | official pages (raw HTML) | Used [4], [5], [15] |
| 12 | WebSearch: Kraken derivatives EU retail perpetual futures CySEC leverage | trade press (tradeinformer, cointelegraph, coinperps) | Rejected as evidence (news, comparison site); led to Kraken support pages |
| 13 | WebSearch: Coinmate poplatky maker taker MiCA licence ČNB | AMF white list, aggregator sites | Aggregators rejected; used official Coinmate page [8] and ESMA register [9] |
| 14 | WebSearch: bitcoin TSMOM trend following 2022-2025 out-of-sample peer-reviewed (opposite answer: trend beats B&H) | Substack posts, thesis, preprints, a small-journal article without costs | Rejected: not trusted or no costs. No peer-reviewed post-2021 net-of-cost TSMOM test found |
| 15 | curl Grobys et al. FRL 2026 (iris.unito.it), FMPM 2025 (Springer), Shen et al. (Reading) | full PDFs | Used [11], [12], [13] |
| 16 | WebSearch: Han Kang Ryu time-series and cross-sectional momentum cryptocurrency | AUT conference PDF link | curl returned HTML, not accessible; lead for a later run |
| 17 | curl econpapers RFS abstract page; arXiv 2510.14435v4 | abstract; full PDF | Used [14], [1] |
| 18 | curl https://api.kraken.com/0/public/OHLC?pair=XBTEUR&interval=10080 | 693 weekly candles 2013-09-05 to 2026-12-10 | Used for own backtest [16] (last incomplete week dropped; start 2015 because of thin early volume) |
| 19 | curl coinmate.io/fees; bitvavo.com/en/fees; bitstamp.net/fee-schedule; coinbase advanced fees | Coinmate ok; Bitvavo 403; Bitstamp empty redirect; Coinbase 403 | Used [8]; others not accessible |
| 20 | curl ESMA MiCA page and CASPS.csv | register CSV, 508 lines | Used [9] |
| 21 | WebSearch: support.kraken.com EEA futures eligibility appropriateness leverage | Kraken support articles | Used [6], [7] after curl of the raw pages |
| 22 | curl zakonyprolidi.cz/cs/1992-586 | consolidated ITA version 157 (1 Aug to 31 Dec 2026) | Used [10] |
| 23 | WebSearch (self-check counter-search): crypto funding rate carry trade profitability 2026 basis trade returns | blogs, vendor (BitMEX), glossary pages | Rejected as evidence (not trusted); direction consistent with [1] (compression) |
| 24 | WebSearch (self-check counter-search): "time-series momentum" bitcoin journal out-of-sample profitable after transaction costs | Cheah, Luo, Zhang, Sung, "Predictability of bitcoin returns", European Journal of Finance 2022 (Southampton eprint) | Strongest counter-evidence lead: TSMOM forecasts BTC out of sample; eprint page returned 403, so not citable; recorded under Leads |
