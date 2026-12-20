# Daily plan 2026-12-21

- Run: 20261221T0000_Daily-Plan
- Status: complete (superseded: the research phase ended on 2026-12-21 at about 00:08 Prague by the user's decision, U-24 = A and U-27; all scheduled tasks were disabled, so none of the six runs planned here was started. See [CONCLUSION.md](../../CONCLUSION.md).)
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261220T2100_Daily-Review](../20261220T2100_Daily-Review/README.md) exists
  and is `complete` (Sunday checkpoint included).
- All six runs planned for 2026-12-20 exist and were set to `reviewed` by that review; none is
  missing, `failed`, stuck `in progress` or `needs rework`. No `run/*` fallback branches. Nothing
  to carry over.
- The review noted a process slip (it pushed no start commit before its checks, also on
  2026-12-19); nothing for the plan to do.
- **No answer from the user yet** to U-24 (direction A / B / C), U-25, U-26 or U-27 (whether to
  keep, reduce or pause the six daily slots) at the time of planning (00:02 Prague). Until he
  answers, the schedule runs unchanged; the plan cannot change it (PROTOCOL 3.6). Today's topics
  are therefore chosen to be useful **under any direction** or to sharpen the choice itself, and
  no slot does build work that only direction B would need.

## Rationale

State of the decisions: all five end-of-research criteria in `DECISIONS.md` are met for the
second day; D1 leans "no active bot beats buy and hold for this user" (medium) and waits only for
the user's choice (U-24). No P1 is open; 9 P2. The value of more research is low, so the day is
spent on (a) the two P2 questions that matter whatever the user picks, (b) one fair challenge to
the D1 lean from a family never tested, (c) the material the user needs if he takes the
recommended direction A, and (d) the gate any future candidate must pass if he takes B or C.

| Slot | Leading option it could change | How |
|------|-------------------------------|-----|
| 03:00 | D2 (VWCE via Trading 212), D7 lot matching, U-26 | if an equivalent all-world ETF with another ISIN is in AutoInvest at similar cost, the "second ETF before a partial sale" mitigation of U-26 is cheap and can be recommended; if not, the mitigation needs a second broker or is dropped |
| 06:00 | D1 active part ("no active bot beats buy and hold") | **devil's advocate.** Calendar effects are the one documented family never tested in this project; a low-turnover rule that adds index exposure around the turn of the month and survives post-publication data, costs and yearly tax would be a new lead and would reopen D1 / U-24 B; if it fails, D1 is firmer and Q-184 gets one more closed family |
| 09:00 | D7 (default lot method of the tax module), U-26 | if FIFO is supported for securities, partial sales while still buying cost nothing extra and U-26 becomes moot; if the cost-ratio method applies, the U-26 recommendation stands and the tax module must switch its default |
| 12:00 | D6 (validation protocol), U-24 B / C | fixes the go-live gate any future candidate must pass (fresh-data test, live Sharpe haircut); if no credible fresh-data source exists, B and C have no way to ever reach live money and A is strengthened |
| 15:00 | D4 (IBKR Ireland for any autonomous futures bot), break-even of every futures overlay | the cash buffer (12 % vs 26 % of the account) changes the return drag of any ETF-core-plus-futures design, including today's 06:00 candidate and the closest miss of 2026-12-18 |
| 18:00 | D1 status `tentative` → `decided` under A | if the user picks A, this gives the yearly review and named re-open triggers, so ending the research does not mean ignoring new evidence; it also lets the review close D1 cleanly |

**Pillar rotation** (coverage table in `INDEX.md`, 3-day window 2026-12-19 to 2026-12-21):
Platforms and fees was last covered on 2026-12-18 and **must** have a slot today (03:00 and
15:00, 2 slots). Strategies 2 (06:00, 18:00), CZ regulation and taxes 1 (09:00), Backtesting and
data 1 (12:00). Markets and products and Risk management (last 2026-12-20) and Infrastructure (last
2026-12-19) are inside today's window. **The 2026-12-22 plan must give Infrastructure a slot.** At most 2 slots per pillar: kept.

**Devil's advocate direction:** 2026-12-20 attacked a **positive** lean (the D6 / U-25 proposal
"no automatic stop on an ETF core"; it survived in CZK). Today attacks a **negative** lean: the D1
active part "no active bot beats buy and hold for this user". The review suggested attacking the
transfer of the live base rate or the claim that a paper test has no value; both are
second-order. A stronger challenge to the lean itself is a strategy family that was never tested:
calendar effects (turn of the month, pre-holiday, pre-FOMC announcement drift). They have long
peer-reviewed histories with out-of-sample periods after publication, need only one trade a month,
and can be built as "ETF core held 3 years plus a micro index future on a few days a month" (the
same split structure as the trend overlay), so they fit the user's limits (1x average notional,
no CFDs, low turnover). Searches of the run folders, `trials.md` and `INDEX.md` found no run that
tested them.

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261221T0300_Equivalent-AllWorld-ETF-T212-AutoInvest` | Platforms and fees | Q-192 / D2, D7, U-26 | Which all-world UCITS ETFs with an ISIN different from VWCE (Amundi Prime All Country World, SPDR MSCI ACWI, iShares MSCI ACWI, others) can a Czech client buy in Trading 212 AutoInvest (pies), and at what all-in cost and tracking difference compared with VWCE? | no |
| 06:00 | `20261221T0600_DA-Calendar-Effects-Index-Overlay` | Strategies | new (Inbox, this plan) / D1, U-24 | Devil's advocate (negative lean): does a pre-registered calendar rule (turn of the month, optionally pre-holiday or pre-FOMC days) applied as extra index exposure on an ETF core beat 100 % buy and hold in return after Eurex/CME micro-future costs, cash drag and Czech tax, in data after the effect's publication? | **yes** (against D1 "no active bot beats buy and hold for this user") |
| 09:00 | `20261221T0900_Lot-Matching-3Y-Test-Securities-CZ` | CZ regulation and taxes | Q-191 / D7, U-26 | For identical securities bought in many lots, which matching method does Czech law and practice accept for the 3-year time test and the cost basis of a partial sale (specific identification, FIFO, average, or the GFŘ cost-ratio split of KV KDP 558B/29.01.20)? | no |
| 12:00 | `20261221T1200_Fresh-Data-Go-Live-Gate` | Backtesting and data | Q-188, Q-190 / D6, U-24 B and C | What exact pre-registered go-live gate should D6 adopt for any future candidate (fresh regions or periods, pooled t threshold, latest-10-years sign, live Sharpe haircut of about 70 %), and is there a free, licence-clean fresh dataset (JKP global factors, pre-1990 data) on which it can actually be run? | no |
| 15:00 | `20261221T1500_IBKR-Ireland-Segments-Futures-Loss` | Platforms and fees | Q-152 / D4, D6 | At IBKR Ireland, how do the securities and commodities segments interact when a futures loss exceeds the commodities cash while the account holds a money-market ETF (automatic sweep, margin loan with interest, or liquidation), and what cash buffer does that imply for an ETF-core-plus-futures design? | no |
| 18:00 | `20261221T1800_Reopen-Triggers-After-Research-End` | Strategies | Q-184 / D1, U-24 A | If the research phase ends with direction A, which yearly review and which named, checkable triggers should re-open D1 (new peer-reviewed net-of-tax evidence, a change to ITA § 4(1)(w) (3-year test) or the 100 000 CZK rule, a change of broker costs or API rules, a candidate passing the D6 gate on fresh data), and how is the review run cheaply? | no |

## Slot notes

**03:00 Equivalent all-world ETF in Trading 212 AutoInvest (Q-192).**
- Which all-world UCITS ETFs (accumulating, unhedged) with a different ISIN from VWCE
  (IE00BK5BQT80) are offered by Trading 212 to a Czech client, and which of them are eligible for
  AutoInvest / pies (instrument search, help centre)?
- For each: TER or OCF, tracking difference over 3 to 5 years, Xetra spread or primary listing
  and trading currency (FX fee 0.15 % per side if not CZK), fund size, replication.
- Does redirecting contributions to the second ETF change anything else (AutoInvest
  rebalancing sells, dividend treatment, fractions, the 3-year test per ISIN)?
- Sources: Trading 212 instrument pages and help centre (official), issuer factsheets and KIDs,
  Xetra / Deutsche Börse liquidity data, run 20261220T1500 and 20261214T0600 for the VWCE
  baseline. New: Q-192 never had a run.

**06:00 Devil's advocate: calendar effects as an index overlay (new question).**
- Peer-reviewed evidence for turn-of-the-month (Lakonishok and Smidt 1988, McConnell and Xu
  2008, Etula, Rinne, Suominen and Vaittinen 2020), pre-holiday and pre-FOMC drift (Lucca and
  Moench 2015, later evidence that it faded): size, out-of-sample and post-publication results,
  international replications including Europe.
- Pre-register one rule before looking at the run's own data (e.g. hold one extra micro index
  future equal to X % of the account from the last trading day to the third trading day of each
  month, ETF core held 3 years; parameters from the literature, not tuned), sample split and
  success criterion; log every variant in `trials.md` and report the honest DSR.
- Costs and tax: Eurex FSXE / CME MES at 2 to 3 bps per round trip (BENCHMARK.md), 12 round trips
  a year, IBKR cash rule and margin buffer, futures gains taxed yearly with no exemption, ETF core
  under the 3-year test (split-tax tools in `tools/backtest/`).
- Strongest counter-case: effects that faded after publication, data mining across many calendar
  windows, small edge per trade against 2 to 3 bps, and the 20 % stop. Say plainly whether the
  target survives.
- Sources: journals (JF, RFS, JFE), NBER / SSRN working papers, Fed and ECB research notes,
  Eurex / CME specifications, free index data (Stooq, Yahoo, Fama-French daily).

**09:00 Lot matching for the 3-year test (Q-191).**
- What do ITA § 4(1)(w) and § 10 say and do not say about identifying which lot is sold; is
  there a Financial Administration guideline (pokyn GFŘ D-series), KV KDP minute before 2015 or
  NSS judgment specific to securities or units of funds (not only to crypto, which KV KDP
  558B/29.01.20 addressed)?
- Is FIFO, specific identification by broker statement, or average cost accepted in practice;
  what do tax-adviser journals (Daně a právo v praxi, Daňový expert, KDP materials) and the
  Ministry's answers say; does the broker's annual tax report (Trading 212, IBKR) change anything?
- Quantify for the user: a partial sale during ongoing monthly contributions under FIFO vs cost
  ratio (run 20261220T1500 estimated 0 % vs about 1.2 % to 1.4 % of proceeds), and whether a
  second ETF (03:00) is needed.
- Sources: zakonyprolidi.cz, financnisprava.cz (KV KDP minutes, guidelines), nssoud.cz /
  DirectCase case law, professional tax journals. New: narrower than run 20261220T1500, which
  found the 2020 crypto minute but no securities-specific position.

**12:00 Fresh-data go-live gate (Q-188, part of Q-190).**
- Turn the proposed gate into an exact, pre-registrable rule: what counts as fresh (regions,
  countries, periods not used by the family in `trials.md`), minimum length, pooled t ≥ 2,
  positive latest 10 years, net of venue costs and Czech tax, live Sharpe haircut of about 70 %
  (Suhonen, Lennkh and Perez 2017), honest DSR; what each threshold costs in false negatives.
- Which fresh datasets are free and licence-clean for a public repository: JKP global factor
  data (93 countries, CC BY-NC 4.0, can derived results be committed?), Fama-French international,
  pre-1990 European series; are they long enough for the gate to have power?
- What the literature says about out-of-sample replication rates of anomalies across countries
  (Jensen, Kelly and Pedersen 2023; Hou, Xue and Zhang 2020; McLean and Pontiff 2016) as a prior
  for how often a candidate passes.
- Sources: peer-reviewed papers, dataset licence pages, runs 20261219T1200 and 20261220T1200.
  Relevant mainly for directions B and C; it also tells the user under A what would have to
  happen for a bot to make sense later (input to 18:00).

**15:00 IBKR Ireland segments and futures losses (Q-152).**
- Does IBKR Ireland (IBIE) keep separate securities and commodities segments; how do the
  "excess funds sweep" settings work and are they available to EU retail clients?
- When a futures variation-margin loss exceeds the commodities segment's cash while the
  securities segment holds a money-market ETF: automatic transfer, margin loan at which rate, or
  liquidation, and at what time of day; does a cash (non-margin) account allow futures at all?
- Resulting cash buffer for an ETF-core-plus-futures design at 250 000 / 500 000 /
  1 000 000 CZK (run 20261217T1200 proposed 12 % vs 26 %), and its drag in `benchmark.py`.
- Sources: IBKR knowledge base and IBIE client agreement and margin documents (official), IBKR
  interest and margin rate pages, CBI or MiFID client-money rules for the segregation. No paper
  account exists, so documentation only; any remaining gap goes to "Questions for the user"
  (written support question).

**18:00 Re-open triggers after the research ends (Q-184).**
- Which named, checkable triggers should re-open D1 once the research ends: (a) a new
  peer-reviewed, net-of-cost result beating a world index after publication; (b) a candidate that
  passes the D6 go-live gate of today's 12:00 run on fresh data; (c) changes to Czech tax law
  (ITA § 4(1)(w), the 3-year test, the 100 000 CZK limit), to Trading 212 / IBKR API or cost
  rules, or to EU retail rules (Q-185); (d) a change in the user's own constraints.
- How often to check, which sources, who runs it (a single yearly scheduled run, its inputs and
  output format), and what it costs; include today's 06:00 result.
- A short "what the research concluded" outline for the closing document the review proposed
  under A (not the document itself; the review or a later run writes it).
- Sources: the project's own INDEX.md and DECISIONS.md, legislative trackers (Poslanecká
  sněmovna, EUR-Lex procedure 2023/0167(COD)), journal alert practices, broker change logs.
  New: Q-184 never had a run.

## Questions for the user

None new. U-24, U-25, U-26 and U-27 remain open; U-27 (keep, reduce or pause the slots) matters
most for the schedule, since today's runs have low value of information.

## Inbox lines added by this plan

- 2026-12-21 | 20261221T0000_Daily-Plan | Strategies | D1, U-24 | P2 | Calendar effects (turn of the month, pre-holiday, pre-FOMC drift) were never tested: does a pre-registered calendar overlay on an ETF core (micro index future a few days a month) beat buy and hold after costs and Czech tax in post-publication data? Scheduled as the 06:00 devil's-advocate run of 2026-12-21.
