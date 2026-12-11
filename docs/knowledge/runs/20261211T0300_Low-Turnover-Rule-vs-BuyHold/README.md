# Does a low-turnover rule beat buy and hold of a global equity ETF? (devil's advocate)

- Run: 20261211T0300_Low-Turnover-Rule-vs-BuyHold
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-046, Q-011, Q-014, Q-031   Decisions: D1, D3, D5
- Research question: Is there credible peer-reviewed, post-publication, net-of-cost evidence that a low-turnover rule (12 or fewer round trips a year) on one or a few broad equity ETFs or indices beats buy and hold by 1 to 5 percentage points a year, in return or in risk-adjusted terms that matter for this user?
- Devil's advocate: yes (negative direction; target: D1/D3 lean "the default is passive investing; an active strategy is unlikely to beat the benchmark for this user")

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The passive lean survives. Low-turnover timing rules on a
  single broad equity index (10-month / 200-day moving-average timing, time-series momentum
  on the index itself, volatility targeting) do **not** beat buy and hold in raw return net
  of costs and Czech tax by 1 to 5 points a year. Their documented benefit is mainly lower
  volatility and smaller maximum drawdown (risk-adjusted improvement of perhaps 0.1 to 0.3
  Sharpe in long backtests), which shrinks or disappears out of sample and after publication,
  and which comes at the cost of lower return in strong bull markets and of tax drag (every
  exit realises a gain and loses the 3-year time test). Diversified multi-asset trend
  following (futures, 50+ markets) has stronger evidence but is not accessible to this user.
- Why this prior: Run 1800 found position-frequency rules cost-feasible but needing a
  1 to 5 point edge; the general literature on market timing (e.g. Goyal-Welch on predictors)
  is pessimistic; volatility-managed portfolio gains were challenged (Cederburg et al. 2020);
  TSMOM evidence is strongest in diversified futures, and critiques (Huang et al. 2020)
  question even that at single-asset level.
- What would refute or change it: (a) a peer-reviewed study with out-of-sample or
  post-publication data showing that a single-index trend or volatility rule beats buy and
  hold in **return** after realistic costs by 1 point or more a year; (b) several independent
  studies showing robust Sharpe or drawdown improvement net of costs, which combined with a
  CZK investor's goals (e.g. a lower drawdown allowing a higher equity share) would make a
  low-turnover rule worth a capped experiment; (c) evidence that the tax effect in CZ is
  small (for example because accounts stay under the 100 000 CZK gross-proceeds exemption),
  which would make the rule's net-of-tax result close to its gross result.
- Search plan:
  - Kinds of sources: peer-reviewed journals (JFE, JF, RFS, JFQA, JPM, FAJ, Journal of
    Empirical Finance), NBER / SSRN / arXiv working papers, AQR / Man research only as working
    papers, index provider data for the benchmark.
  - Key terms: "time series momentum" single equity index; Moskowitz Ooi Pedersen 2012;
    Hurst Ooi Pedersen century trend following; Huang Li Wang Zhou "time-series momentum: is
    it there?"; Faber "quantitative approach to tactical asset allocation"; "moving average"
    market timing transaction costs out-of-sample (Zakamulin; Han Yang Zhou; Glabadanidis);
    "volatility-managed portfolios" Moreira Muir; Cederburg O'Doherty Wang Yan "on the
    performance of volatility-managed portfolios"; Liu Tang Zhou; "volatility targeting"
    Harvey et al. 2018; tax and trend following.
  - Searches for the opposite answer (this run's main job, devil's advocate against the
    passive lean): "trend following beats buy and hold equity index after costs",
    "moving average rule outperforms buy and hold out of sample", "volatility targeting
    improves Sharpe ratio equity out of sample", "time series momentum crisis alpha
    retail ETF". And for the confirming side: "moving average timing fails out of sample",
    "data snooping technical trading rules" (Sullivan Timmermann White; Bajgrowicz Scaillet).
  - Benchmark comparison: `tools/benchmark.py --grid` at 2 to 12 round trips with
    `--position-fraction 1`, break-even in bps per round trip, and `--project` with
    pessimistic / base / optimistic gross returns derived from the evidence.
