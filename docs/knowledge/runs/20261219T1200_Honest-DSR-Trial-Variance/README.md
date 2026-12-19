# Honest deflated Sharpe ratio: trial variance, effective N and what trials.md must record

- Run: 20261219T1200_Honest-DSR-Trial-Variance
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-137, Q-117   Decisions: D6, D1
- Research question: With the variance of the registered trials' Sharpe ratios (normalised to one frequency and sample length) instead of the null V = 1/T, what deflated Sharpe ratio do the best surviving candidates in `trials.md` really have, and what should `trials.md` record so the number is reproducible?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. The runs so far used four different, undocumented choices for V (the variance of trial
     Sharpe ratios): an assumed annual dispersion of 0.5 / 0.25 / 0.1 (run 20261218T1500), the
     variance of four sibling variants' monthly Sharpe ratios, 0.0055 (runs 20261218T1800 and
     20261219T0600), and implicit choices in runs 20261216T1200 and 20261217T0600. The correct
     V in Bailey and López de Prado (2014) is the cross-sectional variance of the trials'
     **estimated** Sharpe ratios, on the same metric and frequency as the candidate.
  2. Normalised to annual units, the null estimation variance of a Sharpe ratio is about
     1 / (sample years) whatever the return frequency, so trials of different frequency can be
     pooled in annual units; for the 2010-2026 hold-out (about 16.8 years) that is about 0.06
     a year, i.e. about 0.005 a month, close to the 0.0055 already used. I expect the empirical
     variance of comparable trials' **active** (versus buy and hold) Sharpe ratios to be of the
     same order or larger (0.05 to 0.3 a year).
  3. `trial_count()` in `tools/backtest/harness.py` overstates N: it counts descriptive rows,
     not-run rows and "registered" plus "result" rows for the same trial; an effective number of
     independent trials after grouping correlated variants into families is much smaller
     (expected 15 to 30 instead of 53). A smaller N raises the DSR a little; a larger, honest V
     lowers it.
  4. Net effect: no candidate (L4b, the 5-market overlay V1, European small winners V4, M1, the
     SMA10 hold-out) reaches DSR 0.95 under any defensible choice; the best stays below about
     0.6. No conclusion in INDEX.md or D1 changes; only the reported numbers become consistent.
- **Why this prior:** the candidates' hold-out active Sharpe ratios are 0.2 to 0.5 a year over
  about 17 years, i.e. t-statistics of 0.8 to 2; even a single test (N = 1) is barely at 0.95 for
  the best, so any deflation keeps them below. The 0.0055 proxy is numerically near the null.
- **What would refute or change it:** a candidate with DSR at or above 0.95 under a defensible V
  and N (would reopen D1 towards a bot candidate); a literature argument that DSR must not be
  applied to pre-registered out-of-sample trials, or that the trial dispersion should be taken
  on a different metric, that changes a run's verdict; evidence that the honest N is far larger
  (e.g. all strategies in the literature the ideas came from, Harvey-Liu-Zhu), which would make
  every candidate even weaker; the effective N being near 53 (trials nearly independent).
- **Search plan:** primary papers: Bailey and López de Prado (2014, DSR; definition of V and N),
  Bailey, Borwein, López de Prado and Zhu (2014/2017, PBO and backtest overfitting), López de
  Prado and Lewis (2019, effective number of trials by clustering, ONC), López de Prado (2019/2020
  multiple-testing notes), Harvey and Liu (2015, "Backtesting"), Harvey, Liu and Zhu (2016), Lo
  (2002, frequency conversion and autocorrelation of Sharpe ratios), Mertens / Opdyke (variance
  of the Sharpe estimator under non-normality). **Opposite answer:** search for criticism that
  DSR / haircuts over-deflate (Jensen, Kelly and Pedersen 2023 "Is there a replication crisis in
  finance?"; Chen and Zimmermann on publication bias; Bayesian shrinkage) and for arguments that
  a literature-informed prior (momentum is a known premium) should raise, not lower, the
  posterior. Own work: a script in `tools/backtest/` that parses the register, normalises
  Sharpe ratios to annual units, computes V (null, empirical, family-level) and effective N,
  and recomputes the candidates' DSR from their runs' published statistics or re-runs; results in
  `data/`. Not a strategy trial: no rows of the kind "candidate" are added to `trials.md`.
