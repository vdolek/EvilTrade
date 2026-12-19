# Graduated drawdown control versus the 0/1 stop

- Run: 20261219T1500_Graduated-Drawdown-Control
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-144, Q-168   Decisions: D6, D1
- Research question: Does graduated drawdown control, exposure = min(1, m × (equity − 0.8 × peak) / equity) with m fixed in advance, keep more of buy and hold's 10-year result than the 0/1 stop with one restart (R2-1) while keeping the loss near 20 %, on long US and world-index samples with costs and Czech tax?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. Graduated control (Grossman–Zhou / CPPI form with floor 0.8 × running peak, exposure capped
     at 1x) keeps the drawdown from the peak close to 20 % when rebalanced daily (worst case
     about 20 % to 25 %, the excess coming from overnight gaps such as 19 October 1987), but
     not when rebalanced only monthly (single months of −20 % to −30 % in 1929 to 1932 break the
     floor; worst case about 25 % to 35 %).
  2. The **pure ratchet** (peak never resets) locks the account near cash after the first deep
     bear market: once equity is near the floor, exposure is near zero and only cash interest can
     rebuild the cushion. Expected: in 10-year windows that contain a bear market of more than
     about 30 %, the ratchet ends mostly in cash and does about as badly as the stop with no
     restart (R0 of run 20261217T0300).
  3. With the same **one automatic reset** as R2-1 (reset the peak to current equity at the
     first month-end close with the index above its 10-month average, once the drawdown from
     peak is at least 15 %), the primary variant G5-1 (m = 5, so fully invested at the peak and
     scaled down from the first loss) keeps a **higher median 10-year result than R2-1** in at
     least two of the three samples, by about 0.05 to 0.15 of buy and hold, because most 10 %
     to 19 % falls are ridden partly invested instead of being sold in full at −20 %. It still
     stays **below 0.90 of buy and hold** in every sample (it sells into every dip of more than
     a few percent and buys back late; CPPI is a long-convexity rule that loses in choppy
     markets). Expected median ratios about 0.60 to 0.90.
  4. m = 3 (only 60 % invested at the peak) gives up too much in rising markets (median ratio
     below 0.80); m = 10 (fully invested until about 10 % below the peak) behaves closer to the
     0/1 stop and breaks the floor more often.
  5. Turnover is far higher than buy and hold's (several units traded a year with daily
     rebalancing even with a no-trade band), and every sale of a lot younger than 3 years is
     taxed, so after Czech tax the gap to buy and hold widens.
  6. Overall: graduated control is a **better way to implement the user's 20 % limit** than the
     0/1 stop, but it does **not** reconcile the limit with the return goal; D1 is unchanged.
- **Why this prior:** reviewed runs 20261217T0300 (restart rules all below 0.90), 20261218T0300
  and 20261218T1500 (R2-1 left buy and hold at about 5.3 % a year from 2016 against 12.1 %),
  unreviewed run 20261219T0300 (R2-1 on a 1x core keeps a median 0.831 / 0.500 / 0.713 of buy
  and hold); the CPPI literature (portfolio insurance costs return in rising and choppy markets;
  gap risk with discrete rebalancing); Grossman and Zhou (1993) give the continuous-time optimum
  under exactly this floor; the theory warns that the floor is never left once touched.
- **What would refute or change it:** (a) G5-1 median 10-year ratio ≥ 0.90 in all samples
  (then graduated control does reconcile the limit with the return goal); (b) G5-1 below R2-1 in
  two or more samples (then the 0/1 stop is not dominated); (c) the pure ratchet does not lock
  (median ratio within 0.05 of the reset variant); (d) daily-rebalanced worst drawdown above 30 %
  (then the floor does not deliver the user's limit); (e) published out-of-sample evidence that
  CPPI or drawdown-floor strategies beat buy and hold of equities in return over long periods.
- **Own calculation (PROTOCOL 4.7), pre-registered:**
  - Rule G(m): at each decision bar, target exposure w* = clip(m × (E − 0.8 × P) / E, 0, 1),
    with E the account equity at the close and P its running peak; the rest earns the cash rate
    (French RF). Leverage never above 1x (PROTOCOL 4.6).
  - Variants: m ∈ {3, 5, 10}; reset rule ∈ {none (pure ratchet, "G"), one reset ("G-1")}; plus
    G5-∞ (unlimited resets with the same trigger) as a descriptive check. Primary: **G5-1**.
    Reset trigger: drawdown from P at least 15 % and a month-end close of the index above its
    10-month SMA of month-end closes; then P := E. After the single reset, the next approach to
    the floor is not reset ("waits for the user").
  - Rebalancing: US daily data, decision at close t, fill at close t+1 (one bar lag, the
    convention of runs 20261217T0300 / 20261218T0300), trade only if |w* − w| ≥ 0.05 (no-trade
    band fixed a priori); monthly data (developed, MSCI ACWI net in CZK), decision and fill at the
    month-end close, no band. Costs 10 bps per unit of exposure traded (same as the earlier runs).
  - Comparators: plain buy and hold (1x index), R2-1 (absolute 20 % stop, one R2 restart, then
    flat) computed with the same code.
  - Samples (same inputs and sha256 as runs 20261217T0300 / 20261218T0300, via that run's
    `fetch_inputs.sh`): US daily (French) 1926-07 to 2009-12 and 2010-01 to latest (hold-out
    only in the reporting sense, nothing is tuned); developed markets monthly 1990-07 onward;
    MSCI ACWI net in CZK monthly 2001 onward if the source still downloads.
  - Measures: 5- and 10-year windows starting every month: median and 10th percentile of the
    result relative to buy and hold, share of windows ≥ 1; worst drawdown from the running peak
    inside windows (and over the full sample), share of 10-year windows with a drawdown beyond
    20 % and beyond 25 %; average exposure; units traded per year; share of windows ending
    "locked" (exposure below 0.05); full-period CAGR for 2010 to latest and for 2016 to latest.
  - Czech tax: FIFO lots with the 3-year time test via `tools/backtest/cz_tax.py` (`LotBook`),
    15 %, no 100 000 CZK exemption (U-14), on the full 2010-to-latest path of G5-1 and R2-1 versus
    buy and hold (buy and hold taxed only on final sale, after the time test: zero); then
    `benchmark.py --grid` with the measured units traded as round trips and `--project` with
    pessimistic, base and optimistic gross returns derived from the window medians.
  - Success criterion: G5-1 is "better than R2-1" if its median 10-year ratio is higher in at
    least 2 of 3 samples **and** its daily-rebalanced worst drawdown from peak is at most 25 %.
    It "reconciles the limit with the return goal" only if, in addition, its median 10-year
    ratio is at least 0.90 in every sample. All variants are logged in `trials.md` before the
    results are read; they are risk rules, marked descriptive, not strategy trials.
- **Search plan:** (1) theory: Grossman and Zhou (1993), Cvitanić and Karatzas (1995) on
  drawdown constraints, Black and Perold (1992) / Black and Jones (1987) on CPPI, Estep and Kritzman
  (1988) TIPP; (2) empirical CPPI / portfolio-insurance performance: "CPPI empirical performance
  versus buy and hold", "portfolio insurance cost long run", "gap risk CPPI"; (3) drawdown control
  practice: Chekhlov, Uryasev and Zabarankin (2005), "drawdown control volatility targeting
  momentum"; (4) **opposite answer**: "CPPI outperforms buy and hold", "drawdown control improves
  risk-adjusted return out of sample", "time-varying portfolio insurance outperforms";
  (5) regulator or fund documents that describe a floor fund's realised results (for example
  ESMA or SEC material on protected / CPPI funds).
