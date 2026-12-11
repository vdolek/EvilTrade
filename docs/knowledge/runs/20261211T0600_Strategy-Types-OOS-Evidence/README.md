# Strategy types: what out-of-sample, net-of-cost evidence says about rule-based, statistical, ML and LLM approaches

- Run: 20261211T0600_Strategy-Types-OOS-Evidence
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-005, Q-026, Q-027   Decisions: D5, D1
- Research question: For strategies a Czech retail client can actually run at low frequency on ETFs and shares, what does credible out-of-sample, net-of-cost evidence say about rule-based, statistical, ML and LLM approaches, and which type (or hybrid) should D5 lean to?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: No strategy type has credible net-of-cost, post-publication
  evidence of an edge that this user can capture at 2 000 to 100 000 CZK and 12 or fewer
  round trips a year. (a) Published rule-based / statistical anomalies lose roughly a third to
  a half of their returns after publication, and many do not replicate or do not survive
  multiple-testing hurdles. (b) ML return prediction (Gu-Kelly-Xiu type) shows large
  out-of-sample gains on paper, but most of the gain comes from small, illiquid stocks, short
  positions and high turnover; net of realistic costs, long-only and in large caps, it shrinks
  to little or nothing. (c) LLM-based return or sentiment signals have mostly short, in-sample
  or look-ahead-contaminated evidence (training data overlaps the test period), with signals
  that decay within days, so they would need high turnover. Expected D5 lean: simple,
  transparent rule-based logic (in practice the passive benchmark or a simple risk overlay),
  with ML or LLM only as non-critical helpers (monitoring, data checks, reporting), not as the
  source of alpha.
- Why this prior: run 20261211T0300 (unreviewed) found no return edge for low-turnover timing
  of one index; run 20261210T0300 found that backtest Sharpe ratios barely predict live
  results; the general literature on anomaly decay (McLean-Pontiff) and the factor zoo
  (Harvey-Liu-Zhu) is pessimistic; ML gains are known to concentrate in microcaps.
- What would refute or change it: (a) peer-reviewed evidence that ML or LLM signals earn a
  significant net-of-cost return in large, liquid stocks with long-only, low-turnover
  portfolios out of sample, preferably in live or post-training-cutoff data; (b) evidence that
  replication rates of anomalies are high and post-publication decay small (e.g.
  Jensen-Kelly-Pedersen "Is there a replication crisis in finance?"), which would keep
  rule-based factor tilts alive as a candidate; (c) evidence that factor tilts are available
  to an EU retail client cheaply (UCITS factor ETFs) with a net edge over the market ETF.
- Search plan:
  - Kinds of sources: peer-reviewed journals (JF, JFE, RFS, Management Science), NBER and
    arXiv working papers, regulator reports on AI in finance (ESMA, BIS, IOSCO, FSB).
  - Key terms: McLean Pontiff "Does academic research destroy stock return predictability";
    Harvey Liu Zhu "and the cross-section of expected returns"; Hou Xue Zhang "Replicating
    anomalies"; Jensen Kelly Pedersen "replication crisis in finance"; Chen Zimmermann open
    source asset pricing; Novy-Marx Velikov "taxonomy of anomalies and their trading costs";
    Gu Kelly Xiu "empirical asset pricing via machine learning"; Avramov Cheng Metzker
    "machine learning vs economic restrictions"; Leippold et al. ML China; Lopez-Lira Tang
    "Can ChatGPT forecast stock price movements"; Glasserman Lin "look-ahead bias GPT";
    Sarkar Vafa "lookahead bias in pretrained language models"; ESMA "artificial intelligence
    in EU securities markets"; factor ETF performance after launch.
  - Searches for the opposite answer: "machine learning stock return prediction large caps
    net of transaction costs profitable", "LLM trading strategy out-of-sample after knowledge
    cutoff profitable", "anomalies replicate majority", "factor ETF outperform market net of
    fees".
  - Benchmark comparison: if any strategy type yields a usable gross return range, run
    `tools/benchmark.py --grid` and `--project` with Trading 212 parameters; otherwise state
    why the existing "position class" row applies.
