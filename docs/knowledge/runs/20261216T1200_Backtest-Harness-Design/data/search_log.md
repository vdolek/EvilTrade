# Search log, run 20261216T1200_Backtest-Harness-Design

All accessed 2026-12-16 (Prague). "Used" = cited in Key findings or Sources; "rejected" with reason.

| # | Search or lookup | Result | Used / rejected |
|---|------------------|--------|-----------------|
| 1 | WebSearch: Wiecki Campbell Lent Stauth "All that glitters is not gold" (backtest vs out-of-sample, 888 Quantopian algorithms) | SSRN 2745220 named; only secondary pages (Quantpedia, archive forum) and a forum-hosted PDF | Rejected: SSRN refused automated download (HTTP 403); forum copy not an acceptable host. Lead not accessed |
| 2 | WebSearch: Suhonen, Lennkh, Perez "Quantifying backtest overfitting in alternative beta strategies" (JPM 2017) | Only secondary summaries (Alpha Architect, Risk.net, Aalto news); median 73 % Sharpe drop quoted by them | Rejected as evidence (secondary summaries); the 73 % figure is used only as a labelled pessimistic parameter in `live_haircut()`, not as a finding. Aalto page returned HTTP 406 |
| 3 | WebSearch: Arnott, Harvey, Markowitz "A backtesting protocol in the era of machine learning" | Duke Scholars record (JFDS 1(1) 64-74, 2019); SSRN 403; third-party PDF | Duke record opened (bibliographic only, no text): not used for claims. Third-party copy not fetched (blocked, unknown host) |
| 4 | WebSearch (counter): walk-forward versus combinatorial purged cross-validation comparison | Arian, Norouzi Mobarekeh, Seco (Knowledge-Based Systems 2024): CPCV better than walk-forward on PBO and DSR, synthetic data | SSRN 403, ScienceDirect 403, Crossref record without abstract: lead not accessed. Gort et al. arXiv 2209.05559 opened: used (#6) |
| 5 | curl davidhbailey.com deflated-sharpe.pdf | full text, numerical example pp. 9-10 | Used (#1) |
| 6 | curl davidhbailey.com backtest-prob.pdf | full text, revised Feb 2015 | Used (#2) |
| 7 | curl people.duke.edu P120_Backtesting.PDF (Harvey and Liu 2015) | full text (JPM Fall 2015) | Used (#3) |
| 8 | WebSearch: McLean and Pontiff, Does academic research destroy stock return predictability | RePEc record (JF 71(1) 5-32); full text subscriber-only; a copy on an unrelated GitHub page | RePEc page opened (no abstract text with numbers): not used for numbers. Copy not used |
| 9 | WebSearch + curl arXiv 2105.01380 (Falck, Rej, Thesmar) | full text v1 | Used (#4) |
| 10 | WebSearch (counter): evidence backtest Sharpe predicts live performance, small haircut | Harvey and Liu (already have), Liu 2026 arXiv 2604.18821, Alpha Architect summaries | Liu 2026 used (#5); nothing found that shows backtests predicting live results well |
| 11 | curl arXiv 2604.18821 (Liu 2026) | full text, Table 3, Table 8 | Used (#5) |
| 12 | WebSearch: backtrader cheat-on-open | official docs | Used (#9) |
| 13 | curl backtrader.com cheat-on-open page; backtrader.readthedocs bbroker module | full pages | Used (#9) |
| 14 | WebSearch: NautilusTrader bar data fill model look-ahead | docs.rs crate pages, nautilustrader.io tutorial | Used via the official docs pages below |
| 15 | curl nautilustrader.io docs: backtesting, bar-execution, fill-models, continuous_futures, FX bars tutorial | official docs | Used (#7, #8, #14) |
| 16 | curl pypi.org JSON for backtrader, nautilus-trader, zipline-reloaded, vectorbt | versions, upload dates, licence fields | Used (#10) |
| 17 | curl raw.githubusercontent.com polakowo/vectorbt LICENSE.md | licence text | Used (#11) |
| 18 | WebSearch: survivorship bias cryptocurrency backtest delisted coins | Ammann, Burdorf, Liebi, Stöckl (HSG repository); FRL 2026 survivor momentum (no access attempted) | HSG record opened, abstract: used (#12) |
| 19 | curl zipline.ml4trading.io api reference | 213 kB page | Rejected: not needed after the PyPI licence check; slippage defaults not quoted |
| 20 | curl researchaffiliates.com page 702 | page shell without text | Rejected (no content) |
| 21 | Self-check counter search: out-of-sample close to backtest, trend following live track record | Liu 2026 again; Research Affiliates "Live from Newport Beach, it's smart beta" (2.8 % backtest vs 0.7 % / 0.5 % live, per search summary) | PDF connection failed twice (proxy tunnel closed): lead not accessed. No source found that contradicts the haircut |
| 22 | Ken French F-F_Research_Data_Factors_CSV.zip (CRSP 202610) | same sha256 as run 20261216T0900 | Used for the example run (data not committed) |
| 23 | Repository: runs 20261211T0900, 20261214T1200, 20261216T0300, 0600, 0900; trials.md; benchmark.py | read | Used as context; claims from unreviewed runs marked |
