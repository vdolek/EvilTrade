# Free continuous futures data for the trend overlay

- Run: 20261218T0900_Free-Continuous-Futures-Data-Overlay
- Status: complete
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-138, Q-147   Decisions: D6, D1
- Research question: Which free, licence-clean daily data can represent the 4 to 8 overlay markets (equity indices, gold, crude, 10-year government bonds, EUR/USD) back to at least 1990 with explicit roll handling (back-adjusted continuous series, roll dates and roll costs), how good is it (gaps, roll artefacts, look-ahead), and can a download script plus checksums and a roll module be added to `tools/backtest/`?
- Devil's advocate: no
- Plan: today's plan row for 09:00 ([20261218T0000_Daily-Plan](../20261218T0000_Daily-Plan/README.md)).
- Length: above 3 000 words because the per-market data table, the code and the quality checks belong together for the 15:00 run; splitting would have left the 15:00 run without either half.
- Code: adds `tools/backtest/futures_data.py` and `tools/backtest/test_futures_data.py`; no other shared file changed except a pointer in `tools/backtest/README.md`.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. *Real continuous futures:* there is **no** free, licence-clean source of daily settlement
     history of the overlay's actual contracts (Eurex FESX/FDAX/FGBL, CME ES/GC/CL/ZN/6E) back to
     1990 with roll dates. Exchanges sell history (CME DataMine, Eurex/Deutsche Börse) and the
     old free aggregators (Quandl/Nasdaq Data Link "CHRIS" wiki continuous futures, Stooq, Yahoo
     `=F`) are discontinued, unreachable, unadjusted or barred by their terms. One exception is
     expected: the US Energy Information Administration (EIA) publishes daily NYMEX crude
     futures prices for contracts 1 to 4 since the 1980s as US government data (public domain),
     which allows a genuine roll-adjusted crude series.
  2. *Synthetic futures from spot plus carry* is the practical free route, as in the long-sample
     trend literature (e.g. Hurst, Ooi and Pedersen, "A Century of Evidence on Trend-Following"):
     equity index future excess return ≈ total-return index minus the short rate (Kenneth French
     market excess return for the US from 1926 and developed Europe from 1990, usable privately
     but not redistributable); 10-year bond future ≈ excess return of a constant-maturity bond
     built from daily yields (FRED DGS10 from 1962; German 10-year yields from Bundesbank/ECB);
     EUR/USD future ≈ spot return plus the interest differential (FRED / ECB reference rates,
     DEM before 1999); crude from EIA contract prices; gold the weakest market (FRED dropped the
     LBMA series; free licence-clean daily gold back to 1990 may not exist).
  3. *Error of the proxies:* about 0.1 to 1 point a year of tracking difference for equity, FX
     and bonds (financing basis, cheapest-to-deliver and timing effects), much larger for crude
     if spot were used instead of futures. For a monthly or slower trend signal these errors are
     small relative to the signal; daily-rebalanced or intraday tests would need real contracts.
  4. *Tooling:* a download script (cache outside the repository, sha256 manifest committed, no
     raw licensed data committed), a roll module (back-adjusted series from front/next contract
     prices with explicit roll dates and a per-roll cost) and carry-construction functions with
     unit tests can be added to `tools/backtest/` in this run. Q-147 can then be tested on equity
     indices, bonds and FX (and crude), with gold as the gap.
- **Why this prior:** run 20261216T0600 found exchange data is a paid product and free data comes
  with personal-use terms; Stooq was unreachable and Yahoo rate-limited in run 20261217T1800; the
  trend literature had to splice spot and carry for pre-futures periods; US federal data
  (FRED-hosted Federal Reserve series, EIA) is generally public domain, while FRED marks some
  third-party series as copyrighted.
- **What would refute or change it:** a free, licence-clean source of real daily continuous
  futures (any exchange's free settlement archive, a working free aggregator with permissive
  terms); EIA terms or data that do not cover crude futures back to 1990; a free licence-clean
  daily gold series from before 1990; peer-reviewed evidence that spot-plus-carry proxies differ
  from real futures returns by more than about 2 points a year or change trend-following results
  materially; my own comparison of a proxy with a real futures series showing a large gap.
- **Search plan:** official pages only for facts of record: EIA petroleum spot/futures data pages
  and copyright policy; FRED series notes and FRED/St. Louis Fed legal terms (DGS10, DEXUSEU,
  DEXGEUS, gold series, ECB/Bundesbank rates); ECB Data Portal reuse policy and series (€STR,
  EONIA, euro area yield curve, EUR/USD reference rate); Bundesbank time series terms (German
  10-year yields); CME and Eurex free settlement/historical data pages; Nasdaq Data Link CHRIS
  status; LBMA price licence; Kenneth French data library (already read in run 20261216T0600).
  Peer-reviewed: Hurst/Ooi/Pedersen (2017, JPM), Moskowitz/Ooi/Pedersen (2012, JFE) data
  sections; papers on constructing futures returns and on roll methods (back-adjustment, ratio
  adjustment). Counter-evidence searches: "free historical futures settlement data download",
  "continuous futures free data", "synthetic futures return versus actual futures tracking error",
  "cheapest to deliver bond futures versus constant maturity yield return difference". Own check:
  download what is reachable, check gaps and roll artefacts, and where possible compare a proxy
  with a real futures series (e.g. EIA crude contract 1 roll-adjusted vs EIA spot; bond proxy vs
  any reachable futures series).

## TL;DR

No free, licence-clean source of real daily continuous futures (with roll dates) was found for the
overlay's equity-index, bond, FX or gold contracts; the one real-futures exception, EIA's NYMEX
crude contracts 1 to 4 (public domain), **stopped on 2024-04-05** (#1 to #4). The overlay can
still be tested on free data **as synthetic futures** built from spot or index data plus carry,
the method the long-sample trend literature uses before futures exist (#10, #12): US and European
equity excess returns (Kenneth French, private use only), 10-year US and German bonds from official
yields (public domain / ESCB reuse), and EUR/USD spot plus the rate differential, all daily from
1994 (US from 1962, Bund from 1997 daily and 1972 monthly) (#5, #6, #9). This is good enough for
equity indices and bonds (spot and futures trend strategies correlate at about 0.92 and 0.91; the
yield-based bond return is within about 0.1 point a year of exact repricing, #11, #12, #13), but
**not for crude** (own check: real roll-adjusted futures returned 1.5 points a year less than spot,
and a 12-month trend signal disagreed in 13.5 % of months, #14) and only coarsely for **gold**
(licence-clean data is a monthly average, LBMA history needs an IBA licence, #7, #8, #16). A
download script with checksums, a roll module and a carry module with 15 tests are now in
`tools/backtest/futures_data.py` (#19); the 15:00 run should use 5 markets (US and European
equity, US and German 10-year bonds, EUR/USD) and treat gold and crude as excluded or as a
low-confidence add-on.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | No free, licence-clean, downloadable source of daily settlement history of the overlay's actual contracts (Eurex FESX/FDAX/FGBL, CME ES/ZN/6E/GC) back to 1990 was found: Nasdaq Data Link CHRIS returned HTTP 403, Stooq did not answer, CME's settlement page returned 403, the counter-evidence search found only charting features and paid vendors (priced in run 20261216T0600). | own search, `data/search_log.md` rows 1, 4, 7 | search log | own | low (absence of evidence; a source may exist that was not found) |
| 2 | EIA publishes daily NYMEX WTI prices for contracts 1 to 4; contract 1 runs "1983-2024" and contract 2 "1985-2024"; the files end on 2024-04-05, while the EIA WTI spot series continues to 2026-12-15. | [3], [4] | table, crude rows; "Data 1" sheets | primary | high |
| 3 | EIA data is in the public domain and may be used and distributed, with an acknowledgment. | [1] | "Public domain and use of EIA content" | primary | high |
| 4 | EIA defines the crude contract expiry: "the third business day prior to the 25th calendar day of the month preceding the delivery month" (earlier business day if the 25th is not a business day); after expiry, contract 1 is the next month. | [2] | "Contract 1" | primary | high |
| 5 | Federal Reserve Board information is public domain ("may be copied and distributed without permission"); the Board series served by FRED start 1962-01-02 (10-year Treasury yield DGS10), 1954-01-04 (3-month bill DTB3) and 1999-01-04 (USD per EUR, DEXUSEU). | [5], [6] | "Copyright/trademark"; first csv rows | primary | high for the dates; medium that these FRED series are Board data (FRED's series pages did not load, the H.15/H.10 attribution is not checked in this run) |
| 6 | ESCB statistics (ECB and Bundesbank) may be reused free of charge if the source is quoted and the statistics are not modified; the Bundesbank's 10-year Bund yield exists daily from 1997-08 and monthly from 1972-09, Euribor 3-month monthly from 1994-01, USD/DEM daily up to 1998-12-30. No free pre-1994 DEM short rate was found. | [7], [8], [9] | "Common conditions"; series titles and first rows | primary | high |
| 7 | LBMA gold history is not licence-clean: "A licence from IBA is required in order to obtain, use or redistribute real-time or historical benchmark data", and the historical tables moved to the members' portal in November 2025. | [13], [14] | notes under the price table; article of 12 Nov 2025 | primary ([14] primary-old) | high |
| 8 | The World Bank Pink Sheet gives monthly gold (and WTI) prices from 1960 under CC BY 4.0, but the gold value is an "average of daily rates", not a month-end price. | [15], [16] | dataset terms, first paragraph; xlsx "Description" sheet | primary | high |
| 9 | Kenneth French data: US Mkt-RF daily from 1926-07-01 and Developed Europe Mkt-RF daily from 1990-07-02 (in USD over the US bill); "We do not allow redistribution of the data in any form". | [17] | top note; file headers | primary | high |
| 10 | Hurst, Ooi and Pedersen use futures returns where available and, before that, "cash index returns financed at local short-term interest rates", bonds scaled to constant duration; the costs of rolling are "not accounted for in our simulations". | [12] | p. 2 Data; Appendix A | peer-reviewed (third-party copy) | medium |
| 11 | Yield-based monthly US 10-year bond returns are "very close" to purchased series: 1962–2018 average 6.76 % vs 6.80 % (GFD) and 6.63 % (CRSP), R² 0.996 and 0.934; dataset CC BY. | [10] | abstract; Table 1 | peer-reviewed | medium |
| 12 | Trend-following on spot and on futures data correlate at 0.92 (indices), 0.91 (bonds) and 0.65 (commodities) since 1960; the gap is the cost of carry, "especially significant and volatile for commodities". | [18] | sect. 3.4; Table 7 | working-paper | medium (with #10, #11) |
| 13 | Own check of the bond formula: on US yields 1962–2018 the module's monthly return averages 6.38 % a year against 6.48 % for exact repricing of a 10-year par bond and 6.76 % for Swinkels' published sheet (tracking error vs exact 0.05 vs 0.23 points); the sheet evaluates duration at the end-of-month yield, which adds about 0.3 points a year. | own on [6], [11] | `data/overlay_data_check.txt`, keys `us10y_formula_check_*` | own | low |
| 14 | Own check, crude 1990-01 to 2024-03: holding contract 2 and rolling at EIA's expiry returned 2.54 % a year (2.05 % with an assumed 4 bp per roll) against 4.01 % for WTI spot and 4.00 % for a naive unadjusted splice; monthly correlation 0.954, tracking error 11.0 points a year, 12-month trend sign agreement 86.5 %. On 2020-04-20 contract 1 settled at −37.63 while the held contract 2 lost 18.38 %. | own on [2], [4] | `overlay_data_check.txt`, `crude_*` | own | low |
| 15 | Own check, roll calendar: a weekend-only calendar and one with US federal holidays (a proxy for NYMEX holidays) differ on 56 of 471 roll days, changing the 1990–2024 crude result by −0.10 points a year; a price-only roll detector agrees with the calendar on only 149 of 462 rolls because contract spreads are often smaller than daily moves, so it cannot validate rolls. | own on [2], [4] | `crude_roll_days` | own | low |
| 16 | Own check, averaging: World Bank monthly-average WTI has 33.5 % volatility and lag-1 autocorrelation 0.249, against 36.7 % and 0.143 for EIA month-end spot over 1990–2024; World Bank gold returns have lag-1 autocorrelation 0.185. An averaged series understates volatility and manufactures momentum at one month. | own on [4], [16] | `gold_wb_monthly_average`, `averaging_effect_wti` | own | low |
| 17 | Own check, FX: Fed noon-New-York and ECB 14:15-CET EUR/USD differ by a median 17.9 bp and their daily returns correlate only 0.63 (timing, not error); mean carry of a long-EUR future 1994–2026 was −0.24 % a year (Euribor 3m minus US bill). | own on [6], [8] | `eurusd_fed_vs_ecb`, `eur_future_synthetic_*` | own | low |
| 18 | Own check, equity: French Europe Mkt-RF in USD has 17.0 % volatility vs 14.9 % after removing the synthetic EUR/USD future (correlation 0.846), so a euro index future must not be proxied by the USD series. | own on [8], [17] | `europe_local_proxy_*` | own | low |
| 19 | Tooling: `tools/backtest/futures_data.py` (registry with licences, `fetch` with sha256 manifest and curl fallback, parsers, held-contract roll with roll cost, EIA crude expiry calendar, ratio back-adjustment, cost-of-carry and yield-based bond returns, quality report) with 15 passing unit tests; manifest of today's files in `data/manifest_20261218.json`. | own | `tools/backtest/`, `data/` | own | n/a (code) |

Every row has its excerpt in `data/sources.md`.

## Analysis

**What exists for free, market by market** (details and licences in `futures_data.SOURCES`):

| Market | Best free route | Daily from | Licence | Proxy quality for a monthly trend rule |
|--------|-----------------|------------|---------|----------------------------------------|
| US equity (ES/MES) | French US Mkt-RF (= total return minus 1-month bill) | 1926 | private use, no redistribution (#9) | good (#12: 0.92); missing the futures financing spread (12:00 run) |
| European equity (FESX/FSXE) | French Europe Mkt-RF (USD) minus synthetic EUR future | 1990 (with FX carry 1994) | as above | fair: broad developed Europe, not EURO STOXX 50; FX removal is approximate (#18) |
| US 10-year (ZN) | DGS10 + DTB3 via the module | 1962 | public domain (#5) | good for a constant-maturity bond (#11, #13); CTD and delivery option of the future not modelled |
| Bund (FGBL) | Bundesbank 10-year yield + Euribor 3m | 1997 (monthly 1972) | ESCB reuse (#6) | good, as above; Euribor only from 1994 |
| EUR/USD (6E/M6E) | Bundesbank USD/DEM to 1998 + ECB from 1999 + carry | 1989 spot, 1994 with carry | ESCB reuse (#6) | good; covered-interest-parity basis not modelled (source not accessible) |
| Crude (CL/MCL) | EIA contract 2 held and rolled | 1985 to **2024-04-05** | public domain (#3) | real futures, but 2.7 years missing at the end; spot is a poor proxy (#14) |
| Gold (GC/MGC) | World Bank monthly average | monthly 1960 | CC BY 4.0 (#8) | coarse: smoothed and autocorrelated (#16); LBMA needs a licence (#7) |

**Why the synthetic route is defensible.** A future's excess return equals the underlying's price
return plus income minus funding (cost of carry), so an index total return minus the bill rate, a
bond total return minus the bill rate, and spot FX plus the rate differential are the textbook
replications. Two independent sources use or validate exactly this: Hurst, Ooi and Pedersen splice
cash returns financed at short rates before futures existed (#10), and Lempérière et al. measure
0.92 / 0.91 correlation between spot and futures trend strategies for indices and bonds but only
0.65 for commodities (#12). My crude check reproduces the commodity problem in the data the overlay
would use (#14): over 34 years the real rolled future earned 1.5 points a year less than spot and
the 12-month signal flipped differently in about one month in seven.

**What the proxies miss.** (a) The equity futures financing spread (basis), which run 20261217T0600
found decisive at 0 to 0.6 % a year; the 12:00 run measures it and the 15:00 run must subtract it
from the synthetic series. (b) Bond futures deliver the cheapest-to-deliver bond with a delivery
option; no published return comparison with a constant-maturity series was found (self-check
search 18), so this error is unquantified; for a monthly trend rule it is second order next to the
duration difference (the FGBL CTD has a shorter maturity than 10 years, so scale positions by
duration, as Hurst et al. scale to constant duration, #10). (c) Roll costs: the module charges a
per-roll cost, and Hurst et al. explicitly leave it out (#10), so published trend returns are
slightly optimistic. (d) The Europe equity proxy is a broad USD index, not EURO STOXX 50 (#18).

**Data quality.** Gaps against a weekday calendar are holidays (longest gap 2 to 4 weekdays in
every daily series; EIA spot 9 weekdays; `overlay_data_check.txt`). The EIA contract series have
occasional one-day holes on single contracts (e.g. June 1995); the roll function drops such days
and spans two days. US bill and Bund yields have long unchanged runs only in near-zero-rate
periods. Bund yields were zero or negative on 810 days (2016–2021); the bond formula divides by
the yield, so the module evaluates duration and convexity at ±0.01 % there (tested). Look-ahead:
all carry rates enter with a one-period lag, durations use the start-of-period yield, the expiry
calendar uses only the date, and Fed and ECB FX fixings are taken at different times of day, so a
run must use one fixing per market (#17). Survivorship is not an issue for these indices and
generic contracts. Time zones: French data are US close, ECB 14:15 CET, Fed noon New York,
Bundesbank yields end of day; a monthly rule should use month-end values and trade the next day.
Licences: only public-domain and CC BY data may be committed; French and ESCB data stay in the
cache (ESCB forbids modified copies; French forbids any redistribution), which `SOURCES.commit_raw`
records.

**Deviations from the pre-registration.** The prior was confirmed on every main point with three
corrections: (1) the EIA crude contracts are not current, they end on 2024-04-05 (the prior
expected a live series); (2) gold is worse than expected, since the World Bank series is a monthly
average and LBMA history moved behind a licence; (3) a free pre-1994 DEM short rate was not found,
so FX carry and Bund excess returns start in 1994. The pre-registered "error of 0.1 to 1 point a
year" holds for bonds (0.1, #13) and is plausible for equity (financing spread, 12:00 run), while
crude spot is off by 1.5 points and 11 points of tracking error (#14), larger than the prior
range. The planned comparison of a bond proxy with a real bond future was not possible (no free
futures data). The FRED news post on removing LBMA gold, the covered-interest-parity papers (NBER,
BIS) and the AQR-hosted copy of Hurst et al. were not accessible.

**Benchmark comparison.** Not applicable: this run assesses data and tools, not a strategy, so no
`benchmark.py` grid or `--project` output is reported and no trial was added to `trials.md` (the
only return figures are data-quality statistics of single markets, not tested rules).

**Counter-arguments.** A trend overlay's edge in the literature comes largely from commodities and
from breadth (58 to 67 markets); dropping crude and gold leaves five correlated developed-market
series, so a test on them is a test of a weaker overlay than the AQR factor of run 20261217T0600.
Synthetic series are smoother than tradable ones on roll days and ignore margin calls, limit moves
and exchange holidays. And a test on 1994–2026 with 2010 onward as hold-out has only about 16 years
in-sample for five markets, so the deflated Sharpe ratio will be wide.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #2 EIA crude contracts end 2024-04-05 | [3] table re-read; [4] files parsed again by `overlay_data_check.py` | confirmed: "1983-2024", "1985-2024"; last rows 2024-04-05 | none |
| #7 LBMA history needs an IBA licence | [13] raw page text | confirmed word for word | none |
| #11 Swinkels Table 1 (6.76 / 6.80 / 6.63 %, R² 0.996 / 0.934) | [10] PDF text, Table 1 | confirmed; added #13 after finding the sheet's duration timing | added row #13 |
| Counter-evidence searches | search log rows 17, 18 | no evidence that proxies fail for indices or bonds; one more source ([18]) supports the commodity caveat | added #12 |
| Confidence caps | all rows | #10 third-party copy capped at medium; #12 working paper raised to medium only together with #10, #11; all own rows low | none |

## Implications for EvilTrade

- **D6 (backtesting):** Q-138 is answered for data and code: the roll module and synthetic-futures
  constructors exist and are tested; validation on real continuous futures (the other half of
  Q-138) still needs a paid or credit-based sample (open question 1).
- **Q-147 (15:00 run):** test the overlay on **5 markets**: US equity, European equity (FX-adjusted),
  US 10-year, Bund, EUR/USD, from 1994 (Bund daily from 1997; use monthly yields for 1994–1997),
  with the 12:00 financing spread subtracted from the equity series and an explicit roll cost.
  Crude can only be added for 1990–2024-03 from real EIA contracts, and gold only as a monthly
  average with a one-month execution lag; both are low-confidence add-ons, consistent with run
  20261218T0600 (unreviewed), which recommends building the overlay without commodity futures.
- **D1:** no direct change, but a 5-market overlay has less breadth than the published factor; a
  15:00 result in the published range would be surprising, one well below it expected.
- **Questions for the user:** None.

## Open questions

- 2026-12-18 | 20261218T0900_Free-Continuous-Futures-Data-Overlay | Backtesting and data | D6, D1 | P2 | Validate the synthetic futures series (equity, 10-year bond, EUR/USD) against real continuous futures on a sample, e.g. Databento's USD 125 sign-up credit for CME ES/ZN/6E daily bars since 2010 (run 20261216T0600): what is the tracking error and the 12-month trend-sign agreement?
- 2026-12-18 | 20261218T0900_Free-Continuous-Futures-Data-Overlay | Backtesting and data | D6 | P3 | Is there a free, licence-clean source of NYMEX crude and COMEX gold settlement history after EIA's contract series ended on 2024-04-05 (and of DEM short rates before 1994)? Without it, crude and gold cannot be tested to date on real futures.

## Sources

1. U.S. Energy Information Administration, "Copyrights and Reuse", https://www.eia.gov/about/copyrights_reuse.php, accessed 2026-12-18, official page.
2. EIA, "Definitions, Sources and Notes: Futures Prices (NYMEX)", https://www.eia.gov/dnav/pet/TblDefs/pet_pri_fut_tbldef2.asp, accessed 2026-12-18, official page.
3. EIA, "NYMEX Futures Prices", daily table, https://www.eia.gov/dnav/pet/pet_pri_fut_s1_d.htm, accessed 2026-12-18, official page.
4. EIA, daily history files RCLC1d, RCLC2d, RCLC3d, RWTCd, https://www.eia.gov/dnav/pet/hist_xls/, accessed 2026-12-18, official data (full).
5. Board of Governors of the Federal Reserve System, website policies, https://www.federalreserve.gov/disclaimer.htm, accessed 2026-12-18, official page.
6. FRED (Federal Reserve Bank of St. Louis), csv of DGS10, DTB3, DEXUSEU, https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10 (etc.), accessed 2026-12-18, official data.
7. ECB, "Policy regarding the reuse of ESCB statistics", https://www.ecb.europa.eu/stats/ecb_statistics/governance_and_quality_framework/html/usage_policy.en.html, accessed 2026-12-18, official page.
8. ECB Data Portal API: EXR D.USD.EUR.SP00.A, FM M.U2.EUR.RT.MM.EURIBOR3MD_.HSTA, EST B.EU000A2X2A25.WT, https://data-api.ecb.europa.eu/, accessed 2026-12-18, official data.
9. Deutsche Bundesbank time-series API: BBSIS 10-year yield (daily, monthly), BBEX3 USD/DEM, BBEX3 gold Frankfurt, https://api.statistiken.bundesbank.de/, accessed 2026-12-18, official data.
10. L. Swinkels, "Treasury Bond Return Data Starting in 1962", Data 4(3):91, 2019, https://repub.eur.nl/pub/117405/Swinkels-2019-Data.pdf, accessed 2026-12-18, full text (author's institutional repository).
11. L. Swinkels, dataset "International Monthly Government Bond Returns" and Readme, doi 10.25397/eur.8152748, https://ndownloader.figshare.com/files/38737083, accessed 2026-12-18, official data (CC BY).
12. B. Hurst, Y. H. Ooi, L. H. Pedersen, "A Century of Evidence on Trend-Following Investing", Journal of Portfolio Management 44(1), Fall 2017, https://fairmodel.econ.yale.edu/ec439/hurst.pdf, accessed 2026-12-18, **third-party copy** (published version on a Yale course page; original AQR link https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing returned an empty PDF).
13. LBMA, "LBMA Precious Metal Prices", https://www.lbma.org.uk/prices-and-data/lbma-precious-metal-prices, accessed 2026-12-18, official page.
14. LBMA, "LBMA Benchmark Prices Data Tables Are Moving", 12 November 2025, https://www.lbma.org.uk/articles/lbma-benchmark-prices-data-tables-are-moving, accessed 2026-12-18, official page.
15. World Bank, "Terms of Use for Datasets", https://www.worldbank.org/ext/en/legal/terms-conditions/datasets, accessed 2026-12-18, official page.
16. World Bank, "CMO Historical Data Monthly" (Pink Sheet), updated 2 December 2026, https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx, accessed 2026-12-18, official data.
17. K. R. French, Data Library page and daily factor files, https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, accessed 2026-12-18, official page and data.
18. Y. Lempérière, C. Deremble, P. Seager, M. Potters, J.-P. Bouchaud, "Two centuries of trend following", arXiv:1404.3274v1, April 2014, https://arxiv.org/pdf/1404.3274, accessed 2026-12-18, full text (preprint).

Leads not accessed: FRED news post on removing IBA (LBMA) data, https://news.research.stlouisfed.org/2022/01/ice-benchmark-administration-ltd-iba-data-to-be-removed-from-fred/ (empty reply); Du, Tepper, Verdelhan, "Deviations from Covered Interest Rate Parity", NBER w23170 (403) and Banco de Portugal copy (HTML only); BIS Quarterly Review September 2016, r_qt1609e.pdf (HTML only); Nasdaq Data Link CHRIS (403); CME settlements page (403); Banque de France gold prices (HTTP 400); Stooq (no answer).
