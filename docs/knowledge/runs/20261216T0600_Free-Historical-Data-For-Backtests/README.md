# Free historical data for backtests

- Run: 20261216T0600_Free-Historical-Data-For-Backtests
- Status: in progress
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
