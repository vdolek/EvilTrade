# Trend overlay on the global index in EUR and CZK

- Run: 20261212T1500_Trend-Overlay-Global-Index-EUR-CZK
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-050, Q-031   Decisions: D1, D5
- Research question: Does a long/cash 10-month SMA or 12-month momentum rule on a global equity index (MSCI ACWI or FTSE All-World), measured in EUR and in CZK over about 1999 to 2026, show the US pattern of lower return and about half the drawdown, after Trading 212 costs and Czech tax?
- Devil's advocate: no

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
