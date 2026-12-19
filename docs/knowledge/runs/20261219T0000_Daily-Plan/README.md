# Daily plan 2026-12-19

- Run: 20261219T0000_Daily-Plan
- Status: reviewed
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261218T2100_Daily-Review](../20261218T2100_Daily-Review/README.md) exists
  (`Status: complete`, commit 207b93a, pushed 21:22 Prague). It was cut off once by an API error
  before its first commit and restarted at 21:11; it then completed the whole review.
- All six runs planned for 2026-12-18 exist and are `reviewed` (start commits 03:03 to 18:04).
  None is missing, `failed`, stuck `in progress` or `needs rework`; the review found no `run/*`
  branch. Nothing to carry over.
- No user answer arrived after the review. Standing state: U-19 (stop form chosen by the research),
  U-23 (b) (one automatic restart), U-21 and U-22 approved.

## Rationale

State after the 2026-12-18 review: D1 leans "no active bot beats buy and hold for this user"
(medium), unchanged since 2026-12-15. The last open lead that could flip it (Q-147, equity plus a
trend overlay) was closed yesterday: it beats buy and hold in no buildable form. Four of the five
end-of-research criteria are met; the only open P1 is **Q-143, the final synthesis**, which no
longer waits on research. P1 + P2 is falling (15 after the review).

Today is therefore built as the **last research day before the synthesis**: five slots supply the
inputs the synthesis still lacks, and 18:00 writes it, so that the 2026-12-19 review can judge it
and the Sunday checkpoint (2026-12-20) can put a clear direction to the user (U-13 a).

1. 03:00 decides which stop form (absolute, relative to buy and hold, both, or none for an
   ETF-based core) the synthesis proposes (Q-168, Q-145; U-19 lets the research choose);
2. 06:00 is the devil's-advocate run against D1 (negative lean): the strongest case that the best
   remaining candidate, a long-only European small-cap momentum book, beats buy and hold after
   **measured** spreads and Czech tax (Q-170, Q-171);
3. 09:00 covers Infrastructure (due today under the 3-day rule) with an option-agnostic question
   that the synthesis needs: build the operational core on a paper account now or defer (Q-141);
4. 12:00 makes the deflated Sharpe ratio honest before the synthesis quotes it (Q-137): the trial
   register now holds about 53 trials of mixed frequency and length;
5. 15:00 tests the alternative to the 0/1 stop that could remove the tension found yesterday
   (stop with one restart left buy and hold at about 5.3 % a year from 2016 against 12.1 %):
   graduated drawdown control (Q-144);
6. 18:00 writes the final synthesis (Q-143), reading 03:00 to 15:00 as unreviewed input.

Slots run in separate sessions; each later slot reads the `complete` (unreviewed) output of the
earlier ones and marks what it takes as unreviewed (PROTOCOL 6.2). If an earlier slot failed, the
later one proceeds without it and says so; 18:00 must not wait for any slot.

**Coverage (INDEX.md, last covered):** Infrastructure was last covered on 2026-12-16 and must be
covered today (09:00). Markets and products (last 2026-12-17) is due by 2026-12-20 and Risk
management (last 2026-12-17) would also have been due by then; it gets two slots today. Today:
Risk management 2 (03:00, 15:00), Strategies 2 (06:00, 18:00; the maximum), Infrastructure 1,
Backtesting and data 1. Platforms and fees and CZ regulation and taxes (both 2026-12-18) rest.
**Markets and products gets no slot today and is due tomorrow** (for example Q-154 or Q-169 if the
synthesis keeps futures, or Q-043 otherwise; flagged for the next plan).

**Devil's advocate direction:** 2026-12-18 attacked a positive lean (equity plus trend overlay; it
formally survived, weakened, and beats buy and hold in no buildable form). Today attacks the
**negative** lean of D1: "no active bot beats buy and hold in return for this user". It is the
right target on the day of the synthesis: the synthesis will state D1 as its main answer, so the
best remaining candidate must get its strongest fair test first. The candidate is the European
small-cap momentum book (paper hold-out +3.7 points a year, DSR 0.36, break-even 9.6 % to 11.1 %
gross, run 20261218T1800), because it is the only lead with a positive out-of-sample paper result
that was not yet tested against measured trading costs. Intraday leads (Q-106, Q-107) stay
blocked on inaccessible full text and paid data and were steelmanned on 2026-12-15.

**Value of information, in short:** 03:00 and 15:00 decide which risk rule the synthesis can
propose without destroying the return goal (they change D6 and, through the stop drag, whether any
equity-like bot can meet the user's limits at all); 06:00 is the only slot that can flip D1;
09:00 changes the validation path in D6 and the cost of option U-16 (b), not D1; 12:00 can lower
the confidence of every "best candidate" number the synthesis quotes; 18:00 changes D1, D3 and D6
from tentative towards decided and frames the direction question for the user.

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261219T0300_Stop-Form-Absolute-vs-Relative` | Risk management | Q-168, Q-145, Q-018 / D6, D1 (U-19, U-23) | Which live stop form (absolute 20 % from peak with one restart, a calibrated stop relative to buy and hold, both, or no automatic stop for an ETF-based core) best fits the user's rules and return goal, and at what calibrated threshold does a relative kill rule stop a strategy with a true 1 to 2 point edge in at most 10 % of 10-year windows? | no |
| 06:00 | `20261219T0600_DA-Small-Cap-Momentum-Beats-BH` | Strategies | Q-170, Q-171 / D1, D3, D5 | Devil's advocate (negative lean of D1): does a long-only book of 20 to 40 European small and mid cap momentum names, rebalanced monthly or quarterly at IBKR, beat VWCE buy and hold in return at 250 000 to 1 000 000 CZK after **measured** quoted spreads, commissions, FX and Czech tax (no 100 000 CZK exemption)? | **yes** (target: D1 "no active bot beats buy and hold") |
| 09:00 | `20261219T0900_Bot-Operational-Core-Build-or-Defer` | Infrastructure | Q-141, Q-140 / D6, D4 | Should the operational core of a bot (target-position order logic, own notional cap, stops with global cancel, reconcile-before-trade, daily statement check, alerts) be built and tested on an IBKR paper or Trading 212 demo account now, before any strategy passes the historical gate, and what is the minimal design that serves every remaining outcome (learning bot, paper tests of candidates, monitoring of the user's buy and hold)? | no |
| 12:00 | `20261219T1200_Honest-DSR-Trial-Variance` | Backtesting and data | Q-137, Q-117 / D6, D1 | With the variance of the registered trials' Sharpe ratios (normalised to one frequency and sample length) instead of the null V = 1/T, what deflated Sharpe ratio do the best surviving candidates in `trials.md` really have, and what should `trials.md` record so the number is reproducible? | no |
| 15:00 | `20261219T1500_Graduated-Drawdown-Control` | Risk management | Q-144, Q-168 / D6, D1 | Does graduated drawdown control, exposure = min(1, m × (equity − 0.8 × peak) / equity) with m fixed in advance, keep more of buy and hold's 10-year result than the 0/1 stop with one restart (R2-1) while keeping the loss near 20 %, on long US and world-index samples with costs and Czech tax? | no |
| 18:00 | `20261219T1800_Final-Synthesis-Direction` | Strategies | Q-143, Q-168, Q-031 / D1, D3, D5, D6 (U-13 a) | Final synthesis: given all reviewed runs and today's unreviewed inputs, is there any design (any horizon, 250 000 to 1 000 000 CZK, leverage only with the user's OK) that beats buy and hold in return after costs and Czech tax; which low-correlation complements are worth reporting; and which two or three directions, with return-over-time numbers per account size, should be put to the user? | no |

## Slot notes

### 03:00 Stop form, absolute versus relative (Risk management)

What is new: run 20261217T0300 measured the restart rule and showed a flat 20 % relative stop kills
a 10-month-average rule in 79 % to 98 % of 10-year windows; run 20261218T1500 found the absolute
stop with one restart leaves an ETF-like account flat from 2016. Nobody has yet calibrated the
relative rule or compared the forms on equal terms.

- Calibrate a relative kill rule in tracking-error units: threshold and horizon such that a
  strategy with a true edge of 1 and 2 points a year is killed in at most 10 % of 10-year windows,
  and a zero-edge strategy is killed in how many?
- Compare absolute (R2-1), relative (calibrated), both, and none for an ETF core: loss in the
  worst windows, 10-year result relative to buy and hold, number of user interventions.
- Does the user's 20 % limit make sense for an account whose core is the benchmark itself?
  Propose the form for the synthesis, with a question for the user if it changes U-19 or U-23.
- Sources: peer-reviewed work on stop-loss rules and drawdown control (Kaminski and Lo, Grossman
  and Zhou, Chekhlov et al.), manager-evaluation literature on tracking-error kill rules, own
  simulation with `tools/backtest/` (pre-registered, logged in `trials.md`).

### 06:00 Devil's advocate: small-cap momentum beats buy and hold (Strategies)

What is new: run 20261218T1800 found a paper hold-out of +3.7 points a year (DSR 0.36) and a
break-even of 9.6 % to 11.1 % gross, but had no measured spreads for small and mid caps (Q-171).
This run supplies the costs and tries hardest to make the candidate win.

- Measured quoted and effective spreads for European small and mid caps by size band (Euronext
  market-quality reports, Deutsche Börse Xetra Liquidity Measure, ESMA statistics), and IBKR
  commissions for 20 to 40 names on several exchanges, with FX.
- Post-publication and out-of-sample evidence for momentum in European small caps net of costs
  (peer-reviewed; at least one search for the opposite answer, e.g. momentum crashes and
  small-cap momentum decay).
- Net result at 250 000, 500 000 and 1 000 000 CZK with Czech tax (no exemption for a book that
  turns over yearly), `benchmark.py --grid` and `--project` with pessimistic, base and optimistic
  rows. Verdict stated against the pre-registered criterion: the target (D1) survives unless the
  base case beats buy and hold at the recommended size.
- Sources: peer-reviewed momentum literature, exchange and regulator liquidity statistics,
  IBKR price list, Ken French European factors (licence: do not redistribute), own calculation.

### 09:00 Operational core: build now or defer (Infrastructure)

What is new: run 20261216T1500 listed the operational requirements at IBKR; nobody has decided
whether to build them before a strategy passes, nor designed a core that also serves the "learning
bot" (U-16 b) or plain monitoring. Kept option-agnostic so it is worth a slot while D1 leans no.

- Which components are strategy-independent and which depend on the strategy; what can be tested
  on the IBKR paper account and the Trading 212 demo (fill realism, margin, market data limits)?
- Minimal architecture and test plan (unit tests against a simulated broker, paper soak test,
  kill-switch drill), and the effort in person-days, against the value of the information it
  gives (measured costs, operator behaviour).
- Recommendation: build now, build a thin slice, or defer; what the 2026-12-20 checkpoint should
  ask the user.
- Sources: IBKR API and paper-account documentation, Trading 212 API documentation, engineering
  guidance on trading-system controls (ESMA algorithmic-trading guidelines, MiFID II RTS 6 as a
  reference for good practice), runs 20261216T1500 and 20261214T1500.

### 12:00 Honest deflated Sharpe ratio (Backtesting and data)

What is new: Q-137 was raised on 2026-12-16 and never scheduled; the register has grown to about
53 trials of mixed monthly and daily frequency, and the synthesis will quote DSR values.

- The Bailey and López de Prado DSR with the empirical variance of trial Sharpe ratios: how to
  normalise trials of different frequency and length; effective number of independent trials
  (clustering of correlated trials).
- Recompute the DSR for the best surviving candidates (overlay hold-out, small-cap momentum,
  half overlay) and say whether any conclusion changes.
- Propose the extra columns for `trials.md` (frequency, T, per-period Sharpe, skew, kurtosis) and
  add a small script to `tools/backtest/` if useful (append-only rule for existing rows).
- Sources: Bailey and López de Prado (2014), Harvey and Liu, López de Prado on clustering of
  trials; the repository's `trials.md` and run data.

### 15:00 Graduated drawdown control (Risk management)

What is new: Q-144 was raised by run 20261217T0300 and never tested; yesterday's result (stop with
one restart left buy and hold flat from 2016) makes it the main candidate to reconcile the user's
20 % limit with the return goal.

- Pre-register m (for example 2, 3, 5), the floor 0.8 × peak, monthly or daily rebalancing, and
  the samples (US long history, world index in CZK since 2000) with an in-sample / hold-out split.
- Compare with R2-1 and plain buy and hold: worst loss, 10-year result, time out of the market,
  turnover and Czech tax (the 3-year exemption is lost on sold lots).
- Does a ratcheting floor (the peak never resets) lock the account near cash after a long bear
  market, as the theory warns, and what reset rule would avoid that?
- Sources: Grossman and Zhou (1993), Cvitanić and Karatzas, CPPI and TIPP literature, Chekhlov et
  al. on conditional drawdown; own backtest with `tools/backtest/`, logged in `trials.md`.

### 18:00 Final synthesis and direction (Strategies)

What is new: Q-143 is the last open P1; every lead it waited for is now closed or scheduled today.
This is a writing and judgement task, not new primary research; it may re-open key sources to
confirm the numbers it relies on.

- One answer to the user's question of 2026-12-15: is there any design that beats buy and hold in
  return after costs and Czech tax at 250 000 to 1 000 000 CZK, with the Return-over-time table
  per account size and the confidence of each row?
- Low-correlation complements worth reporting separately (PROTOCOL 4.6), and the stop form for
  each design (from 03:00 and 15:00).
- Two or three concrete directions for the user (for example end the active research and keep
  his own buy and hold; a small learning bot with a pre-registered rule and honest benchmark; a
  specific candidate if 06:00 changes D1), each with cost, effort and what it would take to change
  the answer. Draft the question for the Sunday checkpoint.
- Sources: all reviewed runs, INDEX.md, DECISIONS.md, BENCHMARK.md; today's runs marked
  unreviewed.

## Questions for the user

- None from planning. For the review and the Sunday checkpoint (2026-12-20): once the synthesis is
  written, the review of 2026-12-18 suggested three research slots a day (or ending the research
  phase) until the user decides the direction; the checkpoint should ask this explicitly.
