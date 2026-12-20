# Live, net-of-cost results of retail automated traders

- Run: 20261220T1800_Live-Results-Retail-Algo-Traders
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-033   Decisions: D1, U-24
- Research question: What do peer-reviewed or regulator studies show about the live, net-of-cost results of retail automated traders (broker API accounts, expert advisors, copy and signal trading, robo-style rule bots), as opposed to backtests?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:** (1) No peer-reviewed or regulator study measures the live
  results of retail *API / expert-advisor* bots directly at scale; the closest evidence comes
  from (a) copy and social trading platforms (eToro-type data, ESMA/AMF warnings), (b) retail
  FX/CFD account data, where automated accounts are a sub-group, and (c) crowd-sourced algorithm
  platforms (Quantopian). (2) Where live automated or copied accounts are measured, the majority
  lose money net of costs (expected 60 to 85 %), and fewer than about 10 to 20 % beat a passive
  equity benchmark over a year or more. (3) Live results fall far short of the same strategies'
  backtests or advertised track records (expected haircut of half or more of the backtest
  Sharpe ratio), and published signal-marketplace records are inflated by survivorship and
  selection. (4) Copy trading moves followers' results towards those of the leaders, but the
  leaders' edge does not persist well enough to beat buy and hold after fees. (5) Robo-advisors
  (passive rule bots) track their benchmarks minus fees, so the only "bot" class with a positive
  live record relative to doing nothing is the passive one.
- **Why this prior:** run 10/0300 found 2/3 to 97 % of retail short-term traders lose money and
  only about 1 % persist profitably, and found no direct study of retail algo bots; the Quantopian
  cohort showed backtest Sharpe ratios hardly predict live ones (R² < 0.025). Run 17/1100 found
  fund outperformance persists no better than chance. Automation removes some behavioural errors
  (disposition effect, overtrading on attention) but not the missing gross edge.
- **What would refute or change it:** a peer-reviewed or regulator study showing that a
  material share (say 30 % or more) of live retail automated, copied or signal accounts beat a
  passive benchmark net of costs over at least a year, or that automation materially improves
  retail traders' net results compared with manual trading (e.g. less disposition effect and
  better net returns), or that top copy-trading leaders persist out of sample net of fees.
  A finding that live haircuts are small (live Sharpe close to backtest) would also weaken the
  "backtests are not evidence" part of D1.
- **Search plan:** (i) regulators: ESMA statements and Q&A on copy trading and social trading
  (2023 to 2026), AMF / FCA / CySEC / ASIC / CFTC studies of retail FX/CFD and automated or copy
  trading, ESMA CFD loss statistics by account type; (ii) peer-reviewed: social / copy trading
  performance (eToro and similar platforms: Pelster, Breitmayer, Hirshleifer; Apesteguia,
  Oechssler, Weidenholzer; Heimer and Simon; Doering, Neumann, Paul), retail FX broker data with
  algorithmic accounts, MetaTrader expert advisors, signal marketplaces (survivorship), robo-advisor
  live performance (e.g. D'Acunto, Prabhala, Rossi; Rossi and Utkus), algorithmic trading by
  individuals (e.g. Indian SEBI algo data, Korean or Chinese retail algo studies); (iii) backtest
  vs live: Quantopian (already in 10/0300), Bailey/López de Prado style evidence, live hedge-fund
  or CTA record vs backtest. Key terms: "retail algorithmic trading performance", "expert advisor
  live", "copy trading performance", "social trading returns", "signal providers survivorship",
  "robo-advisor performance", "automated trading individual investors". **Opposite answer:** at
  least two searches for evidence that retail algorithmic or copy traders *outperform* (e.g.
  "retail algorithmic traders outperform manual", "copy trading leaders persistent outperformance",
  "automation reduces disposition effect returns").
