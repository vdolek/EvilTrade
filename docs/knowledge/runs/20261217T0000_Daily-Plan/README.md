# Daily plan 2026-12-17

- Run: 20261217T0000_Daily-Plan
- Status: complete
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261216T2100_Daily-Review](../20261216T2100_Daily-Review/README.md) exists
  (`Status: complete`, commit 64344d9).
- All six runs planned for 2026-12-16 exist and were set to `reviewed` by that review. None is
  missing, `failed`, stuck `in progress` or `needs rework`; no `run/*` branch on origin. Nothing to
  carry over.
- Standing user request: Q-136 (restart rule after the 20 % drawdown stop) was scheduled by the
  user for today's plan (decision card 2026-12-16 13:26, commit 65b4b3a). It gets the 03:00 slot.

## Rationale

State of the decisions after the 2026-12-16 review: D1 leans "no active bot beats buy and hold for
this user" (medium) at every size from 250 000 to 1 000 000 CZK. The end-of-research criteria are
met except "no open P1"; the two open P1 questions are both user requests (Q-136 restart rule,
Q-127 leverage 2x to 3x at equal risk). The review proposed a wrap-up (final synthesis and a
direction conversation with the user, U-13 a) once both are answered. Today therefore:

1. closes both P1 questions (03:00, 06:00);
2. checks the three inputs that could still move the net comparison of a futures bot against buy
   and hold, in the pillars that are due by the 3-day rule: Czech tax treatment of an autonomous
   bot (09:00), cash yield on the margin of a futures account (12:00), and whether a Czech retail
   client can actually trade the micro futures every candidate relies on (15:00);
3. tests the only remaining low-correlation short-horizon lead (18:00), which the user asked to see
   reported separately as a complement.

**Coverage (INDEX.md, last covered):** Platforms and fees, Markets and products and CZ regulation
and taxes were last covered on 2026-12-15, so each needs a slot today (3-day window 15 to 17 Dec):
09:00, 12:00, 15:00. Risk management gets 2 slots (the maximum), Strategies 1. Backtesting and data
and Infrastructure were covered on 2026-12-16 and are due again by 2026-12-18 (Q-137/Q-138 and
Q-140 are candidates for tomorrow).

**Devil's advocate direction:** 2026-12-16 attacked a positive lean (self-run trend bot, run 0900).
Today attacks a **negative** lean: "no leveraged (2x to 3x) strategy beats buy and hold at equal
risk for this user after costs, Czech tax and the 20 % stop". It is the natural target because the
research has drifted one way (every run since 2026-12-15 supports D1's "no"), and leverage of a
high-Sharpe, low-return book is the strongest textbook argument that a low-return active strategy
can still beat the index at the same risk (leverage-aversion and risk-parity literature). The run
must look hard for evidence that the lean is wrong.

**Value of information, in short:** Q-136 and Q-127 can move D6 (validation and risk rules) and
the D1 lean; Q-021 and Q-129 move the net numbers of every futures design in opposite directions
(tax cost up, cash yield up); Q-041 can remove the instrument basis of D2/D4 for any bot; Q-126
can add a "complement" row but cannot by itself flip D1 (lower return than buy and hold by design).
No slot is spent on intraday execution details, because D1 makes that unlikely to matter.

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261217T0300_Restart-Rule-After-DD-Stop` | Risk management | Q-136 (P1, user), Q-018 / D6, D1; U-19 | Which pre-registered restart rule after the 20 % drawdown stop (time-based, signal-based such as back above the 10-month average, drawdown recovery, reduced-size re-entry; absolute stop versus a stop relative to buy and hold) keeps most of the long-run return of an equity-like bot while still limiting losses, tested with `tools/backtest/` on US daily and ACWI-in-CZK data? | no |
| 06:00 | `20261217T0600_DA-Leverage-Cannot-Beat-BH` | Risk management | Q-127 (P1, user), Q-018 / D1, D3, D6 | Devil's advocate against the negative lean "no strategy levered 2x to 3x (trend book, overnight or short-horizon rules with high Sharpe but low return at 1x, risk-parity style mixes) beats buy and hold of the benchmark at equal volatility or equal drawdown after financing, margin, roll costs, Czech tax and the 20 % stop with today's restart rule". | **yes** (negative lean) |
| 09:00 | `20261217T0900_Bot-Trading-Business-Income-Risk-CZ` | CZ regulation and taxes | Q-021 / D7, D1 | Can systematic, autonomous futures trading of a Czech natural person at 250 000 to 1 000 000 CZK (hundreds of trades a year, IBKR Ireland) be reclassified from § 10 other income to § 7 business income, and what would that do to income tax, social and health insurance and loss offsetting, compared with the time-tested buy and hold? | no |
| 12:00 | `20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral` | Platforms and fees | Q-129, Q-108 / D4, D7, D1 | Can the idle cash of an IBKR Ireland futures account sit in an EUR overnight-rate money-market UCITS ETF that still counts towards futures margin (haircut, margin treatment, forced-liquidation risk), what does it yield after TER and spreads against IBKR's cash interest rule, and how is its gain taxed next to futures for a Czech natural person? | no |
| 15:00 | `20261217T1500_Micro-Futures-Access-EU-Retail` | Markets and products | Q-041 / D2, D4, D3 | Can a Czech retail client of IBKR Ireland trade the micro index futures every candidate relies on (CME MES/MNQ, Eurex Micro-EURO STOXX 50 and Micro-DAX, E-nano), given PRIIPs KID requirements and IBKR's retail permissions, and what are their exchange fees, tick sizes and margins today? | no |
| 18:00 | `20261217T1800_Overnight-Buy-The-Dip-After-2020` | Strategies | Q-126 / D1, D6; U-22 | Does the overnight "buy the dip" rule (long equity index futures in the overnight window only after negative closing order flow; Boyarchenko, Larsen and Whelan) have evidence after 2020 and survive IBKR micro-futures costs, and can it be tested with free data (a proxy for closing order flow) before the user is asked to open a Databento account? | no |

## Slot notes

### 03:00 Restart rule after the 20 % stop (Q-136)
- Repeated topic: run 20261214T1800 (panic guard re-entry) and run 20261216T1800 (stop hit rates)
  touched it. **New:** the user's explicit wish that the bot restarts (2026-12-16 13:05), the
  harness in `tools/backtest/` (run 20261216T1200 has a never-restarting stop only), and the
  absolute-versus-relative stop question U-19.
- Sub-questions: (1) Which restart families exist in the stop-loss and drawdown-control literature
  (Kaminski and Lo; Grossman and Zhou style drawdown constraints; CPPI re-entry)? (2) Pre-register
  3 to 5 variants with fixed parameters, run on US daily 1926+ and ACWI in CZK, log every variant
  in `trials.md`, report deflated Sharpe. (3) Return, maximum drawdown, number of stops, time out of
  the market and 5-year shortfall against buy and hold. (4) Absolute stop versus a stop relative to
  buy and hold: which keeps the user's "no more than 20 % loss" intent?
- Sources: peer-reviewed stop-loss and drawdown-control papers, Ken French / CRSP-style free index
  data already used by the harness, `tools/benchmark.py`.
- Value of information: changes D6 (the risk rule the bot would run with) and the hit-rate numbers
  behind U-19; it can soften D1's "the stop makes every equity-like bot worse" but not the
  return verdict by itself.

### 06:00 Devil's advocate: leverage at equal risk (Q-127)
- Repeated topic: run 20261216T1800 measured stop hit rates of buy and hold at 2x. **New:** the
  comparison at equal risk for the candidates with high Sharpe and low return, with the restart
  rule from 03:00 if it is ready (otherwise the never-restarting stop, stated).
- Sub-questions: (1) Strongest published evidence that levered low-volatility or diversified books
  beat the equity index at equal risk (Frazzini and Pedersen "Betting against beta", Asness,
  Frazzini and Pedersen on risk parity, managed-futures + equity combinations), and its
  post-publication and net-of-financing record. (2) Financing at IBKR: futures embed financing at
  roughly the reference rate, what is left of the edge after the IBKR cash rule and roll costs?
  (3) Own check with `tools/backtest/`: trend book and overnight rule at 2x and 3x versus buy and
  hold scaled to the same volatility, with the 20 % stop; every variant in `trials.md`. (4) Does
  the target survive?
- Sources: peer-reviewed papers (JFE, FAJ, JPM), AQR / Man working papers only as working papers,
  IBKR margin and interest pages, harness.
- Value of information: if the target fails, D1 changes from "no" to "a levered diversifier may
  beat buy and hold at equal risk" and U-18 sizing plus the leverage OK go back to the user; if it
  survives, the last user P1 closes and the wrap-up can be proposed.

### 09:00 Business-income reclassification of a bot (Q-021)
- Repeated topic: Q-021 was parked on 2026-12-13 for 12 or fewer trades a year. **New:** the
  scenario changed to an autonomous futures bot with hundreds of trades a year at up to
  1 000 000 CZK (direction change 2), and the tax pillar is due by the 3-day rule.
- Sub-questions: (1) What do the Income Tax Act (§ 7, § 10), the Financial Administration's guidance
  and the Supreme Administrative Court say about when securities or derivatives trading becomes a
  business (systematic, continuous, for profit)? (2) Consequences: tax rate, social and health
  insurance on § 7 income, loss offsetting, record keeping. (3) Health and social insurance on
  § 10 income of an employee. (4) Net effect on the bot-versus-benchmark comparison in
  `benchmark.py` terms (rough tax drag).
- Sources: zakonyprolidi.cz, financnisprava.cz, NSS case law (DirectCase connector if available),
  professional tax journals as secondary.
- Value of information: a material reclassification risk widens the gap in D1 and adds a
  constraint to D7 (trade count, structure); no risk keeps D7 as is.

### 12:00 Money-market ETF as futures collateral (Q-129, Q-108)
- New question (run 20261216T1800). Run 20261216T1800 found IBKR pays about nothing on the first
  EUR 10 000 and pro rata below USD 100 000 NAV; at 250 000 to 500 000 CZK that costs a futures
  design about 2 to 5 points a year of cash yield, which is decisive at equal risk.
- Sub-questions: (1) Do IBKR Ireland's margin rules let UCITS ETF holdings count for futures margin
  in a margin account, at what haircut, and what happens on a margin call? (2) Yield of EUR
  overnight-rate UCITS ETFs (TER, spread, tracking) versus IBKR's credit interest. (3) Czech tax of
  the ETF gain next to futures (§ 10, time test, offsetting). (4) Net effect on the futures account
  model (input for U-21 / Q-128).
- Sources: IBKR margin and interest pages, ETF factsheets and KIDs, Income Tax Act.
- Value of information: if it works, every futures design in D1 gains back the cash yield and the
  06:00 comparison improves; if not, the "futures account loses cash yield" penalty stays.

### 15:00 Micro futures access for EU retail (Q-041)
- Repeated question, parked as P3 since 2026-12-13. **New:** since direction change 2 every
  remaining candidate (overlay, trend book, overnight rule, leverage test) runs on micro or nano
  index futures; nobody has checked that a Czech retail client at IBKR Ireland can actually trade
  them (PRIIPs KID, product permissions, E-nano launched 24 Aug 2026).
- Sub-questions: (1) Does IBKR Ireland require and hold KIDs for CME MES/MNQ, E-nano and Eurex
  micro futures; are US futures blocked for EU retail? (2) Exchange and IBKR fees, tick size,
  initial margin of each today. (3) Any trading-permission prerequisite (knowledge test,
  professional status). (4) Which candidate designs lose their instrument if a contract is
  unavailable?
- Sources: IBKR Ireland product and KID pages, CME and Eurex contract specifications and fee lists,
  ESMA PRIIPs Q&A.
- Value of information: "not accessible" would remove the instrument basis of the futures
  candidates in D2/D4 (strengthening D1); "accessible" removes a silent blocker.

### 18:00 Overnight "buy the dip" after 2020 (Q-126)
- Repeated lead from run 20261216T0300 (2004 to 2020 sample). **New:** the post-2020 period, costs
  at IBKR micro futures, and testability with free data, which decides whether the user must be
  asked to open a Databento account (U-22).
- Sub-questions: (1) Is there a published update or replication of Boyarchenko, Larsen and Whelan
  after 2020, or work on overnight drift that challenges it? (2) Free proxies for closing order
  flow (closing auction imbalance, last-minutes return, close-to-close sign) and their known
  correlation with the original signal. (3) Net result at 1x with micro-futures costs and its
  correlation to equities; frame as a complement, not a success. (4) Pre-register a test if
  free data allows one; log it in `trials.md`.
- Sources: Federal Reserve Bank of New York staff reports, peer-reviewed papers on overnight
  returns, exchange auction documentation, free data sources from run 20261216T0600.
- Value of information: can add a "low-correlation complement" row (user's rule 4.6) and decides
  U-22; it cannot flip D1, whose criterion is higher return than buy and hold.

## New Inbox questions

One line appended to the Inbox of `open-questions.md`: a final synthesis run after Q-127 and Q-136
are reviewed (proposed by the 2026-12-16 review).

## Questions for the user

None from this plan.
