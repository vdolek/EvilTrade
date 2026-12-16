# Devil's advocate: self-run futures trend-following bot at 500 000 to 1 000 000 CZK

- Run: 20261216T0900_DA-Self-Run-Futures-Trend-Bot
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Inbox P1 (direction change 2, "which strategies of any horizon"), Q-031   Decisions: D1, D2, D3
- Research question: Devil's advocate against the positive lean "a self-run diversified futures trend-following bot at 500 000 to 1 000 000 CZK (micro futures, 1x leverage, no fund fees) beats buy and hold in return after costs and Czech tax".
- Devil's advocate: yes (target: the positive lean that a self-run, fee-free, diversified futures trend bot at 1x notional beats buy and hold of VWCE in return after costs and Czech tax; plan [20261216T0000_Daily-Plan](../20261216T0000_Daily-Plan/README.md), slot 09:00)

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** The target does **not** survive. Expected reasons, in order
  of weight:
  1. *The 1x notional cap.* Published trend portfolios (Moskowitz, Ooi and Pedersen 2012; Hurst,
     Ooi and Pedersen 2017) scale every market to a volatility target and reach about 10 % to
     15 % portfolio volatility only with gross notional of several times equity, because bond,
     rate and FX futures are low-volatility. Capped at 1x notional, a diversified book runs at
     an expected portfolio volatility of roughly 3 % to 6 %, so at a long-run Sharpe ratio of
     0.3 to 0.7 the excess return over cash is about 1 to 4 points a year, plus the interest
     on idle margin cash. Expected total gross about 3 % to 6 % a year against about 7 % for
     equities.
  2. *Granularity.* At 500 000 to 1 000 000 CZK many "micro" contracts are still large (Micro
     E-mini S&P 500 about 0.79 million CZK per run 20261216T0300, unreviewed), so a 1x book
     holds only a handful of markets and is far from the 50+ market diversification of the
     published evidence.
  3. *Post-2010 record.* Published and live trend returns after about 2009 are weak (run
     20261215T0600: live CTAs about T-bills after fees; simulated 2010 to 2016 excess 6.2 %
     before fees at 10 % volatility, i.e. with leverage).
  4. *Tax.* Futures gains are taxed at 15 % every year with no exemption and no loss
     carry-forward, against the benchmark's 3-year exemption (about 1.2 points a year in the
     7 % scenario, run 20261215T1800).
  The strongest case **for** the target, which this run will build honestly: a self-run bot
  saves the 2-and-20 fees (about 3.7 points a year in Hurst, Ooi and Pedersen's simulation);
  the 1x cap can be spent on high-volatility markets (equity indices, commodities, possibly
  regulated crypto futures) to reach equity-like volatility; trend had large gains in 2022;
  and the idle cash earns interest.
- **Why this prior:** reviewed runs 20261215T0600 (trend is a diversifier, not a return
  enhancer; live CTAs about T-bills after fees), 20261215T1800 (yearly tax drag) and
  20261215T1500 (contract sizes); today's unreviewed run 20261216T0300 (1x cap gives
  short-horizon rules high Sharpe but low return). The arithmetic of a volatility-targeted
  portfolio under a notional cap is mechanical.
- **What would refute or change it:** (a) a peer-reviewed or several consistent working
  papers showing that a trend portfolio at gross notional at or below 1x (or with a volatility
  that a 1x book can reach) earned more than an equity index after costs in post-2000 or
  post-2010 out-of-sample data; (b) evidence that typical 10 %-volatility trend programmes run
  at gross notional at or below about 1x (which would make the cap harmless); (c) evidence that
  trend restricted to high-volatility markets (equities, commodities, crypto futures) keeps a
  Sharpe ratio of about 0.5 or more after 2010, so that at about 15 % to 20 % volatility its
  return exceeds the index; (d) a live trend index or fund with net returns above world
  equities over 2010 to 2025.
- **Search plan:**
  - Kinds of sources: peer-reviewed journals (JFE, RFS, JF, JPM, J. Futures Markets, JBF,
    JFQA), working papers on author or institution pages (SSRN, NBER, university pages),
    trend index data pages (SG Trend, BarclayHedge BTOP50, DBi), UCITS fund documents (gross
    notional, leverage disclosed in KIDs and prospectuses), regulator data on fund leverage
    (SEC Form PF statistics, ESMA AIF statistics), CME and Eurex contract specifications,
    IBKR commission and interest-rate pages, Czech Income Tax Act (ITA s. 10, s. 8, s. 4).
  - Key terms: "time series momentum" out-of-sample after 2010; "trend following" "gross
    leverage" OR "notional exposure"; "managed futures" leverage Form PF; "century of evidence
    trend following"; "time series momentum" "volatility scaling" Kim Tse Wald; Huang Li Wang
    Zhou "time series momentum: is it there"; Goyal Jegadeesh time-series vs cross-sectional;
    "trend following" "unlevered"; "trend following" equity commodities only; "crisis alpha"
    2022; SG Trend index annual returns; micro futures contract unit CME (MES, MGC, MCL, M6E,
    micro treasury yield, micro bitcoin); IBKR interest paid on cash EUR CZK.
  - Searches for the opposite answer: "trend following beats stocks", "managed futures
    outperform equities long term", "time series momentum unlevered return higher than market",
    "trend following works with low leverage", "trend following 2022 2023 2024 returns record".
  - Calculations: own calculation of the expected return of a 1x-notional diversified trend
    book from published Sharpe ratios and per-market volatilities (in `data/`, marked `own`);
    a contract-granularity table at 500 000 and 1 000 000 CZK; `tools/benchmark.py --grid`
    and `--project` at 250 000, 500 000 and 1 000 000 CZK with `--active-small-sales-exemption
    0` for a pessimistic, base and optimistic gross return; break-even in bps per round trip.
  - Own backtest: **not planned.** Run 20261216T0600 (unreviewed) found no free, licence-clean
    daily continuous futures history ready in the repository, and the plan allows one only if
    such data is already available. If one is done after all, it will be pre-registered as a
    deviation in the Analysis and logged in `trials.md`.
