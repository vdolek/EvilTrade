# Devil's advocate: is Trading 212 the right home for the passive default and for human-confirmed orders?

- Run: 20261212T0900_DA-Trading212-As-Passive-Home
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-047, Q-059, Q-060, Q-030   Decisions: D4, D1
- Research question: Is Trading 212 really the cheapest and safest home for the passive default and for human-confirmed orders of this user over 1 to 10 years, or does another set-up (EUR-denominated account, IBKR, a Czech bank's or broker's ETF savings plan) win after FX, fees, tax and operational risk?
- Devil's advocate: yes (positive direction; target: D4 lean "Trading 212 for the passive default and human-confirmed orders")

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: The lean survives for the **passive default** but only
  narrowly on cost and with caveats on risk; it is **weakened for human-confirmed orders**.
  (1) Passive: at 2 000 to 100 000 CZK and 1 to 10 years, Trading 212 (no commission, 0.15 %
  FX per conversion, no custody fee, AutoInvest) is the cheapest or tied-cheapest set-up for
  a monthly or one-off VWCE plan. The FX on a CZK account costs about 0.15 % per buy and
  0.15 % at the final sale, about 0.03 % a year over 10 years, so an EUR account saves almost
  nothing for a passive plan. Alternatives I expect to lose on cost: IBKR (EUR 1.25 minimum,
  or commission-free iShares only through the recurring-investment feature), XTB (0.5 % FX on
  a CZK account), Fio e-Broker (commission minimum and about 3 % FX spread), Czech bank
  savings plans and robo-advisers (Portu, bank funds: about 0.5 % to 1.5 % a year), Revolut
  (commission above a free allowance, FX limits), and Trade Republic / Scalable / Lightyear if
  they serve Czech residents at all (EUR 1 per order or FX on deposit, but free savings plans
  could tie or beat Trading 212 for an EUR-funded user). I expect a free EUR savings plan at
  Trade Republic or Scalable, if available to Czech residents, to be the strongest cost
  challenger; the gap is small (a few tenths of a percent once, not per year).
  (2) Operational risk: Trading 212 terms allow closing an account at its discretion and
  liquidating fractions on closure or transfer; this creates a forced, possibly taxable sale
  (Q-060). I expect that a forced sale is a normal disposal under ITA s. 10 (taxable unless
  the lot was held more than 3 years or the year's gross proceeds stay at or below
  100 000 CZK), and that a transfer of whole units in kind is not a disposal. I expect no
  public regulator enforcement record that makes Trading 212 markedly riskier than IBKR.
  (3) Human-confirmed orders: today's 03:00 run (unreviewed) reads ESMA's briefing as treating
  a program-built, user-approved order as algorithmic trading, so the "human-confirmed orders
  at Trading 212" half of the lean is weaker than D4 states; the cost advantage there is also
  undercut by 0.15 % FX per side on the CZK account (3.6 % a year at 12 round trips), which an
  EUR primary account would remove if a Czech resident can have one (Q-047, uncertain).
- Why this prior: reviewed runs 20261210T0900 (fees), 20261210T1500 (benchmark at Trading
  212), 20261211T1200 (terms, one account per client, primary currency fixed),
  20261211T1800 (counterparty, fraction liquidation); unreviewed runs 20261212T0300 and
  20261212T0600 (brokers permitting automation and per-size costs). My background knowledge
  says Trade Republic and Scalable serve a limited list of EU countries, possibly not the
  Czech Republic.
- What would refute or change it: (a) an alternative available to a Czech resident with free
  or near-free EUR ETF savings plans and cheaper or no FX (would knock out "cheapest");
  (b) evidence that a Czech resident can open an EUR primary account at Trading 212 only by
  closing the CZK one, or cannot at all (changes the human-confirmed cost picture);
  (c) regulator enforcement, fines, documented account freezes or outages at Trading 212
  materially worse than at alternatives (knocks out "safest"); (d) a tax rule that makes a
  forced fractional liquidation worse than a normal sale; (e) a hidden Trading 212 cost
  (inactivity, custody, minimum order, deposit fee for bank transfer in CZK).
- Search plan: Trading 212 help centre and terms (currencies per country, account closure,
  deposit fees, AutoInvest minimums, fraction liquidation); price lists and country
  availability of Trade Republic, Scalable Capital, Lightyear, Revolut, XTB (investment plans),
  Fio e-Broker, IBKR (recurring investments), Portu and a Czech bank's ETF or fund savings
  plan; regulator registers and enforcement pages (CySEC board decisions, FCA final notices,
  ČNB list of notified firms); ITA (zakonyprolidi.cz) s. 4(1)(w) and s. 10 for forced sales
  and transfers in kind. Key terms: "Trading 212 primary currency Czech Republic EUR",
  "Trade Republic countries", "Scalable Capital available countries", "Lightyear Czech",
  "CySEC Trading 212 fine", "FCA Trading 212", "Trading 212 account closed without notice".
  Opposite-answer searches (against the lean): "cheaper than Trading 212 ETF savings plan
  Czech", "Trading 212 CySEC settlement", "Trading 212 outage", "Trading 212 account
  restricted". Calculations with `tools/benchmark.py --grid` and a small script in `data/`.
