# Daily plan 2026-12-11

- Run: 20261211T0000_Daily-Plan
- Status: complete
- Model: claude-opus-5-5

## Pipeline health

- Yesterday's review [20261210T2100_Daily-Review](../20261210T2100_Daily-Review/README.md)
  exists and is `complete`.
- All six research runs planned for 2026-12-10 exist and are `reviewed`. None is missing,
  `failed`, stuck `in progress` or `needs rework`, so no topic is carried over and no rerun
  slot is needed. No `run/*` branches were reported by the review.
- Leading options now exist for D1, D2, D3, D4 and D7 (all `tentative`); D5 and D6 are still
  `open`. No leading option has yet faced a devil's-advocate run (end-of-research criterion 2).
- Open P1 questions: Q-005, Q-007, Q-015, Q-038, Q-046. All five are scheduled today.

## Rationale

Today follows the review's suggestions for the next plan, in order of value of information:

- **D1 / D3 (go / no-go, horizon)**: the active branch of D1 survives only if a low-turnover
  rule on UCITS ETFs has credible net-of-cost, post-publication edge over buy and hold (Q-046).
  This is the question most likely to change the leading option, so it is today's
  devil's-advocate slot (see below).
- **D5 (strategy type)** and **D6 (validation protocol)** are the two decisions still `open`;
  Q-005 and Q-007 are their P1 questions.
- **D4 (platform)**: the Trading 212 lean rests on two unverified pillars: the API facts
  (Q-038) and real spreads, which drive every break-even so far (Q-015, raised to P1 by the
  user). Both are scheduled.
- **Risk management** has had no run. Q-022 (counterparty and platform risk) is chosen over
  Q-018 (position sizing) because it matters under every D1 option, including the passive
  default: the benchmark itself would be held at Trading 212. Position sizing is detail work
  on the active branch, which D1 currently makes unlikely.

**Devil's-advocate direction.** Yesterday's target was a positive lean ("a retail algo bot can
beat a buy-and-hold index ETF after costs"; it failed). Today the direction is **negative**:
the target is the D1/D3 lean "the default is passive investing; an active strategy is unlikely
to beat the benchmark for this user". The 03:00 run must look for the strongest credible
evidence that a low-turnover systematic rule (trend following / time-series momentum,
volatility targeting, 12 or fewer round trips a year) beats buy and hold of a global equity
ETF after costs and Czech tax, and say clearly whether the passive lean survives.

**Pillars today**: Strategies 2, Backtesting and data 1, Platforms and fees 1, Markets and
products 1, Risk management 1. **Infrastructure has had no run and must get a slot on
2026-12-12** (3-day rule: window 2026-12-10 to 2026-12-12). CZ regulation and taxes was last
covered on 2026-12-10 and is due by 2026-12-12 as well (window 2026-12-11 to 2026-12-13 at the
latest, but tomorrow is preferred, e.g. Q-021 or Q-037).

**Deliberately not scheduled** (value of information): intraday execution details and Q-013
(opening-range breakout) while D3 rules out intraday at medium confidence; it is a candidate
for a later positive-direction devil's-advocate day. Q-018 (position sizing) and Q-019 (crypto)
are deferred until D1 keeps an active branch alive. Q-044 waits for the user (U-3). Q-032 (DIP)
waits for the user (U-1, U-2).

## Slots

| Slot | Folder name | Pillar | Questions / decisions | Research question | Devil's advocate |
|------|-------------|--------|-----------------------|-------------------|------------------|
| 03:00 | `20261211T0300_Low-Turnover-Rule-vs-BuyHold` | Strategies | Q-046, Q-011, Q-014, Q-031 / D1, D3, D5 | Is there credible peer-reviewed, post-publication, net-of-cost evidence that a low-turnover rule (12 or fewer round trips a year) on one or a few broad equity ETFs or indices beats buy and hold by 1 to 5 percentage points a year, in return or in risk-adjusted terms that matter for this user? | yes (negative direction; target: D1/D3 lean "passive default, active unlikely to beat the benchmark") |
| 06:00 | `20261211T0600_Strategy-Types-OOS-Evidence` | Strategies | Q-005, Q-026, Q-027 / D5, D1 | For strategies a Czech retail client can actually run at low frequency on ETFs and shares, what does credible out-of-sample, net-of-cost evidence say about rule-based, statistical, ML and LLM approaches, and which type (or hybrid) should D5 lean to? | no |
| 09:00 | `20261211T0900_Validation-Protocol-Small-Live-Test` | Backtesting and data | Q-007, Q-016 / D6, D1 | What can a live test with 1 000 to 5 000 CZK and 12 or fewer round trips a year statistically prove, and what validation ladder and pre-registered kill and scale-up criteria should D6 adopt? | no |
| 12:00 | `20261211T1200_Trading212-API-In-Practice` | Platforms and fees | Q-038, Q-010 / D4, D1 | Can a Czech resident run an automated low-frequency strategy (or automated passive investing) on the Trading 212 Public API: EUR primary currency, order types, fractional minimums, rate limits, terms on automation, and risk that the beta is withdrawn? | no |
| 15:00 | `20261211T1500_Real-Spreads-Small-Orders` | Markets and products | Q-015, Q-030 / D4, D2, D1 | What is the realistic effective spread and slippage of a 2 000 to 50 000 CZK order in a liquid UCITS ETF such as VWCE at Trading 212, XTB and IBKR, against the Xetra quote, and how does EU order routing and the payment-for-order-flow ban affect it? | no |
| 18:00 | `20261211T1800_Broker-Counterparty-Risk` | Risk management | Q-022 / D4, D1 | How safe are client assets at Trading 212, XTB and Interactive Brokers for a Czech retail client (regulated entity, segregation, investor compensation scheme limits, fractional-share ownership, insolvency precedents), and does this change the D4 lean? | no |

## Slot notes

### 03:00 Low-turnover rule vs buy and hold (devil's advocate, negative direction)
New compared with run 1800: run 1800 only derived the edge a position-frequency rule *would
need* (1 to 5 points a year); nobody has yet looked for evidence that such an edge exists.
- Sub-questions: (1) What do peer-reviewed studies of time-series momentum / trend following
  and of moving-average timing on equity indices find net of costs, and after publication
  (e.g. Moskowitz-Ooi-Pedersen 2012 and replications, Hurst-Ooi-Pedersen century of trend
  following, critiques such as Huang et al. 2020 on TSMOM)? (2) Do volatility-targeting or
  "managed volatility" rules improve risk-adjusted returns of equity indices out of sample
  (Moreira-Muir 2017 vs Cederburg et al. 2020)? (3) Is any advantage mainly lower drawdown
  rather than higher return, and does that matter for this user's goal? (4) Pessimistic / base
  / optimistic gross return for `benchmark.py --project` (4.4 point 10, Q-031).
- Sources: peer-reviewed finance journals (JFE, JF, RFS, JPM), NBER/arXiv working papers,
  AQR or Man research only as working papers, index provider data.
- VoI: a credible 1+ point net edge at 12 or fewer round trips would keep the active branch
  of D1 alive and give D5 a candidate; its absence would move D1 towards "passive only".

### 06:00 Strategy types: out-of-sample evidence
- Sub-questions: (1) Out-of-sample and post-publication decay of anomalies and rule-based
  signals (McLean-Pontiff 2016, Harvey-Liu-Zhu 2016, Jensen-Kelly-Pedersen 2023). (2) Does
  ML (Gu-Kelly-Xiu 2020 and follow-ups) survive costs and is the edge reachable at retail
  scale and low frequency, or concentrated in small, illiquid stocks? (3) LLM-based signals:
  look-ahead contamination and live evidence (e.g. Lopez-Lira-Tang, Glasserman-Lin on
  look-ahead bias). (4) Recommended lean for D5 and the evidence that would change it.
- Sources: peer-reviewed journals, NBER/arXiv, regulator reports on AI in finance (ESMA, BIS,
  IOSCO).
- VoI: decides D5; a finding that only simple rules are verifiable at this scale simplifies
  the bot design whatever D1 decides.

### 09:00 Validation protocol for a small live test
- Sub-questions: (1) How many trades or months are needed to distinguish a 1 to 5 point yearly
  edge from zero at about 15 % volatility (power analysis; own calculation in `data/`)?
  (2) Validation ladder: walk-forward, deflated Sharpe ratio, probability of backtest
  overfitting (Bailey, Borwein, López de Prado, Zhu), paper trading, micro live. (3) Which
  kill and scale-up criteria can be fixed in advance, and what can the test realistically
  check (execution mechanics, slippage, tax records) rather than edge? (4) How does the
  passive default fit the same ladder?
- Sources: peer-reviewed statistics and finance papers, Journal of Portfolio Management,
  textbooks on backtesting, regulator guidance on algorithm testing (ESMA MiFID II RTS 6) only
  for analogy.
- VoI: decides D6; if no feasible test can show an edge within a few years, that strengthens
  the passive lean of D1.

### 12:00 Trading 212 API in practice
New compared with runs 0900 and 1800: those established that the API exists, is beta and
trades only in the primary currency; today's run checks the practical details the D4 lean
depends on.
- Sub-questions: (1) Can a Czech resident choose EUR as primary account currency for an
  Invest account, and can it be changed later? (2) Live order types, fractional quantities,
  minimum order size, rate limits, pies / automated investing endpoints. (3) What do the
  terms say about automated or algorithmic use of the API? (4) Withdrawal risk of a beta API
  (XTB precedent of March 2025) and the fallback plan.
- Sources: Trading 212 official API documentation, terms and help centre (note: public pages
  returned 403 at times; try docs subdomain and official PDFs), FCA / CySEC registers.
- VoI: confirms or breaks the D4 test-account lean; a "no" on EUR or automation moves D4 to
  another broker or to manual passive investing.

### 15:00 Real spreads of small orders
- Sub-questions: (1) Where do Trading 212, XTB and IBKR route or execute ETF orders (own
  execution policies), and are they market makers or agents? (2) Typical quoted and effective
  spreads of VWCE / EUNL on Xetra and gettex or other venues (Deutsche Börse liquidity data,
  issuer data, academic studies of retail execution quality). (3) Status and effective date
  of the EU ban on payment for order flow (MiFIR review), and its effect on these brokers.
  (4) A realistic spread parameter per broker for `BENCHMARK.md`, with a method to measure it
  in the test phase.
- Sources: broker best-execution policies and RTS 28-type reports, Deutsche Börse / Xetra
  statistics, ESMA and EUR-Lex texts, peer-reviewed market-microstructure studies of retail
  orders (e.g. on PFOF in Germany).
- VoI: the spread is a placeholder in every break-even; a higher real spread widens the gap
  to the benchmark for any active option and may change D4.

### 18:00 Broker counterparty risk
- Sub-questions: (1) Which legal entity would serve a Czech client at each broker, its
  regulator and the investor compensation scheme and limit (e.g. CySEC ICF EUR 20 000, FCA
  FSCS GBP 85 000, Polish KDPW for XTB, IBKR Ireland). (2) Segregation of client assets and
  how fractional shares are held (beneficial ownership vs a claim on the broker).
  (3) Precedents of broker insolvency in the EU and how clients fared. (4) Whether the
  scaled account (50 000 to 100 000 CZK) should be split across brokers.
- Sources: broker client agreements and key information documents, regulator registers
  (CySEC, FCA, KNF, Central Bank of Ireland, ČNB), compensation scheme pages, EUR-Lex
  (Investor Compensation Schemes Directive 97/9/EC).
- VoI: a weak protection for fractional holdings at the D4 test broker would change D4 for
  the passive default as well as for any bot.

## Questions for the user

None from this plan. Open user questions U-1 to U-3 stay in `DECISIONS.md`.
