# Active strategy families ranked by post-publication, net-of-cost evidence of beating buy and hold in return

- Run: 20261215T0600_Active-Strategy-Families-Ranked
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-088 (reopens Q-012)   Decisions: D1, D5, D3
- Research question: Which active strategy families have the best post-publication,
  out-of-sample evidence of beating a buy-and-hold equity index in **return** net of realistic
  retail costs, and which can a Czech natural person implement (instruments, shorting,
  leverage, minimum size)?
- Devil's advocate: no (the plan asks to search as hard for decay and failure evidence as for
  support)

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. **No family beats a buy-and-hold equity index in raw return, net of realistic costs and
     after publication, at 1x (unlevered) equity-like exposure.** The families with the best
     evidence (time-series momentum / managed futures, the volatility risk premium, betting
     against beta, value and momentum factors, carry) earn their premia as better risk-adjusted
     returns or diversification, not as higher raw return than equities.
  2. Expected ranking by strength of post-publication evidence: (a) time-series momentum /
     trend following in futures (century-long, many asset classes, but weak after 2009);
     (b) the volatility risk premium (option selling; positive but lower raw return than
     equities and crash-prone); (c) cross-sectional momentum (robust in sample, crash-prone,
     long-short; long-only versions near the market); (d) carry (currency carry crash risk);
     (e) betting against beta / low risk (needs leverage to beat the index in return; weaker
     after realistic costs); (f) short-term reversal (dead after costs).
  3. The only route to **higher return** than buy and hold with documented support is to add
     a diversifying premium **on top of** full equity exposure (for example equity plus a
     trend-following futures overlay, "return stacking"). This needs futures margin and
     account sizes well above 50 000 CZK per contract, which is moderate leverage; the
     expected gain is about 0 to 2 points a year with low confidence, because trend's excess
     return after 2009 was close to zero.
  4. For a Czech natural person with 2 000 to 100 000 CZK, at most one family is realistically
     implementable beyond plain index ETFs (UCITS factor ETFs or a single micro future), and
     none is expected to beat the benchmark after the 15 % tax with no exemption (U-14).
- Why this prior: earlier runs found anomalies about 0 net of costs after publication
  (run 20261211T0600), smart beta negative after listing, regional rotation losing after 2009
  (run 20261213T0600), intraday below cost (run 20261215T0300, unreviewed); finance theory
  says premia with high Sharpe ratios but low volatility cannot beat a 15 % to 20 %
  volatility asset in raw return without leverage.
- What would refute or change it: (i) peer-reviewed or regulator evidence that a family beat
  a broad equity index in raw net return after its publication date, in an implementable
  long-only or UCITS form (for example a momentum or quality factor ETF with a live record
  above the index after fees); (ii) evidence that trend following or another premium had a
  clearly positive excess return over cash after 2009 net of fees (live CTA indices), which
  would make an equity-plus-overlay design beat buy and hold; (iii) evidence that moderate
  leverage of a high-Sharpe premium is robust out of sample (for example volatility-managed
  portfolios surviving real-time tests).
- Search plan:
  - Peer-reviewed / working papers: Moskowitz, Ooi, Pedersen (JFE 2012); Hurst, Ooi, Pedersen
    (century of trend, industry study); Huang, Li, Wang, Zhou (JFE 2020, "Time series
    momentum: is it there?") and Kim, Tse, Wald (JFM 2016) as counter-evidence; Daniel and
    Moskowitz (momentum crashes, JFE 2016); Frazzini and Pedersen (BAB, JFE 2014) and
    Novy-Marx and Velikov ("Betting against betting against beta", JFE 2022); Koijen,
    Moskowitz, Pedersen, Vrugt (carry, JFE 2018); Moreira and Muir (JF 2017) and Cederburg,
    O'Doherty, Wang, Yan (JFE 2020) on volatility management; volatility risk premium and
    put-writing index studies (Cboe PUT/BXM, Israelov); McLean and Pontiff (JF 2016) and
    Chen and Velikov for decay.
  - Industry statistics: SG CTA / SG Trend index data, BarclayHedge CTA index, live
    managed-futures fund records; fund factsheets for UCITS momentum / quality / min-vol ETFs
    (own costs only).
  - Implementability: UCITS factor ETFs at Xetra, Eurex micro futures, ESMA rules on short
    selling and leverage for retail, PRIIPs KID requirement.
  - Searches for the opposite answer: "trend following outperforms stocks", "momentum ETF
    outperformance live", "factor investing works after publication", "return stacking
    evidence", "managed futures returns 2022", and for decay: "factor zoo", "managed futures
    performance after 2009", "betting against beta transaction costs".
  - Benchmark: `tools/benchmark.py` grid and `--project` for the top two or three families,
    with 15 % tax and `--active-small-sales-exemption 0` (U-14 yes; derivatives never exempt).
