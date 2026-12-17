# Who beats the market persistently, and does a small private trader have an edge?

- Run: 20261217T1100_Who-Beats-The-Market-Small-Trader-Edge
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: ad-hoc user question (project chat, 2026-12-17 10:59 Prague): "Why can't we beat buy and hold when some people beat it long-term? What do they know that we don't?"   Decisions: D1, D3
- Research question: Who beats a buy-and-hold equity index persistently after costs, through which mechanism (speed and infrastructure, order flow and market making, capacity-limited skill, private information, leverage and patience, luck and survivorship), and does a Czech private trader with 250 000 to 1 000 000 CZK (constraints in DECISIONS.md) have any of these advantages, or a small-trader-specific one (small and illiquid markets, no capacity limit, no career or benchmark risk, long horizon), that is practically exploitable?
- Devil's advocate: yes (target: the project's emerging view that "no active approach beats buy and hold for this user"; steelman the small-trader edge)
- Slot: ad-hoc run requested by the user outside the schedule (not a planned slot; 11:00 chosen so as not to collide with the 12:00 slot).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** Persistent outperformance exists but is concentrated in
  (a) liquidity provision and latency (market makers, HFT), paid for by infrastructure,
  order flow and scale; (b) capacity-limited skill (Renaissance Medallion, some hedge funds)
  whose excess returns are not available to outsiders and decay with size (Berk-Green);
  (c) private or costly information (insiders, large fundamental teams, activists);
  (d) a few famous investors whose results are largely explained by known factor exposures plus
  cheap leverage (Buffett). Most apparent winners among funds and retail traders are
  explained by luck once multiple testing is accounted for (Fama-French 2010; base rates
  already in run 20261210T0300). A small private trader has none of (a) to (c). The genuine
  small-trader advantages are: no capacity limit (can trade microcaps and small markets),
  no benchmark or career risk (can hold unpopular positions for years), no forced redemptions,
  and Czech tax time test favouring patience. Expected: the capacity advantage is mostly eaten
  by trading costs of microcaps (anomalies concentrate where costs are highest), and the
  patience advantage pays mainly as a risk premium or better risk-adjusted return, not as a
  reliable return edge over an equity index at 1x. Expected verdict: there is no free edge;
  the realistic "small player advantages" are (1) low costs and tax efficiency of buy and hold
  itself, (2) a possible small, uncertain tilt (small-cap value or momentum, illiquid
  niches) held patiently, and (3) skill-based discretionary niches that require time and
  domain knowledge and do not scale to a bot.
- **Why this prior:** runs 20261210T0300, 20261215T0600 and 20261216T0300 (reviewed) found
  base rates of about 1 % persistent retail winners and no family with post-publication
  return edge; McLean-Pontiff publication decay; Grossman-Stiglitz equilibrium logic.
- **What would refute or change it:** (1) peer-reviewed evidence that a published,
  mechanical, retail-implementable strategy in small or illiquid markets earns net-of-cost
  returns above the index after publication; (2) evidence that individual investors who
  beat the market do so persistently with a rule-based (copyable) method, not luck;
  (3) evidence that small capacity (microcaps, small exchanges such as the Prague Stock
  Exchange, small crypto venues) leaves net edges that institutions cannot take and costs do
  not eat.
- **Search plan:** SPIVA scorecards and persistence reports (S&P), Fama-French 2010 luck vs
  skill, Barras-Scaillet-Wermers false discoveries, Berk-Green / Berk-van Binsbergen skill and
  capacity, Grossman-Stiglitz, studies of HFT profits (Baron-Brogaard-Hagströmer-Kirilenko,
  Aquilina-Budish-O'Neill latency arbitrage), market-maker filings (Virtu S-1), Medallion
  (Cornell 2020), Buffett's Alpha (Frazzini-Kabiller-Pedersen), insider-trading returns
  (Cohen-Malloy-Pomorski), individual investor skill (Coval-Hirshleifer-Shumway,
  Ivković-Sialm-Weisbenner), anomalies and trading costs (Novy-Marx-Velikov,
  Hou-Xue-Zhang, Chen-Velikov), limits to arbitrage and benchmarking (Shleifer-Vishny,
  Baker-Bradley-Wurgler), index effect decay. Searches for the opposite answer:
  "individual investors persistent outperformance", "microcap anomaly net of costs
  profitable", "small investor advantage capacity", "illiquid stocks premium after costs".
