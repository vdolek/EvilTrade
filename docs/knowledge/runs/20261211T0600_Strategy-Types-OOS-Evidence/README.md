# Strategy types: what out-of-sample, net-of-cost evidence says about rule-based, statistical, ML and LLM approaches

- Run: 20261211T0600_Strategy-Types-OOS-Evidence
- Status: reviewed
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

## TL;DR
No strategy type has credible evidence of a net-of-cost, post-publication edge that this user
could capture with a long-only account of 2 000 to 100 000 CZK. Published rule-based and
statistical stock signals are mostly real in gross terms (#3) but lose about half their return
after publication and roughly all of the rest to trading costs (#1, #4, #5); productised
"smart beta" versions earned a slightly negative alpha after launch (#6). ML predicts returns
better than linear models on paper (#7), but its gains come from microcaps, short positions and
over 100 % monthly turnover and shrink with costs (#8, #9, #10). LLM news signals are the
newest and least tested: the post-cutoff evidence is daily, long-short and dies at 20 bps per
round trip (#12), and long-run or live tests show no advantage over buy and hold (#14). D5
should lean to **simple, transparent rule-based logic, with ML and LLMs as tools around the
bot (data checks, monitoring, reporting), not as the source of return**.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Across 97 published cross-sectional predictors, portfolio returns are "26% lower out-of-sample and 58% lower post-publication"; returns are higher in stocks with high idiosyncratic risk and low liquidity. | [1] (same figures quoted in [3]) | Abstract, p. 5 | copy (of peer-reviewed) | medium |
| 2 | Given extensive data mining, a new factor "needs to clear a much higher hurdle, with a t-statistic greater than 3.0"; "most claimed research findings in financial economics are likely false". | [2] | Abstract, p. 5 | peer-reviewed | medium |
| 3 | Counterpoint: the majority of factors replicate (82.4 % by CAPM alpha) and work out of sample in 93 countries, but post-publication attenuation is "somewhat stronger than predicted"; the analysis is of gross factor returns, trading costs are not deducted. | [3] | Abstract; PDF pp. 5–7 | peer-reviewed | medium |
| 4 | Net of effective spreads, post-publication decay and the post-2000 trading era, "the average anomaly's expected return is a measly 8 bps per month"; the strongest return "only 10-20 bps". | [4] | Abstract | working-paper | low |
| 5 | Average academic anomaly: 66 bps a month gross in-sample, 30 bps a month (4 % a year) post-publication before costs, about −3 bps net; 30 % two-sided monthly turnover × 111 bps spread = 32 bps a month of cost. | [4] | Section 3.1, p. 16 | working-paper | low |
| 6 | Smart beta indexes: CAPM alpha 2.77 % a year "on paper" before ETF listing, −0.44 % a year after listing (average 6 years); the authors attribute it to data mining in index construction. Index level, before ETF fees. | [5] | p. 2517; abstract p. 2515 | peer-reviewed | medium |
| 7 | ML (neural network) forecasts: S&P 500 timing out-of-sample Sharpe 0.77 vs 0.51 buy and hold; value-weighted long-short decile spread Sharpe 1.35 (1987 to 2016 test period). No transaction costs deducted. | [6] | pp. 2223–2224 | peer-reviewed | medium |
| 8 | The same ML portfolios turn over 110 % to 130 % a month and have value-weighted maximum drawdowns of 30.84 % to 69.60 %. | [6] | Table 8, p. 2266; p. 2267 | peer-reviewed | medium |
| 9 | Deep-learning signals earn their profits in hard-to-arbitrage stocks; excluding microcaps, distressed stocks or high-volatility episodes "considerably attenuates profitability", and performance "further deteriorates" with reasonable trading costs; the long side and recent years stay profitable. | [7] | Abstract | abstract (peer-reviewed) | medium |
| 10 | Cost-agnostic ML portfolios rely on "fleeting small-scale characteristics, resulting in poor net returns"; a cost-aware design improves the net frontier. | [8] | Abstract | abstract (working-paper) | low |
| 11 | Counterpoint: in Chinese A-shares ML out-of-sample performance "remains economically significant after transaction costs", with large stocks predictable over longer horizons; a retail-dominated market not open to this user. | [9] | Abstract | abstract (peer-reviewed) | medium |
| 12 | LLM (GPT-4) news strategy, post-knowledge-cutoff Oct 2021 to May 2024: 34 bps a day before costs, long-short, rebalanced daily; long leg only 8 bps a day; unprofitable at 20 bps per round trip; Sharpe fell from 6.54 (2021Q4) to 1.22 (Jan to May 2024). | [10] | pp. 3, 5, 18–20; section 4 | working-paper | low |
| 13 | Look-ahead bias in LLM backtests exists but appears modest; in-sample the "distraction effect" outweighs it, and chronologically consistent models reach Sharpe ratios comparable to a larger model. | [11], [12] | Abstracts | working-paper (two consistent) | medium |
| 14 | Over two decades and 100+ symbols, LLM timing strategies' reported advantages "deteriorate significantly"; they underperform passive benchmarks in bull markets and lose heavily in bear markets (buy and hold had the highest Sharpe, 0.703, in one selection setting). A live, uncontaminated benchmark finds "most agents exhibiting poor returns and weak risk management". | [13], [17] | [13] abstract, p. 6; [17] abstract | peer-reviewed (conference) with working-paper | medium |
| 15 | EU funds that use AI: returns and alphas over the three years to October 2022 "not significantly different" from other funds; US AI-driven ETFs do not significantly outperform after style factors. | [14] | p. 9, Table 1 and footnote 18 | primary-old | medium |
| 16 | Statistical arbitrage (pairs trading): profitability in a continuing downward trend; after costs about 30 bps a month, and contrarian strategies "largely unprofitable in the period post 2002"; needs short selling. | [15], [16] | Abstracts | abstract (peer-reviewed) | medium |
| 17 | At Trading 212 (EUR account, 7 % scenario, 1 year) a strategy needs an edge over the market of about 6 to 10 bps per round trip at 2 000 CZK and 18 to 26 bps at 50 000 CZK (tax cliff); on a CZK account with per-trade FX 30 to 50 bps. A long-only factor or ML tilt with a realistic range ends 10 years at 3 374 / 3 708 / 4 385 CZK from 2 000 CZK against 3 864 CZK for the benchmark. | own, via [BENCHMARK.md] | `data/edge_per_round_trip.md`, `data/projection_factor_ml_tilt.txt` | own | low |

Every row has its excerpt in `data/sources.md` (row 17: the calculation files).

## Analysis

### The four strategy types against the same filter
The filter for this user (DECISIONS D1 to D4, run 1800, run 1200): long-only, unleveraged UCITS
ETFs and shares, 12 or fewer round trips a year preferred, a few positions at 2 000 to
5 000 CZK, a cost per round trip of about 10 bps (EUR account) or 40 bps (CZK account through the
API), and Czech tax that bites once yearly proceeds pass 100 000 CZK.

1. **Rule-based (published signals, technical rules).** On a single index the best rules give
   risk reduction, not return (unreviewed, run 20261211T0300_Low-Turnover-Rule-vs-BuyHold).
   For stock selection, the anomaly literature splits into two camps that agree on the part that
   matters here. Jensen-Kelly-Pedersen (#3) show that most factors are real in gross terms. But
   McLean-Pontiff (#1) and Chen-Velikov (#4, #5) show that the post-publication gross premium of
   the average anomaly is about 4 % a year long-short and that spreads alone consume it.
   Harvey-Liu-Zhu (#2) explain why the published average overstates the truth. The clean
   out-of-sample test that matters most for a retail investor is the smart-beta ETF: once the
   index became investable, its alpha turned slightly negative (#6). Verdict: no net edge
   expected; a factor tilt is a bet on a risk premium, not an edge.
2. **Statistical (pairs trading, mean reversion, stat-arb).** The evidence is older, declining
   and needs short selling (#16), which a Trading 212 Invest account does not offer; at 2 000 CZK
   a two-leg position is impractical anyway. Verdict: out of scope.
3. **ML.** This is the strongest in-sample evidence (#7), and it is peer-reviewed. But the gain
   sits where this user cannot go: microcaps, distressed stocks, the short leg and very high
   turnover (#8, #9); with costs it shrinks (#9, #10). The counter-evidence (#11, and the
   "long positions and recent years" sentence in #9) is real but comes from China or from an
   abstract without numbers. The one ML result that touches this user's world is S&P 500 timing
   (#7): Sharpe 0.77 vs 0.51 without costs. It is one study, in-sample model selection, and it
   points the same way as run 0300's timing rules: a better Sharpe ratio, not a proven return
   edge after costs. Verdict: not a source of edge at this scale; too few positions and too
   little data for a model to be validated (D6).
4. **LLM.** The most cited positive paper (#12) is honest about its own limits: daily,
   long-short, strongest in small stocks, unprofitable at 20 bps per round trip, and decaying
   fast as adoption grows. The long leg alone earns about 8 bps a day before costs, below the
   10 bps per round trip this user needs even on a EUR account (#17), and far below the 40 bps
   on a CZK account. Look-ahead bias turned out less severe than I expected (#13), so the
   problem is not that the evidence is fake, but that the edge is short-lived, high-turnover
   and competed away. Broad long-run tests (#14) and the regulator's fund data (#15) find no
   advantage. Verdict: no; LLMs are useful as tools (parsing documents, summarising news for a
   human, writing and reviewing code, checking data), not as the trading signal.

### Which type should D5 lean to?
**Rule-based and transparent**, because it is the only type whose behaviour can be checked
with the small sample a 1 000 to 5 000 CZK test can produce (D6), and because none of the more
complex types showed a net edge reachable here. In practice the leading D1 option (automated
passive investing) is itself a rule-based bot: buy the benchmark ETF on a schedule. A simple
risk rule (run 0300) can be an optional, pre-registered variant. ML and LLM belong in the
**hybrid** role only: tooling around the rules, never an unexplainable buy or sell decision.

### Strategy evidence checklist (PROTOCOL 4.4) for "long-only factor or ML stock-selection tilt"
1. Sample: US stocks 1960s to 2010s for anomalies ([1], [4]), 1957 to 2016 for ML with test
   period 1987 to 2016 ([6]), smart-beta indexes with on average 13 years before and 6 after ETF
   listing ([5]); China for [9].
2. Out-of-sample: yes ([1], [3], [5], [6]); post-publication returns are about half.
3. Costs: excluded in [3] and [6]; effective spreads in [4] (cost ≈ remaining premium); [5] is
   at index level, ETF fees would come on top.
4. After publication: yes, about 58 % lower ([1]); smart beta post-launch alpha −0.44 % ([5]).
5. Independent replication: [3] replicates most factors gross; [4] replicates 120 net.
6. Multiple testing: addressed in [2], [3], [4].
7. EU retail access: UCITS factor ETFs exist (not checked in this run); single-stock tilts need
   fractional shares (Trading 212). No short side, so long-short results do not transfer.
8. Feasibility: at 2 000 CZK a diversified stock portfolio means fractions of many shares;
   the projection assumes it is possible at Trading 212 (run 0900).
9. Net result against the benchmark: below the benchmark in the pessimistic and base case,
   above it only in the optimistic case (`data/projection_factor_ml_tilt.txt`).
10. Return over time: gross 6.0 % / 7.0 % / 8.8 % a year (pessimistic / base / optimistic, in
    the 7 % market scenario), volatility 20 % (assumed: a concentrated stock portfolio is more
    volatile than the index's about 15 %), maximum drawdown at least the benchmark's 58 %, 6
    round trips a year, position fraction 1. Derivation: base = market return plus the net
    anomaly expectation of about zero (#4, #5); pessimistic = market minus 1 point (post-listing
    smart-beta alpha of −0.44 % plus implementation drag, #6); optimistic = market plus half of
    the post-publication gross long-short premium of 3.6 % a year, i.e. the long side only (#5).
    `--project` (Trading 212 EUR account, defaults of BENCHMARK.md): 2 000 CZK after 10 years
    3 374 / 3 708 / 4 385 CZK vs 3 864 CZK for the benchmark; 50 000 CZK after 10 years
    78 085 / 84 668 / 97 788 CZK vs 96 602 CZK, because 6 round trips of 50 000 CZK exceed the
    100 000 CZK exemption and gains are taxed every year. With 20 % volatility only 23 % to
    52 % of paths end above the benchmark, depending on size and case. Confidence low.

### Benchmark grid
`data/grid_t212_eur.txt` and `data/grid_t212_czk.txt` give the full grid (0, 4, 7, 10 %, 1 and
3 years, deterministic and 20 % volatility) for 1, 6, 12, 50 and 250 round trips. The tool's
bps column includes the market return; `data/edge_per_round_trip.md` converts it to the edge
over the market per round trip. In the 0 % and 4 % scenarios the needed edge per round trip
is about the same as at 7 %, so the conclusion does not depend on the 7 % scenario. Parameters:
all BENCHMARK.md defaults; `--trade-fx-pct 0.0015` for the CZK-account file; the half spread
of 0.05 % is still a placeholder (Q-015) and is optimistic for single small stocks.

### Counter-arguments and limitations
- The strongest case against the conclusion is #3 plus #9's last sentence: factors are real and
  ML long positions stayed profitable recently. If a factor premium is a risk premium, a long-only
  tilt could earn it over decades. But that is a different bet from an edge, carries long
  periods of underperformance, and the cheapest access would be a factor ETF, not a bot.
- Several key sources are abstract-only (#7, #9, #11, #16) or working papers (#4, #10).
  Chen-Velikov was published in JFQA (2023); I read the 2020 Fed version.
- Hou-Xue-Zhang ("Replicating anomalies") and Novy-Marx-Velikov (trading costs of anomalies)
  were not accessible (NBER blocked), so the "costs eat anomalies" pillar rests on [4] and [1].
- The search result for the Agent Market Arena paper claimed agents "often" beat buy and hold;
  the raw abstract [18] says nothing of the kind, so it was not used as evidence either way.

### Deviations from the pre-registration
The prior was confirmed on (a), (b) and the D5 lean. Two parts changed: (1) look-ahead bias is
smaller than I expected (#13), so the case against LLM signals rests on turnover, costs and
decay, not on contamination; (2) the replication literature (#3) is more favourable to anomalies
than my prior suggested, in gross terms. Planned sources Hou-Xue-Zhang and Novy-Marx-Velikov
were not reachable.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #4 average anomaly 8 bps a month net | [4] re-downloaded from federalreserve.gov | exact match ("a measly 8 bps per month") | none |
| #12 LLM strategy unprofitable at 20 bps round trip | [10] re-downloaded from arXiv | exact match | none |
| #8 ML turnover 110 % to 130 % a month | [6] re-downloaded | exact match | none |
| #9 ML profits attenuate without microcaps | [7] EconPapers page re-opened | exact match | none |
| Confidence caps | PROTOCOL 4.3 | #4, #5, #10, #12 low (working paper alone); #13 medium (two consistent working papers); abstract and copy rows capped at medium; #15 `primary-old` medium | #13 kept at medium, no row above medium |

Extra counter-evidence search: "LLM agent live trading real money outperform" (search log
line 17). Result: live benchmarks are short, single-asset or simulated; the one opened that
reports results (#14, [17]) finds most agents with poor returns. The conclusion stands.

## Implications for EvilTrade

- **D5 (strategy type)**: proposed leading option "rule-based, transparent, low-turnover;
  ML and LLM only as tooling (data checks, monitoring, reports, code review), not as signal",
  confidence medium for "no type has a reachable net edge", low for the design choice.
- **D1**: strengthens the passive default. No strategy type offers a candidate for the active
  branch beyond run 0300's optional risk rule.
- **D6**: a rule-based bot can be validated on its mechanics in a small test; an ML or LLM
  signal could not be validated with 1 000 to 5 000 CZK and few trades.
- **Benchmark**: a long-only factor or ML tilt trails the benchmark in the pessimistic and base
  case at every size (new candidate row for the "Return over time" table, low confidence).
- Questions for the user: None.

## Open questions
- 2026-12-11 | 20261211T0600_Strategy-Types-OOS-Evidence | Markets and products | D1, D5 | P3 | Would a UCITS factor ETF (e.g. a world momentum or value fund) be a cheaper and simpler way to hold a factor tilt than a stock-picking bot, and what is its net record against VWCE since launch?
- 2026-12-11 | 20261211T0600_Strategy-Types-OOS-Evidence | Infrastructure | D5, D6 | P2 | Which LLM tooling roles (code generation and review, data validation, anomaly alerts, tax-record preparation) are worth building into the bot, and what are their running costs and failure modes?

## Sources
1. McLean, R. D., Pontiff, J. (2016). Does Academic Research Destroy Stock Return Predictability? Journal of Finance 71(1), 5–32. Third-party copy https://www.gwern.net/doc/economics/2016-mclean.pdf (original https://doi.org/10.1111/jofi.12365, subscriber only). Accessed 2026-12-11. third-party copy.
2. Harvey, C. R., Liu, Y., Zhu, H. (2016). … and the Cross-Section of Expected Returns. Review of Financial Studies 29(1). https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF. Accessed 2026-12-11. full text (author's page).
3. Jensen, T. I., Kelly, B., Pedersen, L. H. (2023). Is There a Replication Crisis in Finance? Journal of Finance 78(5), 2465–2518. https://research-api.cbs.dk/ws/portalfiles/portal/95651880/theis_ingerslev_jensen_et_al_is_there_a_replication_crisis_in_finance_publishersversion.pdf. Accessed 2026-12-11. full text (institution repository, publisher's version).
4. Chen, A. Y., Velikov, M. (2020). Zeroing in on the Expected Returns of Anomalies. FEDS 2020-039, Federal Reserve Board. https://www.federalreserve.gov/econres/feds/files/2020039pap.pdf. Accessed 2026-12-11. full text.
5. Huang, S., Song, Y., Xiang, H. (2024). The Smart Beta Mirage. JFQA 59(6), 2515–2546. https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/35CA1CEA091A485DDA960BB2D9930BC9/S0022109023000674a.pdf/smart_beta_mirage.pdf. Accessed 2026-12-11. full text.
6. Gu, S., Kelly, B., Xiu, D. (2020). Empirical Asset Pricing via Machine Learning. Review of Financial Studies 33(5), 2223–2273. https://dachxiu.chicagobooth.edu/download/ML.pdf. Accessed 2026-12-11. full text (co-author's page, published version).
7. Avramov, D., Cheng, S., Metzker, L. (2023). Machine Learning vs. Economic Restrictions. Management Science 69(5), 2587–2619. https://econpapers.repec.org/RePEc:inm:ormnsc:v:69:y:2023:i:5:p:2587-2619. Accessed 2026-12-11. abstract only.
8. Jensen, T. I., Kelly, B., Malamud, S., Pedersen, L. H. (2022). Machine Learning and the Implementable Efficient Frontier. SFI Research Paper 22-63. https://www.sfi.ch/en/publications/n-22-63-machine-learning-and-the-implementable-efficient-frontier. Accessed 2026-12-11. abstract only.
9. Leippold, M., Wang, Q., Zhou, W. (2022). Machine Learning in the Chinese Stock Market. Journal of Financial Economics. https://www.sfi.ch/en/publications/machine-learning-in-the-chinese-stock-market. Accessed 2026-12-11. abstract only.
10. Lopez-Lira, A., Tang, Y. (2025). Can ChatGPT Forecast Stock Price Movements? arXiv 2304.07619v6. https://arxiv.org/pdf/2304.07619. Accessed 2026-12-11. full text.
11. Glasserman, P., Lin, C. (2023). Assessing Look-Ahead Bias in Stock Return Predictions Generated by GPT Sentiment Analysis. arXiv 2309.17322. https://arxiv.org/pdf/2309.17322. Accessed 2026-12-11. full text.
12. He, S., Lv, L., Manela, A., Wu, J. (2025). Chronologically Consistent Large Language Models. arXiv 2502.21206v3. https://arxiv.org/pdf/2502.21206. Accessed 2026-12-11. full text.
13. Li, W. W., Kim, H., Cucuringu, M., Ma, T. (2026). Can LLM-based Financial Investing Strategies Outperform the Market in Long Run? KDD '26; arXiv 2505.07078v5. https://arxiv.org/pdf/2505.07078v5. Accessed 2026-12-11. full text.
14. ESMA (2023). Artificial intelligence in EU securities markets. TRV Risk Analysis ESMA50-164-6247, 1 February 2023. https://www.esma.europa.eu/sites/default/files/library/ESMA50-164-6247-AI_in_securities_markets.pdf. Accessed 2026-12-11. official page (full text).
15. Do, B., Faff, R. (2010). Does Simple Pairs Trading Still Work? Financial Analysts Journal 66(4), 83–95. https://strathprints.strath.ac.uk/41067/. Accessed 2026-12-11. abstract only.
16. Do, B., Faff, R. (2012). Are Pairs Trading Profits Robust to Trading Costs? Journal of Financial Research. https://strathprints.strath.ac.uk/41722/. Accessed 2026-12-11. abstract only.
17. Fan, T. et al. (2025). AI-Trader: Benchmarking Autonomous Agents in Real-Time Financial Markets. arXiv 2512.10971. https://arxiv.org/abs/2512.10971. Accessed 2026-12-11. abstract only.
18. When Agents Trade: Live Multi-Market Trading Benchmark for LLM Agents. arXiv 2510.11695. https://arxiv.org/abs/2510.11695. Accessed 2026-12-11. abstract only (context, no finding).

Leads not accessed: Hou, Xue, Zhang (2020) "Replicating Anomalies" (NBER w23394, blocked);
Novy-Marx, Velikov (2016) "A Taxonomy of Anomalies and Their Trading Costs" (NBER w20721,
blocked); Avramov-Cheng-Metzker full text (SSRN and core.ac.uk 403); Jensen-Kelly-Malamud-Pedersen
full text (SSRN); Azevedo, Hoegner, Velikov on deep-learning anomaly strategies net of costs;
the Springer Journal of Asset Management long-only European ML study
(https://link.springer.com/10.1057/s41260-023-00318-z); Chen-Velikov JFQA 2023 published version.

## Review note 2026-12-11

Daily review [20261211T2100](../20261211T2100_Daily-Review/README.md): Verified #5, #12 and, at random, #9 and #10: all confirmed. The grids and projection were computed before the benchmark/strategy cost split and the verified spreads of 2026-12-11; the review re-ran the projection with the new defaults (`../20261211T2100_Daily-Review/data/benchmark_rerun.txt`): 2 000 CZK after 10 years 3 491 / 3 835 / 4 533 CZK against 3 867 CZK for the benchmark (run: 3 708 base against 3 864); the base case moves closer to the benchmark because the verified spread is lower, but still trails it. No conclusion changes.
