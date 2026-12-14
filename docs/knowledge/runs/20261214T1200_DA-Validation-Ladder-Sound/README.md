# Devil's advocate on D6: is the validation ladder sound?

- Run: 20261214T1200_DA-Validation-Ladder-Sound
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Backtesting and data
- Questions: Q-055, Q-016   Decisions: D6 (also D1, U-10)
- Research question: Is the D6 validation ladder sound, or does it miss failure modes (look-ahead and survivorship in index backtests, an unreported trial count, demo fills unlike live, a micro test too short to catch operator failure) that would let a bad bot reach 50 000 CZK?
- Devil's advocate: yes (target: D6 "the validation ladder is sound"; positive lean)

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The **core** of D6 survives: a micro live test cannot prove an
  edge, so edge must be judged on history and scale-up must not depend on live profit. But the
  ladder as written has four concrete gaps, and I expect at least two of them to be material:
  (1) **No trial register exists.** The runs have implicitly tried on the order of 50 to 150
  variants (SMA10, TSMOM12, partial overlays at several weights, 16 rotation variants, 200-day
  bands, delays, static-mix weights, samples and currencies). With that count, the deflated
  Sharpe ratio of the overlay-versus-static-mix advantage (run 20261214T0900) is probably not
  significant, so the "evidence gate" would not be passed on return grounds; the overlay can
  pass only as an explicit risk choice. (2) **Backtest biases specific to this project**:
  survivorship of the countries in the long country samples (markets that existed and kept data
  from 1976), index-versus-investable gaps (net index, no TER/spread before ETFs existed,
  tradable close versus month-end close), and data revisions of MSCI history; I expect these to
  shift return estimates by tenths of a point, not to reverse the drawdown conclusion. I expect
  the existing backtest code to be free of a classic one-month look-ahead (to be spot-checked).
  (3) **The demo stage is of little value** for the "bot informs, user enters" design: the bot
  holds no order-capable key, demo fills are simulated, so the demo can test only the parts that
  a dry run on real data tests equally well; it should be optional, not a gate. (4) **A micro
  live test of a monthly rule with about one switch a year cannot observe operator failure in a
  few months**: the chance of seeing zero signals in 12 months is high, so the test needs
  scheduled drills (synthetic signals) to measure response time and missed-action rate.
  Expected verdict: "target survives with amendments" (not "refuted").
- Why this prior: Run 20261211T0900 built the ladder from strong statistics (minimum track record
  length, DSR, haircut Sharpe) and that part is robust arithmetic. But it was written before the
  manual "inform, user enters" design (12/0300, 13/1800) and before most backtests were run, so
  it could not count trials or know that a switch happens about once a year. Literature on
  backtest overfitting (Bailey, López de Prado, Harvey-Liu) and on survivorship in long-run
  equity data (Jorion and Goetzmann; Dimson, Marsh and Staunton) is well known.
- What would refute or change it: (a) evidence that demo or paper fills at Trading 212 match
  live fills closely enough to measure costs (would make the demo stage useful); (b) a trial
  count low enough, or an effect large enough, that the overlay advantage passes a DSR test
  (would let it pass the evidence gate on return, strengthening U-10 option c); (c) a found
  look-ahead or survivorship error large enough to reverse a D1 conclusion (would make the
  ladder unsound in practice, not just incomplete); (d) evidence that a few months of live
  operation reliably reveal operator failure (would remove the need for drills); (e) a failure
  path in which an unsound bot reaches 50 000 CZK despite all gates (would refute the target).
- Search plan:
  - Sources: Bailey and López de Prado (deflated Sharpe ratio, PBO, "Pseudo-mathematics and
    financial charlatanism"), Harvey and Liu / Harvey, Liu and Zhu (multiple testing), Jorion
    and Goetzmann (global stock markets in the twentieth century, survivorship), Dimson, Marsh
    and Staunton (survivorship and easy data bias), MSCI index methodology and history notes
    (launch dates, back-filled data), Trading 212 demo / practice account help pages and API
    documentation, ESMA or FCA guidance on algorithm testing and conformance (RTS 6), literature
    on human monitoring of rare automated alerts (vigilance decrement, alarm response, fire
    drills, automation complacency).
  - Key terms: "deflated Sharpe ratio number of trials", "backtest overfitting trial count",
    "survivorship bias global equity markets Jorion Goetzmann", "easy data bias Dimson Marsh
    Staunton", "MSCI ACWI history backfilled launch date", "Trading 212 demo account real market
    prices fills", "paper trading fills differ from live", "vigilance rare signals detection
    rate", "fire drill reliability rare event response".
  - Searches for the opposite answer: "paper trading accurately reproduces live execution",
    "survivorship bias negligible in index data", "deflated Sharpe ratio overly conservative
    criticism", "short pilot detects operational failure".
  - Own calculations in `data/`: (i) a trial register reconstructed from the runs' code and
    READMEs; (ii) DSR of the 50/50 overlay's monthly excess over the drawdown-matched static mix
    (US data, from run 20261214T0900 inputs) for several trial counts; (iii) the probability that
    a 12-month micro test sees zero, one or more overlay switches, from the switch frequency in
    earlier runs; (iv) a spot check of signal timing in the backtest code for look-ahead.
