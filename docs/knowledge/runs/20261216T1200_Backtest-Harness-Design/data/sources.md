# Quote archive, run 20261216T1200_Backtest-Harness-Design

Short excerpts as printed in the source on 2026-12-16 (accessed that day). Numbers in source [1]'s
numerical example are typeset as images; only the printed text is quoted.

**[1]** Bailey, D. H. and Lopez de Prado, M. (2014), "The Deflated Sharpe Ratio", author's version,
https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf — section "A numerical example", pp. 9-10.
> "He uncovers that many combinations yield an annualized SR of 2, with a particular one yielding a SR of 2.5 over a daily sample of 5 years." ... "The investor has recognized that there is only a 90% chance that the true SR associated with this strategy is greater than zero. Should the strategist have made his discovery after running only N=46 independent trials, the investor may have allocated some funds, as DSR would have been 0.9505, above the 95% confidence level."
> "Multiple testing exercises should be carefully planned in advance, so as to avoid running an unnecessarily large number of trials." (section "When should we stop testing?")

**[2]** Bailey, Borwein, Lopez de Prado, Zhu, "The Probability of Backtest Overfitting", revised version
February 2015, https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf — section "Comparisons to other approaches", pp. 6-7.
> "Third, hold-out is clearly inadequate for small samples—the IS dataset will be too short to fit, and the OOS dataset too short to conclude anything with sufficient confidence. Weiss and Kulikowski [34] argue that hold-out should not be applied to an analysis with less than 1, 000 observations. For example, if a strategy trades on a weekly basis, hold-out should not be used on backtests of less than 20 years."
> "The hold-out method does not take into account the number of trials attempted before selecting a particular strategy configuration"

**[3]** Harvey, C. R. and Liu, Y. (2015), "Backtesting", Journal of Portfolio Management, Fall 2015,
https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF — p. 12 and section "In-Sample Multiple Testing versus Out-of-Sample Validation".
> "A common practice in evaluating backtests of trading strategies is to discount the reported Sharpe ratios by 50%." ... "The 50% haircut is only a rule of thumb." ... "Our results show that the multiple testing haircut is nonlinear."
> "This trial and error approach is not truly OOS, but the difference is hard for outsiders to see." ... "there is no true OOS that uses historical data."

**[4]** Falck, A., Rej, A., Thesmar, D. (2021), "Why and how systematic strategies decay", arXiv:2105.01380v1,
https://arxiv.org/pdf/2105.01380 — abstract; introduction p. 3.
> "Every year, the Sharpe decay of newly-published factors increases by 5ppt. The other important variables are directly related to overfitting: the number of operations required to calculate the signal and two measures of sensitivity of in-sample Sharpe to outliers together add another 15% of explanatory power."
> "we show that Sharpe ratios of strategies decay by about one half after publication—this magnitude is consistent with their finding."

**[5]** Liu, C. (2026), "Evaluating Structured Strategy Backtests: Peer Benchmarks, Regime Timing, and Live
Performance", arXiv:2604.18821v1 (preprint, under review), https://arxiv.org/pdf/2604.18821 — Table 3; Table 8; p. 2.
> Table 3 note: "Returns are rescaled to a common 10% annualised volatility target." Row: "Full sample 1,726 3.6 1.5 −2.1*** 1,694 4.1 1.0 −3.1***" (6-month: N, Pre %, Live %, Decay %; 12-month: same).
> Table 8 row: "Maximum drawdown 54% 0.002***" (share of strategies worse live, p-value).
> p. 2: "Volatility-adjusted returns decline by 2.1–3.1 percentage points from the pro-forma to the live period".

**[6]** Gort, Liu, Gao, Chen, Wang, "Deep Reinforcement Learning for Cryptocurrency Trading: Practical Approach
to Address Backtest Overfitting", arXiv:2209.05559v6 (31 Jan 2023), https://arxiv.org/pdf/2209.05559 — section "Backtest Using Walk-Forward".
> "The Walk-Forward (WF) method is the most widely applied backtest scheme." ... "However, WF validates in one market situation, which can easily result in overfitting" ... "WF may not reflect future performance, since the validation period can be biased, e.g., a significant market uptrend."

**[7]** NautilusTrader documentation, "Bar-Based Execution" (latest),
https://nautilustrader.io/docs/latest/concepts/backtesting/bar-execution/ — sections "Bar timestamp convention", "Next-bar-open fills and look-ahead".
> "each bar's initialization timestamp ( ts_init ) must represent the close of the interval . This prevents the complete bar from becoming visible before it formed."
> "The engine does not provide a native next-bar-open fill mode. A strategy can form a signal from a completed prior bar without look-ahead. But the engine processes the next bar's open before it dispatches that bar. If a strategy uses the current bar's open from its on_bar callback, it introduces look-ahead."
> "With False (the default), each bar uses Open -> High -> Low -> Close ." ... "The adaptive path is a deterministic heuristic , not a reconstruction of the actual trade sequence."

**[8]** NautilusTrader documentation, "Fill Models", https://nautilustrader.io/docs/latest/concepts/backtesting/fill-models/
> "If a venue does not specify a fill model, it uses DefaultFillModel with: prob_fill_on_limit=1.0 : A touched limit order is fill-eligible. prob_slippage=0.0 : L1 fills receive no probabilistic one-tick slippage."

**[9]** Backtrader documentation: "Cheat-on-open", https://backtrader.com/docu/cerebro/cheat-on-open/cheat-on-open/ ;
module `backtrader.brokers.bbroker`, https://backtrader.readthedocs.io/en/latest/api/brokers/backtrader.brokers.bbroker.html
> "If not cheating, the order is issued at the end of the previous day and will be matched with the next incoming price which is the open price"
> "Market : to be executed with the 1st tick of the next bar (namely the open price)"

**[10]** PyPI JSON API, https://pypi.org/pypi/<name>/json (accessed 2026-12-16):
> backtrader "1.9.78.123", upload "2023-04-19T14:13:18", license "GPLv3+"; nautilus-trader "1.231.0", "2026-08-02T18:47:40", "LGPL-3.0-or-later"; zipline-reloaded "3.2.1", "2026-10-25T21:41:40", license_expression "Apache-2.0"; vectorbt "1.2.2", "2026-11-28T13:02:18".

**[11]** vectorbt LICENSE.md, https://raw.githubusercontent.com/polakowo/vectorbt/master/LICENSE.md
> "the grant of rights under the License will not include, and the License does not grant to you, the right to Sell the Software." ... "License: Apache 2.0 with Commons Clause"

**[12]** Ammann, Burdorf, Liebi, Stöckl, "Survivorship and Delisting Bias in Cryptocurrency Markets", HSG
repository record (2022-11-28, "Refereed No"), https://www.alexandria.unisg.ch/handle/20.500.14171/108037 — abstract.
> "Using data for 3’904 cryptocurrencies during the 2014-2021 period, we estimate an annualized bias of 0.93% (62.19%) for value-weighted (equal-weighted) portfolios." ... "the premium is overestimated by 50% in a survival-conditioned sample."

**[13]** NautilusTrader documentation, "Continuous Futures", https://nautilustrader.io/docs/latest/concepts/continuous_futures/
> "Each segment is adjusted into a common price frame so contract changes do not introduce artificial price jumps." ... "ContinuousFutureAdjustmentType combines direction (backward or forward) with operation (spread or ratio)"

**Own calculations** (files in this folder): `sma10_replication.txt` (rows 9, 10), `lookahead_check.txt` (row 8),
`dsr_reproduction.txt` (row 1 check), `cost_booking_check.txt` (row 9 explanation).
