# Final synthesis: does any design beat buy and hold, and which directions to put to the user

- Run: 20261219T1800_Final-Synthesis-Direction
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-143, Q-168, Q-031   Decisions: D1, D3, D5, D6 (U-13 a)
- Research question: Final synthesis: given all reviewed runs and today's unreviewed inputs, is there any design (any horizon, 250 000 to 1 000 000 CZK, leverage only with the user's OK) that beats buy and hold in return after costs and Czech tax; which low-correlation complements are worth reporting; and which two or three directions, with return-over-time numbers per account size, should be put to the user?
- Devil's advocate: no

## Pre-registration

Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** No design found in ten days of research beats VWCE buy and
  hold in return, in the base case, after costs and Czech tax (no 100 000 CZK exemption), at
  250 000, 500 000 or 1 000 000 CZK. The closest misses are (a) a long-only European small/mid
  cap momentum book (base about buy and hold minus 1 to 2 points a year) and (b) equity 1x plus a
  futures trend overlay (break-even not reached; not buildable granularly below about 1 000 000
  CZK). The only low-correlation complement worth reporting is trend following / managed futures
  (as a UCITS fund or ETF, not a self-run book), with a return below the benchmark. The
  directions to put to the user will be: (A) end the active research and keep his own buy and
  hold (optionally a passive momentum-factor tilt, no bot); (B) a small learning bot built on the
  broker-independent thin slice, one pre-registered rule, paper or micro live, honestly
  benchmarked and expected to lose to buy and hold by about 1 to 2 points a year on the capital
  it uses; (C) a capped experiment with the closest miss (European mid-cap momentum) on a
  limited share of the account, with fixed kill rules. Recommended: A, with B as the option if
  he values the engineering and the cost data. The 20 % stop belongs on active capital only, not
  on an ETF core.
- **Why this prior:** D1 has leaned "no active bot beats buy and hold" (medium) since
  2026-12-15 and survived devil's-advocate runs in both directions (2026-12-16, 2026-12-17,
  2026-12-18, and today's 06:00 run, unreviewed); today's honest DSR run (unreviewed) finds no
  candidate above DSR 0.74; the base-rate evidence (retail day traders, active funds, factor
  decay after publication) points the same way.
- **What would refute or change it:** (1) any reviewed or today's run reporting a base-case
  net result ahead of buy and hold at a standard size that I missed or misread; (2) recent
  (2023 to 2026) peer-reviewed or regulator evidence that a strategy accessible to an EU retail
  client beats a broad equity index net of costs out of sample; (3) a recomputation with
  `benchmark.py` showing a break-even below the base gross return of a candidate; (4) evidence
  that the managed-futures complement has no diversification value after fees (it would be
  dropped from the list of complements). If (1) to (3) happen, the synthesis names that design as
  direction C with its confidence instead of the momentum book.
- **Search plan:** mostly reading: INDEX.md, DECISIONS.md, BENCHMARK.md, the runs of
  2026-12-15 to 2026-12-18 that carry D1, and today's five runs (unreviewed). Re-open the
  primary and peer-reviewed sources behind the three claims that matter most (base rate that
  active management and retail trading lose to the index; post-publication decay of anomalies;
  Czech tax rule that makes yearly-taxed active accounts trail a 3-year-held ETF), plus the
  IBKR price list and the honest-DSR source. Searches for the opposite answer: "retail
  algorithmic trading outperforms index net of costs", "momentum strategy outperformance after
  2020 net of transaction costs Europe", "managed futures fund performance after fees 2022 2025
  diversification" (to check the complement), and "active funds outperform index 2025 SPIVA
  Europe" for the latest scorecard. Recompute the grid, break-evens and `--project` numbers for
  the directions with `tools/benchmark.py`.
