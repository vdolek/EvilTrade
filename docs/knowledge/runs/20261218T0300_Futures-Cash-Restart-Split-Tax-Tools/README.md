# Futures cash model, restart rule R2 and split-account tax in the tools

- Run: 20261218T0300_Futures-Cash-Restart-Split-Tax-Tools
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-128 (user-approved U-21), Q-146, Q-148   Decisions: D1, D6
- Research question: Implement and unit-test in `tools/backtest/` (and, for the cash model, `tools/benchmark.py` as approved by U-21) the futures account model (exposure × (index − financing) + the cash yield IBKR Ireland actually pays, idle cash split into an EUR overnight-rate ETF per run 20261217T1200), the restart rule R2 chosen by the user (U-23), and a run-level split-account tax helper (ETF leg with the 3-year time test, futures overlay taxed yearly); how much do they change the projections of runs 20261216T0900, 20261216T1800 and 20261217T0600?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. *Futures cash model.* Implemented as gross = exposure × (index total return − financing rate −
     financing spread) + cash yield, where the cash yield follows IBKR Ireland's rule (0 % on the
     first EUR 10 000, benchmark − 0.5 % above, scaled by NAV / USD 100 000 below that NAV; no
     interest on commodities-segment margin cash) or the split design (margin + buffer at IBKR,
     rest in an EUR overnight-rate ETF at €STR + 0.085 % − 0.10 % TER). Unit tests reproduce the
     hand calculations of run 20261217T1200 (`cash_model.txt`: A 0.00 / 0.19 / 0.61 %, B10
     2.10 / 1.98 / 1.99 % at 250 000 / 500 000 / 1 000 000 CZK) within 0.02 points.
  2. *Effect on earlier projections.* Run 20261216T1800 already modelled the IBKR rule and an ETF
     variant, so its numbers move little (10-year final within ±3 %). Run 20261216T0900 (trend
     bot at 1x, gross 2 / 3.5 / 8 % with cash implicitly at the full rate) loses about 1.5 to 2.5
     points of gross a year at 250 000 CZK with all cash at IBKR and about 0.3 to 0.7 points with
     the split; its verdict (behind buy and hold) gets stronger, not weaker. Run 20261217T0600's
     overlay (gross 6.2 / 7.4 / 8.4 %, taxed in full every year as futures) **gains** from the
     split tax model: putting the 1x equity leg in an ETF held over 3 years removes roughly 0.8 to
     1.0 point a year of tax drag, so I expect its base case to move from about 6 % behind buy and
     hold after 10 years at 500 000 CZK to roughly level (−3 % to +5 %), while the IBKR cash rule
     and the margin cash the overlay needs (an ETF cannot be futures margin, run 20261217T1200)
     take back 0.2 to 0.6 points. Net: the split tax is the larger effect; D1 does not flip on the
     tools alone, but the 15:00 Q-147 test becomes less pessimistic than the all-futures tax model.
  3. *Restart rule.* The harness's R2 (unlimited restarts) reproduces run 20261217T0300's
     full-period numbers (stop counts identical, CAGR within 0.05 points, end wealth vs no stop
     within 0.01) on the same French data; small gaps can come only from bar-timing conventions,
     which the run will explain. The user's rule U-23 (R2 with **one** automatic restart, then
     flat until the user) gives a median 10-year terminal-wealth ratio vs buy and hold between R0
     and R2: about 0.70 to 0.85 in the US in-sample sample, with the worst loss from the starting
     capital bounded near 36 % plus the execution gap.
  4. *Split tax helper.* A FIFO lot book per tax kind (securities: ETF lots with the 3-year
     test, gains and losses netted within the year, a net loss ignored; "jiná věc": futures
     netted per year, a net loss ignored; no carry-forward), kept outside `benchmark.py` because
     the user approved only the cash-model structure change (U-21).
- **Why this prior:** the inputs are already verified in reviewed or complete runs (20261216T1800,
  20261217T0300, 20261217T1200, 20261217T0600, 20261215T1800); this run mostly implements them.
  The tax effect estimate is 15 % of a 6 % to 7 % equity gain, deferred and then exempt.
- **What would refute or change it:** (a) the live IBKR interest page shows a changed rule or
  rate (then the tests use the new values and say so); (b) the R2 reproduction differs by more
  than the tolerance for a reason that is not a stated convention (then one of the two
  implementations is wrong); (c) the overlay's re-projection with split tax ends clearly ahead
  of buy and hold in the pessimistic case, or still more than 5 % behind in the base case;
  (d) a source showing that a held ETF lot used alongside futures loses the 3-year exemption, or
  that futures and ETF gains are one kind.
- **Own calculation (PROTOCOL 4.7), pre-registered:**
  - No new strategy is tested. One new rule variant is registered in `trials.md` in this start
    commit: **R2-1 (U-23)**, R2 with at most one automatic restart over the whole path; a second
    stop stays flat (stands for "waits for the user"). Parameters fixed a priori (10-month SMA of
    month-end closes, 20 % stop, peak reset at restart, 10 bps per switch). Samples exactly as
    run 20261217T0300: US daily (French) 1926-07 to 2009-12 in-sample, 2010-01 onward hold-out;
    developed markets monthly 1990-07 onward; MSCI ACWI net in CZK monthly 2001 onward if the
    endpoint answers. Measures: full-period CAGR, max drawdown, stops, end wealth vs no stop,
    and median / 10th percentile of the 10-year terminal-wealth ratio vs buy and hold.
  - Reproduction (not a trial, "harness validation"): R0 and R2 through the harness on the same
    data, compared with `runs/20261217T0300.../data/restart_results.txt`.
  - Re-projection: the gross inputs of the three earlier runs recomputed per account size with
    the new cash model and today's dated rates, then `benchmark.py --project` (futures:
    `--active-small-sales-exemption 0`) and, for the overlay, the split-tax helper; grid and
    break-even in bps reported for the changed designs.
- **Search plan:** (1) live IBKR Ireland interest and margin pages (rates, tiers, commodities
  segment rule; date them); (2) ECB €STR latest; (3) ITA § 4(1)(u) and § 10(1)(b), § 10(4) on
  zakonyprolidi.cz for the tax kinds and loss rule; GFŘ / Financial Administration guidance on
  § 10 kinds; (4) futures pricing (cost of carry: futures embed the financing rate) from an
  exchange or peer-reviewed source; (5) **opposite answer:** search for evidence that IBKR pays
  interest on commodities-segment cash or accepts securities as futures margin at IBKR Ireland,
  and for any Czech source treating futures and securities gains as one kind or futures income
  as taxed only at closing (affects the mark-to-market approximation).
