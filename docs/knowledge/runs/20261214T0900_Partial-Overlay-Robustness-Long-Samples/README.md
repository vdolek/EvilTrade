# Partial overlay versus static mix on long and independent samples

- Run: 20261214T0900_Partial-Overlay-Robustness-Long-Samples
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-075   Decisions: D1, U-10
- Research question: Does the drawdown-matched advantage of a 50/50 partial 10-month SMA overlay over a static equity/cash mix hold on long and independent samples (US from 1926, MSCI World or developed markets from 1970, other base currencies), or is it specific to 2000 to 2009?
- Devil's advocate: no
- Plan: today's plan row for 09:00 ([20261214T0000_Daily-Plan](../20261214T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: **The advantage holds on full long samples but is episodic, so it
  is real yet not reliable over a 10-year horizon.** (1) On every long sample (US equities from
  1926 with T-bills; MSCI World from about 1970 in USD and in a second base currency; at least one
  non-US market with a deep slow bear, e.g. Japan after 1990) the 50/50 partial SMA10 overlay has a
  higher full-sample return than the static equity/cash mix that has the same worst month-end
  drawdown, by roughly 0.5 to 1.5 points a year, because every long sample contains slow deep bear
  markets (1929 to 1932, 1973 to 1974, 2000 to 2002, 2008, Japan 1990s). (2) In rolling 10-year
  windows the partial overlay beats the drawdown-matched static mix in only about 50 % to 70 % of
  windows; it loses in decades without a slow deep bear (1950s to 1960s, 1982 to 1999, 2010s) when
  the cash rate was high relative to equity, and in V-shaped crashes (1987, 2020). (3) Matched on
  volatility instead of worst drawdown, the advantage is smaller (about 0 to 1 point). (4) The
  ranking is sensitive to the cash rate: with high real cash rates (1970s to 1990s) the static mix
  costs less, so its relative standing improves. (5) The CZK sample of run 20261213T0300 is
  therefore not an outlier in direction but its size (+1.4 points full sample, −0.8 to 0 points
  median rolling) sits within the range of the long samples.
- Why this prior: run 20261213T0300 (reviewed) found the partial overlay cheaper at a matched worst
  drawdown on MSCI ACWI in CZK 2000 to 2026, entirely because of 2000 to 2009. Peer-reviewed long
  US samples (Asness, Ilmanen and Maloney 2017; Faber's 10-month rule) show trend rules cut the
  worst drawdown (1929 to 1932 dominates) with roughly equal return gross of costs; Zakamulin
  reports that out-of-sample, cost-adjusted performance is overstated. A partial overlay inherits
  half of that tail cut, while a static mix needs a large cash share to match an 80 %+ drawdown.
- What would refute or change it: (a) on US 1926+ or MSCI World 1970+ the drawdown-matched static
  mix has an equal or higher full-sample return than the partial overlay (then the CZK result is a
  2000-to-2009 artefact and option (c) of U-10 loses its main argument); (b) the partial overlay
  wins in 80 % or more of rolling 10-year windows across samples (then it is robust and preferable
  for a drawdown-averse user); (c) peer-reviewed evidence that trend timing loses to risk-matched
  static allocation on long samples after costs; (d) data issues (look-ahead, dividends missing in
  early data) that flip the sign.
- Search plan:
  - Data (primary, free): Kenneth French Data Library (US market factor plus risk-free rate,
    monthly from 1926-07); Robert Shiller's online data (S&P composite with dividends from 1871,
    as a cross-check); MSCI end-of-day index service (MSCI World, EAFE, Japan, other countries,
    net or gross, USD and local currency, month end from about 1970) as used by run 20261212T1500;
    a cash rate per currency (French RF for USD; ECB, Eurostat or FRED-type public series for
    others where reachable). Store only derived results if the licence forbids raw data.
  - Calculations in `data/`: reuse the logic of run 20261213T0300 `mix_vs_overlay.py`
    (signals from month t-1, costs per side, TER), before tax in USD / local terms (Czech tax
    cannot be applied meaningfully to a 1926 US sample; a CZK after-tax check stays with the
    2000+ data of run 20261213T0300). For each sample: buy and hold, static mixes 90/10 to 30/70,
    partial SMA10 (and TSMOM12 as a robustness row), full SMA10; find the static share that
    matches the partial overlay's worst drawdown and the one matching its volatility; full sample,
    sub-periods, and rolling 10- and 20-year windows (share of windows where partial beats the
    matched static mix, median difference). Record the trial count for Q-055. Then
    `benchmark.py --grid` and `--project` only if the return-over-time estimate changes.
  - Literature (peer-reviewed first): long-sample trend-following and moving-average timing
    (Faber 2007/2013; Asness, Ilmanen, Maloney; Hurst, Ooi, Pedersen "A Century of Evidence on
    Trend-Following"; Levine and Pedersen; Zakamulin; Clare et al.; Siegel moving-average tests;
    Glabadanidis); international evidence (moving averages across countries); key terms "moving
    average" "market timing" "out-of-sample" "international", "trend following" "static
    allocation" "risk-matched".
  - Opposite-answer searches: "moving average timing fails out of sample international",
    "trend following underperforms balanced portfolio long sample", "200-day moving average
    whipsaw costs post-publication", "static allocation versus market timing drawdown matched".
