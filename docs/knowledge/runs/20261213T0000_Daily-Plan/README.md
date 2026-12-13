# Daily plan 2026-12-13

- Run: 20261213T0000_Daily-Plan
- Status: reviewed
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261212T2100_Daily-Review](../20261212T2100_Daily-Review/README.md)
  exists and is `complete`.
- All six research runs planned for 2026-12-12 exist and are `reviewed`. None is missing,
  `failed`, stuck `in progress` or `needs rework`, so no topic is carried over and no rerun
  slot is needed. No `run/*` branches on origin (checked 2026-12-13 00:06 Prague).
- State of the decisions: D1 to D7 are all `tentative`. D1, D3 and D4 have survived a
  devil's-advocate run; D2, D5, D6 and D7 have not (end-of-research criterion 2). Open P1:
  Q-070 only, scheduled today. Open user questions: U-8 (Trading 212 support question) and
  U-9 (does U-6 still hold at an overlay cost of about 1 to 3 points a year?).
- Today is Sunday: the 21:00 review writes the weekly checkpoint (PROTOCOL 8). Today's slots
  are chosen so that the checkpoint can report on the open P1, on one more leading option
  facing a devil's-advocate run (D5), and on the evidence the user needs for U-9.

## Rationale

The review's suggestions are followed in order of value of information.

- **D1 / U-9 is the decision that matters most right now.** The passive default is stable;
  the only open question is what, if anything, the "bot" does on top of it. The user wants a
  smaller drawdown (U-6) but the full trend overlay costs more than assumed. Three slots feed
  this: the cheaper ways to cut drawdown (Q-070, 03:00), whether a rule is worth paying for
  at all because it stops the investor's own mistakes (Q-052 and Q-034, 12:00), and what the
  low-risk part of a static mix would actually be held in, and in which currency (Q-030,
  15:00).
- **Devil's advocate, negative direction** (06:00): yesterday's target was a positive lean
  (D4 "Trading 212 works as the home"; it survived). Today the target is a negative lean:
  D5 and D1 "no strategy type has a reachable net-of-cost edge for a long-only retail
  account". Earlier runs tested single-index timing rules, factor, ML and LLM signals; they
  did not test long-only rotation across several ETFs (regions or asset classes), which is
  the strongest remaining candidate a retail account can trade. D5 has never faced a
  devil's-advocate run, so this also serves end-of-research criterion 2.
- **D7 (tax)**: Q-066 decides whether a test holding that is entirely fractional keeps the
  3-year and 100 000 CZK exemptions; it can change the D4 advice (fractional at Trading 212
  versus whole units) and the tax model in BENCHMARK.md.
- **D4 / D6 (design "bot informs, user enters")**: Q-062 measures what the manual step costs.
  It is the only design that is clearly allowed at Trading 212, so its cost and safeguards
  decide between Trading 212 and full automation at IBKR for any rule-based variant.

**Pillars today**: Strategies 2 (03:00, 06:00), CZ regulation and taxes 1, Risk management 1,
Markets and products 1, Infrastructure 1. 3-day rule (window 2026-12-11 to 2026-12-13):
every pillar is covered. Markets and products and Risk management were last covered on
2026-12-11 and would otherwise have fallen out of the 2026-12-12 to 2026-12-14 window.
Platforms and fees and Backtesting and data were covered on 2026-12-12 and are due by
2026-12-14 at the latest (tomorrow's plan).

**Deliberately not scheduled** (value of information):
- Q-013 (opening-range breakout) and other intraday or swing detail: D3 rules out intraday at
  medium confidence; it remains the candidate target of a positive-direction devil's-advocate
  day aimed at D3 (not today, the direction is negative).
- Q-064 (eToro), Q-057 and Q-068 (Trading 212 demo API and key permissions): Platforms and
  fees had 5 of the last 13 runs; the leading D4 path needs no full automation at about one
  trade a year. Q-068 is the best candidate for tomorrow's Platforms slot.
- Q-072 (closing price in free Xetra files) and Q-071 (daily-checked rule): detail on the full
  overlay while U-9 is open and Q-070 may replace the full overlay. Q-072 is tomorrow's best
  Backtesting candidate if the overlay survives.
- Q-018 (position sizing): for a long-only ETF with no leverage, sizing reduces to the equity
  share, which Q-070 covers today.
- Q-019, Q-037 (crypto), Q-021 (business reclassification): branches D2 and D3 make unlikely;
  at 12 or fewer round trips a year reclassification risk is remote.

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261213T0300_Partial-Overlay-vs-Static-Mix` | Strategies | Q-070, Q-031 / D1, D7 | On the global index in CZK (MSCI ACWI, 2000 to 2026, rolling after-tax windows), which way of cutting the maximum drawdown costs the least return: a full 10-month SMA or 12-month momentum overlay, a 50/50 partial overlay, or a static lower equity share with the rest in CZK money-market or short bonds? | no |
| 06:00 | `20261213T0600_DA-Long-Only-ETF-Rotation-Edge` | Strategies | Q-012, Q-053, Q-031 / D5, D1 | Is there credible post-publication, net-of-cost evidence that a long-only, low-turnover rotation across a few UCITS ETFs (regional or asset-class relative momentum, dual momentum, GTAA-style rules) beats a buy-and-hold global ETF for a retail account? | yes (negative direction; target: D5 and D1 "no strategy type has a reachable net-of-cost edge for a long-only retail account") |
| 09:00 | `20261213T0900_Fractional-ETF-Holdings-CZ-Tax` | CZ regulation and taxes | Q-066, Q-060 / D7, D4 | Do fractional ETF holdings (Trading 212 beneficial interest held on trust; Revolut and IBKR fractions) count as "cenný papír" for the 100 000 CZK gross-proceeds and 3-year exemptions in § 4(1) of the Czech Income Tax Act, and how is a forced sale of fractions treated? | no |
| 12:00 | `20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking` | Risk management | Q-052, Q-034 / D1, D6 | How large is the behaviour gap of retail investors who hold index funds or ETFs at low frequency, and is there evidence that a pre-committed rule (automatic de-risking, savings plan, default) reduces it by more than the 1 to 3 points a year a trend overlay costs? | no |
| 15:00 | `20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX` | Markets and products | Q-030, Q-045 / D2, D1 | For a CZK-based investor at Trading 212, which instruments can hold the low-risk part of a static or partial mix (CZK money-market or short bond UCITS, EUR money-market, cash interest), and does currency hedging (CZK- or EUR-hedged world ETF) lower risk at an acceptable cost compared with unhedged VWCE? | no |
| 18:00 | `20261213T1800_Manual-Entry-Delay-Cost-And-Safeguards` | Infrastructure | Q-062, Q-071 / D4, D6 | In the "bot informs, user enters" design, how much does a delay of 1 to 5 trading days between a month-end signal and the manual order cost a 10-month SMA or 12-month momentum overlay on the global index, and which safeguards (reminders, missed-signal rule, reconciliation) does the manual step need? | no |

## Slot notes

### 03:00 Partial overlay versus static mix (Q-070, P1)

- Value of information: decides what the optional part of D1 is. If a static lower equity
  share or a 50/50 partial overlay gets most of the drawdown cut at a clearly lower cost than
  the full overlay, the D1 "bot" becomes a rebalancing rule (or nothing beyond AutoInvest), and
  U-9 gets a concrete alternative. If the full overlay is not dominated, U-9 stays as asked.
- Sub-questions: (1) return, volatility, maximum drawdown and worst 1-, 3- and 10-year
  windows after Czech tax for full overlay, 50/50 overlay, and static 80/20, 70/30, 60/40
  (equity / CZK money-market or short bonds); (2) which mix matches the drawdown the user
  was offered in U-6 (about -20 % to -45 %) at the lowest cost; (3) tax: each overlay exit at
  50 000 to 100 000 CZK sells most of the account, so does the 100 000 CZK gross-proceeds
  limit (D7) break, and does a partial overlay or yearly rebalancing keep it intact?
  (4) `--project` rows for the best two variants.
- Sources: run 20261212T1500's data and scripts (reuse, state differences), MSCI index data,
  CNB or Eurostat CZK money-market rates (PRIBOR) and Czech government bond yields, ECB FX;
  peer-reviewed work on static allocation versus trend timing (for example drawdown-matched
  comparisons).
- What is new against run 20261212T1500: that run compared only full overlays with buy and
  hold; static mixes and partial overlays were not tested.

### 06:00 Devil's advocate: long-only ETF rotation (negative direction)

- Target: the D5 / D1 lean that no strategy type has a reachable edge. The run looks for the
  strongest credible evidence that some rotation rule does beat the benchmark after costs,
  and says clearly whether the lean survives.
- Sub-questions: (1) peer-reviewed or well-replicated evidence for cross-sectional momentum
  across country or regional equity indices and across asset classes (for example
  Asness, Moskowitz and Pedersen 2013 "Value and Momentum Everywhere"; Faber's GTAA; Antonacci
  dual momentum), and its performance after publication; (2) turnover and costs for 3 to 6
  UCITS ETFs at 2 000 to 50 000 CZK at Trading 212 (FX, spread) and the tax effect (no 3-year
  exemption); (3) multiple-testing haircut: how many variants exist and what a deflated
  Sharpe ratio leaves; (4) if a candidate survives, its return-over-time range for
  `--project`.
- Sources: journals (Journal of Finance, JFE, Journal of Portfolio Management, Financial
  Analysts Journal), SSRN/NBER working papers, replication studies (for example Hou, Xue and
  Zhang; Jensen, Kelly and Pedersen), at least one search for the opposite answer (failed
  replications, post-2010 performance of GTAA and dual momentum).
- What is new: Q-012 was parked on single-stock cross-sectional evidence (run 20261211T0600);
  run 20261211T0300 covered single-index timing. Long-only multi-ETF rotation has not been
  examined.

### 09:00 Fractional ETF holdings and Czech tax (Q-066)

- Value of information: if fractions are not "cenný papír", the test account (likely entirely
  fractional) and any Trading 212 holding below one unit lose both exemptions; D4 would then
  prefer whole units (VWCE costs well over 2 000 CZK per unit) or a broker that holds whole
  shares, and BENCHMARK.md's tax model for small accounts would change.
- Sub-questions: (1) the legal form of fractional holdings at Trading 212 (beneficial
  interest on trust, client agreement and help centre), Revolut and IBKR; (2) what the Czech
  Income Tax Act and Act 256/2004 Coll. (ZPKT, definition of investment instruments) and
  civil code say about "cenný papír" and co-ownership shares in a security; (3) any guidance
  of the Financial Administration (GFŘ information, KV KDP coordination committee minutes) or
  case law (NSS) on fractional or nominee holdings; (4) tax treatment of a forced sale of
  fractions on transfer or closure (Q-060). Verify the exact paragraph letters of the
  exemptions in the consolidated text for tax year 2026 (the plan cites them only from the
  backlog).
- Sources: zakonyprolidi.cz (ZDP, ZPKT, OZ), financnisprava.gov.cz, KDP coordination committee
  minutes, NSS decisions, broker terms. Professional Czech tax journals only as secondary.

### 12:00 Behaviour gap and rule-based de-risking (Q-052, Q-034)

- Value of information: the strongest argument for paying 1 to 3 points a year for an overlay
  is that it keeps the investor from selling in a crash. If the measured behaviour gap of
  low-frequency ETF holders is small, or rules do not reduce it, the overlay is hard to
  justify and D1 moves to plain buy and hold with a savings plan; if it is large and rules
  demonstrably reduce it, U-9 gets an argument for "yes".
- Sub-questions: (1) size of the investor return gap (dollar-weighted versus time-weighted)
  for index funds and ETFs, by holding frequency, with methodological critiques of the
  measure; (2) evidence that automatic plans, defaults or pre-commitment reduce panic selling
  (for example 2008, 2020); (3) whether de-risking rules themselves induce harmful overrides.
- Sources: peer-reviewed behavioural finance (for example Barber and Odean; Dichev 2007 on
  dollar-weighted returns; studies of 401(k) defaults and 2020 trading), regulator
  statistics (ESMA, FCA, SEC investor studies), Morningstar "Mind the Gap" only as secondary
  with its critiques, and at least one search for the view that the gap is a measurement
  artefact.

### 15:00 Low-risk sleeve and currency choice for a CZK investor (Q-030, Q-045)

- Value of information: Q-070 assumes a low-risk sleeve; if no cheap CZK money-market or short
  bond UCITS is available at Trading 212 (or it adds FX costs or a second broker), the static
  mix is more expensive than modelled. Currency hedging may cut volatility in CZK more
  cheaply than a trend rule. Answers change D2 (which instruments) and the D1 alternatives.
- Sub-questions: (1) which CZK or EUR money-market, short government bond or cash-interest
  options a Czech resident can hold at Trading 212 (official instrument list, KID, TER),
  and the CZK alternatives outside it (Czech bank savings, CZK money-market funds) with their
  costs and tax; (2) are CZK-hedged or EUR-hedged world equity UCITS ETFs available, with
  TER and hedging cost (interest differential); (3) historical effect of EUR/CZK and USD/CZK
  moves on the volatility and drawdown of an unhedged world ETF for a CZK investor;
  (4) cheapest all-world alternative to VWCE from its official KID (Q-045).
- Sources: Trading 212 instrument pages and help centre, fund KIDs and factsheets (issuer
  sites), CNB exchange-rate series, peer-reviewed work on currency hedging of foreign equity
  (for example Campbell, Serfaty-de Medeiros and Viceira 2010).

### 18:00 Manual-entry delay and safeguards (Q-062, Q-071)

- Value of information: "bot informs, user enters" is the only design clearly allowed at
  Trading 212 (run 20261212T0300). If a few days of delay cost a material share of the
  overlay's benefit, or missed signals are frequent, rule-based variants belong at IBKR with
  full automation (from about 50 000 CZK), and D4 changes for them. If the cost is small, D4
  stays.
- Sub-questions: (1) backtest of signal-to-order delays of 0, 1, 3 and 5 trading days for the
  10-month SMA and 12-month momentum rules on the global index in CZK (daily data needed,
  state the source and its licence); (2) whether a daily-checked rule changes the picture
  (Q-071), net of extra switches; (3) safeguards: reminder and escalation, a missed-signal
  rule fixed in advance, reconciliation of intended and actual position, records for tax;
  evidence on human compliance with pre-committed signals.
- Sources: runs 20261212T1200, 20261212T1500 and 20261212T1800 (reuse data paths), free daily
  index or ETF data with compatible licences, peer-reviewed work on execution delay in trend
  rules and on implementation shortfall; operations literature on alert fatigue as secondary.
- If Q-070 (03:00) finds that a static mix dominates, the run still reports the delay cost
  but should say that it matters only if an overlay is kept.

## Questions for the user

None from planning. U-8 and U-9 remain open in DECISIONS.md.

## Inbox lines added

- 2026-12-13 | 20261213T0000_Daily-Plan | CZ regulation and taxes | D7 | P2 | Devil's advocate
  on D7 (never challenged): could the leading tax set-up fail for this user, for example a
  2027 amendment of the § 4(1) exemptions, per-lot identification rules for ETF lots bought by
  a monthly savings plan, or the 100 000 CZK gross-proceeds limit counted across all brokers
  and including crypto? Needed for end-of-research criterion 2.
