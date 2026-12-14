# Daily plan 2026-12-15

- Run: 20261215T0000_Daily-Plan
- Status: complete
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261214T2100_Daily-Review](../20261214T2100_Daily-Review/README.md)
  exists (`Status: complete`). All six research runs planned for 2026-12-14 exist and were set
  to `reviewed`; none is missing, `failed`, stuck `in progress` or `needs rework`. No `run/*`
  branch exists on origin (checked 00:07 Prague). Nothing to carry over.
- The review session was interrupted by an API error and resumed an hour later; it still made
  its `Start:` commit. No effect on today.
- **For tonight's review:** the project chat records an answer to **U-14** given by the user
  on 2026-12-14 at about 22:29 Prague, after the review had pushed: **yes**, the user sells
  securities elsewhere too (other brokers and employee shares), so no calculation may count on
  the 100 000 CZK yearly exemption; only the 3-year time test may be assumed. `DECISIONS.md`
  does not contain it yet (U-14 answer cell empty). A planning run does not edit
  `DECISIONS.md`; the 21:00 review should record it. This plan already uses it (slot 18:00,
  and every slot's benchmark comparison: active gains fully taxed at 15 %, use
  `--active-small-sales-exemption` off).

## Rationale

The user changed the direction on 2026-12-14: the bot is meant for **active trading that beats
buy and hold in return** after costs and Czech tax; any market including crypto and futures;
another broker, a bigger account or paid data are acceptable if research recommends them; the
test capital may be lost, the real account may not. The review turned this into five P1
questions (Q-087 to Q-091) and asked the plan to schedule them first. They are the only open P1
questions, and they all bear on the reopened active part of **D1** and on D3, D5, D2 and D4.
The review's sixth suggestion, the Czech tax treatment of the instruments that active
strategies would use, fills the 18:00 slot because U-14 (yes) makes every active gain fully
taxable and the tax treatment of futures, options and crypto swaps was parked as P3 when D2
excluded them.

The slots are ordered so that later runs can build on earlier ones of the same day (as
`unreviewed` inputs, PROTOCOL 6.2): the devil's-advocate intraday run and the strategy-family
ranking come first, crypto edges next, then the venues that could execute the survivors, then
account sizes (which needs the strategy and venue answers), and tax last.

**Devil's-advocate direction.** Yesterday's three devil's-advocate targets were positive leans
(D2, D6, D7: "this set-up works"). Today's direction is **negative lean**: the 03:00 run attacks
the INDEX and D3 conclusion "intraday is not viable at any of the four account sizes" and, more
broadly, D1's "no reachable active edge found so far". This is the conclusion the user has
asked to have steelmanned (Q-087), and it alternates correctly. To keep the day balanced, the
06:00 and 09:00 runs are instructed to search as hard for decay and failure evidence as for
support (they are not devil's-advocate runs).

**Pillar coverage** (INDEX.md coverage table, window 2026-12-13 to 2026-12-15): every pillar was
covered on 2026-12-14 except Infrastructure (last 2026-12-13), which is therefore due by
2026-12-16 and gets no slot today. Today: Strategies 2, Markets and products 1, Platforms and
fees 1, Risk management 1, CZ regulation and taxes 1. **Tomorrow's plan must give
Infrastructure a slot** (candidate: the autonomous bot's operating design at the venue Q-090
recommends, or Q-100 drill design if the active path stalls). Backtesting and data was last
covered 2026-12-14 and is due by 2026-12-17.

**Value of information, summary.** D1's active part is the only decision whose leading option
can flip this week. If 03:00 or 06:00 finds a family with credible post-publication, net-of-cost
return over buy and hold that a Czech natural person can implement, D1 moves from "no reachable
edge" towards "build an active bot for strategy X at size Y", D3 may reopen swing or intraday,
and D4 needs an autonomous venue (12:00). If both find nothing, D1's "no active bot beats buy
and hold for this user" strengthens to the level needed for the direction conversation the user
asked for (U-13 a), and the 09:00 to 18:00 runs still give the concrete "what it would take"
thresholds (venue, size, tax) that the user needs to accept or reject that conclusion.

**Not scheduled, and why.** Q-092 (kill switches for active strategies, P2): its design depends
on which strategy survives today; schedule after the review. Q-094 (DIP sales and the 100 000
CZK sum, P2): moot for the calculations after U-14 (yes), because no calculation counts on the
exemption any more; keep as P3 candidate for the review. Q-064 (eToro): folded into 12:00 as one
candidate venue rather than a slot of its own. Passive-part questions (Q-097, Q-098, Q-100,
Q-103): the user chose plain buy and hold and needs no bot for it.

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261215T0300_DA-Intraday-Algo-Steelman` | Strategies | Q-087 (absorbs Q-013) / D3, D1, D5 | Is the profit of the few persistently successful day traders skill rather than luck, and can a well-designed intraday algorithm (intraday momentum, opening-range breakout, overnight/intraday split, micro futures, crypto) beat the buy-and-hold ETF after realistic retail costs and Czech tax; if not now, what would have to change (account size, broker and fees, market access, latency, data, time, legal form) and at which thresholds? | yes (target: D3 and INDEX "intraday is not viable at any of the four account sizes"; negative lean) |
| 06:00 | `20261215T0600_Active-Strategy-Families-Ranked` | Strategies | Q-088 (reopens Q-012) / D1, D5, D3 | Which active strategy families have the best post-publication, out-of-sample evidence of beating a buy-and-hold equity index in **return** net of realistic retail costs, and which can a Czech natural person implement (instruments, shorting, leverage, minimum size)? | no |
| 09:00 | `20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax` | Markets and products | Q-089 (absorbs Q-019) / D2, D3, D1 | Do documented crypto edges (time-series momentum, funding-rate or basis carry, intraday or weekend patterns) survive retail fees at MiCA-authorised venues available to a Czech resident and full 15 % Czech tax, and what account size does each need? | no |
| 12:00 | `20261215T1200_Autonomous-API-Venues-CZ-Person` | Platforms and fees | Q-090 (absorbs Q-041, touches Q-064) / D4 | Which brokers and exchanges let a Czech natural person run a fully autonomous API bot on futures, options, stocks/ETFs and spot crypto (terms permit it, API, fees, minimums, market-data costs), and which is cheapest per strategy family? | no |
| 15:00 | `20261215T1500_Min-Account-Size-Parallel-Tests` | Risk management | Q-091 / D6, D5, D1 | What is the minimum sensible account size for each candidate active strategy (contract sizes, minimum fees, leverage limits, diversification, data costs), can several strategies be tested in parallel on small accounts of 1 000 to 5 000 CZK each, and what test size and scaled size should the research recommend for the user to confirm? | no |
| 18:00 | `20261215T1800_CZ-Tax-Active-Instruments` | CZ regulation and taxes | Q-036, Q-037 (reopened), Q-095 / D7, D2, D1 | How are gains and losses from futures, options, crypto (including crypto-to-crypto and stablecoin swaps) and short-held securities taxed for a Czech natural person who cannot rely on the 100 000 CZK exemption (U-14 yes), can losses in one category offset gains in another in the same year, and how much of a gross edge does tax remove for each family compared with buy and hold held over 3 years? | no |

## Slot notes

**03:00 DA intraday steelman (Q-087).** New: the earlier runs that ruled intraday out
([10/0300](../20261210T0300_Retail-Trader-Base-Rates/README.md),
[10/1800](../20261210T1800_Horizon-Viability-Small-Account/README.md)) argued from retail base
rates and costs at small sizes; this run builds the strongest case **for** intraday, with no
size cap other than the user's maximum, and the user's new constraints (any market, other
broker, paid data acceptable). The job is to find whether the target survives.
- Skill or noise: persistence of day-trader profits (Barber, Lee, Liu, Odean, J. Financial
  Markets 2014; Brazil studies of Chague, De-Losso, Giovannetti) and what share is skill after
  costs.
- Published intraday rules with out-of-sample or post-publication evidence: intraday momentum
  (Gao, Han, Li, Zhou JFE 2018 and replications), opening-range breakout and intraday trend on
  index futures or QQQ (Zarattini, Aziz, Barbon SFI WP 24-97), overnight versus intraday returns
  (Lou, Polk, Skouras JFE 2019). For each: costs assumed, period after publication, capacity.
- Test the strongest one or two with `tools/benchmark.py` (grid, edge per round trip in bps,
  `--project`), with realistic micro-futures or ETF costs and 15 % tax with no exemption.
- Thresholds: account size, fee per round trip, latency or data needs, time per day, and whether
  an s.r.o. would change the answer (tax 21 % plus dividend tax, so probably not).
Sources: peer-reviewed finance journals, SFI and NBER working papers, exchange contract specs
(CME), broker price lists (official), regulator statistics on retail traders (ESMA, AMF).
Counter-search: replication failures, "intraday momentum" decay after 2018.

**06:00 Active strategy families ranked (Q-088).** New: run
[11/0600](../20261211T0600_Strategy-Types-OOS-Evidence/README.md) assessed strategy **types**
(rule-based, ML, LLM) for a long-only small account and found no edge; this run ranks
**families** with shorting, leverage and futures back in scope, and judges them on return, not
risk-adjusted return.
- For each family (time-series momentum and managed futures, cross-sectional momentum, carry,
  short-term reversal, volatility or options premium, betting against beta, crypto-specific):
  best post-publication or out-of-sample evidence (McLean and Pontiff 2016 decay, Hurst, Ooi,
  Pedersen "century of trend", AQR or Man research only as industry studies), net of costs.
- Does any family beat buy and hold **in return**, not only in Sharpe, at a volatility the user
  could hold, without leverage beyond what is safe (no gambling)?
- Implementability for a Czech natural person: UCITS/PRIIPs, shorting, futures margins,
  minimum sizes; a return-over-time row (pessimistic, base, optimistic) for the top two or
  three with `--project`.
Sources: peer-reviewed journals, NBER/SSRN working papers, SG CTA and Barclay hedge-fund index
data (as industry statistics), fund factsheets as primary for their own costs.
Counter-search: "factor zoo", publication decay, managed-futures returns after 2010.

**09:00 Crypto edges (Q-089).** New: crypto was parked (Q-019) as an optional second market with
no strategy research; the user now wants it considered.
- Evidence for time-series momentum and trend in BTC/ETH (Liu and Tsyvinski RFS 2021; Liu,
  Tsyvinski, Wu JF 2022), funding-rate and basis carry, weekend and intraday patterns; costs and
  period after publication.
- Retail fees at MiCA-authorised venues serving Czech residents (ESMA MiCA register; venue fee
  schedules): maker/taker, spread, withdrawal; are perpetual futures available to EU retail?
- Czech tax: crypto gains as s. 10 income, 3-year test and 100 000 CZK limit (not usable after
  U-14), swaps as taxable events (link to 18:00); account size each edge needs.
- Benchmark comparison with `tools/benchmark.py`; and versus simply holding BTC as a separate
  question the user should see (volatility, drawdown).
Sources: peer-reviewed journals, BIS and ESMA reports, ESMA interim MiCA register, official fee
pages. Counter-search: crypto momentum decay after 2021, fee and spread studies.

**12:00 Autonomous API venues (Q-090).** New: run
[12/0600](../20261212T0600_Brokers-Permitting-Automated-Retail/README.md) checked brokers for
automated ETF trading at about one trade a year; this run widens to futures, options and crypto
for an autonomous bot at higher frequency, and builds on the 03:00 to 09:00 survivors.
- Terms that permit automated trading for retail, API type, paper account, for IBKR Ireland,
  Saxo, eToro (Q-064), Lynx, Tradestation EU or others, and MiCA crypto venues with an API.
- All-in cost per round trip for micro futures (CME/Eurex), ETFs and crypto at small and scaled
  size; market-data subscription costs for a non-professional; minimum deposits.
- Counterparty and custody (investor compensation, MiCA safeguarding), tax reports.
Sources: official terms, price lists and API docs; CNB and ESMA registers. Counter-search:
restrictions on retail API trading, PDT-like rules, leverage limits under ESMA.

**15:00 Minimum account size and parallel tests (Q-091).** New: earlier sizing work
([10/1800](../20261210T1800_Horizon-Viability-Small-Account/README.md)) assumed ETF-only and
small accounts. Builds on 03:00 to 12:00 (unreviewed, mark them).
- Minimum size per candidate: contract multipliers (micro futures, crypto minimums), minimum
  fees, margin, diversification across enough positions, data cost as a share of account.
- Can the user's idea of several small parallel tests (1 000 to 5 000 CZK each) validate
  mechanics and costs per D6, or do minimum sizes and fixed costs rule it out for some families?
- A concrete recommended test size and scaled size per surviving strategy, with the risk of ruin
  at the user's limit (test capital may be lost, scaled account may not).
Sources: exchange contract specs, broker margin pages, ESMA leverage rules, peer-reviewed or
textbook sources on position sizing and risk of ruin. Counter-search: evidence that small
accounts cannot reach statistically meaningful samples (link to D6).

**18:00 CZ tax of active instruments (Q-036, Q-037, Q-095).** New: Q-036 and Q-037 were parked
when D2 excluded derivatives and crypto; the direction change brings them back, and U-14 (yes)
removes the 100 000 CZK exemption from every calculation.
- Futures and options gains: s. 10(1)(b) or another heading; 50 000 CZK exemption of s. 4(1)(r)
  or none; timing (realised at close or at settlement); foreign broker reporting.
- Loss offsetting inside s. 10 between securities, derivatives and crypto in the same year;
  no carry-forward; what that means for a year with a net loss in one family.
- Crypto swaps and stablecoins (Q-037), the 2025 crypto amendment (s. 4(1)(w)) and its limits;
  EUR cash gains (Q-095) briefly.
- Effect on the benchmark: tax drag per family versus buy and hold held over 3 years, with
  `tools/benchmark.py` (exemption off).
Sources: zakonyprolidi.cz (ITA consolidated 2026 and 2027), GFŘ guidance, KV KDP minutes,
explanatory memorandum of the 2025 amendment (psp.cz), NSS case law, professional tax journals
(secondary). Counter-search: any reading that lets derivative losses offset other income.

## Questions for the user

None from planning. Reminder for the review: record the U-14 answer (see Pipeline health).
