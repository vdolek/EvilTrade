# Free continuous futures data for the trend overlay

- Run: 20261218T0900_Free-Continuous-Futures-Data-Overlay
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-138, Q-147   Decisions: D6, D1
- Research question: Which free, licence-clean daily data can represent the 4 to 8 overlay markets (equity indices, gold, crude, 10-year government bonds, EUR/USD) back to at least 1990 with explicit roll handling (back-adjusted continuous series, roll dates and roll costs), how good is it (gaps, roll artefacts, look-ahead), and can a download script plus checksums and a roll module be added to `tools/backtest/`?
- Devil's advocate: no
- Plan: today's plan row for 09:00 ([20261218T0000_Daily-Plan](../20261218T0000_Daily-Plan/README.md)).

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
