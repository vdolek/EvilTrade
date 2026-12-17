# Quote archive, run 20261217T0300_Restart-Rule-After-DD-Stop

Accessed 2026-12-17. Short excerpts only (fair quotation). Own results are quoted from
`restart_results.txt`, `grid.txt` and `projection.txt` in this folder.

## Own calculation rows (#1 to #8)

- #1, #2, #4 (restart_results.txt, sections "US daily, in-sample", "US daily, hold-out",
  "Developed markets monthly", 10-year windows, column "median"):
  in-sample `R0 0.633`, `R1 0.826`, `R2 0.877`, `R3 0.835`, `R4 0.836`, `R2c 0.877`;
  hold-out `R0 0.467`, `R1 0.658`, `R2 0.716`, `R3 0.598`, `R4 0.786`, `R2c 0.496`;
  developed `R0 0.628`, `R1 1.104`, `R2 0.991`, `R3 0.944`, `R4 0.970`, `R2c 0.788`.
- #3 (restart_results.txt, 5-year windows, column "worst loss from start"): US in-sample
  `R0 -35.4%`, `R1 -70.0%`, `R2 -51.2%`, `R3 -69.1%`, `R4 -62.5%`, `R2c -44.7%`; developed
  `R0 -32.5%` to `R1/R2 -43.8%`; ACWI in CZK `R0 -29.5%`, `R1 -46.7%`, `R2 -30.9%`.
- #5 (restart_results.txt, "Full period US daily whole sample"): `BH 9.81% | 17.09% | 0.46 | -84.1%`;
  `R2 9.10% | 13.11% | 0.50 | -51.4% | 27 | 15.1%`. PSR of R2's Sharpe exceeding 0.46 with
  25 200 daily observations: 0.655 (harness `psr`, computed in this run's shell, see README).
- #6 (restart_results.txt, "Full period MSCI ACWI net in CZK monthly"): `BH 5.08% ... -56.9%`;
  `R2 7.91% | 11.61% | 0.51 | -25.4% | 2`.
- #7 (restart_results.txt, "Relative stop (U-19)"): US `5-year ... relative stop (SMA10 vs B&H) 62.9%`,
  `10-year ... 97.5%`; developed `36.1%`, `78.9%`; ACWI in CZK `10.7%`, `57.3%`.
- #8 (grid.txt, benchmark 7 %, years 3, 500 000 CZK, 1 trip a year): `500000 1 608002.41 6.74% 0.04% 8.09% 809.1 8.62%`;
  projection.txt: `500000 10 5.7% 1 797508 4.78% 966791 6.82% -169284`.

## Published sources

[6] Kaminski, K. M., Lo, A. W., "When do stop-loss rules stop losses?", Journal of Financial Markets 18 (2014) 234-254.
URL https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254, abstract.
> "Using daily futures price data, we provide an empirical analysis of stop-loss policies applied to a buy-and-hold strategy using index futures contracts. At longer sampling frequencies, certain stop-loss policies can increase expected return while substantially reducing volatility, consistent with their objectives in practical applications."

[7] Grossman, S. J., Zhou, Z., "Optimal investment strategies for controlling drawdowns", Mathematical Finance 3(3) (1993) 241-276.
URL https://econpapers.repec.org/RePEc:bla:mathfi:v:3:y:1993:i:3:p:241-276, abstract.
> "We show that, for constant relative risk aversion utility functions, the optimal policy involves an investment in risky assets at time t in proportion to the “surplus”Wt ‐ αMt."
> "We also show that the investment in the risky asset can be expected to rise when Wt is close to αMt." [sic; as printed in the EconPapers abstract]

[8] Klass, M. J., Nowicki, K., "The Grossman and Zhou investment strategy is not always optimal", Statistics & Probability Letters 74(3) (2005) 245-252.
URL https://ideas.repec.org/a/eee/stapro/v74y2005i3p245-252.html, abstract.
> "In this paper we show that the strategy proposed in Grossman and Zhou does not retain its optimal long-run growth property when generalized to the discrete-time setting."

[9] Gaspar, R. M., Sousa, P., "Design risk: the curse of constant proportion portfolio insurance", Journal of Investment Strategies (Risk.net).
URL https://econpapers.repec.org/RePEc:rsk:journ6:7959438, abstract.
> "even in scenarios where the terminal value of the underlying asset exceeds several times its initial value, CPPI strategies can lead to a cash-lock situation. The probability of getting cash-locked is influenced more by the multiplier’s magnitude and the investment horizon than by the dynamics of the underlying asset."

[10] Nystrup, P., Boyd, S., Lindström, E., Madsen, H., "Multi-Period Portfolio Selection with Drawdown Control", Annals of Operations Research 282 (2019) 245-271.
URL https://web.stanford.edu/~boyd/papers/multiperiod_portfolio_drawdown.html, author page abstract.
> "The proposed approach to multi-period portfolio selection is tested out of sample over two decades ... By adjusting the risk aversion based on realized drawdown, it successfully controls drawdowns with little or no sacrifice of mean-variance efficiency."

[11] Zakamulin, V., "Revisiting the Profitability of Market Timing with Moving Averages", International Review of Finance 18(2) (2018) 317-327.
URL https://econpapers.repec.org/RePEc:bla:irvfin:v:18:y:2018:i:2:p:317-327, abstract.
> "We find that, at best, the performance of the moving average strategy is only marginally better than that of the corresponding buy‐and‐hold strategy. In statistical terms, the performance of the moving average strategy is indistinguishable from the performance of the buy‐and‐hold strategy."

[12] van Hemert, O., Ganz, M., Harvey, C. R., Rattray, S., Martin, E. S., Yawitch, D., "Drawdowns", Journal of Portfolio Management, 1 September 2020.
URL https://scholars.duke.edu/publication/1461725, abstract (institutional repository page).
> "they show that drawdown-based rules can be particularly useful for improving investment performance over time by detecting managers that lose their ability to outperform."
> "Finally, they show that drawdown-based rules can be used as a risk reduction technique, but this affects both expected returns and risk."

[2] Kenneth R. French Data Library, Fama/French factors description.
URL https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html, official page.
> "Rm-Rf includes all NYSE, AMEX, and NASDAQ firms."
