# Quote archive, run 20261219T1200_Honest-DSR-Trial-Variance

Accessed 2026-12-19. Excerpts copied from `pdftotext -layout` output of the PDFs; mathematical symbols that the
text layer drops are restored in square brackets and marked so. Short fair quotations only.

## [1] Bailey, D. H., López de Prado, M. (2014). The Deflated Sharpe Ratio. Journal of Portfolio Management (author's version "Forthcoming, 2014").
URL: https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf (sha256 ca4a1e83…10b5). Full text.

- (#1) p. 7, before eq. (1): "consider a set of N independent backtests or track records associated with a
  particular strategy class (e.g., Discretionary Macro). Each element of the set is called a trial, and
  it is associated with a SR estimate"
- (#1) p. 8, after eq. (2): "where [SR0 = √V[{SR_n}] ((1−γ)Z⁻¹[1−1/N] + γZ⁻¹[1−1/(Ne)])], [V[{SR_n}]] is the variance
  across the trials' estimated SR and N is the number of independent trials." (symbols restored)
- (#2) Appendix A.3: "It is critical to understand that the N used to compute [E[max{SR_n}]] corresponds to the number
  of independent trials. Suppose that we run M trials, where only N trials are independent, N<M.
  Clearly, using M instead of N will overstate [E[max{SR_n}]]." Eq. (9): [N̂ = ρ̂ + (1 − ρ̂)M] (symbols restored).

## [2] Bailey, D. H., López de Prado, M. The Sharpe Ratio Efficient Frontier. Journal of Risk (forthcoming version on the author's site).
URL: https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf (sha256 7a756315…e5). Full text.

- (#3) section 2.2, after eq. (4)-(5): "Under the assumption of Normal IID returns, the SR estimator follows a Normal distribution
  with mean SR and a standard deviation that depends on the very value of SR and the number of
  observations."
- (#3) section 3: "Because PSR measures skill in probabilistic terms, it is invariant to calendar conventions. All calculations are
  done in the original frequency of the data, and there is no annualization."

## [3] Bailey, D. H., Borwein, J. M., López de Prado, M., Zhu, Q. J. The Probability of Backtest Overfitting (revised version, February 2015).
URL: https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf (sha256 d8bfbada…a63d). Full text.

- (#4) section 2 (hold-out): "First, if the data is publicly available, it is quite likely that the researcher
  has used the “hold-out” as part of the IS dataset. Second, even if no “hold-out” data was used, any seasoned
  researcher knows well how financial variables performed over the time period covered by the OOS dataset"
- (#4) same section: "The hold-out method does not take into account the number of trials attempted
  before selecting a particular strategy configuration, and consequently hold-out cannot correctly assess a
  backtest's representativeness."

## [4] Harvey, C. R., Liu, Y. (2015). Backtesting. Journal of Portfolio Management, Fall 2015 (published layout on the author's site).
URL: https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF (sha256 b32ec2e9…3e). Full text.

- (#5) p. 19 (PDF page footer "JPM-HARVEY.indd 19"): "the haircut is almost always more than and some-
  times much larger than 50% when the annualized Sharpe ratio is less than 0.4. On the other hand, when
  the Sharpe ratio is greater than 1.0, the haircut is at most 25%."
- (#5) p. 16 (footer "indd 16"): "Second, strategy returns are correlated. Correlation affects multiple testing, in that
  it effectively reduces the number of independent tests."

## [5] Jensen, T. I., Kelly, B., Pedersen, L. H. (2023). Is There a Replication Crisis in Finance? Journal of Finance 78(5). Publisher's version (CC BY) on the CBS research portal.
URL: https://research-api.cbs.dk/ws/portalfiles/portal/95651880/theis_ingerslev_jensen_et_al_is_there_a_replication_crisis_in_finance_publishersversion.pdf (sha256 c6311cb5…75). Full text.

- (#6) Abstract: "The majority of asset pricing factors (i) can be replicated; (ii) can be clustered into 13 themes, the majority of
  which are significant parts of the tangency portfolio; (iii) work out-of-sample in a new large data set covering 93
  countries; and (iv) have evidence that is strengthened (not weakened) by the large number of observed factors."
- (#6) section I, eq. (5): "κ = τ²/(τ² + σ²/T)" and "The more data we have (higher T), the less shrinkage there is
  (i.e., κ closer to one), while the stronger is the prior of zero alpha (i.e., lower τ), the heavier is the shrinkage."
- (#6) Introduction: "McLean and Pontiff (2016) find that U.S. factor returns “are 26% lower out-of-sample and 58% lower
  post-publication.”"

## [6] Chen, A. Y., Zimmermann, T. (2023). Publication Bias in Asset Pricing Research. arXiv:2209.13623v3 (21 Sep 2023). Working paper.
URL: https://arxiv.org/pdf/2209.13623v3 (sha256 08fbb7bd…94). Full text.

- (#7) Abstract: "Estimates from three meta-studies find that the average correction (shrinkage) accounts for only 10
  to 15 percent of in-sample mean returns and that the risk of inference going in the wrong direction (the false
  discovery rate) is less than 10%."
- (#7) Abstract: "Meta-studies also find that t-statistic hurdles exceed 3.0 in multiple testing algorithms and that
  returns are 30 to 50 percent weaker in alternative portfolio tests."

## [7] López de Prado, M., Lewis, M. J. (2019). Detection of false investment strategies using unsupervised learning methods. Quantitative Finance 19(9), 1555-1565. Abstract via RePEc/IDEAS.
URL: https://ideas.repec.org/a/taf/quantf/v19y2019i9p1555-1565.html. Abstract only.

- (#2) Abstract: "We introduce an unsupervised learning algorithm that determines the number of effectively uncorrelated
  trials carried out in the context of a discovery. This estimate is critical for computing the familywise false
  positive probability, and for filtering out false investment strategies."

## [8] Repository (own calculation inputs), commit e8fb0de and earlier.

- (#8) `trials.md` classified by `tools/backtest/dsr_honest.py::classify_register`; output `honest_dsr.txt` lines 1-17.
- (#9-#11, #13) `honest_dsr.txt` (inputs `trial_active_srs.csv`, each row with its source line in a run's data).
- (#12) `runs/20261216T1200_Backtest-Harness-Design/data/sma10_replication.txt` line 18: "monthly T = 202, Sharpe (ann.) 0.58,
  PSR(0) 0.989, DSR with N = 28 trials 0.620" (section "Statistics on the hold-out 2010-01 to end (after tax, no stop)",
  i.e. the absolute Sharpe ratio; `tools/backtest/examples/sma10_us_replication.py` line 101 `var = 1 / len(ex_oos)`).
  `runs/20261217T0600_DA-Leverage-Cannot-Beat-BH/data/out_spread0.003_cashpen0.txt` lines 36-37: "L4b  hold-out  active SR
  +0.18/yr  PSR(>0) 0.77  DSR 0.01" / "L4b  full      active SR +0.68/yr  PSR(>0) 1.00  DSR 0.34".
  `runs/20261218T1500_DA-Equity-Plus-Trend-Overlay/data/overlay_test.py` line 278: "var_trials = 0.5 ** 2 / 12".
  `runs/20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold/data/dsr_and_live.txt` line 1: "variance of the 4 monthly SRs: 0.00552".
