# Trend overlay on the global index in EUR and CZK

- Run: 20261212T1500_Trend-Overlay-Global-Index-EUR-CZK
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-050, Q-031   Decisions: D1, D5
- Research question: Does a long/cash 10-month SMA or 12-month momentum rule on a global equity index (MSCI ACWI or FTSE All-World), measured in EUR and in CZK over about 1999 to 2026, show the US pattern of lower return and about half the drawdown, after Trading 212 costs and Czech tax?
- Devil's advocate: no
- Length: about 3 300 words from TL;DR to Sources, mostly the 17-row Key findings table and the checklist; not split because the backtest, the rolling after-tax windows and the literature answer one question (Q-050) for one user decision (U-6).
- Plan: today's plan row for 15:00 ([20261212T0000_Daily-Plan](../20261212T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: Yes, broadly. On MSCI ACWI net total return (or the closest
  available global index) in EUR and in CZK over about 1999 to 2026, both rules (10-month SMA
  and 12-month time-series momentum, long index / cash otherwise, signals at month end) earn
  **less** than buy and hold, by roughly 0.5 to 2.5 points a year, and cut the maximum drawdown
  from about 50 % to 60 % (buy and hold, 2000 to 2003 and 2007 to 2009) to roughly 20 % to 35 %.
  Because the sample is short and contains two deep bear markets in its first decade, the full
  1999 to 2026 period may even show the rules roughly level with or slightly ahead of buy and
  hold, while the post-2009 subsample shows a clear shortfall (2 to 5 points a year). In CZK
  the drawdowns of buy and hold are somewhat smaller in some episodes and larger in others
  (CZK moves against EUR/USD); the rule's relative pattern stays the same. With Trading 212
  costs (0.15 % FX per side on a CZK account, spread about 0.02 %) the cost drag is about
  0.1 % to 0.3 % a year and does not change the picture; Czech tax matters only above
  100 000 CZK of gross proceeds a year.
- Why this prior: run 20261211T0300 (reviewed) found the US pattern (century shortfall
  0.4 to 0.7 points, post-2007 about 2 points, drawdown about halved), and international
  trend-following studies (Hurst, Ooi and Pedersen; Faber's international tests) report a
  similar risk-reduction profile across equity markets. A sample that starts in 1999 is
  favourable to timing (two crashes early on), so the full-period result may look better than
  the century US result.
- What would refute or change it: (a) on the global index the rules beat buy and hold in
  return over the full period **and** after 2009 (would turn the overlay from a risk choice
  into a candidate edge); (b) the drawdown reduction in EUR or CZK is much smaller than half
  (for example because the CZK investor's buy-and-hold drawdown is already small, or because
  whipsaws cluster), which would weaken the overlay option for U-6; (c) the return cost is
  well above 2 points a year in EUR or CZK, outside the range the user accepted in U-6;
  (d) peer-reviewed international evidence that single-index trend rules fail outside the US.
- Search plan:
  - Data (primary): MSCI end-of-day / month-end index levels for MSCI ACWI (code 892400) and
    MSCI World, net return, in EUR and USD, from msci.com; FTSE Russell factsheets for
    FTSE All-World as a cross-check; ČNB EUR/CZK and USD/CZK fixing history for CZK conversion;
    a cash-rate proxy (ECB €STR / EONIA or ČNB PRIBOR / ECB deposit rate) for the cash leg.
    Fallback if MSCI levels are not accessible: Kenneth French developed-markets or global
    data (USD) converted with ECB / ČNB rates, stated as a deviation.
  - Calculations: own backtest in `data/` (month-end signals, trade at the month-end level,
    cash earns a short rate or 0, costs per switch per Trading 212), full period and
    subsamples (start dates, 2009-07 onward, post-publication 2007 onward), report all
    variants tried (trial count, Q-055). Then `tools/benchmark.py --grid` and `--project`.
  - Literature: peer-reviewed international trend / moving-average timing studies on
    non-US equity indices (key terms: "moving average" timing international equity markets
    out-of-sample; "time-series momentum" equity indices international; Faber global;
    Zakamulin; Georgopoulou and Wang; Clare et al.).
  - Opposite answer searches: "moving average timing beats buy and hold international equity
    indices after costs" (for a return edge), and "trend following fails non-US equity markets
    whipsaw" / "moving average rule does not reduce drawdown" (against the risk benefit).

## TL;DR
On the benchmark's own index (MSCI ACWI net, month-end levels from MSCI, 2000-02 to 2026-11),
a long/cash 10-month SMA or 12-month momentum rule shows the US pattern only in part. Over the
whole sample it **beat** buy and hold by about 1.4 to 2.6 points a year in EUR and CZK, but
almost all of that came from the two bear markets of 2000 to 2009; after mid-2009 it trailed by
about 3 to 4 points a year, and in 10-year rolling windows it ended ahead only about half the
time (SMA10) or less (TSMOM12) (#2 to #7, own backtest, low). The drawdown benefit is real but
concentrated in rare deep bear markets: the worst loss fell from 54 % to 64 % to about 16 % to
20 %, yet after 2009 the rule's worst monthly drawdown was no smaller than buy and hold's
(#4, #7). The international literature agrees that trends exist in equity indices but that
single-index timing rules lose their edge after costs and in recent years (#9 to #13). For
the user's U-6 answer this means: the overlay remains a defensible **crash insurance** whose
expected cost is about 1 to 3 points a year in normal markets, with no guaranteed benefit within
a 1 to 10 year horizon.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | The MSCI month-end levels used here reproduce MSCI's own factsheet: ACWI net USD "11.95" % a year over 10 years and "7.16" % since 29 Dec 2000 (own recomputation 11.95 % and 7.17 %); the factsheet's maximum drawdown is "58.38" % (2007-10-31 to 2009-03-09, daily, USD). The ACWI was "launched on Jan 01, 2001"; earlier data is back-tested. | [1], [2] | Factsheet p. 1, performance and risk tables, footnote (Nov 30, 2026) | primary | high |
| 2 | Own backtest, CZK investor on a CZK account (signal on the EUR index, cost 0.17 % per switch, TER 0.14 %, cash at the CZ 1-month rate), 2000-02 to 2026-11: buy and hold 4.46 % a year, max DD 63.8 %; SMA10 7.02 % (+2.56, t = 0.96), max DD 16.5 %; TSMOM12 6.47 % (+2.01, t = 0.71), max DD 17.0 %. Same pattern in EUR (BH 5.98 %, SMA10 +2.20, TSMOM12 +1.41) and on MSCI World. | [2]–[5], own | `data/bt_acwi_mm_cash.txt`, `bt_world_mm_cash.txt` | own | low |
| 3 | The full-sample gain comes from 2000-02 to 2009-06 (BH −8.21 % a year in CZK; rules +3.5 %, i.e. +11.7 points, t = 2.2 to 2.4). After mid-2009 the rules trailed: CZK BH 12.01 %, SMA10 8.96 % (−3.05, t = −1.85), TSMOM12 8.13 % (−3.89, t = −2.69); last 10 years −2.5 to −3.8 points (EUR −3.5 to −4.4). | own | `data/bt_acwi_mm_cash.txt` | own | low |
| 4 | After mid-2009 the drawdown benefit disappears at month-end resolution: CZK max DD SMA10 16.5 % vs BH 15.8 %, TSMOM12 15.8 %; EUR 18.1 % / 19.8 % vs 19.7 %. Rule volatility stays lower (about 10 % vs 12 %). | own | `data/bt_acwi_mm_cash.txt` | own | low |
| 5 | Cash yield matters: with 0 % on cash the full-sample CZK advantage shrinks from +2.56 / +2.01 to +1.60 / +1.08 points and the post-2009 shortfall grows to −3.5 / −4.4 points. Trading 212 Invest accounts can earn interest on cash, but the CZK rate was not verified. | own, [13] | `data/bt_acwi_zero_cash.txt`; help-centre article | own; primary (interest eligibility) | low; high (eligibility only) |
| 6 | The CZK investor's buy-and-hold drawdown was deeper than the EUR investor's (63.8 % vs 54.4 % in 2000 to 2009) because the koruna appreciated (ECB: 36.827 CZK/EUR in Jan 1999, 24.409 in Nov 2026), about 1.5 points a year of currency drag on the unhedged index. | [3], own | ECB EXR series rows; `bt_acwi_mm_cash.txt` | primary (FX); own (drawdown) | high (FX); low (drawdown) |
| 7 | Rolling windows, CZK account, after costs and Czech tax (monthly starts 2000 to 2023): the rule ended with more money than buy and hold in 29 % to 30 % of 3-year windows, 36 % to 39 % of 5-year windows and 47 % to 50 % of 10-year windows; median difference −1.5 to −2.9 points a year (3 and 5 years) and −2.1 to +0.4 points (10 years). Median within-window drawdown 11 % to 16 % vs 14 % to 26 %; worst 17 % to 21 % vs 58.5 % to 63.8 %. | own | `data/rolling_after_tax.txt` | own | low |
| 8 | SMA10 exited 19 times in 27 years (median holding 10 months, 5 % of holdings over 36 months; 2 or more exits in 2018, 2022 and 2023); TSMOM12 exited 9 times (median 22 months, 22 % over 36 months; two exits in 2022). | own | `data/exits_per_year.txt` | own | low |
| 9 | Time-series momentum is "consistent and robust across all examined conventional asset classes from 1969 to 2015", with annualised returns of "2% to 15%" in equity markets, for long-short portfolios across 45 equity indices. | [6] | Abstract; section 4.1 | peer-reviewed (accepted manuscript) | medium |
| 10 | The same study finds "significant negative impacts of QE on time-series momentum profitability" in recent years. | [6] | Introduction | peer-reviewed (accepted manuscript) | medium |
| 11 | Trend following on stock indices since 1800: Sharpe 0.7, t-stat 10.2 (de-biased 6.3), for a long-short, gross-of-cost signal; "shorter trends have significantly withered". | [7] | Abstract; Table 8 | working-paper | low |
| 12 | Across 23 developed and 18 emerging index markets and 6 406 rules, predictability "diminishes drastically over time in all markets", markets "turn unpredictable in the last years", results are "very sensitive to ... moderate transaction costs", and past-best rules do significantly worse than buy and hold out of sample. | [8] | Abstract | abstract | medium (with #13) |
| 13 | On the Budapest BUX index 1998 to 2022, 45 % of 4 619 moving-average variants beat buy and hold without costs and "only 9 per cent" with costs; most in-sample winners failed out of sample, and the robust variant's out-of-sample outperformance was not significant at 1 %. | [9] | Abstract; introduction summary | peer-reviewed | medium (with #12) |
| 14 | Counter-evidence: cross-country "moving average distance" portfolios "yield abnormal profits after transaction costs" with double-digit alphas (a cross-sectional index-selection design, not a single-index long/cash rule). | [10] | Abstract | abstract | medium |
| 15 | Trend following in pan-European equity allocation through 2000 to 2008 "offers a substantial improvement in risk-adjusted performance compared to traditional buy-and-hold portfolios". | [11] | Abstract | working-paper (abstract) | low |
| 16 | Trading 212 converts an order in another currency at "spot exchange rate + 0.15% FX fee"; on the user's CZK account every switch of an EUR ETF pays it. | [12] | Article body | primary | high |
| 17 | `benchmark.py` (CZK account, per-trade FX 0.15 %, 7 % scenario, 3 years): break-even 7.18 % gross at 1 round trip for 2 000 to 50 000 CZK (718 bps per round trip), 7.94 % at 100 000 CZK; at 10 years a 4.2 / 6.2 / 7.7 % gross overlay turns 2 000 CZK into 2 912 / 3 524 / 4 056 CZK against 3 867 CZK. | own, [12] | `data/grid_t212_czk.txt`, `data/projection_trend_global_czk_rt1.txt` | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### What the global index shows
The pre-registered hypothesis was "lower return, about half the drawdown, possibly level or
ahead over the full 1999 start because of the two early crashes". The data split exactly along
that line, and more sharply than expected:

- **Full sample (2000 to 2026):** the rules came out ahead (#2), but with t-statistics below 1.
  One period does all the work: from February 2000 to June 2009 buy and hold lost about 5 %
  a year in EUR and 8 % in CZK, while the rules stayed mostly in cash and earned about 3.5 % to
  6 % (#3).
- **After mid-2009 and over the last 10 years:** the rules trailed by about 3 to 4 points a
  year (#3), more than the US post-publication shortfall of about 2 points that run
  [20261211T0300](../20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md) found. Whipsaws in
  2018, 2020, 2022 and 2023 (#8) cost return and did not even reduce the month-end drawdown
  (#4): the 2020 crash was too fast and the 2022 decline too shallow for a monthly rule.
- **Rolling windows after Czech tax:** a user who had started at a random month would have
  ended ahead of buy and hold after 3 years in about 30 % of cases and after 10 years in about
  half (#7). The rule's median yearly result was worse; its benefit is in the tail (worst
  drawdown about 17 % to 21 % instead of about 60 %).

So the US pattern holds in **shape** (a risk tool, not a return engine) but the global CZK data
make two things clearer: the benefit is **episodic** (two crashes in 27 years) and the cost in
normal markets is **larger** than the century-average US figure (−0.6 points) suggests.

### Currency
A CZK investor in an unhedged global index bears the koruna's long appreciation (#6). That made
the CZK buy-and-hold drawdown deeper (63.8 %) and the CZK return lower than the EUR one. The rule
does not change the currency exposure while invested; it only avoids some equity losses. Using
the CZK-converted index as the signal (a variant) helped SMA10 in the full sample (+3.7 points)
but this is one of 16 variants tried and has no economic reason to be preferred
(`data/bt_acwi_signal_inv.txt`); the EUR signal stays the default because VWCE trades in EUR.

### Literature outside the US
The trend effect in equity indices is well documented for diversified, long-short, gross
portfolios (#9, #11), and both sources note decay in recent years (QE, withered short trends,
#10, #11). For single indices with costs and out-of-sample selection, the international
evidence is negative or insignificant (#12, #13). The one recent pro-edge paper (#14) uses a
cross-country selection design that a single global ETF cannot replicate, and only its abstract
was read. The European working paper (#15) covers the same 2000 to 2008 window that drives
the full-sample result here, so it is not independent support for the post-2009 period.

### Strategy evidence checklist (PROTOCOL 4.4): trend overlay on the benchmark ETF
1. Sample: MSCI ACWI net (MSCI World as robustness), EUR and CZK, 2000-02 to 2026-11 (pre-2001
   approximated from the price index, see `global_trend_backtest.py`); the index itself is
   back-tested before 2001 (#1).
2. Out-of-sample: the rules' parameters (10 months, 12 months) are taken from the literature
   (2007, 2012) and not fitted here; 2009 to 2026 is out of sample for SMA10 after Faber 2007.
   Result: −3 to −4 points a year.
3. Costs: 0.17 % per switch on a CZK account (0.15 % FX, #16, plus 0.02 % half spread), TER
   0.14 % while invested. Cost drag about 0.1 % to 0.3 % a year; not decisive.
4. After publication: negative (see 2); consistent with US evidence and #10 to #13.
5. Independent replication: this is a replication on a different index and currency; it
   agrees on drawdown in deep bear markets and on post-publication return loss.
6. Multiple testing: 2 rules × 4 data variants (cash rate, cash 0, signal currency, ACWI or
   World) × 2 investor currencies = 16 series, 5 periods each, plus 6 rolling-window
   configurations; no parameter search. Record for the trial register (Q-055): 16 variants.
7. EU retail access: long/cash on VWCE, no leverage, no shorting; month-end data only.
8. Account sizes: all four. At 100 000 CZK a year with two exits or any exit after a gain can
   exceed the 100 000 CZK gross-proceeds exemption; this happened in 3 of 27 years for SMA10
   (#8). TSMOM12 holds longer and more often crosses 3 years (22 %).
9. Net against the benchmark: below in expectation outside deep bear markets (#7, #17).
10. Return over time. Gross yearly return against the 7 % scenario, derived from this run and
    run 20261211T0300: pessimistic **4.2 %** (post-2009 global shortfall of about 3 points
    after costs, gross-up of about 0.2), base **6.2 %** (between the century US shortfall of
    0.6 and the post-2009 global shortfall; 10-year rolling median −0.2 to −2 points),
    optimistic **7.7 %** (a sample with one deep bear market, as the 10-year rolling windows
    show in about half the cases). Volatility about 10 % (two thirds of the index), max
    drawdown about 16 % to 21 % against 55 % to 64 % in a deep bear market, but no lower in
    mild declines. Round trips about 0.7 a year (SMA10) or 0.35 (TSMOM12); modelled at 1 and,
    as a pessimistic check, 2. `--project` at 1 round trip, 10 years: 2 000 CZK becomes
    2 912 / 3 524 / 4 056 CZK, 50 000 CZK becomes 72 803 / 88 102 / 101 412 CZK, 100 000 CZK
    becomes 138 461 / 163 465 / 184 808 CZK, against 3 867, 96 679 and 193 358 CZK for the
    benchmark; share of simulated paths above the benchmark 14 % / 34 % / 53 % (8 % / 21 % /
    39 % at 100 000 CZK) (`data/projection_trend_global_czk_rt1.txt`; 2 round trips in
    `projection_trend_global_czk.txt`). Confidence low. The tool treats the benchmark as
    riskless, so the overlay's drawdown benefit does not appear in it; the rolling-window
    calculation (#7) is the better summary of the trade-off.

### Counter-arguments and limitations
- **For the overlay:** a CZK investor who starts just before a 2000- or 2008-type bear market
  would be 10 points a year better off for a decade (#3). If such a crash would make the user
  sell buy and hold at the bottom, the overlay's behavioural value could exceed its cost (no
  evidence for or against was gathered here; Q-034 / run 0300 Inbox).
- **Against it:** only two deep bear markets drive the full-sample result; with t-statistics
  below 1 the full-sample "gain" is indistinguishable from luck, while the post-2009 loss is
  closer to significant (t −1.9 to −2.7). Month-end data hide intra-month drawdowns (MSCI's
  daily figure is 58.38 %, #1), so both sides' drawdowns are understated and fast crashes
  like 2020 are not avoided by a monthly rule at all.
- Pre-2001 data are an approximation (price index plus an average dividend gap of 0.134 % a
  month) of a back-tested index; ČNB rates could not be reached, ECB reference rates were used.
- The tax model is simplified (one lot per entry, interest taxed at 15 %); the review can
  re-run everything with `fetch_data.sh` (raw MSCI data are not stored, licence).

### Deviations from the pre-registration
- The prior was confirmed in shape, with two surprises: the post-2009 shortfall (3 to 4 points)
  is larger than expected (2 to 5 points was the expected range, so inside it, but near the top
  of what U-6 accepted), and the drawdown benefit is absent after 2009 rather than "about half".
- Data: ČNB rates and PRIBOR were planned but not reachable; ECB EUR/CZK and the Eurostat CZ
  1-month rate replaced them. FTSE All-World was not used (no free month-end series found in
  this run); MSCI World served as the robustness index.
- Added, not planned: rolling-window comparison after Czech tax, and t-statistics of the
  monthly return difference.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 factsheet figures 11.95 / 7.16 / 58.38 | MSCI ACWI factsheet PDF downloaded again | Rows identical to the quote archive | None |
| #2, #3, #7 own backtest and rolling windows | MSCI levels downloaded again into a fresh directory, both scripts re-run | Output identical to `bt_acwi_mm_cash.txt` and `rolling_after_tax.txt` | None |
| #12 Rink abstract | RePEc page re-opened | Wording identical | None |
| Caps (4.3) | All rows | Own rows low; abstract rows at most medium; #12 and #13 medium only together; working-paper #11 low; primary fee and data rows high | #15 kept at low (working-paper abstract) |

Extra counter-evidence search after drafting: "trend following timing global equity index euro
investor 2010-2024 underperformed buy and hold missed rebound evidence journal". It returned a
Swansea doctoral thesis (trend rules on UK unit trusts for seven indices did worse in the last
15 years; outperformance needs a large drawdown to exit), an Alpha Architect practitioner piece
and a reference to ap Gwilym et al. (2010, trend-filtered country momentum: returns similar to
equities at about half the volatility). None was opened as evidence (thesis and blog outside
PROTOCOL 4.1; ap Gwilym not opened), but all point the same way. The conclusion stands.

## Implications for EvilTrade
- **D1:** unchanged lean (passive default). The trend overlay that the user tentatively
  accepted in U-6 ("Asi ano") is confirmed on the benchmark's own index as a **risk choice**,
  but the user should know three things the US evidence did not show: (1) in the last 17 years
  it cost about 3 to 4 points a year, more than the 0.5 to 2 points named in U-6; (2) its
  benefit came from two crashes in 27 years and may not appear within a 1 to 10 year horizon
  (ahead in only about half of 10-year windows, about a third of 3-year windows); (3) a monthly
  rule does not protect against fast crashes (2020) or mild declines (2022). The expected-cost
  range for U-6 should read about **1 to 3 points a year**, with the US century figure (0.6) as
  the optimistic end.
- **D5:** a simple SMA10 or TSMOM12 rule is enough; nothing here favours one (SMA10 trades
  twice as often and whipsawed more after 2018; TSMOM12 lost more after 2009). TSMOM12's longer
  holdings are kinder to the Czech 3-year exemption.
- **D6:** for the micro live test, an overlay would produce about 0 to 2 orders a year; the test
  checks mechanics only (U-7).
- **D7:** at 100 000 CZK, multi-exit years (3 of 27 for SMA10) can make gains taxable.
- **Return over time (Q-031):** proposed row update for the review: trend overlay on the
  benchmark ETF, gross 4.2 / 6.2 / 7.7 % against the 7 % scenario, volatility about 10 %, max
  drawdown about 16 % to 21 % in a deep bear market (no lower than the index's in mild ones),
  0.35 to 0.7 round trips a year, position fraction 1, low confidence.

**Questions for the user:** U-6 was answered "Asi ano" on the basis of a 0.5 to 2 point cost.
On the global index in CZK the cost after 2009 was about 3 to 4 points a year, and the benefit
appeared only in deep bear markets (2000 to 2009). Does the answer still hold if the expected
cost is about 1 to 3 points a year and the protection may not show up for a decade?

## Open questions
- 2026-12-12 | 20261212T1500_Trend-Overlay-Global-Index-EUR-CZK | Strategies | D1 | P2 | Is a partial overlay (for example 50 % benchmark buy and hold, 50 % SMA10 or TSMOM12) or a static lower equity share a better way to get the drawdown reduction the user wants (U-6), compared on rolling after-tax windows of the global index in CZK?
- 2026-12-12 | 20261212T1500_Trend-Overlay-Global-Index-EUR-CZK | Backtesting and data | D1, D6 | P3 | Does a daily-checked version of the 10-month rule (or a 200-day rule) on MSCI ACWI in CZK avoid fast crashes like 2020 better than the month-end rule, net of the extra switches, FX cost and tax?

## Sources
1. MSCI, "MSCI ACWI Index (USD)" factsheet, data as of Nov 30, 2026, https://www.msci.com/documents/10199/a71b65b5-d0ea-4b5c-a709-24b1213bc3c5, accessed 2026-12-12, official page (full text).
2. MSCI end-of-day index data service (indexmaster getLevelDataForGraph), MSCI ACWI (892400) and MSCI World (990100), net and price, EUR and USD, month-end, https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph (query in `data/fetch_data.sh`), accessed 2026-12-12, official page (data; not stored in the repository).
3. European Central Bank, Data Portal, EXR M.CZK.EUR.SP00.E and M.USD.EUR.SP00.E (reference rates, end of period), https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata, accessed 2026-12-12, official page (data).
4. European Central Bank, Data Portal, FM M.U2.EUR.RT.MM.EURIBOR1MD_.HSTA (Euribor 1-month, monthly average), https://data-api.ecb.europa.eu/service/data/FM/M.U2.EUR.RT.MM.EURIBOR1MD_.HSTA?format=csvdata, accessed 2026-12-12, official page (data).
5. Eurostat, irt_st_m (money market interest rates, monthly), CZ, 1-month, https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_st_m/M.IRT_M1.CZ?format=SDMX-CSV, accessed 2026-12-12, official page (data).
6. Georgopoulou, A., Wang, G., "The Trend is Your Friend: Time-Series Momentum Strategies across Equity and Commodity Markets", Review of Finance 21(4) (2017) 1557–1592, accepted manuscript May 2016, https://pure.manchester.ac.uk/ws/portalfiles/portal/39718724/The_Trend_is_Your_Friend_Time_Series_Momentum_Strategies_Across_Equity_and_Commodity_Markets.pdf (University of Manchester repository), accessed 2026-12-12, full text (accepted manuscript).
7. Lempérière, Y., Deremble, C., Seager, P., Potters, M., Bouchaud, J. P., "Two centuries of trend following", arXiv:1404.3274 (2014), https://arxiv.org/pdf/1404.3274, accessed 2026-12-12, full text.
8. Rink, K., "The predictive ability of technical trading rules: an empirical analysis of developed and emerging equity markets", Financial Markets and Portfolio Management 37(4) (2023) 403–456, https://ideas.repec.org/a/kap/fmktpm/v37y2023i4d10.1007_s11408-023-00433-2.html, accessed 2026-12-12, abstract only.
9. Nagy, A. Z., "Market Timing Investment Methods on the Budapest Stock Exchange", Financial and Economic Review (Magyar Nemzeti Bank) 23(2) (2024) 105–130, https://hitelintezetiszemle.mnb.hu/sw/static/file/fer-23-2-st4-nagy.pdf, accessed 2026-12-12, full text.
10. Abudy, M. M., Kaplanski, G., Mugerman, Y., "Market timing with moving average distance: International evidence", Journal of International Financial Markets, Institutions and Money 97 (2024), https://ideas.repec.org/a/eee/intfin/v97y2024ics1042443124001318.html, accessed 2026-12-12, abstract only.
11. Clare, A., Seaton, J., Smith, P. N., Thomas, S., "European Equity Investing through the Financial Crisis: Can Risk Parity, Momentum or Trend Following Help to Reduce Tail Risk?", CAMA Working Paper 2014-08, https://econpapers.repec.org/RePEc:een:camaaa:2014-08, accessed 2026-12-12, abstract only.
12. Trading 212, "What is the FX fee? (Invest & Stocks ISA)", https://helpcentre.trading212.com/hc/en-us/articles/360018909758-What-is-the-FX-Fee-Invest-ISA, accessed 2026-12-12, official page.
13. Trading 212, "Interest on cash", https://helpcentre.trading212.com/hc/en-us/articles/15475153380637-Interest-on-cash, accessed 2026-12-12, official page.

Leads not accessed: ČNB exchange-rate and PRIBOR year files (no response from cnb.cz in this
run); Rink (2023) full text at https://link.springer.com/article/10.1007/s11408-023-00433-2
(download not possible from this environment); trading212.com/interest-on-cash (403, CZK rate);
ap Gwilym, O., Clare, A., Seaton, J., Thomas, S. (2010), "Price and momentum as robust tactical
approaches to global equity investing", Journal of Investing; FTSE All-World month-end history
(FTSE Russell).

## Review note 2026-12-12

Backtest and rolling after-tax windows re-run by the review on a fresh download (MSCI, ECB,
Eurostat): output identical to `bt_acwi_mm_cash.txt` and `rolling_after_tax.txt`; signal uses
month t−1, no look-ahead. Run 20261212T0900 found that orders entered in the app can be paid from
an EUR balance without per-trade FX, so the 0.17 % cost per switch assumed here is conservative;
at 0.35 to 0.7 round trips a year the difference is below 0.1 point a year and changes no
conclusion.
