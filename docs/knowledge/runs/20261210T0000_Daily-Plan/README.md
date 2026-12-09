# Daily plan 2026-12-10

- Run: 20261210T0000_Daily-Plan
- Status: complete
- Model: claude-opus-5-5 (intended: latest Fable, `claude-fable-5-2`. A model-switch tool was
  present, but it may only be used when the user asks for a switch in that session's own
  conversation, so this run did not switch and continued on Opus.)

## Pipeline health

- First day of the pipeline. There was no review yesterday (2026-12-09) and no runs were
  planned for yesterday, so nothing is missing, failed or stuck, and nothing is carried over.
- `INDEX.md`, `DECISIONS.md` and the coverage table are still empty: all decisions D1 to D7 are
  `open` and every pillar has 0 runs.
- Model note for the review: this planning run ran on Opus, not on the intended Fable model
  (see the `Model` line). Whether the scheduled runs can switch models at all is still
  unverified.

## Rationale

With no research yet, day 1 lays the foundations that every later comparison needs and that
unblock the most decisions at once:

- **D1 (go / no-go)**: base rates of retail trader profitability (Q-004) are the strongest
  prior against active trading, so this is today's devil's-advocate slot. The benchmark
  definition (Q-006) is needed before any strategy can be compared.
- **D7 (tax)**: Czech tax treatment (Q-003) drives the net result of every option and the
  1-year versus 3-year comparison in `BENCHMARK.md`.
- **D4 (platform)**: verified all-in costs of brokers open to a Czech natural person (Q-002)
  turn the placeholder parameters of `BENCHMARK.md` into real numbers.
- **D2 (market and product)**: what an EU retail client can actually buy and at which minimum
  sizes (Q-008) narrows the market choice for a 2 000 CZK account.
- **D3 (horizon)**: the viability of each horizon at the standard account sizes (Q-001) is
  scheduled last so that it can build on the fee, tax and product runs of the same day.

All six are P1 questions. Pillars today: Strategies 1, CZ regulation and taxes 1, Platforms and
fees 2, Markets and products 2. Not covered today and therefore due on 2026-12-11 or
2026-12-12 at the latest (3-day rule): Risk management, Backtesting and data, Infrastructure.
Remaining P1 questions for tomorrow: Q-005 (strategy types, D5) and Q-007 (validation
protocol, D6).

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261210T0300_Retail-Trader-Base-Rates` | Strategies | Q-004 / D1 | What share of retail day traders, retail algorithmic traders and CFD clients is profitable after costs, according to academic studies and regulator statistics, and what are the main failure modes? | yes (target: the common optimistic assumption "a retail algo bot can beat a buy-and-hold index ETF after costs") |
| 06:00 | `20261210T0600_CZ-Tax-Trading-Gains` | CZ regulation and taxes | Q-003 / D7 | How are trading gains of a Czech natural person taxed per product type (shares and ETFs, derivatives and CFDs, FX, crypto) in tax years 2026 and 2027: time test, small-sales exemption, loss offsetting, record keeping? | no |
| 09:00 | `20261210T0900_Broker-Costs-API` | Platforms and fees | Q-002, Q-010 / D4 | Which brokers and exchanges open to a Czech natural person have the lowest all-in cost for small, frequent orders, and which of them offer an official trading API? | no |
| 12:00 | `20261210T1200_EU-Retail-Products-Min-Size` | Markets and products | Q-008 / D2 | Which products can an EU retail client legally and practically trade (UCITS and non-UCITS ETFs under PRIIPs, shares, CFDs, futures and micro futures, options, crypto under MiCA), and what are their minimum position sizes relative to a 2 000 CZK account? | no |
| 15:00 | `20261210T1500_Benchmark-ETF-Definition` | Platforms and fees | Q-006 / D1 | Which specific accumulating global equity UCITS ETF and which broker should `BENCHMARK.md` use for a Czech investor, and what are the verified values of its cost and tax parameters? | no |
| 18:00 | `20261210T1800_Horizon-Viability-Small-Account` | Markets and products | Q-001 / D3 | Which trading horizon (intraday, swing, position, passive) is viable for a 2 000 to 5 000 CZK account and for 50 000 to 100 000 CZK after fees, spreads, FX costs and tax? | no |

## Slot notes

**03:00 Retail trader base rates (devil's advocate).**
- Sub-questions: (1) share of profitable retail day traders in the best large-sample studies
  (for example Barber, Lee, Liu and Odean on Taiwan; Chague, De-Losso and Giovannetti on
  Brazil); (2) published loss rates of EU CFD clients (ESMA product intervention material,
  broker disclosures required by ESMA) and any CNB data; (3) evidence on retail *algorithmic*
  or automated traders specifically, and on persistence of the few winners; (4) the main
  failure modes (costs, overtrading, leverage, behavioural biases).
- Sources: peer-reviewed finance journals and working papers, ESMA and national regulator
  statistics, CNB. Broker disclosures only as a source of their own loss-rate figures.
- Verdict required: does the optimistic assumption survive, and what evidence would change
  that?

**06:00 Czech tax on trading gains.**
- Sub-questions: (1) time test for securities (3 years) and the 100 000 CZK yearly gross
  sales exemption, and what counts towards it; (2) treatment of derivatives, CFDs and FX gains,
  and of crypto (including any changes in force for 2025 to 2027); (3) offsetting losses
  within the "other income" category (section 10 of the Income Tax Act) and between years;
  (4) records and reporting duties, conversion of foreign currency, foreign broker income.
- Sources: zakonyprolidi.cz (Act 586/1992 Coll., consolidated version with its date),
  financnisprava.gov.cz guidance, Ministry of Finance explanatory notes. State the tax year.

**09:00 Broker costs and API.**
- Sub-questions: (1) shortlist of brokers and exchanges available to a Czech resident and
  regulated in the EU or UK (for example Interactive Brokers, XTB, Trading 212, Degiro,
  Fio e-Broker, Saxo, Lynx, Portu or similar, and regulated EU crypto venues); (2) all-in cost
  of one 2 000 CZK and one 50 000 CZK order in an EU-listed ETF and a US share: commission,
  FX conversion, spread, custody and inactivity fees, minimum deposit, fractional shares;
  (3) official API, whether the terms permit automated trading, paper-trading environment.
- Sources: official price lists and terms, dated. No affiliate comparison sites.
- New compared with the backlog: Q-010 is folded in only as far as "API yes / no and terms
  allow automation"; detailed API limits stay for a later run.

**12:00 EU retail products and minimum sizes.**
- Sub-questions: (1) PRIIPs KID requirement and why US-domiciled ETFs are unavailable to EU
  retail; (2) ESMA CFD measures (leverage limits, margin close-out, negative balance
  protection); (3) futures, micro futures and options: contract sizes and margin against a
  2 000 to 5 000 CZK account; (4) crypto under MiCA: what changed for retail and when.
- Sources: EUR-Lex, ESMA, CNB, exchange contract specifications (CME, Eurex).

**15:00 Benchmark ETF definition.**
- Sub-questions: (1) candidate accumulating global (or S&P 500 / MSCI World / FTSE All-World)
  UCITS ETFs: TER, tracking difference, domicile, trading currency, listing; (2) cost of
  buying and holding it at a candidate broker for a Czech investor (order, FX, custody);
  (3) which `BENCHMARK.md` parameters can be set with primary sources, and any Czech tax
  aspect specific to accumulating funds (time test applies on sale). Optionally check whether
  the Czech long-term investment product (DIP) affects the benchmark (see Inbox).
- Sources: fund providers' factsheets and KIDs, index providers, broker price lists.
- Output should include a proposed parameter set for `tools/benchmark.py` with links; the
  review run decides whether to adopt it.

**18:00 Horizon viability.**
- Sub-questions: (1) using today's fee and tax runs if complete (otherwise official price
  lists), the cost drag per year for 12, 50 and 250 round trips at each standard account size,
  computed with `tools/benchmark.py`; (2) the gross edge each horizon would need to break even
  with the benchmark; (3) evidence on what gross edges are realistic per horizon (cite only;
  the deep strategy evidence comes in Q-005, Q-011 to Q-013).
- Sources: today's runs, broker price lists, peer-reviewed evidence on trading costs and
  turnover. Put the calculations in `data/`.
