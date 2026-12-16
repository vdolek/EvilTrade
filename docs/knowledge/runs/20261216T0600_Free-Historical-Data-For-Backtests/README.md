# Free historical data for backtests

- Run: 20261216T0600_Free-Historical-Data-For-Backtests
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Inbox P1 (2026-12-15, historical intraday data), Q-107   Decisions: D6
- Research question: What historical data (intraday and daily; index and commodity futures, FX, crypto, ETFs) can a Czech natural person get free or for a one-off of at most about USD 100, with a licence that allows private backtests, how far back, and how clean?
- Devil's advocate: no
- Plan: today's plan row for 06:00 ([20261216T0000_Daily-Plan](../20261216T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. *Crypto* is the only asset class with free, deep (multi-year), high-frequency (1-minute or
     tick) history whose terms plausibly allow private backtests: Binance's public data archive
     (data.binance.vision) and Kraken's downloadable OHLCVT files. Quality issues: exchange
     outages, no consolidated price, wash-trading in some pairs.
  2. *FX*: Dukascopy (Swiss bank) offers free tick/minute history back to about 2003, but its
     terms probably restrict use to personal and non-redistribution; HistData is an anonymous
     site and fails PROTOCOL 4.1 as a source of record (usable as data only with caveats).
     FX spot quotes are dealer quotes, not exchange trades.
  3. *Futures* (index, rates, commodities): no free, licence-clean intraday history from
     exchanges. CME DataMine and Eurex/Deutsche Börse historical data are paid and far above
     USD 100 for multi-year intraday. The practical cheap routes are (a) the IBKR API historical
     bars (needs a funded account and a market-data subscription; limited depth for expired
     contracts; pacing limits), and (b) third-party vendors (e.g. Databento pay-per-use,
     FirstRate Data, Norgate) where a one-off of about USD 100 may buy a few years of 1-minute
     bars for one or two contracts. Free *daily* continuous futures are thin: academic data sets
     give returns of trend factors, not contract prices.
  4. *Daily ETF and index data*: already solved for one ETF by run 20261212T1800 (free delayed
     Xetra files, investor-portal history; index-provider data only manual and private).
     Academic data libraries (Kenneth French, AQR) are free with permissive terms and give long
     daily or monthly factor returns, useful for low-frequency tests but not for intraday rules.
  5. *Licence*: almost every source allows private, non-commercial use but forbids
     redistribution, so the public repository can hold download scripts, checksums and derived
     results only, never raw data (PROTOCOL 4.6), except data released under open terms
     (ECB, possibly Binance public data).
  6. *Recommendation expected*: free first (crypto archives, IBKR API once an account exists,
     academic factors, delayed Xetra); one paid one-off of about USD 100 justified only for
     1-minute futures history (EURO STOXX 50 / S&P 500 micro) needed by Q-107 and the overnight
     rule from run 20261216T0300, and only once a pre-registered backtest needs it.
- **Why this prior:** exchange market data is a revenue product for CME and Deutsche Börse,
  while crypto exchanges publish history to attract volume; run 20261212T1800 found that free
  index and fund data comes with personal-use-only terms; IBKR's history requires a
  subscription (that run, finding 10).
- **What would refute or change it:** a free and licence-clean source of multi-year intraday
  futures data (e.g. an exchange's free sample or academic access open to individuals); Binance
  or Kraken terms that forbid backtesting or any reuse; Dukascopy terms that allow free use; IBKR
  historical futures bars available without a paid subscription or with deep history of expired
  contracts; vendor prices showing that USD 100 buys much more (or much less) than expected.
- **Search plan:** official pages only for facts of record: Binance public data GitHub/README and
  Binance terms; Kraken support pages on downloadable OHLCVT data and Kraken terms; Dukascopy
  historical data page and terms; IBKR TWS API documentation (historical data limitations,
  pacing, expired futures) and market-data pricing; CME DataMine and Eurex/Deutsche Börse
  historical data price lists; vendor pricing pages (Databento, FirstRate Data, Norgate,
  Stooq/others) treated only as facts about their own prices and terms; Kenneth French and AQR
  data library terms; peer-reviewed or working papers on data quality (crypto wash trading,
  e.g. Cong, Li, Tang, Yang; vendor-data discrepancies). Counter-evidence searches: "free
  intraday futures data" for any exchange or academic source that is free and licence-clean;
  "crypto exchange data quality wash trading backtest" for evidence that free crypto data is
  unusable; "Binance data terms prohibit" for licence restrictions.
- **No own backtest is run** in this slot; a small data-quality check (gaps, timestamps) on a
  free sample file may be done and is recorded in `data/`.

## TL;DR

There is no free, licence-clean, multi-year source of **intraday futures** data for a natural
person; the cheapest clean route is Databento's USD 125 sign-up credit, which covers CME futures
(including 1-minute bars) from June 2010 but Eurex only from March 2025. A long EURO STOXX 50
1-minute history (from 1998) costs USD 220 at PortaraCQG, above the user's ~USD 100 budget; the
S&P 500 E-mini 1-minute from 2008 costs USD 199.95 at FirstRate Data. **Crypto** is the only class
with deep free intraday history: Binance Vision (1-second to monthly bars, BTCUSDT from August
2017) under CC BY-NC-SA 4.0, which allows personal backtesting but forbids using the data for live
trading, and Kraken's full 1-minute OHLCVT archive per pair up to 30 September 2026. Free **FX**
tick data from Dukascopy is unusable for this project: its terms forbid building a database and
any automated download. Data cost is not the binding constraint at the new account sizes (USD 100
spread over three years raises the break-even by about 0.3 points a year at 250 000 CZK and
0.08 points at 1 000 000 CZK); licences and data quality are.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Binance's historical dataset (data.binance.vision) is free and licensed under CC BY-NC-SA 4.0 (Vision Dataset Terms v1.0, "Last Updated: August 26, 2026"). | [1] | header; cl. 2.3, 3.1 | primary | high |
| 2 | Those terms allow "algorithmic historical backtesting for purely personal non-production research" but forbid using the Datasets "for live proprietary trading execution"; a redistributed derivative work must credit Binance Vision and stay under CC BY-NC-SA 4.0. | [1] | cl. 4.1, 4.2, 4.5 | primary | high |
| 3 | Binance publishes daily and monthly files of klines (1s, 1m ... 1mo), trades and aggregate trades for spot and USD-M/COIN-M futures; BTCUSDT 1-minute spot files run from 2017-08 to 2026-11 (112 monthly files); spot timestamps are in microseconds from 1 January 2025; archived files may be replaced after errors are found. | [2], [3] | README "Klines", "SPOT" note, updates table; bucket listing | primary | high |
| 4 | Own check: BTCUSDT 1-minute March 2023 lacks 80 minutes (one gap after 2023-03-24 12:39 UTC) and has 72 zero-volume bars; November 2026 is complete (43 200 of 43 200 minutes); checksums matched; no OHLC inconsistencies. | own on [3] | `data/binance_quality_check.txt` | own | low (two months, one pair) |
| 5 | Kraken offers a free download of 1, 5, 15, 60, 240, 720 and 1440-minute OHLCVT for every pair from its first trade through 30 September 2026, with quarterly incremental files; intervals without trades are omitted, not zero-filled. Its REST API returns only the last 720 candles (12 hours of 1-minute bars). | [4], [5] | support article (updated 2 Nov 2026), "About the data"; developer guide, OHLC table | primary | high |
| 6 | Kraken's EEA terms forbid making "Our Content" available to any third party; the OHLCVT download carries no separate licence, so private backtesting is the safe reading and raw files stay out of the public repository. | [6], [4] | EEA ToS cl. 11.5, p. 19 | primary (reading of terms: own) | medium (the terms do not name the download) |
| 7 | Dukascopy's website terms allow only personal non-commercial use, state the information "may not be used to construct a database of any kind" and forbid any bot or script to acquire data without written consent; its free FX tick history therefore cannot be bulk-downloaded for a backtest database without permission. | [7] | Terms of Use, paragraphs on use, copying and automation | primary | high for the wording; medium that it governs the historical-data feed (page undated, no separate data licence found) |
| 8 | IBKR's API history excludes expired futures more than two years after expiry, bars of 30 seconds or less older than six months, and securities no longer trading (page marked deprecated). With run 20261212T1800 (bars need a paid Level 1 subscription), IBKR is a source for recent data and forward collection, not for a long futures backtest. | [8], run 20261212T1800 #10 | "Unavailable Historical Data" | primary-old (deprecated page) | medium |
| 9 | Databento gives new users USD 125 in free credits that apply to historical data; usage-based pricing covers CME, CBOT, NYMEX and COMEX with "16+ years" of history; the CME dataset starts 2010-06-06 and offers OHLCV-1s/1m/1h/1d bars. | [9], [10] | pricing page; GLBX.MDP3 page header and schemas | primary (vendor, own prices) | high |
| 10 | Databento's Eurex dataset (XEUR.EOBI) starts only on 2025-03-10. | [10] | XEUR.EOBI page header | primary (vendor) | high |
| 11 | Databento licenses data "solely for its internal business purposes" and forbids redistribution of third-party (exchange) data; the per-GB price is shown only in the logged-in estimator. | [11], [9] | User Agreement s. 1.1, 1.5(e); pricing page | primary | high for the terms; per-GB price not accessible |
| 12 | FirstRate Data sells E-mini S&P 500 (ES) 1-minute bars from 2 January 2008, continuous (unadjusted, absolute- and ratio-adjusted) and individual contracts, for USD 199.95, plus USD 99.95 a year for updates; derived works may be published if raw data is not redistributed. | [13] | ES page price box; licence | primary (vendor) | high |
| 13 | PortaraCQG sells EURO STOXX 50 futures (FESX) 1-minute bars from 30 June 1998 (269.2 MB) for USD 220 (usual USD 330) and daily bars from 1998 for USD 180; the licence allows research, backtesting and live trading and publishing derived results, not passing on the data. | [14] | DSX intraday and daily price boxes; licence cl. on permitted use and restrictions | primary (vendor) | high |
| 14 | The Kenneth French Data Library allows use "as academics would" but "We do not allow redistribution of the data in any form, including in software that is distributed." | [16] | top note | primary | high |
| 15 | On 29 centralized crypto exchanges (July to November 2019), unregulated exchanges (Binance classified Tier-1 unregulated) show statistical signs of fake volume; wash trading averaged 77.5 % of reported volume on unregulated exchanges, while regulated ones (Coinbase, Bitstamp, Gemini) showed normal patterns. Volume-based signals from such venues are unreliable. | [17] | abstract; p. 4-5; data section | peer-reviewed (accepted manuscript) | medium |
| 16 | A one-off USD 100 (2 282 CZK at the ECB rates of 2026-12-15) spread over 3 years (761 CZK a year) raises the 3-year break-even gross return of a futures strategy with 12 round trips a year by 0.31 points at 250 000 CZK, 0.16 at 500 000 and 0.08 at 1 000 000 CZK (benchmark 0 % scenario; in the 4, 7 and 10 % scenarios the increments are 0.28 to 0.31, 0.14 to 0.16 and 0.07 to 0.08 points). | own, `tools/benchmark.py`, [18] | `data/data_cost_grid.txt` | own (recomputes primary inputs) | low (model) |

Every row has its excerpt in `data/sources.md`.

## Analysis

**Per asset class.**

- *Index and rates futures, intraday.* The counter-evidence search for a free, licence-clean,
  long intraday futures history found none (search log #17, #24): exchanges sell it (CME
  DataMine shows its Time & Sales catalogue from 1999 but no prices without sign-in; the
  Deutsche Börse Data Shop did not load), and vendors sell clean copies. Databento's sign-up
  credit is the only "free" route that is also licence-clean for private use (#9, #11); it
  reaches back to June 2010 for CME (ES, MES, NQ, ZN, CL ...) but only to March 2025 for Eurex
  (#10). How much 16 years of 1-minute bars for one contract costs is not public (the per-GB
  rate is behind the login), so whether USD 125 covers several markets is unverified; 1-minute
  OHLCV is a small schema (Portara's whole 28-year FESX 1-minute file is 269.2 MB as CSV, #13),
  which makes it plausible but not confirmed. For Eurex, the clean long history costs USD 220
  (Portara, #13), above the approved ~USD 100 one-off; IBKR gives at most about two years of
  expired contracts (#8) and needs a paid subscription (run 20261212T1800).
- *Daily futures (trend following).* Portara daily FESX from 1998 costs USD 180 (#13);
  Databento OHLCV-1d for CME from 2010 falls under the same credit. Free academic data (French
  library, #14; AQR's factor files, terms not read) give factor returns for checking published
  results, not contract prices for a self-run bot, and may not be redistributed.
- *Crypto.* Free, deep and fine-grained: Binance Vision (#1 to #3) and Kraken (#5). Binance's
  licence is unusually explicit: backtesting for personal non-production research is allowed,
  live trading on the data is not (#2). The bot would therefore trade on its own venue's live
  feed (IBKR or Kraken), and a backtest on Binance prices must allow for the basis between
  venues. Kraken is an EU-licensed venue the user could actually trade on; its archive reaches
  only to 30 September 2026 and is updated quarterly, so recent months must come from forward
  collection (the REST API keeps just 12 hours of 1-minute bars, #5). Quality: gaps exist and
  are not zero-filled (#4, #5), and volume on unregulated venues is largely fake (#15), so price
  rules are testable but volume or order-flow signals from Binance are not trustworthy.
- *FX.* Dukascopy's terms rule out the usual bulk download (#7). Daily ECB reference rates are
  free and reusable (run 20261212T1800). Free intraday FX from IBKR without a subscription was
  not verified (Inbox line below). FX is not a current candidate, so this gap matters little.
- *ETFs and stocks.* Run 20261212T1800 covers this: delayed Xetra files are free from August
  2026 but only kept one day, so history accrues only by forward collection; index-provider and
  fund data is personal-use only.

**Licence pattern.** Every source allows private backtesting; none allows putting raw data in
the public repository (#2, #6, #11, #12, #13, #14). Binance additionally requires CC BY-NC-SA
attribution and share-alike for redistributed derivative works (#2), which sits awkwardly with
the repository's proprietary licence; FirstRate and Portara explicitly allow publishing derived
results (#12, #13). Rule for the harness: commit download scripts, checksums and summary
statistics; keep raw files in a git-ignored local cache; add a source attribution line to every
derived result.

**Quality checklist for the harness (from the findings).** Unit detection of timestamps (ms vs
µs, #3); explicit gap reporting instead of silent forward-fill (#4, #5); checksum verification
and re-download when the provider replaces archived files (#3); roll method recorded for
continuous futures (#12: unadjusted, absolute or ratio); no volume-based signals on unregulated
crypto venues (#15); IBKR data treated as revisable (run 20261212T1800 #10).

**Cost.** Data cost is now small relative to account size (#16): the break-even shifts by
0.08 to 0.31 points a year. The approved one-off budget, not the return drag, is the
constraint. Parameters of the grid: tool defaults from `BENCHMARK.md` (strategy half spread
0.02 %, benchmark half spread 0.01 %, TER 0.14 %, FX 0.15 %, tax 15 %, 3-year time test),
12 round trips a year, `--active-small-sales-exemption 0` (futures), fixed yearly cost 0 versus
761 CZK; USD/CZK 22.82 = 24.494 / 1.0733 (ECB, 2026-12-15).

**Recommendation per class (for the backtest harness, run 1200, and Q-107).**

| Class | First choice | Cost | History | Use |
|---|---|---|---|---|
| CME index/rates/commodity futures, 1-min and daily | Databento sign-up credit | 0 (credit USD 125; per-GB price unverified) | from 2010-06 | first own intraday test (last-half-hour momentum on ES/MES, original evidence is US) |
| Eurex futures (FESX), 1-min | Portara | USD 220 (over budget, user decision) | from 1998 | only if the US test passes |
| Eurex futures, daily | Portara | USD 180 (over budget) or Databento CME equivalents | from 1998 | trend tests; prefer CME daily first |
| Crypto, 1-s to daily | Binance Vision (backtest only), Kraken archive (venue the bot can use) | 0 | 2017 / pair start | price-only rules |
| FX | ECB daily; intraday open | 0 | 1999 | not a current candidate |
| ETFs | delayed Xetra files + investor portal (run 20261212T1800) | 0 | forward | low-frequency rules |

**Counter-arguments and limits.** (a) Vendor pages are primary only for their own prices and
terms; their data quality is not independently verified here. (b) The Databento credit may
not stretch to several markets for 16 years; if it does not, the user's ~USD 100 one-off could
top it up. (c) "Free" credit is one per account and expires (secondary sources say six months;
not confirmed on an official page). (d) The quality check covers two months of one pair.
(e) The Kraken licence reading (#6) is an inference. (f) No Eurex-own price could be read; a
cheaper Eurex academic or retail product may exist (Data Shop not accessible).

**Deviations from the pre-registration.** Prior largely confirmed: crypto is the only free deep
intraday class; Dukascopy restricts use (stronger than expected: no database at all); futures
are paid. New against the prior: Binance's 2026 terms forbid live-trading use (expected
permissive terms); Databento's free credit offers a licence-clean CME route at zero cost; Eurex
history at Databento is short, and a long Eurex history costs about twice the budget. AQR
terms and Eurex's own prices were not read (leads). No own backtest was run, as planned.

## Self-check

| Claim | Re-opened source | Result | Change made |
|---|---|---|---|
| #2 Binance allows personal backtesting, forbids live trading use | [1] raw TERMS_AND_CONDITIONS.md, cl. 3.1, 4.1, 4.2 | word for word as archived | none |
| #7 Dukascopy forbids building a database and automated acquisition | [7] re-rendered | phrases "may not be used to construct a database of any kind" and "solely for your own non-commercial use and benefit" found | none |
| #9/#10 Databento CME from 2010-06-06, Eurex from 2025-03-10 | [10] re-rendered both pages | confirmed | none |

Extra counter-evidence search: "Eurex historical data free academic research access
individuals EURO STOXX 50 futures intraday" (log #24): no free Eurex source; only vendors and a
two-year free daily window at Barchart (terms not read, rejected). Conclusion unchanged.
Confidence caps: vendor rows are facts of record about their own prices (primary, high);
#6 lowered to medium (inference); #8 primary-old, medium; #15 peer-reviewed alone, medium;
#4 and #16 own, low.

## Implications for EvilTrade

- **D6 (validation):** the historical gate is feasible at zero cost for CME futures (credit)
  and crypto; the first pre-registered own backtest should use CME ES/MES 1-minute data from
  Databento, not Eurex, which keeps it within the free credit. Data licences require raw data
  outside the public repository (already PROTOCOL 4.6).
- **D3 (intraday):** Q-107 on EURO STOXX 50 cannot be tested cheaply with long history; test
  the US version first.
- **D5 (crypto):** backtests on Binance data are allowed, but the live bot must not use
  Binance Vision data and should not use volume signals from unregulated venues.
- **Benchmark:** data cost changes the break-even by at most 0.31 points a year at the new
  sizes (#16).
- **Questions for the user:** None now. If the US intraday test passes, a later run should ask
  whether to buy Portara's FESX 1-minute history for USD 220, above the approved ~USD 100.

## Open questions

Appended to the Inbox of `open-questions.md`:

- P2 (D6): How much of the Databento USD 125 credit does 2010 to 2026 OHLCV-1m and OHLCV-1d for
  ES, MES, NQ, ZN and CL cost (portal estimator, needs an account the user would open), and how
  long is the credit valid?
- P2 (D3, D6): If a US last-half-hour or overnight test passes, is Portara's USD 220 FESX
  1-minute history (above the ~USD 100 budget) worth buying for the Eurex version (Q-107)?
- P3 (D6): May summary statistics derived from Binance Vision data (CC BY-NC-SA 4.0, share-alike)
  be committed to a repository with a proprietary licence, or should crypto backtests use the
  Kraken archive only?
- P3 (D6): Does IBKR provide FX (IDEALPRO) and crypto historical bars without a paid market-data
  subscription, and how deep?

## Sources

1. Binance, "Binance Vision Dataset Terms", v1.0, last updated 26 Aug 2026,
   https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md, accessed
   2026-12-16, official page.
2. Binance, "Binance Public Data" README,
   https://github.com/binance/binance-public-data/blob/master/README.md, accessed 2026-12-16,
   official page.
3. Binance Vision bucket listing and files BTCUSDT-1m-2023-03 and 2026-11,
   https://data.binance.vision/, accessed 2026-12-16, official page (data).
4. Kraken Support, "Downloadable historical OHLCVT data", updated 2 Nov 2026,
   https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-low-close-volume-trades-data,
   accessed 2026-12-16, official page.
5. Kraken Developers, "Historical data",
   https://docs.kraken.com/exchange/guides/general/historical-data, accessed 2026-12-16,
   official page.
6. Kraken, "Kraken EEA Terms of Service", effective 15 Dec 2025,
   https://assets-cms.kraken.com/files/51n36hrp/facade/5d0958c4d07e9e14c0dc39365647717db06243f5.pdf,
   accessed 2026-12-16, full text.
7. Dukascopy Bank SA, "Terms of Use",
   https://www.dukascopy.com/swiss/english/legal-pages/terms-of-use/, accessed 2026-12-16,
   official page (undated).
8. Interactive Brokers, "TWS API v9.72+: Historical Data Limitations" (deprecated),
   https://interactivebrokers.github.io/tws-api/historical_limitations.html, accessed 2026-12-16,
   official page.
9. Databento, "Pricing", https://databento.com/pricing, accessed 2026-12-16, official page.
10. Databento, dataset pages GLBX.MDP3 and XEUR.EOBI, https://databento.com/datasets/GLBX.MDP3,
    https://databento.com/datasets/XEUR.EOBI, accessed 2026-12-16, official page.
11. Databento, "User Agreement", https://databento.com/legal/user-agreement, accessed
    2026-12-16, full text.
12. Databento, "Part 1: Introduction to market data licensing",
    https://databento.com/blog/introduction-market-data-licensing, accessed 2026-12-16, official
    page (vendor blog; not used for a finding).
13. FirstRate Data, "Historical Intraday E-Mini S&P 500 Futures (ES) Data" and "License",
    https://firstratedata.com/i/futures/ES, https://firstratedata.com/about/license, accessed
    2026-12-16, official page.
14. PortaraCQG, "Historical Euro Stoxx 50 Intraday Data (DSX)", daily page and "Portara Data
    License", https://portaracqg.com/futures/int/dsx, https://portaracqg.com/futures/day/dsx,
    https://portaracqg.com/license/, accessed 2026-12-16, official page.
15. CME Group, DataMine catalog, https://datamine.new.cmegroup.com/catalog?category=F001,
    accessed 2026-12-16, official page (no prices without sign-in).
16. K. R. French, "Data Library",
    https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, accessed
    2026-12-16, official page.
17. L. W. Cong, X. Li, K. Tang, Y. Yang, "Crypto Wash Trading", Management Science 69(11),
    2023, 6427-6454, accepted version at University of Reading CentAUR,
    https://centaur.reading.ac.uk/113166/1/Crypto%20Wash%20Trading_final.pdf (publisher:
    https://pubsonline.informs.org/doi/abs/10.1287/mnsc.2021.02709), accessed 2026-12-16, full
    text (author's accepted manuscript in the institutional repository).
18. ECB, EXR API, USD and CZK reference rates of 2026-12-15,
    https://data-api.ecb.europa.eu/service/data/EXR/D.USD+CZK.EUR.SP00.A?lastNObservations=1&format=csvdata,
    accessed 2026-12-16, official page.

Leads not accessed: Deutsche Börse Data Shop (https://datashop.deutsche-boerse.com/, connection
timeout twice) for Eurex historical prices; IBKR Campus TWS API "Historical Data Limitations"
section (JavaScript navigation only, WebFetch 403); Databento per-GB price (portal login); CME
DataMine prices (sign-in); AQR data-set terms tab (inside each xlsx); Barchart terms.
