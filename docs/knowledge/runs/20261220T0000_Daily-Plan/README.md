# Daily plan 2026-12-20

- Run: 20261220T0000_Daily-Plan
- Status: complete
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261219T2100_Daily-Review](../20261219T2100_Daily-Review/README.md) exists
  (`Status: complete`, commit 0c866b2, pushed about 21:13 Prague). Its start commit came after the
  checks began (noted by the review itself); nothing was lost.
- All six runs planned for 2026-12-19 exist and are `reviewed` (start commits 03:02 to 18:03).
  None is missing, `failed`, stuck `in progress` or `needs rework`; no `run/*` branch. Nothing to
  carry over.
- No user answer arrived after the review. Open user questions: **U-24** (direction A / B / C) and
  **U-25** (stop only on active capital, relevant only for B or C).

## Rationale

State after the 2026-12-19 review: D1 leans "no active bot beats buy and hold for this user"
(medium), unchanged since 2026-12-15 and confirmed by the final synthesis (Q-143). **All five
end-of-research criteria are met**, no P1 is open (P2: 11, falling), and today's Sunday review
writes the weekly checkpoint that should recommend ending the research phase and put U-24 to the
user.

The value of information of further research is therefore low. The review suggested reducing to
about three slots a day until U-24 is answered. **A plan cannot do that:** the six research slots
are scheduled tasks that fire anyway, and a slot with no plan row falls back to the backlog
(PROTOCOL 6.1), which would pick topics with even lower value. So today has six slots, chosen to
be **cheap, direction-neutral and useful whatever the user picks**:

- two slots test the remaining ideas that could still change D1's passive part or the U-24 choice
  (09:00 crisis rebalancing, the user's own "buy more in a crash" habit, U-11; 18:00 the oldest
  open P2, the base rate of live retail automated traders, which is the prior for direction B);
- one slot measures what direction B (a 12 to 24 month forward paper test) could actually learn
  (12:00), so the user can choose B knowing its statistical power;
- one devil's-advocate slot attacks the stop recommendation behind U-25 in the user's own currency
  (06:00);
- two slots cover pillars that are due and protect the user's real buy and hold under any
  direction (03:00 EU retail rules from 2027; 15:00 Czech time test on fractional shares).

**Question for the user (for the review / weekly checkpoint):** whether to switch off or reduce
the daily research slots until U-24 is answered. Disabling scheduled tasks is outside a scheduled
run's remit (pipeline note in project memory), so it needs the user's word.

**Coverage (INDEX.md, last covered):** Markets and products was last covered on 2026-12-17 and
**must** be covered today (03:00). Platforms and fees and CZ regulation and taxes were last covered
on 2026-12-18 and are due by 2026-12-21; CZ gets 15:00 today, **Platforms and fees is due
tomorrow** (e.g. Q-176 or Q-152 if B or C is chosen; flagged for the next plan). Today: Markets and
products 1, Risk management 1, Strategies 2 (09:00, 18:00; the maximum), Backtesting and data 1,
CZ regulation and taxes 1. Infrastructure (2026-12-19) rests.

**Devil's advocate direction:** 2026-12-19 attacked the **negative** lean of D1 (small/mid cap
momentum beats buy and hold: survived, weakened). Today attacks a **positive** lean: the D6 / U-25
proposal "an ETF core works best with no automatic stop (alert only) and the 20 % stop only on
active capital" (runs 19/0300, 19/1500). The proposal rests on USD samples; run 19/1500 found that
on MSCI ACWI net in CZK the stop barely fired (median 0.999 of buy and hold, never since 2010)
(Q-181). If that holds, the user's original whole-account stop may cost him little and U-25 should
be reworded. This is the review's own suggestion and the one positive lean still feeding an open
user question.

**Value of information per slot:**

| Slot | Leading option it could change | How |
|------|-------------------------------|-----|
| 03:00 | D2 (UCITS ETF via retail broker) | if the EU Retail Investment Strategy changes PRIIPs / inducements / execution rules from 2027 in a way that affects VWCE access or Trading 212's model, D2 and the passive part of D1 need an update |
| 06:00 | D6 stop form, U-25 recommendation | if the stop is cheap in CZK, the "alert-only ETF core" recommendation weakens and U-25's wording changes; if it is expensive in CZK too, U-25 stands |
| 09:00 | D1 passive part (plain buy and hold) | a pre-registered crisis-rebalancing rule that beats 100 % buy and hold in return would be the first rule-based improvement for the passive part (and a monthly, low-frequency "bot" job); if it trails, U-11's habit stays a habit |
| 12:00 | U-24 option B, D6 | if a 12 to 24 month forward paper test has almost no power to detect a 1 to 3 point edge, B is purely a learning project and the summary to the user should say so; if a feasible design exists, B gets a concrete protocol (Q-183) |
| 15:00 | D7 (time test), passive part of D1 | if fractional units at Trading 212 cannot use the 3-year time test or keep separate dates, the user's AutoInvest practice (U-12) needs a change |
| 18:00 | D1 active part, U-24 B | live (not backtest) net results of retail automated traders are the base rate for any bot; evidence of positive live results would weaken D1, evidence of losses strengthens A |

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261220T0300_EU-Retail-Investment-Strategy-2027` | Markets and products | Q-043 / D2, D1 | Does the EU Retail Investment Strategy (as adopted or in its final trilogue text) amend MiFID II or PRIIPs in a way that changes a Czech retail client's access to UCITS ETFs, futures or broker APIs, or the cost model of zero-commission brokers, from 2027 onwards? | no |
| 06:00 | `20261220T0600_DA-Stop-Cost-In-CZK` | Risk management | Q-181 / D6, U-25 | Devil's advocate (positive lean): is the claim "an automatic 20 % stop with one restart is too costly on an ETF core" wrong for a CZK investor in MSCI ACWI / VWCE, i.e. does the stop cost at most a few percent of buy and hold's 10-year result in CZK samples? | **yes** (against D6 / U-25 "no automatic stop on an ETF core") |
| 09:00 | `20261220T0900_Crisis-Rebalancing-Sleeve` | Strategies | Q-157 / D1, D6, U-11 | Does a pre-registered "buy when others must sell" rule (a cash or bond sleeve deployed into the index after drawdowns of 20 % / 30 %, rebuilt afterwards) beat 100 % buy and hold in return after costs and Czech tax over long samples, net of the sleeve's lower return? | no |
| 12:00 | `20261220T1200_Forward-Paper-Test-Power` | Backtesting and data | Q-179, Q-183 / D6, U-24 | What can a 12 to 24 month forward paper test of the two closest candidates (EU mid-cap momentum, trend overlay) detect, and which fresh out-of-sample evidence should any new candidate have to pass before live money? | no |
| 15:00 | `20261220T1500_Fractional-Shares-Time-Test-CZ` | CZ regulation and taxes | Q-076 / D7, D1 | Can a Czech natural person who buys fractional ETF units at Trading 212 (AutoInvest) use the 3-year time test and the purchase date of each fraction, and is there any official Financial Administration or court position on fractional rights? | no |
| 18:00 | `20261220T1800_Live-Results-Retail-Algo-Traders` | Strategies | Q-033 / D1, U-24 | What do peer-reviewed or regulator studies show about the live, net-of-cost results of retail automated traders (broker API accounts, expert advisors, copy and signal trading, robo-style rule bots), as opposed to backtests? | no |

## Slot notes

**03:00 EU Retail Investment Strategy 2027 (Q-043).**
- What is the current legislative status (Council and Parliament positions, trilogue agreement,
  publication in the Official Journal, application dates)? Which parts survived: inducement ban
  or "value for money" benchmarks, best interest test, PRIIPs KID changes, ESMA/EIOPA powers?
- Would any of it change zero-commission brokers' revenue model (check the date and scope of
  the PFOF ban in the MiFIR review), FX mark-ups, or retail access to futures and
  UCITS ETFs at Trading 212 and IBKR Ireland?
- Does it touch the "appropriateness" test for derivatives that a futures bot would need?
- Sources: EUR-Lex (proposal COM(2023) 279 and 278, any adopted text), Council and Parliament
  press releases and legislative observatory, ESMA, CNB. New: Q-043 never had a run.

**06:00 Devil's advocate: stop cost in CZK (Q-181).**
- Re-run the R2-1 (absolute 20 % stop, one restart) and the K1 relative kill on MSCI ACWI net in
  CZK (monthly and, if free data allow, daily) and on the MSCI World in CZK from the longest free
  series; report medians and 10th percentiles of the 10-year ratio to buy and hold.
- Is the low cost in CZK an artefact of the short sample (2001+) or of CZK/USD moves that dampened
  drawdowns (e.g. 2008, 2022)? How robust is it to daily versus monthly checks?
- What does the literature say about currency effects on drawdowns for an unhedged foreign
  investor (e.g. hedging studies, Campbell, Serfaty-de Medeiros and Viceira 2010)?
- Sources: MSCI index data, CNB FX history, `tools/backtest/` (stop_forms.py, graduated.py), peer-
  reviewed work on currency and equity drawdowns. New: the earlier stop runs used USD samples; CZK
  was a side result. The target must be stated as surviving, weakened or not.

**09:00 Crisis-rebalancing sleeve (Q-157).**
- Pre-register: sleeve size (e.g. 10 % / 20 %), trigger (drawdown from peak of 20 % and 30 %,
  monthly close), deployment (half at each level), rebuild rule, sleeve asset (cash at CNB/€STR or
  short bonds), samples (US 1926+, developed 1990+, ACWI in CZK 2001+) and the in-sample / hold-out
  split; log every variant in `trials.md`.
- Does it beat 100 % buy and hold in return, or only in risk? Compare also with plain monthly
  DCA (the user's actual practice) and with deploying new savings faster after a fall.
- Czech tax: does rebalancing out of the equity leg break the 3-year time test?
- Sources: Kenneth French and MSCI data, peer-reviewed work on rebalancing premia and
  contrarian timing (e.g. Arnott et al., Dichtl et al.), the user's constraint U-11.

**12:00 Forward paper test power (Q-179, Q-183).**
- For an edge of 1, 2 and 3 points a year at the candidates' tracking error, what probability does
  a 12 / 24 month forward test have of a positive result, and of a result that would justify live
  money (e.g. DSR > 0.95 including the forward months)? Use `dsr_honest.py` and simple power
  calculations.
- Which fresh evidence is cheaper and stronger than waiting: other countries' data, pre-1990
  European data, sub-periods never used, or paper months? Which hold-out has already been reused
  (at least 14 trials on 2010–2026)?
- A minimal forward protocol for B if it is chosen: universe, rebalance day, licence-clean price
  source, what is logged, what ends the test.
- Sources: Bailey and López de Prado (DSR, minimum track record length), Harvey and Liu, the trial
  register, runs 19/1200 and 19/1800. New: earlier runs computed power for a live micro test
  (D6), not for a forward paper test of the named candidates.

**15:00 Fractional shares and the time test (Q-076).**
- What do Trading 212's current terms and Czech key information say about the legal nature of
  fractions (co-ownership, beneficial interest, nominee)? Does each fraction keep its own purchase
  date (Trading 212 chatbot, 2026-12-14, low reliability) or do fractions merge?
- Is there any GFŘ statement, KV KDP minutes, NSS decision or tax-adviser chamber position on
  whether a fractional right is a "security" for § 4(1)(w)/(u) of the Income Tax Act?
- If uncertain, what is the cheapest safe practice (whole units only, FIFO records per lot)?
- Sources: financnisprava.gov.cz, KDP ČR minutes, zakonyprolidi.cz (ZDP § 4, § 10), DirectCase
  case-law search, Trading 212 terms and order-execution policy. New: run 14/0300 found no official
  statement; this run should search the case law and KV KDP minutes and the current T212 terms.

**18:00 Live results of retail automated traders (Q-033).**
- Peer-reviewed or regulator evidence on live accounts: ESMA / FCA / AMF studies of retail
  algorithmic or copy trading, broker-data papers on expert advisors (MetaTrader), social and
  copy-trading platforms (e.g. eToro studies), robo-advisors as the passive counterpart.
- Net of costs, what share of live automated accounts beat a buy-and-hold benchmark, and does
  persistence exist? How do live results compare with their own backtests (paper-to-live haircut)?
- Survivorship and selection in published track records (signal marketplaces).
- Sources: AMF / ESMA / FCA reports, peer-reviewed papers (Journal of Finance, RFS, Management
  Science, JFQA), Barber–Odean line of work on retail trading. New: open since 2026-12-10 and never
  run; it is the base rate for direction B.

Each research run reads the earlier runs it builds on (19/0300, 19/1500 for 06:00; 19/1200 and
19/1800 for 12:00; 13/0900 and 14/0300 for 15:00; 10/0300 for 18:00). Slots are independent; none
waits for another.

## Inbox

No new questions from planning.
