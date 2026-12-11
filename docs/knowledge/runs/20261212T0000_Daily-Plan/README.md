# Daily plan 2026-12-12

- Run: 20261212T0000_Daily-Plan
- Status: complete
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261211T2100_Daily-Review](../20261211T2100_Daily-Review/README.md)
  exists and is `complete`.
- All six research runs planned for 2026-12-11 exist and are `reviewed`. None is missing,
  `failed`, stuck `in progress` or `needs rework`, so no topic is carried over and no rerun
  slot is needed. No `run/*` branches on origin (checked 2026-12-12 00:05 Prague).
- State of the decisions: D1 to D7 are all `tentative`. D1 and D3 have survived one
  devil's-advocate run (2026-12-11, negative direction); D2, D4, D5, D6 and D7 have not faced
  one yet (end-of-research criterion 2).
- Open P1 questions: Q-048 and Q-049. Both are scheduled today. Open user questions U-6 and
  U-7 wait for the user; today's 15:00 run supplies evidence for U-6.

## Rationale

Today follows the review's five suggestions, in order of value of information.

- **D4 (platform)** is the decision with the most open ends: the user asked to explore all
  automation paths (U-4). The two P1 questions are the two branches of D4 that are not yet
  settled: the human-confirmed path at Trading 212 (Q-048) and the fully automated path at a
  broker that permits it (Q-049). The passive path (AutoInvest) is the leading option, so it
  gets the devil's-advocate run.
- **D1 (go / no-go)**: the only active candidate left is a once-a-month trend overlay, a risk
  choice for the user (U-6). The evidence so far is US data; Q-050 tests it on the
  benchmark's own global index in EUR and CZK.
- **Infrastructure** has had no run at all, and 2026-12-12 is the last day of its 3-day
  window. The user's own infrastructure makes server cost moot, so the slot covers what still
  matters for any automated or semi-automated design: key security with a public repository,
  the confirmation flow, and failure handling.
- **Data (Q-017)**: the fixed cost of real-time Xetra data (about 4 770 CZK a year) is one of
  the reasons a bot does not fit a test account (run 20261210T1800). A month-end rule needs
  only end-of-day data. If a free, reliable, licence-compatible source exists, that fixed
  cost drops out of the model for every low-frequency design.

**Devil's-advocate direction.** Yesterday's target was a negative lean (D1/D3 "passive default,
active trading unlikely to beat the benchmark"; it survived). Today the direction is
**positive**: the target is the D4 lean "Trading 212 is the right home for the passive default
and for human-confirmed orders" (a claim that something works). The 09:00 run looks for the
strongest credible evidence that another set-up is cheaper or safer for this user over 1 to 10
years, and says clearly whether the lean survives.

**Pillars today**: Platforms and fees 2, CZ regulation and taxes 1, Infrastructure 1,
Strategies 1, Backtesting and data 1. 3-day rule check (window 2026-12-10 to 2026-12-12):
every pillar covered once Infrastructure runs today. Markets and products and Risk management
were last covered 2026-12-11 and are due by 2026-12-14 at the latest; CZ regulation and taxes
is covered today.

**Deliberately not scheduled** (value of information):
- Q-013 (opening-range breakout) and other intraday or swing detail: D3 rules out intraday at
  medium confidence; it stays the candidate for a later positive-direction devil's-advocate
  day aimed at D3.
- Q-018 (position sizing), Q-019 and Q-037 (crypto): detail on branches D1 and D2 currently
  make unlikely.
- Q-021 (reclassification as a business activity): at 12 or fewer round trips a year the risk
  is remote; it can wait for a CZ-taxes slot later this week.
- Q-054 (LLM tooling) and Q-055 (trial register): design detail, useful only once D1 keeps a
  bot; Q-054 is the alternative Infrastructure topic for the next window.
- Q-057 (demo API fills): Platforms already has two slots today; P2 filler for tomorrow.

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261212T0300_Human-Confirmed-Orders-Algo-Definition` | CZ regulation and taxes | Q-048, Q-028 / D4, D6 | Does a design in which a program proposes each order and the user approves it by hand fall outside "Algorithmic Trading" as defined in the Trading 212 terms and in MiFID II Art. 4(1)(39), and what written question should be sent to Trading 212 support? | no |
| 06:00 | `20261212T0600_Brokers-Permitting-Automated-Retail` | Platforms and fees | Q-049, Q-039 / D4, D1 | Which brokers open to a Czech resident explicitly permit fully automated retail trading through an API, and what is their all-in cost per order and per year for UCITS ETF orders of 2 000, 5 000, 50 000 and 100 000 CZK? | no |
| 09:00 | `20261212T0900_DA-Trading212-As-Passive-Home` | Platforms and fees | Q-047, Q-059, Q-060, Q-030 / D4, D1 | Is Trading 212 really the cheapest and safest home for the passive default and for human-confirmed orders of this user over 1 to 10 years, or does another set-up (EUR-denominated account, IBKR, a Czech bank's or broker's ETF savings plan) win after FX, fees, tax and operational risk? | yes (positive direction; target: D4 lean "Trading 212 for the passive default and human-confirmed orders") |
| 12:00 | `20261212T1200_Minimal-Safe-Bot-Architecture` | Infrastructure | Q-024, Q-023 / D4, D6 | What is the minimal safe architecture for a low-frequency, human-confirmed bot on the user's own infrastructure with a public repository: API key scopes and secret handling, the confirmation step, kill switch, monitoring and failure handling? | no |
| 15:00 | `20261212T1500_Trend-Overlay-Global-Index-EUR-CZK` | Strategies | Q-050, Q-031 / D1, D5 | Does a long/cash 10-month SMA or 12-month momentum rule on a global equity index (MSCI ACWI or FTSE All-World), measured in EUR and in CZK over about 1999 to 2026, show the US pattern of lower return and about half the drawdown, after Trading 212 costs and Czech tax? | no |
| 18:00 | `20261212T1800_Free-EOD-Data-For-Monthly-Rule` | Backtesting and data | Q-017 / D4, D1, D6 | Which free or cheap end-of-day data sources (index provider, exchange, central bank FX, broker) are reliable and licence-compatible enough to drive a month-end rule on VWCE or a global index and to backtest it, so that the fixed yearly data cost of a low-frequency bot is about zero? | no |

## Slot notes

### 03:00 Human-confirmed orders and the algorithmic-trading definition (Q-048)

- Value of information: decides whether the semi-automated path at Trading 212 (U-4 option b)
  exists. If a human-confirmed design is clearly outside the prohibition, D4 keeps Trading 212
  for any small active or overlay design; if not, D4 for anything beyond AutoInvest moves to a
  broker that permits automation (06:00 slot), and D6's live micro stage changes broker.
- Sub-questions: (1) Exact wording of "Algorithmic Trading" and related clauses in the
  current Trading 212 API Terms and Invest Terms, and any help-centre article on API use;
  (2) MiFID II Art. 4(1)(39) and Commission Delegated Regulation (EU) 2017/589 Art. 18 or
  recitals, ESMA Q&A on what "limited or no human intervention" means, and whether it is
  aimed at investment firms rather than clients; (3) any broker, regulator or court
  interpretation for retail clients (e.g. other brokers' terms that draw the same line);
  (4) a short, neutral draft of the written question to Trading 212 support, for the user to
  send (the run does not send it).
- Sources: Trading 212 legal PDFs and help centre, EUR-Lex (or the ESMA interactive rulebook
  if EUR-Lex fails), ESMA Q&A, ČNB guidance, terms of comparable brokers.

### 06:00 Brokers that permit automated retail trading (Q-049)

- Value of information: if no broker permits automation at an acceptable cost below about
  50 000 CZK, a fully automated bot is out for the test account (D4) and the test stage must
  be passive or human-confirmed (D6); if one does, the fully automated path stays open.
- Sub-questions: (1) Which brokers serving Czech residents (IBKR Ireland, Saxo, Lynx, Fio,
  Portu or others with an API) state in their terms that clients may trade automatically
  through an API; (2) all-in cost per UCITS ETF order at the four account sizes (commission
  and minimum, FX, exchange and clearing fees, custody, inactivity); (3) IBKR at small size:
  market-data requirements, the USD 500 data threshold, whether end-of-day data from another
  source avoids data fees, CZK base currency and conversion cost of a small deposit.
- Sources: official price lists, client agreements and API terms, broker help pages. Build on
  run 20261210T0900 (fees checked 2026-12-10) instead of repeating it; what is new is the
  terms-based filter "automation explicitly permitted" and the per-size cost.

### 09:00 Devil's advocate: is Trading 212 the right passive home? (Q-047, Q-059, Q-060)

- Direction and target: positive lean "Trading 212 is the cheapest and safest home for the
  passive default and human-confirmed orders" (D4). The run searches for the strongest
  evidence against it and says whether the lean survives.
- Value of information: a cheaper or safer alternative would change D4 and the benchmark
  broker in `BENCHMARK.md`.
- Sub-questions: (1) Can the user get an EUR-primary account (one account per client, primary
  currency fixed), and what does FX of 0.15 % per side cost a CZK account under AutoInvest
  over 10 years compared with an EUR account; (2) operational risk: account freezes, outages,
  forced closure, fractional liquidation on transfer, tax treatment of a forced sale (Q-060),
  what the terms allow; (3) alternatives for a passive monthly plan in CZK: IBKR, Czech bank
  or broker ETF savings plans, their fees and FX at 2 000 to 100 000 CZK; (4) does any
  alternative beat Trading 212 in the `benchmark.py` grid at any account size.
- Sources: Trading 212 terms and help centre, price lists of the alternatives, regulator
  notices and enforcement registers (CySEC, FCA, ČNB), ITA for Q-060.

### 12:00 Minimal safe bot architecture (Q-024, Q-023)

- Value of information: if keys cannot be restricted (no read-only or no-withdrawal scope) or
  the confirmation step cannot be done safely, the human-confirmed path (D4) carries a
  security cost; the kill switch and monitoring feed the D6 kill rules.
- Sub-questions: (1) API key scopes, IP allow-lists and withdrawal rights at Trading 212 and
  IBKR; (2) secret handling for code in a public repository (environment variables, secret
  scanning, separating config from code), per official GitHub and OWASP guidance;
  (3) a confirmation flow that keeps a human in the loop (proposal, notification, approval,
  timeout) and the failure modes (duplicate orders: the Trading 212 market-order endpoint is
  not idempotent, run 20261211T1200); (4) monitoring, alerting and a kill switch on a home
  server.
- Sources: broker API documentation, GitHub docs on secret scanning, OWASP cheat sheets,
  NIST or ENISA guidance. The server cost is not modelled (user constraint).

### 15:00 Trend overlay on the global index in EUR and CZK (Q-050)

- Value of information: supports the user's answer to U-6. If the global index in CZK shows a
  smaller drawdown benefit or a larger return cost than the US data, the overlay option in D1
  weakens; if it holds, it stays an optional risk choice. The run also gives the
  return-over-time row its own-index basis (Q-031).
- Sub-questions: (1) official month-end levels of MSCI ACWI (net, EUR and USD) or FTSE
  All-World and CZK conversion with ČNB rates; (2) 10-month SMA and 12-month momentum
  long/cash, return, volatility, maximum drawdown, round trips, versus buy and hold, with the
  Trading 212 cost model and the 100 000 CZK gross-proceeds rule; (3) robustness: start
  dates, post-2007 subsample, cash rate assumption, number of variants tried (report the
  trial count, Q-055); (4) peer-reviewed evidence on trend rules outside the US.
- What is new compared with run 20261211T0300: that run used mainly US (S&P 500) evidence;
  this run uses the benchmark's own global index and the user's currency.
- Sources: MSCI or FTSE Russell index pages and factsheets, ČNB exchange-rate history,
  peer-reviewed international trend-following studies. Calculations in `data/`.

### 18:00 Free end-of-day data for a monthly rule (Q-017)

- Value of information: the fixed yearly data cost in `BENCHMARK.md` decides whether any
  automated design fits a 2 000 to 5 000 CZK account. If a free, reliable source exists for
  month-end decisions, the data cost of a low-frequency bot is about 0 and the overlay or a
  human-confirmed bot is no longer cost-blocked at the test size.
- Sub-questions: (1) which sources publish end-of-day prices or index levels for VWCE, EUNL,
  MSCI ACWI or FTSE All-World (Deutsche Börse / Xetra, index providers, ECB and ČNB FX,
  broker APIs) and under what licence (personal, non-display, redistribution); (2) data
  quality: corrections, gaps, adjusted versus unadjusted prices, survivorship for an index;
  (3) whether the Trading 212 or IBKR API provides historical end-of-day prices without a
  subscription.
- Sources: exchange and index provider terms of use, central bank data pages, broker API
  docs. No forums or aggregator blogs as evidence.

## Inbox

No new questions from this planning run.
