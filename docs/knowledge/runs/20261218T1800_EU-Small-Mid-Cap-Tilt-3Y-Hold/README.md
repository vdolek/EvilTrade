# European small and mid cap tilt held over 3 years: does it beat VWCE?

- Run: 20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-155   Decisions: D1, D3, D2
- Research question: Does a slow, cost-aware long-only tilt (value plus profitability, optionally
  momentum) in European small and mid caps, rebalanced rarely and held mostly over 3 years
  (tax-exempt), beat VWCE in return at 250 000 to 1 000 000 CZK after spreads, costs and Czech
  tax, judged on post-publication evidence and a pre-registered own test on free factor data?
- Devil's advocate: no

## Pre-registration

Written before the research, in the start commit, and not edited later.

**Hypothesis / expected answer.** The tilt does **not** beat VWCE in return for this user.
Expected: in the hold-out 2010-01 to the latest month, long-only European small-cap value and
small-cap profitability portfolios (Ken French Developed Europe 2x3 sorts, value-weighted, in USD)
trail the Developed-market total return (proxy for VWCE) by roughly **1 to 4 points a year
gross**, because the region bet (Europe against a US-heavy world index) dominates any factor
premium after 2010; measured against the European market itself the factor premium is small and
positive (about 0 to 2 points a year gross) and is roughly halved or removed by realistic
small-cap spreads and turnover. The 3-year holding needed for tax exemption weakens the signal
further. Expected D1 effect: none (no second "yes" candidate); at most a passive diversifier.

**Why this prior.** (1) Run 20261217T1100 (reviewed): published anomalies lose about half after
publication and the remaining premia sit in illiquid stocks where costs eat them; slow tilts are
the only small-investor lead. (2) Run 20261215T0600 (reviewed): the only long-only factor tilt
with a live record above the index (momentum ETF) has t = 0.57 and trailed over the last 5
years. (3) Run 20261213T0600 (reviewed): regional rotation lost to MSCI ACWI after 2009 (median
−3.9 points a year), i.e. non-US equity lagged strongly. (4) General knowledge, to be verified:
the value premium was weak or negative in 2010–2020 in most regions.

**What would refute or change it.**
- The tilt **beats VWCE** if all of: (a) the hold-out (2010-01 onward) gross CAGR of the primary
  variant V3 exceeds the Developed-market CAGR by more than the implementation drag computed in
  this run (costs plus tax drag; expected about 0.5 to 1.5 points a year); (b) the in-sample
  (1990-07 to 2009-12) difference is also positive; (c) the result is not driven by one sub-period
  (positive in at least half of rolling 5-year windows of the hold-out).
- "Partial": beats the European market net of costs but not the Developed market (then it is a
  regional diversifier, not a return edge against VWCE).
- Literature that would move me: peer-reviewed post-publication evidence that European small-cap
  value / profitability premia are large (above 3 points a year) and survive realistic costs for
  long-only portfolios, or a live UCITS small-cap value ETF that beat MSCI World / ACWI after fees
  since launch.

**Own test, fixed now (PROTOCOL 4.7).**
- Data: Ken French Data Library, free, monthly, USD, July 1990 onward: `Europe_6_Portfolios_ME_BE-ME`,
  `Europe_6_Portfolios_ME_OP`, `Europe_6_Portfolios_ME_Prior_12_2`, `Europe_3_Factors` (market),
  `Developed_3_Factors` (VWCE proxy: Mkt-RF + RF). Downloaded by a script; raw files not committed
  (only checksums and derived results).
- Variants (value-weighted portfolios of the "Small" half; in French's international sorts "Small"
  is roughly the bottom 10 % of a region's market capitalisation, i.e. small and lower mid caps):
  - V1 small value: `SMALL HiBM`.
  - V2 small robust profitability: `SMALL HiOP`.
  - V3 (primary) 50/50 V1 and V2, rebalanced each July.
  - V4 (secondary) small winners: `SMALL HiPRIOR` (momentum; monthly reformation, so it cannot be
    held 3 years; reported for completeness).
- Comparisons: each variant against (i) the Developed market total return (VWCE proxy) and
  (ii) the European market total return. Monthly, compounded; CAGR, volatility, maximum drawdown,
  Sharpe; difference in CAGR with a t-statistic of the monthly difference; rolling 5-year windows.
- Split: in-sample 1990-07 to 2009-12, hold-out 2010-01 to the latest month. No parameter is
  tuned; the variants are fixed above. All four logged in `trials.md`; deflated Sharpe ratio with
  the register's trial count.
- Currency: all series in USD; the CAGR difference is the same for a CZK investor because both
  legs are converted at the same rate (ratio of growth factors is currency-invariant).
- Implementation drag, computed separately: annual reformation turnover (from the literature,
  e.g. Novy-Marx and Velikov) times round-trip cost for European small and mid caps at IBKR
  (commission from the official price list, spread from published evidence); tax: realised gains
  within 3 years at 15 % (no 100 000 CZK exemption, U-14) versus a 3-year holding rule with an
  assumed signal-decay haircut, stated as an assumption.
- Success criterion: as in "What would refute or change it" (a) to (c).

**Search plan.**
- Peer-reviewed: Fama and French (2012, JFE) international size/value/momentum; Fama and French
  (2017, JFE) international five-factor; Jacobs and Müller (2020, JFE) anomalies across the globe
  after publication; McLean and Pontiff (2016, JF); Novy-Marx and Velikov (2016, RFS) trading
  costs; Asness et al. (2018, JFE) "Size matters, if you control your junk"; Jensen, Kelly and
  Pedersen (2023, JF) global replication; long-horizon / holding-period decay of value signals.
- Live record: SPDR MSCI Europe Small Cap Value Weighted UCITS ETF (and any other European or
  global small-cap value UCITS ETF) factsheet against MSCI Europe Small Cap / MSCI World.
- Costs: IBKR Ireland European stock commissions (official page); published bid-ask spreads of
  European small and mid caps (ESMA, exchange statistics, academic).
- Tax: Income Tax Act § 4(1)(w) time test (zakonyprolidi.cz), already covered by earlier runs.
- **Opposite answer:** searches for "European small cap value premium outperformance since 2010",
  "size premium Europe recent", "small cap value beats market after costs out of sample", to find
  the strongest evidence that the tilt works.
