# Parked Ideas

Ideas from the user that are recorded but **not scheduled**. Planning and research runs do not
pick topics from this file, and the review does not move them into
[open-questions.md](open-questions.md). An idea becomes active only when the user says so; then it
gets its own questions in the backlog.

Status values: **parked** (waiting for the user) · **active** (moved to the backlog) · **dropped**.

---

## I-1 AI stock-picking agent for buy and hold (paper portfolio)

- **Raised:** 2026-12-17, by the user in the project chat (10:04 to 10:08 Prague).
- **Status:** parked. The user: "Record it in the repo as an idea for now, we will come back to it later."
- **Relation to the main project:** separate from the trading-bot research (D1 to D7). Not a
  replacement for the buy-and-hold ETF benchmark.

### Idea

A separate AI agent that runs market research several times a day. Instead of theoretical research
like the scheduled runs, it studies companies (news, results, filings, signals such as a coming
merger or acquisition) and recommends which individual stocks to buy for a buy-and-hold strategy,
and why. Many retail investors trade this way, by gathering company information and acting on
signals.

The user's follow-up: the agent could trade autonomously on a Trading 212 demo account and be
evaluated after some time.

### How it would have to be run to mean anything (discussion, 2026-12-17)

1. **Rules fixed in advance (pre-registered):** number of holdings, position size, when to sell,
   what universe it may pick from. Every buy is logged with date, price and the written reason,
   so the reasoning can be checked later against what happened.
2. **Paper portfolio in the repo** first: the agent records trades at real market prices in a file
   in this repository. This does not depend on Trading 212's automation rules or on how faithfully
   the demo account simulates fills. A T212 demo account can be added later as a connection test
   only.
3. **Benchmark:** the same amount on the same day into the index ETF from
   [BENCHMARK.md](BENCHMARK.md), with fees and Czech tax counted on both sides.
4. **Long enough:** at least 6 to 12 months and dozens of decisions before any conclusion; a few
   good months can be luck.
5. **Real money** only if the paper results are clearly better than the ETF after costs and tax,
   and only with the user's explicit OK.

### Caveats (to be verified with sources if the idea is activated)

- **Public information is priced in fast.** Company news, results and announced mergers are read
  by thousands of analysts and algorithms within seconds; an agent reading the same sources hours
  later has no obvious edge. Most professional active stock pickers trail their index over long
  periods (see SPIVA scorecards, S&P Dow Jones Indices).
- **Pre-merger signals** are either public (already in the price) or non-public. Trading on
  non-public information is insider dealing, a crime (EU Market Abuse Regulation 596/2014 and
  Czech law). The agent must use public sources only.
- **Merger arbitrage** (buying the target after a deal is announced) is a known, legal strategy,
  but the spread is small and occasional failed deals cause large losses.
- **Concentration risk.** A handful of stocks is much more volatile than an index and can easily
  miss the few companies that drive most of the market's long-run return.
- **LLMs as analysts:** published studies with GPT-type models show weak signals that mostly
  disappear after costs; evidence is mixed and young.
- **Tax note:** individual stocks fall under the same Czech rules as ETFs (3-year time test; the
  100 000 CZK exemption is not counted, see DECISIONS.md U-14).

### Questions for when it is activated (not in the backlog yet)

- What does the evidence say on LLM-based stock selection out of sample, after costs?
- Which data sources are free and legal for automated use (filings, news, prices)?
- What universe, holding count and sell rule give a fair, low-cost test against the ETF?
- How many decisions and months are needed to tell skill from luck at a useful confidence?
