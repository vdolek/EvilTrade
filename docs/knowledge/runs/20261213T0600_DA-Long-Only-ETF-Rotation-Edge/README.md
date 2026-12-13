# Devil's advocate: does long-only rotation across a few ETFs have a reachable net-of-cost edge?

- Run: 20261213T0600_DA-Long-Only-ETF-Rotation-Edge
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-012, Q-053, Q-031   Decisions: D5, D1
- Research question: Is there credible post-publication, net-of-cost evidence that a long-only, low-turnover rotation across a few UCITS ETFs (regional or asset-class relative momentum, dual momentum, GTAA-style rules) beats a buy-and-hold global ETF for a retail account?
- Devil's advocate: yes (negative direction; target: D5 and D1 "no strategy type has a reachable net-of-cost edge for a long-only retail account")
- Plan: today's plan row for 06:00 ([20261213T0000_Daily-Plan](../20261213T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The target (D5/D1 "no reachable edge") **survives**. I expect
  to find that (a) cross-sectional momentum across country/regional equity indices and across
  asset classes is documented in peer-reviewed work (Asness, Moskowitz and Pedersen 2013;
  Bhojraj and Swaminathan 2006; Faber 2007), with gross premia of very roughly 3 to 6 % a year
  in long-short form, but (b) the long-only, few-asset version that a retail account can trade
  captures only a fraction of it, (c) the post-publication record (after about 2007 to 2013)
  of GTAA, dual momentum and regional rotation against a global equity buy-and-hold is flat to
  negative in return, with its advantage again concentrated in drawdown reduction (2008), and
  (d) after multiple-testing haircuts (many published variants), Czech tax (no 3-year
  exemption) and costs at Trading 212, the expected edge over VWCE is about 0 or negative.
  Expected own-backtest result on MSCI regional indices in CZK, 2000 to 2026: top-1 or top-2
  of 4 to 6 regions by 12-month return beats ACWI over the full sample mainly because of
  2000 to 2009 (EM outperformance and the US bear market), and trails after 2009 or 2012.
- Why this prior: earlier reviewed runs found single-index timing loses 1.8 to 4 points a year
  after publication (runs 20261211T0300, 20261212T1500) and published anomalies are about zero
  net of costs (run 20261211T0600). Country momentum is a weaker, noisier cross-section
  (few assets), and US dominance since 2010 means any rotation away from the US lost return.
- What would refute or change it: one or more peer-reviewed or well-replicated studies showing
  a long-only rotation over a few liquid indices beating a global cap-weighted buy-and-hold in
  **return** (not only Sharpe or drawdown) by at least 1 point a year net of realistic costs in
  a genuine out-of-sample or post-publication period (after 2010), with the result robust to
  the lookback choice; or my own backtest showing a robust (most lookbacks, both halves)
  advantage of 1+ point a year after costs and tax in CZK. A Sharpe-only or drawdown-only
  advantage would not refute the target (it is a risk choice, as with the trend overlay).
- Search plan:
  1. Peer-reviewed sources on cross-country / asset-class momentum: Asness, Moskowitz and
     Pedersen (JF 2013) "Value and Momentum Everywhere"; Bhojraj and Swaminathan (JB 2006)
     "Macromomentum"; Richards (1997) / Chan, Hameed and Tong (2000) country momentum;
     Moskowitz, Ooi and Pedersen (JFE 2012) for the time-series counterpart; Faber (JWM 2007)
     "A Quantitative Approach to Tactical Asset Allocation" and its updates; Antonacci dual
     momentum (2013 SSRN, 2014 book).
  2. Post-publication and replication evidence: Hurst, Ooi and Pedersen "A century of evidence
     on trend-following" (AQR), "Is (Systematic) Value Investing Dead?"; McLean and Pontiff;
     studies of momentum crashes (Daniel and Moskowitz 2016); Geczy and Samonov "Two centuries
     of price-return momentum"; any study on country-ETF momentum after 2010.
  3. Opposite answer (evidence FOR an edge): search "country ETF momentum out-of-sample
     outperformance", "dual momentum out-of-sample", "GTAA live performance", "sector
     rotation momentum ETF net of costs"; and evidence AGAINST: "dual momentum failure after
     publication", "tactical asset allocation underperformance 60/40 2010s", "multiple testing
     tactical asset allocation", "Bailey Lopez de Prado backtest overfitting".
  4. Own backtest: MSCI regional net indices (USA, Europe, Japan, Pacific ex Japan, EM) in EUR
     converted to CZK via ECB rates, monthly 1999 to 2026, top-1/top-2 by 3/6/9/12-month
     return, absolute-momentum filter variant, against ACWI; full sample and post-2009/2013
     halves; after Trading 212 costs (app orders from EUR balance) and Czech tax; report the
     number of variants tried. Data source as in run 20261212T1500 (raw data not committed).
  5. Costs: benchmark.py grid with the turnover the backtest implies, `--project` with a
     pessimistic, base and optimistic range if a candidate survives.
