# Broker counterparty risk: Trading 212, XTB and Interactive Brokers for a Czech client

- Run: 20261211T1800_Broker-Counterparty-Risk
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-022   Decisions: D4, D1
- Research question: How safe are client assets at Trading 212, XTB and Interactive Brokers for a Czech retail client (regulated entity, segregation, investor compensation scheme limits, fractional-share ownership, insolvency precedents), and does this change the D4 lean?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. Entities: a Czech client is served by Trading 212 Markets Ltd (Cyprus, CySEC), by
     XTB S.A. (Poland, KNF) through its Czech branch, and by Interactive Brokers Ireland Ltd
     (Central Bank of Ireland). All three are MiFID II investment firms with EU passports.
  2. Compensation: each falls under the investor compensation scheme of its home state
     under Directive 97/9/EC: CySEC ICF up to EUR 20 000, Polish KDPW scheme 100 % up to
     EUR 3 000 and 90 % above, up to EUR 22 000 in total, Irish ICCL 90 % up to EUR 20 000.
     None covers market losses; they pay only when the firm fails and cannot return assets.
  3. Segregation: all three must hold client financial instruments and money segregated from
     their own assets (MiFID II Art. 16(8) to (10), Commission Delegated Directive
     2017/593). Whole ETF units are normally held in omnibus nominee accounts with a
     custodian; in an insolvency they should be returned, not join the estate, but a
     shortfall in the omnibus pool can be shared pro rata.
  4. Fractional shares: at Trading 212 a fractional position is not legal title to a share
     but a contractual or beneficial interest held via the broker (or another Trading 212
     entity), so it carries more counterparty risk than a whole unit; the terms will say so.
     IBKR fractional shares are similar (IBKR holds the whole share). XTB fractional shares
     likewise.
  5. Precedents: EU / UK broker failures (e.g. MF Global UK 2011, Beaufort Securities 2018,
     and smaller Cypriot CIF cases via the ICF) show that segregated assets are usually
     returned but slowly (months to years) and with administration costs deducted.
  6. Effect on D4: none for the test account (1 000 to 5 000 CZK is far below every
     compensation limit); for the scaled account (50 000 to 100 000 CZK, about EUR 2 000 to
     4 000) still below all limits, so splitting across brokers is not needed for limit
     reasons. Counterparty risk is a second-order factor compared with cost and API terms.
     Expected confidence: high for entities and scheme limits, medium for fractional
     ownership and insolvency handling.
- Why this prior: runs 20261210T0900 and 20261211T1500 identified Trading 212 Markets Ltd
  (CySEC), XTB S.A. and IBKR Ireland as the entities; Directive 97/9/EC sets EUR 20 000 as the
  minimum cover; compensation and segregation rules are standard EU law; the account sizes are
  small relative to the limits.
- What would refute or change it: a Czech client being served by a non-EU entity (e.g. a UK,
  Bulgarian or US entity) or outside a compensation scheme; terms that make fractional
  holdings an unsecured claim on the broker or allow lending of client securities without
  consent; a compensation limit below the scaled account; evidence that a scheme is
  underfunded or has failed to pay; a recent enforcement action for client-asset breaches at
  one of the three brokers; an insolvency in which segregated clients lost money or waited
  years.
- Search plan: broker client agreements, Terms of Business and key information or
  investor-protection pages (Trading 212 legal documentation for the CY entity, XTB legal
  documents for Czech clients, IBKR Ireland customer agreement and investor protection page);
  regulator registers (CySEC, KNF, Central Bank of Ireland, ČNB list of passported firms);
  compensation scheme sites (CySEC ICF, KDPW, ICCL); EUR-Lex for 97/9/EC and the MiFID II
  safeguarding rules; regulator or court documents on broker failures. Opposite-answer
  searches: "Trading 212 fractional shares not owned insolvency", "CySEC ICF delayed payout",
  "Investor Compensation Fund CIF failure clients not paid", "Interactive Brokers securities
  lending retail clients Ireland", "XTB KNF sanction client assets", "ICCL underfunded".
