# Honest deflated Sharpe ratio: trial variance, effective N and what trials.md must record

- Run: 20261219T1200_Honest-DSR-Trial-Variance
- Status: reviewed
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

## TL;DR

The deflated Sharpe ratios (DSR) quoted so far were computed four different ways: on the wrong
metric (absolute instead of active return), on full samples that include in-sample years, and with
cross-trial variances V that differ by a factor of four (0.066 to 0.25 a year). This run fixes one
convention (active Sharpe ratio on the 2010-2026 hold-out, annual units, V = max(empirical, null),
N = 7 strategy families) and adds `tools/backtest/dsr_honest.py`. Under it the best candidates
have DSR **0.66** (European small winners V4), **0.49** (M1), **0.27** (equity + TSMOM L4) and
**0.19** (5-market overlay, L4b); under every combination tried the maximum is 0.74, far from 0.95
(#10). The 14 comparable hold-out active Sharpe ratios spread little more than pure noise would
(#9), and a 17-year hold-out would need an active Sharpe ratio of about 0.8 to 1.1 a year to pass
(#11). No conclusion changes; D1 ("no active bot beats buy and hold") is, if anything, firmer.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | In the DSR, V is "the variance across the trials' estimated SR" and N "the number of independent trials"; trials are defined within "a particular strategy class". So V must be measured on the same statistic as the candidate's (here: active Sharpe ratio against buy and hold), not assumed. | [1] | p. 7 before eq. (1); p. 8 after eq. (2) | peer-reviewed | medium |
| 2 | Using M correlated trials instead of the N independent ones overstates the expected maximum Sharpe ratio; Bailey and López de Prado interpolate N = ρ + (1 − ρ)M; López de Prado and Lewis estimate the number of effectively uncorrelated trials by unsupervised clustering. | [1], [7] | [1] Appendix A.3, eq. (9); [7] abstract | peer-reviewed; abstract | medium |
| 3 | Under iid normal returns the Sharpe estimator's standard deviation depends only on SR and the number of observations; PSR/DSR are computed in the data's own frequency without annualisation. Hence, in annual units the null variance is about 1/years whatever the frequency, and trials of different frequency can be pooled in annual units and converted back (own derivation from [2], checked by reproducing the paper's DSR example in annual units, `test_dsr_honest.py`). | [2], own | [2] section 2.2 after eq. (5), section 3 | peer-reviewed; own | low (own derivation; the quoted statements alone medium) |
| 4 | A hold-out reused after many trials is not a clean out-of-sample test: the researcher knows how the hold-out period went, and "hold-out cannot correctly assess" overfitting because it ignores the number of trials. The 2010-2026 hold-out has been used by at least 14 EvilTrade trials. | [3], [8] | [3] section 2, "hold-out" paragraph; `trial_active_srs.csv` | working-paper; own | low |
| 5 | Multiple-testing haircuts are non-linear: "almost always more than and sometimes much larger than 50%" for annual Sharpe ratios below 0.4, at most 25 % above 1.0; correlated strategies reduce the effective number of tests. | [4] | p. 19; p. 16 | peer-reviewed | medium |
| 6 | Counter-view: in a Bayesian model the majority of published factors replicate and work out of sample in 93 countries, and the evidence is "strengthened (not weakened)" by the number of factors; the posterior shrinks an estimate by κ = τ²/(τ² + σ²/T), heavier when the true dispersion τ is small. | [5] | abstract; section I eq. (5) | peer-reviewed | medium |
| 7 | Counter-view, with a caveat: meta-studies put the publication-bias correction at only 10 to 15 % of in-sample mean returns, but returns are "30 to 50 percent weaker in alternative portfolio tests". | [6] | abstract | working-paper | low |
| 8 | `harness.trial_count()` returns 54, but `trials.md` holds 47 candidate trials (26 before 2026-12-15 + 21 rows; 2 validation, 4 descriptive, 2 not-run and 1 result row are not trials). They fall into 7 families of near-identical variants (index timing and drawdown control 16, regional rotation 16, overlay 5, managed futures 3, small-cap value/quality 3, levered balanced 2, small-cap momentum 2). | [8] | `honest_dsr.txt` lines 1-17 | own | low |
| 9 | The 14 trials with a hold-out active Sharpe ratio have mean +0.047 and standard deviation 0.290 a year: empirical V 0.0838 against a pure-noise V of 0.0605 (1/years), so the true dispersion τ² is only about 0.023 (τ ≈ 0.15 a year). Most of the spread between "good" and "bad" candidates is luck. | [8] | `honest_dsr.txt` "Cross-trial variance" | own | low |
| 10 | Hold-out DSR under the convention (V 0.0838 a year, N = 7): V4 0.656, M1 0.491, L4 0.270, OV1 0.194, L4b 0.185; at N = 47: 0.265, 0.148, 0.052, 0.029, 0.028. The highest value anywhere in the grid (null V, N = 7) is V4 0.742. | [8] | `honest_dsr.txt` "DSR grid" | own | low |
| 11 | With this V the expected best of 7 null families is an active Sharpe ratio of 0.40 a year (0.65 for 47 trials); passing DSR 0.95 on a 202-month hold-out needs about 0.81 (N = 7) to 1.06 (N = 47) a year. M1's 0.40 is not above the 7-family hurdle, so no track-record length would make it pass at that Sharpe ratio. | [8] | `honest_dsr.txt` "Recommended convention" | own | low |
| 12 | Earlier DSR figures are not comparable: run 20261216T1200's SMA10 "DSR 0.620" is on the absolute after-tax Sharpe ratio (V = 1/T), not on the active return (the rule trailed by −4.80 points a year from 2009); run 20261217T0600's L4b "DSR 0.34" is the full 1990-2026 sample, its hold-out DSR was 0.01; run 20261218T1500 used V = 0.25 a year, the harshest choice (0.00), and runs 20261218T1800 / 20261219T0600 used 0.0055 a month from four sibling variants. | [8] | files and lines in `data/sources.md` [8] | own | low |
| 13 | Bayesian shrinkage with the measured τ² (JKP-style κ ≈ 0.28 over 16.8 years) puts the expected future active Sharpe ratio of V4 at about +0.14 and of M1 at +0.11 a year, before costs and tax. | [5], [8] | eq. (5); `honest_dsr.txt` last block | own | low |

## Analysis

**What V should be.** Bailey and López de Prado define V as the variance of the trials' *estimated*
Sharpe ratios within one strategy class (#1). Our candidates are all "beat VWCE-like buy and hold"
strategies, so the natural statistic is the active Sharpe ratio (strategy minus buy and hold),
the same statistic on which the candidate is judged. Using absolute Sharpe ratios (as the SMA10
check did, #12) answers a different question ("is the rule better than cash?"), which buy and hold
itself passes easily. Pooling across frequencies is easy in annual units: the null variance is
about 1/years for any frequency (#3), so daily and monthly trials sit on one scale; only the
candidate's own T, skew and kurtosis stay in its native frequency. Autocorrelation (Lo 2002) can
make the √12 scaling wrong; the paper was not accessible and the active series' autocorrelation was not measured here,
so this is a stated limitation, not a correction.

**Empirical versus null V.** The empirical variance of the 14 comparable hold-out trials (0.084) is
only 40 % above the pure-noise level (0.060, #9). That is the key empirical fact of this run: the
register's candidates differ from each other little more than a set of zero-edge strategies would.
Taking V = max(empirical, null) is conservative in the right direction: it never lets a small,
like-minded family (four sibling variants, as in run 20261218T1800) set V below noise, and it does
not import an arbitrary assumption (0.25, run 20261218T1500). The family-mean variance (0.117) is
higher still because SMA10 (−0.62) and the momentum family (+0.45) sit at the extremes; it is
reported as sensitivity.

**What N should be.** The raw count (`trial_count()` = 54) counts things that are not trials (#8).
The honest candidate count is 47, but most are near-duplicates (16 rotation variants, 16 timing and
restart variants). Eq. (9) needs an average correlation we cannot measure without every trial's
return series; at ρ = 0.7 to 0.85 it gives 8 to 15, consistent with the 7 families. I therefore
recommend N = 7 (families, the ONC idea done by hand, #2) as the primary value and 47 as the
sensitivity. Note that this is *lenient*: it ignores the ideas' own history (momentum, trend and
value were chosen from a literature that tried hundreds of factors, #5, Harvey-Liu-Zhu), and the
reuse of one hold-out by ≥14 trials (#4).

**Result.** Under every V and N tried, no candidate reaches 0.95 (#10). The best, V4, is 0.66 at the
lenient end and 0.27 at N = 47; M1, the pre-registered confirmation of V4 on a different portfolio,
is lower (0.49 / 0.15). The overlay family (L4, L4b, OV1) is 0.03 to 0.27. The hurdle for a
17-year hold-out (0.81 to 1.06 a year active Sharpe, #11) is three to five times what the
literature's best long-only tilts deliver net of costs, which is why a pass was never likely.

**Counter-arguments.** (a) The Bayesian replication literature (#6, #7) argues that DSR-style
multiple-testing hurdles are too pessimistic for *published* factors: momentum is a real premium
replicated in many countries, so a prior centred on zero for it is too harsh. Fair, but it does not
rescue the candidates: JKP's own shrinkage, with the dispersion measured here, keeps only about a
quarter of the hold-out active Sharpe (#13), i.e. +0.11 to +0.14 a year before costs and Czech tax,
and Chen-Zimmermann's "30 to 50 percent weaker in alternative portfolio tests" (#7) points the same
way for a 20-to-40-name implementable book. Run 20261219T0600 (unreviewed) found M1 below its
cost-and-tax break-even even before any deflation. (b) DSR assumes the trials' Sharpe ratios are
normally spread and independent within the N chosen; the family grouping is my judgement, and
another split matters: doubling to 14 independent groups moves V4 from 0.66 to 0.49 and M1
from 0.49 to 0.33, still far from 0.95. (c) A smaller V (e.g. 0.01 a year, run 20261218T1500's lenient case) would raise
DSRs sharply; it is not defensible because it is below the estimation noise of a 17-year sample.

**Deviations from the pre-registration.** Hypotheses 1 to 4 were confirmed: four different V
choices (plus the wrong metric for SMA10 and a full-sample DSR for L4b, which I did not expect);
V_emp 0.084 a year (inside the expected 0.05 to 0.3); honest N 47 raw and 7 families (I expected
15 to 30 effective; the family count is lower); best DSR 0.66 to 0.74 at the lenient end, slightly
above my "about 0.6" expectation, still far from 0.95. Lo (2002) and the PBO-related "False strategy
theorem" paper were not accessible; Harvey-Liu-Zhu (2016) was not reachable. No strategy trial was
run; nothing was added to `trials.md`. Not a strategy assessment, so the 4.4 checklist does not
apply; no benchmark.py comparison is needed (DSR is about significance, not return; the
cost-and-tax comparisons stay with the candidate runs).

**What `trials.md` should record (answer to Q-137).** For every new row, add a short tail in the
"Sharpe" cell or new columns: family (F1 to F7 or new), metric (`active vs <benchmark>`), hold-out
active Sharpe a year, years of hold-out, return frequency, skew and kurtosis of the active return.
Mark non-trial rows with the words `harness validation`, `descriptive; not a strategy trial`,
`not run` or `(registered above), result` so `classify_register()` can parse them (all existing
rows already do). The existing rows stay untouched (append-only); `data/trial_active_srs.csv` is the
back-filled table for the 14 comparable trials.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 definition of V and N | [1] PDF text (same sha256 as run 20261216T1200), searched the archived string | confirmed word for word (line "across the trials' estimated SR and N is the number of independent trials") | none |
| #5 non-linear haircut | [4] PDF text | confirmed; page locators were wrong in the draft archive (15-16) | locators corrected to p. 19 and p. 16 |
| #4 hold-out reuse | [3] PDF text | confirmed word for word | none |
| #6, #7 counter-view figures | [5], [6] PDF text | "26% lower out-of-sample and 58% lower" and "accounts for only 10" found verbatim | none |
| #10 DSR values | re-ran `honest_dsr.py`; checked V4 N = 1 PSR 0.980 and M1 0.947 against runs 20261218T1800 (0.980) and 20261219T0600 (0.948); V4 at the old V and N = 47/54 gives 0.373/0.352, bracketing the old 0.361 at N = 50 | consistent | fixed a filter bug that had left M1 out of the first grid |

Extra counter-evidence search (search log #17, "hold-out reused … multiple testing"): returned
non-trusted pages and an unverified copy; it led back to the PBO paper's hold-out section (#4),
which supports, not weakens, the conclusion. Confidence caps: own rows low; single peer-reviewed
rows medium; abstract-only [7] combined with [1] medium; working papers low.

## Implications for EvilTrade

- **D1:** unchanged, slightly firmer. No candidate in the register is distinguishable from the best
  of 7 lucky families (DSR ≤ 0.66 lenient, ≤ 0.27 at the raw count). The synthesis (18:00) should
  quote DSR values from #10 (V4 0.66 / 0.27, M1 0.49 / 0.15, overlay 0.19 / 0.03 as N = 7 / N = 47),
  not the earlier mixed figures (0.36, 0.21, ≤ 0.44, 0.34, 0.62).
- **D6:** the gate "DSR > 0.95 with the register's N" stays, now with a defined V and N
  (`tools/backtest/dsr_honest.py`). The 2010-2026 hold-out is used up for new ideas; a future
  candidate needs fresh evidence (other countries, pre-1990 data not used so far, or a
  forward paper period).
- **Q-117:** the Bayesian shrinkage (#13) and the 30 to 50 % implementation gap (#7) are consistent
  with the existing "live ≈ half of backtest" haircut; if anything the haircut for marginal edges
  (Sharpe < 0.4) should be larger (#5).
- Questions for the user: none.

## Open questions

- 2026-12-19 | 20261219T1200_Honest-DSR-Trial-Variance | Backtesting and data | D6 | P2 | Should the review adopt the DSR convention of this run (active Sharpe on the hold-out, V = max(empirical, null) in annual units, N = families with the raw count as sensitivity) and the extra `trials.md` fields (family, metric, hold-out active SR a year, years, frequency, skew, kurtosis) for every new row, and replace `trial_count()` by `dsr_honest.classify_register()` in new runs?
- 2026-12-19 | 20261219T1200_Honest-DSR-Trial-Variance | Backtesting and data | D6, D1 | P2 | The 2010-2026 hold-out has been reused by at least 14 trials; which fresh out-of-sample evidence (other countries' data, pre-1990 European data, a forward paper period from 2027) should any new candidate have to pass instead?
- 2026-12-19 | 20261219T1200_Honest-DSR-Trial-Variance | Backtesting and data | D1 | P3 | Should INDEX.md replace the mixed DSR figures (overlay ≤ 0.44, small-cap momentum 0.36, L4b 0.34, SMA10 0.62) with the convention values of this run?

## Sources

1. Bailey, D. H., López de Prado, M., "The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting and Non-Normality", Journal of Portfolio Management 2014, author's version, https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf, accessed 2026-12-19, full text.
2. Bailey, D. H., López de Prado, M., "The Sharpe Ratio Efficient Frontier", Journal of Risk, author's forthcoming version, https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf, accessed 2026-12-19, full text.
3. Bailey, D. H., Borwein, J. M., López de Prado, M., Zhu, Q. J., "The Probability of Backtest Overfitting", revised version February 2015, https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf, accessed 2026-12-19, full text (treated as working paper).
4. Harvey, C. R., Liu, Y., "Backtesting", Journal of Portfolio Management, Fall 2015, https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF, accessed 2026-12-19, full text (published layout on the author's site).
5. Jensen, T. I., Kelly, B., Pedersen, L. H., "Is There a Replication Crisis in Finance?", Journal of Finance 78(5), 2023, publisher's version (CC BY), https://research-api.cbs.dk/ws/portalfiles/portal/95651880/theis_ingerslev_jensen_et_al_is_there_a_replication_crisis_in_finance_publishersversion.pdf, accessed 2026-12-19, full text.
6. Chen, A. Y., Zimmermann, T., "Publication Bias in Asset Pricing Research", arXiv:2209.13623v3, 2023, https://arxiv.org/pdf/2209.13623v3, accessed 2026-12-19, full text (working paper).
7. López de Prado, M., Lewis, M. J., "Detection of false investment strategies using unsupervised learning methods", Quantitative Finance 19(9), 2019, https://ideas.repec.org/a/taf/quantf/v19y2019i9p1555-1565.html, accessed 2026-12-19, abstract only.
8. EvilTrade repository: `trials.md`, run data listed in `data/sources.md` [8], own calculation `data/honest_dsr.py` → `data/honest_dsr.txt`, module `tools/backtest/dsr_honest.py` with `test_dsr_honest.py` (5 tests).

Leads not accessed: Lo, A. W. (2002), "The Statistics of Sharpe Ratios", Financial Analysts Journal (member-only at CFA Institute); Bailey and López de Prado, "The False Strategy Theorem" (author link 404); Harvey, Liu and Zhu (2016), "... and the Cross-Section of Expected Returns" (connection reset); López de Prado and Lewis (2019) full text (SSRN 403).
