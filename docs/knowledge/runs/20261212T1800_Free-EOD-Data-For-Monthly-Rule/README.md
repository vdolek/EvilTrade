# Free end-of-day data for a monthly rule

- Run: 20261212T1800_Free-EOD-Data-For-Monthly-Rule
- Status: complete
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-017   Decisions: D4, D1, D6
- Research question: Which free or cheap end-of-day data sources (index provider, exchange, central bank FX, broker) are reliable and licence-compatible enough to drive a month-end rule on VWCE or a global index and to backtest it, so that the fixed yearly data cost of a low-frequency bot is about zero?
- Devil's advocate: no
- Length: about 3 600 words from TL;DR to Sources, of which about 1 000 are the 14-row Key findings table; not split because licence, quality and cost answer one question (Q-017) for one design decision.
- Plan: today's plan row for 18:00 ([20261212T0000_Daily-Plan](../20261212T0000_Daily-Plan/README.md)).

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

## TL;DR

A month-end rule on VWCE can be run on free, legally usable end-of-day data, so the fixed yearly
data cost of a low-frequency bot is 0 CZK. Since 23 August 2026 EU law obliges Xetra to publish
delayed trade data free of charge, without registration, in machine-readable daily files, and
Deutsche Börse licenses that data free to any user who does not sell it; its fee-liable
"non-display" (algorithmic) use is defined only for real-time data. A 10-year backtest still
needs an index proxy (VWCE exists only since July 2019), and index providers' and Vanguard's
websites allow only personal, non-commercial and largely manual use, so raw index data must stay
out of the public repository. The main remaining risk is data quality, not cost: on one test day
the last trade of the day differed from the closing-auction price by 0.57 %, so the bot must pick
the official close deliberately and cross-check it.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Trading venues must make their pre- and post-trade data available to the public "free of charge 15 minutes after publication in a format that is machine-readable and usable for all users, including retail investors". | [1] | MiFIR Art. 13(2) (consolidated text in ESMA's Interactive Single Rulebook) | primary | high |
| 2 | The delayed data must be accessible "without requiring any type of registration"; post-trade data must allow clients "to automate data extraction", in a daily file kept "at least until and including the next business day". For venues authorised before 23 November 2025 this applies "from 23 August 2026". | [2] | Delegated Regulation (EU) 2025/1156, Art. 23, 25(b), 27 | primary | high |
| 3 | Deutsche Börse runs this service for Xetra: free delayed post-trade files (15-minute delay, updated each minute, kept until midnight of the following business day; the listing on 2026-12-12 showed "DaysToKeepOnWebpage":"1" and a daily file for 2026-12-11). The licence is free "if the Delayed Data User does not commercialize the Delayed Data"; commercialisation means selling the data or value-added services to third parties. | [3], [4] | MD+S "Delayed data" page; file-service Terms of Use I.1, I.2; JSON listing | primary | high |
| 4 | Deutsche Börse's fee-liable "Non-Display Data Usage" (use by programs, e.g. for trading) is defined as use "of Real-time Data"; real-time means a delay "of less than 15 minutes". "No Data Fees are charged for Delayed Data." The non-display licence for "Xetra ETFs & ETPs" costs EUR 120 a month (1 to 2 devices), which therefore applies only to real-time use. | [5], [6], [19] | MDDA GTC 10_1 definitions; Price List 16_1 C.1.1 and D.2 (p. 13); Non-Display GTC 5_1 definitions | primary | high (with #1, #3) |
| 5 | Deutsche Börse's investor portal offers a free price-history download of Frankfurt Stock Exchange (FWB) data under the same rule: free licence unless the user commercialises the data. This is the free route to VWCE's Xetra history before the bot starts collecting daily files. | [7] | live.deutsche-boerse.com disclaimer, "Download Price History", I. Licence Grant | primary | high for the terms; medium that the download covers the Xetra venue (the terms say FWB-Data; Xetra is operated by FWB) |
| 6 | Own test on the free Xetra daily file of 2026-12-11: 2 606 VWCE trades (2 241 in the order book "CLOB", 365 in the retail segment "RETL", trading until 20:58 UTC). The largest late order-book trade, 6 195 units at EUR 165.00 at 16:35:55 UTC, fits the closing auction; the last trade of the day was EUR 164.06, 0.57 % lower. The file has no field that marks the auction. | [4], own | `data/vwce_close_check.txt` | own | low (one day; the auction is identified by time and size, not by a flag) |
| 7 | ECB statistics (including the daily CZK/EUR reference rate, also via a free API) may be reused "free of charge ... irrespective of any subsequent commercial or non-commercial use", provided the source is quoted and the data are not modified. On 2026-12-10 the ECB rate was 24.474 CZK/EUR; the ČNB rate used by run 20261210T1800 was 24.470. | [8], [8b] | ECB statistics usage policy; EXR API rows | primary | high |
| 8 | Vanguard's UK website licenses its content (prices, NAV, documents) only "for your personal, informational and non-commercial use" and forbids "repeated automated access" other than tools Vanguard provides. VWCE's inception date is 23 July 2019, so its own price history covers about 7.4 years. | [9], [10] | Terms of use, "User license" and restrictions; factsheet p. 1 | primary | high |
| 9 | LSEG's website terms (the owner of FTSE Russell) allow storing pages only "for your personal, non-professional use" and forbid "any bot, script, automation software, or other automated tool" on the site. FTSE All-World index levels from that site can be used only manually and privately. | [11] | Website terms s. 9, 10 | primary | high for the terms; medium that they govern FTSE Russell index pages (the FTSE-specific terms URL returned 404) |
| 10 | IBKR: historical bars come with a paid Level 1 subscription ("historical bar data"), which needs about USD 500 of equity plus the fee; demo accounts cannot subscribe. Without a subscription the API returns only delayed or "Delayed Frozen" (previous day) quotes. IBKR has no data for delisted securities and its historical data can change when re-requested. | [12], [13], [14] | Market data requirements; delayed-data table; historical-data limitations | primary | high |
| 11 | Trading 212's API gives no price history: its 22 operations (v0) cover account, history, metadata, orders, pies and positions; a position carries a "currentPrice", which is not real-time (API Terms cl. 7.1(b)) and may not be redistributed (cl. 7.1(e)). Usable only as a cross-check at order time. | [15], [16] | API Terms cl. 7.1, p. 8; OpenAPI bundle `paths`, schema `Position` | primary | high |
| 12 | Commercial databases also contain errors: "naive use" of Datastream equity returns "can have a large impact on economic inferences", which screening removes. | [17] | Abstract | peer-reviewed (abstract only) | medium |
| 13 | Free sources (Yahoo, MSN) matched CRSP closing prices well enough for research on large, well-known firms in a 2003 to 2007 sample of 60 stocks. | [18] | Abstract | peer-reviewed (abstract only; small sample, old) | low |
| 14 | With free data (fixed cost 0) a once-a-month overlay at Trading 212 on the CZK account needs 7.18 % gross against the 7 % benchmark (3 years, 1 round trip, 2 000 CZK; 718 bps per round trip). With real-time Xetra data at IBKR (4 772 CZK a year) it would need 240.67 % at 2 000 CZK, 16.17 % at 50 000 CZK and 12.43 % at 100 000 CZK. | own, `tools/benchmark.py` | `data/data_cost_grid.txt` | own (recomputes primary inputs) | low (model) |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What a month-end rule needs

A 10-month SMA or 12-month momentum rule on VWCE (runs 20261211T0300, reviewed, and
20261212T1500, unreviewed) needs four kinds of data:

1. **Live signal input**: one reliable price per month (the last trading day's close) of the
   instrument or index that drives the rule, plus the previous 9 to 12 month-ends.
2. **Backtest history**: monthly total-return levels over as many decades as possible, to judge
   the rule before using it (D6: edge is judged on history, never on the micro test).
3. **FX**: CZK/EUR for measuring returns in CZK and, separately, the ČNB rate for tax records
   (run 20261210T0600; the tax rules require the ČNB rate or the GFŘ uniform rate).
4. **Execution cross-check**: the price at which the order will roughly fill.

### Live signal input: free and licence-compatible (rows 1 to 5)

The prior expected the hard part to be licensing: exchanges charge for "non-display" use, which
usually means any use by a program, and that could have made an automated signal fee-liable
even with delayed data. The evidence points the other way, and more strongly than expected.

- EU law now requires free, machine-readable, registration-free delayed data that clients can
  extract automatically (#1, #2). This is a legal duty of the venue, not a goodwill offer, so
  it is unlikely to disappear.
- Deutsche Börse's own documents define fee-liable non-display use only for real-time data
  (delay under 15 minutes), state that no data fees apply to delayed data, and grant a free
  licence for the delayed files to anyone who does not commercialise them (#3, #4). A private
  investor who computes a signal for their own account and does not sell the data or a
  service is inside the free licence. The EUR 120 a month non-display fee for Xetra ETFs is a
  real-time product and does not apply.
- Limits: the daily file stays online only until the next business day (#2, #3). The bot must
  download it every business day, or at least on the last trading day of the month and the day
  after, and keep its own history. A missed download is recoverable from the investor portal's
  free price history (#5), which is a manual step.
- Practical design: the bot reads the Xetra post-trade daily file after 22:00 on the last
  trading day of the month (the file is complete after the retail segment closes), extracts
  VWCE (ISIN IE00BK5BQT80), and stores one row: date, closing-auction price, volume, VWAP,
  last trade. The signal uses the stored history. The 10-month SMA needs only 10 month-ends, so
  VWCE's own history since 2019 is enough for live operation.

### Data quality is the real risk (rows 6, 12, 13)

The free files are raw trade reports without warranty (#3, terms II). On 2026-12-11 the file
had 2 606 VWCE trades in two segments; the retail segment trades until 22:00 CET, and its last
trade was 0.57 % below the trade that fits the closing auction (#6). A naive "last trade of the
day" would therefore not be the official closing price. For a month-end SMA rule this matters
only when the price is within about half a percent of the moving average, but exactly those
months decide a switch. Commercial databases have the same class of problem (#12), and free
sources can be good enough for liquid instruments (#13), but the free-source evidence is weak
(one old journal study with 60 stocks). The defensive design is cheap:

- define the signal price as the closing-auction trade (order book, about 17:35 CET, the
  largest trade in the closing minutes) and store the VWAP and last trade beside it;
- cross-check with a second, independent source: the Trading 212 position "currentPrice" at
  order time (#11) or the investor-portal close (#5), and stop for human review when they
  differ by more than a set tolerance (for example 0.3 %);
- optionally require the price to be more than a small band (for example 0.5 %) beyond the SMA
  before switching, so that a data error of that size cannot flip the signal. This is a rule
  change and must be backtested and counted as a trial (Q-055);
- keep the "data stale" kill rule of run 20261212T1200 (unreviewed): no fresh file, no order.

### Backtest history: free but personal, manual and not redistributable (rows 5, 7 to 9)

VWCE exists only since 23 July 2019 (#8), so any 20 to 30 year test needs an index proxy
(MSCI ACWI or FTSE All-World). The index providers and Vanguard allow personal, informational,
non-commercial use of their websites, and LSEG and Vanguard forbid automated access (#8, #9).
MSCI's own terms could not be read from the container (reCAPTCHA); a search-engine snippet
suggests "informational, non-commercial purposes only", which is a lead, not evidence. Run
20261212T1500 fetched MSCI month-end levels through MSCI's chart service and correctly kept the
raw data out of the repository. Consequences: (a) a one-off personal backtest is consistent with
these terms as far as they could be read, but raw index levels must never be committed to the
public repository (results and derived statistics only, as run 1500 did); (b) the live bot
should not depend on index-provider websites, because automated fetching is either forbidden
(LSEG, Vanguard) or unverified (MSCI). The live signal on VWCE's own Xetra price avoids that.
ECB FX data has the most permissive terms (#7). ČNB could not be reached from the container
(also in run 1500); the bot on the user's home server can fetch ČNB rates for the tax records.
The 4 bps difference between ECB and ČNB on 2026-12-10 is irrelevant for a signal but not for
tax, so the two uses keep separate sources.

### Brokers as data sources (rows 10, 11)

Neither broker solves the data question for free. Trading 212 has no price-history endpoint
(#11). IBKR's historical bars need a paid Level 1 subscription and USD 500 of equity (#10), the
same cost item as in run 20261210T1800; the free delayed or previous-day quote is a usable
cross-check for an IBKR-based bot, not a history. IBKR's own warning that its historical data
is adjusted and can differ between requests (#10) is another reason to store the bot's own
history.

### Effect on the benchmark comparison (row 14)

With the data cost at 0, a once-a-month overlay at Trading 212 on the user's CZK account needs
about 7.17 % to 7.18 % gross against the 7 % scenario (1 round trip a year, 1 and 3 years) at
2 000 to 50 000 CZK, and 7.51 % to 7.52 % with 2 round trips at 2 000 and 5 000 CZK (8.28 % at
50 000 CZK over 3 years, tax cliff), which matches run 20261212T1500's grid. The 100 000 CZK
row is higher (7.94 % and 8.73 % over 3 years) because of the gross-proceeds tax cliff, not data.
If a design used real-time Xetra data at IBKR prices, the break-even would be about 241 % to 246 % at 2 000 CZK,
99 % to 103 % at 5 000 CZK, 16 % to 17 % at 50 000 CZK and 11 % to 13 % at 100 000 CZK (1 and 3 years,
`data/data_cost_grid.txt`, all four benchmark scenarios there). Parameters: `--trade-fx-pct
0.0015` (Trading 212 FX per side on a CZK account, BENCHMARK.md), `--half-spread-pct 0.0002`
(verified, run 20261211T1500), `--position-fraction 1`, `--round-trips 1 2`, all other values
the BENCHMARK.md defaults (TER 0.14 %, tax 15 %, 100 000 CZK exemption on both sides, since an
ETF is a security), `--fixed-cost-yearly 0` and `4772` (EUR 16.25 × 12 at 24.470, run
20261210T1800). So the free-data finding is what keeps a monthly design viable at the test size;
the real-time cost alone would rule it out below about 50 000 CZK. This run does not assess a
strategy, so PROTOCOL 4.4 does not apply; the overlay's return-over-time estimate is in runs
20261211T0300 and 20261212T1500.

### Counter-arguments and limitations

- **Licence interpretation.** "Commercialise" is defined by examples (selling the data or
  services to third parties). Trading one's own account for profit is not listed, and the
  real-time definitions make clear that the fee-liable automated use is real-time use. Still,
  this is a reading of contract terms by a non-lawyer; a short written confirmation from
  Deutsche Börse MD+S (data.services@deutsche-boerse.com) would remove the residual doubt. It is
  not needed before a paper stage.
- **Other exchanges differ.** The counter-search found that CME moved end-of-day data into
  fee-liable delayed licences (trade press, rejected as evidence). The finding is specific to
  Xetra under EU law; a design on US or other non-EU venues would need its own check.
- **Publishing the repository.** The Deutsche Börse terms list paid onward dissemination as
  commercialisation; free publication is not listed, but the conservative rule (no raw market
  data in the public repository) costs nothing and also covers Vanguard, LSEG, MSCI and Trading
  212 (cl. 7.1(e)).
- **Service continuity.** The obligation exists since August 2026 for this format; file layouts
  can change. The bot must validate the schema and fail loudly (no order) on any change.
- **One-day quality test.** Row 6 rests on a single day and an inferred auction trade. A month of
  daily files compared with the investor-portal close would measure the error rate properly
  (open question below).

### Deviations from the pre-registration

- The prior (zero data cost achievable, medium confidence) is confirmed and strengthened: the
  free, machine-readable Xetra delayed data is a legal obligation (#1, #2), which the prior did
  not anticipate, and Deutsche Börse's non-display fees cover only real-time data, which removes
  the main licence risk (refutation condition 1 not met).
- Refutation condition 2 (too little history) holds for the ETF itself (7.4 years) but not for
  live operation; backtests need an index proxy, as expected.
- Refutation condition 4 holds: IBKR historical bars require a paid subscription (#10). It does
  not change the conclusion because the exchange's free data covers the need.
- MSCI's terms could not be read (reCAPTCHA in the container; a browser workaround was blocked
  by the session's safety rules and not pursued). The planned check of index-provider terms is
  therefore complete only for LSEG/FTSE Russell (#9).

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1, #2 free machine-readable delayed data, no registration, from 23 Aug 2026 | ESMA ISR Art. 13 page and OJ text of DR 2025/1156, re-fetched | Confirmed word for word ("free of charge 15 minutes after publication in a format that is machine-readable and usable for all users, including retail investors"; "without requiring any type of registration"; "allow clients to automate data extraction"; "shall apply from 23 August 2026") | None |
| #3 free licence unless commercialised | mfs.deutsche-boerse.com/DETR-posttrade, re-fetched | Confirmed ("only granted free of charge if the Delayed Data User does not commercialize the Delayed Data") | None |
| #4 non-display defined on real-time data | MDDA GTC 10_1 PDF, re-fetched | Confirmed ("Non-Display Data Usage is accessing, processing or consumption of Real-time Data for purposes other than Display Data Usage") | Added Non-Display GTC 5_1 [19], found by the extra search, as an independent confirmation |
| #10 IBKR historical bars need a subscription | IBKR market-data requirements page, re-fetched | Confirmed ("Level 1 market data subscriptions provide: live watchlist data, tick-by-tick data, historical bar data, historical tick data."; "Demo accounts cannot subscribe to data") | None |

Extra counter-evidence search (search log #26): "Deutsche Börse delayed data terms of use
non-commercial private use automated trading prohibited MiFID delayed file service". It found
the separate Non-Display Agreement GTC 5_1, which also defines non-display use on real-time data
(delay under 15 minutes) and names delayed non-display licences only for TAIFEX and BMV
information. No source found that charges a private, non-commercial user for automated use of
delayed or end-of-day Xetra data. The conclusion survives.

Confidence caps: rows 1 to 5, 7 to 11 are `primary`, read in full and dated 2026 (high allowed
for facts of record; #5 and #9 lowered to medium for their applicability part). Rows 12 and 13
are abstracts (cap medium; #13 lowered to low for sample size and age). Rows 6 and 14 are own
calculations (low). No row exceeds its cap.

## Implications for EvilTrade

- **BENCHMARK.md (for the review):** for month-end or other end-of-day designs the fixed yearly
  data cost can be set to 0 CZK on primary evidence (#1 to #4). The 4 772 CZK real-time figure
  stays relevant only for intraday designs, which D3 already rules out.
- **D1 (go / no-go):** the once-a-month trend overlay the user called acceptable (U-6) is not
  blocked by data cost at any account size; its only costs are FX, spread and tax (row 14).
- **D4 (platform):** data does not force a move to IBKR. A human-confirmed design at Trading 212
  can take its signal from free Xetra data; at IBKR, free delayed quotes serve as a cross-check
  only.
- **D6 (validation):** the paper stage can use the same free data source as the live stage.
  Add data checks to the kill rules: no fresh daily file, closing price not identifiable, or a
  cross-check difference above the tolerance means no order and a message to the user.
- **Bot design:** a daily (or month-end plus next day) job that downloads the Xetra post-trade
  daily file, extracts VWCE, stores closing-auction price, VWAP and last trade in a private
  database on the home server, validates the schema, and never commits raw market data to the
  public repository. Backtests on index data stay personal and publish derived results only.

Questions for the user: None.

## Open questions

Appended to the Inbox of `open-questions.md`:

- 2026-12-12 | 20261212T1800_Free-EOD-Data-For-Monthly-Rule | Backtesting and data | D6, D1 | P2 | How reliably can the official Xetra closing-auction price of VWCE be identified in the free delayed post-trade daily files (no auction flag), measured over at least 20 trading days against the investor-portal close, and how often would a price error of 0.1 % to 0.6 % have flipped a month-end 10-month SMA signal on VWCE or MSCI ACWI (distribution of the month-end distance to the SMA)?
- 2026-12-12 | 20261212T1800_Free-EOD-Data-For-Monthly-Rule | Backtesting and data | D1, D6 | P3 | Do MSCI's website and index-data terms allow a private person's non-commercial backtest and a live signal on MSCI ACWI levels fetched from msci.com? (msci.com shows a reCAPTCHA to the research container; needs a manual read.) Only matters if the live signal uses the index rather than VWCE's own Xetra price.

## Sources

1. ESMA, Interactive Single Rulebook, MiFIR Article 13 "Obligation to make pre-trade and post-trade data available on a reasonable commercial basis" (consolidated text). https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mifir/article-13-obligation-make-pre-trade-and , accessed 2026-12-12, official page.
2. Commission Delegated Regulation (EU) 2025/1156 of 12 June 2025 (RTS on market data under MiFIR), OJ L 2025/1156, 3.11.2025. https://publications.europa.eu/resource/celex/32025R1156 (EUR-Lex HTML returned empty responses), accessed 2026-12-12, full text.
3. Deutsche Börse Market Data + Services, "Delayed data" (MiFID II disaggregated information products, delayed). https://mds.deutsche-boerse.com/mds-en/real-time-data/Delayed-data , accessed 2026-12-12, official page.
4. Deutsche Börse, MiFID II delayed file service, Xetra post-trade: page with Terms of Use https://mfs.deutsche-boerse.com/DETR-posttrade , listing https://mfs.deutsche-boerse.com/api/DETR-posttrade , daily file DETR-posttrade-daily-2026-12-11.json.gz, accessed 2026-12-12, official page (raw file not stored).
5. Deutsche Börse AG, General Terms and Conditions to the Market Data Dissemination Agreement, version 10_1, effective 1 August 2026. https://mds.deutsche-boerse.com/resource/blob/5353324/7f5b78cb801aa717f72d58cac8725956/data/MDDA_GTC_10_1.pdf , accessed 2026-12-12, full text.
6. Deutsche Börse AG, Price List to the Market Data Dissemination Agreement, version 16_1, valid as of 1 August 2026. https://mds.deutsche-boerse.com/resource/blob/5353328/480628e5e12c9126a6a67030377d2a6e/data/MDDA_Price_List_16_1.pdf , accessed 2026-12-12, full text.
7. Deutsche Börse, live.deutsche-boerse.com disclaimer, section "Download Price History" (Terms of Use). https://live.deutsche-boerse.com/en/disclaimer-en , accessed 2026-12-12, official page.
8. European Central Bank, "ECB statistics usage policy" (reuse of ESCB statistics). https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html , accessed 2026-12-12, official page. 8b: ECB Data Portal API, EXR D.CZK.EUR.SP00.A, https://data-api.ecb.europa.eu/service/data/EXR/D.CZK.EUR.SP00.A?startPeriod=2026-11-25&format=csvdata , accessed 2026-12-12, official data.
9. Vanguard Asset Management, website terms of use (UK professional site and UK fund directory). https://www.vanguard.co.uk/professional/terms-and-conditions and https://www.vanguard.co.uk/uk-fund-directory/terms-and-conditions , accessed 2026-12-12, official page.
10. Vanguard, factsheet "Vanguard FTSE All-World UCITS ETF (USD) Accumulating", 31 October 2026. https://fund-docs.vanguard.com/FTSE_All-World_UCITS_ETF_USD_Accumulating_9679_EU_INT_UK_EN.pdf , accessed 2026-12-12, full text.
11. LSEG, Website Terms of Use. https://www.lseg.com/en/policies/website-terms-of-use , accessed 2026-12-12, official page.
12. Interactive Brokers, "Market Data Requirements" (API documentation). https://www.interactivebrokers.com/docs/market-data/requirements.md , accessed 2026-12-12, official page.
13. Interactive Brokers, TWS API "Delayed Data". https://www.interactivebrokers.com/docs/tws-api/doc/md/delayed-data.md , accessed 2026-12-12, official page.
14. Interactive Brokers, TWS API "Market Data Limitations". https://www.interactivebrokers.com/docs/tws-api/doc/md/market-data-limitations.md , accessed 2026-12-12, official page.
15. Trading 212, API Terms (beta). https://www.trading212.com/legal-documentation/API-Terms_EN.pdf , accessed 2026-12-12, full text.
16. Trading 212, Public API OpenAPI bundle v0. https://docs.trading212.com/_bundle/api.json?download , accessed 2026-12-12, official page.
17. Ince, O. S., Porter, R. B. (2006), "Individual Equity Return Data From Thomson Datastream: Handle With Care!", Journal of Financial Research 29(4), 463–479, DOI 10.1111/j.1475-6803.2006.00189.x. https://ideas.repec.org/a/bla/jfnres/v29y2006i4p463-479.html , accessed 2026-12-12, abstract only.
18. Flanegin, F., Racic, S., Rudd, D. (2009), "Accuracy and Cost of U.S. Financial Data", Journal of Applied Business Research. https://clutejournals.com/index.php/JABR/article/view/994 , accessed 2026-12-12, abstract only.
19. Deutsche Börse AG, General Terms and Conditions to the Agreement on Non-Display Data Usage (Non-Display Agreement), version 5_1, effective 01 August 2026. https://mds.deutsche-boerse.com/resource/blob/5353332/70941005adce9e355b05f00d01d683b4/data/NonDisplay_GTC_5_1.pdf , accessed 2026-12-12, full text.

Leads not accessed:
- MSCI terms of use and index terms (https://www.msci.com/legal/index-terms , https://www.msci.com/legal/terms-of-use): reCAPTCHA page from the container.
- ČNB exchange-rate pages and files (www.cnb.cz): connection closed by the network path, 3 attempts.
- FTSE Russell website terms (https://www.lseg.com/en/ftse-russell/legal/website-terms-use): 404.
- ESMA Guidelines on MiFID II/MiFIR obligations on market data (ESMA70-156-4263): only a copy on the Finnish FSA site was found; not needed because the law text was read.
