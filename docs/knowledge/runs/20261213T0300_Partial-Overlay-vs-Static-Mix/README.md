# Partial overlay versus static mix: cheapest way to cut the drawdown

- Run: 20261213T0300_Partial-Overlay-vs-Static-Mix
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-070, Q-031   Decisions: D1, D7
- Research question: On the global index in CZK (MSCI ACWI, 2000 to 2026, rolling after-tax windows), which way of cutting the maximum drawdown costs the least return: a full 10-month SMA or 12-month momentum overlay, a 50/50 partial overlay, or a static lower equity share with the rest in CZK money-market or short bonds?
- Devil's advocate: no
- Plan: today's plan row for 03:00 ([20261213T0000_Daily-Plan](../20261213T0000_Daily-Plan/README.md)).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: **No single variant dominates; the answer depends on what
  "drawdown" means.** (1) Over the full 2000 to 2026 sample the full overlay is not dominated:
  it has both a higher return and a far smaller worst drawdown (about 17 % against about 64 %)
  than any static mix, because a static mix needs roughly 30 % equity to bring the worst
  drawdown near 20 %, which would cost about 2 points a year or more in return. (2) In the
  post-2009 period and in typical 3- to 10-year windows the ranking flips: a static 70/30 or
  60/40 mix (equity / CZK money market) gives a smaller drawdown in **every** decline
  (2011, 2018, 2020, 2022), with a predictable cost of roughly (1 − equity share) × (equity
  return − cash rate), about 2 to 4 points a year for 60/40 after 2009, similar to the full
  overlay's 3 to 4 points, while the overlay's drawdown was no smaller than buy and hold's
  after 2009. (3) A 50/50 partial overlay sits in between: it roughly halves both the overlay's
  return gap and its tail benefit, worst drawdown about 35 % to 40 %. (4) Matched on the worst
  drawdown the user was offered (about 20 % to 45 %), a 50/50 partial overlay or a 60/40 to 70/30
  static mix reach it; the cheapest in the median rolling window will be the static mix with
  the highest equity share that meets the target, i.e. about 70/30 to 80/20, costing about 1 to
  2 points a year. (5) Tax: a static mix rebalanced yearly sells only a small slice, so at 50 000
  to 100 000 CZK it stays well below the 100 000 CZK gross-proceeds limit and keeps the 3-year
  exemption for most of the holding; the full overlay sells everything at each exit and at
  100 000 CZK can break the limit. This favours the static mix and the partial overlay for D7.
- Why this prior: run 20261212T1500 (reviewed) found the overlay's full-sample gain comes only
  from 2000 to 2009 and that its post-2009 drawdown was no smaller than buy and hold's at month
  end; a static mix lowers exposure in every month by construction, so its drawdown cut is
  mechanical and not episodic. Basic portfolio arithmetic: drawdown and return both scale
  roughly linearly with the equity share. Practitioner and academic comparisons of trend
  following against 60/40 (for example Clare et al.; Faber) report that trend rules achieve
  bond-like drawdowns with equity-like returns over long samples dominated by 2000 to 2009.
- What would refute or change it: (a) the full overlay also dominates in rolling 3- to
  10-year after-tax windows (higher median end value and lower median drawdown than a
  drawdown-matched static mix): then U-9 stays as asked and the static mix is no alternative;
  (b) a static mix dominates over the full sample too (higher return at the same worst
  drawdown): then the overlay is the wrong tool; (c) the CZK money-market rate was so low
  (2009 to 2021) that static mixes cost far more than the formula suggests, or the CZK cash
  leg's currency effect (no exposure to koruna appreciation) cuts drawdown much more than
  expected; (d) peer-reviewed evidence that drawdown-matched static allocations beat trend
  timing (or vice versa) out of sample.
- Search plan:
  - Data (primary, reuse run 20261212T1500 `fetch_data.sh`): MSCI ACWI net in EUR (month end),
    ECB CZK/EUR, Eurostat CZ 1-month money-market rate; if reachable, a Czech government bond
    yield series (Eurostat or ČNB) for a short-bond variant, otherwise money market only and a
    stated deviation.
  - Calculations in `data/`: extend the rolling after-tax simulation to static mixes 80/20,
    70/30, 60/40, 50/50 (yearly and threshold rebalancing), 50/50 partial overlay (half
    SMA10 / TSMOM12, half buy and hold), full overlay, buy and hold; full period, post-2009,
    and rolling 3-, 5-, 10-year windows at 2 000, 50 000 and 100 000 CZK; Czech tax per lot
    (3-year test, 100 000 CZK gross proceeds); record the trial count. Then `benchmark.py
    --grid` and `--project` for the best two variants.
  - Literature (peer-reviewed first): trend following versus static stock/bond allocation,
    drawdown-matched or risk-matched comparisons (key terms: "trend following" "60/40"
    drawdown; "moving average" timing versus "static allocation" risk-adjusted; "market timing
    sin a little"; "tactical asset allocation" versus "strategic" out-of-sample;
    "volatility-matched" comparison trend following).
  - Opposite-answer searches: "trend following beats 60/40 risk-matched out of sample" (for
    the overlay) and "static allocation dominates market timing drawdown-matched" / "trend
    following worse than balanced portfolio after 2009" (against it).
