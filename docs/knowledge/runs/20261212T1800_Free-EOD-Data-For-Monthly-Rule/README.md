# Free end-of-day data for a monthly rule

- Run: 20261212T1800_Free-EOD-Data-For-Monthly-Rule
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-017   Decisions: D4, D1, D6
- Research question: Which free or cheap end-of-day data sources (index provider, exchange, central bank FX, broker) are reliable and licence-compatible enough to drive a month-end rule on VWCE or a global index and to backtest it, so that the fixed yearly data cost of a low-frequency bot is about zero?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: A month-end rule on VWCE or a global index can be run and
  backtested at a fixed data cost of about 0 CZK a year. Expected building blocks: (a) ECB and
  ČNB reference FX rates, free with permissive reuse terms; (b) the ETF issuer's own NAV
  history (Vanguard) and index-provider levels (MSCI end-of-day, FTSE Russell) published
  free on their websites, but under "personal, non-commercial use" terms that forbid
  redistribution, so raw data must stay out of the public repository (as run 20261212T1500
  already did); (c) Deutsche Börse / Xetra end-of-day prices visible free on the exchange
  website, but bulk or programmatic historical data is a paid product (DataShop), and
  display versus non-display (algorithmic use) licensing may technically apply to automated
  use even of delayed data; (d) the IBKR API provides historical daily bars, but possibly
  only with a market-data subscription or above the USD 500 equity threshold; the Trading
  212 API has no price data. Expected conclusion: zero-cost is achievable for a personal,
  non-redistributed, human-confirmed monthly signal, with medium confidence; the main risks
  are licence wording (non-display use) and silent data errors, which a second
  independent source can catch.
- Why this prior: run 20261212T1500 fetched MSCI month-end levels and ECB FX for free;
  run 20261210T1800 priced only real-time data (EUR 16.25 a month at IBKR); exchanges
  commonly charge for non-display use of real-time data but treat delayed/end-of-day data
  more liberally; index providers commonly restrict use of their data.
- What would refute or change it: (1) exchange or index-provider terms that expressly
  require a paid licence for any automated or "non-display" use of end-of-day or delayed
  data by private persons; (2) no free source giving official month-end prices for VWCE or
  the index with enough history (for example only 5 years); (3) documented data-quality
  problems (missing distributions, wrong adjustments) in the free sources that would bias a
  backtest; (4) IBKR historical bars requiring a paid subscription for a small account. Any
  of these would keep a data line in `--fixed-cost-yearly` or require a paid feed.
- Search plan: primary sources only. (1) Deutsche Börse / Xetra: market-data policy,
  price list for delayed and end-of-day data, non-display policy, DataShop prices, terms of
  use of boerse-frankfurt.de / live.deutsche-boerse.com; (2) MSCI and FTSE Russell website
  terms of use and end-of-day data pages; (3) Vanguard UCITS ETF product page and its terms
  of use (NAV history download); (4) ECB data portal reuse policy and ČNB exchange-rate
  terms; (5) IBKR API documentation on historical data requirements and market-data
  subscriptions; Trading 212 API docs (price endpoints); (6) data-quality literature on
  free price data (peer-reviewed or regulator). Key terms: "non-display use end of day
  data licence", "delayed data free private use", "historical data market data subscription
  required", "terms of use index data personal non-commercial". Opposite-answer searches:
  "exchange end-of-day data licence fee non-display private investor", "index data
  licence required for automated trading", "free financial data errors backtest bias".
